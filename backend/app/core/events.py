"""
FinSight India — Application lifecycle events.

Handles startup and shutdown: database connections, Redis, model loading, etc.
"""

from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI

from app.core.logging import get_logger, setup_logging
from app.config import get_settings
from app.db.session import engine, async_session_factory
from app.db.redis_client import get_redis_pool, close_redis_pool

logger = get_logger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan manager — runs on startup and shutdown."""

    # --- STARTUP ---
    setup_logging(settings.log_level)
    logger.info(
        "finsight_starting",
        app_name=settings.app_name,
        env=settings.app_env,
        ai_mode=settings.ai_mode,
    )

    # Initialize Redis pool
    try:
        redis = await get_redis_pool()
        await redis.ping()
        logger.info("redis_connected")
    except Exception as e:
        logger.error("redis_connection_failed", error=str(e))

    # Verify database connection
    try:
        async with engine.begin() as conn:
            await conn.execute(__import__("sqlalchemy").text("SELECT 1"))
        logger.info("database_connected")
    except Exception as e:
        logger.error("database_connection_failed", error=str(e))

    logger.info("finsight_started", env=settings.app_env)

    yield  # Application runs here

    # --- SHUTDOWN ---
    logger.info("finsight_shutting_down")

    await close_redis_pool()
    await engine.dispose()

    logger.info("finsight_stopped")
