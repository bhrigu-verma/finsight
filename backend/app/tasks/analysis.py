"""
FinSight India — Analysis tasks.

Celery tasks for:
- Sentiment analysis pipeline
- Red flag scanning
- Report generation
"""

import asyncio
from typing import Any

from app.celery_app import celery_app
from app.core.logging import get_logger

logger = get_logger(__name__)


def _run_async(coro):
    """Run an async function in a sync Celery task."""
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()


@celery_app.task(
    name="app.tasks.analysis.run_sentiment_pipeline",
    bind=True,
    max_retries=2,
    default_retry_delay=120,
)
def run_sentiment_pipeline(self) -> dict[str, Any]:
    """
    Run sentiment analysis on recent news articles.

    Steps:
    1. Fetch unprocessed news articles
    2. Run FinBERT inference (or basic sentiment)
    3. Aggregate per-company sentiment scores
    4. Store in SentimentRecord
    """
    logger.info("task_started", task="run_sentiment_pipeline")

    # TODO: Implement full FinBERT pipeline
    # For now, this is a placeholder that will be connected to the AI layer
    logger.info("task_completed", task="run_sentiment_pipeline", mode="placeholder")
    return {"status": "success", "mode": "placeholder", "processed": 0}


@celery_app.task(
    name="app.tasks.analysis.scan_red_flags",
    bind=True,
    max_retries=1,
)
def scan_red_flags(self) -> dict[str, Any]:
    """
    Scan all companies for red flags.

    Red flag categories:
    - Promoter pledge > 20%
    - Declining promoter holding (3+ quarters)
    - Auditor change
    - Qualified audit opinion
    - Rising debt-to-equity
    - Declining revenue (3+ quarters)
    - Related party transactions spike
    - Sudden drop in cash flow from operations
    """
    logger.info("task_started", task="scan_red_flags")

    # TODO: Implement comprehensive red flag scanning
    logger.info("task_completed", task="scan_red_flags", mode="placeholder")
    return {"status": "success", "mode": "placeholder", "flags_detected": 0}


@celery_app.task(
    name="app.tasks.analysis.generate_report",
    bind=True,
    max_retries=2,
    default_retry_delay=60,
    time_limit=180,
)
def generate_report(self, symbol: str, user_id: str | None = None) -> dict[str, Any]:
    """
    Generate an AI research report for a company.

    This is the async version triggered by the API.
    The synchronous fallback in the service returns a template.
    """
    logger.info("task_started", task="generate_report", symbol=symbol)

    async def _generate():
        from app.db import async_session_factory
        from app.services.research_service import ResearchService
        from uuid import UUID

        async with async_session_factory() as session:
            service = ResearchService(session)
            uid = UUID(user_id) if user_id else None
            report = await service.generate_report(symbol, uid)
            await session.commit()
            return {"status": "success", "report_id": report.id, "symbol": symbol}

    try:
        return _run_async(_generate())
    except Exception as e:
        logger.error("task_failed", task="generate_report", error=str(e))
        raise self.retry(exc=e)


@celery_app.task(
    name="app.tasks.analysis.check_alerts",
)
def check_alerts() -> dict[str, Any]:
    """Check and trigger user-defined alerts."""
    logger.info("task_started", task="check_alerts")
    # TODO: Implement alert checking
    return {"status": "success", "alerts_triggered": 0}
