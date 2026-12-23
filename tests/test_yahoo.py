import pandas as pd
import pytest

from src.config import COLUMNS
from src.data.yahoo import to_long


# faux tableau Yahoo pour tester sans internet
@pytest.fixture
def raw():
    dates = pd.date_range("2025-01-02", periods=2, tz="Europe/Paris", name="Date")
    return pd.DataFrame(
        {
            "Open": [10.0, 11.0],
            "High": [12.0, 13.0],
            "Low": [9.0, 10.0],
            "Close": [11.0, 12.0],
            "Adj Close": [10.5, 11.5],
            "Volume": [100, 200],
            "Dividends": [0.0, 0.0],
            "Stock Splits": [0.0, 0.0],
        },
        index=dates,
    )


def test_to_long_colonnes(raw):
    df = to_long(raw, "BNP")
    assert list(df.columns) == list(COLUMNS)
    assert len(df) == 2


def test_to_long_valeurs(raw):
    df = to_long(raw, "BNP")
    assert (df["ticker"] == "BNP").all()
    assert df["adj_close"].tolist() == [10.5, 11.5]


def test_to_long_date_sans_fuseau(raw):
    df = to_long(raw, "BNP")
    assert df["date"].dt.tz is None
    assert df["date"].iloc[0] == pd.Timestamp("2025-01-02")


def test_to_long_serie_vide():
    with pytest.raises(ValueError, match="BNP"):
        to_long(pd.DataFrame(), "BNP")
