"""Kết nối MySQL.

Credential lấy theo thứ tự ưu tiên:
1. st.secrets["mysql"] — dùng cho dev cục bộ (.streamlit/secrets.toml)
2. Biến môi trường MYSQL_* — dùng khi chạy trong Docker (không bake creds vào image)
"""
import os
import streamlit as st
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine, URL


def _get_config() -> dict:
    try:
        cfg = st.secrets["mysql"]
        return {
            "host": cfg["host"],
            "port": int(cfg["port"]),
            "database": cfg["database"],
            "user": cfg["user"],
            "password": cfg["password"],
        }
    except Exception:
        # Không có secrets.toml -> đọc từ biến môi trường.
        return {
            "host": os.environ["MYSQL_HOST"],
            "port": int(os.environ.get("MYSQL_PORT", "3306")),
            "database": os.environ["MYSQL_DATABASE"],
            "user": os.environ["MYSQL_USER"],
            "password": os.environ["MYSQL_PASSWORD"],
        }


@st.cache_resource
def get_engine() -> Engine:
    cfg = _get_config()
    url = URL.create(
        "mysql+pymysql",
        username=cfg["user"],
        password=cfg["password"],
        host=cfg["host"],
        port=cfg["port"],
        database=cfg["database"],
        query={"charset": "utf8mb4"},
    )
    return create_engine(url, pool_pre_ping=True)
