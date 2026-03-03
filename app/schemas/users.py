from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=90)
    email: EmailStr
    full_name: str = Field(min_length=3, max_length=120)
    date_of_birth: Optional[datetime]
    phone: Optional[str] = Field(max_length=120)
    created_at: Optional[datetime] = None

class UserCreate(UserBase):
    password_hashed: str = Field(min_length=6)
    role_id: int

class UserUpdate(UserBase):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    full_name: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    phone: Optional[str] = None
    password_hashed: Optional[str] = None
    role_id: Optional[int] = None
    is_active: Optional[bool] = None
    updated_at: Optional[datetime] = None

class UserRead(UserBase):
    id: int 
    role_id: int

    class Config:
        orm_mode = True

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

