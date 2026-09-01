import fitz  # PyMuPDF

# -----------------------------
# Technical Skills Database
# -----------------------------

SKILLS = [
    "python",
    "java",
    "c",
    "c++",
    "html",
    "css",
    "javascript",
    "react",
    "node",
    "sql",
    "mysql",
    "mongodb",
    "flask",
    "django",
    "machine learning",
    "data science",
    "pandas",
    "numpy",
    "opencv",
    "streamlit",
    "git",
    "github",
    "aws",
    "azure"
]

# -----------------------------
# Certifications
# -----------------------------

CERTIFICATIONS = [
    "nptel",
    "coursera",
    "udemy",
    "google",
    "aws",
    "oracle",
    "microsoft",
    "cisco"
]

# -----------------------------
# Education Keywords
# -----------------------------

EDUCATION = [
    "b.tech",
    "b.e",
    "diploma",
    "ssc",
    "hsc",
    "cgpa",
    "percentage"
]

# -----------------------------
# Extract Text from PDF
# -----------------------------

def extract_text(pdf_file):

    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")

    text = ""

    for page in doc:
        text += page.get_text()

    return text.lower()

# -----------------------------
# Analyze Resume
# -----------------------------

def analyze_resume(text):

    found_skills = []
    found_certifications = []
    education = []
    suggestions = []

    # -----------------------------
    # Detect Skills
    # -----------------------------

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill)

    # -----------------------------
    # Detect Certifications
    # -----------------------------

    for cert in CERTIFICATIONS:
        if cert in text:
            found_certifications.append(cert)

    # -----------------------------
    # Detect Education
    # -----------------------------

    for edu in EDUCATION:
        if edu in text:
            education.append(edu)

    # -----------------------------
    # Projects & Internship / Work Experience
    # -----------------------------

    project_found = (
        "project" in text or
        "projects" in text
    )

    EXPERIENCE_KEYWORDS = [
        "internship",
        "intern",
        "work experience",
        "professional experience",
        "industry experience",
        "employment history",
        "work history",
        "trainee",
        "job experience"
    ]

    internship_found = any(
        keyword in text for keyword in EXPERIENCE_KEYWORDS
    )

    # -----------------------------
    # Resume Score
    # -----------------------------

    score = 0

    score += min(len(found_skills) * 5, 40)

    score += min(len(found_certifications) * 5, 20)

    if project_found:
        score += 20

    if internship_found:
        score += 10

    if education:
        score += 10

    if score > 100:
        score = 100

    # -----------------------------
    # Missing Skills
    # -----------------------------

    important_skills = [
        "python",
        "java",
        "sql",
        "html",
        "css",
        "javascript",
        "git",
        "github"
    ]

    missing_skills = []

    for skill in important_skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    # -----------------------------
    # Job Recommendation
    # -----------------------------

    if (
        "python" in found_skills and
        "flask" in found_skills
    ):
        job_role = "Python Developer"

    elif (
        "java" in found_skills
    ):
        job_role = "Java Developer"

    elif (
        "html" in found_skills and
        "css" in found_skills and
        "javascript" in found_skills
    ):
        job_role = "Web Developer"

    elif (
        "machine learning" in found_skills
    ):
        job_role = "Machine Learning Engineer"

    elif (
        "sql" in found_skills and
        "pandas" in found_skills
    ):
        job_role = "Data Analyst"

    else:
        job_role = "Software Engineer"

    # -----------------------------
    # Resume Match
    # -----------------------------

    resume_match = score

    # -----------------------------
    # Suggestions
    # -----------------------------

    if len(found_skills) < 6:
        suggestions.append(
            "Add more technical skills."
        )

    if not project_found:
        suggestions.append(
            "Mention your academic projects."
        )

    if not internship_found:
        suggestions.append(
            "Add internship experience."
        )

    if len(found_certifications) == 0:
        suggestions.append(
            "Complete at least one certification."
        )

    if len(missing_skills) > 0:
        suggestions.append(
            "Learn: " + ", ".join(missing_skills)
        )

    return {

        "score": score,

        "resume_match": resume_match,

        "skills": found_skills,

        "missing_skills": missing_skills,

        "certifications": found_certifications,

        "education": education,

        "projects": project_found,

        "internship": internship_found,

        "job_role": job_role,

        "suggestions": suggestions

    }