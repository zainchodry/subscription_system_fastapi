# app/schemas/user.py

from pydantic import BaseModel, EmailStr


# 🔹 Register
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str


# 🔹 Login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# 🔹 Response
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_active: bool

    class Config:
        from_attributes = True


# 🔹 Change Password
class ChangePassword(BaseModel):
    old_password: str
    new_password: str


# 🔹 Forgot Password
class ForgotPassword(BaseModel):
    email: EmailStr


# 🔹 Reset Password
class ResetPassword(BaseModel):
    password: str
    confirm_password: str

class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"
