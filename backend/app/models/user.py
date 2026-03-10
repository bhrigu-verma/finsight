"""
FinSight India — User model.
"""

import uuid
from typing import TYPE_CHECKING

from sqlalchemy import Boolean, Enum, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import BaseModel

if TYPE_CHECKING:
    from app.models.portfolio import Portfolio
    from app.models.alert import AlertRule


class User(BaseModel):
    """User account model."""

    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    hashed_password: Mapped[str | None] = mapped_column(String(255), nullable=True)
    google_id: Mapped[str | None] = mapped_column(String(255), unique=True, nullable=True)
    avatar_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    subscription_tier: Mapped[str] = mapped_column(
        Enum("free", "pro", "premium", "institutional", name="subscription_tier"),
        default="free",
        server_default="free",
        nullable=False,
    )

    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")
    is_verified: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")

    # Analysis usage tracking
    daily_analysis_count: Mapped[int] = mapped_column(default=0, server_default="0")

    # Relationships
    portfolios: Mapped[list["Portfolio"]] = relationship(back_populates="user", lazy="selectin")
    alert_rules: Mapped[list["AlertRule"]] = relationship(back_populates="user", lazy="selectin")

    def __repr__(self) -> str:
        return f"<User {self.email} ({self.subscription_tier})>"

    @property
    def analysis_limit(self) -> int:
        """Daily analysis limit based on subscription tier."""
        limits = {"free": 5, "pro": 50, "premium": 500, "institutional": 10000}
        return limits.get(self.subscription_tier, 5)

    @property
    def is_premium_user(self) -> bool:
        return self.subscription_tier in ("pro", "premium", "institutional")
