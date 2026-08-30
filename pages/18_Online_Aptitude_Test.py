import streamlit as st

from aptitude_test import (
    QUESTIONS,
    get_random_questions
)
from database import save_aptitude_result   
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
    page_title="Online Aptitude Test",
    page_icon="📝",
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

st.title("📝 Online Aptitude Test")

category = st.selectbox(
    "Choose Aptitude Category",
    list(QUESTIONS.keys())
)

if (
    "aptitude_questions" not in st.session_state
    or st.session_state.get("aptitude_category") != category
):

    st.session_state.aptitude_questions = (
        get_random_questions(
            category,
            5
        )
    )

    st.session_state.aptitude_category = category


test_questions = st.session_state.aptitude_questions

st.write(
    "Test your aptitude skills and "
    "improve your placement preparation."
)


# =====================================
# Test Information
# =====================================

col1, col2, col3 = st.columns(3)

with col1:

    st.info("📝 5 Questions")

with col2:

    st.info("🎯 5 Marks")

with col3:

    st.info("⏱️ Practice Test")


st.divider()


# =====================================
# Initialize Answers
# =====================================

answers = []


# =====================================
# Questions
# =====================================

for i, question in enumerate(test_questions):
    st.subheader(
        f"Question {i + 1}"
    )

    st.write(
        question["question"]
    )

    selected_answer = st.radio(
        "Select your answer:",
        question["options"],
        key=f"question_{i}"
    )

    answers.append(selected_answer)

    st.divider()


# =====================================
# Submit Test
# =====================================

if st.button(
    "🚀 Submit Aptitude Test",
    type="primary"
):

    score = 0

    correct_answers = 0

    wrong_answers = 0


    # =================================
    # Evaluate Answers
    # =================================

    for i, question in enumerate(test_questions):

        if answers[i] == question["answer"]:

            score += 1

            correct_answers += 1

        else:

            wrong_answers += 1


    # =================================
    # Percentage
    # =================================

    percentage = (
        score / len(test_questions)
    ) * 100


    # =================================
    # Performance
    # =================================

    if percentage >= 80:

        performance = (
            "Excellent Performance 🎉"
        )

    elif percentage >= 60:

        performance = (
            "Good Performance 👍"
        )

    elif percentage >= 40:

        performance = (
            "Average Performance. "
            "Keep Practicing."
        )

    else:

        performance = (
            "Needs Improvement. "
            "Practice More."
        )

    # =================================
    # Save Result to Database
    # =================================

    save_aptitude_result(
        student_id,
        score,
        len(test_questions),
        percentage,
        correct_answers,
        wrong_answers,
        performance
    )


    # =================================
    # Display Result
    # =================================

    st.success(
        "🎉 Aptitude Test Completed!"
    )


    st.divider()

    st.subheader(
        "📊 Your Result"
    )


    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            "Score",
            f"{score}/{len(QUESTIONS)}"
        )


    with col2:

        st.metric(
            "Percentage",
            f"{percentage:.1f}%"
        )


    with col3:

        st.metric(
            "Correct",
            correct_answers
        )


    with col4:

        st.metric(
            "Wrong",
            wrong_answers
        )


    st.progress(
        int(percentage)
    )


    st.subheader(
        "💡 Performance"
    )

    st.info(performance)


    # =================================
    # Answer Review
    # =================================

    st.subheader(
        "📋 Answer Review"
    )


    for i, question in enumerate(test_questions):

        if answers[i] == question["answer"]:

            st.success(
                f"Question {i + 1}: Correct ✅"
            )

        else:

            st.error(
                f"Question {i + 1}: Wrong ❌"
            )

            st.write(
                f"Correct Answer: "
                f"**{question['answer']}**"
            )
if st.button("🔄 Start New Test"):

    st.session_state.aptitude_questions = (
        get_random_questions(
            category,
            5
        )
    )

    st.session_state.aptitude_category = category

    st.rerun()