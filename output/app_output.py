import dash_bootstrap_components as dbc
import pandas as pd
from dash import dcc, html, dash_table
from dash.html import Div

from constants import Config


class AppOutput:

    @staticmethod
    def get_output(charts: dict, data: pd.DataFrame) -> Div:
        intro = html.Div(
            [
                html.H1("FDA Drug Shortage Dashboard"),
                html.P("Shivani Raja", className="subheading"),
                html.P(
                    "In the United States, drug shortages are defined as time periods when a drug's demand or "
                    "projected demand exceeds its supply. In 2023, drug shortages affected 18 percent of US citizens "
                    "(Beleche et al, 2024), amounting to 38.8 million individuals."),
                html.P("This dashboard analyses the current state of drug shortages in the United States, "
                       "leveraging data from the OpenFDA API Drug Shortages endpoint. Data represents a current "
                       "snapshot of drug shortages in the United States and is refreshed daily."
                ),
            ]
        )

        current_shortage_status = html.Div(
            [
                html.H2("Current Drug Shortage Status"),
                html.P("The latest status of drug shortages."),
                dcc.Graph(
                    figure=charts.get("current_shortage_status"),
                    config=Config.CHART_CONFIG,
                ),
            ],
            className="current-shortage-status chart",
        )

        drug_delivery_method = html.Div(
            [
                html.H2("Drug shortages by administration"),
                html.P(
                    "Which drug administration routes are most subject to shortages?"
                ),
                dcc.Graph(
                    figure=charts.get("drug_delivery_method"),
                    config=Config.CHART_CONFIG,
                ),
            ],
            className="drug-delivery-method chart",
        )

        drugs_by_manufacturer = html.Div(
            [
                html.H2("Drug shortages by manufacturer"),
                html.P(
                    "Which manufacturers have the highest % availability of drugs? Axes are log-adjusted to"
                    "account for large manufacturers. The 100% availability line is plotted in pale green for "
                    "reference."
                ),
                dcc.Graph(
                    figure=charts.get("drugs_by_manufacturer"),
                    config=Config.CHART_CONFIG,
                ),
            ],
            className="drugs-by-manufacturer chart",
        )

        drugs_by_therapeutic_category = html.Div(
            [
                html.H2("Drug shortages by therapeutic category"),
                html.P(
                    "Which organ systems/ drug targets are most at risk from drug shortages?"
                ),
                dcc.Graph(
                    figure=charts.get("drugs_by_therapeutic_category"),
                    config=Config.CHART_CONFIG,
                ),
            ],
            className="drugs-by-therapeutic-category chart",
        )

        drugs_by_shortage_reason = html.Div(
            [
                html.H2("Drug shortages by shortage reason"),
                html.P("What are the most frequent reasons for drug shortages?"),
                dcc.Graph(
                    figure=charts.get("drugs_by_shortage_reason"),
                    config=Config.CHART_CONFIG,
                ),
            ],
            className="drugs-by-shortage-reason chart",
        )

        footnote = html.Div(
            [
                html.Span("Data sourced from the OpenFDA API: "),
                html.A(
                    "https://open.fda.gov/apis/drug/drugshortages/",
                    href="https://open.fda.gov/apis/drug/drugshortages/",
                    target="_blank",
                ),
                html.Span(
                    ". Drugs with the status of 'Limited Availability' are assumed to be at risk of drug shortage. "
                    "Data used is at the package National Drug Code (NDC) level, providing granularity up to size and "
                    "packaging type. A drug may be in stock from one supplier but unavailable from another."
                ),
            ],
            className="footnote",
        )

        output_data = data[Config.OUTPUT_COLS]

        drug_browser = dash_table.DataTable(
            id="drug-table",
            columns=[{"name": i, "id": i} for i in output_data.columns],
            data=output_data.to_dict("records"),
            filter_action="native",
            sort_action="native",
            sort_mode="multi",
            page_action="native",
            page_size=20,
            style_table={"overflowX": "auto"},
            style_cell={
                "textAlign": "left",
                "padding": "5px",
                "font-family": Config.FONT_FAMILY,
                "font-weight": "200",
                "font-size": "14px",
                "backgroundColor": Config.TRANSPARENT,
            },
            style_header={"backgroundColor": Config.BLUE, "fontWeight": "700"},
            style_data={'border': f'1px solid {Config.CHART_LINE}'},
            style_data_conditional=[
                {
                    "if": {
                        "filter_query": '{availability} = "Unavailable"',
                        "column_id": "availability",
                    },
                    "backgroundColor": Config.PINK,
                    "color": Config.BLACK,
                },
                {
                    "if": {
                        "filter_query": '{availability} = "Limited Availability"',
                        "column_id": "availability",
                    },
                    "backgroundColor": Config.YELLOW,
                    "color": Config.BLACK,
                },
                {
                    "if": {
                        "filter_query": '{availability} = "Available"',
                        "column_id": "availability",
                    },
                    "backgroundColor": Config.GREEN,
                    "color": Config.BLACK,
                },
            ],
        )

        return html.Div(
            [
                intro,
                html.Div(
                    [current_shortage_status, drugs_by_shortage_reason],
                    className="chart-row",
                ),
                drugs_by_manufacturer,
                html.Div(
                    [drugs_by_therapeutic_category, drug_delivery_method],
                    className="chart-row",
                ),
                html.Div(
                    [html.H2("Browse all drugs"), drug_browser], className="chart"
                ),
                footnote,
            ]
        )
