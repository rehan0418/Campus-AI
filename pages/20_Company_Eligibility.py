import streamlit as st

from company_eligibility import (
    COMPANIES,
    check_eligibility
)

from database import get_student_profile
from session import (
    is_logged_in,
    current_user,
    logout_user
)


# =====================================
# Login Check
# =====================================

if not is_logged_in():

    st.warning("Please login first.")
    st.stop()


user = current_user()


# =====================================
# Student Access
# =====================================

if user["role"] != "student":

    st.error("Access Denied")
    st.stop()


# =====================================
# Student ID
# =====================================

student_id = user["id"]


# =====================================
# Page Settings
# =====================================

st.set_page_config(
    page_title="Company Eligibility",
    page_icon="🏢",
    layout="wide"
)


# =====================================
# Sidebar
# =====================================

st.sidebar.success("Logged in as")

st.sidebar.write(user["name"])

st.sidebar.write(
    user["role"].upper()
)


if st.sidebar.button("Logout"):

    logout_user()

    st.switch_page(
        "pages/1_Login.py"
    )


# =====================================
# Title
# =====================================

st.title("🏢 Company Eligibility Checker")

st.write(
    "Check whether you are eligible for "
    "different companies based on your skills "
    "and academic profile."
)


# =====================================
# Select Company
# =====================================

company = st.selectbox(
    "Select Company",
    list(COMPANIES.keys())
)


st.divider()


# =====================================
# Get Student Profile
# =====================================

student = get_student_profile(user["id"])


if student is None:

    st.error(
        "❌ Student profile not found."
    )

    st.info(
        "Please complete your student "
        "registration/profile first."
    )

    st.stop()


# =====================================
# Display Student Profile
# =====================================

st.subheader("👨‍🎓 Your Profile")


col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "CGPA",
        f"{student['cgpa']:.2f}"
    )


with col2:

    st.metric(
        "Backlogs",
        student["backlogs"]
    )


with col3:

    st.metric(
        "Programming",
        f"{student['programming_skill']}/10"
    )


with col4:

    st.metric(
        "Communication",
        f"{student['communication_skill']}/10"
    )


# =====================================
# Check Button
# =====================================

if st.button(
    "🔍 Check Eligibility",
    type="primary"
):

    eligible, conditions = check_eligibility(
        student,
        company
    )


    # =================================
    # Result
    # =================================

    if eligible:

        st.success(
            f"🎉 You are eligible for {company}!"
        )

    else:

        st.error(
            f"❌ You are currently not eligible "
            f"for {company}."
        )


    st.divider()


    # =================================
    # Requirements
    # =================================

    st.subheader(
        f"📋 {company} Requirements"
    )


    for condition in conditions:

        if condition["status"]:

            st.success(
                "✔ " + condition["requirement"]
            )

        else:

            st.error(
                "✘ " + condition["requirement"]
            )