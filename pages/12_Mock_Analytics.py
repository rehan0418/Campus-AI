import streamlit as st
import pandas as pd
import plotly.express as px

from session import (
    is_logged_in,
    current_user,
    logout_user
)

from database import get_all_mock_interviews

# ---------------- Login Check ----------------

if not is_logged_in():
    st.warning("Please login first.")
    st.stop()

user = current_user()

if user["role"] not in ["faculty", "admin"]:
    st.error("Access Denied")
    st.stop()

# ---------------- Page ----------------

st.set_page_config(
    page_title="Mock Interview Analytics",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Mock Interview Analytics")

# ---------------- Sidebar ----------------

st.sidebar.success("Logged in as")
st.sidebar.write(user["name"])
st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")

# ---------------- Data ----------------

records = get_all_mock_interviews()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "Student Name",
            "Student ID",
            "Track",
            "Score",
            "Feedback",
            "Interview Date"
        ]
    )

    # ---------- Dashboard Cards ----------

    total = len(df)
    average = round(df["Score"].mean(), 2)
    highest = df["Score"].max()
    lowest = df["Score"].min()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Interviews", total)
    c2.metric("Average Score", average)
    c3.metric("Highest Score", highest)
    c4.metric("Lowest Score", lowest)

    st.divider()

    # ---------- Search ----------

    search = st.text_input("🔍 Search Student")

    if search:
        df = df[df["Student Name"].str.contains(search, case=False)]

    st.dataframe(df, use_container_width=True)

    st.divider()

    # ---------- Top Students ----------

    st.subheader("🏆 Top Performing Students")

    top = df.sort_values(
        by="Score",
        ascending=False
    ).head(5)

    st.dataframe(top, use_container_width=True)

    st.divider()

    # ---------- Bar Chart ----------

    st.subheader("📊 Interview Scores")

    fig = px.bar(
        df,
        x="Student Name",
        y="Score",
        color="Track"
    )

    st.plotly_chart(fig, use_container_width=True)

    # ---------- Pie Chart ----------

    st.subheader("🥧 Interview Track Distribution")

    pie = px.pie(
        df,
        names="Track"
    )

    st.plotly_chart(pie, use_container_width=True)

    # ---------- Line Chart ----------

    st.subheader("📈 Interview Score Trend")

    line = px.line(
        df,
        x="Interview Date",
        y="Score",
        markers=True
    )

    st.plotly_chart(line, use_container_width=True)

    st.divider()

    # ---------- Track Statistics ----------

    st.subheader("📚 Track-wise Average Scores")

    track_avg = (
        df.groupby("Track")["Score"]
        .mean()
        .reset_index()
    )

    fig2 = px.bar(
        track_avg,
        x="Track",
        y="Score",
        color="Track",
        text_auto=".2f"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.divider()

    # ---------- CSV ----------

    csv = df.to_csv(index=False).encode()

    st.download_button(
        "📥 Download Interview Report",
        csv,
        "mock_interview_report.csv",
        "text/csv"
    )

else:
    st.info("No interview records available.")