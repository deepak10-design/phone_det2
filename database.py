import sqlite3
import os


class Database:

    def __init__(self):

        # Create database folder if it doesn't exist
        os.makedirs("database", exist_ok=True)

        # Connect to SQLite database
        self.conn = sqlite3.connect("database/phone_usage.db")
        self.cursor = self.conn.cursor()

        # Create table
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS phone_usage (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            date TEXT,

            time TEXT,

            face_path TEXT,

            screenshot_path TEXT,

            confidence REAL,

            status TEXT,

            camera TEXT
        )
        """)

        self.conn.commit()

    def insert(
        self,
        date,
        time,
        face_path,
        screenshot_path,
        confidence,
        status,
        camera
    ):

        self.cursor.execute("""
        INSERT INTO phone_usage
        (
            date,
            time,
            face_path,
            screenshot_path,
            confidence,
            status,
            camera
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            date,
            time,
            face_path,
            screenshot_path,
            confidence,
            status,
            camera
        ))

        self.conn.commit()

    def fetch_all(self):

        self.cursor.execute("SELECT * FROM phone_usage")
        return self.cursor.fetchall()

    def close(self):

        self.conn.close()