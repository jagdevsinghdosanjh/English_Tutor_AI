from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr, Field
from app.database import connect
from app.utils.security import hash_password, verify_password
from app.utils.token import create_access_token

router = APIRouter()


class RegisterRequest(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


def public_user(row):
    return {"id": row["id"], "name": row["name"], "email": row["email"], "level": row["level"], "xp": row["xp"], "coins": row["coins"], "streak": row["streak"]}


@router.post("/register")
def register(data: RegisterRequest):
    with connect() as db:
        try:
            cursor = db.execute("INSERT INTO users(name,email,password_hash) VALUES(?,?,?)", (data.name.strip(), data.email.lower(), hash_password(data.password)))
            user = db.execute("SELECT id,name,email,level,xp,coins,streak FROM users WHERE id=?", (cursor.lastrowid,)).fetchone()
        except Exception as exc:
            if "UNIQUE" in str(exc):
                raise HTTPException(status_code=409, detail="An account with this email already exists")
            raise
    return {"access_token": create_access_token(user["id"]), "token_type": "bearer", "user": public_user(user)}


@router.post("/login")
def login(data: LoginRequest):
    with connect() as db:
        row = db.execute("SELECT * FROM users WHERE email=?", (data.email.lower(),)).fetchone()
    if not row or not verify_password(data.password, row["password_hash"]):
        raise HTTPException(status_code=401, detail="Email or password is incorrect")
    return {"access_token": create_access_token(row["id"]), "token_type": "bearer", "user": public_user(row)}
