from typing import Optional
from fastapi import FastAPI, Path
from pydantic import BaseModel

app = FastAPI() # this is the main FastAPI app instance

students = {
    1: {
        "name": "John Doe", 
        "age": 20,
        "class_name": "Physics"
    }
}

class Student(BaseModel):
    name: str
    age: int
    class_name: str = None

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    class_name: Optional[str] = None

    

@app.get("/")
def index():
    return {'name': 'First Data'}

@app.get("/get-student/{student_id}")
def get_student(student_id: int = Path(..., description="The ID of the student to retrieve", gt=0, lt=3)):
    student = students.get(student_id)
    if student:
        return student
    return {"error": "Student not found"}

@app.get("/get-by-name/{students_id}")
def get_student_by_name(*, students_id: int, name: Optional[str] = None, test: int):
    for student_id in students:
        if students[student_id]["name"] == name:
            return students[student_id]
    return {"error": "Student not found"}

@app.post("/create-student/{student_id}")
def create_student(student_id: int, student: Student):
    if student_id  in students: 
        return {"error": "Student already exists"}
    students[student_id] = student
    return {"message": "Student created successfully"}

@app.put("/update-student/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    if student_id not in students:
        return {"error": "Student not found"}
    for key, value in student.model_dumpw(exclude_unset=True).items():
        students[student_id][key] = value
    return {"message": "Student updated successfully"}

@app.delete("/delete-student/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        return {"error": "Student not found"}
    del students[student_id]
    return {"message": "Student deleted successfully"}
