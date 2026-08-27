from pydantic import BaseModel, EmailStr
from app.models.user import RoleEnum
import uuid

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: RoleEnum

class UserResponse(BaseModel):
    id: uuid.UUID
    email: EmailStr
    role: RoleEnum

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: str | None = None
