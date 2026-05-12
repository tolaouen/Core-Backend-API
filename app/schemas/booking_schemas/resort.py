from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime

class ResortBase(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    phone: str = Field(max_length=120)
    cover_image: str = Field(max_length=120)
    full_price: float = Field(default=None)
    discount: float = Field(default=None)
    wifi_status: bool = None
    parking: bool = None
    time_open: str = Field(min_length=3, max_length=120)
    time_close: str = Field(min_length=3, max_length=120)
    status: str = Field(min_length=3, max_length=120)

class ResortCreate(ResortBase):
    id: int
    location_id: int

class ResortUpdate(ResortBase):
    name: Optional[str] = None
    phone: Optional[str] = None
    cover_image: Optional[str] = None
    full_price: Optional[float] = None
    discount: Optional[float] = None
    wifi_status: Optional[bool] = None
    parking: Optional[bool] = None
    time_open: Optional[str] = None 
    time_close: Optional[str] = None

class ResortRead(ResortBase):
    id: int
    location_id: int

    model_config = {"from_attributes": True}
