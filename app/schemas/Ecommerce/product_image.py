from pydantic import BaseModel, Field
from typing import Optional

class ProductImageBase(BaseModel):
    product_id: Optional[int] = None
    sub_image: list[str] = Field(..., min_length=1)

class ProductImageCreate(ProductImageBase):
    pass

class ProductImageUpdate(BaseModel):
    product_id: Optional[int] = None
    sub_image: Optional[list[str]] = Field(None, min_length=1)


# --- Response ---
class ProductImageResponse(ProductImageBase):
    id: int

    class Config:
        from_attributes = True


# --- Response with relations ---
class ProductImageWithRelationsResponse(ProductImageResponse):
    product: Optional[dict] = None

    class Config:
        from_attributes = True

ProductImageWithRelationsResponse.model_rebuild()