from sqlalchemy.orm import relationship
from app.models.departments import Department
from app.databases.db import Base
from datetime import datetime

class AppointmentBase(Base):
    reason: str
    status: str
    appointment_date: datetime

class AppointmentCreate(AppointmentBase):
    doctor_id: int
    patient_id: int
    departement_id: int

class AppointmentRead(AppointmentBase):
    id: int
    reason: str

    class Config:
        orm_mode = True