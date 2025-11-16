from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str
    role: str

class UserLogin(BaseModel):
    username: str
    password: str

class announcementCreate(BaseModel):
    title: str
    content: str

class announcementOut(BaseModel):
    id: int
    title: str
    content: str
    created_at: datetime

    class Config:
        orm_mode = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class lostandfound(BaseModel):
    title: str
    description: str
    is_found: bool



class LostAndFound(BaseModel):
    id: int
    title: str
    description: str
    is_found: bool
    created_at: datetime

    class Config:
        orm_mode = True