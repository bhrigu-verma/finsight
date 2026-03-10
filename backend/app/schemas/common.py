"""
FinSight India — Common schemas.
"""

from typing import Any, Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")


class ErrorResponse(BaseModel):
    """Standard error response."""
    error: str
    message: str
    code: str | None = None
    context: dict[str, Any] | None = None


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    service: str
    version: str
