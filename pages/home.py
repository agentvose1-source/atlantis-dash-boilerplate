import dash
from dash import html
import dash_bootstrap_components as dbc

from components.cards import AtlantisCard, AtlantisStatCard

dash.register_page(__name__, path="/")

layout = [
        # A top row of Stat Cards
        dbc.Row([
            dbc.Col(AtlantisStatCard("Total Revenue", "revenue-id"), width=4),
            dbc.Col(AtlantisStatCard("Active Trades", "trades-id"), width=4),
            dbc.Col(AtlantisStatCard("Portfolio Delta", "delta-id"), width=4),
        ]),

        # A larger Main Card holding generic text (or later, a graph!)
        dbc.Row([
            dbc.Col([
                AtlantisCard(
                    title="Live Options Chain",
                    children=[
                        html.P("This is a standard card. We can inject Dash DataTables or Plotly graphs right here via the children property!")
    ]
)
            ], width=12, className="mt-4")
        ])
    ]

