
from functools import wraps
from flask import request, jsonify
import os

API_KEY = os.environ.get("STUDENT_API_KEY")


def require_api_key(function):
    @wraps(function)
    def wrapper(*args, **kwargs):

        key = request.headers.get("X-API-Key")

        if not API_KEY or key != API_KEY:
            return jsonify({
                "error": "Unauthorized access"
            }), 401

        return function(*args, **kwargs)

    return wrapper
