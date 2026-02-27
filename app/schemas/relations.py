from app.databases.db import Base
from datetime import datetime

class RelationBase(Base):
    full_name: str
    relation_type: str
    gender: str
    status: str
    phone: str

class RelationCreate(RelationBase):
    pantient_id: int
    

class RelationRead(RelationBase):
    id: int
    pantient_id: int

    class Config:
        orm_mode = True