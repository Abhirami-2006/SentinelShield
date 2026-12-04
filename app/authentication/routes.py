from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
import sqlite3

from app.database import get_database_connection
from app.authentication.auth import hash_password, verify_password
from app.core.token import create_access_token
from app.core.security import get_current_user
router = APIRouter(prefix="/auth", tags=["Authentication"])


# REQUEST MODELS

class RegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: str
    password: str = Field(min_length=8)


class LoginRequest(BaseModel):
    username: str
    password: str


# USER REGISTRATION

@router.post("/register")
def register_user(user: RegisterRequest):

    hashed_password = hash_password(user.password)

    connection = get_database_connection()

    try:
        connection.execute(
            """
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
            """,
            (user.username, user.email, hashed_password)
        )

        connection.commit()

        return {
            "message": "User registered successfully",
            "username": user.username
        }

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Username or email already exists"
        )

    finally:
        connection.close()


# USER LOGIN

@router.post("/login")
def login_user(user: LoginRequest):

    connection = get_database_connection()

    try:
        result = connection.execute(
            "SELECT * FROM users WHERE username = ?",
            (user.username,)
        ).fetchone()

        if result is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid username or password"
            )

        if not verify_password(
            user.password,
            result["password_hash"]
        ):
            raise HTTPException(
                status_code=401,
                detail="Invalid username or password"
            )

        # Generate JWT access token
        access_token = create_access_token(
            data={"sub": user.username}
        )

        return {
            "message": "Login successful",
            "username": user.username,
            "access_token": access_token,
            "token_type": "bearer"
        }

    finally:
        connection.close()
# PROTECTED USER PROFILE API

@router.get("/me")
def get_user_profile(
    current_user: str = Depends(get_current_user)
):
    return {
        "message": "Authentication successful",
        "username": current_user,
        "access": "Authorized"
    }