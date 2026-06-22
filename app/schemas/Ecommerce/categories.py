from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class CategoryBase(BaseModel):
    name: str = Field(..., max_length=120)
    description: str = Field(..., max_length=120)

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=120)
    description: Optional[str] = Field(None, max_length=120)


# --- Response ---
class CategoryResponse(CategoryBase):
    id: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# --- Response with relations ---
class CategoryWithRelationsResponse(CategoryResponse):
    products: Optional[list[dict]] = []

    class Config:
        from_attributes = True

CategoryWithRelationsResponse.model_rebuild()