"""IPO Tracker API routes."""

from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter(prefix="/ipo", tags=["ipo"])


_ipos = [
    {
        "name": "Nexus Select Trust REIT",
        "symbol": "NEXUSSELET",
        "status": "listed",
        "price_range": "₹95 - ₹100",
        "lot_size": 150,
        "issue_size": "₹3,200 Cr",
        "open_date": "2024-01-15",
        "close_date": "2024-01-18",
        "listing_date": "2024-01-22",
        "listing_price": 118,
        "listing_gain_pct": 18.0,
        "gmp": None,
        "subscription": {"retail": 4.2, "nii": 8.5, "qib": 12.8},
    },
    {
        "name": "Tata Technologies",
        "symbol": "TATATECH",
        "status": "listed",
        "price_range": "₹475 - ₹500",
        "lot_size": 30,
        "issue_size": "₹3,042 Cr",
        "open_date": "2024-01-08",
        "close_date": "2024-01-10",
        "listing_date": "2024-01-15",
        "listing_price": 1200,
        "listing_gain_pct": 140.0,
        "gmp": None,
        "subscription": {"retail": 15.6, "nii": 42.3, "qib": 58.7},
    },
    {
        "name": "Awfis Space Solutions",
        "symbol": "AWFIS",
        "status": "live",
        "price_range": "₹383 - ₹403",
        "lot_size": 37,
        "issue_size": "₹598 Cr",
        "open_date": "2024-02-12",
        "close_date": "2024-02-14",
        "listing_date": None,
        "listing_price": None,
        "listing_gain_pct": None,
        "gmp": 85,
        "subscription": {"retail": 2.1, "nii": 5.4, "qib": 0.0},
    },
    {
        "name": "Ola Electric",
        "symbol": "OLAELEC",
        "status": "upcoming",
        "price_range": "₹72 - ₹76",
        "lot_size": 195,
        "issue_size": "₹6,145 Cr",
        "open_date": "2024-02-20",
        "close_date": "2024-02-22",
        "listing_date": None,
        "listing_price": None,
        "listing_gain_pct": None,
        "gmp": 22,
        "subscription": None,
    },
    {
        "name": "Bajaj Housing Finance",
        "symbol": "BAJAJHFL",
        "status": "upcoming",
        "price_range": "₹65 - ₹70",
        "lot_size": 214,
        "issue_size": "₹6,560 Cr",
        "open_date": "2024-02-25",
        "close_date": "2024-02-27",
        "listing_date": None,
        "listing_price": None,
        "listing_gain_pct": None,
        "gmp": 45,
        "subscription": None,
    },
]


@router.get("/")
async def get_ipos(
    status: Optional[str] = Query(None, description="Filter by status: live, upcoming, listed"),
    search: Optional[str] = Query(None),
):
    """Get IPO listings with optional filters."""
    result = _ipos
    if status:
        result = [ipo for ipo in result if ipo["status"] == status]
    if search:
        q = search.lower()
        result = [ipo for ipo in result if q in ipo["name"].lower() or q in ipo.get("symbol", "").lower()]
    return {
        "ipos": result,
        "stats": {
            "live": sum(1 for i in _ipos if i["status"] == "live"),
            "upcoming": sum(1 for i in _ipos if i["status"] == "upcoming"),
            "listed": sum(1 for i in _ipos if i["status"] == "listed"),
            "avg_listing_gain": round(
                sum(i["listing_gain_pct"] for i in _ipos if i["listing_gain_pct"]) /
                max(1, sum(1 for i in _ipos if i["listing_gain_pct"])),
                1,
            ),
        },
    }
