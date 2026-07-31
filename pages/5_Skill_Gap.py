import streamlit as st
from recommendation_engine import generate_recommendations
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
st.set_page_config(
    page_title="Skill Gap Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Skill Gap Analyzer")

st.write("Enter your latest details.")

cgpa = st.number_input("CGPA", 0.0, 10.0, 7.5)

communication_skill = st.slider(
    "Communication Skill",
    1,
    10,
    7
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

projects = st.number_input(
    "Projects",
    0,
    10,
    1
)

internship = st.selectbox(
    "Internship",
    ["Yes", "No"]
)

certifications = st.number_input(
    "Certifications",
    0,
    10,
    0
)

hackathons = st.number_input(
    "Hackathons",
    0,
    10,
    0
)

backlogs = st.number_input(
    "Backlogs",
    0,
    10,
    0
)

if st.button("Analyze"):

    student = {
        "cgpa": cgpa,
        "communication_skill": communication_skill,
        "programming_skill": programming_skill,
        "aptitude_score": aptitude_score,
        "projects": projects,
        "internship": internship,
        "certifications": certifications,
        "hackathons": hackathons,
        "backlogs": backlogs
    }

    recommendations = generate_recommendations(student)

    if recommendations:

        st.subheader("Recommendations")

        for rec in recommendations:

            if rec["priority"] == "High":
                st.error(
                    f"🔴 {rec['title']}\n\n{rec['description']}"
                )

            elif rec["priority"] == "Medium":
                st.warning(
                    f"🟠 {rec['title']}\n\n{rec['description']}"
                )

            else:
                st.info(
                    f"🔵 {rec['title']}\n\n{rec['description']}"
                )

    else:
        st.success("🎉 Excellent! No major skill gaps found.")