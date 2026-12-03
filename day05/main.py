from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {
        "message":"Query parameters"
    }

@app.get("/products")
def get_products(category: str):
    return {
        "category":category
    }

@app.get("/employee")
def get_employee(department: str):
    return {
        "department":department
    }

@app.get("/books")
def get_books(author: str):
    return {
        "author": author
    }

@app.get("/movies")
def get_movies(language: str):
    return {
        "language": language
    }

@app.get("/jobs")
def get_jobdetails(language: str, experience: int):
    return {
        "language" : language,
        "experience": experience
    }

@app.get("/courses")
def get_courselevel(level: str):
    return {
        "level":level
    }

@app.get("/test")
def testing(age: int):
    return {
        "age":age
    }