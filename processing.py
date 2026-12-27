# processing.py - Handles data cleaning and processing

import pandas as pd  # Work with tabular data


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing values and return a cleaned copy of the data."""
    # Work on a copy so the original data stays unchanged
    df = df.copy()

    # pandas reads Namibia's country code "NA" as a missing value, so restore it
    df.loc[df["Country"] == "Namibia", "Country_code"] = "NA"

    # Fill missing WHO regions with "Unknown"
    df["WHO_region"] = df["WHO_region"].fillna("Unknown")

    # Convert dates from text to real dates
    df["Date_reported"] = pd.to_datetime(df["Date_reported"])

    # A blank week means nothing was reported, so fill with 0
    num_cols = ["New_cases", "New_deaths"]
    df[num_cols] = df[num_cols].fillna(0).astype(int)

    return df
