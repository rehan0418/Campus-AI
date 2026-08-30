import streamlit as st

from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

from io import BytesIO

from database import (
    get_student_mock_interview_count,
    get_student_aptitude_count,
    get_latest_mock_interview,
    get_latest_aptitude_result,
    save_certificate
)

from session import (
    is_logged_in,
    current_user,
    logout_user
)


# =====================================
# Login Check
# =====================================

if not is_logged_in():

    st.warning("Please login first.")
    st.stop()


user = current_user()


# =====================================
# Student Access
# =====================================

if user["role"] != "student":

    st.error("Access Denied")
    st.stop()


student_id = user["id"]


# =====================================
# Page Settings
# =====================================

st.set_page_config(
    page_title="Certificate Generator",
    page_icon="🏆",
    layout="wide"
)


# =====================================
# Sidebar
# =====================================

st.sidebar.success("Logged in as")

st.sidebar.write(user["name"])

st.sidebar.write(
    user["role"].upper()
)


if st.sidebar.button("Logout"):

    logout_user()

    st.switch_page(
        "pages/1_Login.py"
    )


# =====================================
# Title
# =====================================

st.title("🏆 Certificate Generator")

st.write(
    "Generate certificates based on your "
    "completed CampusAI activities."
)


# =====================================
# Get Student Results
# =====================================

mock_interview_count = (
    get_student_mock_interview_count(
        student_id
    )
)

aptitude_count = (
    get_student_aptitude_count(
        student_id
    )
)


latest_mock_interview = None

latest_aptitude_result = None


if mock_interview_count > 0:

    latest_mock_interview = (
        get_latest_mock_interview(
            student_id
        )
    )


if aptitude_count > 0:

    latest_aptitude_result = (
        get_latest_aptitude_result(
            student_id
        )
    )


# =====================================
# Student Achievement Summary
# =====================================

st.subheader("📊 Your Achievements")

col1, col2 = st.columns(2)


with col1:

    st.metric(
        "🤖 Mock Interviews",
        mock_interview_count
    )


with col2:

    st.metric(
        "📝 Aptitude Tests",
        aptitude_count
    )


st.divider()


# =====================================
# Certificate Eligibility
# =====================================

available_certificates = []


if mock_interview_count > 0:

    available_certificates.append(
        "AI Mock Interview Completion"
    )


if aptitude_count > 0:

    available_certificates.append(
        "Online Aptitude Test Completion"
    )


if not available_certificates:

    st.warning(
        "You have not completed any eligible "
        "activity yet."
    )

    st.info(
        "Complete an AI Mock Interview or "
        "Online Aptitude Test first."
    )

    st.stop()


# =====================================
# Select Certificate
# =====================================

achievement = st.selectbox(
    "Select Certificate",
    available_certificates
)


# =====================================
# Achievement Details
# =====================================

st.divider()

st.subheader(
    "🏆 Achievement Details"
)


certificate_score = 0
certificate_track = ""
certificate_date = ""
certificate_description = ""


# =====================================
# Mock Interview Details
# =====================================

if achievement == "AI Mock Interview Completion":

    if latest_mock_interview:

        track = latest_mock_interview[0]

        score = latest_mock_interview[1]

        feedback = latest_mock_interview[4]

        interview_date = latest_mock_interview[5]


        certificate_score = score

        certificate_track = track

        certificate_date = interview_date

        certificate_description = (
            "AI Mock Interview Completion"
        )


        st.write(
            f"**Track:** {track}"
        )

        st.write(
            f"**Score:** {score:.1f}%"
        )

        st.write(
            f"**Feedback:** {feedback}"
        )

        st.write(
            f"**Date:** {interview_date}"
        )


# =====================================
# Aptitude Details
# =====================================

elif achievement == "Online Aptitude Test Completion":

    if latest_aptitude_result:

        score = latest_aptitude_result[0]

        total_questions = latest_aptitude_result[1]

        percentage = latest_aptitude_result[2]

        correct_answers = latest_aptitude_result[3]

        wrong_answers = latest_aptitude_result[4]

        performance = latest_aptitude_result[5]

        test_date = latest_aptitude_result[6]


        certificate_score = percentage

        certificate_date = test_date

        certificate_description = (
            "Online Aptitude Test Completion"
        )


        st.write(
            f"**Score:** "
            f"{score}/{total_questions}"
        )

        st.write(
            f"**Percentage:** "
            f"{percentage:.1f}%"
        )

        st.write(
            f"**Correct Answers:** "
            f"{correct_answers}"
        )

        st.write(
            f"**Wrong Answers:** "
            f"{wrong_answers}"
        )

        st.write(
            f"**Performance:** "
            f"{performance}"
        )

        st.write(
            f"**Date:** "
            f"{test_date}"
        )


# =====================================
# Generate Certificate PDF
# =====================================

def generate_certificate(
    student_name,
    achievement,
    score,
    track,
    achievement_date
):

    buffer = BytesIO()

    pdf = canvas.Canvas(
        buffer,
        pagesize=landscape(A4)
    )

    width, height = landscape(A4)


    # =================================
    # Outer Border
    # =================================

    pdf.setLineWidth(5)

    pdf.rect(
        12 * mm,
        12 * mm,
        width - 24 * mm,
        height - 24 * mm
    )


    # =================================
    # Inner Border
    # =================================

    pdf.setLineWidth(1)

    pdf.rect(
        18 * mm,
        18 * mm,
        width - 36 * mm,
        height - 36 * mm
    )


    # =================================
    # CampusAI
    # =================================

    pdf.setFont(
        "Helvetica-Bold",
        30
    )

    pdf.drawCentredString(
        width / 2,
        height - 42 * mm,
        "CAMPUSAI"
    )


    # =================================
    # Certificate Title
    # =================================

    pdf.setFont(
        "Helvetica-Bold",
        25
    )

    pdf.drawCentredString(
        width / 2,
        height - 62 * mm,
        "CERTIFICATE OF ACHIEVEMENT"
    )


    # =================================
    # Presented To
    # =================================

    pdf.setFont(
        "Helvetica",
        16
    )

    pdf.drawCentredString(
        width / 2,
        height - 82 * mm,
        "This certificate is proudly presented to"
    )


    # =================================
    # Student Name
    # =================================

    pdf.setFont(
        "Helvetica-Bold",
        30
    )

    pdf.drawCentredString(
        width / 2,
        height - 103 * mm,
        student_name
    )


    # =================================
    # Achievement
    # =================================

    pdf.setFont(
        "Helvetica",
        15
    )

    pdf.drawCentredString(
        width / 2,
        height - 120 * mm,
        "for successfully completing"
    )


    pdf.setFont(
        "Helvetica-Bold",
        20
    )

    pdf.drawCentredString(
        width / 2,
        height - 136 * mm,
        achievement
    )


    # =================================
    # Track
    # =================================

    if track:

        pdf.setFont(
            "Helvetica-Bold",
            14
        )

        pdf.drawCentredString(
            width / 2,
            height - 151 * mm,
            f"Track: {track}"
        )


    # =================================
    # Score
    # =================================

    pdf.setFont(
        "Helvetica-Bold",
        18
    )

    pdf.drawCentredString(
        width / 2,
        height - 166 * mm,
        f"Achievement Score: {score:.1f}%"
    )


    # =================================
    # Date
    # =================================

    pdf.setFont(
        "Helvetica",
        11
    )

    pdf.drawCentredString(
        width / 2,
        28 * mm,
        f"Completion Date: {achievement_date}"
    )


    # =================================
    # Footer
    # =================================

    pdf.setFont(
        "Helvetica-Bold",
        12
    )

    pdf.drawString(
        30 * mm,
        22 * mm,
        "CampusAI"
    )


    pdf.drawRightString(
        width - 30 * mm,
        22 * mm,
        "Student Achievement Certificate"
    )


    pdf.save()

    buffer.seek(0)

    return buffer


# =====================================
# Generate Button
# =====================================

st.divider()

if st.button(
    "🏆 Generate Certificate",
    type="primary"
):

    # Generate PDF
    pdf_file = generate_certificate(
        user["name"],
        certificate_description,
        certificate_score,
        certificate_track,
        certificate_date
    )

    # Save certificate record
    save_certificate(
        student_id,
        certificate_description,
        certificate_score,
        certificate_track
    )

    st.success(
        "🎉 Certificate generated successfully!"
    )

    st.success(
        "💾 Certificate record saved to database."
    )

    st.download_button(
        label="📄 Download Certificate",
        data=pdf_file,
        file_name=(
            "CampusAI_Certificate_"
            f"{user['name']}.pdf"
        ),
        mime="application/pdf"
    )