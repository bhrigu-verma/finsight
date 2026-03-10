"""Options Chain API routes."""

from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter(prefix="/options", tags=["options"])


def _generate_chain(symbol: str, spot: float, expiry: str):
    """Generate mock options chain data."""
    import math

    strikes = []
    base = int(spot / 100) * 100
    for offset in range(-500, 600, 100):
        strike = base + offset
        distance = abs(strike - spot) / spot
        time_value = max(0.01, 0.05 - distance)

        call_itm = max(0, spot - strike)
        put_itm = max(0, strike - spot)

        call_ltp = round(call_itm + spot * time_value * (1 + 0.1 * (500 - abs(offset)) / 500), 2)
        put_ltp = round(put_itm + spot * time_value * (1 + 0.1 * (500 - abs(offset)) / 500), 2)

        call_iv = round(12 + distance * 30 + (0.5 if strike < spot else 0), 1)
        put_iv = round(12 + distance * 30 + (0.5 if strike > spot else 0), 1)

        call_delta = round(max(0.02, min(0.98, 0.5 + (spot - strike) / (spot * 0.1))), 2)
        put_delta = round(call_delta - 1, 2)

        call_oi = int(max(50000, 2200000 - abs(offset) * 3000 + (200000 if strike == base + 100 else 0)))
        put_oi = int(max(50000, 2200000 - abs(offset) * 3000 + (200000 if strike == base - 100 else 0)))

        strikes.append({
            "strike_price": strike,
            "call_oi": call_oi,
            "call_oi_change": int(call_oi * 0.05 * (1 if strike > spot else -1)),
            "call_volume": int(call_oi * 0.3),
            "call_ltp": call_ltp,
            "call_iv": call_iv,
            "call_delta": call_delta,
            "call_gamma": round(0.01 * (1 - distance * 5), 4),
            "call_theta": round(-spot * 0.0005 * (1 - distance), 2),
            "call_vega": round(spot * 0.01 * (1 - distance * 2), 2),
            "put_oi": put_oi,
            "put_oi_change": int(put_oi * 0.05 * (-1 if strike < spot else 1)),
            "put_volume": int(put_oi * 0.25),
            "put_ltp": put_ltp,
            "put_iv": put_iv,
            "put_delta": put_delta,
            "put_gamma": round(0.01 * (1 - distance * 5), 4),
            "put_theta": round(-spot * 0.0004 * (1 - distance), 2),
            "put_vega": round(spot * 0.01 * (1 - distance * 2), 2),
        })

    return strikes


_spot_prices = {
    "NIFTY": 24850,
    "BANKNIFTY": 52400,
    "FINNIFTY": 22650,
}

_expiry_dates = {
    "NIFTY": ["13 Feb 2025", "20 Feb 2025", "27 Feb 2025", "27 Mar 2025"],
    "BANKNIFTY": ["12 Feb 2025", "19 Feb 2025", "26 Feb 2025", "26 Mar 2025"],
    "FINNIFTY": ["11 Feb 2025", "18 Feb 2025", "25 Feb 2025", "25 Mar 2025"],
}


@router.get("/chain")
async def get_options_chain(
    symbol: str = Query("NIFTY", description="NIFTY, BANKNIFTY, or FINNIFTY"),
    expiry: Optional[str] = Query(None),
):
    """Get options chain for an index."""
    symbol = symbol.upper()
    spot = _spot_prices.get(symbol, 24850)
    expiries = _expiry_dates.get(symbol, [])
    selected_expiry = expiry or (expiries[0] if expiries else "13 Feb 2025")

    chain = _generate_chain(symbol, spot, selected_expiry)

    total_call_oi = sum(s["call_oi"] for s in chain)
    total_put_oi = sum(s["put_oi"] for s in chain)
    pcr = round(total_put_oi / max(1, total_call_oi), 2)

    # Max pain: strike where total option buyer loss is maximum
    max_pain_strike = max(chain, key=lambda s: s["call_oi"] + s["put_oi"])["strike_price"]

    return {
        "symbol": symbol,
        "spot_price": spot,
        "expiry": selected_expiry,
        "expiry_dates": expiries,
        "chain": chain,
        "analytics": {
            "pcr": pcr,
            "max_pain": max_pain_strike,
            "total_call_oi": total_call_oi,
            "total_put_oi": total_put_oi,
            "iv_skew": round((chain[0]["call_iv"] - chain[-1]["call_iv"]) / 2, 2),
        },
    }
