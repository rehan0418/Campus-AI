import streamlit as st
import pandas as pd
import plotly.express as px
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

if user["role"] != "faculty":
    st.error("Faculty Login Required")
    st.stop()

st.sidebar.success("Logged in as")
st.sidebar.write(user["name"])
st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")

from database import (
    get_all_students,
    get_prediction_statistics,
    get_all_mock_interviews
)

st.set_page_config(
    page_title="Faculty Dashboard",
    page_icon="👨‍🏫",
    layout="wide"
)

st.title("👨‍🏫 Faculty Dashboard")
st.markdown("---")

# =========================
# Statistics
# =========================

students = get_all_students()
stats = get_prediction_statistics()
interviews = get_all_mock_interviews()

total_students = len(students)
total_predictions = stats[0] if stats and stats[0] else 0
average_score = round(stats[1], 2) if stats and stats[1] else 0
average_probability = round(stats[2], 2) if stats and stats[2] else 0

c1, c2, c3, c4 = st.columns(4)

c1.metric("Students", total_students)
c2.metric("Predictions", total_predictions)
c3.metric("Career Score", average_score)
c4.metric("Placement %", average_probability)

st.markdown("---")

# =========================
# Registered Students
# =========================

st.subheader("👨‍🎓 Registered Students")

if students:

    df = pd.DataFrame(
        students,
        columns=[
            "ID",
            "Name",
            "Email",
            "Role"
        ]
    )

    search = st.text_input("Search Student")

    if search:
        df = df[
            df["Name"].str.contains(search, case=False)
        ]

    st.dataframe(
        df,
        use_container_width=True
    )

    csv = df.to_csv(index=False).encode()

    st.download_button(
        "📥 Download Student List",
        csv,
        "students.csv",
        "text/csv"
    )

else:
    st.info("No students registered.")

st.markdown("---")

# =========================
# Mock Interview Results
# =========================

st.subheader("🤖 Mock Interview Results")

if interviews:

    interview_df = pd.DataFrame(
        interviews,
        columns=[
            "Student ID",
            "Track",
            "Score",
            "Feedback",
            "Date"
        ]
    )

    st.dataframe(
        interview_df,
        use_container_width=True
    )

    fig = px.bar(
        interview_df,
        x="Student ID",
        y="Score",
        color="Track",
        title="Interview Scores"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    csv = interview_df.to_csv(index=False).encode()

    st.download_button(
        "📥 Download Interview Report",
        csv,
        "mock_interviews.csv",
        "text/csv"
    )

else:
    st.info("No interview data found.")

st.markdown("---")

# =========================
# Placement Analytics
# =========================

st.subheader("📊 Placement Analytics")

analytics = pd.DataFrame(
    {
        "Category": [
            "Students",
            "Predictions"
        ],
        "Count": [
            total_students,
            total_predictions
        ]
    }
)

chart = px.pie(
    analytics,
    values="Count",
    names="Category",
    title="Overall Analytics"
)

st.plotly_chart(
    chart,
    use_container_width=True
)