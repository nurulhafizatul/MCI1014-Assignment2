
from pathlib import Path
import unittest
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "raw" / "sample_input.csv"

REQUIRED_COLUMNS = [
    "transaction_id",
    "date",
    "description",
    "amount",
    "payment_method",
    "category",
    "transaction_type"
]

ALLOWED_METHODS = ["Cash", "E-wallet", "Bank Transfer"]
ALLOWED_CATEGORIES = [
    "Food", "Transport", "Education",
    "Groceries", "Entertainment"
]
ALLOWED_TYPES = ["Expense", "Income"]


def check_unique_ids(df):
    if df["transaction_id"].duplicated().any():
        raise ValueError("Duplicate transaction IDs found.")
    return True


class TestDataQuality(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.df = pd.read_csv(DATA_FILE)

    # Test 1: Schema validation
    def test_01_schema(self):
        self.assertEqual(list(self.df.columns), REQUIRED_COLUMNS)

    # Test 2: Completeness validation
    def test_02_completeness(self):
        self.assertFalse(self.df[REQUIRED_COLUMNS].isnull().any().any())

    # Test 3: Uniqueness validation
    def test_03_unique_transaction_ids(self):
        self.assertTrue(check_unique_ids(self.df))

    # Test 4: Validity validation
    def test_04_valid_values(self):
        self.assertTrue(
            self.df["payment_method"].isin(ALLOWED_METHODS).all()
        )
        self.assertTrue(
            self.df["category"].isin(ALLOWED_CATEGORIES).all()
        )
        self.assertTrue(
            self.df["transaction_type"].isin(ALLOWED_TYPES).all()
        )
        self.assertTrue((self.df["amount"] > 0).all())

    # Test 5: Date validation
    def test_05_date_format(self):
        dates = pd.to_datetime(
            self.df["date"], format="%Y-%m-%d", errors="coerce"
        )
        self.assertFalse(dates.isnull().any())

    # Test 6: Distribution validation
    def test_06_category_distribution(self):
        self.assertGreaterEqual(
            self.df["category"].nunique(), 2
        )

    # Test 7: Domain and ethical validation
    def test_07_no_sensitive_columns(self):
        prohibited_columns = [
            "bank_account",
            "account_number",
            "password",
            "student_id",
            "phone_number"
        ]

        actual_columns = [
            column.lower() for column in self.df.columns
        ]

        for column in prohibited_columns:
            self.assertNotIn(column, actual_columns)

    # Controlled failure test
    def test_08_controlled_failure_duplicate_id(self):
        bad_data = self.df.copy()

        bad_data.loc[1, "transaction_id"] = (
            bad_data.loc[0, "transaction_id"]
        )

        with self.assertRaises(ValueError):
            check_unique_ids(bad_data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
