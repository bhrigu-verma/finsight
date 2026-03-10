"""
FinSight India — Company API routes.

Endpoints:
- GET /company/{symbol} — Full company details
- GET /company/{symbol}/financials — Financial statements
- GET /company/{symbol}/shareholding — Quarterly shareholding pattern
- GET /company/{symbol}/red-flags — Detected red flags
- GET /company/{symbol}/peers — Peer comparison
- GET /company/search — Search companies
"""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.db.redis_client import get_redis
from app.middleware.auth import OptionalUser
from app.schemas.company import (
    CompanyDetail,
    FinancialStatementSchema,
    PeerComparison,
    RedFlagSchema,
    ShareholdingResponse,
)
from app.services.company_service import CompanyService

router = APIRouter(prefix="/company", tags=["Company"])


def get_company_service(
    db: Annotated[AsyncSession, Depends(get_db)],
    redis=Depends(get_redis),
) -> CompanyService:
    return CompanyService(db, redis)


@router.get("/search")
async def search_companies(
    q: str = Query(..., min_length=1, description="Search query"),
    limit: int = Query(default=20, le=50),
    service: CompanyService = Depends(get_company_service),
):
    """Search companies by name or symbol."""
    return await service.search_companies(q, limit)


@router.get("/{symbol}", response_model=CompanyDetail)
async def company_detail(
    symbol: str,
    service: Annotated[CompanyService, Depends(get_company_service)],
):
    """Get full company details with live quote."""
    return await service.get_company(symbol)


@router.get("/{symbol}/financials", response_model=list[FinancialStatementSchema])
async def company_financials(
    symbol: str,
    service: Annotated[CompanyService, Depends(get_company_service)],
    statement_type: str = Query(default="income", regex="^(income|balance_sheet|cash_flow)$"),
    period: str = Query(default="quarterly", regex="^(quarterly|annual)$"),
):
    """Get financial statements (income, balance sheet, cash flow)."""
    return await service.get_financials(symbol, statement_type, period)


@router.get("/{symbol}/shareholding", response_model=list[ShareholdingResponse])
async def company_shareholding(
    symbol: str,
    service: Annotated[CompanyService, Depends(get_company_service)],
):
    """Get quarterly shareholding pattern (promoter, FII, DII, public)."""
    return await service.get_shareholding(symbol)


@router.get("/{symbol}/red-flags", response_model=list[RedFlagSchema])
async def company_red_flags(
    symbol: str,
    service: Annotated[CompanyService, Depends(get_company_service)],
):
    """Get detected red flags for a company."""
    return await service.get_red_flags(symbol)


@router.get("/{symbol}/peers", response_model=list[PeerComparison])
async def company_peers(
    symbol: str,
    service: Annotated[CompanyService, Depends(get_company_service)],
):
    """Get peer comparison within the same industry."""
    return await service.get_peer_comparison(symbol)
