import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from report_generator import generate_student_report
from database import get_latest_prediction

from database import get_predictions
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
    page_title="Student Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Dashboard")
st.markdown("---")

# Temporary student id
# Later we will use:
# student_id = st.session_state["user"]["id"]

student_id = 1

records = get_predictions(student_id)

if len(records) == 0:
    st.warning("No prediction available.")

    st.info("Go to Placement page and predict your placement first.")

    st.stop()

df = pd.DataFrame(
    records,
    columns=[
        "Placement Probability",
        "Career Score",
        "Date"
    ]
)

latest = df.iloc[-1]

career_score = latest["Career Score"]
placement_probability = latest["Placement Probability"]

# --------------------------
# Dashboard Cards
# --------------------------

c1, c2 = st.columns(2)

with c1:
    st.metric(
        "Career Score",
        f"{career_score:.0f}/100"
    )

with c2:
    st.metric(
        "Placement Probability",
        f"{placement_probability:.2f}%"
    )

st.markdown("---")

# --------------------------
# Placement Progress
# --------------------------

st.subheader("Placement Readiness")

st.progress(min(int(placement_probability), 100))

if placement_probability >= 80:
    st.success("🎉 Excellent! You are Placement Ready.")

elif placement_probability >= 60:
    st.warning("🙂 Good Progress. Improve a few skills.")

else:
    st.error("⚠ High Risk. Improve your skills.")

st.markdown("---")

# --------------------------
# Career Score History
# --------------------------

st.subheader("Career Score History")

fig = px.line(
    df,
    x="Date",
    y="Career Score",
    markers=True,
    title="Career Score Progress"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------
# Placement Probability History
# --------------------------

st.subheader("Placement Probability History")

fig2 = px.line(
    df,
    x="Date",
    y="Placement Probability",
    markers=True,
    title="Placement Probability"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------
# Gauge Chart
# --------------------------

st.subheader("Current Placement Score")

gauge = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=placement_probability,
        title={"text": "Placement Probability"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "green"},
            "steps": [
                {"range": [0, 50], "color": "#ff4b4b"},
                {"range": [50, 80], "color": "#ffa500"},
                {"range": [80, 100], "color": "#00cc66"},
            ],
        },
    )
)

st.plotly_chart(gauge, use_container_width=True)

# --------------------------
# Prediction History
# --------------------------

st.subheader("Prediction History")

st.dataframe(df, use_container_width=True)

st.markdown("---")

st.success("Dashboard Updated Successfully ✅")

st.divider()

st.subheader("📄 Download Report")

prediction = get_latest_prediction(user["id"])

if st.button("Generate PDF Report"):

    pdf = generate_student_report(
        user,
        prediction
    )

    with open(pdf, "rb") as file:

        st.download_button(

            label="📄 Download PDF",

            data=file,

            file_name="CampusAI_Report.pdf",

            mime="application/pdf"
        )