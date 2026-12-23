import pandas as pd
import pytest

from src.app import dashboard


@pytest.fixture
def prices():
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    n = len(dates)
    return pd.DataFrame(
        {
            "BNP": [100 + i for i in range(n)],
            "GLE": [50 + i for i in range(n)],
            "CAC40": [8000 + i for i in range(n)],
        },
        index=dates,
    )


def test_filter_period(prices):
    assert dashboard.filter_period(prices, "1M").index[0] == pd.Timestamp("2025-11-30")
    assert len(dashboard.filter_period(prices, "1A")) == len(prices)


def test_figure_trois_courbes_base_100(prices):
    figure = dashboard.make_figure(dashboard.filter_period(prices, "3M"))
    assert [curve.name for curve in figure.data] == ["BNP Paribas", "Société Générale", "CAC 40"]
    assert all(curve.y[0] == 100 for curve in figure.data)


def test_table_performance_et_ecart():
    prices = pd.DataFrame(
        {"BNP": [100, 110], "GLE": [100, 95], "CAC40": [100, 102]},
        index=pd.to_datetime(["2025-01-02", "2025-01-03"]),
    )
    rows = dashboard.make_table(prices).children[1].children
    cells = [[cell.children for cell in row.children] for row in rows]
    assert cells == [
        ["BNP Paribas", "+10.00 %", "+8.00 pts"],
        ["Société Générale", "-5.00 %", "-7.00 pts"],
        ["CAC 40", "+2.00 %", "-"],
    ]


def test_donnees_exemple_si_yahoo_echoue(monkeypatch):
    def yahoo_en_panne():
        raise ConnectionError("pas de réseau")

    monkeypatch.setattr(dashboard, "fetch_yahoo", yahoo_en_panne)
    prices, source = dashboard.load_prices()
    assert source == "données d'exemple hors ligne"
    assert len(prices) == 9


def test_yahoo_utilise_si_disponible(monkeypatch):
    sample = dashboard.load_prices_csv(dashboard.SAMPLE)
    monkeypatch.setattr(dashboard, "fetch_yahoo", lambda: sample)
    assert dashboard.load_prices()[1] == "Yahoo Finance"
