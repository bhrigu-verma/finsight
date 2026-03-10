"""Tests for market API routes."""

import pytest
from unittest.mock import AsyncMock, patch
from httpx import AsyncClient


@pytest.mark.asyncio
class TestHealthEndpoints:
    """Test health check endpoints."""

    async def test_root(self, client: AsyncClient):
        response = await client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["service"] == "FinSight India API"

    async def test_health(self, client: AsyncClient):
        response = await client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"


@pytest.mark.asyncio
class TestMarketOverview:
    """Test market overview endpoint."""

    @patch("app.services.market_service.NSECollector")
    @patch("app.services.market_service.FIIDIICollector")
    async def test_market_overview_success(
        self, mock_fii_cls, mock_nse_cls, client: AsyncClient
    ):
        # Setup mocks
        mock_nse = AsyncMock()
        mock_nse.fetch_index.return_value = {
            "value": 22500.0, "change": 150.0, "change_pct": 0.67
        }
        mock_nse.fetch_market_status.return_value = {"status": "open", "message": ""}
        mock_nse.fetch_gainers_losers.return_value = {
            "gainers": [
                {"symbol": "TCS", "name": "TCS Ltd", "price": 3800, "change": 50, "change_pct": 1.3, "volume": 1000000}
            ],
            "losers": [
                {"symbol": "INFY", "name": "Infosys", "price": 1500, "change": -20, "change_pct": -1.3, "volume": 800000}
            ],
            "most_active": [
                {"symbol": "RELIANCE", "name": "Reliance", "price": 2500, "change": 10, "change_pct": 0.4, "volume": 5000000}
            ],
        }
        mock_nse_cls.return_value = mock_nse

        mock_fii = AsyncMock()
        mock_fii.fetch_fii_dii_activity.return_value = {
            "fii": {"buy_value": 5000, "sell_value": 4000, "net_value": 1000, "date": "2026-02-28"},
            "dii": {"buy_value": 3000, "sell_value": 3500, "net_value": -500, "date": "2026-02-28"},
            "signal": "cautious_bullish",
        }
        mock_fii_cls.return_value = mock_fii

        response = await client.get("/api/v1/market/overview")
        assert response.status_code == 200
        data = response.json()
        assert "indices" in data
        assert "fii_dii" in data
        assert "top_gainers" in data


@pytest.mark.asyncio
class TestStockQuote:
    """Test stock quote endpoint."""

    @patch("app.services.market_service.NSECollector")
    async def test_quote_success(self, mock_nse_cls, client: AsyncClient):
        mock_nse = AsyncMock()
        mock_nse.fetch_quote.return_value = {
            "symbol": "TCS",
            "name": "TCS Ltd",
            "price": 3800.0,
            "change": 50.0,
            "change_pct": 1.33,
            "open": 3760.0,
            "high": 3820.0,
            "low": 3745.0,
            "volume": 1500000,
            "high_52w": 4200.0,
            "low_52w": 3100.0,
        }
        mock_nse_cls.return_value = mock_nse

        response = await client.get("/api/v1/market/quote/TCS")
        assert response.status_code == 200
        data = response.json()
        assert data["symbol"] == "TCS"
        assert data["price"] == 3800.0
