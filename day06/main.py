from fastapi import FastAPI
app = FastAPI()

@app.post("/")
def home():
    return {
        "message":"POST Request Examples"
    }

@app.post("/student")
def create_student():
    return {
        "student_id":101,
        "name":"Lalitha",
        "message":"student created"
    }

@app.post("/product")
def create_product():
    return {
        "product_id":1,
        "product_name":"Laptop",
        "message":"Product created"
    }

@app.post("/employee")
def create_employee():
    return {
        "employee_id":1001,
        "name":"Bharathi",
        "message":"Employee created"
    }

@app.post("/courses")
def create_course():
    return {
        "course_id":"C101",
        "name":"FastAPI",
        "message":"Course created"
    }

@app.post("/Books")
def create_book():
    return {
        "Book_id":"B101",
        "name":"python basics",
        "message":"Book created"
    }

@app.post("/movie")
def create_movie():
    return {
        "movie_id":"M101",
        "movie_name":"Little mice",
        "message":"movie created"
    }

@app.post("/job")
def create_job():
    return {
        "job_id":"J101",
        "job_name":"Python developer",
        "message":"Job created"
    }