"""
FinSight India — Company schemas.

Used by: company_service.py, company.py routes
"""

from pydantic import BaseModel, Field


class CompanyDetail(BaseModel):
    """Full company details with live quote."""
    id: str
    symbol: str
    name: str
    bse_code: str | None = None
    isin: str | None = None
    sector: str = ""
    industry: str = ""
    market_cap_category: str = ""
    market_cap: float = 0
    pe_ratio: float | None = None
    pb_ratio: float | None = None
    roe: float | None = None
    roce: float | None = None
    debt_to_equity: float | None = None
    dividend_yield: float | None = None
    promoter_holding: float | None = None
    promoter_pledge_pct: float | None = None
    fii_holding: float | None = None
    dii_holding: float | None = None
    risk_score: float | None = None
    is_nifty50: bool = False
    is_nifty500: bool = False
    current_price: float = 0
    change: float = 0
    change_pct: float = 0
    high_52w: float = 0
    low_52w: float = 0


class FinancialStatementSchema(BaseModel):
    """Financial statement data."""
    model_config = {"from_attributes": True}

    symbol: str
    statement_type: str
    period: str
    date: str | None = None
    data: dict | None = None


class ShareholdingResponse(BaseModel):
    """Quarterly shareholding pattern."""
    quarter: str
    promoter: float = 0
    fii: float = 0
    dii: float = 0
    public: float = 0
    promoter_pledge_pct: float = 0


class RedFlagSchema(BaseModel):
    """Detected red flag."""
    flag_type: str
    severity: str
    title: str
    description: str
    detected_at: str = ""


class PeerComparison(BaseModel):
    """Peer comparison data."""
    symbol: str
    name: str
    market_cap: float = 0
    pe_ratio: float | None = None
    pb_ratio: float | None = None
    roe: float | None = None
    roce: float | None = None
    debt_to_equity: float | None = None
    promoter_holding: float | None = None
