from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Employee(BaseModel):
    name:str
    department:str
    experience:int

employees = {}

@app.post("/employees/{employee_id}")
def create_employee(employee_id:str, employee:Employee):
    if employee_id in employees:
        return {
            "message":"employee details already exist"
        }
    employees[employee_id] = employee
    return {
        "message":"Details created",
        "employee_details":employee
    }

@app.get("/employees/{employee_id}")
def get_employee_id(employee_id:str):
    if employee_id not in employees:
        return {
            "message":"resource does not exist"
        }
    return {
        "employee_details":employees[employee_id]
    }

@app.get("/employees")
def get_all_employees():
    return employees

@app.put("/employees/{employee_id}")
def update_employee(employee_id:str, employee:Employee):
    if employee_id not in employees:
        return {
            "message":"resource not found"
        }
    employees[employee_id] = employee
    return {
        "message":"employee details updated",
        "employee_details":employee
    }

@app.delete("/employees/{employee_id}")
def delete_employee(employee_id:str):
    if employee_id not in employees:
        return {
            "message":"resource not found"
        }
    deleted_employee = employees.pop(employee_id)
    return {
        "message":"employee deleted",
        "deleted_employee":deleted_employee
    }