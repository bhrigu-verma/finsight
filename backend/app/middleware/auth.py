"""
FinSight India — Authentication middleware / dependencies.

FastAPI dependencies for:
- Extracting and validating JWT tokens
- Getting current user
- Checking subscription tiers
- Rate limiting per tier
"""

from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core import AuthenticationError, AuthorizationError, RateLimitError
from app.core.security import decode_token
from app.db import get_db
from app.models.user import User
from app.services.auth_service import AuthService

from sqlalchemy.ext.asyncio import AsyncSession

security_scheme = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: Annotated[
        HTTPAuthorizationCredentials | None, Depends(security_scheme)
    ],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> User:
    """Extract user from JWT token."""
    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        service = AuthService(db)
        user = await service.get_current_user(credentials.credentials)
        return user
    except AuthenticationError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e.message),
            headers={"WWW-Authenticate": "Bearer"},
        )


async def get_optional_user(
    credentials: Annotated[
        HTTPAuthorizationCredentials | None, Depends(security_scheme)
    ],
    db: Annotated[AsyncSession, Depends(get_db)],
) -> User | None:
    """Optionally extract user — returns None if not authenticated."""
    if not credentials:
        return None
    try:
        service = AuthService(db)
        return await service.get_current_user(credentials.credentials)
    except Exception:
        return None


def require_tier(min_tier: str):
    """Dependency factory: require minimum subscription tier."""
    tier_order = {"free": 0, "pro": 1, "premium": 2, "institutional": 3}

    async def _check_tier(user: Annotated[User, Depends(get_current_user)]) -> User:
        user_level = tier_order.get(user.subscription_tier, 0)
        required_level = tier_order.get(min_tier, 0)
        if user_level < required_level:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"This feature requires {min_tier} subscription or higher",
            )
        return user

    return _check_tier


# Type aliases for convenience
CurrentUser = Annotated[User, Depends(get_current_user)]
OptionalUser = Annotated[User | None, Depends(get_optional_user)]
ProUser = Annotated[User, Depends(require_tier("pro"))]
PremiumUser = Annotated[User, Depends(require_tier("premium"))]
