"""
"""
import re

import streamlit as st

from core.ui import setup_page
from core.database import init_db, add_ticket
from core.guardrail import check_attack
from config import ATTACK_THRESHOLD, COMPANY_NAME

setup_page("Submit Ticket", icon="📝")
init_db()

st.title("📝 Submit a Support Ticket")
st.caption(f"{COMPANY_NAME} Customer Support")

tab_type, tab_speak = st.tabs(["⌨️ Type Complaint", "🎤 Speak Complaint"])

with tab_type:
    with st.form("ticket_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        name = col1.text_input("Your Name")
        email = col2.text_input("Email")
        text = st.text_area("Describe your issue", height=160,
                            placeholder="e.g. My refund has not arrived in 10 days. Order #4521.")
        submitted = st.form_submit_button("Submit Ticket", type="primary")

    if submitted:
        # 1) Basic checks
        if not name.strip() or not text.strip():
            st.warning("Please enter your name and describe your issue.")
        elif email and not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            st.warning("Please enter a valid email address.")
        else:
            # 2) Security check (abhi dummy)
            score = check_attack(text)

            if score >= ATTACK_THRESHOLD:
                # Attack: save as Blocked, customer ko simple warning
                add_ticket(name, email, text, source="text",
                           attack_score=score, status="Blocked")
                st.error("⚠️ Your message could not be processed. Please rephrase your complaint.")
            else:
                ticket_id = add_ticket(name, email, text, source="text",
                                       attack_score=score, status="Pending")
                st.success(f"✅ Ticket #{ticket_id} submitted! Our support team will reply soon.")

with tab_speak:
        st.info("🎤 Voice complaints are coming soon.")