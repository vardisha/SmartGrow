import streamlit as st
def initialize_session_state():
    if "is_logged_in" not in st.session_state:
        st.session_state.is_logged_in = False

    if "farmer_id" not in st.session_state:
        st.session_state.farmer_id = ""

    if "files_uploaded" not in st.session_state:
        st.session_state.files_uploaded = False

    if "current_page" not in st.session_state:
        st.session_state.current_page = "welcome"