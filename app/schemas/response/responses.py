from typing import Any, Generic, TypeVar, Optional
from pydantic import BaseModel

T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    """Standard API response format"""
    status: str
    message: str
    data: Optional[T] = None

    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "message": "Operation successful",
                "data": {}
            }
        }