import dash
import dash_bootstrap_components as dbc
import pandas as pd
from dash import dcc, html, Input, Output

from raw.get_data import get_data
from raw.clean_data import DataCleaner
from domain.make_charts import make_charts

def main():
    records = get_data()
    charts = make_charts(records)


def run_app():
    records = get_data()
    dc = DataCleaner(records)
    processed_records = dc.clean_data()
    # calculation functions to output charts
    app = make_app(charts, pf)
    app.run(debug=True)

def make_app(charts, portfolio):
    output = AppOutput.get_output(charts)
    app = dash.Dash()
    app.layout = html.Div([dcc.Location(id="url"), AppOutput.SIDEBAR, AppOutput.CONTENT])
    AppOutput.register_callbacks(app, output, portfolio)
    return app


if __name__ == "__main__":
    run_app()



