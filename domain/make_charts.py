import pandas as pd
import numpy as np
import plotly.graph_objects as go
from itertools import cycle

from constants import Config
from domain.aggregation import (
    group_drugs_by_shortage_status,
    group_drugs_by_delivery_method,
    group_drugs_by_manufacturer,
    group_drugs_by_therapeutic_category,
    group_drugs_by_shortage_reason,
)


class ChartMaker:
    def __init__(self, data: pd.DataFrame):
        self.df = data
        self.unavailable_drugs = data[
            data["availability"].isin(["Unavailable", "Limited Availability"])
        ]
        self.available_drugs = data[data["availability"] == "Available"]
        self.charts = {}

    def make_charts(self):
        self._current_shortage_status()
        self._drug_delivery_method()
        self._drugs_by_manufacturer()
        self.drugs_by_therapeutic_category()
        self._reasons_for_shortage()
        return self.charts

    def _current_shortage_status(self):
        """Produce a pie chart showing drugs per availability category."""
        drugs_by_shortage_status = group_drugs_by_shortage_status(self.df)
        fig = go.Figure(
            data=[
                go.Pie(
                    labels=drugs_by_shortage_status["availability"],
                    values=drugs_by_shortage_status["count"],
                    text=[f"{i} Drugs" for i in drugs_by_shortage_status["count"]],
                    textinfo="label+percent",
                    hoverinfo="label+text",
                    hovertemplate="<b>%{label}</b><br>%{value} drugs<extra></extra>",
                    hole=0.3,
                    marker=dict(
                        colors=[Config.BLUE, Config.PINK, Config.YELLOW, Config.GREY],
                        line=dict(color=Config.BLACK, width=1),
                    ),
                )
            ]
        )
        # add total count to centre of chart
        fig.update_layout(
            Config.CHART_LAYOUT,
            annotations=[
                dict(
                    text=f"<b>Total:<br>{drugs_by_shortage_status["count"].sum()} Drugs</b>",
                    x=0.5,
                    y=0.5,
                    showarrow=False,
                )
            ],
            hoverlabel=dict(font_family=Config.FONT_FAMILY),
        )
        self.charts.update({"current_shortage_status": fig})

    def _drug_delivery_method(self):
        """Produce a bar chart showing the number of unavailable drugs per delivery method"""
        unavailable_drugs_by_delivery_method = group_drugs_by_delivery_method(
            self.unavailable_drugs
        )
        fig = go.Figure(
            data=[
                go.Bar(
                    x=unavailable_drugs_by_delivery_method["drug_delivery_group"],
                    y=unavailable_drugs_by_delivery_method["count"],
                    hovertemplate="<b>%{x}</b><br>%{y} drugs<extra></extra>",
                    marker=dict(
                        cornerradius="20%",
                        color=Config.PALETTE,
                        line=dict(color=Config.BLACK, width=1),
                    ),
                )
            ]
        )
        fig.update_layout(
            Config.CHART_LAYOUT,
            xaxis={"categoryorder": "total descending"},
            yaxis=dict(title="Number of unavailable drugs"),
            hoverlabel=dict(font_family=Config.FONT_FAMILY),
        )
        fig.update_traces(texttemplate="%{y}", textposition="outside")
        self.charts.update({"drug_delivery_method": fig})

    def _drugs_by_manufacturer(self):
        drugs_by_manufacturer = group_drugs_by_manufacturer(self.df)
        # add line for 100% availability
        fig = go.Figure(
            data=[
                go.Scatter(
                    mode="lines",
                    x=[i for i in range(1, max(drugs_by_manufacturer["total"]))],
                    y=[i for i in range(1, max(drugs_by_manufacturer["total"]))],
                    line=dict(color=Config.GREEN, width=5),
                    opacity=0.5,
                    hoverinfo="skip",
                    name="100% availability",
                )
            ]
        )
        fig.add_trace(
            go.Scatter(
                x=drugs_by_manufacturer["total"],
                y=drugs_by_manufacturer["Available"],
                mode="markers",
                text=drugs_by_manufacturer["company_name"],
                marker=dict(
                    size=12,
                    color=drugs_by_manufacturer["% available"],
                    colorscale=[
                        [0.0, Config.PINK],
                        [0.5, Config.YELLOW],
                        [1.0, Config.GREEN],
                    ],
                    colorbar=dict(title="% Available", tickformat=".0%"),
                    showscale=True,
                    line=dict(color=Config.BLACK, width=1),
                ),
                hovertemplate="<b>%{text}</b><br>"
                + "%{x} Drugs produced<br>"
                + "%{y} Available<extra></extra>",
                name="Manufacturer",
            )
        )
        fig.update_layout(
            Config.CHART_LAYOUT,
            xaxis=dict(
                title="Total drugs produced by manufacturer",
                type="log",
            ),
            yaxis=dict(
                title="Drug availability",
                type="log",
            ),
            hoverlabel=dict(font_family=Config.FONT_FAMILY),
        )
        self.charts.update({"drugs_by_manufacturer": fig})

    def drugs_by_therapeutic_category(self):
        """Sunburst chart for the most affected organ systems"""
        drugs_by_therapeutic_category = group_drugs_by_therapeutic_category(self.unavailable_drugs)
        fig = go.Figure(
            go.Treemap(
                values=drugs_by_therapeutic_category["count"],
                labels=drugs_by_therapeutic_category["therapeutic_category"],
                parents=drugs_by_therapeutic_category["therapeutic_parent_category"],
                hovertemplate="<b>%{label}</b><br>%{value} drugs<extra></extra>",
                marker=dict(colors=drugs_by_therapeutic_category["color"]),
                branchvalues="total",
            )
        )
        fig.update_traces(root_color="rgba(0,0,0,0)")
        fig.update_layout(Config.CHART_LAYOUT, hoverlabel=dict(font_family=Config.FONT_FAMILY))
        self.charts.update({"drugs_by_therapeutic_category": fig})

    def _reasons_for_shortage(self):
        """Produce a bar chart showing the most common reasons for drug shortage."""
        drugs_by_shortage_reason = group_drugs_by_shortage_reason(self.unavailable_drugs)
        fig = go.Figure(
            data=[
                go.Bar(
                    x=drugs_by_shortage_reason["count"],
                    y=drugs_by_shortage_reason["shortage_reason"],
                    orientation='h',
                    hovertemplate="<b>%{y}</b><br>%{x} drugs<extra></extra>",
                    marker=dict(
                        cornerradius="20%",
                        color=Config.PALETTE,
                        line=dict(color=Config.BLACK, width=1),
                    ),
                )
            ]
        )
        fig.update_layout(
            Config.CHART_LAYOUT,
            yaxis={"categoryorder": "total ascending", "showticklabels": False},
            xaxis=dict(title="Number of unavailable drugs"),
            hoverlabel=dict(font_family=Config.FONT_FAMILY),
        )
        fig.update_traces(texttemplate="%{y}", textposition="outside")
        self.charts.update({"drugs_by_shortage_reason": fig})
