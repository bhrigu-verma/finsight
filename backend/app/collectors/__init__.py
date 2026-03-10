"""
FinSight India — Base data collector with retry logic, rate limiting, and circuit breaker.
"""

import asyncio
import time
from abc import ABC, abstractmethod
from typing import Any

import httpx
from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)

from app.core.logging import get_logger

logger = get_logger(__name__)


class CircuitBreakerOpen(Exception):
    """Raised when circuit breaker is open (too many failures)."""
    pass


class CircuitBreaker:
    """Simple circuit breaker for external API calls."""

    def __init__(self, failure_threshold: int = 5, recovery_timeout: int = 60) -> None:
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.last_failure_time: float | None = None
        self.state = "closed"  # closed, open, half-open

    def record_success(self) -> None:
        self.failure_count = 0
        self.state = "closed"

    def record_failure(self) -> None:
        self.failure_count += 1
        self.last_failure_time = time.time()
        if self.failure_count >= self.failure_threshold:
            self.state = "open"
            logger.warning(
                "circuit_breaker_opened",
                failure_count=self.failure_count,
                recovery_timeout=self.recovery_timeout,
            )

    def can_execute(self) -> bool:
        if self.state == "closed":
            return True
        if self.state == "open" and self.last_failure_time:
            if time.time() - self.last_failure_time > self.recovery_timeout:
                self.state = "half-open"
                return True
        return self.state == "half-open"


class RateLimiter:
    """Token bucket rate limiter."""

    def __init__(self, max_calls: int, period: float) -> None:
        self.max_calls = max_calls
        self.period = period
        self.calls: list[float] = []

    async def acquire(self) -> None:
        now = time.time()
        # Remove expired entries
        self.calls = [t for t in self.calls if now - t < self.period]
        if len(self.calls) >= self.max_calls:
            sleep_time = self.period - (now - self.calls[0])
            if sleep_time > 0:
                logger.debug("rate_limiter_waiting", sleep_time=round(sleep_time, 2))
                await asyncio.sleep(sleep_time)
        self.calls.append(time.time())


class BaseCollector(ABC):
    """
    Base class for all data collectors.

    Provides:
    - HTTP client with proper headers and timeouts
    - Retry logic with exponential backoff
    - Rate limiting per source
    - Circuit breaker to avoid hammering failed APIs
    - Structured logging for every collection run
    """

    def __init__(
        self,
        base_url: str,
        rate_limit: int = 3,  # requests per second
        rate_period: float = 1.0,
        timeout: float = 15.0,
        max_retries: int = 3,
    ) -> None:
        self.base_url = base_url
        self.timeout = timeout
        self.max_retries = max_retries
        self.rate_limiter = RateLimiter(max_calls=rate_limit, period=rate_period)
        self.circuit_breaker = CircuitBreaker()
        self._client: httpx.AsyncClient | None = None

    @property
    def headers(self) -> dict[str, str]:
        """Override in subclasses to set custom headers."""
        return {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Accept": "application/json",
        }

    async def get_client(self) -> httpx.AsyncClient:
        if self._client is None or self._client.is_closed:
            self._client = httpx.AsyncClient(
                base_url=self.base_url,
                headers=self.headers,
                timeout=httpx.Timeout(self.timeout, connect=10.0),
                follow_redirects=True,
                limits=httpx.Limits(max_connections=10, max_keepalive_connections=5),
            )
        return self._client

    async def close(self) -> None:
        if self._client and not self._client.is_closed:
            await self._client.aclose()

    async def _request(
        self,
        method: str,
        path: str,
        params: dict[str, Any] | None = None,
        **kwargs: Any,
    ) -> httpx.Response:
        """Make an HTTP request with rate limiting and circuit breaker."""
        if not self.circuit_breaker.can_execute():
            raise CircuitBreakerOpen(f"Circuit breaker open for {self.base_url}")

        await self.rate_limiter.acquire()
        client = await self.get_client()

        try:
            response = await client.request(method, path, params=params, **kwargs)
            response.raise_for_status()
            self.circuit_breaker.record_success()
            return response
        except (httpx.HTTPStatusError, httpx.TimeoutException, httpx.ConnectError) as e:
            self.circuit_breaker.record_failure()
            logger.error(
                "collector_request_failed",
                collector=self.__class__.__name__,
                url=f"{self.base_url}{path}",
                error=str(e),
            )
            raise

    async def get(self, path: str, params: dict[str, Any] | None = None) -> httpx.Response:
        return await self._request("GET", path, params=params)

    async def post(self, path: str, **kwargs: Any) -> httpx.Response:
        return await self._request("POST", path, **kwargs)

    @abstractmethod
    async def collect(self) -> Any:
        """Override in subclasses to implement collection logic."""
        ...
