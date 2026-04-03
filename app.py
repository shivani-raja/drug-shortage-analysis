import dash
import dash_bootstrap_components as dbc
import pandas as pd
from dash import dcc, html, Input, Output

from raw.get_data import get_data
from raw.clean_data import DataCleaner
from domain.make_charts import ChartMaker
from output.app_output import AppOutput


def run_app():
    records = get_data()
    dc = DataCleaner(records)
    processed_data = dc.clean_data()
    c = ChartMaker(processed_data)
    charts = c.make_charts()
    app = make_app(charts, processed_data)
    app.run(debug=True)

def make_app(charts: dict, data: pd.DataFrame) -> dash.Dash:
    app = dash.Dash()
    app.layout = AppOutput.get_output(charts, data)
    return app


if __name__ == "__main__":
    run_app()



