import streamlit as st
import pandas as pd
import plotly.express as px

from session import (
    is_logged_in,
    current_user,
    logout_user
)

from database import get_all_predictions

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

st.set_page_config(
    page_title="Placement Report",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Placement Report")

# Sidebar

st.sidebar.success("Logged in")

st.sidebar.write(user["name"])
st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")

# -------------------------

records = get_all_predictions()

if records:

    df = pd.DataFrame(
        records,
        columns=[
            "Name",
            "Email",
            "Student ID",
            "Career Score",
            "Placement %",
            "Status",
            "Recommended Role",
            "Prediction Date"
        ]
    )

    st.subheader("Placement Reports")

    search = st.text_input("🔍 Search Student")

    if search:

        df = df[
            df["Name"].str.contains(search, case=False)
        ]

    st.dataframe(
        df,
        use_container_width=True
    )

    st.divider()

    # Statistics

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Students",
        len(df)
    )

    c2.metric(
        "Average Career Score",
        round(df["Career Score"].mean(),2)
    )

    c3.metric(
        "Average Placement %",
        round(df["Placement %"].mean(),2)
    )

    st.divider()

    # Placement Status Chart

    status = (
        df["Status"]
        .value_counts()
        .reset_index()
    )

    status.columns = [
        "Status",
        "Count"
    ]

    fig = px.pie(
        status,
        names="Status",
        values="Count",
        title="Placement Status"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # Career Role Chart

    role = (
        df["Recommended Role"]
        .value_counts()
        .reset_index()
    )

    role.columns = [
        "Role",
        "Students"
    ]

    fig2 = px.bar(
        role,
        x="Role",
        y="Students",
        color="Role",
        title="Recommended Career Roles"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.divider()

    csv = df.to_csv(index=False).encode()

    st.download_button(
        "📥 Download CSV",
        csv,
        "placement_report.csv",
        "text/csv"
    )

else:

    st.info("No placement reports available.")