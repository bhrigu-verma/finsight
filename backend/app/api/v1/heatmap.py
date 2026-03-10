"""Market Heatmap API routes."""

from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter(prefix="/heatmap", tags=["heatmap"])


_stocks = [
    {"symbol": "RELIANCE", "name": "Reliance Industries", "sector": "Energy", "market_cap": 1945000, "change_pct": 1.2},
    {"symbol": "TCS", "name": "Tata Consultancy Services", "sector": "IT", "market_cap": 1420000, "change_pct": -0.8},
    {"symbol": "HDFCBANK", "name": "HDFC Bank", "sector": "Banking", "market_cap": 1180000, "change_pct": 0.5},
    {"symbol": "INFY", "name": "Infosys", "sector": "IT", "market_cap": 680000, "change_pct": 1.5},
    {"symbol": "ICICIBANK", "name": "ICICI Bank", "sector": "Banking", "market_cap": 720000, "change_pct": -0.3},
    {"symbol": "BHARTIARTL", "name": "Bharti Airtel", "sector": "Telecom", "market_cap": 650000, "change_pct": 2.1},
    {"symbol": "SBIN", "name": "State Bank of India", "sector": "Banking", "market_cap": 580000, "change_pct": -1.2},
    {"symbol": "ITC", "name": "ITC Ltd", "sector": "FMCG", "market_cap": 540000, "change_pct": 0.3},
    {"symbol": "BAJFINANCE", "name": "Bajaj Finance", "sector": "Financial Services", "market_cap": 420000, "change_pct": -2.1},
    {"symbol": "LT", "name": "Larsen & Toubro", "sector": "Infrastructure", "market_cap": 480000, "change_pct": 0.8},
    {"symbol": "HCLTECH", "name": "HCL Technologies", "sector": "IT", "market_cap": 380000, "change_pct": 1.8},
    {"symbol": "KOTAKBANK", "name": "Kotak Mahindra Bank", "sector": "Banking", "market_cap": 350000, "change_pct": -0.6},
    {"symbol": "TATAMOTORS", "name": "Tata Motors", "sector": "Auto", "market_cap": 320000, "change_pct": 3.2},
    {"symbol": "MARUTI", "name": "Maruti Suzuki", "sector": "Auto", "market_cap": 380000, "change_pct": -0.4},
    {"symbol": "SUNPHARMA", "name": "Sun Pharma", "sector": "Pharma", "market_cap": 360000, "change_pct": 1.1},
    {"symbol": "WIPRO", "name": "Wipro Ltd", "sector": "IT", "market_cap": 280000, "change_pct": -1.5},
    {"symbol": "ULTRACEMCO", "name": "UltraTech Cement", "sector": "Cement", "market_cap": 290000, "change_pct": 0.6},
    {"symbol": "POWERGRID", "name": "Power Grid Corp", "sector": "Energy", "market_cap": 250000, "change_pct": 0.9},
    {"symbol": "NTPC", "name": "NTPC Ltd", "sector": "Energy", "market_cap": 310000, "change_pct": -0.2},
    {"symbol": "DRREDDY", "name": "Dr. Reddy's Labs", "sector": "Pharma", "market_cap": 220000, "change_pct": 2.4},
]


@router.get("/")
async def get_heatmap(
    sector: Optional[str] = Query(None),
):
    """Get market heatmap data."""
    result = _stocks
    if sector and sector != "All":
        result = [s for s in result if s["sector"].lower() == sector.lower()]

    sectors = list(set(s["sector"] for s in _stocks))
    sector_summary = []
    for sec in sorted(sectors):
        sec_stocks = [s for s in _stocks if s["sector"] == sec]
        avg_change = round(sum(s["change_pct"] for s in sec_stocks) / len(sec_stocks), 2)
        total_mcap = sum(s["market_cap"] for s in sec_stocks)
        sector_summary.append({
            "sector": sec,
            "avg_change": avg_change,
            "stock_count": len(sec_stocks),
            "total_market_cap": total_mcap,
        })

    return {
        "stocks": result,
        "sectors": ["All"] + sorted(sectors),
        "sector_summary": sorted(sector_summary, key=lambda x: x["avg_change"], reverse=True),
    }
