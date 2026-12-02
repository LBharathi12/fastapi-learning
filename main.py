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