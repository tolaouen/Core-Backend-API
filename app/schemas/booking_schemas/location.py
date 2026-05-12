from typing import Optional
from pydantic import BaseModel, Field

class LocationBase(BaseModel):
    location_name: str = Field(min_length=3, max_length=120)
    is_popular: bool = None
    cover_image: str = Field(max_length=120)

class LocationCreate(LocationBase):
    pass

class LocationUpdate(LocationBase):
    location_name: Optional[str] = None
    is_popular: Optional[bool] = None
    cover_image: Optional[str] = None

class LocationRead(LocationBase):
    id: int

    model_config = {"from_attributes": True}