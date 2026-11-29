
from pathlib import Path
import pandas as pd

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = BASE_DIR / "data" / "raw" / "sample_input.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = PROCESSED_DIR / "controlled_dataset.csv"

# Allowed values
ALLOWED_METHODS = [
    "Cash",
    "E-wallet",
    "Bank Transfer"
]

ALLOWED_CATEGORIES = [
    "Food",
    "Transport",
    "Education",
    "Groceries",
    "Entertainment"
]

REQUIRED_COLUMNS = [
    "transaction_id",
    "date",
    "description",
    "amount",
    "payment_method",
    "category",
    "transaction_type"
]


def preprocess_data():

    # Read raw dataset
    if not RAW_FILE.exists():
        raise FileNotFoundError("Raw dataset not found.")

    df = pd.read_csv(RAW_FILE)

    # Validate required columns
    if list(df.columns) != REQUIRED_COLUMNS:
        raise ValueError("Dataset columns do not match the data contract.")

    # Remove unnecessary spaces in text fields
    text_columns = [
        "transaction_id",
        "description",
        "payment_method",
        "category",
        "transaction_type"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # Convert data types
    df["date"] = pd.to_datetime(
        df["date"],
        format="%Y-%m-%d",
        errors="raise"
    )

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="raise"
    )

    # Check missing values
    if df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Missing values detected.")

    # Check unique transaction IDs
    if df["transaction_id"].duplicated().any():
        raise ValueError("Duplicate transaction IDs detected.")

    # Check positive transaction amounts
    if (df["amount"] <= 0).any():
        raise ValueError("Transaction amount must be positive.")

    # Check payment methods
    if not df["payment_method"].isin(ALLOWED_METHODS).all():
        raise ValueError("Invalid payment method detected.")

    # Check transaction categories
    if not df["category"].isin(ALLOWED_CATEGORIES).all():
        raise ValueError("Invalid category detected.")

    # Check transaction type
    if not df["transaction_type"].isin(
        ["Expense", "Income"]
    ).all():
        raise ValueError("Invalid transaction type detected.")

    # Sort transactions by date and ID
    df = df.sort_values(
        ["date", "transaction_id"]
    ).reset_index(drop=True)

    # Save processed dataset
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        date_format="%Y-%m-%d"
    )

    print("DATA PREPROCESSING SUCCESSFUL")
    print("------------------------------")
    print(f"Input records: {len(pd.read_csv(RAW_FILE))}")
    print(f"Output records: {len(df)}")
    print(f"Output file: {OUTPUT_FILE}")
    print("Data validation: PASSED")


if __name__ == "__main__":
    preprocess_data()
