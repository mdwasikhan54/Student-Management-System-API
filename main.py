import uuid
import json
import os
from fastapi import FastAPI, status, HTTPException, Header
from pydantic import BaseModel
from app.auth import router as auth_router


class StudentInput(BaseModel):
    name: str
    email: str
    age: int

class StudentUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None

class SuccessResponse(BaseModel):
    message: str = "Success"

class StudentView(BaseModel):
    id: str
    name: str | None = None
    email: str | None = None
    age: int | None = None

class StudentListSchema(BaseModel):
    total: int
    data: list[StudentView]

app = FastAPI()
app.include_router(auth_router, tags=["Authentication"])


JSON_FILENAME = 'student.json'

def load_json() -> list:
    """Load JSON file. If file doesn't exist or is empty, return empty list."""
    if not os.path.exists(JSON_FILENAME):
        return []
    
    with open(JSON_FILENAME, 'r') as file:
        try:
            data = json.load(file)
            return data
        except json.JSONDecodeError:
            return []

def save_to_json(data: list):
    """Save the list of students to the JSON file."""
    with open(JSON_FILENAME, 'w') as file:
        json.dump(data, file, indent=4)
        
def get_student_dictionary() -> dict:
    """
    Reads the JSON data and converts it into a dictionary (Hash Map)
    where keys are student IDs and values are student objects.
    This enables O(1) time complexity for lookups.
    """
    data = load_json()
    student_map = {student["id"]: student for student in data}
    return student_map

@app.post(
    "/students",
    status_code=status.HTTP_201_CREATED,
)
def create_student(
    data: StudentInput,
    x_language_code: str = Header(default='en'),
):
    db_data = load_json()
    
    
    if x_language_code == 'bn':
        
        message = "ছাত্র সফলভাবে তৈরি হয়েছে!"
    else:
        message = "Student Created Successfully!"
    
    new_student = {
        "id": str(uuid.uuid4()),
        "name": data.name,
        "age": data.age,
        "email": data.email,
    }
    
    db_data.append(new_student)
    save_to_json(db_data)
    
    return {"message": message, "student": new_student}


@app.get("/students", response_model=StudentListSchema)
def all_students(limit: int = 5, page: int = 1, search: str | None = None):
    db_data = load_json()
    
    if search:
        search = search.lower()
        db_data = [
            s for s in db_data 
            if search in s["name"].lower() or search in s["email"].lower()
        ]

    total_students = len(db_data)
    limit = min(limit, 20) 
    offset = (page - 1) * limit
    paginated_data = db_data[offset : offset + limit]
    
    return StudentListSchema(total=total_students, data=paginated_data)


@app.get("/students/{student_id}", response_model=StudentView)
def get_student(student_id: str):
        
    student_map = get_student_dictionary()

    if student_id in student_map:
        return student_map[student_id]
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Student not found!"
    )


@app.patch("/students/{student_id}", response_model=SuccessResponse)
def update_student(student_id: str, data: StudentUpdate):
    db_data = load_json()
    
    update_data = data.model_dump(exclude_unset=True)

    found = False
    for index, student in enumerate(db_data):
        if student["id"] == student_id:
            student.update(update_data)
            db_data[index] = student
            found = True
            break
    
    if not found:
        raise HTTPException(status_code=404, detail="Student not found to update")

    save_to_json(db_data)
    return SuccessResponse(message="Student Updated Successfully!")


@app.delete("/students/{student_id}")
def delete_student(student_id: str):
    db_data = load_json()
    
    new_db_data = [student for student in db_data if student["id"] != student_id]
    
    if len(db_data) == len(new_db_data):
        raise HTTPException(status_code=404, detail="Student not found to delete")
    
    save_to_json(new_db_data)
    
    return {"message": "Student Deleted successfully"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)