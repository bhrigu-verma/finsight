"""
FinSight India — FII/DII (Foreign & Domestic Institutional Investor) activity collector.

Collects daily FII/DII buy/sell/net data from NSE.
This is a key India-specific signal for market direction.
"""

from typing import Any
from datetime import datetime, timezone

import httpx

from app.collectors import BaseCollector
from app.core import NSEDataError
from app.core.logging import get_logger

logger = get_logger(__name__)


class FIIDIICollector(BaseCollector):
    """Collects FII/DII activity data from NSE."""

    def __init__(self) -> None:
        super().__init__(
            base_url="https://www.nseindia.com/api",
            rate_limit=2,
            rate_period=1.0,
            timeout=15.0,
        )
        self._cookies_initialized = False

    @property
    def headers(self) -> dict[str, str]:
        return {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Accept": "application/json",
            "Referer": "https://www.nseindia.com/",
        }

    async def _init_cookies(self) -> None:
        """NSE requires session cookies."""
        if self._cookies_initialized:
            return
        try:
            client = await self.get_client()
            await client.get("https://www.nseindia.com", headers=self.headers)
            self._cookies_initialized = True
        except Exception as e:
            logger.warning("fiidii_cookie_init_failed", error=str(e))

    async def get(self, path: str, params: dict[str, Any] | None = None) -> httpx.Response:
        await self._init_cookies()
        return await super().get(path, params=params)

    async def fetch_fii_dii_activity(self) -> dict[str, Any]:
        """
        Fetch today's FII/DII activity.

        Returns buy/sell/net values in ₹ Crores for both FII and DII.
        """
        try:
            response = await self.get("/fiidiiActivity/WEB")
            data = response.json()

            fii_data: dict[str, Any] = {}
            dii_data: dict[str, Any] = {}

            for entry in data:
                category = entry.get("category", "").upper()
                if "FII" in category or "FPI" in category:
                    fii_data = {
                        "buy_value": float(entry.get("buyValue", 0) or 0),
                        "sell_value": float(entry.get("sellValue", 0) or 0),
                        "net_value": float(entry.get("netValue", 0) or 0),
                        "date": entry.get("date", ""),
                    }
                elif "DII" in category:
                    dii_data = {
                        "buy_value": float(entry.get("buyValue", 0) or 0),
                        "sell_value": float(entry.get("sellValue", 0) or 0),
                        "net_value": float(entry.get("netValue", 0) or 0),
                        "date": entry.get("date", ""),
                    }

            return {
                "fii": fii_data,
                "dii": dii_data,
                "total_net": (
                    fii_data.get("net_value", 0) + dii_data.get("net_value", 0)
                ),
                "signal": _compute_signal(fii_data, dii_data),
                "collected_at": datetime.now(timezone.utc).isoformat(),
            }
        except httpx.HTTPStatusError as e:
            raise NSEDataError(
                message=f"NSE FII/DII API error: HTTP {e.response.status_code}",
                context={"status_code": e.response.status_code},
            )
        except Exception as e:
            raise NSEDataError(
                message=f"Failed to fetch FII/DII activity: {str(e)}",
            )

    async def collect(self) -> dict[str, Any]:
        """Full FII/DII collection cycle."""
        logger.info("fiidii_collection_started")
        result = await self.fetch_fii_dii_activity()
        logger.info(
            "fiidii_collection_completed",
            fii_net=result.get("fii", {}).get("net_value", 0),
            dii_net=result.get("dii", {}).get("net_value", 0),
            signal=result.get("signal"),
        )
        return result


def _compute_signal(fii: dict[str, Any], dii: dict[str, Any]) -> str:
    """
    Compute market signal based on FII/DII activity.

    - Both buying => Strong Bullish
    - FII buying, DII selling => Cautiously Bullish
    - FII selling, DII buying => Cautiously Bearish (typical)
    - Both selling => Strong Bearish
    """
    fii_net = fii.get("net_value", 0)
    dii_net = dii.get("net_value", 0)

    if fii_net > 0 and dii_net > 0:
        return "strong_bullish"
    elif fii_net > 0 and dii_net <= 0:
        return "cautious_bullish"
    elif fii_net <= 0 and dii_net > 0:
        return "cautious_bearish"
    else:
        return "strong_bearish"
