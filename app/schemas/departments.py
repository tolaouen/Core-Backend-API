from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.modules.selectSchemas import DepartmentStatus, RoomType


class DepartmentBase(BaseModel):
    name: str = Field(min_length=3, max_length=90)
    status: DepartmentStatus = DepartmentStatus.free
    room_type: RoomType = RoomType.normal
    room_number: int = Field(ge=0)
    started_at: Optional[datetime] = None
    ended_at: Optional[datetime] = None

class DepartmentCreate(DepartmentBase):
    user_id: int

class DepartmentUpdate(DepartmentBase):
    name: Optional[str] = None
    status: Optional[DepartmentStatus] = None
    room_type: Optional[RoomType] = None
    room_number: Optional[int] = None

class DepartmentRead(DepartmentBase):
    id: int
    user_id: int
    
    class Config:
        from_attributes = True
