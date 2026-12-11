"""Prepare credit-card transaction data for analysis and Power BI.

Example:
    python scripts/credit_card_fraud_cleaning.py --input raw_transactions.csv
"""

from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd


def parse_args():
    parser = ArgumentParser(description="Clean and prepare credit-card transaction data.")
    parser.add_argument(
        "--input",
        required=True,
        type=Path,
        help="Path to the original/raw transaction CSV file.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/credit_card_fraud_detection_POWERBI_ready.csv"),
        help="Path for the prepared CSV output.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    source_path = args.input.expanduser()
    output_path = args.output.expanduser()

    if not source_path.is_file():
        raise FileNotFoundError(f"Input CSV was not found: {source_path}")

    df = pd.read_csv(source_path)

    required_columns = {
        "transaction_datetime",
        "transaction_channel",
        "transaction_amount",
        "is_fraud",
        "browser",
    }
    missing_columns = sorted(required_columns.difference(df.columns))
    if missing_columns:
        raise ValueError(
            "The input CSV is missing required columns: "
            + ", ".join(missing_columns)
        )

    original_row_count = len(df)

    # Parse timestamps and derive consistent calendar fields.
    df["transaction_datetime"] = pd.to_datetime(
        df["transaction_datetime"], errors="coerce"
    )
    timestamp = df["transaction_datetime"]
    df["transaction_date"] = timestamp.dt.date
    df["transaction_year"] = timestamp.dt.year
    df["transaction_month_number"] = timestamp.dt.month
    df["transaction_month"] = timestamp.dt.strftime("%B")
    df["day_of_week_clean"] = timestamp.dt.day_name()
    df["is_weekend_clean"] = timestamp.dt.dayofweek.ge(5).astype("Int64")

    # Preserve the original target and add a human-readable label.
    fraud_target = pd.to_numeric(df["is_fraud"], errors="coerce")
    df["fraud_status"] = fraud_target.map(
        {0: "Legitimate", 1: "Fraud"}
    ).fillna("Unknown")

    # Keep missing browser values intact; add a separate review label.
    channel = df["transaction_channel"].astype("string").str.strip().str.lower()
    browser_missing = df["browser"].isna()
    not_applicable_channels = channel.isin(["atm", "in-store", "instore"])
    df["browser_data_status"] = np.select(
        [
            browser_missing & not_applicable_channels,
            browser_missing,
        ],
        [
            "Not applicable for this channel",
            "Missing - review",
        ],
        default="Available",
    )

    # Flag IQR-based amount outliers; do not remove or modify transactions.
    amounts = pd.to_numeric(df["transaction_amount"], errors="coerce")
    q1 = amounts.quantile(0.25)
    q3 = amounts.quantile(0.75)
    iqr = q3 - q1
    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr
    df["transaction_amount_outlier"] = (
        (amounts < lower_limit) | (amounts > upper_limit)
    ).astype("int8")

    # Keep records with invalid timestamps and make them easy to identify.
    df["date_parse_issue"] = timestamp.isna().astype("int8")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False, date_format="%Y-%m-%d %H:%M:%S")

    print("\nDATA PREPARATION COMPLETE")
    print(f"Input file: {source_path}")
    print(f"Output file: {output_path}")
    print(f"Rows and columns: {df.shape}")
    print(f"Rows retained: {len(df)} of {original_row_count}")
    print(f"Duplicate rows: {int(df.duplicated().sum())}")
    print(f"Missing browser values retained: {int(df['browser'].isna().sum())}")
    print(f"Unparseable timestamps: {int(df['date_parse_issue'].sum())}")
    print(
        "Potential amount outliers flagged: "
        f"{int(df['transaction_amount_outlier'].sum())}"
    )
    print(f"Fraud records: {int((fraud_target == 1).sum())}")
    print(f"Legitimate records: {int((fraud_target == 0).sum())}")


if __name__ == "__main__":
    main()
