from typing import Optional
from pydantic import BaseModel, Field, field_validator
import base64


class LocationBase(BaseModel):
    location_name: str = Field(min_length=3, max_length=120)
    is_popular: bool = None


class LocationCreate(LocationBase):
    pass


class LocationUpdate(BaseModel):
    location_name: Optional[str] = None
    is_popular: Optional[bool] = None


class LocationRead(LocationBase):
    id: int
    cover_image: Optional[str] = None

    model_config = {"from_attributes": True}

    @field_validator("cover_image", mode="before")
    @classmethod
    def encode_cover_image(cls, value):
        if isinstance(value, bytes):
            return base64.b64encode(value).decode("utf-8")
        return value