"""Page 1 — Dashboard: tìm Report -> chọn 1 Report -> xem Record + export."""
from datetime import datetime
import streamlit as st

from lib.db import get_engine
from lib.queries import search_reports, get_records
from lib.export import to_excel_bytes, XLSX_MIME

# Bộ cột gọn hiển thị trong bảng Record (bỏ các cột luôn NULL: amount/cif/name...).
COMPACT_COLS = ["reportType", "seqNo", "refNo", "branchCode", "tnxDate", "status"]

st.title("📊 Dashboard — Tra cứu báo cáo")
engine = get_engine()

# --- Bộ lọc Report ---
with st.container(border=True):
    c1, c2, c3 = st.columns(3)
    report_type = c1.selectbox("Report Type", ["Tất cả", "CTR", "DWT", "EFT"])
    d_from = c2.date_input("Từ ngày (tnxDate)", value=None, format="YYYY-MM-DD")
    d_to = c3.date_input("Đến ngày (tnxDate)", value=None, format="YYYY-MM-DD")

rt = None if report_type == "Tất cả" else report_type
date_from = d_from.strftime("%Y%m%d") if d_from else None
date_to = d_to.strftime("%Y%m%d") if d_to else None

reports = search_reports(engine, rt, date_from, date_to)
st.caption(f"Tìm thấy {len(reports)} báo cáo (tối đa 10.000).")

event = st.dataframe(
    reports,
    use_container_width=True,
    hide_index=True,
    on_select="rerun",
    selection_mode="single-row",
)

selected = event.selection.rows
if not selected:
    st.info("Chọn một báo cáo ở bảng trên để xem chi tiết bản ghi.")
    st.stop()

report = reports.iloc[selected[0]]
report_id = int(report["id"])

st.divider()
st.subheader(f"Bản ghi — {report['reportFileName']}")

# --- Bộ lọc trạng thái + bảng Record ---
status_choice = st.radio("Trạng thái", ["Tất cả", "S", "P"], horizontal=True)
status = None if status_choice == "Tất cả" else status_choice

records = get_records(engine, report_id, status).reset_index(drop=True)
st.caption(f"{len(records)} bản ghi.")

st.dataframe(records[COMPACT_COLS], use_container_width=True, hide_index=True)

if not records.empty:
    fname = f"records_{report['reportFileName']}_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    st.download_button(
        "⬇️ Export Excel (đầy đủ cột)",
        data=to_excel_bytes(records),  # export nguyên vẹn, gồm cả payload/rowContent
        file_name=fname,
        mime=XLSX_MIME,
    )

    # --- Xem chi tiết payload / rowContent (thô) ---
    st.markdown("**Chi tiết payload / rowContent**")
    idx = st.selectbox(
        "Chọn bản ghi",
        options=list(range(len(records))),
        format_func=lambda i: f"seqNo={records.at[i, 'seqNo']}  |  refNo={records.at[i, 'refNo']}",
    )
    rec = records.iloc[idx]
    st.text("payload")
    st.code(rec["payload"] or "", language=None)
    st.text("rowContent")
    st.code(rec["rowContent"] or "", language=None)
