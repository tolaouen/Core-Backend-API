from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.schemas.Ecommerce.categories import CategoryResponse
from app.schemas.Ecommerce.product_image import ProductImageResponse


# --- Base ---
class ProductBase(BaseModel):
    code: str = Field(..., max_length=60)
    name: str = Field(..., max_length=120)
    price: float = Field(..., gt=0)
    is_rating: float = Field(..., ge=0)
    stock: int = Field(..., ge=0)
    image: Optional[str] = None
    description: str = Field(..., max_length=120)
    category_id: Optional[int] = None
    is_popular: bool = False
    size: Optional[list[str]] = Field(None, max_length=60)

class ProductCreate(ProductBase):
    image: str  # Required for creation
    size: list[str] = Field(..., max_length=60)  # Required for creation

class ProductUpdate(BaseModel):
    code: Optional[str] = Field(None, max_length=60)
    name: Optional[str] = Field(None, max_length=120)
    price: Optional[float] = Field(None, gt=0)
    is_rating: Optional[float] = Field(None, ge=0)
    description: Optional[str] = Field(None, max_length=120)
    stock: Optional[int] = Field(None, ge=0)
    image: Optional[str] = None
    category_id: Optional[int] = None
    is_popular: Optional[bool] = None
    size: Optional[list[str]] = Field(None, max_length=60)

class ProductResponse(ProductBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# --- Response with relations ---
class ProductWithRelationsResponse(ProductResponse):
    category: Optional[CategoryResponse] = None
    product_images: Optional[list[ProductImageResponse]] = None

    class Config:
        from_attributes = True

ProductWithRelationsResponse.model_rebuild()
