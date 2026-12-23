import pandas as pd
import yfinance as yf

from src.config import BENCHMARK, COLUMNS, INSTRUMENT_A, INSTRUMENT_B, INTERVAL, PERIOD

# noms Yahoo -> nos noms de colonnes
RENAME = {
    "Open": "open",
    "High": "high",
    "Low": "low",
    "Close": "close",
    "Adj Close": "adj_close",
    "Volume": "volume",
}


def to_long(raw, ticker):
    if raw.empty:
        raise ValueError(f"Aucune donnée Yahoo Finance pour {ticker}.")

    df = raw.rename(columns=RENAME)
    # on enlève le fuseau horaire
    df["date"] = df.index.tz_localize(None)
    df["ticker"] = ticker
    return df[list(COLUMNS)].reset_index(drop=True)


def fetch_yahoo():
    frames = []
    for asset in (BENCHMARK, INSTRUMENT_A, INSTRUMENT_B):
        # auto_adjust=False pour garder la colonne Adj Close
        raw = yf.Ticker(asset.yahoo_ticker).history(
            period=PERIOD, interval=INTERVAL, auto_adjust=False
        )
        frames.append(to_long(raw, asset.ticker))
    return pd.concat(frames, ignore_index=True)
