"""Chargement des prix depuis un fichier CSV."""

from pathlib import Path

import pandas as pd

from src.config import COLUMNS


def load_prices_csv(path: str | Path) -> pd.DataFrame:
    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        raise ValueError(f"Le fichier {path} est vide") from None

    missing = [column for column in COLUMNS if column not in df.columns]
    if missing:
        raise ValueError(f"Colonnes manquantes dans {path} : {', '.join(missing)}")

    if df.empty:
        raise ValueError(f"Le fichier {path} ne contient aucune ligne")

    df["date"] = pd.to_datetime(df["date"])
    return df[list(COLUMNS)]
