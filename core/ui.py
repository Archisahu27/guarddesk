
import streamlit as st

BASE_FONT = 18  # px


def setup_page(title, icon="🛡️"):
    st.set_page_config(page_title=f"{title} | GuardDesk", page_icon=icon, layout="wide")
    st.markdown(
        f"""
        <style>
        html, body, [class*="st-"], p, li, label, input, textarea {{
            font-size: {BASE_FONT}px !important;
        }}
        h1, h1 *, [data-testid="stHeading"] h1, [data-testid="stHeading"] h1 * {{ font-size: 2.2rem !important; font-weight: 700 !important; }}
        h2, h2 *, [data-testid="stHeading"] h2, [data-testid="stHeading"] h2 * {{ font-size: 1.6rem !important; font-weight: 600 !important; }}
        h3, h3 *, [data-testid="stHeading"] h3, [data-testid="stHeading"] h3 * {{ font-size: 1.35rem !important; font-weight: 600 !important; }}
        h4, h4 *, [data-testid="stHeading"] h4, [data-testid="stHeading"] h4 * {{ font-size: 1.2rem !important; font-weight: 600 !important; }}
        .block-container {{
            padding-top: 1.5rem; padding-bottom: 1rem; max-width: 1300px;
        }}
        [data-testid="stMetricValue"], [data-testid="stMetricValue"] * {{
            font-size: 2.4rem !important; font-weight: 700 !important;
        }}
        [data-testid="stMetric"] {{
            background: #FFFFFF; border: 1px solid #E5E7EB; border-radius: 12px; padding: 14px 18px;
        }}
        table {{ font-size: 17px !important; }}
        #MainMenu, footer {{ visibility: hidden; }}
        </style>
        """,
        unsafe_allow_html=True,
    )
