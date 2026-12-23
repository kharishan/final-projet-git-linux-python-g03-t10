import pandas as pd
import pytest

from src.analytics.metrics import (
    base_100,
    cumulative_performance,
    daily_returns,
    spread_vs_benchmark,
)


@pytest.fixture
def prices():
    dates = pd.to_datetime(["2026-01-02", "2026-01-05", "2026-01-06"])
    return pd.DataFrame(
        {"BNP": [50.0, 55.0, 60.0], "GLE": [20.0, 19.0, 18.0], "CAC40": [7000.0, 7070.0, 7140.0]},
        index=dates,
    )


def test_daily_returns(prices):
    returns = daily_returns(prices)
    assert len(returns) == 2
    assert returns["BNP"].iloc[0] == pytest.approx(0.10)


def test_base_100_commence_a_100(prices):
    result = base_100(prices)
    assert (result.iloc[0] == 100).all()
    assert result["BNP"].iloc[-1] == pytest.approx(120)


def test_performance_cumulee(prices):
    perf = cumulative_performance(prices)
    assert perf["BNP"] == pytest.approx(20)
    assert perf["GLE"] == pytest.approx(-10)
    assert perf["CAC40"] == pytest.approx(2)


def test_ecart_au_cac40(prices):
    spread = spread_vs_benchmark(cumulative_performance(prices))
    assert list(spread.index) == ["BNP", "GLE"]
    assert spread["BNP"] == pytest.approx(18)
    assert spread["GLE"] == pytest.approx(-12)


def test_donnees_vides():
    with pytest.raises(ValueError):
        daily_returns(pd.DataFrame())
    with pytest.raises(ValueError):
        base_100(pd.DataFrame())
    with pytest.raises(ValueError):
        cumulative_performance(pd.DataFrame({"BNP": [50.0]}))
