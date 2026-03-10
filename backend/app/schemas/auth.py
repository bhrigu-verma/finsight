"""
FinSight India — Auth schemas.

Used by: auth_service.py, auth.py routes
"""

from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    """Email/password login."""
    email: EmailStr
    password: str = Field(..., min_length=8)


class SignupRequest(BaseModel):
    """User registration."""
    email: EmailStr
    name: str = Field(..., min_length=2, max_length=100)
    password: str = Field(..., min_length=8, max_length=128)


class UserResponse(BaseModel):
    """User profile response."""
    model_config = {"from_attributes": True}

    id: str
    email: str
    name: str
    subscription_tier: str
    is_active: bool = True


class TokenResponse(BaseModel):
    """JWT token pair response."""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserResponse


class RefreshTokenRequest(BaseModel):
    """Refresh token request body."""
    refresh_token: str
