from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.modules.selectSchemas import Order_Status

class OrderBase(BaseModel):
    user_id: Optional[int] = None
    status: Order_Status = Order_Status.pending
    total_amount: float = Field(..., gt=0)
    payment_method: str = Field(..., max_length=120)
    address: str = Field(..., max_length=120)


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    user_id: Optional[int] = None
    status: Optional[Order_Status] = None
    total_amount: Optional[float] = Field(None, gt=0)
    payment_method: Optional[str] = Field(None, max_length=120)
    address: Optional[str] = Field(None, max_length=120)


class OrderResponse(OrderBase):
    id: int
    order_date: Optional[datetime] = None

    class Config:
        from_attributes = True


# --- Response with relations ---
class OrderWithRelationsResponse(OrderResponse):
    payment: Optional[dict] = None

    class Config:
        from_attributes = True

OrderWithRelationsResponse.model_rebuild()