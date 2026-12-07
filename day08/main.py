from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name:str
    age:int
    department:str

@app.put("/student{student_id}")
def update_student(student_id:int, student:Student):
    return {
        "student_id":student_id,
        "message":"Profile updated",
        "student_profile":student
    }

class Product(BaseModel):
    name: str
    price: float
    quantity: int


@app.put("/product/{product_id}")
def update_product(
    product_id: int,
    product: Product
):
    return {
        "product_id": product_id,
        "updated_product": product
    }


class Employee(BaseModel):
    name: str
    department: str
    experience: int


@app.put("/employee/{employee_id}")
def update_employee(
    employee_id: int,
    employee: Employee
):
    return {
        "employee_id": employee_id,
        "updated_employee": employee
    }

class Course(BaseModel):
    name:str
    duration:int

@app.put("/course/{course_id}")
def update_course(course_id:int, course:Course):
    return {
        "course_id":course_id,
        "message":"course details updated",
        "course_details":course
    }

class Book(BaseModel):
    title:str
    author:str

@app.put("/book/{book_id}")
def update_book(book_id:int, book:Book):
    return {
        "book_id":book_id,
        "message":"book details updated",
        "book_details":book
    }


class Movie(BaseModel):
    title:str
    language:str
    rating:float

@app.put("/movie/{movie_id}")
def update_movie(movie_id: movie_id, movie:Movie):
    return {
        "movie_id":movie_id,
        "message":"movie updated successfully",
        "movie_details":movie
    }

class Job(BaseModel):
    role:str
    experience:int
    location:str

@app.put("/job/{job_id}")
def update_job(job_id:int,job:Job):
    return {
        "job_id":job_id,
        "message":"job details updated",
        "job_details":job
    }