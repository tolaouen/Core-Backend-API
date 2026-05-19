from typing import Optional
from pydantic import BaseModel, Field, field_validator
import base64


class ResortBase(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    phone: str = Field(max_length=120)
    full_price: float = Field(default=None)
    discount: float = Field(default=None)
    wifi_status: bool = None
    parking: bool = None
    time_open: str = Field(min_length=3, max_length=120)
    time_close: str = Field(min_length=3, max_length=120)
    status: str = Field(min_length=3, max_length=120)


class ResortCreate(ResortBase):
    location_id: int


class ResortUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    full_price: Optional[float] = None
    discount: Optional[float] = None
    wifi_status: Optional[bool] = None
    parking: Optional[bool] = None
    time_open: Optional[str] = None
    time_close: Optional[str] = None
    status: Optional[str] = None


class ResortRead(ResortBase):
    id: int
    location_id: int
    cover_image: Optional[str] = None

    model_config = {"from_attributes": True}

    @field_validator("cover_image", mode="before")
    @classmethod
    def encode_cover_image(cls, v):
        """Convert binary bytes from DB into base64 string for JSON response."""
        if isinstance(v, bytes):
            return base64.b64encode(v).decode("utf-8")
        return v
