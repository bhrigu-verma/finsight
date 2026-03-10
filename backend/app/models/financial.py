"""
FinSight India — Financial statement models.
"""

import uuid

from sqlalchemy import Enum, Float, ForeignKey, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models import BaseModel


class FinancialStatement(BaseModel):
    """Quarterly and annual financial statements (P&L, Balance Sheet, Cash Flow)."""

    __tablename__ = "financial_statements"

    company_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("companies.id"), index=True, nullable=False
    )
    symbol: Mapped[str] = mapped_column(String(20), index=True, nullable=False)

    period: Mapped[str] = mapped_column(
        Enum("Q1", "Q2", "Q3", "Q4", "Annual", name="period_type"), nullable=False
    )
    fiscal_year: Mapped[int] = mapped_column(Integer, nullable=False)
    statement_type: Mapped[str] = mapped_column(
        Enum("profit_loss", "balance_sheet", "cash_flow", name="statement_type"),
        nullable=False,
    )

    # Key denormalized fields for fast queries / screening
    revenue: Mapped[float | None] = mapped_column(Float, nullable=True)  # In Crores
    operating_profit: Mapped[float | None] = mapped_column(Float, nullable=True)
    net_profit: Mapped[float | None] = mapped_column(Float, nullable=True)
    eps: Mapped[float | None] = mapped_column(Float, nullable=True)
    total_assets: Mapped[float | None] = mapped_column(Float, nullable=True)
    total_debt: Mapped[float | None] = mapped_column(Float, nullable=True)
    total_equity: Mapped[float | None] = mapped_column(Float, nullable=True)
    operating_cash_flow: Mapped[float | None] = mapped_column(Float, nullable=True)

    # Full structured data as JSON
    data: Mapped[dict | None] = mapped_column(JSONB, nullable=True)

    # Source tracking
    source: Mapped[str | None] = mapped_column(String(50), nullable=True)  # 'bse', 'annual_report'

    def __repr__(self) -> str:
        return f"<Financial {self.symbol} {self.period} FY{self.fiscal_year} {self.statement_type}>"


class ShareholdingPattern(BaseModel):
    """Quarterly shareholding pattern — critical for Indian market analysis."""

    __tablename__ = "shareholding_patterns"

    company_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("companies.id"), index=True, nullable=False
    )
    symbol: Mapped[str] = mapped_column(String(20), index=True, nullable=False)
    quarter: Mapped[str] = mapped_column(String(10), nullable=False)  # e.g., "Q3 FY25"
    year: Mapped[int] = mapped_column(Integer, nullable=False)

    # Shareholding percentages
    promoter_holding: Mapped[float] = mapped_column(Float, default=0)
    promoter_pledge_pct: Mapped[float] = mapped_column(Float, default=0)
    fii_holding: Mapped[float] = mapped_column(Float, default=0)
    dii_holding: Mapped[float] = mapped_column(Float, default=0)
    public_holding: Mapped[float] = mapped_column(Float, default=0)
    government_holding: Mapped[float] = mapped_column(Float, default=0)

    # Number of shareholders
    total_shareholders: Mapped[int | None] = mapped_column(Integer, nullable=True)

    def __repr__(self) -> str:
        return f"<Shareholding {self.symbol} {self.quarter} {self.year}>"
