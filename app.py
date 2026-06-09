import streamlit as st

from utils.session import initialize_session_state
from views.welcome import welcome_page
from views.login import login_page
from views.register import register_page
from views.dashboard import dashboard_page

st.set_page_config(
    page_title="HaHamama System",
    page_icon="🌱",
    layout="wide"
)

initialize_session_state()


st.markdown(
    """
    <style>
        [data-testid="stSidebarNav"] {
            display: none;
        }
    </style>
    """,
    unsafe_allow_html=True
)


if st.session_state.current_page == "welcome":
    welcome_page()

elif st.session_state.current_page == "login":
    login_page()

elif st.session_state.current_page == "register":
    register_page()

elif st.session_state.current_page == "dashboard":
    dashboard_page()