
from flask import Flask, jsonify, request
import sqlite3
import logging

from database import get_db_connection, create_table
from auth import require_api_key
from validation import validate_student_data
from logger_config import setup_logger


app = Flask(__name__)
logger = setup_logger()


# Home route
@app.route("/", methods=["GET"])
def home():
    logger.info("Home endpoint accessed")

    return jsonify({
        "message": "Welcome to Student Management API",
        "status": "Running successfully"
    })


# Create student
@app.route("/students", methods=["POST"])
@require_api_key
def add_student():

    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"error": "Valid JSON data is required"}), 400

    error = validate_student_data(data)

    if error:
        return jsonify({"error": error}), 400

    conn = None

    try:
        conn = get_db_connection()

        cursor = conn.execute(
            """INSERT INTO students
            (name, email, department, age)
            VALUES (?, ?, ?, ?)""",
            (
                data["name"].strip(),
                data["email"].strip(),
                data["department"].strip(),
                data["age"]
            )
        )

        conn.commit()

        logger.info("Student created with ID %s", cursor.lastrowid)

        return jsonify({
            "message": "Student added successfully",
            "student_id": cursor.lastrowid
        }), 201

    except sqlite3.IntegrityError:
        logger.warning("Duplicate student email attempted")
        return jsonify({"error": "Email already exists"}), 409

    except sqlite3.Error:
        logger.exception("Database error while adding student")
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if conn:
            conn.close()


# Get all students
@app.route("/students", methods=["GET"])
def get_students():

    conn = None

    try:
        conn = get_db_connection()
        students = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

        return jsonify([dict(student) for student in students]), 200

    except sqlite3.Error:
        logger.exception("Failed to retrieve students")
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if conn:
            conn.close()


# Get one student
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):

    conn = None

    try:
        conn = get_db_connection()

        student = conn.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        if student is None:
            return jsonify({"error": "Student not found"}), 404

        return jsonify(dict(student)), 200

    except sqlite3.Error:
        logger.exception("Failed to retrieve student")
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if conn:
            conn.close()


# Update student
@app.route("/students/<int:student_id>", methods=["PUT"])
@require_api_key
def update_student(student_id):

    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"error": "Valid JSON data is required"}), 400

    error = validate_student_data(data)

    if error:
        return jsonify({"error": error}), 400

    conn = None

    try:
        conn = get_db_connection()

        result = conn.execute(
            """UPDATE students
            SET name = ?, email = ?, department = ?, age = ?
            WHERE id = ?""",
            (
                data["name"].strip(),
                data["email"].strip(),
                data["department"].strip(),
                data["age"],
                student_id
            )
        )

        if result.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        conn.commit()

        logger.info("Student updated: ID %s", student_id)

        return jsonify({
            "message": "Student updated successfully"
        }), 200

    except sqlite3.IntegrityError:
        logger.warning("Duplicate email during student update")
        return jsonify({"error": "Email already exists"}), 409

    except sqlite3.Error:
        logger.exception("Failed to update student")
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if conn:
            conn.close()


# Delete student
@app.route("/students/<int:student_id>", methods=["DELETE"])
@require_api_key
def delete_student(student_id):

    conn = None

    try:
        conn = get_db_connection()

        result = conn.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        if result.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        conn.commit()

        logger.info("Student deleted: ID %s", student_id)

        return jsonify({
            "message": "Student deleted successfully"
        }), 200

    except sqlite3.Error:
        logger.exception("Failed to delete student")
        return jsonify({"error": "Database operation failed"}), 500

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    create_table()
    logger.info("Student Management API started")
    app.run(debug=True)
