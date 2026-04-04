import dash
import pandas as pd

from raw.get_data import get_data
from raw.clean_data import DataCleaner
from domain.make_charts import ChartMaker
from output.app_output import AppOutput


def get_charts_and_data():
    records = get_data()
    dc = DataCleaner(records)
    processed_data = dc.clean_data()
    c = ChartMaker(processed_data)
    charts = c.make_charts()
    return charts, processed_data

# initialise app
app = dash.Dash(__name__)
app.title = "Drug Shortage Analysis"
server = app.server

# get charts
charts, data = get_charts_and_data()
app.layout = AppOutput.get_output(charts, data)

if __name__ == "__main__":
    app.run(debug=True)



