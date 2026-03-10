"""
FinSight India — Market service.

Provides market overview, index data, movers, FII/DII activity,
with Redis caching and fallback to collectors.
"""

from typing import Any
from datetime import datetime, timezone

from sqlalchemy import select, desc, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.collectors.nse_collector import NSECollector
from app.collectors.fii_dii_collector import FIIDIICollector
from app.core.logging import get_logger
from app.models.market_data import IndexData, FIIDIIActivity, MarketPrice
from app.schemas.market import (
    FIIDIIResponse,
    IndexDataSchema,
    MarketMovers,
    MarketOverview,
    PriceHistoryResponse,
    StockQuote,
)

logger = get_logger(__name__)


class MarketService:
    """Market data service with caching."""

    def __init__(self, db: AsyncSession, redis: Any = None) -> None:
        self.db = db
        self.redis = redis
        self.nse = NSECollector()
        self.fii_dii = FIIDIICollector()

    async def get_market_overview(self) -> MarketOverview:
        """Get full market overview — indices, movers, FII/DII."""
        # Try cache first
        if self.redis:
            try:
                cached = await self.redis.get("market:overview")
                if cached:
                    import json
                    return MarketOverview.model_validate_json(cached)
            except Exception as e:
                logger.warning("redis_cache_read_failed", error=str(e))

        try:
            nifty = await self.nse.fetch_index("NIFTY 50")
            bank_nifty = await self.nse.fetch_index("NIFTY BANK")
            market_status = await self.nse.fetch_market_status()
            fii_dii_data = await self.fii_dii.fetch_fii_dii_activity()
            movers = await self.nse.fetch_gainers_losers()

            overview = MarketOverview(
                market_status=market_status.get("status", "unknown"),
                indices=[
                    IndexDataSchema(
                        name="NIFTY 50",
                        value=nifty.get("value", 0),
                        change=nifty.get("change", 0),
                        change_pct=nifty.get("change_pct", 0),
                    ),
                    IndexDataSchema(
                        name="NIFTY BANK",
                        value=bank_nifty.get("value", 0),
                        change=bank_nifty.get("change", 0),
                        change_pct=bank_nifty.get("change_pct", 0),
                    ),
                ],
                fii_dii=FIIDIIResponse(
                    fii_buy=fii_dii_data.get("fii", {}).get("buy_value", 0),
                    fii_sell=fii_dii_data.get("fii", {}).get("sell_value", 0),
                    fii_net=fii_dii_data.get("fii", {}).get("net_value", 0),
                    dii_buy=fii_dii_data.get("dii", {}).get("buy_value", 0),
                    dii_sell=fii_dii_data.get("dii", {}).get("sell_value", 0),
                    dii_net=fii_dii_data.get("dii", {}).get("net_value", 0),
                    signal=fii_dii_data.get("signal", "neutral"),
                    date=fii_dii_data.get("fii", {}).get("date", ""),
                ),
                top_gainers=[
                    StockQuote(**g) for g in movers.get("gainers", [])[:5]
                ],
                top_losers=[
                    StockQuote(**l) for l in movers.get("losers", [])[:5]
                ],
                most_active=[
                    StockQuote(**a) for a in movers.get("most_active", [])[:5]
                ],
            )

            # Cache for 60 seconds
            if self.redis:
                try:
                    await self.redis.setex(
                        "market:overview", 60, overview.model_dump_json()
                    )
                except Exception as e:
                    logger.warning("redis_cache_write_failed", error=str(e))

            return overview
        except Exception as e:
            logger.error("market_overview_failed", error=str(e))
            # Return minimal fallback
            return MarketOverview(
                market_status="error",
                indices=[],
                fii_dii=FIIDIIResponse(
                    fii_buy=0, fii_sell=0, fii_net=0,
                    dii_buy=0, dii_sell=0, dii_net=0,
                    signal="unknown", date="",
                ),
                top_gainers=[],
                top_losers=[],
                most_active=[],
            )

    async def get_stock_quote(self, symbol: str) -> StockQuote:
        """Get real-time quote for a symbol."""
        cache_key = f"quote:{symbol}"
        if self.redis:
            cached = await self.redis.get(cache_key)
            if cached:
                import json
                return StockQuote.model_validate_json(cached)

        data = await self.nse.fetch_quote(symbol)
        quote = StockQuote(**data)

        if self.redis:
            await self.redis.setex(cache_key, 30, quote.model_dump_json())

        return quote

    async def get_index_data(self, index_name: str) -> dict[str, Any]:
        """Get full index data with constituents."""
        return await self.nse.fetch_index(index_name)

    async def get_fii_dii_activity(self) -> FIIDIIResponse:
        """Get latest FII/DII activity."""
        data = await self.fii_dii.fetch_fii_dii_activity()
        return FIIDIIResponse(
            fii_buy=data.get("fii", {}).get("buy_value", 0),
            fii_sell=data.get("fii", {}).get("sell_value", 0),
            fii_net=data.get("fii", {}).get("net_value", 0),
            dii_buy=data.get("dii", {}).get("buy_value", 0),
            dii_sell=data.get("dii", {}).get("sell_value", 0),
            dii_net=data.get("dii", {}).get("net_value", 0),
            signal=data.get("signal", "neutral"),
            date=data.get("fii", {}).get("date", ""),
        )

    async def get_market_movers(self, index: str = "NIFTY 50") -> MarketMovers:
        """Get top gainers, losers, most active."""
        data = await self.nse.fetch_gainers_losers(index)
        return MarketMovers(
            gainers=[StockQuote(**g) for g in data.get("gainers", [])],
            losers=[StockQuote(**l) for l in data.get("losers", [])],
            most_active=[StockQuote(**a) for a in data.get("most_active", [])],
        )

    async def get_price_history(
        self, symbol: str, period: str = "1Y"
    ) -> list[dict[str, Any]]:
        """Get historical price data from database."""
        # Map period to days
        period_map = {"1M": 30, "3M": 90, "6M": 180, "1Y": 365, "5Y": 1825}
        days = period_map.get(period, 365)

        result = await self.db.execute(
            select(MarketPrice)
            .where(MarketPrice.symbol == symbol)
            .order_by(desc(MarketPrice.date))
            .limit(days)
        )
        prices = result.scalars().all()

        return [
            {
                "date": p.date.isoformat(),
                "open": float(p.open),
                "high": float(p.high),
                "low": float(p.low),
                "close": float(p.close),
                "volume": int(p.volume),
            }
            for p in reversed(prices)
        ]
