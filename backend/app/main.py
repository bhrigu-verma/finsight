"""
FinSight India — FastAPI application factory.

Production-grade FastAPI app with:
- CORS middleware
- Structured error handling
- Health checks
- API v1 router
- OpenAPI documentation
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse

from app.config import settings
from app.core.events import lifespan
from app.middleware.error_handler import register_error_handlers
from app.api import api_router
from app.core.logging import get_logger

logger = get_logger(__name__)


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="FinSight India",
        description=(
            "AI-powered Indian financial research platform. "
            "Real-time NSE/BSE data, AI research reports, stock screening, "
            "portfolio tracking, and sentiment analysis for Indian markets."
        ),
        version="1.0.0",
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    # --- Middleware ---

    # CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Gzip compression
    app.add_middleware(GZipMiddleware, minimum_size=1000)

    # --- Error handlers ---
    register_error_handlers(app)

    # --- Routes ---
    app.include_router(api_router)

    # --- Health check endpoints ---

    @app.get("/health", tags=["Health"])
    async def health_check():
        """Basic health check."""
        return {"status": "healthy", "service": "finsight-api", "version": "1.0.0"}

    @app.get("/health/ready", tags=["Health"])
    async def readiness_check():
        """
        Readiness check — verifies database and Redis connectivity.
        Used by Docker/K8s health checks.
        """
        checks: dict = {"api": "ok"}

        # Check DB
        try:
            from app.db.session import async_engine
            from sqlalchemy import text

            async with async_engine.connect() as conn:
                await conn.execute(text("SELECT 1"))
            checks["database"] = "ok"
        except Exception as e:
            checks["database"] = f"error: {str(e)}"

        # Check Redis
        try:
            from app.db.redis_client import get_redis_pool

            pool = get_redis_pool()
            if pool:
                import redis.asyncio as aioredis

                r = aioredis.Redis(connection_pool=pool)
                await r.ping()
                checks["redis"] = "ok"
            else:
                checks["redis"] = "not_configured"
        except Exception as e:
            checks["redis"] = f"error: {str(e)}"

        is_healthy = all(v == "ok" for v in checks.values() if v != "not_configured")
        status_code = 200 if is_healthy else 503

        return JSONResponse(
            status_code=status_code,
            content={"status": "ready" if is_healthy else "not_ready", "checks": checks},
        )

    @app.get("/", tags=["Root"])
    async def root():
        """API root — redirect to docs."""
        return {
            "service": "FinSight India API",
            "version": "1.0.0",
            "docs": "/docs",
            "health": "/health",
        }

    logger.info(
        "app_created",
        environment=settings.app_env,
        debug=settings.debug,
    )
    return app


# Create app instance
app = create_app()
