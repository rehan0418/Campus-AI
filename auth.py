import sqlite3
import bcrypt

DB_NAME = "database/campus.db"


def connect_db():
    return sqlite3.connect(DB_NAME)


# -------------------------
# Register User
# -------------------------
def register_user(name, email, password, role):

    conn = connect_db()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    ).decode()

    try:
        cursor.execute(
            """
            INSERT INTO users
            (name, email, password, role)
            VALUES (?, ?, ?, ?)
            """,
            (name, email, hashed_password, role)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# -------------------------
# Login User
# -------------------------
def login_user(email, password):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        name,
        email,
        password,
        role
    FROM users
    WHERE email=?
    """, (email,))

    user = cursor.fetchone()

    conn.close()

    if user:

        if bcrypt.checkpw(
            password.encode(),
            user[3].encode()
        ):

            return {
                "id": user[0],
                "name": user[1],
                "email": user[2],
                "role": user[4]
            }

    return None


# -------------------------
# Get User By ID
# -------------------------
def get_user(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        name,
        email,
        role
    FROM users
    WHERE id=?
    """, (user_id,))

    user = cursor.fetchone()

    conn.close()

    if user:
        return {
            "id": user[0],
            "name": user[1],
            "email": user[2],
            "role": user[3]
        }

    return None


# -------------------------
# Get All Users
# -------------------------
def get_all_users():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        name,
        email,
        role
    FROM users
    ORDER BY id
    """)

    users = cursor.fetchall()

    conn.close()

    return users


# -------------------------
# Delete User
# -------------------------
def delete_user(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM users
    WHERE id=?
    """, (user_id,))

    conn.commit()
    conn.close()


# -------------------------
# Count Users
# -------------------------
def total_users():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT COUNT(*)
    FROM users
    """)

    total = cursor.fetchone()[0]

    conn.close()

    return total
def get_all_users():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        id,
        name,
        email,
        role
    FROM users
    ORDER BY id
    """)

    users = cursor.fetchall()

    conn.close()

    return users


def delete_user(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM users
    WHERE id=?
    """,(user_id,))

    conn.commit()
    conn.close()


def count_users():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM users")

    total = cursor.fetchone()[0]

    conn.close()

    return total
def update_user(user_id, name, email, role):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE users
    SET
        name=?,
        email=?,
        role=?
    WHERE id=?
    """,
    (
        name,
        email,
        role,
        user_id
    ))

    conn.commit()
    conn.close()