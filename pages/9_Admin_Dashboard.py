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
# ===========================
# Dialogs
# ===========================

@st.dialog("🗑 Delete User")
def delete_dialog(user_id):

    st.warning(f"Are you sure you want to delete User ID **{user_id}**?")

    c1, c2 = st.columns(2)

    with c1:
        if st.button("✅ Yes, Delete", use_container_width=True):

            delete_user(user_id)

            st.success("User deleted successfully.")

            st.rerun()

    with c2:
        if st.button("❌ Cancel", use_container_width=True):
            st.rerun()


@st.dialog("✏️ Update User")
def update_dialog(user_id, name, email, role):

    st.info("Confirm updating this user's details?")

    st.write(f"**Name:** {name}")
    st.write(f"**Email:** {email}")
    st.write(f"**Role:** {role.title()}")

    c1, c2 = st.columns(2)

    with c1:
        if st.button("✅ Update", use_container_width=True):

            update_user(
                user_id,
                name,
                email,
                role
            )

            st.success("User updated successfully.")

            st.rerun()

    with c2:
        if st.button("❌ Cancel", use_container_width=True):
            st.rerun()


@st.dialog("➕ Add User")
def add_dialog(name, email, password, role):

    st.write("Create the following user?")

    st.write(f"**Name:** {name}")
    st.write(f"**Email:** {email}")
    st.write(f"**Role:** {role.title()}")

    c1, c2 = st.columns(2)

    with c1:

        if st.button("✅ Create User", use_container_width=True):

            success = register_user(
                name,
                email,
                password,
                role
            )

            if success:
                st.success("User added successfully.")
            else:
                st.error("Email already exists.")

            st.rerun()

    with c2:
        if st.button("❌ Cancel", use_container_width=True):
            st.rerun()
import pandas as pd

from auth import (
    get_all_users,
    delete_user,
    count_users,
    update_user,
    register_user
)

from session import (
    is_logged_in,
    current_user,
    logout_user
)

from database import (
    count_students,
    count_faculty,
    count_predictions,
    average_career_score
)

# ============================================
# Login Check
# ============================================

if not is_logged_in():
    st.warning("Please login first.")
    st.stop()

user = current_user()

if user["role"] != "admin":
    st.error("Admin Login Required")
    st.stop()

# ============================================
# Page Config
# ============================================

st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="👨‍💼",
    layout="wide"
)

# ============================================
# Sidebar
# ============================================

st.sidebar.success("Logged in")
st.sidebar.write(user["name"])
st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout", key="logout_btn"):
    logout_user()
    st.switch_page("pages/1_Login.py")

# ============================================
# Title
# ============================================

st.title("👨‍💼 CampusAI Admin Dashboard")
st.divider()

# ============================================
# Dashboard Cards
# ============================================

c1, c2, c3, c4 = st.columns(4)

c1.metric("Users", count_users())
c2.metric("Students", count_students())
c3.metric("Faculty", count_faculty())
c4.metric("Predictions", count_predictions())

st.metric(
    "Average Career Score",
    round(average_career_score(), 2)
)

st.divider()

# ============================================
# Users Table
# ============================================

st.subheader("👥 All Users")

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

st.dataframe(df, use_container_width=True)

csv = df.to_csv(index=False).encode()

st.download_button(
    label="📥 Download Users CSV",
    data=csv,
    file_name="users.csv",
    mime="text/csv",
    key="download_users_csv"
)

st.divider()

# ============================================
# Delete User
# ============================================

st.subheader("🗑 Delete User")

# Create display list
user_options = {
    f"{row['Name']} (ID: {row['ID']}, {row['Role'].title()})": row["ID"]
    for _, row in df.iterrows()
}

selected_display = st.selectbox(
    "Select User",
    list(user_options.keys()),
    key="delete_user_select"
)

selected_delete = user_options[selected_display]

if st.button("Delete User", key="delete_user_button"):

    delete_dialog(selected_delete)

st.divider()

# ============================================
# Edit User
# ============================================

st.subheader("✏️ Edit User")

# Create user options
user_options = {
    f"{row['Name']} (ID: {row['ID']}, {row['Role'].title()})": row["ID"]
    for _, row in df.iterrows()
}


def load_user():
    """Load selected user's details into session state."""

    selected_id = user_options[st.session_state.selected_user]

    user_data = df[df["ID"] == selected_id].iloc[0]

    st.session_state.edit_user_id = selected_id
    st.session_state.edit_name = user_data["Name"]
    st.session_state.edit_email = user_data["Email"]
    st.session_state.edit_role = user_data["Role"]


# First time initialization
if "selected_user" not in st.session_state:

    st.session_state.selected_user = list(user_options.keys())[0]

    load_user()


# User Selection
st.selectbox(
    "Select User",
    options=list(user_options.keys()),
    key="selected_user",
    on_change=load_user
)

# Editable Fields
st.text_input(
    "Name",
    key="edit_name"
)

st.text_input(
    "Email",
    key="edit_email"
)

st.selectbox(
    "Role",
    ["student", "faculty", "admin"],
    key="edit_role"
)

# Update Button
if st.button("Update User", key="update_user_button"):

    update_dialog(
        st.session_state.edit_user_id,
        st.session_state.edit_name,
        st.session_state.edit_email,
        st.session_state.edit_role
    )

# ============================================
# Add User
# ============================================

st.subheader("➕ Add New User")

add_name = st.text_input(
    "New Name",
    key="add_name"
)

add_email = st.text_input(
    "New Email",
    key="add_email"
)

add_password = st.text_input(
    "Password",
    type="password",
    key="add_password"
)

add_role = st.selectbox(
    "Role",
    ["student", "faculty", "admin"],
    key="add_role"
)

if st.button("Add User", key="add_user_button"):

    if not add_name or not add_email or not add_password:

        st.warning("Please fill all fields.")

    else:

        add_dialog(
            add_name,
            add_email,
            add_password,
            add_role
        )