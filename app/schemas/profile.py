# app/schemas/profile.py

from pydantic import BaseModel


# 🔹 Create Profile
class ProfileCreate(BaseModel):
    name: str
    is_kid: bool = False
    avatar: str | None = None


# 🔹 Update Profile
class ProfileUpdate(BaseModel):
    name: str | None = None
    is_kid: bool | None = None
    avatar: str | None = None


# 🔹 Response
class ProfileResponse(BaseModel):
    id: int
    name: str
    is_kid: bool
    avatar: str | None

    class Config:
        from_attributes = True