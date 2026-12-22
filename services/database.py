import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).parent.parent / "data" / "students.db"


def get_connection():
    connection = sqlite3.connect(DB_FILE)
    return connection


def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
       CREATE TABLE IF NOT EXISTS STUDENTS(
            student_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            student_group TEXT NOT NULL
       )
    """)

    cursor.execute("""
           CREATE TABLE IF NOT EXISTS grades (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               student_id TEXT NOT NULL,
               grade INTEGER NOT NULL,
               FOREIGN KEY (student_id)
                   REFERENCES students(student_id)
                   ON DELETE CASCADE
           )
       """)

    connection.commit()
    connection.close()
