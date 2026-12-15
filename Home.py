"""
Home.py - App ki main file. Chalane ke liye terminal mein:
    streamlit run Home.py
"""
import streamlit as st

from core.ui import setup_page
from core.database import init_db, get_summary
from config import COMPANY_NAME

setup_page("Home")
init_db()

st.title("🛡️ GuardDesk")
st.subheader("Secure AI Customer Support System")
st.write(
    f"Demo company: **{COMPANY_NAME}**. Every complaint (text or voice) first passes a security check, "
    "then gets a category and priority. A reply is drafted from the company FAQ, fact-checked and "
    "PII-masked, and is sent only after a support agent approves it."
)

s = get_summary()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Tickets", s["total"])
c2.metric("Voice Tickets", s["voice"])
c3.metric("Blocked Attacks", s["blocked"])
c4.metric("Pending Review", s["pending"])

st.divider()
st.markdown("#### Pipeline")
st.markdown(
    "Ticket → **Security Check** → **Category + Priority** → **FAQ Search + AI Draft** → "
    "**Fact Check** → **PII Masking** → **Agent Approval**"
)
st.info("👈 Open **Submit Ticket** from the left sidebar to send a complaint.")