"""AML UI — công cụ tra cứu chỉ-đọc (Streamlit). Entry point + điều hướng 2 trang."""
import streamlit as st

st.set_page_config(page_title="AML UI", page_icon="🏦", layout="wide")

dashboard = st.Page("pages/dashboard.py", title="Dashboard", icon="📊", default=True)
sbv_log = st.Page("pages/sbv_log.py", title="SBV Log", icon="📥")

st.navigation([dashboard, sbv_log]).run()
