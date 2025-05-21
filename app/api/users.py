from fastapi import APIRouter, Query

users_db = [
    {"id": "student_001", "username": "john_doe", "email": "john@example.com", "role": "student"},
    {"id": "teacher_001", "username": "dr_smith", "email": "smith@example.com", "role": "teacher"},
    {"id": "admin_001", "username": "admin_master", "email": "admin@example.com", "role": "admin"}
]

router = APIRouter()

@router.get("/users")
def list_users(role: str = Query(...)):
    return [u for u in users_db if u["role"] == role]
