from pydantic import BaseModel, Field
from datetime import datetime, time, date
from typing import Optional


class AppointmentBase(BaseModel):
    reason: str = Field(min_length=3, max_length=255)
    appointment_date: Optional[date] = None
    time_start: Optional[time] = None
    time_end: Optional[time] = None

class AppointmentCreate(AppointmentBase):
    doctor_id: int
    patient_id: int
    departement_id: int

class AppointmentUpdate(AppointmentBase):
    reason: Optional[str] = None
    appointment_date: Optional[date] = None
    time_start: Optional[time] = None
    time_end: Optional[time] = None


class AppointmentRead(AppointmentBase):
    id: int
    reason: str

    class Config:
        orm_mode = True