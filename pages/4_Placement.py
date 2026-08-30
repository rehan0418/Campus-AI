import streamlit as st

from predict import (
    predict_placement,
    calculate_career_score
)

from database import (
    save_prediction,
    update_student_profile
)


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
# Student Access Only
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
    page_title="Placement Prediction",
    page_icon="🎯",
    layout="wide"
)


# =====================================
# Sidebar
# =====================================

st.sidebar.success("Logged in as")

st.sidebar.write(
    user["name"]
)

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

st.title("🎯 Placement Prediction")

st.write(
    "Enter your academic details "
    "to check your placement readiness."
)


# =====================================
# Student Details
# =====================================

cgpa = st.number_input(
    "CGPA",
    0.0,
    10.0,
    7.5
)


attendance = st.number_input(
    "Attendance (%)",
    0,
    100,
    80
)


backlogs = st.number_input(
    "Backlogs",
    0,
    10,
    0
)


programming_skill = st.slider(
    "Programming Skill",
    1,
    10,
    7
)


aptitude_score = st.slider(
    "Aptitude Score",
    0,
    100,
    70
)


communication_skill = st.slider(
    "Communication Skill",
    1,
    10,
    7
)


problem_solving_skill = st.slider(
    "Problem Solving Skill",
    1,
    10,
    7
)


projects = st.number_input(
    "Projects",
    0,
    10,
    2
)


internship = st.selectbox(
    "Internship",
    ["Yes", "No"]
)


certifications = st.number_input(
    "Certifications",
    0,
    10,
    1
)


hackathons = st.number_input(
    "Hackathons",
    0,
    10,
    0
)


# =====================================
# Predict Placement
# =====================================

if st.button("Predict Placement"):

    student = {

        "cgpa": cgpa,

        "attendance": attendance,

        "backlogs": backlogs,

        "programming_skill":
            programming_skill,

        "aptitude_score":
            aptitude_score,

        "communication_skill":
            communication_skill,

        "problem_solving_skill":
            problem_solving_skill,

        "projects": projects,

        "internship": internship,

        "certifications":
            certifications,

        "hackathons": hackathons
    }


    # =================================
    # Prediction
    # =================================

    status, probability = (
        predict_placement(student)
    )


    career_score = (
        calculate_career_score(student)
    )

    update_student_profile(
        user["id"],
        cgpa,
        attendance,
        backlogs,
        programming_skill,
        communication_skill,
        aptitude_score,
        problem_solving_skill,
        projects,
        internship,
        certifications,
        hackathons
    )


    # =================================
    # Recommended Role
    # =================================

    recommended_role = (
        "Software Developer"
    )


    # =================================
    # Save Prediction
    # =================================

    save_prediction(

        student_id,

        probability,

        status,

        career_score,

        recommended_role

    )

    


    # =================================
    # Display Results
    # =================================

    st.success(
        "Placement Prediction Generated! 🎉"
    )


    st.metric(
        "Career Score",
        f"{career_score:.1f}"
    )


    if status == "Placed":

        st.success(
            "🎉 Placement Ready"
        )

    else:

        st.error(
            "❌ Placement Not Ready"
        )


    st.metric(
        "Placement Probability",
        f"{probability:.2f}%"
    )


    st.progress(
        min(
            int(probability),
            100
        )
    )
