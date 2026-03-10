"""
FinSight India — NSE (National Stock Exchange) data collector.

Collects:
- Real-time stock quotes
- Index data (Nifty 50, Bank Nifty, etc.)
- Top gainers/losers
- Market status
- Corporate actions
"""

from typing import Any

import httpx

from app.collectors import BaseCollector
from app.core import NSEDataError
from app.core.logging import get_logger

logger = get_logger(__name__)

# NSE requires specific headers and a session cookie
NSE_BASE_URL = "https://www.nseindia.com"
NSE_API_URL = "https://www.nseindia.com/api"


class NSECollector(BaseCollector):
    """
    Collects data from NSE India.

    NSE's API requires:
    1. First hit the main site to get cookies
    2. Use those cookies for API calls
    3. Proper User-Agent header
    """

    def __init__(self) -> None:
        super().__init__(
            base_url=NSE_API_URL,
            rate_limit=2,  # NSE is strict about rate limits
            rate_period=1.0,
            timeout=15.0,
        )
        self._cookies_initialized = False

    @property
    def headers(self) -> dict[str, str]:
        return {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate, br",
            "Referer": "https://www.nseindia.com/",
            "Connection": "keep-alive",
        }

    async def _init_cookies(self) -> None:
        """Get session cookies from NSE homepage."""
        if self._cookies_initialized:
            return
        try:
            client = await self.get_client()
            response = await client.get(
                "https://www.nseindia.com",
                headers=self.headers,
            )
            self._cookies_initialized = True
            logger.info("nse_cookies_initialized")
        except Exception as e:
            logger.warning("nse_cookie_init_failed", error=str(e))

    async def get(self, path: str, params: dict[str, Any] | None = None) -> httpx.Response:
        """Override to ensure cookies are set first."""
        await self._init_cookies()
        return await super().get(path, params=params)

    async def fetch_quote(self, symbol: str) -> dict[str, Any]:
        """Fetch real-time quote for a symbol."""
        try:
            response = await self.get(f"/quote-equity", params={"symbol": symbol})
            data = response.json()

            price_info = data.get("priceInfo", {})
            info = data.get("info", {})

            return {
                "symbol": symbol,
                "name": info.get("companyName", ""),
                "price": price_info.get("lastPrice", 0),
                "change": price_info.get("change", 0),
                "change_pct": price_info.get("pChange", 0),
                "open": price_info.get("open", 0),
                "high": price_info.get("intraDayHighLow", {}).get("max", 0),
                "low": price_info.get("intraDayHighLow", {}).get("min", 0),
                "volume": data.get("securityWiseDP", {}).get("quantityTraded", 0),
                "high_52w": price_info.get("weekHighLow", {}).get("max", 0),
                "low_52w": price_info.get("weekHighLow", {}).get("min", 0),
            }
        except httpx.HTTPStatusError as e:
            raise NSEDataError(
                message=f"NSE API error for {symbol}: HTTP {e.response.status_code}",
                context={"symbol": symbol, "status_code": e.response.status_code},
            )
        except Exception as e:
            raise NSEDataError(
                message=f"Failed to fetch quote for {symbol}: {str(e)}",
                context={"symbol": symbol},
            )

    async def fetch_index(self, index_name: str = "NIFTY 50") -> dict[str, Any]:
        """Fetch index data."""
        try:
            response = await self.get(
                "/equity-stockIndices", params={"index": index_name}
            )
            data = response.json()
            metadata = data.get("metadata", {})

            return {
                "index_name": index_name,
                "value": float(metadata.get("last", 0)),
                "change": float(metadata.get("change", 0)),
                "change_pct": float(metadata.get("pChange", 0)),
                "open": float(metadata.get("open", 0)),
                "high": float(metadata.get("high", 0)),
                "low": float(metadata.get("low", 0)),
                "constituents": [
                    {
                        "symbol": stock.get("symbol", ""),
                        "name": stock.get("meta", {}).get("companyName", ""),
                        "price": stock.get("lastPrice", 0),
                        "change": stock.get("change", 0),
                        "change_pct": stock.get("pChange", 0),
                        "volume": stock.get("totalTradedVolume", 0),
                    }
                    for stock in data.get("data", [])[:50]
                ],
            }
        except httpx.HTTPStatusError as e:
            raise NSEDataError(
                message=f"NSE API error for index {index_name}",
                context={"index": index_name, "status_code": e.response.status_code},
            )
        except Exception as e:
            raise NSEDataError(
                message=f"Failed to fetch index {index_name}: {str(e)}",
                context={"index": index_name},
            )

    async def fetch_market_status(self) -> dict[str, Any]:
        """Fetch market open/close status."""
        try:
            response = await self.get("/marketStatus")
            data = response.json()

            for market in data.get("marketState", []):
                if market.get("market") == "Capital Market - Normal":
                    return {
                        "status": market.get("marketStatus", "Closed").lower(),
                        "message": market.get("tradeDate", ""),
                    }
            return {"status": "closed", "message": ""}
        except Exception as e:
            logger.warning("nse_market_status_failed", error=str(e))
            return {"status": "unknown", "message": str(e)}

    async def fetch_gainers_losers(self, index: str = "NIFTY 50") -> dict[str, Any]:
        """Fetch top gainers and losers."""
        try:
            response = await self.get(
                "/equity-stockIndices", params={"index": index}
            )
            data = response.json()
            stocks = data.get("data", [])

            # Sort by percentage change
            sorted_stocks = sorted(
                [s for s in stocks if s.get("pChange") is not None],
                key=lambda x: x.get("pChange", 0),
                reverse=True,
            )

            def format_stock(s: dict) -> dict:
                return {
                    "symbol": s.get("symbol", ""),
                    "name": s.get("meta", {}).get("companyName", s.get("symbol", "")),
                    "price": s.get("lastPrice", 0),
                    "change": s.get("change", 0),
                    "change_pct": s.get("pChange", 0),
                    "volume": s.get("totalTradedVolume", 0),
                }

            return {
                "gainers": [format_stock(s) for s in sorted_stocks[:10]],
                "losers": [format_stock(s) for s in sorted_stocks[-10:][::-1]],
                "most_active": sorted(
                    [format_stock(s) for s in sorted_stocks],
                    key=lambda x: x.get("volume", 0),
                    reverse=True,
                )[:10],
            }
        except Exception as e:
            raise NSEDataError(
                message=f"Failed to fetch gainers/losers: {str(e)}",
                context={"index": index},
            )

    async def collect(self) -> dict[str, Any]:
        """Full collection cycle."""
        logger.info("nse_collection_started")
        results: dict[str, Any] = {}

        try:
            results["market_status"] = await self.fetch_market_status()
            results["nifty50"] = await self.fetch_index("NIFTY 50")
            results["bank_nifty"] = await self.fetch_index("NIFTY BANK")
            results["movers"] = await self.fetch_gainers_losers()
            logger.info("nse_collection_completed", data_points=len(results))
        except Exception as e:
            logger.error("nse_collection_failed", error=str(e))

        return results
