"""
FinSight India — Portfolio schemas.

Used by: portfolio_service.py, portfolio.py routes
"""

from typing import Any
from pydantic import BaseModel, Field


class CreatePortfolioRequest(BaseModel):
    """Create a new portfolio."""
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = None


class AddHoldingRequest(BaseModel):
    """Add a stock holding."""
    symbol: str = Field(..., max_length=20)
    quantity: int = Field(..., gt=0)
    avg_buy_price: float = Field(..., gt=0)


class HoldingResponse(BaseModel):
    """Portfolio holding with live P&L."""
    id: str
    symbol: str
    quantity: int
    avg_buy_price: float
    current_price: float = 0
    current_value: float = 0
    invested_value: float = 0
    pnl: float = 0
    pnl_pct: float = 0


class PortfolioResponse(BaseModel):
    """Portfolio with holdings."""
    id: str
    name: str
    description: str = ""
    holdings: list[HoldingResponse] = Field(default_factory=list)
    total_value: float = 0
    total_invested: float = 0
    total_pnl: float = 0
    total_pnl_pct: float = 0


class PortfolioAnalytics(BaseModel):
    """Portfolio analytics."""
    total_value: float = 0
    total_invested: float = 0
    total_pnl: float = 0
    total_pnl_pct: float = 0
    holdings_count: int = 0
    sector_allocation: list[dict[str, Any]] = Field(default_factory=list)
    top_holdings: list[dict[str, Any]] = Field(default_factory=list)
