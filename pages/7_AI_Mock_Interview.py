import streamlit as st

from mock_interview import QUESTIONS, evaluate_answer
from database import save_mock_interview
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

st.title("🤖 AI Mock Interview")

track = st.selectbox(
    "Choose Interview Track",
    list(QUESTIONS.keys())
)

answers = []

for i, q in enumerate(QUESTIONS[track]):

    st.subheader(f"Question {i+1}")

    st.write(q["question"])

    ans = st.text_area(
        "Your Answer",
        key=i
    )

    answers.append(ans)

if st.button("Submit Interview"):

    total = 0

    strengths = []

    weaknesses = []

    for ans, q in zip(answers, QUESTIONS[track]):

        marks = evaluate_answer(
            ans,
            q["keywords"]
        )

        total += marks

        if marks >= 60:
            strengths.append(q["question"])
        else:
            weaknesses.append(q["question"])

    final_score = total / len(QUESTIONS[track])

    if final_score >= 80:
        feedback = "Excellent Interview Performance 🎉"

    elif final_score >= 60:
        feedback = "Good Performance. Keep Practicing."

    else:
        feedback = "Needs Improvement."

    student_id = 1

    save_mock_interview(
        student_id,
        track,
        final_score,
        ", ".join(strengths),
        ", ".join(weaknesses),
        feedback
    )

    st.success("Interview Completed")

    st.metric("Interview Score", f"{final_score:.1f}%")

    st.write("### Feedback")
    st.info(feedback)

    st.write("### Strengths")
    for s in strengths:
        st.success(s)

    st.write("### Areas to Improve")
    for w in weaknesses:
        st.error(w)