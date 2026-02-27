from pydantic import EmailStr
from datetime import datetime
from app.databases.db import Base


class UserBase(Base):
    name: str
    email: EmailStr
    full_name: str
    date_of_birth: datetime
    role: str
    phone: str

class UserCreate(UserBase):
    password: str   
    role_id: int

class UserRead(UserBase):
    id: int
    role_id: int
    is_active: bool
    created_at: datetime

    class Config:
        orm_mode = True