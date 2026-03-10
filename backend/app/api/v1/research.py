"""
FinSight India — Research & AI API routes.

Endpoints:
- GET /research/sentiment/{symbol} — Sentiment analysis
- GET /research/news — News feed (optionally by symbol)
- POST /research/report/{symbol} — Generate AI research report
- GET /research/report/{symbol} — Get latest report
- GET /research/red-flags/{symbol} — Red flags for a company
"""

from typing import Annotated, Any

from fastapi import APIRouter, Depends, Query
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.db.redis_client import get_redis
from app.middleware.auth import CurrentUser, OptionalUser, ProUser
from app.schemas.research import (
    ResearchReportResponse,
    SentimentResponse,
)
from app.services.research_service import ResearchService

router = APIRouter(prefix="/research", tags=["Research & AI"])


def get_research_service(
    db: Annotated[AsyncSession, Depends(get_db)],
    redis=Depends(get_redis),
) -> ResearchService:
    return ResearchService(db, redis)


@router.get("/sentiment/{symbol}", response_model=SentimentResponse)
async def get_sentiment(
    symbol: str,
    service: Annotated[ResearchService, Depends(get_research_service)],
):
    """
    Get sentiment analysis for a company.

    Aggregates news sentiment from multiple Indian financial sources.
    Uses FinBERT when available, falls back to keyword-based analysis.
    """
    return await service.get_sentiment(symbol)


@router.get("/news")
async def get_news(
    service: Annotated[ResearchService, Depends(get_research_service)],
    symbol: str | None = Query(default=None, description="Filter by symbol"),
    limit: int = Query(default=30, ge=1, le=100),
):
    """Get latest financial news, optionally filtered by company."""
    return await service.get_news(symbol, limit)


@router.post("/report/{symbol}", response_model=ResearchReportResponse)
async def generate_report(
    symbol: str,
    user: CurrentUser,
    service: Annotated[ResearchService, Depends(get_research_service)],
):
    """
    Generate an AI research report for a company.

    Requires authentication. Pro users get more detailed reports.
    Analyzes financials, shareholding, news sentiment, and peer comparison.
    """
    return await service.generate_report(symbol, user.id)


@router.get("/report/{symbol}", response_model=ResearchReportResponse)
async def get_report(
    symbol: str,
    user: CurrentUser,
    service: Annotated[ResearchService, Depends(get_research_service)],
):
    """Get the latest research report for a company."""
    return await service.generate_report(symbol, user.id)


@router.get("/red-flags/{symbol}")
async def get_red_flags(
    symbol: str,
    service: Annotated[ResearchService, Depends(get_research_service)],
):
    """
    Get detected red flags for a company.

    Checks for: promoter pledging, auditor changes, declining margins,
    related party transactions, debt concerns, etc.
    """
    return await service.get_red_flags(symbol)
