"""Tests de l'univers : un indice et deux instruments distincts."""

import pytest

from src.config import (
    BENCHMARK,
    CANONICAL_COLUMNS,
    CANONICAL_TICKERS,
    PRICE_FIELD,
    UNIVERSE,
    get_asset,
)


def test_universe_has_one_benchmark_and_two_instruments():
    roles = [asset.role for asset in UNIVERSE]
    assert roles.count("benchmark") == 1
    assert roles.count("instrument") == 2


def test_benchmark_is_an_allowed_index():
    assert BENCHMARK.name in {"S&P 500", "NASDAQ", "CAC 40"}


def test_canonical_tickers_are_unique():
    assert len(set(CANONICAL_TICKERS)) == len(CANONICAL_TICKERS) == 3


def test_apple_is_excluded():
    tickers = {a.canonical_ticker for a in UNIVERSE} | {a.yahoo_ticker for a in UNIVERSE}
    assert "AAPL" not in tickers


def test_price_field_is_a_canonical_column():
    assert PRICE_FIELD in CANONICAL_COLUMNS


def test_get_asset_returns_the_right_asset():
    assert get_asset("BNP").yahoo_ticker == "BNP.PA"
    assert get_asset("CAC40").yahoo_ticker == "^FCHI"


def test_get_asset_rejects_unknown_ticker():
    with pytest.raises(KeyError):
        get_asset("AAPL")
