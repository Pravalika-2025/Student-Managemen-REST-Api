
# Student Management REST API

## 1. Project Overview

The Student Management REST API is a Python-based backend application developed using Flask and SQLite.

It allows users to create, retrieve, update, and delete student records through RESTful API endpoints.

The application includes API key authentication, input validation, exception handling, and logging.

## 2. Objectives

- Develop RESTful API endpoints using Flask.
- Perform CRUD operations using SQLite.
- Implement API key authentication.
- Validate student input data.
- Handle errors and exceptions.
- Maintain application logs.
- Test API endpoints using Postman.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Flask | Backend framework |
| SQLite | Database |
| SQL | Database operations |
| Postman | API testing |
| email-validator | Email validation |
| Logging | Application monitoring |
| VS Code | Development environment |

## 4. Project Structure

```text
Student_management_api/
│
├── routes/
│   └── __init__.py
│
├── logs/
│   └── app.log
│
├── app.py
├── auth.py
├── validation.py
├── database.py
├── logger_config.py
├── requirements.txt
├── README.md
├── .gitignore
└── students.db
```

Note: The logs folder and database file are generated locally when the application runs. They are excluded from GitHub.

## 5. System Architecture

The application follows a modular architecture.

1. Client sends an HTTP request through Postman.
2. Flask receives the request.
3. Authentication module checks the API key for protected operations.
4. Validation module checks the input data.
5. Database module performs SQLite operations.
6. Flask returns a JSON response.
7. Logging module records application activities and errors.

## 6. Database Schema

Database Name: students.db

Table Name: students

| Column | Data Type | Constraint |
|---|---|---|
| id | INTEGER | Primary Key, Auto Increment |
| name | TEXT | NOT NULL |
| email | TEXT | UNIQUE, NOT NULL |
| department | TEXT | NOT NULL |
| age | INTEGER | NOT NULL |

## 7. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| POST | /students | Add a student |
| GET | /students | Retrieve all students |
| GET | /students/id | Retrieve one student |
| PUT | /students/id | Update a student |
| DELETE | /students/id | Delete a student |

POST, PUT, and DELETE require API key authentication.

Authentication Header:

X-API-Key: your_api_key

## 8. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd Student_management_api
```

### Step 3: Create virtual environment

```bash
py -m venv venv
```

### Step 4: Activate virtual environment (Windows CMD)

```cmd
venv\Scripts\activate.bat
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure API key (Windows CMD)

```cmd
set STUDENT_API_KEY=mysecret123
```

Use a secure key of your own when deploying.

### Step 7: Run application

```bash
python app.py
```

Application URL:

http://127.0.0.1:5000/

## 9. Input Validation and Error Handling

The application validates:

- Required student fields.
- Email address format.
- Positive integer age.
- Duplicate email addresses.
- Missing student records.
- Invalid or missing JSON input.
- Database operation errors.

## 10. API Authentication

The application uses API key authentication.

The client sends the API key through the X-API-Key request header.

If the key is invalid or missing, the API returns HTTP 401 Unauthorized.

## 11. Logging

The application uses Python's logging module.

Application activities and errors are recorded in:

logs/app.log

Logs help developers monitor application behaviour and identify errors.

## 12. API Testing

The application can be tested using Postman.

Testing includes:

- Creating student records.
- Retrieving student records.
- Updating student records.
- Deleting student records.
- Invalid email validation.
- Missing field validation.
- Incorrect API key authentication.
- Student not found errors.

## 13. Expected HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Student created |
| 400 | Invalid input |
| 401 | Unauthorized |
| 404 | Student not found |
| 409 | Duplicate email |
| 500 | Database error |

## 14. Conclusion

The Student Management REST API demonstrates practical backend application development using Python, Flask, SQLite, and RESTful API principles.

The project provides experience in modular programming, database integration, authentication, input validation, exception handling, logging, and API testing.
