from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

os.makedirs("reports", exist_ok=True)


def generate_student_report(student, prediction):

    filename = f"reports/student_{student['id']}.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>CampusAI Student Report</b>", styles["Title"]))
    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph(f"<b>Name:</b> {student['name']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Email:</b> {student['email']}", styles["Normal"]))
    story.append(Paragraph(f"<b>Role:</b> {student['role']}", styles["Normal"]))
    story.append(Paragraph("<br/>", styles["Normal"]))

    if prediction:

        story.append(Paragraph("<b>Placement Prediction</b>", styles["Heading2"]))

        story.append(
            Paragraph(
                f"Placement Probability : {prediction['placement_probability']}%",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Career Score : {prediction['career_score']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Recommended Role : {prediction['recommended_role']}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"Status : {prediction['placement_status']}",
                styles["Normal"]
            )
        )

    else:

        story.append(
            Paragraph(
                "No prediction available.",
                styles["Normal"]
            )
        )

    doc.build(story)

    return filename