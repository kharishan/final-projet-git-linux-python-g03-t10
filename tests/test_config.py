import pytest

from src.config import ASSETS, BENCHMARK, COLUMNS, PRICE_FIELD, TICKERS, get_asset


def test_un_indice_et_deux_instruments():
    roles = [asset.role for asset in ASSETS]
    assert roles.count("benchmark") == 1
    assert roles.count("instrument") == 2


def test_indice_autorise():
    assert BENCHMARK.name in ("S&P 500", "NASDAQ", "CAC 40")


def test_tickers_differents():
    assert len(set(TICKERS)) == 3


def test_pas_apple():
    assert "AAPL" not in TICKERS


def test_prix_utilise_existe():
    assert PRICE_FIELD in COLUMNS


def test_get_asset():
    assert get_asset("BNP").yahoo_ticker == "BNP.PA"
    with pytest.raises(KeyError):
        get_asset("AAPL")
