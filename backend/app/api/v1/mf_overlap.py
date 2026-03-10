"""Mutual Fund Overlap API routes."""

from fastapi import APIRouter, Query

router = APIRouter(prefix="/mf-overlap", tags=["mf-overlap"])


_fund_holdings = {
    "axis-bluechip": {
        "name": "Axis Bluechip Fund",
        "amc": "Axis Mutual Fund",
        "category": "Large Cap",
        "aum": "₹34,521 Cr",
        "holdings": [
            {"symbol": "RELIANCE", "name": "Reliance Industries", "weight": 8.5},
            {"symbol": "HDFCBANK", "name": "HDFC Bank", "weight": 7.8},
            {"symbol": "INFY", "name": "Infosys", "weight": 7.2},
            {"symbol": "TCS", "name": "Tata Consultancy Services", "weight": 6.5},
            {"symbol": "ICICIBANK", "name": "ICICI Bank", "weight": 5.8},
            {"symbol": "BAJFINANCE", "name": "Bajaj Finance", "weight": 4.2},
            {"symbol": "HCLTECH", "name": "HCL Technologies", "weight": 3.8},
            {"symbol": "SBIN", "name": "State Bank of India", "weight": 3.5},
            {"symbol": "BHARTIARTL", "name": "Bharti Airtel", "weight": 3.2},
            {"symbol": "ITC", "name": "ITC Ltd", "weight": 2.8},
        ],
    },
    "parag-parikh-flexi": {
        "name": "Parag Parikh Flexi Cap Fund",
        "amc": "PPFAS Mutual Fund",
        "category": "Flexi Cap",
        "aum": "₹48,923 Cr",
        "holdings": [
            {"symbol": "HDFCBANK", "name": "HDFC Bank", "weight": 7.4},
            {"symbol": "ICICIBANK", "name": "ICICI Bank", "weight": 5.5},
            {"symbol": "ITC", "name": "ITC Ltd", "weight": 5.2},
            {"symbol": "BAJFINANCE", "name": "Bajaj Finance", "weight": 4.8},
            {"symbol": "RELIANCE", "name": "Reliance Industries", "weight": 4.5},
            {"symbol": "COALINDIA", "name": "Coal India", "weight": 3.8},
            {"symbol": "POWERGRID", "name": "Power Grid Corp", "weight": 3.2},
            {"symbol": "CIPLA", "name": "Cipla Ltd", "weight": 2.9},
            {"symbol": "TCS", "name": "Tata Consultancy Services", "weight": 2.5},
            {"symbol": "MARUTI", "name": "Maruti Suzuki", "weight": 2.2},
        ],
    },
    "mirae-large-cap": {
        "name": "Mirae Asset Large Cap Fund",
        "amc": "Mirae Asset MF",
        "category": "Large Cap",
        "aum": "₹38,142 Cr",
        "holdings": [
            {"symbol": "HDFCBANK", "name": "HDFC Bank", "weight": 9.1},
            {"symbol": "RELIANCE", "name": "Reliance Industries", "weight": 8.2},
            {"symbol": "INFY", "name": "Infosys", "weight": 7.5},
            {"symbol": "ICICIBANK", "name": "ICICI Bank", "weight": 6.8},
            {"symbol": "TCS", "name": "Tata Consultancy Services", "weight": 5.2},
            {"symbol": "SBIN", "name": "State Bank of India", "weight": 4.5},
            {"symbol": "BHARTIARTL", "name": "Bharti Airtel", "weight": 4.1},
            {"symbol": "HCLTECH", "name": "HCL Technologies", "weight": 3.4},
            {"symbol": "KOTAKBANK", "name": "Kotak Mahindra Bank", "weight": 3.0},
            {"symbol": "LT", "name": "Larsen & Toubro", "weight": 2.8},
        ],
    },
    "sbi-bluechip": {
        "name": "SBI Bluechip Fund",
        "amc": "SBI Mutual Fund",
        "category": "Large Cap",
        "aum": "₹42,876 Cr",
        "holdings": [
            {"symbol": "HDFCBANK", "name": "HDFC Bank", "weight": 8.8},
            {"symbol": "RELIANCE", "name": "Reliance Industries", "weight": 7.9},
            {"symbol": "ICICIBANK", "name": "ICICI Bank", "weight": 6.5},
            {"symbol": "INFY", "name": "Infosys", "weight": 5.8},
            {"symbol": "TCS", "name": "Tata Consultancy Services", "weight": 5.1},
            {"symbol": "BHARTIARTL", "name": "Bharti Airtel", "weight": 4.0},
            {"symbol": "ITC", "name": "ITC Ltd", "weight": 3.5},
            {"symbol": "SBIN", "name": "State Bank of India", "weight": 3.2},
            {"symbol": "HCLTECH", "name": "HCL Technologies", "weight": 2.8},
            {"symbol": "ULTRACEMCO", "name": "UltraTech Cement", "weight": 2.5},
        ],
    },
}


@router.get("/funds")
async def list_funds():
    """List all available mutual funds."""
    return [
        {"id": fid, "name": f["name"], "amc": f["amc"], "category": f["category"], "aum": f["aum"]}
        for fid, f in _fund_holdings.items()
    ]


@router.get("/compare")
async def compare_funds(
    fund1: str = Query(..., description="Fund 1 ID"),
    fund2: str = Query(..., description="Fund 2 ID"),
):
    """Compare two mutual funds for portfolio overlap."""
    if fund1 not in _fund_holdings:
        return {"error": f"Fund '{fund1}' not found"}
    if fund2 not in _fund_holdings:
        return {"error": f"Fund '{fund2}' not found"}

    f1 = _fund_holdings[fund1]
    f2 = _fund_holdings[fund2]

    f1_symbols = {h["symbol"] for h in f1["holdings"]}
    f2_symbols = {h["symbol"] for h in f2["holdings"]}

    common_symbols = f1_symbols & f2_symbols
    f1_unique = f1_symbols - f2_symbols
    f2_unique = f2_symbols - f1_symbols

    common_holdings = []
    for sym in common_symbols:
        h1 = next(h for h in f1["holdings"] if h["symbol"] == sym)
        h2 = next(h for h in f2["holdings"] if h["symbol"] == sym)
        common_holdings.append({
            "symbol": sym,
            "name": h1["name"],
            "fund1_weight": h1["weight"],
            "fund2_weight": h2["weight"],
        })

    common_holdings.sort(key=lambda x: x["fund1_weight"] + x["fund2_weight"], reverse=True)

    total_overlap_weight = sum(min(h["fund1_weight"], h["fund2_weight"]) for h in common_holdings)
    overlap_pct = round(
        len(common_symbols) / max(1, len(f1_symbols | f2_symbols)) * 100, 1
    )

    return {
        "fund1": {"id": fund1, "name": f1["name"], "amc": f1["amc"], "total_holdings": len(f1["holdings"])},
        "fund2": {"id": fund2, "name": f2["name"], "amc": f2["amc"], "total_holdings": len(f2["holdings"])},
        "overlap_percentage": overlap_pct,
        "common_count": len(common_symbols),
        "fund1_unique_count": len(f1_unique),
        "fund2_unique_count": len(f2_unique),
        "common_holdings": common_holdings,
        "total_overlap_weight": round(total_overlap_weight, 1),
        "high_overlap": overlap_pct > 50,
    }
