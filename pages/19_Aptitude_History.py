import streamlit as st

from database import get_aptitude_history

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
    page_title="Aptitude History",
    page_icon="📊",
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

st.title("📊 Aptitude Test History")

st.write(
    "Track your aptitude test performance "
    "and monitor your placement preparation."
)


# =====================================
# Get History
# =====================================

results = get_aptitude_history(student_id)


# =====================================
# No Results
# =====================================

if not results:

    st.info(
        "📝 You have not completed any aptitude "
        "tests yet."
    )

    st.write(
        "Go to **Online Aptitude Test** "
        "to take your first test."
    )

    st.stop()


# =====================================
# Calculate Statistics
# =====================================

total_attempts = len(results)

percentages = [
    result[3]
    for result in results
]

best_percentage = max(percentages)

average_percentage = (
    sum(percentages) / len(percentages)
)

latest_percentage = percentages[0]


# =====================================
# Statistics
# =====================================

st.subheader("📈 Your Performance")


col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Total Attempts",
        total_attempts
    )


with col2:

    st.metric(
        "Best Score",
        f"{best_percentage:.1f}%"
    )


with col3:

    st.metric(
        "Average Score",
        f"{average_percentage:.1f}%"
    )


with col4:

    st.metric(
        "Latest Score",
        f"{latest_percentage:.1f}%"
    )


st.divider()


# =====================================
# Progress Chart
# =====================================

st.subheader("📊 Score Progress")


chart_data = []

for i, result in enumerate(
    reversed(results),
    start=1
):

    chart_data.append({
        "Attempt": f"Attempt {i}",
        "Percentage": result[3]
    })


st.line_chart(
    {
        item["Attempt"]: item["Percentage"]
        for item in chart_data
    }
)


# =====================================
# Test History
# =====================================

st.subheader("📋 Test History")


for index, result in enumerate(
    results,
    start=1
):

    (
        result_id,
        score,
        total_questions,
        percentage,
        correct_answers,
        wrong_answers,
        performance,
        test_date
    ) = result


    with st.expander(
        f"Attempt {index} — "
        f"{percentage:.1f}%"
    ):

        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Score",
                f"{score}/{total_questions}"
            )


        with col2:

            st.metric(
                "Correct",
                correct_answers
            )


        with col3:

            st.metric(
                "Wrong",
                wrong_answers
            )


        st.write(
            f"**Performance:** {performance}"
        )


        st.write(
            f"**Date:** {test_date}"
        )


# =====================================
# Overall Performance
# =====================================

st.divider()

st.subheader(
    "🎯 Overall Performance"
)


if best_percentage >= 80:

    st.success(
        "Excellent! Your aptitude preparation "
        "is strong. Keep practicing regularly. 🎉"
    )

elif best_percentage >= 60:

    st.info(
        "Good progress! Continue practicing "
        "to improve your aptitude score. 👍"
    )

else:

    st.warning(
        "You need more aptitude practice. "
        "Focus on weak topics and attempt "
        "tests regularly."
    )