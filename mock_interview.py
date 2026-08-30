import random


QUESTIONS = {

    "Python": [
        {
            "question": "What is a List in Python?",
            "keywords": ["ordered", "mutable", "collection", "list"]
        },
        {
            "question": "Difference between List and Tuple?",
            "keywords": ["mutable", "immutable", "tuple", "list"]
        },
        {
            "question": "What is a Dictionary?",
            "keywords": ["key", "value", "dictionary"]
        },
        {
            "question": "What is a Function?",
            "keywords": ["function", "code", "reuse"]
        },
        {
            "question": "Explain OOP.",
            "keywords": ["class", "object", "inheritance", "polymorphism"]
        }
    ],

    "Java": [
        {
            "question": "What is JVM?",
            "keywords": ["java", "virtual", "machine"]
        },
        {
            "question": "Explain OOP.",
            "keywords": ["class", "object", "inheritance"]
        },
        {
            "question": "What is Inheritance?",
            "keywords": ["inherit", "parent", "child"]
        },
        {
            "question": "What is Polymorphism?",
            "keywords": ["overloading", "overriding"]
        },
        {
            "question": "Difference between JDK and JRE?",
            "keywords": ["compiler", "runtime"]
        }
    ],

    "Web Development": [
        {
            "question": "What is HTML?",
            "keywords": ["markup", "html"]
        },
        {
            "question": "What is CSS?",
            "keywords": ["style", "css"]
        },
        {
            "question": "What is JavaScript?",
            "keywords": ["javascript", "browser"]
        },
        {
            "question": "What is Bootstrap?",
            "keywords": ["framework", "bootstrap"]
        },
        {
            "question": "Difference between GET and POST?",
            "keywords": ["get", "post"]
        }
    ],

    "Data Analyst": [
        {
            "question": "What is Pandas?",
            "keywords": ["dataframe", "pandas"]
        },
        {
            "question": "What is NumPy?",
            "keywords": ["array", "numpy"]
        },
        {
            "question": "What is SQL?",
            "keywords": ["database", "sql"]
        },
        {
            "question": "What is Power BI?",
            "keywords": ["dashboard", "visualization"]
        },
        {
            "question": "Explain Machine Learning.",
            "keywords": ["prediction", "model", "machine"]
        }
    ]
}


def evaluate_answer(answer, keywords):

    score = 0

    answer = answer.lower()

    for word in keywords:

        if word.lower() in answer:
            score += 20

    return min(score, 100)


# =====================================
# Random Question Generator
# =====================================

def get_random_questions(track, number=5):

    questions = QUESTIONS[track]

    # Don't request more questions than available
    number = min(number, len(questions))

    return random.sample(
        questions,
        number
    )