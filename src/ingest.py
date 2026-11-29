
from pathlib import Path
import pandas as pd

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

# Raw dataset location
RAW_FILE = BASE_DIR / "data" / "raw" / "sample_input.csv"

# Required columns
REQUIRED_COLUMNS = [
    "transaction_id",
    "date",
    "description",
    "amount",
    "payment_method",
    "category",
    "transaction_type"
]


def ingest_data():
    """Read and validate the raw transaction dataset."""

    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Raw dataset not found: {RAW_FILE}"
        )

    # Read raw CSV without modifying the source
    df = pd.read_csv(RAW_FILE)

    if df.empty:
        raise ValueError("The raw dataset is empty.")

    # Check required columns
    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    print("DATA INGESTION SUCCESSFUL")
    print("-------------------------")
    print(f"Source file: {RAW_FILE.name}")
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")
    print("Raw data preserved: YES")

    return df


if __name__ == "__main__":
    ingest_data()
