from app.databases.db import Base
from datetime import datetime
from app.models.doctors import Doctor


class DoctorBase(Base):
    specialization: str
    experience_years: int
    department_id: int  

class DoctorCreate(DoctorBase):
    user_id: int
    name: str
    license_number: str

class DoctorRead(DoctorBase):
    id: int
    user_id: int
    name: str
    license_number: str
    created_at: datetime

    class Config:
        orm_mode = True

    
