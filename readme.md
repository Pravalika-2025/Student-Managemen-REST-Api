# Student Management REST API

## Project Overview
The Student Management REST API is a Python Flask-based application that manages student records using a SQLite database.

It supports CRUD operations such as creating, reading, updating, and deleting student details.

## Technologies Used
- Python
- Flask
- SQLite
- SQL
- Postman
- Email Validator

## Features
- Add new student records
- View all students
- View a student by ID
- Update student details
- Delete student records
- Email validation
- API key authentication
- JSON request and response handling
- Error handling

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| POST | `/students` | Add a student |
| GET | `/students` | Get all students |
| GET | `/students/<id>` | Get student by ID |
| PUT | `/students/<id>` | Update student |
| DELETE | `/students/<id>` | Delete student |

## Authentication

POST, PUT and DELETE requests require an API key.

Postman Headers:

- Key: `X-API-Key`
- Value: `mysecret123`

GET requests do not require authentication.

Note: The API key shown is for local demonstration only.

## Installation and Setup

1. Clone or download the project.
2. Open the project folder in VS Code.
3. Create a virtual environment:

```bash
py -m venv venv
```

4. Activate it in CMD:

```bash
venv\Scripts\activate.bat
```

5. Install dependencies:

```bash
python -m pip install flask email-validator
```

6. Run the application:

```bash
python app.py
```

7. Open:

`http://127.0.0.1:5000`

## Database

The application uses SQLite to store student records.

The students table contains:

- id
- name
- email
- department
- age

## Testing

All API endpoints can be tested using Postman.

The application validates required fields, email addresses and student IDs, and returns appropriate HTTP status codes.

## Conclusion

This project demonstrates the development of a REST API using Python Flask, SQLite database integration, CRUD operations, input validation, error handling and basic API authentication.