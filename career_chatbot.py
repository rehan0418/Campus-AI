# ===========================================
# CampusAI Advanced Career Chatbot
# ===========================================
import random
import re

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

# ===========================================
# General conversation layer
# Handles everyday chat (greetings, thanks, small talk, "who are you")
# so the assistant doesn't feel broken outside its career topic list.
# ===========================================

general_knowledge_base = {

    "greeting": [
        "hi", "hii", "hiii", "hello", "hey", "yo",
        "good morning", "good afternoon", "good evening", "namaste"
    ],

    "farewell": [
        "bye", "goodbye", "see you", "see ya", "take care", "good night"
    ],

    "thanks": [
        "thank you", "thanks", "thank u", "thnx", "thx", "appreciate it"
    ],

    "wellbeing": [
        "how are you", "how are u", "how's it going", "hows it going", "whats up", "what's up"
    ],

    "identity": [
        "who are you", "what are you", "your name", "what is your name"
    ],

    "capability": [
        "what can you do", "help", "what do you know", "options",
        "what can you help with", "how can you help"
    ],

    "creator": [
        "who made you", "who created you", "who built you", "who developed you"
    ],

    "smalltalk_good": [
        "good job", "nice", "cool", "awesome", "great", "you are good", "you're good", "well done"
    ],

    "affirmation": [
        "ok", "okay", "alright", "fine", "sure", "got it", "understood"
    ],
}

general_responses = {

    "greeting": [
        "Hey there! 👋 I'm your CampusAI Career Assistant — ask me about placements, resumes, interviews or any skill roadmap.",
        "Hello! Great to see you. How can I help with your career prep today?",
        "Hi! 😊 Ready when you are — ask me about placements, resumes, interviews, or any tech roadmap.",
    ],

    "farewell": [
        "Take care! Come back anytime you want to talk about your career. 👋",
        "Goodbye! Wishing you all the best with your placement prep. 🎯",
        "See you soon! I'll be right here whenever you need career guidance.",
    ],

    "thanks": [
        "You're welcome! 😊 Let me know if there's anything else you'd like to explore.",
        "Anytime! That's what I'm here for.",
        "Glad I could help! Feel free to ask me anything else about your career.",
    ],

    "wellbeing": [
        "I'm doing great and ready to help! How's your placement prep going?",
        "All good on my end! What would you like to work on today — resume, interviews, or a skill roadmap?",
    ],

    "identity": [
        "I'm the CampusAI Career Assistant — a chatbot built to help you with placements, resumes, interviews and skill roadmaps.",
    ],

    "capability": [
        """I can help you with:

• Placement Preparation
• Resume Tips
• Interview Tips
• Python / Java Roadmaps
• Machine Learning & Data Science
• Web Development
• Aptitude & Communication
• Project Ideas
• Certifications
• Higher Studies

Just ask me about any of these!""",
    ],

    "creator": [
        "I was built as part of the CampusAI platform to help students like you navigate placements and career prep.",
    ],

    "smalltalk_good": [
        "Thank you! 😊 Now let's put that energy into your career prep — what would you like to work on?",
        "Appreciate that! Want to keep going with placement tips, resume help, or an interview roadmap?",
    ],

    "affirmation": [
        "Great! Let me know whenever you want tips on placements, resumes, interviews or any tech roadmap.",
    ],
}

fallback_response = """
🤖 I don't have an answer for that yet, but here's what I can help with:

• Placement Tips
• Resume Tips
• Interview Tips
• Python / Java Roadmap
• Machine Learning
• Data Science
• Web Development
• Aptitude & Communication
• Project Ideas
• Certifications
• Higher Studies

Try asking about one of these!
"""


def _matches(question, keywords):
    """Whole-word/phrase match so short words (e.g. 'hi', 'ok') don't
    accidentally fire inside unrelated words (e.g. 'this', 'token')."""
    for phrase in keywords:
        if re.search(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", question):
            return True
    return False


def get_response(question):

    question = question.lower().strip()

    # 1. Career knowledge base takes priority — it's the assistant's main job.
    for topic, keywords in knowledge_base.items():
        if _matches(question, keywords):
            return responses[topic]

    # 2. General conversation layer — greetings, thanks, small talk, etc.
    for topic, keywords in general_knowledge_base.items():
        if _matches(question, keywords):
            return random.choice(general_responses[topic])

    # 3. Friendly fallback with topic suggestions.
    return fallback_response
