"""
FinSight India — Company model.

Represents all NSE/BSE listed companies with India-specific fields.
"""

from sqlalchemy import Boolean, Date, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.models import BaseModel


class Company(BaseModel):
    """Indian listed company master data."""

    __tablename__ = "companies"

    # Identifiers
    symbol: Mapped[str] = mapped_column(String(20), unique=True, index=True, nullable=False)
    bse_code: Mapped[str | None] = mapped_column(String(10), unique=True, nullable=True)
    isin: Mapped[str | None] = mapped_column(String(12), unique=True, nullable=True)
    cin: Mapped[str | None] = mapped_column(String(21), nullable=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    full_name: Mapped[str | None] = mapped_column(String(500), nullable=True)

    # Classification
    sector: Mapped[str | None] = mapped_column(String(100), index=True, nullable=True)
    industry: Mapped[str | None] = mapped_column(String(100), nullable=True)
    sub_industry: Mapped[str | None] = mapped_column(String(100), nullable=True)
    market_cap_category: Mapped[str | None] = mapped_column(
        String(20), nullable=True
    )  # large, mid, small, micro

    # Market data (denormalized for fast access)
    current_price: Mapped[float | None] = mapped_column(Float, nullable=True)
    day_change: Mapped[float | None] = mapped_column(Float, nullable=True)
    day_change_pct: Mapped[float | None] = mapped_column(Float, nullable=True)
    market_cap: Mapped[float | None] = mapped_column(Float, nullable=True)  # In Crores
    face_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    book_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    high_52w: Mapped[float | None] = mapped_column(Float, nullable=True)
    low_52w: Mapped[float | None] = mapped_column(Float, nullable=True)
    volume: Mapped[int | None] = mapped_column(Integer, nullable=True)

    # Key ratios (denormalized)
    pe_ratio: Mapped[float | None] = mapped_column(Float, nullable=True)
    pb_ratio: Mapped[float | None] = mapped_column(Float, nullable=True)
    dividend_yield: Mapped[float | None] = mapped_column(Float, nullable=True)
    roe: Mapped[float | None] = mapped_column(Float, nullable=True)
    roce: Mapped[float | None] = mapped_column(Float, nullable=True)
    debt_to_equity: Mapped[float | None] = mapped_column(Float, nullable=True)
    revenue_growth_yoy: Mapped[float | None] = mapped_column(Float, nullable=True)
    pat_growth_yoy: Mapped[float | None] = mapped_column(Float, nullable=True)
    operating_margin: Mapped[float | None] = mapped_column(Float, nullable=True)
    net_margin: Mapped[float | None] = mapped_column(Float, nullable=True)

    # Promoter info (India-specific, critical for analysis)
    promoter_holding: Mapped[float | None] = mapped_column(Float, nullable=True)
    promoter_pledge_pct: Mapped[float | None] = mapped_column(Float, nullable=True)
    fii_holding: Mapped[float | None] = mapped_column(Float, nullable=True)
    dii_holding: Mapped[float | None] = mapped_column(Float, nullable=True)
    public_holding: Mapped[float | None] = mapped_column(Float, nullable=True)

    # Risk score (computed by red flag scanner)
    risk_score: Mapped[float | None] = mapped_column(Float, nullable=True)  # 0-100

    # Meta
    listing_date: Mapped[str | None] = mapped_column(Date, nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, server_default="true")
    is_nifty50: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")
    is_nifty500: Mapped[bool] = mapped_column(Boolean, default=False, server_default="false")
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    website: Mapped[str | None] = mapped_column(String(500), nullable=True)
    logo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)

    def __repr__(self) -> str:
        return f"<Company {self.symbol} ({self.name})>"
