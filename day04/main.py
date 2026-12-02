from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {
        "message":"Path parameter examples"
    }

@app.get("/student/{student_id}")
def get_student(student_id: int):
    return {
        "student_id":student_id
    }

@app.get("/product/{product_id}")
def get_product(product_id: int):
    return {
        "product_id":product_id
    }

@app.get("/course/{course_id}")
def get_course(course_id: int):
    return {
        "course_id":course_id
    }

@app.get("/customer/{customer_id}")
def get_customerid(customer_id: int):
    return {
        "customer_id":customer_id
    }

@app.get("/order/{order_id}")
def get_orderid(order_id: int):
    return {
        "order_id":order_id
    }

@app.get("/company/{company_id}/employee/{employee_id}")
def get_details(company_id: int, employee_id: int):
    return {
        "company_id":company_id,
        "employee_id":employee_id
    }