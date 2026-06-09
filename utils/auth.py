import streamlit as st


def is_valid_id(farmer_id):
    return farmer_id.isdigit() and len(farmer_id) == 9


def logout_button():
    if st.button("Logout"):
        st.session_state.is_logged_in = False
        st.session_state.farmer_id = ""
        st.session_state.files_uploaded = False
        st.session_state.current_page = "welcome"
        st.rerun()