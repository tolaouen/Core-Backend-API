from sqlalchemy.orm import relationship
from app.databases.db import Base
from datetime import datetime


class DepartmentBase(Base):
    name: str
    status: bool

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentRead(DepartmentBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
