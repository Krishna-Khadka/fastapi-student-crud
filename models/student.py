from pydantic import BaseModel, Field

# Model for creating and completely updating students
class Student(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(gt=0)
    course: str

# Model for partial updates
class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2)
    age: int | None = Field(default=None, gt=0)
    course: str | None = None

class StudentResponse(BaseModel):
    name: str
    age: int
    course: str

# Response model for messages
class StudentMessageResponse(BaseModel):
    message: str
    student_id: int | None = None
    student: StudentResponse | None = None