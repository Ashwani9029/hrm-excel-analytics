import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(
    page_title="Excel for Managers | HRM & Pharma Analytics Studio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        .block-container { padding: 0rem; max-width: 100%; }
        header[data-testid="stHeader"] { display: none; }
    </style>
""", unsafe_allow_html=True)

html_code = Path("index.html").read_text(encoding="utf-8")
components.html(html_code, height=950, scrolling=True)
