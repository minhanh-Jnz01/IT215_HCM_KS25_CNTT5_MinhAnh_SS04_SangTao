from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional


app = FastAPI(title="Student Register API")


class StudentRegister(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int = Field(..., ge=15, le=60)
    phone: str = Field(..., min_length=10, max_length=11)
    course: str
    note: Optional[str] = Field(default=None, max_length=200)

    @field_validator("full_name")
    @classmethod
    def validate_full_name(cls, value):
        if value.strip() == "":
            raise ValueError("Họ tên không được để trống")
        return value.strip().title()

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, value):
        if not value.isdigit():
            raise ValueError("Số điện thoại chỉ được chứa chữ số")
        return value

    @field_validator("course")
    @classmethod
    def validate_course(cls, value):
        if value.strip() == "":
            raise ValueError("Khóa học không được để trống")
        return value.strip().lower()

    @field_validator("note")
    @classmethod
    def normalize_note(cls, value):
        if value is not None:
            return value.strip().lower()
        return value


@app.get("/")
def home():
    return {
        "message": "Student Register API"
    }


@app.post("/students/register", status_code=201)
def register_student(student: StudentRegister):
    register_code = "STU001"

    return {
        "message": "Đăng ký học viên thành công",
        "register_code": register_code,
        "data": {
            "full_name": student.full_name,
            "email": student.email,
            "age": student.age,
            "phone": student.phone,
            "course": student.course,
            "note": student.note
        }
    }