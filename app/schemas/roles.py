
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class RolesBase(BaseModel):
    name: str = Field(min_length=3, max_length=90)
    description: str = Field(min_length=3, max_length=255)
    status: str = Field(min_length=3, max_lenght=90)
    created_at: Optional[datetime] = None

class RolesCreate(RolesBase):
    pass

class RolesUpdate(RolesBase):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    updated_at: Optional[datetime] = None

class Roles(RolesBase):
    id: int

    class Config:
        orm_mode = True




