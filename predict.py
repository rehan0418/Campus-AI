import pandas as pd
import joblib

saved = joblib.load("models/placement_model.pkl")

model = saved["model"]
internship_encoder = saved["internship_encoder"]
placement_encoder = saved["placement_encoder"]


def predict_placement(features):

    internship = internship_encoder.transform([features["internship"]])[0]

    X = pd.DataFrame([{
        "cgpa": features["cgpa"],
        "attendance": features["attendance"],
        "backlogs": features["backlogs"],
        "programming_skill": features["programming_skill"],
        "aptitude_score": features["aptitude_score"],
        "communication_skill": features["communication_skill"],
        "problem_solving_skill": features["problem_solving_skill"],
        "projects": features["projects"],
        "internship": internship,
        "certifications": features["certifications"],
        "hackathons": features["hackathons"],
    }])

    prediction = model.predict(X)[0]

    probability = model.predict_proba(X).max() * 100

    status = placement_encoder.inverse_transform([prediction])[0]

    return status, probability
def calculate_career_score(features):

    score = (
        features["cgpa"] * 8 +
        features["attendance"] * 0.2 +
        features["programming_skill"] * 5 +
        features["aptitude_score"] * 0.15 +
        features["communication_skill"] * 5 +
        features["problem_solving_skill"] * 5 +
        features["projects"] * 3 +
        features["certifications"] * 2 +
        features["hackathons"] * 2
    )

    return min(round(score), 100)