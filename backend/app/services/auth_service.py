"""
FinSight India — Authentication service.

Handles user registration, login, JWT token management, and subscription tiers.
"""

from datetime import datetime, timezone
from typing import Any
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core import AuthenticationError, NotFoundError, ValidationError
from app.core.logging import get_logger
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.models.user import User
from app.schemas.auth import (
    LoginRequest,
    SignupRequest,
    TokenResponse,
    UserResponse,
)

logger = get_logger(__name__)


class AuthService:
    """Authentication and user management service."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def signup(self, data: SignupRequest) -> TokenResponse:
        """Register a new user."""
        # Check if email already exists
        existing = await self.db.execute(
            select(User).where(User.email == data.email.lower())
        )
        if existing.scalar_one_or_none():
            raise ValidationError(
                message="Email already registered",
                context={"email": data.email},
            )

        user = User(
            email=data.email.lower(),
            name=data.name,
            hashed_password=hash_password(data.password),
            subscription_tier="free",
            is_active=True,
        )
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)

        logger.info("user_registered", user_id=str(user.id), email=user.email)

        tokens = _create_tokens(user)
        return TokenResponse(**tokens, user=UserResponse.model_validate(user))

    async def login(self, data: LoginRequest) -> TokenResponse:
        """Authenticate user and return tokens."""
        result = await self.db.execute(
            select(User).where(User.email == data.email.lower())
        )
        user = result.scalar_one_or_none()

        if not user or not verify_password(data.password, user.hashed_password):
            raise AuthenticationError(
                message="Invalid email or password",
            )

        if not user.is_active:
            raise AuthenticationError(
                message="Account is deactivated",
            )

        logger.info("user_logged_in", user_id=str(user.id))

        tokens = _create_tokens(user)
        return TokenResponse(**tokens, user=UserResponse.model_validate(user))

    async def refresh_token(self, refresh_token: str) -> TokenResponse:
        """Issue new tokens using refresh token."""
        payload = decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise AuthenticationError(message="Invalid refresh token")

        user_id = payload.get("sub")
        result = await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()

        if not user or not user.is_active:
            raise AuthenticationError(message="User not found or deactivated")

        tokens = _create_tokens(user)
        return TokenResponse(**tokens, user=UserResponse.model_validate(user))

    async def get_user(self, user_id: UUID) -> User:
        """Get user by ID."""
        result = await self.db.execute(select(User).where(User.id == user_id))
        user = result.scalar_one_or_none()
        if not user:
            raise NotFoundError("User", str(user_id))
        return user

    async def get_current_user(self, token: str) -> User:
        """Decode token and return current user."""
        payload = decode_token(token)
        user_id = payload.get("sub")
        if not user_id:
            raise AuthenticationError(message="Invalid token payload")
        return await self.get_user(UUID(user_id))

    async def update_subscription(
        self, user_id: UUID, tier: str
    ) -> UserResponse:
        """Update user subscription tier."""
        user = await self.get_user(user_id)
        user.subscription_tier = tier
        await self.db.commit()
        await self.db.refresh(user)
        logger.info(
            "subscription_updated",
            user_id=str(user_id),
            new_tier=tier,
        )
        return UserResponse.model_validate(user)


def _create_tokens(user: User) -> dict[str, Any]:
    """Create access + refresh tokens for a user."""
    token_data = {
        "sub": str(user.id),
        "email": user.email,
        "tier": user.subscription_tier,
    }
    return {
        "access_token": create_access_token(token_data),
        "refresh_token": create_refresh_token(token_data),
        "token_type": "bearer",
    }
