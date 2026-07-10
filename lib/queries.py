"""Truy vấn chỉ-đọc. Mọi filter tùy chọn, kết hợp AND. Có trần LIMIT an toàn."""
import pandas as pd
from sqlalchemy import text
from sqlalchemy.engine import Engine

MAX_ROWS = 10_000

# Cột đầy đủ của AML_REPORT_RECORDS (export giữ nguyên vẹn để audit).
RECORD_COLUMNS = [
    "reportType", "seqNo", "refNo", "branchCode", "dcIndicator", "amount",
    "basedAmount", "cif", "firstName", "lastName", "filename", "rowContent",
    "payload", "tnxDate", "reportId", "hash", "status",
]

SBV_COLUMNS = [
    "PAYLOAD", "FILE_NAME", "ORIGIN_REPORT_FILE_NAME", "REPORT_TYPE", "TGID",
    "TNX_SOURCE_REF", "TNX_DATE_TIME", "TNX_CURRENCY", "TNX_VND_AMOUNT",
    "TNX_ORIGIN_AMOUNT", "TAO_ACC_NUMBER", "CREATED_AT", "STATUS",
]


def search_reports(engine: Engine, report_type=None, date_from=None, date_to=None) -> pd.DataFrame:
    """Tìm REPORTS. date_from/date_to dạng chuỗi yyyymmdd (so sánh lexicographic)."""
    clauses, params = [], {"lim": MAX_ROWS}
    if report_type:
        clauses.append("reportType = :rt")
        params["rt"] = report_type
    if date_from:
        clauses.append("tnxDate >= :df")
        params["df"] = date_from
    if date_to:
        clauses.append("tnxDate <= :dt")
        params["dt"] = date_to
    where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
    sql = f"""
        SELECT id, reportType, tnxDate, numberOfRecord, submitedType,
               sequence, reportFileName, numberOfUpdatedReport, status, created_at
        FROM REPORTS
        {where}
        ORDER BY created_at DESC
        LIMIT :lim
    """
    return pd.read_sql(text(sql), engine, params=params)


def get_records(engine: Engine, report_id: int, status=None) -> pd.DataFrame:
    """Lấy AML_REPORT_RECORDS theo reportId. status là 'S', 'P' hoặc None (Tất cả).

    NULL được coi như 'P': khi lọc 'P' sẽ bao gồm cả các bản ghi status IS NULL.
    """
    clauses, params = ["reportId = :rid"], {"rid": int(report_id), "lim": MAX_ROWS}
    if status == "S":
        clauses.append("status = 'S'")
    elif status == "P":
        # NULL được coi như P (chờ NHNN xử lý) nên gộp vào bộ lọc P.
        clauses.append("(status = 'P' OR status IS NULL)")
    where = "WHERE " + " AND ".join(clauses)
    cols = ", ".join(RECORD_COLUMNS)
    sql = f"SELECT {cols} FROM AML_REPORT_RECORDS {where} LIMIT :lim"
    return pd.read_sql(text(sql), engine, params=params)


def search_sbv_logs(engine: Engine, origin_file=None, report_type=None,
                    dt_from=None, dt_to=None) -> pd.DataFrame:
    """Tìm SBV_TRANSACTION_LOGS. origin_file khớp LIKE %...%; dt_from/dt_to là datetime."""
    clauses, params = [], {"lim": MAX_ROWS}
    if origin_file:
        clauses.append("ORIGIN_REPORT_FILE_NAME LIKE :of")
        params["of"] = f"%{origin_file}%"
    if report_type:
        clauses.append("REPORT_TYPE = :rt")
        params["rt"] = report_type
    if dt_from:
        clauses.append("TNX_DATE_TIME >= :df")
        params["df"] = dt_from
    if dt_to:
        clauses.append("TNX_DATE_TIME <= :dt")
        params["dt"] = dt_to
    where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
    cols = ", ".join(SBV_COLUMNS)
    sql = f"""
        SELECT {cols}
        FROM SBV_TRANSACTION_LOGS
        {where}
        ORDER BY TNX_DATE_TIME DESC
        LIMIT :lim
    """
    return pd.read_sql(text(sql), engine, params=params)
