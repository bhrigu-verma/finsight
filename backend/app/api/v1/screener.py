"""
FinSight India — Screener API routes.

Endpoints:
- POST /screener/screen — Parametric stock screening
- GET /screener/presets — List pre-built screens
- GET /screener/preset/{name} — Run a preset screen
- POST /screener/nl — Natural language screening
"""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.db.redis_client import get_redis
from app.middleware.auth import OptionalUser
from app.schemas.screener import (
    NLScreenerRequest,
    ScreenerFilter,
    ScreenerPreset,
    ScreenerResponse,
)
from app.services.screener_service import ScreenerService

router = APIRouter(prefix="/screener", tags=["Screener"])


def get_screener_service(
    db: Annotated[AsyncSession, Depends(get_db)],
    redis=Depends(get_redis),
) -> ScreenerService:
    return ScreenerService(db, redis)


@router.post("/screen", response_model=ScreenerResponse)
async def screen_stocks(
    filters: ScreenerFilter,
    service: Annotated[ScreenerService, Depends(get_screener_service)],
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
    sort_by: str = Query(default="market_cap"),
    sort_order: str = Query(default="desc", pattern="^(asc|desc)$"),
):
    """
    Screen stocks using parametric filters.

    Filter by PE, ROE, market cap, promoter holding, FII holding,
    sector, and more. All filters are optional.
    """
    return await service.screen(filters, page, page_size, sort_by, sort_order)


@router.get("/presets", response_model=list[ScreenerPreset])
async def list_presets(
    service: Annotated[ScreenerService, Depends(get_screener_service)],
):
    """List all available pre-built screener presets."""
    return await service.get_presets()


@router.get("/preset/{name}", response_model=ScreenerResponse)
async def run_preset(
    name: str,
    service: Annotated[ScreenerService, Depends(get_screener_service)],
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
):
    """
    Run a pre-built screener preset.

    Available: value_picks, growth_stocks, dividend_aristocrats,
    safe_largecaps, fii_favorites, promoter_pledging_risk,
    nifty50_undervalued, small_cap_gems
    """
    return await service.screen_preset(name, page, page_size)


@router.post("/nl", response_model=ScreenerResponse)
async def natural_language_screen(
    request: NLScreenerRequest,
    service: Annotated[ScreenerService, Depends(get_screener_service)],
):
    """
    Screen stocks using natural language.

    Examples:
    - "high ROE low debt IT companies"
    - "nifty 50 stocks with PE below 15"
    - "small cap with promoter holding above 60%"
    """
    return await service.nl_screen(request.query)
