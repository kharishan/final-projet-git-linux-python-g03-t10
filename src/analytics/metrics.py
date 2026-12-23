"""Calculs de performance sur les prix alignés (une colonne par ticker)."""

import pandas as pd

from src.config import BENCHMARK


def daily_returns(prices: pd.DataFrame) -> pd.DataFrame:
    if prices.empty:
        raise ValueError("Pas de données pour calculer les rendements")
    return prices.pct_change().dropna()


def base_100(prices: pd.DataFrame) -> pd.DataFrame:
    if prices.empty:
        raise ValueError("Pas de données pour calculer la base 100")
    return prices / prices.iloc[0] * 100


def cumulative_performance(prices: pd.DataFrame) -> pd.Series:
    if len(prices) < 2:
        raise ValueError("Il faut au moins deux dates pour calculer une performance")
    return (prices.iloc[-1] / prices.iloc[0] - 1) * 100


def spread_vs_benchmark(performance: pd.Series, benchmark: str = BENCHMARK.ticker) -> pd.Series:
    return performance.drop(benchmark) - performance[benchmark]
