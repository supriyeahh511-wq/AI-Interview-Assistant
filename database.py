import sqlite3

conn = sqlite3.connect("interview.db", check_same_thread=False)
cursor = conn.cursor()

# Create Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
""")

# Create Reports Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS reports(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    role TEXT,
    score TEXT,
    feedback TEXT
)
""")

conn.commit()


def register_user(username, password):
    cursor.execute(
        "INSERT INTO users(username, password) VALUES (?, ?)",
        (username, password)
    )
    conn.commit()


def login_user(username, password):
    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    )
    return cursor.fetchone()


def save_report(username, role, score, feedback):
    cursor.execute(
        "INSERT INTO reports(username, role, score, feedback) VALUES (?, ?, ?, ?)",
        (username, role, score, feedback)
    )
    conn.commit()


def get_reports(username):
    cursor.execute(
        "SELECT * FROM reports WHERE username=?",
        (username,)
    )
    return cursor.fetchall()