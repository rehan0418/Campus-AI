import sqlite3
import os

# Create database folder automatically
os.makedirs("database", exist_ok=True)

DB_NAME = "database/campus.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


def init_db():
    conn = connect_db()
    cursor = conn.cursor()

    # ---------------- USERS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT,
        role TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # ---------------- STUDENTS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        branch TEXT,
        semester INTEGER,
        cgpa REAL,
        attendance REAL,
        backlogs INTEGER,
        programming_skill INTEGER,
        communication_skill INTEGER,
        aptitude INTEGER,
        problem_solving INTEGER,
        projects INTEGER,
        internship TEXT,
        certifications INTEGER,
        hackathons INTEGER
    )
    """)

    # ---------------- PREDICTIONS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions(
        prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        placement_probability REAL,
        placement_status TEXT,
        career_score REAL,
        recommended_role TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # ---------------- RECOMMENDATIONS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recommendations(
        recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        title TEXT,
        description TEXT,
        priority TEXT
    )
    """)

    # ---------------- MOCK INTERVIEWS ----------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mock_interviews(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        track TEXT,
        score REAL,
        strengths TEXT,
        weaknesses TEXT,
        feedback TEXT,
        interview_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


# ---------------- SAVE PREDICTION ----------------

def save_prediction(student_id, probability, status, career_score, role):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions
    (student_id, placement_probability,
     placement_status, career_score,
     recommended_role)
    VALUES (?,?,?,?,?)
    """, (
        student_id,
        probability,
        status,
        career_score,
        role
    ))

    conn.commit()
    conn.close()


# ---------------- GET PREDICTIONS ----------------

def get_predictions(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        placement_probability,
        career_score,
        created_at
    FROM predictions
    WHERE student_id=?
    ORDER BY created_at
    """, (student_id,))

    data = cursor.fetchall()

    conn.close()

    return data


# ---------------- SAVE MOCK INTERVIEW ----------------

def save_mock_interview(student_id, track, score,
                        strengths, weaknesses, feedback):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO mock_interviews
    (student_id, track, score,
     strengths, weaknesses, feedback)
    VALUES (?,?,?,?,?,?)
    """, (
        student_id,
        track,
        score,
        strengths,
        weaknesses,
        feedback
    ))

    conn.commit()
    conn.close()


# ---------------- GET MOCK INTERVIEWS ----------------

def get_mock_interviews(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        track,
        score,
        feedback,
        interview_date
    FROM mock_interviews
    WHERE student_id=?
    ORDER BY interview_date DESC
    """, (student_id,))

    data = cursor.fetchall()

    conn.close()

    return data
def get_all_students():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        name,
        email,
        role
    FROM users
    WHERE role='student'
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_prediction_statistics():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        COUNT(*),
        AVG(career_score),
        AVG(placement_probability)
    FROM predictions
    """)

    data = cursor.fetchone()

    conn.close()

    return data


def get_all_mock_interviews():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        student_id,
        track,
        score,
        feedback,
        interview_date
    FROM mock_interviews
    ORDER BY interview_date DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def get_all_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, name, email, role
    FROM users
    WHERE role='student'
    """)

    data = cursor.fetchall()
    conn.close()
    return data


def get_prediction_statistics():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        COUNT(*),
        AVG(career_score),
        AVG(placement_probability)
    FROM predictions
    """)

    stats = cursor.fetchone()

    conn.close()
    return stats


def get_all_mock_interviews():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        student_id,
        track,
        score,
        feedback,
        interview_date
    FROM mock_interviews
    ORDER BY interview_date DESC
    """)

    data = cursor.fetchall()

    conn.close()
    return data
def count_students():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM users
    WHERE role='student'
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


def count_faculty():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM users
    WHERE role='faculty'
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


def count_predictions():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM predictions
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total


def average_career_score():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT AVG(career_score)
    FROM predictions
    """)

    score = cursor.fetchone()[0]

    conn.close()

    return score if score else 0

# ===============================
# Analytics Functions
# ===============================

def get_dashboard_counts():

    conn = connect_db()
    cursor = conn.cursor()

    # Total Students
    cursor.execute("""
    SELECT COUNT(*)
    FROM users
    WHERE role='student'
    """)
    students = cursor.fetchone()[0]

    # Total Faculty
    cursor.execute("""
    SELECT COUNT(*)
    FROM users
    WHERE role='faculty'
    """)
    faculty = cursor.fetchone()[0]

    # Total Admin
    cursor.execute("""
    SELECT COUNT(*)
    FROM users
    WHERE role='admin'
    """)
    admin = cursor.fetchone()[0]

    # Total Predictions
    cursor.execute("""
    SELECT COUNT(*)
    FROM predictions
    """)
    predictions = cursor.fetchone()[0]

    conn.close()

    return {
        "students": students,
        "faculty": faculty,
        "admin": admin,
        "predictions": predictions
    }


def get_prediction_data():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        student_id,
        placement_probability,
        career_score,
        recommended_role,
        created_at
    FROM predictions
    ORDER BY created_at
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def get_latest_prediction(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        placement_probability,
        placement_status,
        career_score,
        recommended_role
    FROM predictions
    WHERE student_id=?
    ORDER BY created_at DESC
    LIMIT 1
    """,(student_id,))

    row = cursor.fetchone()

    conn.close()

    if row:

        return {

            "placement_probability": row[0],

            "placement_status": row[1],

            "career_score": row[2],

            "recommended_role": row[3]

        }

    return None

def get_all_predictions():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        users.name,
        users.email,
        predictions.student_id,
        predictions.career_score,
        predictions.placement_probability,
        predictions.placement_status,
        predictions.recommended_role,
        predictions.created_at
    FROM predictions
    JOIN users
    ON users.id = predictions.student_id
    ORDER BY predictions.created_at DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def get_all_mock_interviews():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        users.name,
        mock_interviews.student_id,
        mock_interviews.track,
        mock_interviews.score,
        mock_interviews.feedback,
        mock_interviews.interview_date
    FROM mock_interviews
    JOIN users
    ON users.id = mock_interviews.student_id
    ORDER BY interview_date DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data

if __name__ == "__main__":
    init_db()
    print("Database Created Successfully")
