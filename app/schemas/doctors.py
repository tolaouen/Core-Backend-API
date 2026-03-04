from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class DoctorBase(BaseModel):
    full_name: str = Field(min_length=3, max_length=120)
    specialization: str = Field(min_length=3, max_length=120)
    experience_years: int = Field(ge=0)
    license_number: Optional [str] = None
    started_at: Optional[datetime] = None

class DoctorCreate(DoctorBase):
    user_id: int
    department_id: int 

class DoctorUpdate(DoctorBase):
    full_name: Optional[str] = None
    specialization: Optional[str] = None
    experience_years: Optional[int] = None
    license_number: Optional[str] = None
    started_at: Optional[datetime] = None

class DoctorRead(DoctorBase):
    id: int
    user_id: int 
    department_id: int 

    class Config:
        from_attributes = True

    
