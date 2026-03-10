"""
FinSight India — Market API routes.

Endpoints:
- GET /market/overview — Full market overview (indices, movers, FII/DII)
- GET /market/quote/{symbol} — Real-time stock quote
- GET /market/index/{name} — Index data with constituents
- GET /market/fii-dii — FII/DII activity
- GET /market/movers — Top gainers, losers, most active
- GET /market/history/{symbol} — Historical price data
"""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, Query

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.db.redis_client import get_redis
from app.middleware.auth import OptionalUser
from app.schemas.market import (
    FIIDIIResponse,
    MarketMovers,
    MarketOverview,
    StockQuote,
)
from app.services.market_service import MarketService

router = APIRouter(prefix="/market", tags=["Market"])


def get_market_service(
    db: Annotated[AsyncSession, Depends(get_db)],
    redis=Depends(get_redis),
) -> MarketService:
    return MarketService(db, redis)


@router.get("/overview", response_model=MarketOverview)
async def market_overview(
    service: Annotated[MarketService, Depends(get_market_service)],
):
    """
    Get complete market overview.

    Returns indices (Nifty 50, Bank Nifty), FII/DII activity,
    top gainers, losers, and most active stocks.
    """
    return await service.get_market_overview()


@router.get("/quote/{symbol}", response_model=StockQuote)
async def stock_quote(
    symbol: str,
    service: Annotated[MarketService, Depends(get_market_service)],
):
    """Get real-time quote for a stock."""
    return await service.get_stock_quote(symbol.upper())


@router.get("/index/{name}")
async def index_data(
    name: str,
    service: Annotated[MarketService, Depends(get_market_service)],
):
    """Get index data with constituents. Name examples: 'NIFTY 50', 'NIFTY BANK'."""
    return await service.get_index_data(name)


@router.get("/fii-dii", response_model=FIIDIIResponse)
async def fii_dii_activity(
    service: Annotated[MarketService, Depends(get_market_service)],
):
    """Get today's FII/DII buy/sell/net activity in ₹ Crores."""
    return await service.get_fii_dii_activity()


@router.get("/movers", response_model=MarketMovers)
async def market_movers(
    service: Annotated[MarketService, Depends(get_market_service)],
    index: str = Query(default="NIFTY 50", description="Index to get movers from"),
):
    """Get top gainers, losers, and most active stocks."""
    return await service.get_market_movers(index)


@router.get("/history/{symbol}")
async def price_history(
    symbol: str,
    service: Annotated[MarketService, Depends(get_market_service)],
    period: str = Query(default="1Y", regex="^(1M|3M|6M|1Y|5Y)$"),
):
    """Get historical OHLCV price data for charting."""
    return await service.get_price_history(symbol.upper(), period)
