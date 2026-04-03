import pandas as pd

from constants import Config
from utils import hex_to_rgba


def group_drugs_by_shortage_status(df: pd.DataFrame) -> pd.DataFrame:
    """Group the dataframe on shortage status"""
    drugs_by_shortage_status = (
        df.groupby("availability").agg({"count": "sum"}).reset_index()
    )
    return drugs_by_shortage_status


def group_drugs_by_delivery_method(df: pd.DataFrame) -> pd.DataFrame:
    """Map drug delivery methods to broader categories and group on the categories."""
    df["drug_delivery_group"] = df["openfda_route"].map(Config.DRUG_DELIVERY_MAPPING)
    drugs_by_delivery_method = (
        df.groupby("drug_delivery_group").agg({"count": "sum"}).reset_index()
    )
    return drugs_by_delivery_method


def group_drugs_by_manufacturer(df: pd.DataFrame) -> pd.DataFrame:
    """Group the dataframe on manufacturer and availability status"""
    # assume drugs with limited availability are also subject to shortages, and drop information pending
    df["availability"] = df["availability"].replace(
        "Limited Availability", "Unavailable"
    )
    df = df[df["availability"] != "Information pending"]
    drugs_by_manufacturer = pd.pivot_table(
        df,
        index="company_name",
        columns="availability",
        values="count",
        aggfunc="sum",
        fill_value=0,
    ).reset_index()
    drugs_by_manufacturer_full = _calculate_availability_ratios(drugs_by_manufacturer)
    return drugs_by_manufacturer_full


def _calculate_availability_ratios(df: pd.DataFrame) -> pd.DataFrame:
    """Determine what % drugs are available/unavailable per manufacturer"""
    df["total"] = df["Unavailable"] + df["Available"]
    df["% available"] = df["Available"] / df["total"]
    df["% unavailable"] = df["Unavailable"] / df["total"]

    return df


def group_drugs_by_therapeutic_category(df: pd.DataFrame) -> pd.DataFrame:
    """Group drugs by therapeutic category and map to parent categories"""
    df_grouped = (
        df.groupby("therapeutic_category", as_index=False)["count"].sum()
    )
    df_grouped["therapeutic_parent_category"] = df_grouped["therapeutic_category"].map(
        Config.THERAPEUTIC_PARENT_MAPPING
    )

    # create parent rows
    parent_rows = (
        df_grouped.groupby("therapeutic_parent_category", as_index=False)["count"].sum()
        .rename(columns={"therapeutic_parent_category": "therapeutic_category"})
    )
    parent_rows["therapeutic_parent_category"] = "Total"

    # remove child rows where parent == child
    df_grouped = df_grouped[
        df_grouped["therapeutic_category"] != df_grouped["therapeutic_parent_category"]
    ]

    # create a total row
    total_row = pd.DataFrame({
        "therapeutic_category": ["Total"],
        "therapeutic_parent_category": [None],
        "count": [parent_rows["count"].sum()]
    })
    # concat
    combined = pd.concat([df_grouped, parent_rows, total_row], ignore_index=True)
    combined_with_colors = _assign_category_colors(combined)
    return combined_with_colors

def _assign_category_colors(df: pd.DataFrame) -> pd.DataFrame:
    """Assign correct colors to the df based on parent/child relationships."""
    # assign colors based on parent category
    df["color"] = df["therapeutic_category"].map(Config.THERAPEUTIC_COLOR_MAPPING)

    # for the parent category we set opacity to 0.6
    df["color"] = df["color"].apply(lambda x: hex_to_rgba(x, opacity=0.6))

    # map children to same color as parent category
    mask_children = df["therapeutic_parent_category"].notna() & df["color"].isna()
    df.loc[mask_children, "color"] = df.loc[mask_children, "therapeutic_parent_category"].map(
        Config.THERAPEUTIC_COLOR_MAPPING)

    # set total background to transparent
    df.loc[df["therapeutic_category"] == "Total", "color"] = Config.TRANSPARENT

    # randomly assign the rest
    missing_colors = df["color"].isna()
    colors_to_add = [Config.PALETTE2[i % len(Config.PALETTE2)] for i in range(len(df[missing_colors]))]
    df.loc[missing_colors, "color"] = colors_to_add
    return df


def group_drugs_by_shortage_reason(df: pd.DataFrame) -> pd.DataFrame:
    """Group the dataframe on shortage reason"""
    drugs_by_shortage_reason = (
        df.groupby("shortage_reason").agg({"count": "sum"}).reset_index()
    )
    return drugs_by_shortage_reason
