"""
FinSight India — Data collection tasks.

Celery tasks for periodic data collection from NSE, BSE, news feeds.
These run on the 'collection' queue.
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
    name="app.tasks.collection.collect_market_data",
    bind=True,
    max_retries=3,
    default_retry_delay=30,
)
def collect_market_data(self) -> dict[str, Any]:
    """Collect market data from NSE — indices, movers."""
    logger.info("task_started", task="collect_market_data")

    async def _collect():
        from app.collectors.nse_collector import NSECollector

        collector = NSECollector()
        try:
            data = await collector.collect()
            # In production, store in DB + update Redis cache
            logger.info(
                "task_completed",
                task="collect_market_data",
                data_points=len(data),
            )
            return {"status": "success", "data_points": len(data)}
        except Exception as e:
            logger.error("task_failed", task="collect_market_data", error=str(e))
            raise self.retry(exc=e)
        finally:
            await collector.close()

    return _run_async(_collect())


@celery_app.task(
    name="app.tasks.collection.collect_fii_dii",
    bind=True,
    max_retries=3,
    default_retry_delay=60,
)
def collect_fii_dii(self) -> dict[str, Any]:
    """Collect FII/DII activity data."""
    logger.info("task_started", task="collect_fii_dii")

    async def _collect():
        from app.collectors.fii_dii_collector import FIIDIICollector

        collector = FIIDIICollector()
        try:
            data = await collector.collect()
            logger.info(
                "task_completed",
                task="collect_fii_dii",
                fii_net=data.get("fii", {}).get("net_value"),
            )
            return {"status": "success", "signal": data.get("signal")}
        except Exception as e:
            logger.error("task_failed", task="collect_fii_dii", error=str(e))
            raise self.retry(exc=e)
        finally:
            await collector.close()

    return _run_async(_collect())


@celery_app.task(
    name="app.tasks.collection.collect_news",
    bind=True,
    max_retries=2,
    default_retry_delay=60,
)
def collect_news(self) -> dict[str, Any]:
    """Collect news from Indian financial RSS feeds."""
    logger.info("task_started", task="collect_news")

    async def _collect():
        from app.collectors.news_collector import NewsCollector

        collector = NewsCollector()
        try:
            data = await collector.collect()
            total = data.get("total", 0)
            logger.info("task_completed", task="collect_news", articles=total)
            return {"status": "success", "articles": total}
        except Exception as e:
            logger.error("task_failed", task="collect_news", error=str(e))
            raise self.retry(exc=e)
        finally:
            await collector.close()

    return _run_async(_collect())


@celery_app.task(
    name="app.tasks.collection.collect_bse_announcements",
    bind=True,
    max_retries=2,
    default_retry_delay=60,
)
def collect_bse_announcements(self) -> dict[str, Any]:
    """Collect corporate announcements from BSE."""
    logger.info("task_started", task="collect_bse_announcements")

    async def _collect():
        from app.collectors.bse_collector import BSECollector

        collector = BSECollector()
        try:
            data = await collector.collect()
            announcements = len(data.get("announcements", []))
            logger.info(
                "task_completed",
                task="collect_bse_announcements",
                announcements=announcements,
            )
            return {"status": "success", "announcements": announcements}
        except Exception as e:
            logger.error("task_failed", task="collect_bse_announcements", error=str(e))
            raise self.retry(exc=e)
        finally:
            await collector.close()

    return _run_async(_collect())


@celery_app.task(name="app.tasks.collection.refresh_company_fundamentals")
def refresh_company_fundamentals() -> dict[str, Any]:
    """Refresh company fundamental data — runs daily after market close."""
    logger.info("task_started", task="refresh_company_fundamentals")
    # TODO: Implement full fundamental data refresh
    return {"status": "success", "message": "placeholder"}


@celery_app.task(name="app.tasks.collection.update_shareholding_patterns")
def update_shareholding_patterns() -> dict[str, Any]:
    """Update shareholding patterns — runs weekly."""
    logger.info("task_started", task="update_shareholding_patterns")
    # TODO: Implement shareholding pattern updates from BSE/NSE
    return {"status": "success", "message": "placeholder"}
