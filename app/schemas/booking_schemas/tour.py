from typing import Optional
from pydantic import BaseModel, Field

class TourBase(BaseModel):
    tour_type: str = Field(min_length=3, max_length=120)
    name: str = Field(min_length=3, max_length=120)
    description: str = Field(min_length=3, max_length=120)
    

class TourCreate(TourBase):
    resort_id: int

class TourUpdate(TourBase):
    resort_id: Optional[int] = None
    tour_type: Optional[str] = None
    name: Optional[str] = None
    description: Optional[str] = None

class TourRead(TourBase):
    id: int
    resort_id: int

    model_config = {"from_attributes": True}