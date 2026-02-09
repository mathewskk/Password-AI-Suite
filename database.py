import sqlite3
from datetime import datetime

DB_NAME = "passwords.db"


# -----------------------------
# CREATE DATABASE
# -----------------------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            password TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


# -----------------------------
# SAVE PASSWORD
# -----------------------------
def save_password(name, password):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO passwords (name, password, created_at)
        VALUES (?, ?, ?)
    """, (name, password, datetime.now()))

    conn.commit()
    conn.close()


# -----------------------------
# FETCH PASSWORDS
# -----------------------------
def get_passwords():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM passwords")
    rows = cursor.fetchall()

    conn.close()
    return rows


# -----------------------------
# DELETE PASSWORD
# -----------------------------
def delete_password(pid):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM passwords WHERE id=?", (pid,))

    conn.commit()
    conn.close()
