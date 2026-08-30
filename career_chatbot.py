# ===========================================
# CampusAI Advanced Career Chatbot
# ===========================================

knowledge_base = {

    "placement":[
        "placement",
        "job",
        "campus placement",
        "prepare for placement",
        "company"
    ],

    "resume":[
        "resume",
        "cv",
        "curriculum vitae"
    ],

    "interview":[
        "interview",
        "technical interview",
        "hr interview"
    ],

    "python":[
        "python",
        "flask",
        "streamlit"
    ],

    "java":[
        "java",
        "oops",
        "jdbc"
    ],

    "machine learning":[
        "machine learning",
        "ml",
        "artificial intelligence",
        "ai"
    ],

    "data science":[
        "data science",
        "pandas",
        "numpy",
        "matplotlib"
    ],

    "web development":[
        "web",
        "html",
        "css",
        "javascript",
        "react"
    ],

    "aptitude":[
        "aptitude",
        "reasoning",
        "quantitative"
    ],

    "communication":[
        "communication",
        "english",
        "speaking"
    ],

    "project":[
        "project",
        "mini project",
        "major project"
    ],

    "certification":[
        "certificate",
        "certification",
        "course"
    ],

    "higher studies":[
        "higher studies",
        "mtech",
        "btech",
        "degree",
        "gate"
    ]
}

responses = {

    "placement":"""
🎯 Placement Preparation

• Learn DSA
• Practice Coding
• Build Projects
• Improve Aptitude
• Mock Interviews
• Strong Resume
• Good Communication
""",

    "resume":"""
📄 Resume Tips

✔ One Page Resume

✔ Add Projects

✔ Internship

✔ Certifications

✔ GitHub

✔ LinkedIn

✔ Skills Section
""",

    "interview":"""
💼 Interview Tips

✔ Tell me about yourself

✔ Explain Projects

✔ Practice HR Questions

✔ Revise Programming

✔ Stay Confident
""",

    "python":"""
🐍 Python Roadmap

Python Basics

Functions

OOP

File Handling

NumPy

Pandas

Flask

Streamlit

Machine Learning
""",

    "java":"""
☕ Java Roadmap

Java Basics

OOP

Collections

Exception Handling

JDBC

Multithreading
""",

    "machine learning":"""
🤖 Machine Learning

Linear Regression

Logistic Regression

Decision Tree

Random Forest

KNN

SVM

KMeans

Model Evaluation
""",

    "data science":"""
📊 Data Science

Python

NumPy

Pandas

Visualization

Statistics

Machine Learning

SQL
""",

    "web development":"""
🌐 Web Development

HTML

CSS

JavaScript

Bootstrap

React

Flask

SQLite
""",

    "aptitude":"""
🧠 Aptitude

Quantitative

Reasoning

Verbal

Daily Practice

Previous Papers
""",

    "communication":"""
🎤 Communication

Speak English Daily

Watch Interviews

Practice GD

Mock Interview

Presentation Skills
""",

    "project":"""
💻 Project Ideas

CampusAI

Hospital Management

Library Management

Weather App

Face Recognition

Chat Application

Attendance System
""",

    "certification":"""
📜 Certifications

NPTEL

Coursera

Google

AWS

Oracle

Microsoft
""",

    "higher studies":"""
🎓 Higher Studies

B.Tech

M.Tech

MBA

GATE

Study Abroad
"""
}

def get_response(question):

    question = question.lower()

    for topic, keywords in knowledge_base.items():

        for word in keywords:

            if word in question:

                return responses[topic]

    return """
🤖 Sorry, I couldn't understand your question.

Try asking:

• Placement Tips

• Resume Tips

• Python Roadmap

• Java Roadmap

• Machine Learning

• Data Science

• Interview Tips

• Certifications

• Higher Studies

• Project Ideas
"""