from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).parent / "data"


def load_data() -> pd.DataFrame:
    """data folder ki pehli CSV file load karta hai."""
    csv_files = sorted(DATA_DIR.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError(f"Koi CSV file nahi mili: {DATA_DIR}")

    return pd.read_csv(csv_files[0])
