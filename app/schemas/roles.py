
from app.databases.db import Base
from datetime import datetime


class RolesBase(Base):
    name: str
    description: str
    status: bool
    created_at: datetime

class RolesCreate(RolesBase):
    pass

class Roles(RolesBase):
    id: int

    class Config:
        orm_mode = True




