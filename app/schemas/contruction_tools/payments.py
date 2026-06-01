from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.modules.selectSchemas import Payment_Status

class PaymentBase(BaseModel):
    order_id: Optional[int] = None
    amount: float = Field(..., gt=0)
    payment_method: str = Field(..., min_length=1)
    payment_status: Payment_Status = Payment_Status.qr

class PaymentCreate(PaymentBase):
    pass

class PaymentUpdate(BaseModel):
    order_id: Optional[int] = None
    amount: Optional[float] = Field(None, gt=0)
    payment_method: Optional[str] = Field(None, min_length=1)
    payment_status: Optional[Payment_Status] = None

class PaymentResponse(PaymentBase):
    id: int
    payment_date: Optional[datetime] = None

    class Config:
        from_attributes = True


# --- Response with relations ---
class PaymentWithRelationsResponse(PaymentResponse):
    order: Optional[dict] = None

    class Config:
        from_attributes = True

PaymentWithRelationsResponse.model_rebuild()