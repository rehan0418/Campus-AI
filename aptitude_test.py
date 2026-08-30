import random


QUESTIONS = {

    # =====================================
    # Quantitative Aptitude
    # =====================================

    "Quantitative Aptitude": [

        {
            "question": "What is 20% of 250?",
            "options": ["25", "40", "50", "60"],
            "answer": "50"
        },

        {
            "question": "If 5 workers complete a job in 10 days, how many days will 10 workers take?",
            "options": ["2 days", "5 days", "10 days", "20 days"],
            "answer": "5 days"
        },

        {
            "question": "A train travels 120 km in 2 hours. What is its average speed?",
            "options": ["40 km/h", "50 km/h", "60 km/h", "80 km/h"],
            "answer": "60 km/h"
        },

        {
            "question": "What is the average of 10, 20, 30 and 40?",
            "options": ["20", "25", "30", "35"],
            "answer": "25"
        },

        {
            "question": "A product costs ₹500 and has a 10% discount. What is the selling price?",
            "options": ["₹450", "₹460", "₹475", "₹490"],
            "answer": "₹450"
        },

        {
            "question": "If x + 10 = 25, what is the value of x?",
            "options": ["10", "15", "20", "25"],
            "answer": "15"
        },

        {
            "question": "A number is increased from 80 to 100. What is the percentage increase?",
            "options": ["20%", "25%", "30%", "40%"],
            "answer": "25%"
        },

        {
            "question": "If 3 pens cost ₹30, how much will 10 pens cost?",
            "options": ["₹90", "₹100", "₹110", "₹120"],
            "answer": "₹100"
        }
    ],


    # =====================================
    # Logical Reasoning
    # =====================================

    "Logical Reasoning": [

        {
            "question": "What is the next number: 2, 4, 8, 16, ?",
            "options": ["20", "24", "32", "36"],
            "answer": "32"
        },

        {
            "question": "What is the next number: 5, 10, 15, 20, ?",
            "options": ["22", "25", "30", "35"],
            "answer": "25"
        },

        {
            "question": "If CAT is coded as DBU, how is DOG coded?",
            "options": ["EPH", "EOG", "DPH", "FOH"],
            "answer": "EPH"
        },

        {
            "question": "Which number does not belong to the group?",
            "options": ["2", "4", "6", "9"],
            "answer": "9"
        },

        {
            "question": "If all roses are flowers and some flowers are red, which statement is definitely true?",
            "options": [
                "All roses are red",
                "Some roses are red",
                "All roses are flowers",
                "No roses are flowers"
            ],
            "answer": "All roses are flowers"
        },

        {
            "question": "Find the odd one out.",
            "options": ["Apple", "Mango", "Banana", "Carrot"],
            "answer": "Carrot"
        },

        {
            "question": "What comes next: A, C, E, G, ?",
            "options": ["H", "I", "J", "K"],
            "answer": "I"
        },

        {
            "question": "If today is Monday, what day will it be after 10 days?",
            "options": ["Wednesday", "Thursday", "Friday", "Saturday"],
            "answer": "Thursday"
        }
    ],


    # =====================================
    # Verbal Ability
    # =====================================

    "Verbal Ability": [

        {
            "question": "Choose the synonym of 'Happy'.",
            "options": [
                "Sad",
                "Joyful",
                "Angry",
                "Weak"
            ],
            "answer": "Joyful"
        },

        {
            "question": "Choose the antonym of 'Difficult'.",
            "options": [
                "Hard",
                "Easy",
                "Complex",
                "Tough"
            ],
            "answer": "Easy"
        },

        {
            "question": "Choose the correctly spelled word.",
            "options": [
                "Enviroment",
                "Environment",
                "Envirnoment",
                "Enviornment"
            ],
            "answer": "Environment"
        },

        {
            "question": "Fill in the blank: She ___ to college every day.",
            "options": [
                "go",
                "going",
                "goes",
                "gone"
            ],
            "answer": "goes"
        },

        {
            "question": "Choose the synonym of 'Begin'.",
            "options": [
                "End",
                "Start",
                "Stop",
                "Finish"
            ],
            "answer": "Start"
        },

        {
            "question": "Choose the antonym of 'Ancient'.",
            "options": [
                "Old",
                "Historic",
                "Modern",
                "Past"
            ],
            "answer": "Modern"
        },

        {
            "question": "Which word is a noun?",
            "options": [
                "Run",
                "Beautiful",
                "Computer",
                "Quickly"
            ],
            "answer": "Computer"
        },

        {
            "question": "Fill in the blank: They ___ playing football.",
            "options": [
                "is",
                "are",
                "was",
                "be"
            ],
            "answer": "are"
        }
    ]
}


# =====================================
# Get Random Questions
# =====================================

def get_random_questions(category, number=5):

    questions = QUESTIONS[category]

    number = min(number, len(questions))

    return random.sample(
        questions,
        number
    )