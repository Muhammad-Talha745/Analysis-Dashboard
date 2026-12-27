import pandas as pd


def apply_filters(
    df: pd.DataFrame,
    regions=None,
    countries=None,
    start_date=None,
    end_date=None,
    top_n=None,
    top_by="New_cases",
    latest_only=False,
) -> pd.DataFrame:
    """Return the rows that match the filters. Any filter left empty is skipped."""
    # Selected WHO regions
    if regions:
        df = df[df["WHO_region"].isin(regions)]

    # Selected countries
    if countries:
        df = df[df["Country"].isin(countries)]

    # Date range (both dates included)
    if start_date is not None:
        df = df[df["Date_reported"] >= pd.Timestamp(start_date)]
    if end_date is not None:
        df = df[df["Date_reported"] <= pd.Timestamp(end_date)]

    # Countries with the highest total in the top_by column
    if top_n:
        top = df.groupby("Country")[top_by].sum().nlargest(top_n).index
        df = df[df["Country"].isin(top)]

    # Only the most recent week: one row per country
    if latest_only:
        df = df[df["Date_reported"] == df["Date_reported"].max()]

    return df
