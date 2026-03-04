from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.modules.selectSchemas import SymptomStatus

class SymptomBase(BaseModel):
    name: str = Field(min_length=3, max_length=90)
    description: str = Field(min_length=3, max_length=255)
    status: SymptomStatus = SymptomStatus.formal
    period_at: Optional[datetime] = None

class SymptomCreate(SymptomBase):
    pass

class SymptomUpdate(SymptomBase):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[SymptomStatus] = None
    period_at: Optional[datetime] = None

class SymptomRead(SymptomBase):
    id: int

    class Config:
        from_attributes = True
