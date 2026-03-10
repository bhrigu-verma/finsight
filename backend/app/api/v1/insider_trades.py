"""Insider Trades API routes."""

from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter(prefix="/insider-trades", tags=["insider-trades"])


_trades = [
    {
        "id": "1",
        "symbol": "RELIANCE",
        "company_name": "Reliance Industries",
        "acquirer": "Mukesh D. Ambani",
        "acquirer_category": "Promoter",
        "trade_type": "buy",
        "deal_type": "sast",
        "quantity": 250000,
        "price": 2845.50,
        "value": 711375000,
        "holding_before_pct": 49.21,
        "holding_after_pct": 49.35,
        "date": "2024-02-12",
        "exchange": "NSE",
    },
    {
        "id": "2",
        "symbol": "TCS",
        "company_name": "Tata Consultancy Services",
        "acquirer": "Tata Sons Pvt Ltd",
        "acquirer_category": "Promoter Group",
        "trade_type": "sell",
        "deal_type": "bulk",
        "quantity": 500000,
        "price": 3892.20,
        "value": 1946100000,
        "holding_before_pct": 72.30,
        "holding_after_pct": 72.16,
        "date": "2024-02-11",
        "exchange": "BSE",
    },
    {
        "id": "3",
        "symbol": "HDFCBANK",
        "company_name": "HDFC Bank",
        "acquirer": "HDFC Ltd (Merged)",
        "acquirer_category": "Promoter",
        "trade_type": "buy",
        "deal_type": "sast",
        "quantity": 1200000,
        "price": 1585.40,
        "value": 1902480000,
        "holding_before_pct": 25.80,
        "holding_after_pct": 26.12,
        "date": "2024-02-10",
        "exchange": "NSE",
    },
    {
        "id": "4",
        "symbol": "INFY",
        "company_name": "Infosys",
        "acquirer": "Nilekani Family Trust",
        "acquirer_category": "Promoter",
        "trade_type": "sell",
        "deal_type": "block",
        "quantity": 800000,
        "price": 1628.75,
        "value": 1303000000,
        "holding_before_pct": 15.40,
        "holding_after_pct": 15.21,
        "date": "2024-02-09",
        "exchange": "NSE",
    },
    {
        "id": "5",
        "symbol": "TATAMOTORS",
        "company_name": "Tata Motors",
        "acquirer": "Tata Sons Pvt Ltd",
        "acquirer_category": "Promoter Group",
        "trade_type": "buy",
        "deal_type": "sast",
        "quantity": 2000000,
        "price": 782.30,
        "value": 1564600000,
        "holding_before_pct": 46.40,
        "holding_after_pct": 46.85,
        "date": "2024-02-08",
        "exchange": "BSE",
    },
]


@router.get("/")
async def get_insider_trades(
    trade_type: Optional[str] = Query(None, description="buy or sell"),
    deal_type: Optional[str] = Query(None, description="sast, bulk, or block"),
    search: Optional[str] = Query(None),
    limit: int = Query(20, le=100),
    offset: int = Query(0),
):
    """Get insider trade data."""
    result = _trades
    if trade_type:
        result = [t for t in result if t["trade_type"] == trade_type]
    if deal_type:
        result = [t for t in result if t["deal_type"] == deal_type]
    if search:
        q = search.lower()
        result = [t for t in result if q in t["symbol"].lower() or q in t["company_name"].lower() or q in t["acquirer"].lower()]

    total_buy_value = sum(t["value"] for t in _trades if t["trade_type"] == "buy")
    total_sell_value = sum(t["value"] for t in _trades if t["trade_type"] == "sell")

    return {
        "trades": result[offset: offset + limit],
        "total": len(result),
        "stats": {
            "total_buy_value": total_buy_value,
            "total_sell_value": total_sell_value,
            "net_value": total_buy_value - total_sell_value,
            "promoter_trades": sum(1 for t in _trades if "Promoter" in t.get("acquirer_category", "")),
            "significant_trades": sum(1 for t in _trades if t["value"] > 1_000_000_000),
        },
    }
