"""
FinSight India — Screener schemas.

Used by: screener_service.py, screener.py routes
"""

from typing import Any
from pydantic import BaseModel, Field


class ScreenerFilter(BaseModel):
    """Parametric screener filters. All optional."""
    pe_min: float | None = None
    pe_max: float | None = None
    pb_min: float | None = None
    pb_max: float | None = None
    roe_min: float | None = None
    roe_max: float | None = None
    roce_min: float | None = None
    roce_max: float | None = None
    debt_to_equity_min: float | None = None
    debt_to_equity_max: float | None = None
    dividend_yield_min: float | None = None
    market_cap_min: float | None = None
    market_cap_max: float | None = None
    promoter_holding_min: float | None = None
    fii_holding_min: float | None = None
    promoter_pledge_pct_min: float | None = None
    promoter_pledge_pct_max: float | None = None
    sector: str | None = None
    industry: str | None = None
    is_nifty50: bool | None = None
    is_nifty500: bool | None = None
    label: str | None = None  # Display label for presets


class NLScreenerRequest(BaseModel):
    """Natural language screener query."""
    query: str = Field(..., min_length=3, max_length=500)


class ScreenerResult(BaseModel):
    """Single stock in screener results."""
    symbol: str
    name: str
    sector: str = ""
    market_cap: float = 0
    pe_ratio: float | None = None
    pb_ratio: float | None = None
    roe: float | None = None
    roce: float | None = None
    debt_to_equity: float | None = None
    dividend_yield: float | None = None
    promoter_holding: float | None = None
    fii_holding: float | None = None
    risk_score: float | None = None


class ScreenerResponse(BaseModel):
    """Screener results."""
    results: list[ScreenerResult] = Field(default_factory=list)
    total: int = 0
    page: int = 1
    page_size: int = 25
    filters_applied: dict[str, Any] = Field(default_factory=dict)


class ScreenerPreset(BaseModel):
    """Pre-built screener preset."""
    id: str
    name: str
    description: str = ""
    filters: dict[str, Any] = Field(default_factory=dict)
