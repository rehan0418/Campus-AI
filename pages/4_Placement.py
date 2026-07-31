import streamlit as st
from predict import predict_placement
from predict import predict_placement, calculate_career_score
from database import save_prediction
import streamlit as st
from session import (
    is_logged_in,
    current_user,
    logout_user
)

if not is_logged_in():
    st.warning("Please login first.")
    st.stop()

user = current_user()

if user["role"] != "student":
    st.error("Access Denied")
    st.stop()

# Sidebar
st.sidebar.success("Logged in as")
st.sidebar.write(user["name"])
st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")
st.set_page_config(page_title="Placement Prediction", page_icon="🎯")

st.title("🎯 Placement Prediction")

st.write("Enter your academic details to check your placement readiness.")

cgpa = st.number_input("CGPA", 0.0, 10.0, 7.5)
attendance = st.number_input("Attendance (%)", 0, 100, 80)
backlogs = st.number_input("Backlogs", 0, 10, 0)

programming_skill = st.slider("Programming Skill", 1, 10, 7)
aptitude_score = st.slider("Aptitude Score", 0, 100, 70)
communication_skill = st.slider("Communication Skill", 1, 10, 7)
problem_solving_skill = st.slider("Problem Solving Skill", 1, 10, 7)

projects = st.number_input("Projects", 0, 10, 2)

internship = st.selectbox(
    "Internship",
    ["Yes", "No"]
)

certifications = st.number_input("Certifications", 0, 10, 1)
hackathons = st.number_input("Hackathons", 0, 10, 0)

if st.button("Predict Placement"):

    student = {
        "cgpa": cgpa,
        "attendance": attendance,
        "backlogs": backlogs,
        "programming_skill": programming_skill,
        "aptitude_score": aptitude_score,
        "communication_skill": communication_skill,
        "problem_solving_skill": problem_solving_skill,
        "projects": projects,
        "internship": internship,
        "certifications": certifications,
        "hackathons": hackathons
    }

    status, probability = predict_placement(student)
    career_score = calculate_career_score(student)

    recommended_role = "Software Developer"

    student_id = 1   # Temporary (later this will come from the logged-in user)

    save_prediction(
    student_id,
    probability,
    status,
    career_score,
    recommended_role
    )

    st.metric("Career Score", career_score) 

    if status == "Placed":
        st.success("🎉 Placement Ready")

    else:
        st.error("❌ Placement Not Ready")

    st.metric("Placement Probability", f"{probability:.2f}%")

    st.progress(min(int(probability), 100))