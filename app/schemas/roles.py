
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class RoleBase(BaseModel):
    name: str = Field(min_length=3, max_length=90)
    description: str = Field(min_length=3, max_length=255)
    status: str = Field(min_length=3, max_lenght=90)
    created_at: Optional[datetime] = None

class RoleCreate(RoleBase):
    pass

class RoleUpdate(RoleBase):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    updated_at: Optional[datetime] = None

class RoleRead(RoleBase):
    id: int

    class Config:
        from_attributes = True




