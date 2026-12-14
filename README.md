# FastAPI Students CRUD

A beginner-friendly Student Management REST API built using **Python and FastAPI**. This project demonstrates CRUD operations, request validation, response models, HTTP exception handling, and modular project organization using APIRouter.

## Features

- **GET** – Retrieve all students or a specific student.
- **POST** – Create a new student.
- **PUT** – Completely update an existing student.
- **PATCH** – Partially update student information.
- **DELETE** – Remove a student.
- **Pydantic Validation** – Validate incoming student data.
- **Response Models** – Control the structure of API responses.
- **HTTP Exception Handling** – Handle errors such as 404 Not Found.
- **Modular Structure** – Organize code using separate models and routers.

## Tech Stack

- Python
- FastAPI
- Pydantic

## Project Structure

```text
fastapi-student-crud/
│
├── models/
│   ├── __init__.py
│   └── student.py
│
├── routers/
│   ├── __init__.py
│   └── students.py
│
├── main.py
├── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/fastapi-student-crud.git
```

### 2. Navigate to the project directory

```bash
cd fastapi-student-crud
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install "fastapi[standard]"
```

## Run the Application

Start the development server:

```bash
fastapi dev main.py
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

You can use Swagger UI to test all available endpoints directly from your browser.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | Retrieve all students |
| GET | `/students/{student_id}` | Retrieve a specific student |
| POST | `/students` | Create a new student |
| PUT | `/students/{student_id}` | Completely update a student |
| PATCH | `/students/{student_id}` | Partially update a student |
| DELETE | `/students/{student_id}` | Delete a student |

## Example Request

### Create a Student

**Endpoint:**

```text
POST /students
```

**Request Body:**

```json
{
    "name": "Ram",
    "age": 22,
    "course": "Python"
}
```

**Example Response:**

```json
{
    "message": "Student created successfully",
    "student_id": 3,
    "student": {
        "name": "Ram",
        "age": 22,
        "course": "Python"
    }
}
```

## Data Validation

The API uses Pydantic models to validate student information.

- Student name must contain at least 2 characters.
- Student age must be greater than 0.
- Required fields must be provided.
- PATCH requests allow updating selected fields.

Invalid input automatically generates a validation error.

## Error Handling

The API uses FastAPI's `HTTPException` to handle common errors.

| Status Code | Description |
|---|---|
| 201 | Student successfully created |
| 400 | Bad request |
| 404 | Student not found |
| 422 | Validation error |

## Current Limitations

- Student records are stored in a Python dictionary.
- Data is temporary and resets when the application restarts.
- No database integration or authentication is implemented yet.

## Learning Objectives

This project was developed as part of my journey to learn backend development with Python and FastAPI.

Through this project, I practiced:

- Building REST APIs.
- Understanding HTTP methods.
- Working with Pydantic models.
- Implementing CRUD operations.
- Handling HTTP errors.
- Organizing FastAPI applications using multiple files and APIRouter.

## Future Improvements

- Integrate SQLite or PostgreSQL.
- Add user authentication and authorization.
- Implement database-based CRUD operations.
- Add automated API testing.

## Author

GitHub: https://github.com/Krishna-Khadka

---

If you find this project useful, consider giving the repository a ⭐ on GitHub!