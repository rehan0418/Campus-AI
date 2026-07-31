# import streamlit as st
# from session import (
#     is_logged_in,
#     current_user,
#     logout_user
# )

# if not is_logged_in():
#     st.warning("Please login first.")
#     st.stop()

# user = current_user()

# if user["role"] != "admin":
#     st.error("Admin Login Required")
#     st.stop()

# st.sidebar.success("Logged in as")
# st.sidebar.write(user["name"])
# st.sidebar.write(user["role"].upper())

# if st.sidebar.button("Logout"):
#     logout_user()
#     st.switch_page("pages/1_Login.py")

# st.title("👨‍💼 Admin Dashboard")

# st.success("Welcome Admin")

import streamlit as st
import pandas as pd
from auth import update_user
from auth import register_user

from session import (
    is_logged_in,
    current_user,
    logout_user
)

from auth import (
    get_all_users,
    delete_user,
    count_users
)

from database import (
    count_students,
    count_faculty,
    count_predictions,
    average_career_score
)

if not is_logged_in():
    st.warning("Please login first")
    st.stop()

user = current_user()

if user["role"] != "admin":
    st.error("Admin Login Required")
    st.stop()

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="👨‍💼",
    layout="wide"
)

# Sidebar

st.sidebar.success("Logged in")

st.sidebar.write(user["name"])

st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")

st.title("👨‍💼 CampusAI Admin Dashboard")

st.markdown("---")

# Dashboard Cards

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "Users",
    count_users()
)

c2.metric(
    "Students",
    count_students()
)

c3.metric(
    "Faculty",
    count_faculty()
)

c4.metric(
    "Predictions",
    count_predictions()
)

st.markdown("---")

st.metric(
    "Average Career Score",
    round(average_career_score(),2)
)

st.markdown("---")

# Users

st.subheader("All Users")

users = get_all_users()

df = pd.DataFrame(
    users,
    columns=[
        "ID",
        "Name",
        "Email",
        "Role"
    ]
)

st.dataframe(df,use_container_width=True)

csv = df.to_csv(index=False).encode()

st.download_button(
    "Download Users CSV",
    csv,
    "users.csv",
    "text/csv"
)

st.markdown("---")

# Delete User

st.subheader("Delete User")

ids = df["ID"].tolist()

selected = st.selectbox(
    "Select User ID",
    ids
)

if st.button("Delete User"):

    delete_user(selected)

    st.success("User Deleted")

    st.rerun()
st.markdown("---")

st.subheader("✏️ Edit User")

selected_id = st.selectbox(
    "Select User",
    df["ID"]
)

selected_user = df[df["ID"] == selected_id].iloc[0]

new_name = st.text_input(
    "Name",
    selected_user["Name"]
)

new_email = st.text_input(
    "Email",
    selected_user["Email"]
)

new_role = st.selectbox(
    "Role",
    ["student","faculty","admin"],
    index=["student","faculty","admin"].index(selected_user["Role"])
)

if st.button("Update User"):

    update_user(
        selected_id,
        new_name,
        new_email,
        new_role
    )

    st.success("User Updated")

    st.rerun()

st.markdown("---")

st.subheader("➕ Add User")

name = st.text_input("New Name")

email = st.text_input("New Email")

password = st.text_input(
    "Password",
    type="password"
)

role = st.selectbox(
    "Role",
    [
        "student",
        "faculty",
        "admin"
    ]
)

if st.button("Add User"):

    if register_user(
        name,
        email,
        password,
        role
    ):
        st.success("User Added")
        st.rerun()

    else:
        st.error("Email already exists")