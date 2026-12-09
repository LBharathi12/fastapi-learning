from fastapi import FastAPI
app = FastAPI()

@app.delete("/student/{student_id}")
def delete_student(student_id:int):
    return {
        "message":"student details deleted",
        "student_id":student_id
    }

@app.delete("/product/{product_id}")
def delete_product(product_id: int):
    return {
        "message": "Product deleted",
        "product_id": product_id
    }

@app.delete("/employee/{employee_id}")
def delete_employee(employee_id: int):
    return {
        "message": "Employee deleted",
        "employee_id": employee_id
    }

@app.delete("/course/{course_id}")
def delete_course(course_id:int):
    return {
        "message":"course details deleted",
        "course_id":course_id
    }

@app.delete("/book/{book_id}")
def delete_book(book_id:int):
    return {
        "message":"book details deleted",
        "book_id":book_id
    }

@app.delete("/movie/{movie_id}")
def delete_movie(movie_id:str):
    return {
        "message":"Movie deleted",
        "movie_id":movie_id
    }

@app.delete("/job/{job_id}")
def delete_job(job_id:str):
    return {
        "message":"Job deleted",
        "job_id":job_id
    }

@app.delete("/customer/{customer_id}")
def delete_customer(customer_id:str):
    return {
        "message":"customer deleted",
        "customer_id":customer_id
    }