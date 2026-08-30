import streamlit as st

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

if user["role"] != "student":
    st.error("Access Denied")
    st.stop()


# =====================================
# Page Settings
# =====================================

st.set_page_config(
    page_title="Placement Roadmap",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Personalized Placement Roadmap")

st.write(
    "Your roadmap is generated according to your current skills "
    "and placement preparation."
)


# =====================================
# Sidebar
# =====================================

st.sidebar.success("Logged in as")

st.sidebar.write(user["name"])

st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):

    logout_user()

    st.switch_page("pages/1_Login.py")


# =====================================
# Get Student Data
# =====================================

student = get_student_profile(user["id"])


if student is None:

    st.warning(
        "Student profile not found. "
        "Please complete your student registration first."
    )

    st.stop()


# =====================================
# Student Overview
# =====================================

st.divider()

st.subheader("👨‍🎓 Student Overview")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "CGPA",
        student["cgpa"]
    )

with c2:
    st.metric(
        "Programming",
        f"{student['programming_skill']}/10"
    )

with c3:
    st.metric(
        "Aptitude",
        f"{student['aptitude']}/10"
    )

with c4:
    st.metric(
        "Communication",
        f"{student['communication_skill']}/10"
    )


# =====================================
# Identify Weak Areas
# =====================================

weak_areas = []

if student["programming_skill"] < 6:
    weak_areas.append("Programming")

if student["communication_skill"] < 6:
    weak_areas.append("Communication")

if student["aptitude"] < 6:
    weak_areas.append("Aptitude")

if student["problem_solving"] < 6:
    weak_areas.append("Problem Solving")

if student["projects"] < 2:
    weak_areas.append("Projects")

if student["internship"] == "No":
    weak_areas.append("Internship")

if student["certifications"] == 0:
    weak_areas.append("Certifications")

if student["backlogs"] > 0:
    weak_areas.append("Backlogs")


# =====================================
# Personalized Focus
# =====================================

st.divider()

st.subheader("🎯 Your Current Focus")

if weak_areas:

    st.warning(
        "Focus areas: " +
        ", ".join(weak_areas)
    )

else:

    st.success(
        "Excellent! Your basic placement profile is strong."
    )


# =====================================
# Week 1
# =====================================

st.divider()

st.subheader("📅 Week 1 — Programming")

if student["programming_skill"] < 6:

    st.warning("Your programming skill needs improvement.")

    st.write("✔ Revise Python fundamentals")
    st.write("✔ Practice variables, loops and functions")
    st.write("✔ Learn OOP concepts")
    st.write("✔ Solve 5 coding problems daily")

else:

    st.success("Programming skill is good.")

    st.write("✔ Practice advanced Python")
    st.write("✔ Solve DSA problems")
    st.write("✔ Build one programming project")


# =====================================
# Week 2
# =====================================

st.divider()

st.subheader("📅 Week 2 — SQL & Aptitude")

if student["aptitude"] < 6:

    st.warning("Improve your aptitude skills.")

    st.write("✔ Quantitative Aptitude")
    st.write("✔ Logical Reasoning")
    st.write("✔ Verbal Ability")
    st.write("✔ Practice 30 minutes daily")

else:

    st.success("Aptitude skill is good.")

    st.write("✔ Solve placement-level aptitude")
    st.write("✔ Practice previous company questions")


st.write("")

st.write("🗄️ SQL Preparation")

st.write("✔ SELECT")
st.write("✔ WHERE")
st.write("✔ GROUP BY")
st.write("✔ JOIN")
st.write("✔ Subqueries")


# =====================================
# Week 3
# =====================================

st.divider()

st.subheader("📅 Week 3 — Projects & Communication")

if student["projects"] < 2:

    st.warning("Build more projects.")

    st.write("✔ Complete at least one real-world project")
    st.write("✔ Upload project to GitHub")
    st.write("✔ Prepare project explanation")

else:

    st.success("Good project experience.")

    st.write("✔ Improve existing projects")
    st.write("✔ Prepare technical project questions")


if student["communication_skill"] < 6:

    st.warning("Improve communication skills.")

    st.write("✔ Practice self-introduction")
    st.write("✔ Practice speaking for 10 minutes daily")
    st.write("✔ Practice group discussion")


# =====================================
# Week 4
# =====================================

st.divider()

st.subheader("📅 Week 4 — Mock Interview")

st.write("🎤 Technical Interview")

st.write("✔ Revise programming fundamentals")
st.write("✔ Revise DBMS")
st.write("✔ Revise OOP")
st.write("✔ Revise basic Machine Learning")


st.write("")

st.write("👔 HR Interview")

st.write("✔ Tell me about yourself")
st.write("✔ What are your strengths?")
st.write("✔ What are your weaknesses?")
st.write("✔ Why should we hire you?")


st.write("")

st.write("🤖 AI Mock Interview")

st.write("✔ Complete at least 2 mock interviews")
st.write("✔ Review your score")
st.write("✔ Improve weak areas")


# =====================================
# Extra Recommendations
# =====================================

st.divider()

st.subheader("💡 Additional Recommendations")

if student["internship"] == "No":

    st.warning(
        "🏢 Complete at least one internship."
    )

if student["certifications"] == 0:

    st.warning(
        "📜 Complete at least one industry certification."
    )

if student["hackathons"] == 0:

    st.info(
        "🏆 Participate in a hackathon."
    )

if student["backlogs"] > 0:

    st.error(
        "⚠️ Clear your academic backlogs."
    )


# =====================================
# Final Message
# =====================================

st.divider()

st.subheader("🚀 Final Goal")

st.success(
    "Complete this 4-week roadmap and regularly use "
    "the AI Mock Interview, Resume Analyzer and Career Chatbot "
    "to improve your placement readiness."
)