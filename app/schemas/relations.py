from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.modules.selectSchemas import RelationStatus, GenderStatus


class RelationBase(BaseModel):
    full_name: str = Field(min_length=3, max_length=90)
    relation_type: str = Field(min_length=3, max_length=50)
    gender: GenderStatus = GenderStatus.male
    status: RelationStatus = RelationStatus.single
    phone: Optional[str] = Field(max_length=20)


class RelationCreate(RelationBase):
    patient_id: int
    
class RelationUpdate(BaseModel):
    full_name: Optional[str] = Field(None, min_length=3, max_length=90)
    relation_type: Optional[str] = Field(None, min_length=3, max_length=50)
    gender: Optional[GenderStatus] = GenderStatus.male
    status: Optional[RelationStatus] = None
    phone: Optional[str] = Field(None, max_length=20)

class RelationRead(RelationBase):
    id: int
    pantient_id: int

    class Config:
        from_attributes = True