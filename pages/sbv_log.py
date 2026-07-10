"""Page 2 — SBV Log: tìm SBV_TRANSACTION_LOGS + export."""
from datetime import datetime, time
import streamlit as st

from lib.db import get_engine
from lib.queries import search_sbv_logs
from lib.export import to_excel_bytes, XLSX_MIME

st.title("📥 SBV Log")
engine = get_engine()

with st.container(border=True):
    c1, c2 = st.columns(2)
    origin_file = c1.text_input("ORIGIN_REPORT_FILE_NAME (chứa)")
    report_type = c2.selectbox("Report Type", ["Tất cả", "CTR", "DWT", "EFT"])
    c3, c4 = st.columns(2)
    d_from = c3.date_input("Từ ngày (TNX_DATE_TIME)", value=None, format="YYYY-MM-DD")
    d_to = c4.date_input("Đến ngày (TNX_DATE_TIME)", value=None, format="YYYY-MM-DD")

rt = None if report_type == "Tất cả" else report_type
# Range trên datetime: từ 00:00:00 đầu ngày đến 23:59:59 cuối ngày.
dt_from = datetime.combine(d_from, time.min) if d_from else None
dt_to = datetime.combine(d_to, time.max) if d_to else None

logs = search_sbv_logs(engine, origin_file or None, rt, dt_from, dt_to)
st.caption(f"Tìm thấy {len(logs)} bản ghi (tối đa 10.000).")

st.dataframe(logs, use_container_width=True, hide_index=True)

if not logs.empty:
    fname = f"sbv_logs_{datetime.now():%Y%m%d_%H%M%S}.xlsx"
    st.download_button(
        "⬇️ Export Excel",
        data=to_excel_bytes(logs),
        file_name=fname,
        mime=XLSX_MIME,
    )
