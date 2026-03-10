"""Alerts API routes."""

from fastapi import APIRouter, HTTPException, Query, status
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter(prefix="/alerts", tags=["alerts"])


class AlertCreate(BaseModel):
    symbol: str
    alert_type: str  # price_above, price_below, volume_spike, rsi, red_flag, earnings
    value: str
    condition: Optional[str] = None


class AlertUpdate(BaseModel):
    status: Optional[str] = None  # active, paused


_alerts: dict[str, dict] = {
    "1": {
        "id": "1",
        "symbol": "RELIANCE",
        "company_name": "Reliance Industries",
        "alert_type": "price_above",
        "condition": "Price crosses above",
        "value": "₹3,000",
        "status": "active",
        "created_at": "2024-02-10T00:00:00",
        "triggered_at": None,
        "current_value": "₹2,872.50",
    },
    "2": {
        "id": "2",
        "symbol": "TCS",
        "company_name": "Tata Consultancy Services",
        "alert_type": "price_below",
        "condition": "Price drops below",
        "value": "₹3,800",
        "status": "triggered",
        "created_at": "2024-02-08T00:00:00",
        "triggered_at": "2024-02-12T14:32:00",
        "current_value": "₹3,765.20",
    },
}

_next_id = 3


@router.get("/")
async def list_alerts(
    status_filter: Optional[str] = Query(None, alias="status"),
    search: Optional[str] = Query(None),
):
    """List all alerts."""
    result = list(_alerts.values())
    if status_filter:
        result = [a for a in result if a["status"] == status_filter]
    if search:
        q = search.lower()
        result = [a for a in result if q in a["symbol"].lower() or q in a.get("company_name", "").lower()]

    stats = {
        "active": sum(1 for a in _alerts.values() if a["status"] == "active"),
        "triggered": sum(1 for a in _alerts.values() if a["status"] == "triggered"),
        "paused": sum(1 for a in _alerts.values() if a["status"] == "paused"),
    }
    return {"alerts": result, "stats": stats}


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_alert(data: AlertCreate):
    """Create a new alert."""
    global _next_id
    alert_id = str(_next_id)
    _next_id += 1

    conditions = {
        "price_above": f"Price crosses above",
        "price_below": f"Price drops below",
        "volume_spike": f"Volume exceeds",
        "rsi": f"RSI crosses",
        "red_flag": "Red flag detected",
        "earnings": "Earnings announcement",
    }

    _alerts[alert_id] = {
        "id": alert_id,
        "symbol": data.symbol.upper(),
        "company_name": data.symbol.upper(),
        "alert_type": data.alert_type,
        "condition": data.condition or conditions.get(data.alert_type, "Custom"),
        "value": data.value,
        "status": "active",
        "created_at": datetime.utcnow().isoformat(),
        "triggered_at": None,
        "current_value": None,
    }
    return _alerts[alert_id]


@router.patch("/{alert_id}")
async def update_alert(alert_id: str, data: AlertUpdate):
    """Update an alert (pause/resume)."""
    if alert_id not in _alerts:
        raise HTTPException(404, "Alert not found")
    if data.status:
        _alerts[alert_id]["status"] = data.status
    return _alerts[alert_id]


@router.delete("/{alert_id}")
async def delete_alert(alert_id: str):
    """Delete an alert."""
    if alert_id not in _alerts:
        raise HTTPException(404, "Alert not found")
    del _alerts[alert_id]
    return {"message": "Deleted"}
