"""
FinSight India — Research & AI service.

Orchestrates:
- News sentiment analysis
- AI-powered research reports
- Red flag detection
- Natural language queries about companies
"""

from typing import Any
from uuid import UUID
from datetime import datetime, timezone

from sqlalchemy import select, desc, and_
from sqlalchemy.ext.asyncio import AsyncSession

from app.collectors.news_collector import NewsCollector
from app.core.logging import get_logger
from app.models.analysis import AnalysisReport, RedFlag
from app.models.news import NewsArticle, SentimentRecord
from app.schemas.research import (
    SentimentResponse,
    ResearchReportResponse,
    AlertResponse,
)

logger = get_logger(__name__)


class ResearchService:
    """AI-powered research and analysis service."""

    def __init__(self, db: AsyncSession, redis: Any = None) -> None:
        self.db = db
        self.redis = redis
        self.news_collector = NewsCollector()

    # --- Sentiment ---

    async def get_sentiment(self, symbol: str) -> SentimentResponse:
        """
        Get sentiment analysis for a company.

        Uses cached sentiment from DB or computes on-the-fly.
        """
        # Check cached sentiment record
        result = await self.db.execute(
            select(SentimentRecord)
            .where(SentimentRecord.symbol == symbol.upper())
            .order_by(desc(SentimentRecord.date))
            .limit(1)
        )
        cached = result.scalar_one_or_none()

        if cached:
            return SentimentResponse(
                symbol=symbol.upper(),
                overall_score=cached.overall_score or 0,
                positive_pct=cached.positive_pct or 0,
                negative_pct=cached.negative_pct or 0,
                neutral_pct=cached.neutral_pct or 0,
                article_count=cached.article_count or 0,
                aspects=cached.aspect_scores or {},
                date=cached.date.isoformat() if cached.date else "",
                source="cached",
            )

        # Fallback: fetch news and compute basic sentiment
        articles = await self.news_collector.search_news(symbol)
        if not articles:
            return SentimentResponse(
                symbol=symbol.upper(),
                overall_score=0.5,
                positive_pct=0,
                negative_pct=0,
                neutral_pct=100,
                article_count=0,
                aspects={},
                date=datetime.now(timezone.utc).isoformat(),
                source="no_data",
            )

        # Simple keyword-based sentiment (fallback when FinBERT not loaded)
        sentiment = _basic_sentiment(articles)
        return SentimentResponse(
            symbol=symbol.upper(),
            overall_score=sentiment["score"],
            positive_pct=sentiment["positive"],
            negative_pct=sentiment["negative"],
            neutral_pct=sentiment["neutral"],
            article_count=len(articles),
            aspects={},
            date=datetime.now(timezone.utc).isoformat(),
            source="basic",
        )

    # --- News ---

    async def get_news(
        self, symbol: str | None = None, limit: int = 30
    ) -> list[dict[str, Any]]:
        """Get latest news, optionally filtered by symbol."""
        if symbol:
            # Try DB first
            result = await self.db.execute(
                select(NewsArticle)
                .where(NewsArticle.related_symbols.contains([symbol.upper()]))
                .order_by(desc(NewsArticle.published_at))
                .limit(limit)
            )
            articles = result.scalars().all()
            if articles:
                return [
                    {
                        "title": a.title,
                        "url": a.url,
                        "source": a.source,
                        "description": a.summary or "",
                        "published_at": a.published_at.isoformat() if a.published_at else "",
                        "sentiment_score": a.sentiment_score,
                        "sentiment_label": a.sentiment_label,
                    }
                    for a in articles
                ]

            # Fallback to live collection
            return await self.news_collector.search_news(symbol)

        # General market news
        return await self.news_collector.fetch_all_news()

    # --- Research Reports ---

    async def generate_report(
        self, symbol: str, user_id: UUID | None = None
    ) -> ResearchReportResponse:
        """
        Generate an AI research report for a company.

        In mock mode: returns a template report.
        In production: uses LLM to generate comprehensive analysis.
        """
        logger.info("report_generation_started", symbol=symbol)

        # Check for existing recent report
        result = await self.db.execute(
            select(AnalysisReport)
            .where(
                and_(
                    AnalysisReport.symbol == symbol.upper(),
                    AnalysisReport.status == "completed",
                )
            )
            .order_by(desc(AnalysisReport.created_at))
            .limit(1)
        )
        existing = result.scalar_one_or_none()

        if existing:
            return ResearchReportResponse(
                id=str(existing.id),
                symbol=symbol.upper(),
                title=f"Research Report: {symbol}",
                executive_summary=existing.executive_summary or "",
                bull_thesis=existing.bull_thesis or "",
                bear_thesis=existing.bear_thesis or "",
                key_metrics=existing.financial_highlights or {},
                full_report=existing.full_report or {},
                status=existing.status,
                created_at=existing.created_at.isoformat() if existing.created_at else "",
            )

        # Create a new report (mock mode)
        report = AnalysisReport(
            symbol=symbol.upper(),
            user_id=user_id,
            report_type="deep_analysis",
            executive_summary=f"Comprehensive analysis of {symbol.upper()} covering financials, promoter activity, institutional flows, and market position.",
            bull_thesis="Strong fundamentals with improving margins and consistent promoter holding.",
            bear_thesis="Valuation concerns and potential sector headwinds.",
            recommendation="HOLD",
            financial_highlights={
                "confidence": 0.7,
                "risk_rating": "MODERATE",
            },
            full_report={
                "sections": [
                    {"title": "Financial Analysis", "content": "Detailed financial analysis pending AI processing."},
                    {"title": "Shareholding Analysis", "content": "Shareholding pattern analysis pending AI processing."},
                    {"title": "Technical Analysis", "content": "Technical indicators analysis pending AI processing."},
                    {"title": "Peer Comparison", "content": "Peer comparison pending AI processing."},
                    {"title": "Risk Assessment", "content": "Risk assessment pending AI processing."},
                ],
            },
            status="completed",
        )
        self.db.add(report)
        await self.db.commit()
        await self.db.refresh(report)

        logger.info("report_generated", symbol=symbol, report_id=str(report.id))

        return ResearchReportResponse(
            id=str(report.id),
            symbol=symbol.upper(),
            title=f"AI Research Report: {symbol.upper()}",
            executive_summary=report.executive_summary or "",
            bull_thesis=report.bull_thesis or "",
            bear_thesis=report.bear_thesis or "",
            key_metrics=report.financial_highlights or {},
            full_report=report.full_report or {},
            status=report.status,
            created_at=report.created_at.isoformat() if report.created_at else "",
        )

    # --- Red Flags ---

    async def get_red_flags(self, symbol: str) -> list[dict[str, Any]]:
        """Get active red flags for a company."""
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
            {
                "flag_type": f.flag_type,
                "severity": f.severity,
                "title": f.title,
                "description": f.description,
                "data": f.data,
                "detected_at": f.created_at.isoformat() if f.created_at else "",
            }
            for f in flags
        ]


def _basic_sentiment(articles: list[dict[str, Any]]) -> dict[str, float]:
    """
    Basic keyword-based sentiment analysis fallback.

    Returns normalized scores when FinBERT is not available.
    """
    positive_words = {
        "surge", "rally", "gain", "profit", "growth", "bullish", "buy",
        "upgrade", "outperform", "strong", "beat", "record", "high",
        "positive", "optimistic", "upside", "dividend", "bonus",
    }
    negative_words = {
        "fall", "drop", "loss", "crash", "bearish", "sell", "downgrade",
        "underperform", "weak", "miss", "low", "negative", "risk",
        "decline", "debt", "default", "fraud", "scam", "penalty",
    }

    pos_count = 0
    neg_count = 0
    total = len(articles)

    for article in articles:
        text = (
            article.get("title", "") + " " + article.get("description", "")
        ).lower()
        words = set(text.split())

        has_positive = bool(words & positive_words)
        has_negative = bool(words & negative_words)

        if has_positive and not has_negative:
            pos_count += 1
        elif has_negative and not has_positive:
            neg_count += 1
        elif has_positive and has_negative:
            # Both present — count as neutral
            pass
        # else: no keywords — neutral

    neutral_count = total - pos_count - neg_count
    if neutral_count < 0:
        neutral_count = 0

    denom = total or 1
    positive_pct = (pos_count / denom) * 100
    negative_pct = (neg_count / denom) * 100
    neutral_pct = 100 - positive_pct - negative_pct
    score = 0.5 + (positive_pct - negative_pct) / 200  # Normalize to 0-1

    return {
        "score": max(0, min(1, score)),
        "positive": round(positive_pct, 1),
        "negative": round(negative_pct, 1),
        "neutral": round(max(0, neutral_pct), 1),
    }
