import pandas as pd
import plotly.graph_objects as go

from constants import Config


class ChartMaker:
    def __init__(self, data: pd.DataFrame):
        self.df = data
        self.charts = {}

    def make_charts(self):
        self._current_shortage_status()
        return self.charts

    def _current_shortage_status(self):
        fig = go.Figure(
            data=[
                go.Pie(
                    labels=self.df["availability"],
                    values=self.df["count"],
                    textinfo="label+percent",
                    hole=0.3,
                )
            ]
        )
        self.charts.update({"current_shortage_status": fig})

    def _drug_delivery_method(self):
        # map to broader category
        self.df["drug_delivery_group"] = self.df["openfda_route"].map(
            Config.DRUG_DELIVERY_MAPPING
        )
        # group values on drug_delivery_group
        df_sunburst = (
            self.df.groupby(["drug_delivery_group", "openfda_route"])
            .agg({"count": "sum"})
            .reset_index()
        )

        fig = go.Figure(
            go.Sunburst(
                labels=df_sunburst["openfda_route"],
                parents=df_sunburst["drug_delivery_group"],
                values=df_sunburst["count"],
            )
        )
        self.charts.update({"drug_delivery_method": fig})
