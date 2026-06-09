import streamlit as st


def welcome_page():
    st.markdown(
        """
        <style>
        .main {
            background: linear-gradient(135deg, #F1F8E9 0%, #FFFFFF 50%, #E8F5E9 100%);
        }

        .title {
            text-align: center;
            font-size: 69px;
            font-weight: 800;
            color: #1B5E20;
            margin-bottom: 10px;
        }

        .subtitle {
            text-align: center;
            font-size: 24px;
            color: #4E5D4F;
            margin-bottom: 30px;
        }

        .description {
            text-align: center;
            font-size: 18px;
            color: #5F6F61;
            max-width: 750px;
            margin: auto;
            margin-bottom: 50px;
        }

        .card {
            background-color: white;
            padding: 25px;
            border-radius: 20px;
            text-align: center;
            box-shadow: 0 6px 16px rgba(0,0,0,0.08);
            border: 1px solid #E0E0E0;
            min-height: 160px;
        }

        .card-title {
            font-size: 20px;
            font-weight: 700;
            color: #2E7D32;
            margin-bottom: 10px;
        }

        .card-text {
            font-size: 16px;
            color: #5F6F61;
        }

        div.stButton > button {
            width: 180px !important;
            height: 60px !important;
            border-radius: 14px !important;
            border: none !important;
            background-color: #2E7D32 !important;
            color: white !important;
        }

        div.stButton > button p {
            font-size: 21px !important;
            font-weight: 800 !important;
            color: white !important;
        }

        div.stButton > button:hover {
            background-color: #1B5E20;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    # כותרת
    st.markdown('<div class="title">SmartGrow 🌱</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Smart Growing Structures Decision Support System</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="description">A simple and practical dashboard that helps farmers manage growing structures, track operations and make better decisions.</div>',
        unsafe_allow_html=True
    )

    # כרטיסים
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">Structures Overview</div>
                <div class="card-text">View all your growing units and plots in one clear dashboard.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">Track Operations</div>
                <div class="card-text">Monitor irrigation, spraying and daily activities easily.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="card">
                <div class="card-title">Smart Decisions</div>
                <div class="card-text">Get alerts and insights to improve farm performance.</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")
    st.write("")

    # כפתורים
    st.write("")
    

    left_space, login_col, middle_space, register_col, right_space = st.columns([2,1,0.3,1,2])

    with login_col:
        if st.button("Login"):
            st.session_state.current_page = "login"
            st.rerun()

    with register_col:
        if st.button("Register"):
            st.session_state.current_page = "register"
            st.rerun()
