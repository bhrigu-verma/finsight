"""
FinSight India — Authentication API routes.

Endpoints:
- POST /auth/signup — Register a new user
- POST /auth/login — Log in and get tokens
- POST /auth/refresh — Refresh access token
- GET /auth/me — Get current user profile
"""

from typing import Annotated

from fastapi import APIRouter, Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.middleware.auth import CurrentUser
from app.schemas.auth import (
    LoginRequest,
    RefreshTokenRequest,
    SignupRequest,
    TokenResponse,
    UserResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


def get_auth_service(
    db: Annotated[AsyncSession, Depends(get_db)],
) -> AuthService:
    return AuthService(db)


@router.post("/signup", response_model=TokenResponse, status_code=201)
async def signup(
    data: SignupRequest,
    service: Annotated[AuthService, Depends(get_auth_service)],
):
    """Register a new user account."""
    return await service.signup(data)


@router.post("/login", response_model=TokenResponse)
async def login(
    data: LoginRequest,
    service: Annotated[AuthService, Depends(get_auth_service)],
):
    """Log in with email and password."""
    return await service.login(data)


@router.post("/refresh", response_model=TokenResponse)
async def refresh_token(
    data: RefreshTokenRequest,
    service: Annotated[AuthService, Depends(get_auth_service)],
):
    """Get a new access token using a refresh token."""
    return await service.refresh_token(data.refresh_token)


@router.get("/me", response_model=UserResponse)
async def get_me(user: CurrentUser):
    """Get the currently authenticated user's profile."""
    return UserResponse.model_validate(user)
