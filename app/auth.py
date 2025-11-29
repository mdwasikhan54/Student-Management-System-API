import json
import os
import uuid
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from passlib.context import CryptContext

router = APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

USERS_FILE = "users.json"

class UserRegister(BaseModel):
    username: str
    password: str

def load_users() -> list:
    if not os.path.exists(USERS_FILE):
        return []
    with open(USERS_FILE, 'r') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_users(data: list):
    with open(USERS_FILE, 'w') as file:
        json.dump(data, file, indent=4)

def get_password_hash(password):
    return pwd_context.hash(password)


@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user: UserRegister):
    users_db = load_users()

    for existing_user in users_db:
        if existing_user["username"] == user.username:
            raise HTTPException(
                status_code=400, 
                detail="Username already exists"
            )

    new_user = {
        "id": str(uuid.uuid4()),
        "username": user.username,
        "password": get_password_hash(user.password) 
    }

    users_db.append(new_user)
    save_users(users_db)

    return {"message": "User registered successfully"}