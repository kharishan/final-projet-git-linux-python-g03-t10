"""Actifs suivis par MarketPulse : le CAC 40 et deux banques françaises."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Asset:
    role: str
    name: str
    ticker: str
    yahoo_ticker: str


BENCHMARK = Asset("benchmark", "CAC 40", "CAC40", "^FCHI")
INSTRUMENT_A = Asset("instrument", "BNP Paribas", "BNP", "BNP.PA")
INSTRUMENT_B = Asset("instrument", "Société Générale", "GLE", "GLE.PA")

ASSETS = (INSTRUMENT_A, INSTRUMENT_B, BENCHMARK)
TICKERS = tuple(asset.ticker for asset in ASSETS)

COLUMNS = ("date", "ticker", "open", "high", "low", "close", "adj_close", "volume")

# Cours ajusté des dividendes, utilisé pour tous les calculs
PRICE_FIELD = "adj_close"

PERIOD = "1y"
INTERVAL = "1d"


def get_asset(ticker: str) -> Asset:
    for asset in ASSETS:
        if asset.ticker == ticker:
            return asset
    raise KeyError(f"Ticker inconnu : {ticker}")
