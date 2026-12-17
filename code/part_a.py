"""Part A: frame the decision and build the data foundation.

Run from the repository root:   python3 code/part_a.py
Fingerprint only:               python3 code/part_a.py fingerprint

Writes: outputs/fingerprint.txt, outputs/part_a_results.txt
Parts B and C import clean_orders() from here, so all cleaning lives in that one function
and nothing is written at import time (file writing sits under the __main__ guard).
"""
import sys

sys.path.insert(0, ".")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt  # noqa: E402
from common import A_KEYS, write_results  # noqa: E402

RAW_PATH = "data/orders_raw.csv"

# Pinned lookup table from the brief (key = text after strip + lower).
CLUSTER_LOOKUP = {
    "andheri": "Andheri", "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala", "kormangala": "Koramangala",
    "whitefield": "Whitefield", "white field": "Whitefield",
    "hsr": "HSR Layout", "hsr layout": "HSR Layout",
}


def write_fingerprint(path="outputs/fingerprint.txt"):
    """Fingerprint lines of the RAW file. They must match the brief exactly."""
    raw = load_csv(RAW_PATH)
    lines = [
        f"orders_raw.csv rows = {len(raw)}",
        f"sum of items = {int(raw['items'].sum())}",
        f"sum of store_id = {int(raw['store_id'].sum())}",
    ]
    import os
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


def standardise_cluster(x):
    return CLUSTER_LOOKUP[x.strip().lower()]


def standardise_category(x):
    return x.strip().lower().replace(" and ", " & ").title()


def band_of(hour):
    if 6 <= hour <= 10:
        return "Morning"
    if 11 <= hour <= 14:
        return "Lunch"
    if 15 <= hour <= 18:
        return "Afternoon"
    if 19 <= hour <= 22:
        return "Evening"
    return None


def clean_orders(path=RAW_PATH):
    """Apply the pinned cleaning rules IN THE ORDER GIVEN. Return (clean_df, results_dict)."""
    results = {}

    # 1. Duplicates (keep first). duplicate_rows = rows REMOVED.
    raw = load_csv(path)
    df = drop_exact_duplicates(raw).copy()
    results["raw_rows"] = len(raw)
    results["rows_after_dedupe"] = len(df)
    results["duplicate_rows"] = results["raw_rows"] - results["rows_after_dedupe"]

    # 2. Defects counted on the de-duplicated table, before any replacement.
    results["blank_delivery_min"] = int(df["delivery_min"].isna().sum())
    results["impossible_delivery"] = int((df["delivery_min"] > 90).sum())
    results["impossible_distance"] = int((df["distance_km"] > 10).sum())
    results["distinct_cluster_spellings_before"] = count_distinct(df["cluster"])
    results["distinct_category_spellings_before"] = count_distinct(df["category"])

    # 3. Standardise text.
    df["cluster"] = df["cluster"].map(standardise_cluster)
    df["category"] = df["category"].map(standardise_category)
    results["distinct_cluster_after"] = count_distinct(df["cluster"])
    results["distinct_category_after"] = count_distinct(df["category"])

    # 4. Impossible values -> median of the valid values (both medians computed first).
    results["median_valid_delivery"] = float(df.loc[df["delivery_min"] <= 90, "delivery_min"].median())
    results["median_valid_distance"] = float(df.loc[df["distance_km"] <= 10, "distance_km"].median())
    df.loc[df["delivery_min"] > 90, "delivery_min"] = results["median_valid_delivery"]
    df.loc[df["distance_km"] > 10, "distance_km"] = results["median_valid_distance"]

    # 5. Drop rows with a blank delivery_min.
    df = df.dropna()
    results["rows_clean"] = len(df)

    # 6. Derived columns.
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(lambda ts: int(ts[11:13]))
    df["band"] = df["order_hour"].map(band_of)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    results["distinct_order_dates"] = count_distinct(df["order_date"])
    results["orders_mumbai"] = int((df["city"] == "Mumbai").sum())
    results["orders_bengaluru"] = int((df["city"] == "Bengaluru").sum())
    results["on_time_pct"] = float(df["on_time"].mean() * 100)
    results["on_time_pct_strict"] = float(df["on_time_strict"].mean() * 100)
    results["mean_delivery_min"] = float(df["delivery_min"].mean())
    results["median_delivery_min"] = float(df["delivery_min"].median())
    results["fruits_veg_orders"] = int(df["fruits_veg"].sum())
    results["evening_peak_orders"] = int(df["evening_peak"].sum())

    return df, results


if __name__ == "__main__":
    write_fingerprint()
    if "fingerprint" not in sys.argv[1:]:
        clean_df, results = clean_orders()
        write_results("outputs/part_a_results.txt", A_KEYS, results)
