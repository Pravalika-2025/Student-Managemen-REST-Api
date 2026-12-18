
from email_validator import validate_email, EmailNotValidError


def validate_student_data(data):

    if not isinstance(data, dict):
        return "Valid JSON object is required"

    required_fields = ["name", "email", "department", "age"]

    for field in required_fields:
        if field not in data or data[field] is None or data[field] == "":
            return f"{field} is required"

    # Validate text fields
    for field in ["name", "email", "department"]:
        if not isinstance(data[field], str) or not data[field].strip():
            return f"{field} must be valid text"

    # Validate age
    if isinstance(data["age"], bool) or not isinstance(data["age"], int) or data["age"] <= 0:
        return "Age must be a positive integer"

    # Validate email
    try:
        validate_email(
            data["email"].strip(),
            check_deliverability=False
        )
    except EmailNotValidError:
        return "Invalid email address"

    return None
