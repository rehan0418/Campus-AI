import streamlit as st
import time
from career_chatbot import get_response
from database import save_chat
from session import (
    is_logged_in,
    current_user,
    logout_user
)

# --------------------------
# Login Check
# --------------------------

if not is_logged_in():
    st.warning("Please login first.")
    st.stop()

user = current_user()

if user["role"] != "student":
    st.error("Access Denied")
    st.stop()

# --------------------------
# Page Settings
# --------------------------

st.set_page_config(
    page_title="CampusAI Career Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 CampusAI Career Assistant")

st.caption("Your AI Guide for Placements, Resume, Interviews and Career")

# --------------------------
# Sidebar
# --------------------------

st.sidebar.success("Logged in as")
st.sidebar.write(user["name"])
st.sidebar.write(user["role"].upper())

st.sidebar.markdown("---")

st.sidebar.write("### 💡 Try asking")

st.sidebar.info("""
• Placement Tips

• Resume Tips

• Interview Tips

• Python Roadmap

• Java Roadmap

• Machine Learning

• Certifications

• Career Guidance
""")

st.sidebar.markdown("---")

if st.sidebar.button("🗑 Clear Chat"):

    st.session_state.messages = []

    st.rerun()

if st.sidebar.button("Logout"):

    logout_user()

    st.switch_page("pages/1_Login.py")

# --------------------------
# Chat History
# --------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [

        {
            "role":"assistant",
            "content":"👋 Hello! I'm CampusAI Career Assistant.\n\nAsk me anything about placements, resumes, interviews, aptitude, Python, Java or Machine Learning."
        }

    ]

# Display previous messages

for message in st.session_state.messages:

    avatar = "🤖" if message["role"]=="assistant" else "👨‍🎓"

    with st.chat_message(message["role"], avatar=avatar):

        st.markdown(message["content"])

# --------------------------
# User Input
# --------------------------

prompt = st.chat_input("Type your question here...")

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user", avatar="👨‍🎓"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar="🤖"):

        placeholder = st.empty()

        placeholder.markdown("🤔 **Thinking...**")

        time.sleep(1)

        reply = get_response(prompt)

        save_chat(
            user["id"],
            prompt,
            reply
        )

        placeholder.markdown(reply)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":reply
        }
    )