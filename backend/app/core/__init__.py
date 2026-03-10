"""
FinSight India — Structured Exception Hierarchy.

Every exception carries:
- message: Human-readable error description
- code: Machine-readable error code for frontend mapping
- context: Dict of debugging information (never exposed to user in prod)

Usage:
    raise NSEDataError(
        message="NSE API timeout for RELIANCE",
        code="NSE_TIMEOUT",
        context={"symbol": "RELIANCE", "timeout": 10.0},
    )
"""

from typing import Any


class FinSightError(Exception):
    """Base exception for all FinSight errors."""

    def __init__(
        self,
        message: str,
        code: str = "INTERNAL_ERROR",
        context: dict[str, Any] | None = None,
        status_code: int = 500,
    ) -> None:
        self.message = message
        self.code = code
        self.context = context or {}
        self.status_code = status_code
        super().__init__(message)

    def to_dict(self) -> dict[str, Any]:
        return {
            "error": {
                "code": self.code,
                "message": self.message,
            }
        }


# --- Data Collection Errors ---


class DataCollectionError(FinSightError):
    """Raised when external data source fails."""

    def __init__(
        self,
        message: str,
        code: str = "DATA_COLLECTION_ERROR",
        context: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message=message, code=code, context=context, status_code=502)


class NSEDataError(DataCollectionError):
    """NSE India API errors."""

    def __init__(self, message: str, context: dict[str, Any] | None = None) -> None:
        super().__init__(message=message, code="NSE_ERROR", context=context)


class BSEDataError(DataCollectionError):
    """BSE India API errors."""

    def __init__(self, message: str, context: dict[str, Any] | None = None) -> None:
        super().__init__(message=message, code="BSE_ERROR", context=context)


class NewsCollectionError(DataCollectionError):
    """News API errors."""

    def __init__(self, message: str, context: dict[str, Any] | None = None) -> None:
        super().__init__(message=message, code="NEWS_ERROR", context=context)


# --- Analysis Errors ---


class AnalysisError(FinSightError):
    """Raised when AI analysis fails."""

    def __init__(
        self,
        message: str,
        code: str = "ANALYSIS_ERROR",
        context: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message=message, code=code, context=context, status_code=500)


class SentimentError(AnalysisError):
    """Sentiment analysis failure."""

    def __init__(self, message: str, context: dict[str, Any] | None = None) -> None:
        super().__init__(message=message, code="SENTIMENT_ERROR", context=context)


class RAGError(AnalysisError):
    """RAG pipeline failure."""

    def __init__(self, message: str, context: dict[str, Any] | None = None) -> None:
        super().__init__(message=message, code="RAG_ERROR", context=context)


class LLMError(AnalysisError):
    """LLM inference failure."""

    def __init__(self, message: str, context: dict[str, Any] | None = None) -> None:
        super().__init__(message=message, code="LLM_ERROR", context=context)


# --- Auth Errors ---


class AuthenticationError(FinSightError):
    """Invalid credentials or token."""

    def __init__(
        self, message: str = "Invalid authentication credentials"
    ) -> None:
        super().__init__(message=message, code="AUTH_ERROR", status_code=401)


class AuthorizationError(FinSightError):
    """Insufficient permissions."""

    def __init__(self, message: str = "Insufficient permissions") -> None:
        super().__init__(message=message, code="FORBIDDEN", status_code=403)


# --- Business Logic Errors ---


class NotFoundError(FinSightError):
    """Resource not found."""

    def __init__(self, resource: str, identifier: str) -> None:
        super().__init__(
            message=f"{resource} not found: {identifier}",
            code="NOT_FOUND",
            context={"resource": resource, "identifier": identifier},
            status_code=404,
        )


class RateLimitError(FinSightError):
    """Rate limit exceeded."""

    def __init__(self, message: str = "Rate limit exceeded. Please try again later.") -> None:
        super().__init__(message=message, code="RATE_LIMITED", status_code=429)


class ValidationError(FinSightError):
    """Input validation error."""

    def __init__(self, message: str, context: dict[str, Any] | None = None) -> None:
        super().__init__(
            message=message, code="VALIDATION_ERROR", context=context, status_code=422
        )


class SubscriptionRequiredError(FinSightError):
    """Feature requires paid subscription."""

    def __init__(self, feature: str, required_tier: str = "pro") -> None:
        super().__init__(
            message=f"'{feature}' requires a {required_tier} subscription",
            code="SUBSCRIPTION_REQUIRED",
            context={"feature": feature, "required_tier": required_tier},
            status_code=402,
        )
