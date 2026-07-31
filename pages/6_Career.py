import streamlit as st
from recommendation_engine import recommend_career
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
    page_title="Career Recommendation",
    page_icon="💼",
    layout="wide"
)

st.title("💼 Career Recommendation")

st.write("Enter your skills to discover suitable career paths.")

programming_skill = st.slider("Programming Skill", 1, 10, 7)
communication_skill = st.slider("Communication Skill", 1, 10, 7)
aptitude_score = st.slider("Aptitude Score", 0, 100, 70)
problem_solving_skill = st.slider("Problem Solving Skill", 1, 10, 7)

if st.button("Recommend Career"):

    student = {
        "programming_skill": programming_skill,
        "communication_skill": communication_skill,
        "aptitude_score": aptitude_score,
        "problem_solving_skill": problem_solving_skill
    }

    careers = recommend_career(student)

    st.success("Recommended Career Paths")

    for career in careers:

        st.subheader("💼 " + career["role"])

        st.write("### Recommended Skills")

        for skill in career["skills"]:
            st.write("✔", skill)

        st.markdown("---")