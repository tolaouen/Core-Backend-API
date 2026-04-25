from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional

class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=90)
    email: EmailStr
    first_name: str = Field(min_length=3, max_length=120)
    last_name: str = Field(min_length=3, max_length=120)
    date_of_birth: Optional[datetime] = None
    gender: Optional[str] = None
    phone: Optional[str] = Field(default=None, max_length=120)

class UserCreate(UserBase):
    password: str = Field(min_length=6)
    verify_password: str = Field(min_length=6)
    role_id: Optional[int] = None

class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    date_of_birth: Optional[datetime] = None
    phone: Optional[str] = Field(default=None, max_length=120)
    password: Optional[str] = Field(default=None, min_length=6)
    verify_password: Optional[str] = Field(default=None, min_length=6)
    password_hashed: Optional[str] = None
    gender: Optional[str] = None
    role_id: Optional[int] = None
    is_active: Optional[bool] = None
    updated_at: Optional[datetime] = None

class UserRead(UserBase):
    id: int
    role_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

