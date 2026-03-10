"""Tests for data collectors — circuit breaker, rate limiter, NL query parsing."""

import pytest
from unittest.mock import AsyncMock, patch

from app.collectors import BaseCollector, CircuitBreaker, RateLimiter
from app.collectors.fii_dii_collector import _compute_signal
from app.collectors.news_collector import _extract_tag, _clean_html


class TestCircuitBreaker:
    """Test circuit breaker state machine."""

    def test_initial_state_closed(self):
        cb = CircuitBreaker(failure_threshold=3, recovery_timeout=60)
        assert cb.state == "closed"

    def test_record_failure(self):
        cb = CircuitBreaker(failure_threshold=3, recovery_timeout=60)
        cb.record_failure()
        assert cb.failure_count == 1
        assert cb.state == "closed"

    def test_trips_after_threshold(self):
        cb = CircuitBreaker(failure_threshold=3, recovery_timeout=60)
        cb.record_failure()
        cb.record_failure()
        cb.record_failure()
        assert cb.state == "open"

    def test_record_success_resets(self):
        cb = CircuitBreaker(failure_threshold=3, recovery_timeout=60)
        cb.record_failure()
        cb.record_failure()
        cb.record_success()
        assert cb.failure_count == 0
        assert cb.state == "closed"


class TestFIIDIISignal:
    """Test FII/DII signal computation."""

    def test_strong_bullish(self):
        assert _compute_signal({"net_value": 1000}, {"net_value": 500}) == "strong_bullish"

    def test_cautious_bullish(self):
        assert _compute_signal({"net_value": 1000}, {"net_value": -200}) == "cautious_bullish"

    def test_cautious_bearish(self):
        assert _compute_signal({"net_value": -500}, {"net_value": 800}) == "cautious_bearish"

    def test_strong_bearish(self):
        assert _compute_signal({"net_value": -1000}, {"net_value": -500}) == "strong_bearish"


class TestNewsHelpers:
    """Test RSS parsing helpers."""

    def test_extract_tag(self):
        xml = "<item><title>Test Title</title><link>http://example.com</link></item>"
        assert _extract_tag(xml, "title") == "Test Title"
        assert _extract_tag(xml, "link") == "http://example.com"

    def test_extract_tag_cdata(self):
        xml = "<title><![CDATA[CDATA Title]]></title>"
        assert _extract_tag(xml, "title") == "CDATA Title"

    def test_extract_tag_missing(self):
        xml = "<item><title>Test</title></item>"
        assert _extract_tag(xml, "description") is None

    def test_clean_html(self):
        assert _clean_html("<p>Hello <b>World</b></p>") == "Hello World"
        assert _clean_html("A &amp; B") == "A & B"
        assert _clean_html("&lt;tag&gt;") == "<tag>"
