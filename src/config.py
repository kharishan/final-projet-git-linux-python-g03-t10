"""Univers du projet : un indice de référence et deux instruments.

Les tickers canoniques sont les seuls utilisés dans le reste de l'application.
Les tickers des fournisseurs (Yahoo Finance, Bloomberg) restent dans ce module
et dans la couche src/data.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Asset:
    """Un actif suivi par MarketPulse."""

    role: str
    name: str
    canonical_ticker: str
    yahoo_ticker: str
    bloomberg_id: str
    exchange: str


BENCHMARK = Asset(
    role="benchmark",
    name="CAC 40",
    canonical_ticker="CAC40",
    yahoo_ticker="^FCHI",
    bloomberg_id="CAC Index",
    exchange="Euronext Paris",
)

INSTRUMENT_A = Asset(
    role="instrument",
    name="BNP Paribas",
    canonical_ticker="BNP",
    yahoo_ticker="BNP.PA",
    bloomberg_id="BNP FP Equity",
    exchange="Euronext Paris",
)

INSTRUMENT_B = Asset(
    role="instrument",
    name="Société Générale",
    canonical_ticker="GLE",
    yahoo_ticker="GLE.PA",
    bloomberg_id="GLE FP Equity",
    exchange="Euronext Paris",
)

UNIVERSE: tuple[Asset, ...] = (INSTRUMENT_A, INSTRUMENT_B, BENCHMARK)

CANONICAL_TICKERS: tuple[str, ...] = tuple(asset.canonical_ticker for asset in UNIVERSE)

# Colonnes du format canonique produit par la couche de données.
CANONICAL_COLUMNS: tuple[str, ...] = (
    "date",
    "ticker",
    "open",
    "high",
    "low",
    "close",
    "adj_close",
    "volume",
)

# Prix utilisé pour tous les calculs (rendements, base 100, comparaisons).
PRICE_FIELD = "adj_close"

# Historique cible : un an glissant.
HISTORY_PERIOD = "1y"
FREQUENCY = "1d"


def get_asset(canonical_ticker: str) -> Asset:
    """Renvoie l'actif correspondant à un ticker canonique."""
    for asset in UNIVERSE:
        if asset.canonical_ticker == canonical_ticker:
            return asset
    raise KeyError(f"Ticker inconnu : {canonical_ticker!r}. Attendu : {CANONICAL_TICKERS}")
