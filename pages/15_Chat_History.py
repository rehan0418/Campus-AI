import streamlit as st
import pandas as pd

from session import (
    is_logged_in,
    current_user,
    logout_user
)

from database import get_all_chat_history

# -----------------------
# Login Check
# -----------------------

if not is_logged_in():
    st.warning("Please login first.")
    st.stop()

user = current_user()

if user["role"] != "faculty":
    st.error("Faculty Login Required")
    st.stop()

# -----------------------
# Page Settings
# -----------------------

st.set_page_config(
    page_title="Chat History",
    page_icon="💬",
    layout="wide"
)

st.title("💬 Student Chat History")

# -----------------------
# Sidebar
# -----------------------

st.sidebar.success("Logged in as")

st.sidebar.write(user["name"])

st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")

# -----------------------
# Load Data
# -----------------------

records = get_all_chat_history()

if len(records) == 0:
    st.info("No chat history available.")
    st.stop()

df = pd.DataFrame(
    records,
    columns=[
        "Student",
        "Question",
        "Answer",
        "Date"
    ]
)

# -----------------------
# Search
# -----------------------

search = st.text_input("🔍 Search Student or Question")

if search:

    df = df[
        df["Student"].str.contains(search, case=False)
        |
        df["Question"].str.contains(search, case=False)
    ]

# -----------------------
# Statistics
# -----------------------

c1, c2 = st.columns(2)

with c1:
    st.metric("Total Chats", len(df))

with c2:
    st.metric("Students", df["Student"].nunique())

st.divider()

# -----------------------
# Chat Table
# -----------------------

st.dataframe(
    df,
    use_container_width=True
)

# -----------------------
# Download CSV
# -----------------------

csv = df.to_csv(index=False)

st.download_button(
    "📥 Download CSV",
    csv,
    file_name="chat_history.csv",
    mime="text/csv"
)