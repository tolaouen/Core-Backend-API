from typing import Optional
from pydantic import BaseModel, Field
from datetime import datetime 

class BookingBase(BaseModel):
    payment_status: bool = Field(default=False)
    booking_day: int = Field(default=None)

class BookingCreate(BookingBase):
    resort_id: int
    tour_id: int

class BookingUpdate(BookingBase):
    resort_id: Optional[int] = None
    tour_id: Optional[int] = None
    payment_status: Optional[bool] = None
    booking_day: Optional[int] = None


class BookingRead(BookingBase):
    id: int
    resort_id: int
    tour_id: int

    model_config = {"from_attributes": True}