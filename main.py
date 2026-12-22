
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from pwdlib import PasswordHash

from database import get_connection, create_table

app = FastAPI()

# Allow frontend communication during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database table when server starts
create_table()

password_hash = PasswordHash.recommended()


class User(BaseModel):
    first_name: str
    last_name: str = ""
    email: EmailStr
    password: str
    contact: str
    gender: str


@app.post("/register")
def register(user: User):

    if len(user.password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least 8 characters"
        )

    hashed_password = password_hash.hash(user.password)

    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO users
            (first_name, last_name, email,
             password_hash, contact, gender)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                user.first_name,
                user.last_name,
                user.email,
                hashed_password,
                user.contact,
                user.gender
            )
        )

        connection.commit()

        return {
            "message": "Registration successful!"
        }

    except Exception as error:
        connection.rollback()

        if "UNIQUE constraint failed" in str(error):
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

        raise HTTPException(
            status_code=500,
            detail="Registration failed"
        )

    finally:
        connection.close()


@app.get("/")
def home():
    return {"message": "Registration API is running"}
