import pandas as pd
import joblib

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("datasets/placement_dataset.csv")

# Convert Internship column
internship_encoder = LabelEncoder()
df["internship"] = internship_encoder.fit_transform(df["internship"])

# Convert Placement Status
placement_encoder = LabelEncoder()
df["placement_status"] = placement_encoder.fit_transform(df["placement_status"])

# Features
X = df[
    [
        "cgpa",
        "attendance",
        "backlogs",
        "programming_skill",
        "aptitude_score",
        "communication_skill",
        "problem_solving_skill",
        "projects",
        "internship",
        "certifications",
        "hackathons",
    ]
]

# Target
y = df["placement_status"]

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = DecisionTreeClassifier(max_depth=6, random_state=42)

model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

print("Accuracy :", accuracy_score(y_test, y_pred))

print("\nClassification Report\n")
print(classification_report(y_test, y_pred))

# Save Model
joblib.dump(
    {
        "model": model,
        "internship_encoder": internship_encoder,
        "placement_encoder": placement_encoder,
    },
    "models/placement_model.pkl",
)

print("\nModel Saved Successfully")