from pydantic import BaseModel, Field
from typing import Optional

class OrderItemBase(BaseModel):
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    qty: int = Field(..., gt=0)
    unit_price: float = Field(..., gt=0)
    subtotal: float = Field(..., gt=0)

class OrderItemCreate(OrderItemBase):
    pass

class OrderItemUpdate(BaseModel):
    order_id: Optional[int] = None
    product_id: Optional[int] = None
    qty: Optional[int] = Field(None, gt=0)
    unit_price: Optional[float] = Field(None, gt=0)
    subtotal: Optional[float] = Field(None, gt=0)


# --- Response ---
class OrderItemResponse(OrderItemBase):
    id: int

    class Config:
        from_attributes = True


# --- Response with relations ---
class OrderItemWithRelationsResponse(OrderItemResponse):
    order: Optional[dict] = None
    product: Optional[dict] = None

    class Config:
        from_attributes = True

OrderItemWithRelationsResponse.model_rebuild()