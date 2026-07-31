# recommendation_engine.py

def generate_recommendations(student):

    recommendations = []

    # Academic Performance
    if student["cgpa"] < 7:
        recommendations.append({
            "title": "Improve Academics",
            "description": "Increase your CGPA above 7.5 by focusing on semester subjects.",
            "priority": "High"
        })

    # Communication
    if student["communication_skill"] < 6:
        recommendations.append({
            "title": "Communication Skills",
            "description": "Practice English speaking, presentations and attend mock interviews.",
            "priority": "High"
        })

    # Programming
    if student["programming_skill"] < 6:
        recommendations.append({
            "title": "Programming",
            "description": "Practice Python, Java or C++ daily on LeetCode and HackerRank.",
            "priority": "High"
        })

    # Aptitude
    if student["aptitude_score"] < 60:
        recommendations.append({
            "title": "Aptitude",
            "description": "Practice aptitude for at least 30 minutes every day.",
            "priority": "Medium"
        })

    # Problem Solving
    if student["problem_solving_skill"] < 6:
        recommendations.append({
            "title": "Problem Solving",
            "description": "Solve coding challenges and improve logical thinking.",
            "priority": "High"
        })

    # Projects
    if student["projects"] == 0:
        recommendations.append({
            "title": "Projects",
            "description": "Build at least 2-3 real-world projects using Python or Web Development.",
            "priority": "High"
        })

    # Internship
    if student["internship"] == "No":
        recommendations.append({
            "title": "Internship",
            "description": "Complete at least one internship to gain practical experience.",
            "priority": "Medium"
        })

    # Certifications
    if student["certifications"] == 0:
        recommendations.append({
            "title": "Certifications",
            "description": "Complete certifications from Coursera, NPTEL, Udemy or Google.",
            "priority": "Low"
        })

    # Hackathons
    if student["hackathons"] == 0:
        recommendations.append({
            "title": "Hackathons",
            "description": "Participate in coding competitions and hackathons.",
            "priority": "Low"
        })

    # Backlogs
    if student["backlogs"] > 0:
        recommendations.append({
            "title": "Backlogs",
            "description": "Clear all pending academic backlogs before placements.",
            "priority": "High"
        })

    return recommendations


# ----------------------------------------------------
# Career Recommendation
# ----------------------------------------------------

def recommend_career(student):

    careers = []

    programming = student["programming_skill"]
    communication = student["communication_skill"]
    aptitude = student["aptitude_score"]
    problem = student["problem_solving_skill"]

    if programming >= 8 and problem >= 8:
        careers.append({
            "role": "Software Developer",
            "skills": [
                "Python",
                "Java",
                "DSA",
                "Git & GitHub"
            ]
        })

    if programming >= 8 and aptitude >= 75:
        careers.append({
            "role": "Python Developer",
            "skills": [
                "Python",
                "Flask",
                "Django",
                "SQLite"
            ]
        })

    if aptitude >= 80 and communication >= 7:
        careers.append({
            "role": "Data Analyst",
            "skills": [
                "Excel",
                "SQL",
                "Python",
                "Power BI"
            ]
        })

    if programming >= 7 and communication >= 7:
        careers.append({
            "role": "Cloud Engineer",
            "skills": [
                "AWS",
                "Linux",
                "Docker",
                "Networking"
            ]
        })

    if aptitude >= 80 and problem >= 8:
        careers.append({
            "role": "Cybersecurity Analyst",
            "skills": [
                "Linux",
                "Networking",
                "Python",
                "Ethical Hacking"
            ]
        })

    if communication >= 8:
        careers.append({
            "role": "UI/UX Designer",
            "skills": [
                "Figma",
                "Adobe XD",
                "HTML",
                "CSS"
            ]
        })

    if len(careers) == 0:
        careers.append({
            "role": "General IT Career",
            "skills": [
                "Python",
                "Communication",
                "Projects",
                "Certifications"
            ]
        })

    return careers


# ----------------------------------------------------
# Career Score
# ----------------------------------------------------

def calculate_career_score(student):

    score = (
        student["cgpa"] * 8 +
        student["attendance"] * 0.20 +
        student["programming_skill"] * 5 +
        student["communication_skill"] * 5 +
        student["problem_solving_skill"] * 5 +
        student["aptitude_score"] * 0.15 +
        student["projects"] * 3 +
        student["certifications"] * 2 +
        student["hackathons"] * 2
    )

    if student["internship"] == "Yes":
        score += 5

    if student["backlogs"] > 0:
        score -= student["backlogs"] * 5

    score = max(0, min(round(score), 100))

    return score