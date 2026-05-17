from typing import Any, Optional
from pydantic import BaseModel, Field


class SuccessResponse(BaseModel):
    """Standard success response without data payload"""
    status: str = Field(default="success", description="Response status")
    message: str = Field(description="Success message")


class SuccessDataResponse(BaseModel):
    """Standard success response with data payload"""
    status: str = Field(default="success", description="Response status")
    message: str = Field(description="Success message")
    data: Any = Field(description="Response data")


class ErrorResponse(BaseModel):
    """Standard error response"""
    status: str = Field(default="error", description="Response status")
    message: str = Field(description="User-friendly error message")
    code: str = Field(description="Machine-readable error code")
    details: Optional[Any] = Field(default=None, description="Additional error details")
