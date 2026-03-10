"""
FinSight India — Analysis and research report models.
"""

import uuid

from sqlalchemy import Enum, Float, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models import BaseModel


class AnalysisReport(BaseModel):
    """AI-generated research reports."""

    __tablename__ = "analysis_reports"

    user_id: Mapped[uuid.UUID | None] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=True
    )
    symbol: Mapped[str] = mapped_column(String(20), index=True, nullable=False)
    company_name: Mapped[str | None] = mapped_column(String(255), nullable=True)

    report_type: Mapped[str] = mapped_column(
        Enum("deep_analysis", "quick_summary", "comparison", "earnings_review", name="report_type"),
        nullable=False,
    )

    # Report content
    executive_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    financial_highlights: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    bull_thesis: Mapped[str | None] = mapped_column(Text, nullable=True)
    bear_thesis: Mapped[str | None] = mapped_column(Text, nullable=True)
    key_risks: Mapped[list | None] = mapped_column(JSONB, nullable=True)
    recommendation: Mapped[str | None] = mapped_column(String(50), nullable=True)
    target_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    full_report: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    # Quality tracking
    quality_score: Mapped[float | None] = mapped_column(Float, nullable=True)

    # PDF storage
    pdf_url: Mapped[str | None] = mapped_column(String(1000), nullable=True)

    # Status
    status: Mapped[str] = mapped_column(
        Enum("pending", "processing", "completed", "failed", name="report_status"),
        default="pending",
        server_default="pending",
    )
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)

    def __repr__(self) -> str:
        return f"<Report {self.symbol} ({self.report_type}) [{self.status}]>"


class RedFlag(BaseModel):
    """Red flag findings for a company."""

    __tablename__ = "red_flags"

    company_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("companies.id"), index=True, nullable=False
    )
    symbol: Mapped[str] = mapped_column(String(20), index=True, nullable=False)

    flag_type: Mapped[str] = mapped_column(
        String(50), nullable=False
    )  # promoter_pledge, auditor_change, rpt_high, debt_spike, etc.
    severity: Mapped[str] = mapped_column(
        String(20), nullable=False
    )  # low, medium, high, critical
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    recommendation: Mapped[str | None] = mapped_column(Text, nullable=True)
    data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    is_active: Mapped[bool] = mapped_column(default=True, server_default="true")

    def __repr__(self) -> str:
        return f"<RedFlag {self.symbol} {self.flag_type} ({self.severity})>"
