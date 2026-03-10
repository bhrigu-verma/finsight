"""
FinSight India — Seed data script.

Seeds the database with:
- Sample Nifty 50 companies
- Historical market data (mock)
- Sample news articles
"""

import asyncio
from decimal import Decimal
from datetime import datetime, timezone

from app.db.session import async_engine
from app.models import Base
from app.models.company import Company
from app.db import async_session_factory

# Nifty 50 companies (abbreviated — top 20)
NIFTY50_COMPANIES = [
    {"symbol": "RELIANCE", "name": "Reliance Industries Ltd", "sector": "Oil Gas & Consumable Fuels", "industry": "Refineries", "market_cap": 1800000, "pe_ratio": 27.5, "pb_ratio": 2.8, "roe": 9.5, "roce": 10.2, "debt_to_equity": 0.45, "dividend_yield": 0.4, "promoter_holding": 50.3, "promoter_pledge_pct": 0, "fii_holding": 23.5, "dii_holding": 12.1, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "TCS", "name": "Tata Consultancy Services Ltd", "sector": "Information Technology", "industry": "IT - Software", "market_cap": 1500000, "pe_ratio": 32.1, "pb_ratio": 14.2, "roe": 48.5, "roce": 62.1, "debt_to_equity": 0.05, "dividend_yield": 1.3, "promoter_holding": 72.3, "promoter_pledge_pct": 0, "fii_holding": 11.2, "dii_holding": 6.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "HDFCBANK", "name": "HDFC Bank Ltd", "sector": "Financial Services", "industry": "Banks - Private Sector", "market_cap": 1200000, "pe_ratio": 19.8, "pb_ratio": 3.2, "roe": 17.2, "roce": 0, "debt_to_equity": 0, "dividend_yield": 1.1, "promoter_holding": 25.8, "promoter_pledge_pct": 0, "fii_holding": 33.2, "dii_holding": 25.1, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "INFY", "name": "Infosys Ltd", "sector": "Information Technology", "industry": "IT - Software", "market_cap": 750000, "pe_ratio": 28.5, "pb_ratio": 9.1, "roe": 32.1, "roce": 41.5, "debt_to_equity": 0.08, "dividend_yield": 2.2, "promoter_holding": 14.8, "promoter_pledge_pct": 0, "fii_holding": 35.2, "dii_holding": 28.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "ICICIBANK", "name": "ICICI Bank Ltd", "sector": "Financial Services", "industry": "Banks - Private Sector", "market_cap": 800000, "pe_ratio": 18.5, "pb_ratio": 3.5, "roe": 18.5, "roce": 0, "debt_to_equity": 0, "dividend_yield": 0.8, "promoter_holding": 0, "promoter_pledge_pct": 0, "fii_holding": 44.2, "dii_holding": 38.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "HINDUNILVR", "name": "Hindustan Unilever Ltd", "sector": "Fast Moving Consumer Goods", "industry": "Personal Products", "market_cap": 580000, "pe_ratio": 58.2, "pb_ratio": 11.5, "roe": 19.8, "roce": 26.5, "debt_to_equity": 0, "dividend_yield": 1.6, "promoter_holding": 61.9, "promoter_pledge_pct": 0, "fii_holding": 13.5, "dii_holding": 9.2, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "ITC", "name": "ITC Ltd", "sector": "Fast Moving Consumer Goods", "industry": "Cigarettes & Tobacco", "market_cap": 550000, "pe_ratio": 25.5, "pb_ratio": 7.5, "roe": 29.2, "roce": 37.1, "debt_to_equity": 0, "dividend_yield": 3.2, "promoter_holding": 0, "promoter_pledge_pct": 0, "fii_holding": 42.1, "dii_holding": 38.2, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "SBIN", "name": "State Bank of India", "sector": "Financial Services", "industry": "Banks - Public Sector", "market_cap": 650000, "pe_ratio": 10.2, "pb_ratio": 2.1, "roe": 20.5, "roce": 0, "debt_to_equity": 0, "dividend_yield": 1.8, "promoter_holding": 57.5, "promoter_pledge_pct": 0, "fii_holding": 11.2, "dii_holding": 18.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "BHARTIARTL", "name": "Bharti Airtel Ltd", "sector": "Telecommunication", "industry": "Telecom - Services", "market_cap": 700000, "pe_ratio": 75.2, "pb_ratio": 8.2, "roe": 10.8, "roce": 12.5, "debt_to_equity": 2.1, "dividend_yield": 0.5, "promoter_holding": 53.5, "promoter_pledge_pct": 1.2, "fii_holding": 24.8, "dii_holding": 12.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "KOTAKBANK", "name": "Kotak Mahindra Bank Ltd", "sector": "Financial Services", "industry": "Banks - Private Sector", "market_cap": 380000, "pe_ratio": 22.5, "pb_ratio": 3.8, "roe": 15.2, "roce": 0, "debt_to_equity": 0, "dividend_yield": 0.1, "promoter_holding": 25.8, "promoter_pledge_pct": 0, "fii_holding": 38.5, "dii_holding": 18.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "LT", "name": "Larsen & Toubro Ltd", "sector": "Construction", "industry": "Engineering - Construction", "market_cap": 500000, "pe_ratio": 35.2, "pb_ratio": 5.8, "roe": 16.5, "roce": 18.2, "debt_to_equity": 1.5, "dividend_yield": 0.8, "promoter_holding": 0, "promoter_pledge_pct": 0, "fii_holding": 22.1, "dii_holding": 38.2, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "WIPRO", "name": "Wipro Ltd", "sector": "Information Technology", "industry": "IT - Software", "market_cap": 280000, "pe_ratio": 24.5, "pb_ratio": 4.2, "roe": 17.2, "roce": 21.5, "debt_to_equity": 0.15, "dividend_yield": 0.2, "promoter_holding": 72.9, "promoter_pledge_pct": 0, "fii_holding": 5.8, "dii_holding": 10.2, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "HCLTECH", "name": "HCL Technologies Ltd", "sector": "Information Technology", "industry": "IT - Software", "market_cap": 420000, "pe_ratio": 26.8, "pb_ratio": 8.5, "roe": 24.2, "roce": 30.1, "debt_to_equity": 0.05, "dividend_yield": 3.5, "promoter_holding": 60.8, "promoter_pledge_pct": 0, "fii_holding": 18.5, "dii_holding": 12.2, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "AXISBANK", "name": "Axis Bank Ltd", "sector": "Financial Services", "industry": "Banks - Private Sector", "market_cap": 350000, "pe_ratio": 15.2, "pb_ratio": 2.5, "roe": 16.8, "roce": 0, "debt_to_equity": 0, "dividend_yield": 0.1, "promoter_holding": 8.2, "promoter_pledge_pct": 0, "fii_holding": 48.5, "dii_holding": 28.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "MARUTI", "name": "Maruti Suzuki India Ltd", "sector": "Automobile", "industry": "Auto - Cars & Jeeps", "market_cap": 380000, "pe_ratio": 28.5, "pb_ratio": 5.8, "roe": 14.5, "roce": 18.8, "debt_to_equity": 0, "dividend_yield": 0.8, "promoter_holding": 56.4, "promoter_pledge_pct": 0, "fii_holding": 22.1, "dii_holding": 12.8, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "SUNPHARMA", "name": "Sun Pharmaceutical Industries Ltd", "sector": "Healthcare", "industry": "Pharmaceuticals", "market_cap": 420000, "pe_ratio": 38.5, "pb_ratio": 6.2, "roe": 16.2, "roce": 19.5, "debt_to_equity": 0.15, "dividend_yield": 0.5, "promoter_holding": 54.5, "promoter_pledge_pct": 0, "fii_holding": 18.2, "dii_holding": 15.8, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "TATAMOTORS", "name": "Tata Motors Ltd", "sector": "Automobile", "industry": "Auto - Cars & Jeeps", "market_cap": 320000, "pe_ratio": 8.5, "pb_ratio": 3.8, "roe": 42.5, "roce": 18.2, "debt_to_equity": 1.2, "dividend_yield": 0.3, "promoter_holding": 46.4, "promoter_pledge_pct": 0, "fii_holding": 18.5, "dii_holding": 22.1, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "NTPC", "name": "NTPC Ltd", "sector": "Power", "industry": "Power Generation", "market_cap": 350000, "pe_ratio": 18.5, "pb_ratio": 2.8, "roe": 12.5, "roce": 10.8, "debt_to_equity": 1.5, "dividend_yield": 2.1, "promoter_holding": 51.1, "promoter_pledge_pct": 0, "fii_holding": 18.2, "dii_holding": 22.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "TATASTEEL", "name": "Tata Steel Ltd", "sector": "Metals & Mining", "industry": "Steel", "market_cap": 200000, "pe_ratio": 8.2, "pb_ratio": 1.8, "roe": 18.5, "roce": 15.2, "debt_to_equity": 0.8, "dividend_yield": 2.5, "promoter_holding": 33.2, "promoter_pledge_pct": 0, "fii_holding": 18.5, "dii_holding": 28.5, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
    {"symbol": "ADANIENT", "name": "Adani Enterprises Ltd", "sector": "Metals & Mining", "industry": "Trading", "market_cap": 350000, "pe_ratio": 85.2, "pb_ratio": 12.5, "roe": 14.8, "roce": 12.5, "debt_to_equity": 1.8, "dividend_yield": 0.1, "promoter_holding": 72.6, "promoter_pledge_pct": 18.5, "fii_holding": 5.2, "dii_holding": 12.8, "is_nifty50": True, "is_nifty500": True, "market_cap_category": "Large Cap"},
]


async def seed_companies():
    """Seed Nifty 50 companies into the database."""
    async with async_session_factory() as session:
        for data in NIFTY50_COMPANIES:
            existing = await session.execute(
                __import__("sqlalchemy").select(Company).where(
                    Company.symbol == data["symbol"]
                )
            )
            if existing.scalar_one_or_none():
                continue

            company = Company(**data)
            session.add(company)
            print(f"  ✅ {data['symbol']} — {data['name']}")

        await session.commit()
        print(f"\n🎉 Seeded {len(NIFTY50_COMPANIES)} companies")


async def create_tables():
    """Create all tables."""
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ All tables created")


async def main():
    print("🌱 FinSight India — Seeding database...\n")
    await create_tables()
    await seed_companies()
    print("\n✅ Seed complete!")


if __name__ == "__main__":
    asyncio.run(main())
