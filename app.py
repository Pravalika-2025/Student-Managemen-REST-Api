
from flask import Flask, jsonify, request
from database import get_db_connection, create_table
from email_validator import validate_email, EmailNotValidError
from functools import wraps

app = Flask(__name__)

# Demo API key for internship project
API_KEY = "mysecret123"


# API authentication decorator
def require_api_key(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        key = request.headers.get("X-API-Key")

        if key != API_KEY:
            return jsonify({"error": "Unauthorized access"}), 401

        return function(*args, **kwargs)

    return wrapper


# Email validation
def is_valid_email(email):
    try:
        validate_email(email, check_deliverability=False)
        return True
    except EmailNotValidError:
        return False


# Home route
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to Student Management API",
        "status": "Running successfully"
    })


# Create student
@app.route("/students", methods=["POST"])
@require_api_key
def add_student():
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["name", "email", "department", "age"]

    for field in required_fields:
        if field not in data or data[field] in (None, ""):
            return jsonify({"error": f"{field} is required"}), 400

    if not isinstance(data["age"], int) or data["age"] <= 0:
        return jsonify({"error": "Age must be a positive integer"}), 400

    if not is_valid_email(data["email"]):
        return jsonify({"error": "Invalid email address"}), 400

    conn = get_db_connection()

    try:
        conn.execute(
            "INSERT INTO students (name, email, department, age) VALUES (?, ?, ?, ?)",
            (data["name"], data["email"], data["department"], data["age"])
        )
        conn.commit()

        return jsonify({"message": "Student added successfully"}), 201

    except Exception:
        return jsonify({"error": "Email already exists or invalid data"}), 400

    finally:
        conn.close()


# Get all students
@app.route("/students", methods=["GET"])
def get_students():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()

    return jsonify([dict(student) for student in students])


# Get one student
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    conn = get_db_connection()
    student = conn.execute(
        "SELECT * FROM students WHERE id = ?", (student_id,)
    ).fetchone()
    conn.close()

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(dict(student))


# Update student
@app.route("/students/<int:student_id>", methods=["PUT"])
@require_api_key
def update_student(student_id):
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    required_fields = ["name", "email", "department", "age"]

    for field in required_fields:
        if field not in data or data[field] in (None, ""):
            return jsonify({"error": f"{field} is required"}), 400

    if not isinstance(data["age"], int) or data["age"] <= 0:
        return jsonify({"error": "Age must be a positive integer"}), 400

    if not is_valid_email(data["email"]):
        return jsonify({"error": "Invalid email address"}), 400

    conn = get_db_connection()

    try:
        result = conn.execute(
            """UPDATE students
               SET name = ?, email = ?, department = ?, age = ?
               WHERE id = ?""",
            (
                data["name"], data["email"],
                data["department"], data["age"], student_id
            )
        )
        conn.commit()

        if result.rowcount == 0:
            return jsonify({"error": "Student not found"}), 404

        return jsonify({"message": "Student updated successfully"})

    except Exception:
        return jsonify({"error": "Email already exists or invalid data"}), 400

    finally:
        conn.close()


# Delete student
@app.route("/students/<int:student_id>", methods=["DELETE"])
@require_api_key
def delete_student(student_id):
    conn = get_db_connection()

    result = conn.execute(
        "DELETE FROM students WHERE id = ?", (student_id,)
    )
    conn.commit()
    conn.close()

    if result.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"})


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
