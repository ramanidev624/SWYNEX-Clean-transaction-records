import sys
import pandas as pd
import numpy as np

def clean_transactions(input_path):
    required = ["order_id", "date", "region", "category", "quantity",
                "unit_price", "unit_cost", "returned"]
    df = pd.read_csv(input_path)
    if df.empty:
        raise ValueError("Input is empty; no output produced.")
    missing = set(required) - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    input_rows = len(df)
    dedup = df.drop_duplicates(keep="first").copy()
    duplicates_removed = input_rows - len(dedup)

    parsed_dates = pd.to_datetime(dedup["date"], format="%Y-%m-%d", errors="coerce")
    invalid_date = parsed_dates.isna()
    missing_price = dedup["unit_price"].isna()
    quarantine_mask = invalid_date | missing_price

    quarantine = dedup.loc[quarantine_mask].copy()
    quarantine["quarantine_reason"] = np.select(
        [invalid_date.loc[quarantine.index] & missing_price.loc[quarantine.index],
         invalid_date.loc[quarantine.index],
         missing_price.loc[quarantine.index]],
        ["invalid_date_and_missing_unit_price", "invalid_date", "missing_unit_price"],
        default="review"
    )

    clean = dedup.loc[~quarantine_mask].copy()
    clean["date"] = parsed_dates.loc[clean.index].dt.strftime("%Y-%m-%d")
    clean["category"] = clean["category"].astype(str).str.strip().str.title()
    clean["sales_amount"] = np.where(
        clean["returned"].eq(0),
        clean["quantity"] * clean["unit_price"],
        0.0
    ).round(2)

    clean.to_csv("retail-sales-clean.csv", index=False)
    quarantine.to_csv("retail-sales-quarantine.csv", index=False)

    log = pd.DataFrame([
        ["input_rows", input_rows],
        ["exact_duplicate_rows_removed", duplicates_removed],
        ["rows_after_exact_deduplication", len(dedup)],
        ["invalid_dates_after_deduplication", int(invalid_date.sum())],
        ["missing_unit_price_after_deduplication", int(missing_price.sum())],
        ["rows_quarantined", int(quarantine_mask.sum())],
        ["rows_accepted_to_clean_csv", len(clean)],
        ["remaining_duplicate_order_ids_in_clean_csv", int(clean["order_id"].duplicated().sum())]
    ], columns=["metric", "value"])
    log.to_csv("quality-log.csv", index=False)
    return clean, quarantine, log

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python clean_transactions.py retail-sales-raw.csv")
    clean_transactions(sys.argv[1])
