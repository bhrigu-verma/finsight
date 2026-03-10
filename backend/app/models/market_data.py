"""
FinSight India — Market data models.

Time-series data for stock prices, index values, and FII/DII flows.
"""

from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, BigInteger, Date
from sqlalchemy.orm import Mapped, mapped_column

from app.models import Base, TimestampMixin


class MarketPrice(Base, TimestampMixin):
    """Intraday and daily price data — stored in TimescaleDB hypertable."""

    __tablename__ = "market_prices"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    symbol: Mapped[str] = mapped_column(String(20), index=True, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True, nullable=False)

    open: Mapped[float] = mapped_column(Float, nullable=False)
    high: Mapped[float] = mapped_column(Float, nullable=False)
    low: Mapped[float] = mapped_column(Float, nullable=False)
    close: Mapped[float] = mapped_column(Float, nullable=False)
    volume: Mapped[int] = mapped_column(BigInteger, default=0)
    value: Mapped[float | None] = mapped_column(Float, nullable=True)  # Traded value in Cr

    def __repr__(self) -> str:
        return f"<Price {self.symbol} {self.close} @ {self.timestamp}>"


class IndexData(Base, TimestampMixin):
    """Index values (Nifty 50, Sensex, Bank Nifty, etc.)."""

    __tablename__ = "index_data"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    index_name: Mapped[str] = mapped_column(String(50), index=True, nullable=False)
    timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True, nullable=False)

    value: Mapped[float] = mapped_column(Float, nullable=False)
    change: Mapped[float] = mapped_column(Float, default=0)
    change_pct: Mapped[float] = mapped_column(Float, default=0)
    open: Mapped[float | None] = mapped_column(Float, nullable=True)
    high: Mapped[float | None] = mapped_column(Float, nullable=True)
    low: Mapped[float | None] = mapped_column(Float, nullable=True)

    def __repr__(self) -> str:
        return f"<Index {self.index_name} {self.value}>"


class FIIDIIActivity(Base, TimestampMixin):
    """Daily FII and DII buy/sell data — India-specific institutional flow tracking."""

    __tablename__ = "fii_dii_activity"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    date: Mapped[datetime] = mapped_column(Date, index=True, nullable=False)
    category: Mapped[str] = mapped_column(
        String(10), nullable=False
    )  # 'FII' or 'DII'

    buy_value: Mapped[float] = mapped_column(Float, nullable=False)  # In Crores
    sell_value: Mapped[float] = mapped_column(Float, nullable=False)  # In Crores
    net_value: Mapped[float] = mapped_column(Float, nullable=False)  # buy - sell

    def __repr__(self) -> str:
        return f"<{self.category} {self.date} net={self.net_value}Cr>"
