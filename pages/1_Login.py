import streamlit as st

from auth import login_user
from session import login_user as save_session

st.set_page_config(
    page_title="Login",
    page_icon="🔐"
)

st.title("🔐 Login")

email = st.text_input("Email")
password = st.text_input("Password", type="password")

if st.button("Login"):

    user = login_user(email, password)

    if user:

        # Save login session
        save_session(user)

        st.success(f"Welcome {user['name']} 🎉")

        # Redirect based on role
        if user["role"] == "student":
            st.switch_page("pages/3_Student_Dashboard.py")

        elif user["role"] == "faculty":
            st.switch_page("pages/8_Faculty_Dashboard.py")

        elif user["role"] == "admin":
            st.switch_page("pages/9_Admin_Dashboard.py")

    else:
        st.error("Invalid Email or Password")