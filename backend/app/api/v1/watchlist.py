"""Watchlist API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

router = APIRouter(prefix="/watchlist", tags=["watchlist"])


class WatchlistCreate(BaseModel):
    name: str


class WatchlistItemAdd(BaseModel):
    symbol: str


class WatchlistOut(BaseModel):
    id: str
    name: str
    items: list[dict]
    created_at: datetime


# In-memory store for demo — replace with DB in production
_watchlists: dict[str, dict] = {
    "default": {
        "id": "default",
        "name": "My Watchlist",
        "items": [
            {"symbol": "RELIANCE", "added_at": "2024-02-01"},
            {"symbol": "TCS", "added_at": "2024-02-01"},
            {"symbol": "HDFCBANK", "added_at": "2024-02-02"},
            {"symbol": "INFY", "added_at": "2024-02-03"},
        ],
        "created_at": "2024-02-01T00:00:00",
    },
    "tech": {
        "id": "tech",
        "name": "Tech Picks",
        "items": [
            {"symbol": "TCS", "added_at": "2024-02-01"},
            {"symbol": "INFY", "added_at": "2024-02-01"},
            {"symbol": "WIPRO", "added_at": "2024-02-02"},
        ],
        "created_at": "2024-02-05T00:00:00",
    },
}


@router.get("/")
async def list_watchlists():
    """List all watchlists."""
    return list(_watchlists.values())


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_watchlist(data: WatchlistCreate):
    """Create a new watchlist."""
    wl_id = data.name.lower().replace(" ", "-")
    if wl_id in _watchlists:
        raise HTTPException(400, "Watchlist already exists")
    _watchlists[wl_id] = {
        "id": wl_id,
        "name": data.name,
        "items": [],
        "created_at": datetime.utcnow().isoformat(),
    }
    return _watchlists[wl_id]


@router.post("/{watchlist_id}/items")
async def add_to_watchlist(watchlist_id: str, data: WatchlistItemAdd):
    """Add a stock to a watchlist."""
    if watchlist_id not in _watchlists:
        raise HTTPException(404, "Watchlist not found")
    wl = _watchlists[watchlist_id]
    if any(item["symbol"] == data.symbol for item in wl["items"]):
        raise HTTPException(400, "Symbol already in watchlist")
    wl["items"].append({"symbol": data.symbol, "added_at": datetime.utcnow().isoformat()})
    return wl


@router.delete("/{watchlist_id}/items/{symbol}")
async def remove_from_watchlist(watchlist_id: str, symbol: str):
    """Remove a stock from a watchlist."""
    if watchlist_id not in _watchlists:
        raise HTTPException(404, "Watchlist not found")
    wl = _watchlists[watchlist_id]
    wl["items"] = [item for item in wl["items"] if item["symbol"] != symbol]
    return wl


@router.delete("/{watchlist_id}")
async def delete_watchlist(watchlist_id: str):
    """Delete a watchlist."""
    if watchlist_id not in _watchlists:
        raise HTTPException(404, "Watchlist not found")
    del _watchlists[watchlist_id]
    return {"message": "Deleted"}
