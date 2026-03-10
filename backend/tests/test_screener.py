"""Tests for screener service — NL query parsing and presets."""

import pytest

from app.services.screener_service import _parse_nl_query, PRESETS


class TestNLQueryParser:
    """Test natural language query to filter parsing."""

    def test_high_roe(self):
        filters = _parse_nl_query("high ROE companies")
        assert filters.roe_min == 15

    def test_low_pe(self):
        filters = _parse_nl_query("low PE stocks")
        assert filters.pe_max == 15

    def test_zero_debt(self):
        filters = _parse_nl_query("zero debt companies")
        assert filters.debt_to_equity_max == 0.1

    def test_it_sector(self):
        filters = _parse_nl_query("IT sector stocks")
        assert filters.sector == "Information Technology"

    def test_banking_sector(self):
        filters = _parse_nl_query("banking companies")
        assert filters.sector == "Financial Services"

    def test_large_cap(self):
        filters = _parse_nl_query("large cap stocks")
        assert filters.market_cap_min == 20000

    def test_small_cap(self):
        filters = _parse_nl_query("small cap companies")
        assert filters.market_cap_max == 5000

    def test_nifty50(self):
        filters = _parse_nl_query("nifty 50 stocks with PE below 15")
        assert filters.is_nifty50 is True
        assert filters.pe_max == 15

    def test_dividend(self):
        filters = _parse_nl_query("dividend stocks")
        assert filters.dividend_yield_min == 2.0

    def test_high_promoter(self):
        filters = _parse_nl_query("strong promoter holding companies")
        assert filters.promoter_holding_min == 50

    def test_fii_favorites(self):
        filters = _parse_nl_query("high FII favorite stocks")
        assert filters.fii_holding_min == 15

    def test_pledging_risk(self):
        filters = _parse_nl_query("promoter pledging risk")
        assert filters.promoter_pledge_pct_min == 20

    def test_combined_query(self):
        filters = _parse_nl_query("high ROE low debt IT companies")
        assert filters.roe_min == 15
        assert filters.debt_to_equity_max == 0.5
        assert filters.sector == "Information Technology"

    def test_empty_query(self):
        filters = _parse_nl_query("random text")
        # Should return empty filters, no crash
        assert filters.pe_max is None
        assert filters.roe_min is None


class TestPresets:
    """Test screener presets are valid."""

    def test_all_presets_exist(self):
        expected = [
            "value_picks", "growth_stocks", "dividend_aristocrats",
            "safe_largecaps", "fii_favorites", "promoter_pledging_risk",
            "nifty50_undervalued", "small_cap_gems",
        ]
        for name in expected:
            assert name in PRESETS, f"Preset '{name}' missing"

    def test_presets_have_labels(self):
        for name, preset in PRESETS.items():
            assert preset.label, f"Preset '{name}' has no label"
