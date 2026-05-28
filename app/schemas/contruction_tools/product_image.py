from pydantic import BaseModel, Field, HttpUrl
from typing import Optional

class ProductImageBase(BaseModel):
    product_id: Optional[int] = None
    image_url: str = Field(..., max_length=120)

class ProductImageCreate(ProductImageBase):
    pass

class ProductImageUpdate(BaseModel):
    product_id: Optional[int] = None
    image_url: Optional[str] = Field(None, max_length=120)


# --- Response ---
class ProductImageResponse(ProductImageBase):
    id: int

    class Config:
        from_attributes = True


# --- Response with relations ---
class ProductImageWithRelationsResponse(ProductImageResponse):
    product: Optional["ProductResponse"] = None

    class Config:
        from_attributes = True