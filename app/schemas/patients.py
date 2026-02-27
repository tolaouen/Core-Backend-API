from app.databases.db import Base
from datetime import datetime
from app.models.pantients import Patient

class PatientBase(Base):
    gender: str
    date_of_birth: datetime
    blood_type: str
    address: str
    entry_date: datetime
    end_date: datetime      


class PatientCreate(PatientBase):
    user_id: int
    symptoms_id: int = None
    relations_id: int = None    

class PatientRead(PatientBase):
    id: int
    user_id: int
    symptoms_id: int = None
    relations_id: int = None

    class Config:
        orm_mode = True