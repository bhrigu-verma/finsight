"""
FinSight India — Research and AI schemas.

Used by: research_service.py, research.py routes
"""

from typing import Any
from pydantic import BaseModel, Field


class SentimentResponse(BaseModel):
    """Sentiment analysis result."""
    symbol: str
    overall_score: float = 0.5
    positive_pct: float = 0
    negative_pct: float = 0
    neutral_pct: float = 100
    article_count: int = 0
    aspects: dict[str, Any] = Field(default_factory=dict)
    date: str = ""
    source: str = "basic"


class ResearchReportResponse(BaseModel):
    """AI-generated research report."""
    id: str
    symbol: str
    title: str = ""
    executive_summary: str = ""
    bull_thesis: str = ""
    bear_thesis: str = ""
    key_metrics: dict[str, Any] = Field(default_factory=dict)
    full_report: dict[str, Any] = Field(default_factory=dict)
    status: str = "pending"
    created_at: str = ""


class AlertResponse(BaseModel):
    """Triggered alert."""
    id: str
    alert_type: str
    symbol: str | None = None
    title: str
    message: str
    severity: str
    is_read: bool = False
    created_at: str = ""
