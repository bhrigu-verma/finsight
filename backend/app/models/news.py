"""
FinSight India — News and sentiment models.
"""

import uuid
from datetime import datetime

from sqlalchemy import DateTime, Float, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import ARRAY, UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.models import BaseModel


class NewsArticle(BaseModel):
    """News articles from various Indian financial news sources."""

    __tablename__ = "news_articles"

    title: Mapped[str] = mapped_column(String(500), nullable=False)
    content: Mapped[str | None] = mapped_column(Text, nullable=True)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    url: Mapped[str] = mapped_column(String(1000), unique=True, nullable=False)
    source: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    author: Mapped[str | None] = mapped_column(String(255), nullable=True)
    image_url: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    published_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), index=True, nullable=False
    )
    collected_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    # Related companies (symbols)
    related_symbols: Mapped[list[str] | None] = mapped_column(ARRAY(String), nullable=True)

    # Sentiment (filled by sentiment processor)
    sentiment_label: Mapped[str | None] = mapped_column(
        String(20), nullable=True
    )  # bullish, bearish, neutral
    sentiment_score: Mapped[float | None] = mapped_column(Float, nullable=True)  # -1.0 to 1.0
    sentiment_confidence: Mapped[float | None] = mapped_column(Float, nullable=True)  # 0.0 to 1.0

    def __repr__(self) -> str:
        return f"<News '{self.title[:50]}...' ({self.source})>"


class SentimentRecord(BaseModel):
    """Aggregated sentiment data for a company at a point in time."""

    __tablename__ = "sentiment_records"

    company_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("companies.id"), index=True, nullable=False
    )
    symbol: Mapped[str] = mapped_column(String(20), index=True, nullable=False)
    date: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True, nullable=False)

    # Aggregate sentiment for the day
    overall_score: Mapped[float] = mapped_column(Float, nullable=False)  # -1.0 to 1.0
    overall_label: Mapped[str] = mapped_column(String(20), nullable=False)
    article_count: Mapped[int] = mapped_column(default=0)

    # Aspect-level sentiment
    revenue_sentiment: Mapped[float | None] = mapped_column(Float, nullable=True)
    management_sentiment: Mapped[float | None] = mapped_column(Float, nullable=True)
    sector_sentiment: Mapped[float | None] = mapped_column(Float, nullable=True)
    promoter_sentiment: Mapped[float | None] = mapped_column(Float, nullable=True)
    regulatory_sentiment: Mapped[float | None] = mapped_column(Float, nullable=True)

    def __repr__(self) -> str:
        return f"<Sentiment {self.symbol} {self.date} {self.overall_label}>"
