import pandas as pd

from constants import Config

def group_drugs_by_shortage_status(df: pd.DataFrame) -> pd.DataFrame:
    """Group the dataframe on shortage status"""
    drugs_by_shortage_status = df.groupby("availability").agg({"count": "sum"}).reset_index()
    return drugs_by_shortage_status

def group_drugs_by_delivery_method(df: pd.DataFrame) -> pd.DataFrame:
    """Map drug delivery methods to broader categories and group on the categories."""
    df["drug_delivery_group"] = df["openfda_route"].map(Config.DRUG_DELIVERY_MAPPING)
    drugs_by_delivery_method = df.groupby("drug_delivery_group").agg({"count": "sum"}).reset_index()
    return drugs_by_delivery_method

def group_drugs_by_manufacturer(df: pd.DataFrame) -> pd.DataFrame:
    """Group the dataframe on manufacturer"""
    drugs_by_manufacturer = df.groupby("company_name").agg({"count": "sum"}).reset_index()
    return drugs_by_manufacturer