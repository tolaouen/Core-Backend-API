from app.databases.db import Base
from datetime import datetime


class SymptomBase(Base):
    name: str
    description: str
    status: str
    period_at: datetime

class SymptomCreate(SymptomBase):
    pass

class SymptomRead(SymptomBase):
    id: int

    class Config:
        orm_mode = True
