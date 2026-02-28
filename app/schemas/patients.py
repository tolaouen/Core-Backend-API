from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.modules.selectSchemas import GenderStatus, BloodType

class PatientBase(BaseModel):
    full_name: str = Field(min_length=3, max_length=90)
    gender: GenderStatus = None
    date_of_birth: Optional[datetime] = None
    blood_type: BloodType = None
    address: str = Field(min_length=3, max_length=255)
    entry_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    
# Create Patient Database
class PatientCreate(PatientBase):
    user_id: int
    symptoms_id: int = None
    relations_id: int = None    

class PatientUpdate(PatientBase):
    full_name: Optional[str] = None
    gender: Optional[GenderStatus] = None
    date_of_birth: Optional[datetime] = None
    blood_type: Optional[BloodType] = None
    address: Optional[str] = None

class PatientRead(PatientBase):
    id: int
    user_id: int
    symptoms_id: int = None
    relations_id: int = None

    class Config:
        orm_mode = True