# Day 10 - Student Management System API

## What We Built

A complete CRUD application using FastAPI.

CRUD:

POST   -> Create

GET    -> Read

PUT    -> Update

DELETE -> Delete

---

## Why This Project Matters

Almost every backend application performs CRUD operations.

Examples:

- Student Management System
- Employee Management System
- Inventory Management
- E-Commerce Products

---

## Key Concepts Used

### Pydantic

Used for data validation.

Example:

class Student(BaseModel)

---

### Path Parameters

Used to identify a student.

Example:

/students/1

---

### POST

Creates records.

POST /students/1

---

### GET

Reads records.

GET /students

---

### PUT

Updates records.

PUT /students/1

---

### DELETE

Removes records.

DELETE /students/1

---

## Common Mistakes

1. Forgetting Path Parameters

Wrong:

/students

Correct:

/students/{student_id}

---

2. Wrong Data Type

age: int

Sending:

{
  "age": "twenty"
}

causes validation error.

---

## Interview Questions

Q. What is CRUD?

Create, Read, Update and Delete.

Q. Why use Pydantic?

Automatic validation of incoming data.

Q. Why Path Parameters?

To identify a specific resource.

---

## What Recruiters Expect

A backend developer should:

- Understand REST APIs
- Understand CRUD
- Know HTTP Methods
- Know Request/Response Lifecycle
- Design APIs consistently

---

## Quick Revision

POST -> Create

GET -> Read

PUT -> Update

DELETE -> Delete

Student Model -> BaseModel

Validation -> Pydantic

Dynamic Routes -> Path Parameters