import dash
import dash_bootstrap_components as dbc
import pandas as pd
from dash import dcc, html, Input, Output

from raw.get_data import get_data
from raw.clean_data import DataCleaner
from domain.make_charts import ChartMaker


def run_app():
    records = get_data()
    dc = DataCleaner(records)
    processed_data = dc.clean_data()
    c = ChartMaker(processed_data)
    charts = c.make_charts()
    app = make_app(charts)
    app.run(debug=True)

def make_app(charts):
    output = AppOutput.get_output(charts)
    app = dash.Dash()
    app.layout = html.Div([dcc.Location(id="url"), AppOutput.SIDEBAR, AppOutput.CONTENT])
    AppOutput.register_callbacks(app, output)
    return app


if __name__ == "__main__":
    run_app()



