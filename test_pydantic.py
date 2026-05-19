from pydantic import BaseModel
from typing import Any, Optional
from fastapi.encoders import jsonable_encoder

class ResortRead(BaseModel):
    cover_image: Optional[Any] = None

r = ResortRead(cover_image=b'hello')
try:
    print(jsonable_encoder(r))
except Exception as e:
    print("Error:", type(e), e)
