"""
FinSight India — Portfolio API routes.

Endpoints:
- GET /portfolio — List user portfolios
- POST /portfolio — Create portfolio
- GET /portfolio/{id} — Get portfolio with holdings
- DELETE /portfolio/{id} — Delete portfolio
- POST /portfolio/{id}/holdings — Add holding
- DELETE /portfolio/{id}/holdings/{holding_id} — Remove holding
- POST /portfolio/{id}/import — Import CSV
- GET /portfolio/{id}/analytics — Portfolio analytics
"""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, UploadFile, File
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.db.redis_client import get_redis
from app.middleware.auth import CurrentUser
from app.schemas.portfolio import (
    AddHoldingRequest,
    CreatePortfolioRequest,
    HoldingResponse,
    PortfolioAnalytics,
    PortfolioResponse,
)
from app.services.portfolio_service import PortfolioService

router = APIRouter(prefix="/portfolio", tags=["Portfolio"])


def get_portfolio_service(
    db: Annotated[AsyncSession, Depends(get_db)],
    redis=Depends(get_redis),
) -> PortfolioService:
    return PortfolioService(db, redis)


@router.get("", response_model=list[PortfolioResponse])
async def list_portfolios(
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
):
    """List all portfolios for the current user."""
    return await service.get_portfolios(user.id)


@router.post("", response_model=PortfolioResponse, status_code=201)
async def create_portfolio(
    data: CreatePortfolioRequest,
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
):
    """Create a new portfolio."""
    return await service.create_portfolio(user.id, data.name, data.description or "")


@router.get("/{portfolio_id}", response_model=PortfolioResponse)
async def get_portfolio(
    portfolio_id: UUID,
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
):
    """Get portfolio with all holdings and live prices."""
    return await service.get_portfolio(user.id, portfolio_id)


@router.delete("/{portfolio_id}", status_code=204)
async def delete_portfolio(
    portfolio_id: UUID,
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
):
    """Delete a portfolio and all its holdings."""
    await service.delete_portfolio(user.id, portfolio_id)


@router.post("/{portfolio_id}/holdings", response_model=HoldingResponse, status_code=201)
async def add_holding(
    portfolio_id: UUID,
    data: AddHoldingRequest,
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
):
    """Add a stock holding to a portfolio. Updates existing if same symbol."""
    return await service.add_holding(
        user.id, portfolio_id, data.symbol, data.quantity, data.avg_buy_price
    )


@router.delete("/{portfolio_id}/holdings/{holding_id}", status_code=204)
async def remove_holding(
    portfolio_id: UUID,
    holding_id: UUID,
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
):
    """Remove a holding from a portfolio."""
    await service.remove_holding(user.id, portfolio_id, holding_id)


@router.post("/{portfolio_id}/import")
async def import_csv(
    portfolio_id: UUID,
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
    file: UploadFile = File(...),
):
    """
    Import holdings from a CSV file.

    Supports Zerodha, Groww, and generic CSV formats.
    Expected columns: symbol/Instrument, quantity/Qty., avg_buy_price/Avg. cost
    """
    import csv
    import io

    # Validate file type
    if file.content_type and file.content_type not in (
        "text/csv",
        "application/vnd.ms-excel",
        "application/octet-stream",
    ):
        from app.core import ValidationError
        raise ValidationError("Only CSV files are accepted")

    # Validate file size (max 5MB)
    content = await file.read()
    if len(content) > 5 * 1024 * 1024:
        from app.core import ValidationError
        raise ValidationError("CSV file must be under 5MB")

    text = content.decode("utf-8")
    reader = csv.DictReader(io.StringIO(text))
    rows = list(reader)

    # Limit rows to prevent DoS
    if len(rows) > 1000:
        from app.core import ValidationError
        raise ValidationError("CSV file cannot have more than 1000 rows")

    return await service.import_csv(user.id, portfolio_id, rows)


@router.get("/{portfolio_id}/analytics", response_model=PortfolioAnalytics)
async def portfolio_analytics(
    portfolio_id: UUID,
    user: CurrentUser,
    service: Annotated[PortfolioService, Depends(get_portfolio_service)],
):
    """Get portfolio analytics — sector allocation, top holdings, P&L summary."""
    return await service.get_analytics(user.id, portfolio_id)
