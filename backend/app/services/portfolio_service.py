"""
FinSight India — Portfolio service.

Handles portfolio CRUD, holdings management, analytics, P&L tracking,
and CSV import from Zerodha/Groww/other brokers.
"""

from typing import Any
from uuid import UUID
from decimal import Decimal
from datetime import datetime, timezone

from sqlalchemy import select, desc, and_, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.collectors.nse_collector import NSECollector
from app.core import NotFoundError, ValidationError
from app.core.logging import get_logger
from app.models.company import Company
from app.models.portfolio import Portfolio, PortfolioHolding
from app.schemas.portfolio import (
    PortfolioResponse,
    HoldingResponse,
    PortfolioAnalytics,
)

logger = get_logger(__name__)


class PortfolioService:
    """Portfolio management service."""

    def __init__(self, db: AsyncSession, redis: Any = None) -> None:
        self.db = db
        self.redis = redis
        self.nse = NSECollector()

    # --- Portfolio CRUD ---

    async def create_portfolio(
        self, user_id: UUID, name: str, description: str = ""
    ) -> PortfolioResponse:
        """Create a new portfolio."""
        portfolio = Portfolio(
            user_id=user_id,
            name=name,
            description=description,
        )
        self.db.add(portfolio)
        await self.db.commit()
        await self.db.refresh(portfolio)
        logger.info("portfolio_created", user_id=str(user_id), name=name)
        return PortfolioResponse(
            id=str(portfolio.id),
            name=portfolio.name,
            description=portfolio.description or "",
            holdings=[],
            total_value=0,
            total_invested=0,
            total_pnl=0,
            total_pnl_pct=0,
        )

    async def get_portfolios(self, user_id: UUID) -> list[PortfolioResponse]:
        """Get all portfolios for a user."""
        result = await self.db.execute(
            select(Portfolio)
            .where(Portfolio.user_id == user_id)
            .order_by(desc(Portfolio.created_at))
        )
        portfolios = result.scalars().all()
        return [await self._build_portfolio_response(p) for p in portfolios]

    async def get_portfolio(
        self, user_id: UUID, portfolio_id: UUID
    ) -> PortfolioResponse:
        """Get a single portfolio with holdings."""
        result = await self.db.execute(
            select(Portfolio).where(
                and_(Portfolio.id == portfolio_id, Portfolio.user_id == user_id)
            )
        )
        portfolio = result.scalar_one_or_none()
        if not portfolio:
            raise NotFoundError("Portfolio", str(portfolio_id))
        return await self._build_portfolio_response(portfolio)

    async def delete_portfolio(self, user_id: UUID, portfolio_id: UUID) -> None:
        """Delete a portfolio and its holdings."""
        result = await self.db.execute(
            select(Portfolio).where(
                and_(Portfolio.id == portfolio_id, Portfolio.user_id == user_id)
            )
        )
        portfolio = result.scalar_one_or_none()
        if not portfolio:
            raise NotFoundError("Portfolio", str(portfolio_id))

        await self.db.execute(
            delete(PortfolioHolding).where(
                PortfolioHolding.portfolio_id == portfolio_id
            )
        )
        await self.db.delete(portfolio)
        await self.db.commit()
        logger.info("portfolio_deleted", portfolio_id=str(portfolio_id))

    # --- Holdings ---

    async def add_holding(
        self,
        user_id: UUID,
        portfolio_id: UUID,
        symbol: str,
        quantity: int,
        avg_buy_price: float,
    ) -> HoldingResponse:
        """Add or update a holding in a portfolio."""
        # Verify portfolio ownership
        result = await self.db.execute(
            select(Portfolio).where(
                and_(Portfolio.id == portfolio_id, Portfolio.user_id == user_id)
            )
        )
        if not result.scalar_one_or_none():
            raise NotFoundError("Portfolio", str(portfolio_id))

        # Check if holding already exists
        result = await self.db.execute(
            select(PortfolioHolding).where(
                and_(
                    PortfolioHolding.portfolio_id == portfolio_id,
                    PortfolioHolding.symbol == symbol.upper(),
                )
            )
        )
        existing = result.scalar_one_or_none()

        if existing:
            # Average the buy price
            total_qty = existing.quantity + quantity
            total_cost = (
                existing.quantity * float(existing.avg_buy_price)
                + quantity * avg_buy_price
            )
            existing.quantity = total_qty
            existing.avg_buy_price = Decimal(str(total_cost / total_qty))
            holding = existing
        else:
            holding = PortfolioHolding(
                portfolio_id=portfolio_id,
                symbol=symbol.upper(),
                quantity=quantity,
                avg_buy_price=Decimal(str(avg_buy_price)),
            )
            self.db.add(holding)

        await self.db.commit()
        await self.db.refresh(holding)

        # Get current price
        current_price = await self._get_current_price(holding.symbol)

        return HoldingResponse(
            id=str(holding.id),
            symbol=holding.symbol,
            quantity=holding.quantity,
            avg_buy_price=float(holding.avg_buy_price),
            current_price=current_price,
            current_value=current_price * holding.quantity,
            invested_value=float(holding.avg_buy_price) * holding.quantity,
            pnl=(current_price - float(holding.avg_buy_price)) * holding.quantity,
            pnl_pct=(
                ((current_price / float(holding.avg_buy_price)) - 1) * 100
                if float(holding.avg_buy_price) > 0
                else 0
            ),
        )

    async def remove_holding(
        self, user_id: UUID, portfolio_id: UUID, holding_id: UUID
    ) -> None:
        """Remove a holding from a portfolio."""
        # Verify ownership
        result = await self.db.execute(
            select(Portfolio).where(
                and_(Portfolio.id == portfolio_id, Portfolio.user_id == user_id)
            )
        )
        if not result.scalar_one_or_none():
            raise NotFoundError("Portfolio", str(portfolio_id))

        result = await self.db.execute(
            select(PortfolioHolding).where(
                and_(
                    PortfolioHolding.id == holding_id,
                    PortfolioHolding.portfolio_id == portfolio_id,
                )
            )
        )
        holding = result.scalar_one_or_none()
        if not holding:
            raise NotFoundError("Holding", str(holding_id))

        await self.db.delete(holding)
        await self.db.commit()

    # --- CSV Import ---

    async def import_csv(
        self, user_id: UUID, portfolio_id: UUID, rows: list[dict[str, Any]]
    ) -> dict[str, Any]:
        """
        Import holdings from CSV.

        Expected columns: symbol, quantity, avg_buy_price
        Supports Zerodha, Groww, and generic formats.
        """
        imported = 0
        errors: list[str] = []

        for row in rows:
            try:
                symbol = (
                    row.get("symbol", "")
                    or row.get("Symbol", "")
                    or row.get("Instrument", "")
                ).strip().upper()

                quantity = int(
                    row.get("quantity", 0)
                    or row.get("Quantity", 0)
                    or row.get("Qty.", 0)
                )

                price = float(
                    row.get("avg_buy_price", 0)
                    or row.get("Avg. cost", 0)
                    or row.get("Average Price", 0)
                    or row.get("Buy Price", 0)
                )

                if not symbol or quantity <= 0:
                    errors.append(f"Invalid row: {row}")
                    continue

                # Clean symbol (remove exchange suffix like -EQ, .NS)
                for suffix in ["-EQ", ".NS", ".BO", "-BE"]:
                    symbol = symbol.replace(suffix, "")

                await self.add_holding(user_id, portfolio_id, symbol, quantity, price)
                imported += 1
            except Exception as e:
                errors.append(f"Error importing {row}: {str(e)}")

        logger.info(
            "csv_import_completed",
            user_id=str(user_id),
            imported=imported,
            errors=len(errors),
        )
        return {"imported": imported, "errors": errors}

    # --- Analytics ---

    async def get_analytics(
        self, user_id: UUID, portfolio_id: UUID
    ) -> PortfolioAnalytics:
        """Calculate portfolio analytics."""
        portfolio_resp = await self.get_portfolio(user_id, portfolio_id)

        # Sector allocation
        sector_map: dict[str, float] = {}
        for h in portfolio_resp.holdings:
            # Look up sector from Company model
            company_result = await self.db.execute(
                select(Company.sector).where(Company.symbol == h.symbol)
            )
            sector_row = company_result.scalar_one_or_none()
            sector = sector_row or "Unknown"
            value = h.current_value
            sector_map[sector] = sector_map.get(sector, 0) + value

        total_value = portfolio_resp.total_value or 1
        sector_allocation = [
            {"sector": s, "value": v, "weight": (v / total_value) * 100}
            for s, v in sector_map.items()
        ]

        # Top holdings by weight
        sorted_holdings = sorted(
            portfolio_resp.holdings,
            key=lambda x: x.current_value,
            reverse=True,
        )
        top_holdings = [
            {
                "symbol": h.symbol,
                "value": h.current_value,
                "weight": (h.current_value / total_value) * 100,
                "pnl_pct": h.pnl_pct,
            }
            for h in sorted_holdings[:10]
        ]

        return PortfolioAnalytics(
            total_value=portfolio_resp.total_value,
            total_invested=portfolio_resp.total_invested,
            total_pnl=portfolio_resp.total_pnl,
            total_pnl_pct=portfolio_resp.total_pnl_pct,
            holdings_count=len(portfolio_resp.holdings),
            sector_allocation=sector_allocation,
            top_holdings=top_holdings,
        )

    # --- Helpers ---

    async def _get_current_price(self, symbol: str) -> float:
        """Get current price with caching."""
        cache_key = f"price:{symbol}"
        if self.redis:
            cached = await self.redis.get(cache_key)
            if cached:
                return float(cached)

        try:
            quote = await self.nse.fetch_quote(symbol)
            price = float(quote.get("price", 0))
            if self.redis and price > 0:
                await self.redis.setex(cache_key, 30, str(price))
            return price
        except Exception:
            return 0.0

    async def _build_portfolio_response(
        self, portfolio: Portfolio
    ) -> PortfolioResponse:
        """Build full portfolio response with live prices."""
        result = await self.db.execute(
            select(PortfolioHolding).where(
                PortfolioHolding.portfolio_id == portfolio.id
            )
        )
        holdings_db = result.scalars().all()

        holdings: list[HoldingResponse] = []
        total_value = 0.0
        total_invested = 0.0

        for h in holdings_db:
            current_price = await self._get_current_price(h.symbol)
            current_value = current_price * h.quantity
            invested = float(h.avg_buy_price) * h.quantity
            pnl = current_value - invested
            pnl_pct = ((current_price / float(h.avg_buy_price)) - 1) * 100 if float(h.avg_buy_price) > 0 else 0

            holdings.append(
                HoldingResponse(
                    id=str(h.id),
                    symbol=h.symbol,
                    quantity=h.quantity,
                    avg_buy_price=float(h.avg_buy_price),
                    current_price=current_price,
                    current_value=current_value,
                    invested_value=invested,
                    pnl=pnl,
                    pnl_pct=pnl_pct,
                )
            )
            total_value += current_value
            total_invested += invested

        total_pnl = total_value - total_invested
        total_pnl_pct = ((total_value / total_invested) - 1) * 100 if total_invested > 0 else 0

        return PortfolioResponse(
            id=str(portfolio.id),
            name=portfolio.name,
            description=portfolio.description or "",
            holdings=holdings,
            total_value=total_value,
            total_invested=total_invested,
            total_pnl=total_pnl,
            total_pnl_pct=total_pnl_pct,
        )
