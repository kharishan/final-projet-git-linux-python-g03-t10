import pandas as pd
import pytest

from src.config import TICKERS
from src.data.align import align_prices, count_removed_dates


def make_long(prices):
    rows = [
        {"date": pd.Timestamp(date), "ticker": ticker, "adj_close": price}
        for ticker, series in prices.items()
        for date, price in series.items()
    ]
    return pd.DataFrame(rows, columns=["date", "ticker", "adj_close"])


def test_series_deja_alignees():
    df = make_long(
        {
            "CAC40": {"2025-01-03": 7300, "2025-01-02": 7200},
            "BNP": {"2025-01-03": 61, "2025-01-02": 60},
            "GLE": {"2025-01-03": 28, "2025-01-02": 27},
        }
    )
    wide = align_prices(df)
    assert list(wide.columns) == list(TICKERS)
    assert list(wide.index) == [pd.Timestamp("2025-01-02"), pd.Timestamp("2025-01-03")]
    assert wide.loc["2025-01-02", "BNP"] == 60
    assert count_removed_dates(df) == 0


def test_date_manquante_supprimee():
    df = make_long(
        {
            "BNP": {"2025-01-02": 60, "2025-01-03": 61, "2025-01-06": 62},
            "GLE": {"2025-01-02": 27, "2025-01-06": 29},
            "CAC40": {"2025-01-02": 7200, "2025-01-03": 7300, "2025-01-06": 7400},
        }
    )
    wide = align_prices(df)
    assert pd.Timestamp("2025-01-03") not in wide.index
    assert len(wide) == 2
    assert not wide.isna().any().any()
    assert count_removed_dates(df) == 1


def test_ticker_manquant():
    df = make_long({"BNP": {"2025-01-02": 60}, "GLE": {"2025-01-02": 27}})
    with pytest.raises(ValueError, match="CAC40"):
        align_prices(df)


def test_serie_vide():
    with pytest.raises(ValueError, match="Données manquantes"):
        align_prices(make_long({}))


def test_aucune_date_commune():
    df = make_long(
        {"BNP": {"2025-01-02": 60}, "GLE": {"2025-01-03": 27}, "CAC40": {"2025-01-06": 7400}}
    )
    with pytest.raises(ValueError, match="Aucune date commune"):
        align_prices(df)
