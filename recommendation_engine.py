# ==========================================
# recommendation_engine.py
# ==========================================

def generate_recommendations(student):

    recommendations = []

    # Academic Performance
    if student.get("cgpa", 0) < 7:
        recommendations.append({
            "title": "Improve Academics",
            "description": "Increase your CGPA above 7.5 by focusing on semester subjects.",
            "priority": "High"
        })

    # Communication
    if student.get("communication_skill", 0) < 6:
        recommendations.append({
            "title": "Communication Skills",
            "description": "Practice English speaking, presentations and attend mock interviews.",
            "priority": "High"
        })

    # Programming
    if student.get("programming_skill", 0) < 6:
        recommendations.append({
            "title": "Programming",
            "description": "Practice Python, Java or C++ daily on LeetCode and HackerRank.",
            "priority": "High"
        })

    # Aptitude
    if student.get("aptitude", 0) < 60:
        recommendations.append({
            "title": "Aptitude",
            "description": "Practice aptitude for at least 30 minutes every day.",
            "priority": "Medium"
        })

    # Problem Solving
    if student.get("problem_solving", 0) < 6:
        recommendations.append({
            "title": "Problem Solving",
            "description": "Solve coding challenges and improve logical thinking.",
            "priority": "High"
        })

    # Projects
    if student.get("projects", 0) == 0:
        recommendations.append({
            "title": "Projects",
            "description": "Build at least 2-3 real-world projects using Python or Web Development.",
            "priority": "High"
        })

    # Internship
    if student.get("internship", "No") == "No":
        recommendations.append({
            "title": "Internship",
            "description": "Complete at least one internship to gain practical experience.",
            "priority": "Medium"
        })

    # Certifications
    if student.get("certifications", 0) == 0:
        recommendations.append({
            "title": "Certifications",
            "description": "Complete certifications from Coursera, NPTEL, Udemy or Google.",
            "priority": "Low"
        })

    # Hackathons
    if student.get("hackathons", 0) == 0:
        recommendations.append({
            "title": "Hackathons",
            "description": "Participate in coding competitions and hackathons.",
            "priority": "Low"
        })

    # Backlogs
    if student.get("backlogs", 0) > 0:
        recommendations.append({
            "title": "Backlogs",
            "description": "Clear all pending academic backlogs before placements.",
            "priority": "High"
        })

    return recommendations


# ==========================================
# Career Recommendation
# ==========================================

def recommend_career(student):

    careers = []

    programming = student.get("programming_skill", 0)
    communication = student.get("communication_skill", 0)
    aptitude = student.get("aptitude", 0)
    problem = student.get("problem_solving", 0)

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

    if not careers:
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


# ==========================================
# Career Score
# ==========================================

def calculate_career_score(student):

    score = (
        student.get("cgpa", 0) * 8 +
        student.get("attendance", 0) * 0.20 +
        student.get("programming_skill", 0) * 5 +
        student.get("communication_skill", 0) * 5 +
        student.get("problem_solving", 0) * 5 +
        student.get("aptitude", 0) * 0.15 +
        student.get("projects", 0) * 3 +
        student.get("certifications", 0) * 2 +
        student.get("hackathons", 0) * 2
    )

    if student.get("internship", "No") == "Yes":
        score += 5

    score -= student.get("backlogs", 0) * 5

    score = max(0, min(round(score), 100))

    return score