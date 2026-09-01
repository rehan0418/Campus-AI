import sqlite3
import os

# ===============================
# Database Configuration
# ===============================

os.makedirs("database", exist_ok=True)

DB_NAME = "database/campus.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


# ===============================
# Initialize Database
# ===============================

def init_db():

    conn = connect_db()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Student Details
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

    # Placement Predictions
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

    # Recommendations
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recommendations(
        recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        title TEXT,
        description TEXT,
        priority TEXT
    )
    """)

    # Mock Interviews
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

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chatbot_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        question TEXT,
        answer TEXT,
       chat_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
        # Chat History
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chatbot_history(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        question TEXT,
        answer TEXT,
         chat_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
    
# ===============================
# Prediction Functions
# ===============================

def save_prediction(student_id, probability, status, career_score, role):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO predictions(
        student_id,
        placement_probability,
        placement_status,
        career_score,
        recommended_role
    )
    VALUES(?,?,?,?,?)
    """, (
        student_id,
        probability,
        status,
        career_score,
        role
    ))

    conn.commit()
    conn.close()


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
    """, (student_id,))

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


# ===============================
# Mock Interview Functions
# ===============================

def save_mock_interview(student_id, track, score,
                        strengths, weaknesses, feedback):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO mock_interviews(
        student_id,
        track,
        score,
        strengths,
        weaknesses,
        feedback
    )
    VALUES(?,?,?,?,?,?)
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

# =====================================
# Get Latest Mock Interview Result
# =====================================

def get_latest_mock_interview(student_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            track,
            score,
            strengths,
            weaknesses,
            feedback,
            interview_date
        FROM mock_interviews
        WHERE student_id = ?
        ORDER BY id DESC
        LIMIT 1
    """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    return result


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
    ORDER BY mock_interviews.interview_date DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


# ===============================
# Student Functions
# ===============================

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

    students = cursor.fetchall()

    conn.close()

    return students


# ===============================
# Dashboard Statistics
# ===============================

def count_students():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users WHERE role='student'")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def count_faculty():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users WHERE role='faculty'")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def count_predictions():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM predictions")

    total = cursor.fetchone()[0]

    conn.close()

    return total


def average_career_score():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(career_score) FROM predictions")

    score = cursor.fetchone()[0]

    conn.close()

    return score if score else 0


def get_dashboard_counts():

    return {
        "students": count_students(),
        "faculty": count_faculty(),
        "admin": count_admins(),
        "predictions": count_predictions()
    }


def count_admins():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users WHERE role='admin'")

    total = cursor.fetchone()[0]

    conn.close()

    return total

# ======================================
# Chatbot Functions
# ======================================

def save_chat(student_id, question, answer):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO chatbot_history
    (student_id, question, answer)
    VALUES(?,?,?)
    """, (
        student_id,
        question,
        answer
    ))

    conn.commit()
    conn.close()


def get_chat_history(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        question,
        answer,
        chat_date
    FROM chatbot_history
    WHERE student_id=?
    ORDER BY chat_date DESC
    """, (student_id,))

    data = cursor.fetchall()

    conn.close()

    return data


def get_all_chat_history():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        users.name,
        chatbot_history.question,
        chatbot_history.answer,
        chatbot_history.chat_date
    FROM chatbot_history
    JOIN users
    ON users.id = chatbot_history.student_id
    ORDER BY chatbot_history.chat_date DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data


def get_all_chat_history():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        users.name,
        chatbot_history.question,
        chatbot_history.answer,
        chatbot_history.chat_date
    FROM chatbot_history
    JOIN users
    ON users.id = chatbot_history.student_id
    ORDER BY chatbot_history.chat_date DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def get_student_profile(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        student_id,
        branch,
        semester,
        cgpa,
        attendance,
        backlogs,
        programming_skill,
        communication_skill,
        aptitude,
        problem_solving,
        projects,
        internship,
        certifications,
        hackathons
    FROM students
    WHERE user_id=?
    LIMIT 1
    """, (user_id,))

    row = cursor.fetchone()

    conn.close()

    if row:
        return {
            "student_id": row[0],
            "branch": row[1],
            "semester": row[2],
            "cgpa": row[3],
            "attendance": row[4],
            "backlogs": row[5],
            "programming_skill": row[6],
            "communication_skill": row[7],
            "aptitude": row[8],
            "problem_solving": row[9],
            "projects": row[10],
            "internship": row[11],
            "certifications": row[12],
            "hackathons": row[13]
        }

    return None

# ===============================
# Student Leaderboard
# ===============================

def get_student_leaderboard():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        users.id,
        users.name,
        COALESCE(MAX(predictions.career_score), 0),
        COALESCE(MAX(predictions.placement_probability), 0),
        COALESCE(MAX(mock_interviews.score), 0)

    FROM users

    LEFT JOIN predictions
        ON users.id = predictions.student_id

    LEFT JOIN mock_interviews
        ON users.id = mock_interviews.student_id

    WHERE users.role = 'student'

    GROUP BY users.id, users.name
    """)

    rows = cursor.fetchall()

    conn.close()

    leaderboard = []

    for row in rows:

        student_id = row[0]
        name = row[1]

        career_score = float(row[2] or 0)
        placement_probability = float(row[3] or 0)
        mock_score = float(row[4] or 0)

        overall_score = (
            career_score * 0.40
            + mock_score * 0.30
            + placement_probability * 0.30
        )

        leaderboard.append({
            "student_id": student_id,
            "name": name,
            "career_score": round(career_score, 1),
            "mock_score": round(mock_score, 1),
            "placement_probability": round(
                placement_probability, 1
            ),
            "overall_score": round(
                overall_score, 1
            )
        })

    leaderboard.sort(
        key=lambda x: x["overall_score"],
        reverse=True
    )

    for rank, student in enumerate(
        leaderboard,
        start=1
    ):
        student["rank"] = rank

    return leaderboard

def save_aptitude_result(
    student_id,
    score,
    total_questions,
    percentage,
    correct_answers,
    wrong_answers,
    performance
):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    # Create table if it does not exist
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS aptitude_results(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        score INTEGER,
        total_questions INTEGER,
        percentage REAL,
        correct_answers INTEGER,
        wrong_answers INTEGER,
        performance TEXT,
        test_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Save result
    cursor.execute("""
    INSERT INTO aptitude_results(
        student_id,
        score,
        total_questions,
        percentage,
        correct_answers,
        wrong_answers,
        performance
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        student_id,
        score,
        total_questions,
        percentage,
        correct_answers,
        wrong_answers,
        performance
    ))

    conn.commit()
    conn.close()

# =====================================
# Get Latest Aptitude Result
# =====================================

def get_latest_aptitude_result(student_id):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            score,
            total_questions,
            percentage,
            correct_answers,
            wrong_answers,
            performance,
            test_date
        FROM aptitude_results
        WHERE student_id = ?
        ORDER BY id DESC
        LIMIT 1
    """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    return result

def get_aptitude_history(student_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            score,
            total_questions,
            percentage,
            correct_answers,
            wrong_answers,
            performance,
            test_date
        FROM aptitude_results
        WHERE student_id = ?
        ORDER BY id DESC
    """, (student_id,))

    results = cursor.fetchall()

    conn.close()

    return results



def update_student_profile(
    user_id,
    cgpa,
    attendance,
    backlogs,
    programming_skill,
    communication_skill,
    aptitude,
    problem_solving,
    projects,
    internship,
    certifications,
    hackathons
):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Check whether a profile already exists
    cursor.execute(
        """
        SELECT student_id
        FROM students
        WHERE user_id = ?
        LIMIT 1
        """,
        (user_id,)
    )

    existing = cursor.fetchone()

    if existing:
        # ---------------------------------
        # Update existing profile
        # ---------------------------------
        cursor.execute(
            """
            UPDATE students
            SET
                cgpa = ?,
                attendance = ?,
                backlogs = ?,
                programming_skill = ?,
                communication_skill = ?,
                aptitude = ?,
                problem_solving = ?,
                projects = ?,
                internship = ?,
                certifications = ?,
                hackathons = ?
            WHERE user_id = ?
            """,
            (
                cgpa,
                attendance,
                backlogs,
                programming_skill,
                communication_skill,
                aptitude,
                problem_solving,
                projects,
                internship,
                certifications,
                hackathons,
                user_id
            )
        )

    else:
        # ---------------------------------
        # Create new profile
        # ---------------------------------
        cursor.execute(
            """
            INSERT INTO students (
                user_id,
                cgpa,
                attendance,
                backlogs,
                programming_skill,
                communication_skill,
                aptitude,
                problem_solving,
                projects,
                internship,
                certifications,
                hackathons
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                cgpa,
                attendance,
                backlogs,
                programming_skill,
                communication_skill,
                aptitude,
                problem_solving,
                projects,
                internship,
                certifications,
                hackathons
            )
        )

    conn.commit()
    conn.close()

# =====================================
# Certificate Eligibility
# =====================================

def get_student_mock_interview_count(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM mock_interviews
        WHERE student_id = ?
    """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    return result[0] if result else 0


def get_student_aptitude_count(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM aptitude_results
        WHERE student_id = ?
    """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    return result[0] if result else 0

# =====================================
# Certificate Database
# =====================================

def create_certificates_table():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS certificates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            certificate_type TEXT NOT NULL,
            score REAL,
            track TEXT,
            certificate_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
create_certificates_table()


# =====================================
# Save Certificate
# =====================================

def save_certificate(
    student_id,
    certificate_type,
    score,
    track
):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO certificates (
            student_id,
            certificate_type,
            score,
            track
        )
        VALUES (?, ?, ?, ?)
    """, (
        student_id,
        certificate_type,
        score,
        track
    ))

    conn.commit()
    conn.close()


# =====================================
# Get Student Certificates
# =====================================

def get_student_certificates(student_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            certificate_type,
            score,
            track,
            certificate_date
        FROM certificates
        WHERE student_id = ?
        ORDER BY id DESC
    """, (student_id,))

    results = cursor.fetchall()

    conn.close()

    return results


# =====================================
# Get All Certificates
# =====================================

def get_all_certificates():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            certificates.id,
            certificates.student_id,
            users.name,
            users.email,
            certificates.certificate_type,
            certificates.score,
            certificates.track,
            certificates.certificate_date
        FROM certificates
        JOIN users
        ON certificates.student_id = users.id
        ORDER BY certificates.id DESC
    """)

    results = cursor.fetchall()

    conn.close()

    return results
# ===============================
# Main
# ===============================

if __name__ == "__main__":
    init_db()
    print("✅ Database Initialized Successfully")