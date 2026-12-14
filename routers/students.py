from fastapi import APIRouter, HTTPException

from models.student import (
    Student,
    StudentUpdate,
    StudentResponse,
    StudentMessageResponse
)

router = APIRouter()

students = {
    1: {
        "name": "John Doe",
        "age": 25,
        "course": "Rust"
    },
    2: {
        "name": "Harry Maguire",
        "age": 32,
        "course": "ASP Dot Net"
    }
}

# Retrieve all students
@router.get("/students", response_model=dict[int, StudentResponse])
def get_students():
    return students

# Retrieve one student
@router.get("/students/{student_id}", response_model=StudentResponse)
def get_students(student_id: int):
    student = students.get(student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student

# Create a student
@router.post("/students", status_code=201, response_model=StudentMessageResponse)
def create_student(student: Student):
    new_id = max(students.keys(), default=0) + 1
    students[new_id] = student.model_dump()

    return {
        "message": "Student created successfully",
        "student_id": new_id,
        "student": students[new_id]
    }

# Completely update a student
@router.put("/students/{student_id}", response_model=StudentMessageResponse)
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found") 

    students[student_id] = student.model_dump()

    return {
        "message": "Student completely updated",
        "student_id": student_id,
        "student": students[student_id]
    }

# Partially update a student
@router.patch("/students/{student_id}", response_model=StudentMessageResponse)
def patch_student(student_id: int, student_update: StudentUpdate):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    partial_data = student_update.model_dump(exclude_unset=True)
    students[student_id].update(partial_data)

    return {
        "message": "Student partially updated",
        "student_id": student_id,
        "student": students[student_id]
    }

# Delete a student
@router.delete("/students/{student_id}", response_model=StudentMessageResponse)
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted successfully",
        "student_id": student_id,
        "student": deleted_student
    }

