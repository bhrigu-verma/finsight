"""FinSight API v1 package."""

from fastapi import APIRouter

from app.api.v1.market import router as market_router
from app.api.v1.company import router as company_router
from app.api.v1.screener import router as screener_router
from app.api.v1.auth import router as auth_router
from app.api.v1.portfolio import router as portfolio_router
from app.api.v1.research import router as research_router
from app.api.v1.watchlist import router as watchlist_router
from app.api.v1.ipo import router as ipo_router
from app.api.v1.insider_trades import router as insider_trades_router
from app.api.v1.options import router as options_router
from app.api.v1.alerts import router as alerts_router
from app.api.v1.mf_overlap import router as mf_overlap_router
from app.api.v1.heatmap import router as heatmap_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(market_router)
api_router.include_router(company_router)
api_router.include_router(screener_router)
api_router.include_router(auth_router)
api_router.include_router(portfolio_router)
api_router.include_router(research_router)
api_router.include_router(watchlist_router)
api_router.include_router(ipo_router)
api_router.include_router(insider_trades_router)
api_router.include_router(options_router)
api_router.include_router(alerts_router)
api_router.include_router(mf_overlap_router)
api_router.include_router(heatmap_router)
