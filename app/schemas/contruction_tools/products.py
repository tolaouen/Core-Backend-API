from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


# --- Base ---
class ProductBase(BaseModel):
    name: str = Field(..., max_length=120)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    image: str
    category_id: Optional[int] = None

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=120)
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    image: Optional[str] = None
    category_id: Optional[int] = None

class ProductResponse(ProductBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# --- Response with relations ---
class ProductWithRelationsResponse(ProductResponse):
    category: Optional["CategoryResponse"] = None
    product_images: Optional[list["ProductImageResponse"]] = []

    class Config:
        from_attributes = True
