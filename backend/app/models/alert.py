"""
FinSight India — Alert models.
"""

import uuid

from sqlalchemy import Boolean, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models import BaseModel


class AlertRule(BaseModel):
    """User-defined alert rules for market events."""

    __tablename__ = "alert_rules"

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), index=True, nullable=False
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Alert type and conditions
    alert_type: Mapped[str] = mapped_column(
        String(50), nullable=False
    )  # price_above, price_below, volume_surge, red_flag, news_sentiment, fii_dii
    symbol: Mapped[str | None] = mapped_column(
        String(20), nullable=True
    )  # None = portfolio-wide
    conditions: Mapped[dict] = mapped_column(JSONB, nullable=False)
    # Example conditions:
    # {"price_above": 2500}
    # {"volume_multiplier": 3}
    # {"red_flag_severity": "HIGH"}
    # {"sentiment_below": -0.5}

    # Notification channels
    notify_in_app: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")
    notify_email: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")

    # State
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")
    triggered_count: Mapped[int] = mapped_column(Integer, default=0, server_default="0")
    cooldown_minutes: Mapped[int] = mapped_column(Integer, default=60, server_default="60")

    # Relationships
    user = relationship("User", back_populates="alert_rules")
    alerts: Mapped[list["Alert"]] = relationship(
        back_populates="rule", lazy="selectin", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<AlertRule '{self.name}' ({self.alert_type})>"


class Alert(BaseModel):
    """Triggered alert instance."""

    __tablename__ = "alerts"

    rule_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("alert_rules.id"), nullable=True
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), index=True, nullable=False
    )

    alert_type: Mapped[str] = mapped_column(String(50), nullable=False)
    symbol: Mapped[str | None] = mapped_column(String(20), nullable=True)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    message: Mapped[str] = mapped_column(Text, nullable=False)
    severity: Mapped[str] = mapped_column(
        String(20), default="info"
    )  # info, low, medium, high, critical
    data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    is_read: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")

    # Relationship
    rule = relationship("AlertRule", back_populates="alerts")

    def __repr__(self) -> str:
        return f"<Alert '{self.title}' ({self.severity})>"
