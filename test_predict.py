from predict import predict_placement

student = {
    "cgpa": 8.2,
    "attendance": 90,
    "backlogs": 0,
    "programming_skill": 8,
    "aptitude_score": 80,
    "communication_skill": 7,
    "problem_solving_skill": 8,
    "projects": 3,
    "internship": "Yes",
    "certifications": 2,
    "hackathons": 1,
}

status, probability = predict_placement(student)

print("Placement Status :", status)
print("Probability :", round(probability, 2), "%")