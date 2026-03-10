"""
FinSight India — Global error handling middleware.

Catches all custom exceptions and converts them to proper HTTP responses
with structured JSON error bodies.
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core import (
    FinSightError,
    AuthenticationError,
    AuthorizationError,
    NotFoundError,
    RateLimitError,
    ValidationError,
    SubscriptionRequiredError,
    DataCollectionError,
    AnalysisError,
)
from app.core.logging import get_logger

logger = get_logger(__name__)


def register_error_handlers(app: FastAPI) -> None:
    """Register all custom exception handlers on the FastAPI app."""

    @app.exception_handler(AuthenticationError)
    async def auth_error_handler(request: Request, exc: AuthenticationError):
        return JSONResponse(
            status_code=401,
            content={
                "error": "authentication_error",
                "message": exc.message,
                "code": exc.code,
            },
        )

    @app.exception_handler(AuthorizationError)
    async def authz_error_handler(request: Request, exc: AuthorizationError):
        return JSONResponse(
            status_code=403,
            content={
                "error": "authorization_error",
                "message": exc.message,
                "code": exc.code,
            },
        )

    @app.exception_handler(NotFoundError)
    async def not_found_handler(request: Request, exc: NotFoundError):
        return JSONResponse(
            status_code=404,
            content={
                "error": "not_found",
                "message": exc.message,
                "code": exc.code,
            },
        )

    @app.exception_handler(ValidationError)
    async def validation_handler(request: Request, exc: ValidationError):
        return JSONResponse(
            status_code=422,
            content={
                "error": "validation_error",
                "message": exc.message,
                "code": exc.code,
                "context": exc.context,
            },
        )

    @app.exception_handler(RateLimitError)
    async def rate_limit_handler(request: Request, exc: RateLimitError):
        return JSONResponse(
            status_code=429,
            content={
                "error": "rate_limit_exceeded",
                "message": exc.message,
                "code": exc.code,
            },
            headers={"Retry-After": "60"},
        )

    @app.exception_handler(SubscriptionRequiredError)
    async def subscription_handler(request: Request, exc: SubscriptionRequiredError):
        return JSONResponse(
            status_code=403,
            content={
                "error": "subscription_required",
                "message": exc.message,
                "code": exc.code,
                "context": exc.context,
            },
        )

    @app.exception_handler(DataCollectionError)
    async def data_collection_handler(request: Request, exc: DataCollectionError):
        logger.error(
            "data_collection_error",
            error=exc.message,
            code=exc.code,
            context=exc.context,
        )
        return JSONResponse(
            status_code=502,
            content={
                "error": "data_collection_error",
                "message": "Failed to fetch data from upstream source",
                "code": exc.code,
            },
        )

    @app.exception_handler(AnalysisError)
    async def analysis_handler(request: Request, exc: AnalysisError):
        logger.error(
            "analysis_error",
            error=exc.message,
            code=exc.code,
        )
        return JSONResponse(
            status_code=500,
            content={
                "error": "analysis_error",
                "message": "An error occurred during analysis",
                "code": exc.code,
            },
        )

    @app.exception_handler(FinSightError)
    async def finsight_error_handler(request: Request, exc: FinSightError):
        logger.error(
            "finsight_error",
            error=exc.message,
            code=exc.code,
            status_code=exc.status_code,
        )
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": "server_error",
                "message": exc.message,
                "code": exc.code,
            },
        )

    @app.exception_handler(Exception)
    async def unhandled_error_handler(request: Request, exc: Exception):
        logger.exception("unhandled_exception", error=str(exc))
        return JSONResponse(
            status_code=500,
            content={
                "error": "internal_server_error",
                "message": "An unexpected error occurred",
            },
        )
