"""
FinSight India — Stock screener service.

Supports:
- Parametric screening (PE, ROE, market cap, etc.)
- Natural language queries ("high ROE low debt IT companies")
- Pre-built screens (value picks, growth stocks, dividend aristocrats)
"""

from typing import Any

from sqlalchemy import select, and_, desc, asc
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.logging import get_logger
from app.models.company import Company
from app.schemas.screener import (
    ScreenerFilter,
    ScreenerResponse,
    ScreenerResult,
    ScreenerPreset,
)

logger = get_logger(__name__)

# Pre-built screener presets for Indian markets
PRESETS: dict[str, ScreenerFilter] = {
    "value_picks": ScreenerFilter(
        pe_max=15,
        pb_max=2,
        roe_min=12,
        debt_to_equity_max=1,
        promoter_holding_min=40,
        label="Value Picks — Low PE, High ROE, Strong Promoters",
    ),
    "growth_stocks": ScreenerFilter(
        roe_min=18,
        roce_min=18,
        pe_max=50,
        market_cap_min=5000,
        label="Growth Stocks — High ROE/ROCE, Large Cap",
    ),
    "dividend_aristocrats": ScreenerFilter(
        dividend_yield_min=2.0,
        pe_max=25,
        debt_to_equity_max=1.5,
        label="Dividend Aristocrats — Steady Yielders",
    ),
    "safe_largecaps": ScreenerFilter(
        market_cap_min=50000,
        debt_to_equity_max=0.5,
        roe_min=15,
        promoter_holding_min=50,
        label="Safe Large Caps — Fortress Balance Sheets",
    ),
    "fii_favorites": ScreenerFilter(
        fii_holding_min=20,
        market_cap_min=10000,
        roe_min=12,
        label="FII Favorites — Institutional Darlings",
    ),
    "promoter_pledging_risk": ScreenerFilter(
        promoter_pledge_pct_min=20,
        label="⚠️ Promoter Pledging Risk — High Pledge",
    ),
    "nifty50_undervalued": ScreenerFilter(
        is_nifty50=True,
        pe_max=20,
        roe_min=12,
        label="Nifty 50 Undervalued — Index Bargains",
    ),
    "small_cap_gems": ScreenerFilter(
        market_cap_max=5000,
        roe_min=20,
        debt_to_equity_max=0.5,
        promoter_holding_min=50,
        label="Small Cap Gems — Hidden Compounders",
    ),
}


class ScreenerService:
    """Stock screener with parametric and NL query support."""

    def __init__(self, db: AsyncSession, redis: Any = None) -> None:
        self.db = db
        self.redis = redis

    async def screen(
        self, filters: ScreenerFilter, page: int = 1, page_size: int = 25, sort_by: str = "market_cap", sort_order: str = "desc"
    ) -> ScreenerResponse:
        """Apply screener filters and return matching stocks."""
        query = select(Company)
        conditions = []

        # Apply each filter
        if filters.pe_min is not None:
            conditions.append(Company.pe_ratio >= filters.pe_min)
        if filters.pe_max is not None:
            conditions.append(Company.pe_ratio <= filters.pe_max)
        if filters.pb_min is not None:
            conditions.append(Company.pb_ratio >= filters.pb_min)
        if filters.pb_max is not None:
            conditions.append(Company.pb_ratio <= filters.pb_max)
        if filters.roe_min is not None:
            conditions.append(Company.roe >= filters.roe_min)
        if filters.roe_max is not None:
            conditions.append(Company.roe <= filters.roe_max)
        if filters.roce_min is not None:
            conditions.append(Company.roce >= filters.roce_min)
        if filters.roce_max is not None:
            conditions.append(Company.roce <= filters.roce_max)
        if filters.debt_to_equity_max is not None:
            conditions.append(Company.debt_to_equity <= filters.debt_to_equity_max)
        if filters.debt_to_equity_min is not None:
            conditions.append(Company.debt_to_equity >= filters.debt_to_equity_min)
        if filters.dividend_yield_min is not None:
            conditions.append(Company.dividend_yield >= filters.dividend_yield_min)
        if filters.market_cap_min is not None:
            conditions.append(Company.market_cap >= filters.market_cap_min)
        if filters.market_cap_max is not None:
            conditions.append(Company.market_cap <= filters.market_cap_max)
        if filters.promoter_holding_min is not None:
            conditions.append(Company.promoter_holding >= filters.promoter_holding_min)
        if filters.fii_holding_min is not None:
            conditions.append(Company.fii_holding >= filters.fii_holding_min)
        if filters.promoter_pledge_pct_min is not None:
            conditions.append(Company.promoter_pledge_pct >= filters.promoter_pledge_pct_min)
        if filters.promoter_pledge_pct_max is not None:
            conditions.append(Company.promoter_pledge_pct <= filters.promoter_pledge_pct_max)
        if filters.sector:
            conditions.append(Company.sector == filters.sector)
        if filters.industry:
            conditions.append(Company.industry == filters.industry)
        if filters.is_nifty50:
            conditions.append(Company.is_nifty50 == True)
        if filters.is_nifty500:
            conditions.append(Company.is_nifty500 == True)

        if conditions:
            query = query.where(and_(*conditions))

        # Sorting — whitelist allowed columns
        ALLOWED_SORT_COLUMNS = {
            "market_cap", "pe_ratio", "pb_ratio", "roe", "roce",
            "debt_to_equity", "dividend_yield", "promoter_holding",
            "fii_holding", "risk_score", "symbol", "name",
        }
        if sort_by not in ALLOWED_SORT_COLUMNS:
            sort_by = "market_cap"
        sort_col = getattr(Company, sort_by, Company.market_cap)
        if sort_order == "asc":
            query = query.order_by(asc(sort_col))
        else:
            query = query.order_by(desc(sort_col))

        # Count total
        from sqlalchemy import func
        count_query = select(func.count()).select_from(query.subquery())
        count_result = await self.db.execute(count_query)
        total = count_result.scalar() or 0

        # Paginate
        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)

        result = await self.db.execute(query)
        companies = result.scalars().all()

        results = [
            ScreenerResult(
                symbol=c.symbol,
                name=c.name,
                sector=c.sector or "",
                market_cap=c.market_cap or 0,
                pe_ratio=c.pe_ratio,
                pb_ratio=c.pb_ratio,
                roe=c.roe,
                roce=c.roce,
                debt_to_equity=c.debt_to_equity,
                dividend_yield=c.dividend_yield,
                promoter_holding=c.promoter_holding,
                fii_holding=c.fii_holding,
                risk_score=c.risk_score,
            )
            for c in companies
        ]

        return ScreenerResponse(
            results=results,
            total=total,
            page=page,
            page_size=page_size,
            filters_applied=filters.model_dump(exclude_none=True),
        )

    async def screen_preset(
        self, preset_name: str, page: int = 1, page_size: int = 25
    ) -> ScreenerResponse:
        """Apply a pre-built screener preset."""
        filters = PRESETS.get(preset_name)
        if not filters:
            # Return empty with all presets listed
            return ScreenerResponse(
                results=[], total=0, page=1, page_size=page_size, filters_applied={}
            )
        return await self.screen(filters, page=page, page_size=page_size)

    async def get_presets(self) -> list[ScreenerPreset]:
        """List all available screener presets."""
        return [
            ScreenerPreset(
                id=key,
                name=f.label or key.replace("_", " ").title(),
                description=f.label or "",
                filters=f.model_dump(exclude_none=True, exclude={"label"}),
            )
            for key, f in PRESETS.items()
        ]

    async def nl_screen(self, query: str) -> ScreenerResponse:
        """
        Natural language stock screening.

        Parses queries like:
        - "high ROE low debt IT companies"
        - "nifty 50 stocks with PE below 15"
        - "small cap with promoter holding above 60%"

        Falls back to keyword matching if AI is not available.
        """
        logger.info("nl_screen_query", query=query)
        filters = _parse_nl_query(query)
        return await self.screen(filters)


def _parse_nl_query(query: str) -> ScreenerFilter:
    """
    Parse a natural language query into screener filters.

    This is a rule-based fallback; the AI-powered version
    uses the LLM to generate structured filters.
    """
    q = query.lower()
    filters: dict[str, Any] = {}

    # ROE
    if "high roe" in q or "roe above" in q:
        filters["roe_min"] = 15
    if "very high roe" in q:
        filters["roe_min"] = 20

    # PE
    if "low pe" in q or "undervalued" in q or "value" in q:
        filters["pe_max"] = 15
    if "pe below 20" in q:
        filters["pe_max"] = 20
    if "pe below 15" in q:
        filters["pe_max"] = 15

    # Debt
    if "low debt" in q or "debt free" in q or "zero debt" in q:
        filters["debt_to_equity_max"] = 0.1 if "zero" in q or "free" in q else 0.5

    # Market cap
    if "large cap" in q or "largecap" in q:
        filters["market_cap_min"] = 20000
    elif "mid cap" in q or "midcap" in q:
        filters["market_cap_min"] = 5000
        filters["market_cap_max"] = 20000
    elif "small cap" in q or "smallcap" in q:
        filters["market_cap_max"] = 5000

    # Sector keywords
    sector_map = {
        "it": "Information Technology",
        "tech": "Information Technology",
        "bank": "Financial Services",
        "banking": "Financial Services",
        "pharma": "Healthcare",
        "auto": "Automobile",
        "fmcg": "Fast Moving Consumer Goods",
        "metal": "Metals & Mining",
        "energy": "Oil Gas & Consumable Fuels",
        "real estate": "Realty",
        "infra": "Construction",
    }
    for keyword, sector in sector_map.items():
        if keyword in q:
            filters["sector"] = sector
            break

    # Index
    if "nifty 50" in q or "nifty50" in q:
        filters["is_nifty50"] = True
    if "nifty 500" in q or "nifty500" in q:
        filters["is_nifty500"] = True

    # Promoter
    if "high promoter" in q or "strong promoter" in q:
        filters["promoter_holding_min"] = 50

    # FII
    if "fii" in q and ("high" in q or "favorite" in q):
        filters["fii_holding_min"] = 15

    # Dividend
    if "dividend" in q:
        filters["dividend_yield_min"] = 2.0

    # Pledging risk
    if "pledge" in q or "pledging" in q:
        filters["promoter_pledge_pct_min"] = 20

    return ScreenerFilter(**filters)
