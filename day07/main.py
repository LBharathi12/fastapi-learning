from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name:str
    age:int
    department:str

@app.post("/student")
def create_student(student: Student):
    return {
        "message":"Student profile created",
        "student_details": student
    }

class Employee(BaseModel):
    name: str
    department: str
    experience: int


@app.post("/employee")
def create_employee(employee: Employee):
    return {
        "employee": employee
    }

class Product(BaseModel):
    name: str
    price: float
    quantity: int


@app.post("/product")
def create_product(product: Product):
    return {
        "product": product
    }

class Course(BaseModel):
    name:str
    duration:int

@app.post("/course")
def create_course(course: Course):
    return {
        "message":"course details",
        "course_details":course
    }

class Book(BaseModel):
    title:str
    author:str

@app.post("/book")
def create_book(book:Book):
    return {
        "message":"Book details added",
        "book":book
    }

class Movie(BaseModel):
    title:str
    language:str
    rating:float

@app.post("/movie")
def create_movie(movie:Movie):
    return {
        "message":"Movie details added",
        "movie_details":movie
    }

class Job(BaseModel):
    role:str
    experience:int
    location:str

@app.post("/job")
def create_post(job:Job):
    return {
        "message":"Job created",
        "job_details":job
    }