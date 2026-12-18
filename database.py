
import sqlite3
import logging

DATABASE_NAME = "students.db"

logger = logging.getLogger(__name__)


def get_db_connection():
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        conn.row_factory = sqlite3.Row
        return conn

    except sqlite3.Error:
        logger.exception("Database connection failed")
        raise


def create_table():
    conn = None

    try:
        conn = get_db_connection()

        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                department TEXT NOT NULL,
                age INTEGER NOT NULL
            )
        """)

        conn.commit()
        logger.info("Students table created or already exists")

    except sqlite3.Error:
        logger.exception("Failed to create students table")
        raise

    finally:
        if conn:
            conn.close()
