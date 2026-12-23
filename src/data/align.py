import pandas as pd

from src.config import PRICE_FIELD, TICKERS


def align_prices(df_long: pd.DataFrame) -> pd.DataFrame:
    """Passe du format long au format large, sur les dates communes aux 3 tickers."""
    missing = [ticker for ticker in TICKERS if ticker not in set(df_long["ticker"])]
    if missing:
        raise ValueError(f"Données manquantes pour : {', '.join(missing)}")

    wide = df_long.pivot(index="date", columns="ticker", values=PRICE_FIELD)
    wide = wide[list(TICKERS)].dropna().sort_index()

    if wide.empty:
        raise ValueError("Aucune date commune aux 3 séries")
    return wide


def count_removed_dates(df_long: pd.DataFrame) -> int:
    return df_long["date"].nunique() - len(align_prices(df_long))
