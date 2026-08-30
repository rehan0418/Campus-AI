import streamlit as st

from mock_interview import (
    QUESTIONS,
    evaluate_answer,
    get_random_questions
)

from database import save_mock_interview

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
    page_title="AI Mock Interview",
    page_icon="🤖",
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

st.title("🤖 AI Mock Interview")

st.write(
    "Practice random interview questions "
    "and get an automatic performance score."
)


# =====================================
# Select Track
# =====================================

track = st.selectbox(
    "Choose Interview Track",
    list(QUESTIONS.keys())
)


# =====================================
# Number of Questions
# =====================================

number_of_questions = st.slider(
    "Number of Questions",
    min_value=3,
    max_value=5,
    value=5
)


# =====================================
# Generate Random Questions
# =====================================

if st.button(
    "🎲 Generate Random Questions",
    type="primary"
):

    st.session_state.interview_questions = (
        get_random_questions(
            track,
            number_of_questions
        )
    )

    st.session_state.interview_track = track

    st.session_state.interview_generated = True


# =====================================
# Get Generated Questions
# =====================================

interview_questions = st.session_state.get(
    "interview_questions",
    []
)


# =====================================
# Questions
# =====================================

answers = []


if interview_questions:

    st.divider()

    st.subheader(
        f"🎯 {track} Interview"
    )

    st.info(
        f"{len(interview_questions)} random "
        "questions generated."
    )


    for i, q in enumerate(
        interview_questions
    ):

        st.subheader(
            f"Question {i + 1}"
        )

        st.write(
            q["question"]
        )

        ans = st.text_area(
            "Your Answer",
            key=f"answer_{i}"
        )

        answers.append(ans)


    # =================================
    # Submit Interview
    # =================================

    if st.button(
        "🚀 Submit Interview"
    ):

        total = 0

        strengths = []

        weaknesses = []


        # =================================
        # Evaluate Answers
        # =================================

        for ans, q in zip(
            answers,
            interview_questions
        ):

            marks = evaluate_answer(
                ans,
                q["keywords"]
            )

            total += marks


            if marks >= 60:

                strengths.append(
                    q["question"]
                )

            else:

                weaknesses.append(
                    q["question"]
                )


        # =================================
        # Final Score
        # =================================

        final_score = (
            total / len(interview_questions)
        )


        # =================================
        # Feedback
        # =================================

        if final_score >= 80:

            feedback = (
                "Excellent Interview Performance 🎉"
            )

        elif final_score >= 60:

            feedback = (
                "Good Performance. Keep Practicing."
            )

        else:

            feedback = (
                "Needs Improvement."
            )


        # =================================
        # Save Interview
        # =================================

        save_mock_interview(
            student_id,
            track,
            final_score,
            ", ".join(strengths),
            ", ".join(weaknesses),
            feedback
        )


        # =================================
        # Result
        # =================================

        st.success(
            "Interview Completed Successfully! 🎉"
        )


        st.metric(
            "Interview Score",
            f"{final_score:.1f}%"
        )


        st.write("### Feedback")

        st.info(feedback)


        st.write("### Strengths")

        if strengths:

            for s in strengths:

                st.success(s)

        else:

            st.info(
                "No major strengths detected."
            )


        st.write("### Areas to Improve")

        if weaknesses:

            for w in weaknesses:

                st.error(w)

        else:

            st.success(
                "Excellent! No major weaknesses."
            )