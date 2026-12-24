import pandas as pd

from src.app import dashboard
from src.data.yahoo import to_long


def test_message_si_yahoo_en_panne(monkeypatch):
    def yahoo_en_panne():
        raise ConnectionError("pas de réseau")

    monkeypatch.setattr(dashboard, "fetch_yahoo", yahoo_en_panne)
    prices, _, message = dashboard.load_prices()
    assert prices is None
    assert "Yahoo Finance ne répond pas" in message


def test_message_si_serie_vide(monkeypatch):
    monkeypatch.setattr(dashboard, "fetch_yahoo", lambda: to_long(pd.DataFrame(), "BNP"))
    prices, _, message = dashboard.load_prices()
    assert prices is None
    assert message == "Aucune donnée Yahoo Finance pour BNP."


def test_message_a_la_place_du_graphique():
    app = dashboard.create_app(None, 0, "Yahoo en panne")
    assert len(app.layout.children) == 2
    assert app.layout.children[1].children == "Yahoo en panne"


def test_nombre_de_dates_enlevees(monkeypatch):
    # il manque une date pour le CAC 40
    df = pd.DataFrame(
        {
            "date": pd.to_datetime(["2025-01-02", "2025-01-03", "2025-01-06"] * 3)[:8],
            "ticker": ["BNP"] * 3 + ["GLE"] * 3 + ["CAC40"] * 2,
            "adj_close": [50, 51, 52, 20, 21, 22, 7000, 7100],
        }
    )
    monkeypatch.setattr(dashboard, "fetch_yahoo", lambda: df)
    prices, removed, message = dashboard.load_prices()
    assert len(prices) == 2
    assert removed == 1
    assert message == ""
    assert "Dates enlevées : 1" in dashboard.describe(prices, removed)
