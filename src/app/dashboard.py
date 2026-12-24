"""Dashboard Dash, à lancer avec : python -m src.app.dashboard"""

import pandas as pd
import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.analytics.metrics import base_100, cumulative_performance, spread_vs_benchmark
from src.config import BENCHMARK, INSTRUMENT_A, INSTRUMENT_B, get_asset
from src.data.align import align_prices, count_removed_dates
from src.data.yahoo import fetch_yahoo

MONTHS = {"1M": 1, "3M": 3, "6M": 6, "1A": 12}
COLORS = {"BNP": "#00915a", "GLE": "#e2001a", "CAC40": "#1f3b73"}
STYLE = {
    "maxWidth": "1000px",
    "margin": "auto",
    "fontFamily": "sans-serif",
    "textAlign": "center",
}


def load_prices():
    try:
        df = fetch_yahoo()
        prices = align_prices(df)
    except ValueError as error:
        return None, 0, str(error)
    except Exception as error:
        # yfinance peut lever beaucoup d'erreurs différentes (réseau, format...)
        print(f"Yahoo Finance indisponible : {error}")
        return None, 0, "Yahoo Finance ne répond pas, réessayez plus tard."
    return prices, count_removed_dates(df), ""


def filter_period(prices, period):
    start = prices.index[-1] - pd.DateOffset(months=MONTHS[period])
    return prices[prices.index >= start]


def make_figure(prices):
    figure = go.Figure()
    for ticker, values in base_100(prices).items():
        figure.add_scatter(
            x=values.index,
            y=values,
            name=get_asset(ticker).name,
            line_color=COLORS[ticker],
        )
    figure.update_layout(
        title="Évolution en base 100",
        xaxis_title="Date",
        yaxis_title="Base 100",
        hovermode="x unified",
        template="plotly_white",
    )
    return figure


def make_table(prices):
    performance = cumulative_performance(prices)
    spread = spread_vs_benchmark(performance)
    rows = []
    for ticker in performance.index:
        ecart = f"{spread[ticker]:+.2f} pts" if ticker in spread else "-"
        rows.append(
            html.Tr(
                [
                    html.Td(get_asset(ticker).name),
                    html.Td(f"{performance[ticker]:+.2f} %"),
                    html.Td(ecart),
                ]
            )
        )
    header = html.Tr([html.Th("Actif"), html.Th("Performance"), html.Th("Écart au CAC 40")])
    return html.Table([html.Thead(header), html.Tbody(rows)], style={"width": "100%"})


def describe(prices, removed):
    start, end = prices.index[0], prices.index[-1]
    return (
        f"Source : Yahoo Finance | Du {start:%d/%m/%Y} au {end:%d/%m/%Y} | "
        f"Fréquence : journalière | Dates enlevées : {removed}"
    )


def create_app(prices, removed, message):
    app = Dash(__name__, title="MarketPulse")
    title = html.H1(f"{INSTRUMENT_A.name} et {INSTRUMENT_B.name} vs {BENCHMARK.name}")

    # pas de graphique si on n'a pas les données
    if message:
        app.layout = html.Div([title, html.P(message)], style=STYLE)
        return app

    app.layout = html.Div(
        [
            title,
            html.P(id="infos"),
            dcc.RadioItems(list(MONTHS), "1A", id="period", inline=True),
            dcc.Graph(id="graph"),
            html.Div(id="table"),
        ],
        style=STYLE,
    )

    @app.callback(
        Output("infos", "children"),
        Output("graph", "figure"),
        Output("table", "children"),
        Input("period", "value"),
    )
    def update(period):
        selected = filter_period(prices, period)
        return describe(selected, removed), make_figure(selected), make_table(selected)

    return app


if __name__ == "__main__":
    create_app(*load_prices()).run()
