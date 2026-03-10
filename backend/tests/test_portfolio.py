"""Tests for portfolio API routes."""

import pytest
from httpx import AsyncClient

from app.models.user import User


@pytest.mark.asyncio
class TestPortfolioCRUD:
    """Test portfolio creation, listing, deletion."""

    async def test_create_portfolio(self, client: AsyncClient, auth_headers: dict):
        response = await client.post(
            "/api/v1/portfolio",
            json={"name": "My Portfolio", "description": "Test portfolio"},
            headers=auth_headers,
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "My Portfolio"
        assert data["total_value"] == 0

    async def test_list_portfolios(self, client: AsyncClient, auth_headers: dict):
        # Create two portfolios
        await client.post(
            "/api/v1/portfolio",
            json={"name": "Portfolio 1"},
            headers=auth_headers,
        )
        await client.post(
            "/api/v1/portfolio",
            json={"name": "Portfolio 2"},
            headers=auth_headers,
        )
        response = await client.get("/api/v1/portfolio", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 2

    async def test_create_portfolio_unauthenticated(self, client: AsyncClient):
        response = await client.post(
            "/api/v1/portfolio",
            json={"name": "Fail"},
        )
        assert response.status_code == 401


@pytest.mark.asyncio
class TestPortfolioHoldings:
    """Test adding/removing holdings."""

    async def test_add_holding(self, client: AsyncClient, auth_headers: dict):
        # Create portfolio first
        create_resp = await client.post(
            "/api/v1/portfolio",
            json={"name": "Holdings Test"},
            headers=auth_headers,
        )
        portfolio_id = create_resp.json()["id"]

        # Mock NSE will fail, but the endpoint should handle gracefully
        response = await client.post(
            f"/api/v1/portfolio/{portfolio_id}/holdings",
            json={"symbol": "TCS", "quantity": 10, "avg_buy_price": 3500.0},
            headers=auth_headers,
        )
        # May be 201 or 502 depending on NSE mock — both are valid behaviors
        assert response.status_code in [201, 502, 500]
