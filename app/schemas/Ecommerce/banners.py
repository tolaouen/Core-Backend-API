from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class BannerBase(BaseModel):
    banner_image: str
    title: str = Field(..., max_length=120)
    description: str = Field(..., max_length=120)

class BannerCreate(BannerBase):
    pass

class BannerUpdate(BannerBase):
    banner_image: Optional[str]
    title: Optional[str] = Field(..., max_length=120)
    description: Optional[str] = Field(..., max_length=120)

class BannerRead(BannerBase):
    id: int
