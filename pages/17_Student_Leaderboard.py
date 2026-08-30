import streamlit as st
import pandas as pd

from database import get_student_leaderboard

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
# Role Check
# =====================================

if user["role"] not in [
    "student",
    "faculty",
    "admin"
]:

    st.error("Access Denied")
    st.stop()


# =====================================
# Page Settings
# =====================================

st.set_page_config(
    page_title="Student Leaderboard",
    page_icon="🏆",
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

st.title("🏆 Student Leaderboard")

st.write(
    "Students are ranked according to "
    "Career Score, Mock Interview Score "
    "and Placement Probability."
)


# =====================================
# Get Data
# =====================================

data = get_student_leaderboard()


if not data:

    st.info(
        "No student leaderboard data available."
    )

    st.stop()


# =====================================
# Top 3
# =====================================

st.divider()

st.subheader("🥇 Top Students")


columns = st.columns(
    min(len(data), 3)
)


for i in range(
    min(len(data), 3)
):

    student = data[i]

    with columns[i]:

        if i == 0:
            st.success("🥇 Rank 1")

        elif i == 1:
            st.info("🥈 Rank 2")

        else:
            st.warning("🥉 Rank 3")

        st.subheader(
            student["name"]
        )

        st.metric(
            "Overall Score",
            f"{student['overall_score']}"
        )


# =====================================
# Complete Leaderboard
# =====================================

st.divider()

st.subheader(
    "📊 Complete Ranking"
)


table_data = []


for student in data:

    table_data.append({

        "Rank":
            student["rank"],

        "Student":
            student["name"],

        "Career Score":
            student["career_score"],

        "Mock Interview":
            student["mock_score"],

        "Placement Probability":
            student[
                "placement_probability"
            ],

        "Overall Score":
            student["overall_score"]

    })


df = pd.DataFrame(
    table_data
)


st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)


# =====================================
# Current Student
# =====================================

st.divider()

st.subheader(
    "🎯 Your Ranking"
)


my_student = None


for student in data:

    if student["student_id"] == user["id"]:

        my_student = student
        break


if my_student:

    c1, c2, c3, c4 = st.columns(4)

    with c1:

        st.metric(
            "Your Rank",
            f"#{my_student['rank']}"
        )

    with c2:

        st.metric(
            "Career Score",
            my_student[
                "career_score"
            ]
        )

    with c3:

        st.metric(
            "Mock Interview",
            my_student[
                "mock_score"
            ]
        )

    with c4:

        st.metric(
            "Overall Score",
            my_student[
                "overall_score"
            ]
        )

else:

    st.warning(
        "Your leaderboard data is not available yet."
    )


# =====================================
# Scoring System
# =====================================

st.divider()

st.subheader(
    "ℹ️ How Ranking Works"
)


st.write("""
### Overall Score

🎯 Career Score → **40%**

🤖 Mock Interview Score → **30%**

📈 Placement Probability → **30%**
""")


st.info(
    "Higher Overall Score = Higher Rank 🏆"
)