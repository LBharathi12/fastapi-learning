from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name:str
    age:int
    department:str

students = {}

@app.post("/students/{student_id}")
def create_student(student_id:int, student:Student):
    students[student_id] = student
    return {
        "message":"Student details created",
        "student_id":student_id,
        "student_details":student
    }

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student_by_id(student_id:int):
    return students.get(student_id,"Record not found")

@app.put("/students/{student_id}")
def update_student(student_id:int, student:Student):
    students[student_id] = student
    return {
        "message":"Details updated",
        "student_details":student
    }

@app.delete("/students/{student_id}")
def delete_student(student_id:int):
    if student_id in students:
        deleted_student = students.pop(student_id)
        return {
            "message":"student deleted successfully",
            "deleted_student":deleted_student
        }
    return {
        "message":"student not found"
    }