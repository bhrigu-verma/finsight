"""
FinSight India — BSE (Bombay Stock Exchange) data collector.

Collects:
- Stock quotes from BSE
- Corporate announcements
- Board meetings
- Sensex constituents
"""

from typing import Any

import httpx

from app.collectors import BaseCollector
from app.core import BSEDataError
from app.core.logging import get_logger

logger = get_logger(__name__)

BSE_API_URL = "https://api.bseindia.com/BseIndiaAPI/api"


class BSECollector(BaseCollector):
    """Collects data from BSE India."""

    def __init__(self) -> None:
        super().__init__(
            base_url=BSE_API_URL,
            rate_limit=3,
            rate_period=1.0,
            timeout=15.0,
        )

    @property
    def headers(self) -> dict[str, str]:
        return {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
            "Accept": "application/json",
            "Referer": "https://www.bseindia.com/",
            "Origin": "https://www.bseindia.com",
        }

    async def fetch_quote(self, bse_code: str) -> dict[str, Any]:
        """Fetch BSE quote by scrip code."""
        try:
            response = await self.get(
                "/getScripHeaderData/Equity",
                params={"Ession": "blr", "ScripCode": bse_code},
            )
            data = response.json()
            header = data.get("Header", {})

            return {
                "bse_code": bse_code,
                "name": header.get("FullComp", ""),
                "price": float(header.get("CurrRate", 0) or 0),
                "change": float(header.get("Change", 0) or 0),
                "change_pct": float(header.get("PcChange", 0) or 0),
                "open": float(header.get("Open", 0) or 0),
                "high": float(header.get("High", 0) or 0),
                "low": float(header.get("Low", 0) or 0),
                "volume": int(header.get("TotalVol", 0) or 0),
            }
        except httpx.HTTPStatusError as e:
            raise BSEDataError(
                message=f"BSE API error for {bse_code}",
                context={"bse_code": bse_code, "status_code": e.response.status_code},
            )
        except Exception as e:
            raise BSEDataError(
                message=f"Failed to fetch BSE quote for {bse_code}: {str(e)}",
                context={"bse_code": bse_code},
            )

    async def fetch_announcements(
        self, days: int = 1, category: str = ""
    ) -> list[dict[str, Any]]:
        """Fetch corporate announcements from BSE."""
        try:
            response = await self.get(
                "/AnnGetData",
                params={
                    "strCat": category,
                    "strPrevDate": "",
                    "strScrip": "",
                    "strSearch": "P",
                    "strToDate": "",
                    "strType": "C",
                },
            )
            data = response.json()
            table = data.get("Table", [])

            return [
                {
                    "bse_code": ann.get("SCRIP_CD", ""),
                    "company": ann.get("SLONGNAME", ""),
                    "category": ann.get("CATEGORYNAME", ""),
                    "subject": ann.get("NEWSSUB", ""),
                    "description": ann.get("HEADLINE", ""),
                    "attachment_url": ann.get("ATTACHMENTNAME", ""),
                    "timestamp": ann.get("NEWS_DT", ""),
                }
                for ann in table[:100]
            ]
        except Exception as e:
            raise BSEDataError(
                message=f"Failed to fetch BSE announcements: {str(e)}",
                context={"category": category},
            )

    async def fetch_board_meetings(self) -> list[dict[str, Any]]:
        """Fetch upcoming board meetings."""
        try:
            response = await self.get(
                "/BoardMeetData",
                params={"Type": "0", "scripcode": ""},
            )
            data = response.json()
            meetings = data.get("Table", [])

            return [
                {
                    "bse_code": m.get("SCRIP_CD", ""),
                    "company": m.get("SLONGNAME", ""),
                    "meeting_date": m.get("BOARD_MEETING_DATE", ""),
                    "purpose": m.get("PURPOSE", ""),
                }
                for m in meetings[:50]
            ]
        except Exception as e:
            logger.warning("bse_board_meetings_failed", error=str(e))
            return []

    async def collect(self) -> dict[str, Any]:
        """Full BSE collection cycle."""
        logger.info("bse_collection_started")
        results: dict[str, Any] = {}

        try:
            results["announcements"] = await self.fetch_announcements()
            results["board_meetings"] = await self.fetch_board_meetings()
            logger.info("bse_collection_completed", data_points=len(results))
        except Exception as e:
            logger.error("bse_collection_failed", error=str(e))

        return results
