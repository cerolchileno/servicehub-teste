from pydantic import BaseModel, EmailStr, Field
from datetime import datetime

class RegisterUserDTO(BaseModel):
    name: str = Field(min_length=3)
    email: EmailStr
    password: str = Field(min_length=6)
    role: str
    specialty: str | None = None

class LoginDTO(BaseModel):
    email: EmailStr
    password: str

class UserOutputDTO(BaseModel):
    id: str
    name: str
    email: str
    role: str
    specialty: str | None = None
    created_at: datetime

class AuthOutputDTO(BaseModel):
    token: str
    user: UserOutputDTO
