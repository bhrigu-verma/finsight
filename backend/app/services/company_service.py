"""
FinSight India — Company service.

Full company analysis: financials, shareholding, red flags, peer comparison.
"""

from typing import Any
from uuid import UUID

from sqlalchemy import select, desc, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.collectors.nse_collector import NSECollector
from app.core import NotFoundError
from app.core.logging import get_logger
from app.models.company import Company
from app.models.financial import FinancialStatement, ShareholdingPattern
from app.models.analysis import RedFlag
from app.schemas.company import (
    CompanyDetail,
    FinancialStatementSchema,
    PeerComparison,
    RedFlagSchema,
    ShareholdingResponse,
)

logger = get_logger(__name__)


class CompanyService:
    """Company data and analysis service."""

    def __init__(self, db: AsyncSession, redis: Any = None) -> None:
        self.db = db
        self.redis = redis
        self.nse = NSECollector()

    async def get_company(self, symbol: str) -> CompanyDetail:
        """Get full company details."""
        result = await self.db.execute(
            select(Company).where(Company.symbol == symbol.upper())
        )
        company = result.scalar_one_or_none()
        if not company:
            raise NotFoundError("Company", symbol)

        # Get live quote
        try:
            quote = await self.nse.fetch_quote(symbol.upper())
        except Exception:
            quote = {}

        return CompanyDetail(
            id=str(company.id),
            symbol=company.symbol,
            name=company.name,
            bse_code=company.bse_code,
            isin=company.isin,
            sector=company.sector or "",
            industry=company.industry or "",
            market_cap_category=company.market_cap_category or "",
            market_cap=company.market_cap or 0,
            pe_ratio=company.pe_ratio,
            pb_ratio=company.pb_ratio,
            roe=company.roe,
            roce=company.roce,
            debt_to_equity=company.debt_to_equity,
            dividend_yield=company.dividend_yield,
            promoter_holding=company.promoter_holding,
            promoter_pledge_pct=company.promoter_pledge_pct,
            fii_holding=company.fii_holding,
            dii_holding=company.dii_holding,
            risk_score=company.risk_score,
            is_nifty50=company.is_nifty50 or False,
            is_nifty500=company.is_nifty500 or False,
            current_price=quote.get("price", 0),
            change=quote.get("change", 0),
            change_pct=quote.get("change_pct", 0),
            high_52w=quote.get("high_52w", 0),
            low_52w=quote.get("low_52w", 0),
        )

    async def get_financials(
        self, symbol: str, statement_type: str = "income", period: str = "quarterly"
    ) -> list[FinancialStatementSchema]:
        """Get financial statements for a company."""
        result = await self.db.execute(
            select(FinancialStatement)
            .where(
                and_(
                    FinancialStatement.symbol == symbol.upper(),
                    FinancialStatement.statement_type == statement_type,
                    FinancialStatement.period == period,
                )
            )
            .order_by(desc(FinancialStatement.date))
            .limit(12)
        )
        statements = result.scalars().all()
        return [FinancialStatementSchema.model_validate(s) for s in statements]

    async def get_shareholding(self, symbol: str) -> list[ShareholdingResponse]:
        """Get quarterly shareholding pattern."""
        result = await self.db.execute(
            select(ShareholdingPattern)
            .where(ShareholdingPattern.symbol == symbol.upper())
            .order_by(desc(ShareholdingPattern.year), desc(ShareholdingPattern.quarter))
            .limit(8)
        )
        patterns = result.scalars().all()
        return [
            ShareholdingResponse(
                quarter=f"{p.quarter} FY{p.year}" if p.quarter else "",
                promoter=p.promoter_holding or 0,
                fii=p.fii_holding or 0,
                dii=p.dii_holding or 0,
                public=p.public_holding or 0,
                promoter_pledge_pct=p.promoter_pledge_pct or 0,
            )
            for p in patterns
        ]

    async def get_red_flags(self, symbol: str) -> list[RedFlagSchema]:
        """Get detected red flags for a company."""
        result = await self.db.execute(
            select(RedFlag)
            .where(
                and_(
                    RedFlag.symbol == symbol.upper(),
                    RedFlag.is_active == True,
                )
            )
            .order_by(desc(RedFlag.severity))
        )
        flags = result.scalars().all()
        return [
            RedFlagSchema(
                flag_type=f.flag_type,
                severity=f.severity,
                title=f.title,
                description=f.description,
                detected_at=f.created_at.isoformat() if f.created_at else "",
            )
            for f in flags
        ]

    async def get_peer_comparison(self, symbol: str) -> list[PeerComparison]:
        """Get peer comparison for a company's sector."""
        # Get company sector
        result = await self.db.execute(
            select(Company).where(Company.symbol == symbol.upper())
        )
        company = result.scalar_one_or_none()
        if not company or not company.industry:
            return []

        # Get peers in same industry
        result = await self.db.execute(
            select(Company)
            .where(
                and_(
                    Company.industry == company.industry,
                    Company.market_cap.isnot(None),
                )
            )
            .order_by(desc(Company.market_cap))
            .limit(10)
        )
        peers = result.scalars().all()

        return [
            PeerComparison(
                symbol=p.symbol,
                name=p.name,
                market_cap=p.market_cap or 0,
                pe_ratio=p.pe_ratio,
                pb_ratio=p.pb_ratio,
                roe=p.roe,
                roce=p.roce,
                debt_to_equity=p.debt_to_equity,
                promoter_holding=p.promoter_holding,
            )
            for p in peers
        ]

    async def search_companies(
        self, query: str, limit: int = 20
    ) -> list[dict[str, Any]]:
        """Search companies by name or symbol."""
        # Escape SQL LIKE wildcards to prevent injection
        escaped = query.upper().replace("%", "\\%").replace("_", "\\_")
        search = f"%{escaped}%"
        result = await self.db.execute(
            select(Company)
            .where(
                Company.symbol.ilike(search)
                | Company.name.ilike(search)
            )
            .limit(limit)
        )
        companies = result.scalars().all()
        return [
            {
                "symbol": c.symbol,
                "name": c.name,
                "sector": c.sector,
                "market_cap_category": c.market_cap_category,
            }
            for c in companies
        ]
