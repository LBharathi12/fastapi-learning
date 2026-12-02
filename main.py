from fastapi import FastAPI
app = FastAPI() #creates application object

@app.get("/")
def home():
    return {"Happy learning"}

@app.get("/about")
def about():
    return {
        "name" : "Lalitha",
        "role" : "Developer"
    }

@app.get("/profile")
def profile():
    return {
         "name": "Bharathi",
        "experience": "Software Engineer"
    }

@app.get("/skills")
def skills():
    return {
        "skills": [
            "Python",
            "FastAPI"
        ]
    }

@app.get("/contact")
def contact():
    return {
        "email": "bharathi@example.com",
        "city": "Chennai"
    }

@app.get("/company")
def company():
    return {
    "company": "Cognizant",
    "location": "Chennai"
    }

@app.get("/education")
def education():
    return {
    "degree": "ECE",
    "year": "2026"
}

@app.get("/career-goal")
def career():
    return {
    "goal": "Python Backend Developer"
}