from pathlib import Path

import pandas as pd
import pytest

from src.config import COLUMNS, TICKERS
from src.data.loader import load_prices_csv

SAMPLE = Path(__file__).parent.parent / "data" / "sample" / "prices.csv"


def test_colonnes_et_tickers():
    df = load_prices_csv(SAMPLE)
    assert tuple(df.columns) == COLUMNS
    assert set(df["ticker"]) == set(TICKERS)


def test_dates_converties():
    df = load_prices_csv(SAMPLE)
    assert pd.api.types.is_datetime64_any_dtype(df["date"])


def test_bnp_manque_une_date():
    df = load_prices_csv(SAMPLE)
    dates_bnp = set(df[df["ticker"] == "BNP"]["date"])
    dates_cac = set(df[df["ticker"] == "CAC40"]["date"])
    assert dates_cac - dates_bnp == {pd.Timestamp("2026-01-08")}


def test_colonne_manquante(tmp_path):
    path = tmp_path / "prices.csv"
    pd.read_csv(SAMPLE).drop(columns="adj_close").to_csv(path, index=False)
    with pytest.raises(ValueError, match="adj_close"):
        load_prices_csv(path)


def test_fichier_sans_ligne(tmp_path):
    path = tmp_path / "prices.csv"
    path.write_text(",".join(COLUMNS) + "\n")
    with pytest.raises(ValueError, match="aucune ligne"):
        load_prices_csv(path)


def test_fichier_vide(tmp_path):
    path = tmp_path / "prices.csv"
    path.write_text("")
    with pytest.raises(ValueError, match="vide"):
        load_prices_csv(path)
