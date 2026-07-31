import streamlit as st
import pandas as pd
import plotly.express as px

from session import (
    is_logged_in,
    current_user,
    logout_user
)

from database import (
    get_dashboard_counts,
    get_prediction_data
)

# -------------------------
# Login Check
# -------------------------

if not is_logged_in():
    st.warning("Please login first.")
    st.stop()

user = current_user()

if user["role"] not in ["faculty", "admin"]:
    st.error("Access Denied")
    st.stop()

# -------------------------
# Page
# -------------------------

st.set_page_config(
    page_title="Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CampusAI Analytics Dashboard")

# -------------------------
# Sidebar
# -------------------------

st.sidebar.success("Logged in as")

st.sidebar.write(user["name"])

st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")

# -------------------------
# Dashboard Cards
# -------------------------

counts = get_dashboard_counts()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Students", counts["students"])

c2.metric("Faculty", counts["faculty"])

c3.metric("Admins", counts["admin"])

c4.metric("Predictions", counts["predictions"])

st.divider()

# -------------------------
# Prediction Data
# -------------------------

records = get_prediction_data()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "Student ID",
            "Placement %",
            "Career Score",
            "Recommended Role",
            "Date"
        ]
    )

    st.subheader("Prediction Records")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    # -------------------------
    # Pie Chart
    # -------------------------

    st.subheader("🥧 Recommended Career Distribution")

    pie = px.pie(
        df,
        names="Recommended Role",
        title="Recommended Career Roles"
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

    # -------------------------
    # Bar Chart
    # -------------------------

    st.subheader("📊 Placement Probability")

    bar = px.bar(
        df,
        x="Student ID",
        y="Placement %",
        color="Recommended Role"
    )

    st.plotly_chart(
        bar,
        use_container_width=True
    )

    # -------------------------
    # Line Chart
    # -------------------------

    st.subheader("📈 Career Score Trend")

    line = px.line(
        df,
        x="Date",
        y="Career Score",
        markers=True
    )

    st.plotly_chart(
        line,
        use_container_width=True
    )

    st.divider()

    csv = df.to_csv(index=False).encode()

    st.download_button(
        "📥 Download Analytics CSV",
        csv,
        "analytics.csv",
        "text/csv"
    )

else:

    st.info("No prediction data available.")