"""
FinSight India — Market data schemas.

Used by: market_service.py, market.py routes
"""

from pydantic import BaseModel, Field


class IndexDataSchema(BaseModel):
    """Single index data point."""
    name: str
    value: float
    change: float = 0
    change_pct: float = 0


class StockQuote(BaseModel):
    """Real-time stock quote."""
    symbol: str
    name: str = ""
    price: float = 0
    change: float = 0
    change_pct: float = 0
    open: float = 0
    high: float = 0
    low: float = 0
    volume: int = 0
    high_52w: float = 0
    low_52w: float = 0


class FIIDIIResponse(BaseModel):
    """FII/DII activity — values in Crores."""
    fii_buy: float = 0
    fii_sell: float = 0
    fii_net: float = 0
    dii_buy: float = 0
    dii_sell: float = 0
    dii_net: float = 0
    signal: str = "neutral"
    date: str = ""


class MarketMovers(BaseModel):
    """Top gainers, losers, most active."""
    gainers: list[StockQuote] = Field(default_factory=list)
    losers: list[StockQuote] = Field(default_factory=list)
    most_active: list[StockQuote] = Field(default_factory=list)


class MarketOverview(BaseModel):
    """Full market overview."""
    market_status: str = "closed"
    indices: list[IndexDataSchema] = Field(default_factory=list)
    fii_dii: FIIDIIResponse = Field(default_factory=FIIDIIResponse)
    top_gainers: list[StockQuote] = Field(default_factory=list)
    top_losers: list[StockQuote] = Field(default_factory=list)
    most_active: list[StockQuote] = Field(default_factory=list)


class PriceHistoryResponse(BaseModel):
    """Historical OHLCV data."""
    symbol: str
    period: str
    data: list[dict] = Field(default_factory=list)
