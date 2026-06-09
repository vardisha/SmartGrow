import streamlit as st
from utils.auth import is_valid_id


def register_page():

    st.markdown(
        """
        <style>
        .stApp {
            background-color: #F8FBF5;
        }

        .background-icon {
            position: fixed;
            top: 46%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 650px;
            opacity: 0.05;
            z-index: 0;
            pointer-events: none;
        }

        .register-title {
            text-align: center;
            font-size: 72px;
            font-weight: 900;
            color: #1B5E20;
            margin-top: -70px;
            margin-bottom: 25px;
            position: relative;
            z-index: 5;
        }

        div[data-testid="stForm"] {
            background-color: white;
            padding: 40px 70px;
            border-radius: 24px;
            border: 1px solid #E0E0E0;
            box-shadow: 0 10px 30px rgba(0,0,0,0.12);
            position: relative;
            z-index: 5;
        }

        label p {
            font-size: 22px !important;
            font-weight: 600 !important;
            color: #2F3542 !important;
        }

        input {
            font-size: 20px !important;
        }

        div.stFormSubmitButton {
            display: flex;
            justify-content: center;
            align-items: center;
        }

        div.stFormSubmitButton > button {
            width: 140px !important;
            height: 46px !important;
            border-radius: 14px !important;
            border: none !important;
            background-color: #2E7D32 !important;
            color: white !important;
        }

        div.stFormSubmitButton > button p {
            font-size: 16px !important;
            font-weight: 700 !important;
            color: white !important;
        }

        div.stFormSubmitButton > button:hover {
            background-color: #1B5E20 !important;
        }

        div.stButton > button {
            width: 110px !important;
            height: 46px !important;
            border-radius: 12px !important;
            border: 1px solid #DADCE0 !important;
            background-color: white !important;
            color: #3C4043 !important;
            box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important;
        }

        div.stButton > button p {
            font-size: 16px !important;
            font-weight: 600 !important;
            color: #3C4043 !important;
        }

        div.stButton > button:hover {
            background-color: #F8F9FA !important;
            border: 1px solid #C6C6C6 !important;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    st.markdown('<div class="background-icon">🌱</div>', unsafe_allow_html=True)

    back_col, _, _ = st.columns([0.15, 0.7, 0.15])

    with back_col:
        st.markdown('<div class="back-button-container">', unsafe_allow_html=True)
        if st.button("⬅ Back"):
            st.session_state.current_page = "welcome"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    st.markdown('<div class="register-title">Register</div>', unsafe_allow_html=True)

    left_space, center_col, right_space = st.columns([0.6, 1.8, 0.6])

    with center_col:
        with st.form("register_form"):
            name = st.text_input(
                "Full Name",
                placeholder="Enter your full name"
            )

            farmer_id = st.text_input(
                "Farmer ID",
                placeholder="Enter 9-digit ID number"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Create a password"
            )

            uploaded_file = st.file_uploader(
                "Upload your farm Excel file",
                type=["xlsx"]
            )

            submitted = st.form_submit_button("Register")

        if submitted:
            farmer_id = farmer_id.strip()

            if not is_valid_id(farmer_id):
                st.error("Invalid ID. Must be 9 digits.")
                return

            if uploaded_file is None:
                st.error("Please upload your Excel file.")
                return

            file_path = f"data/{farmer_id}.xlsx"

            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            st.success("Registration successful!")

            st.session_state.farmer_id = farmer_id
            st.session_state.is_logged_in = True
            st.session_state.current_page = "dashboard"

            st.rerun()