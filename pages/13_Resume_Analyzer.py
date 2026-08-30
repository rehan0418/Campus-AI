import streamlit as st
from resume_analyzer import extract_text, analyze_resume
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
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")

# --------------------------
# Sidebar
# --------------------------

st.sidebar.success("Logged in as")
st.sidebar.write(user["name"])
st.sidebar.write(user["role"].upper())

if st.sidebar.button("Logout"):
    logout_user()
    st.switch_page("pages/1_Login.py")

# --------------------------
# Upload Resume
# --------------------------

uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

# --------------------------
# Analyze Resume
# --------------------------

if uploaded_file is not None:

    if st.button("🔍 Analyze Resume"):

        with st.spinner("Analyzing Resume..."):

            text = extract_text(uploaded_file)

            result = analyze_resume(text)

        st.success("✅ Resume Analysis Completed!")

        # --------------------------
        # Resume Score
        # --------------------------

        st.subheader("⭐ Resume Score")

        st.metric(
            "Score",
            f"{result['score']}/100"
        )

        st.progress(result["score"] / 100)

        st.divider()

        # --------------------------
        # Resume Match
        # --------------------------

        st.subheader("🎯 Resume Match")

        st.metric(
            "Match Percentage",
            f"{result['resume_match']}%"
        )

        st.progress(result["resume_match"] / 100)

        st.divider()

        # --------------------------
        # Recommended Job Role
        # --------------------------

        st.subheader("💼 Recommended Job Role")

        st.success(result["job_role"])

        st.divider()

        # --------------------------
        # Missing Skills
        # --------------------------

        st.subheader("❌ Missing Skills")

        if result["missing_skills"]:

            for skill in result["missing_skills"]:
                st.error(skill.title())

        else:

            st.success("No missing skills detected.")

        st.divider()

        # --------------------------
        # Skills Found
        # --------------------------

        st.subheader("💻 Skills Found")

        if result["skills"]:

            for skill in result["skills"]:
                st.success(skill.title())

        else:

            st.warning("No technical skills found.")

        st.divider()

        # --------------------------
        # Certifications
        # --------------------------

        st.subheader("📜 Certifications")

        if result["certifications"]:

            for cert in result["certifications"]:
                st.success(cert.title())

        else:

            st.warning("No certifications found.")

        st.divider()

        # --------------------------
        # Education
        # --------------------------

        st.subheader("🎓 Education")

        if result["education"]:

            for edu in result["education"]:
                st.success(edu.upper())

        else:

            st.warning("Education details not detected.")

        st.divider()

        # --------------------------
        # Projects
        # --------------------------

        st.subheader("📂 Projects")

        if result["projects"]:

            st.success("Projects Mentioned ✅")

        else:

            st.error("Projects Not Found ❌")

        st.divider()

        # --------------------------
        # Internship
        # --------------------------

        st.subheader("🏢 Internship")

        if result["internship"]:

            st.success("Internship Mentioned ✅")

        else:

            st.error("Internship Not Found ❌")

        st.divider()

        # --------------------------
        # Suggestions
        # --------------------------

        st.subheader("💡 Suggestions")

        if result["suggestions"]:

            for suggestion in result["suggestions"]:
                st.warning(suggestion)

        else:

            st.success("Excellent Resume! No suggestions.")

        st.balloons()