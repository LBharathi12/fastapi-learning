from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to student management API"
    }

@app.get("/students")
def get_students():
    return {
        "students": [
            "Meenu",
            "Pravi",
            "Sami",
            "Bharathi"
        ]
    }

@app.get("/students/count")
def students_count():
    return {
        "total_students": 4
    }

@app.get("/students/topper")
def student_topper():
    return {
        "name": "Pravi",
        "score": 95
    }

@app.get("/courses")
def get_courses():
    return {
        "courses": [
            "Python",
            "FastAPI",
            "SQL"
        ]
    }

@app.get("/college")
def college():
    return {
        "college":"Mepco"
    }

@app.get("/employee")
def employee():
    return {
        "id": 101,
        "name": "Bharathi",
        "designation": "Software Engineer"
    }

@app.get("/company")
def company():
    return {
        "company": "Cognizant",
        "location": "Chennai"
    }

@app.get("/project")
def project():
    return {
        "project": "Student Management System"
    }
