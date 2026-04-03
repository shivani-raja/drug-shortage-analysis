import pandas as pd
import plotly.graph_objects as go

from constants import Config
from domain.aggregation import group_drugs_by_shortage_status, group_drugs_by_delivery_method, group_drugs_by_manufacturer

class ChartMaker:
    def __init__(self, data: pd.DataFrame):
        self.df = data
        self.unavailable_drugs = data[data["availability"].isin(["Unavailable", "Limited Availability"])]
        self.available_drugs = data[data["availability"] == "Available"]
        self.charts = {}

    def make_charts(self):
        self._current_shortage_status()
        self._drug_delivery_method()
        self._drugs_by_manufacturer()
        return self.charts

    def _current_shortage_status(self):
        """Produce a pie chart showing drugs per availability category."""
        drugs_by_shortage_status = group_drugs_by_shortage_status(self.df)
        fig = go.Figure(
            data=[
                go.Pie(
                    labels=drugs_by_shortage_status["availability"],
                    values=drugs_by_shortage_status["count"],
                    textinfo="label+percent",
                    hole=0.3,
                )
            ]
        )
        fig.update_layout(template=Config.TEMPLATE)
        self.charts.update({"current_shortage_status": fig})

    def _drug_delivery_method(self):
        """Produce a bar chart showing the number of unavailable drugs per delivery method"""
        unavailable_drugs_by_delivery_method = group_drugs_by_delivery_method(self.unavailable_drugs)
        fig = go.Figure(
            data=[
                go.Bar(
                    x=unavailable_drugs_by_delivery_method["drug_delivery_group"],
                    y=unavailable_drugs_by_delivery_method["count"],
                )
            ]
        )
        fig.update_layout(template=Config.TEMPLATE, xaxis={'categoryorder': 'total descending'})
        self.charts.update({"drug_delivery_method": fig})

    def _drugs_by_manufacturer(self):
        worst_manufacturers = group_drugs_by_manufacturer(self.unavailable_drugs)
        best_manufacturers = group_drugs_by_manufacturer(self.available_drugs)
        pass