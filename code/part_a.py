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
    # TODO: strip spaces, lower-case, then look the result up in CLUSTER_LOOKUP.
    raise NotImplementedError


def standardise_category(x):
    # TODO: strip spaces, lower-case, replace the word "and" by "&", then .title().
    # Think about which order of these steps gives exactly 5 categories.
    raise NotImplementedError


def band_of(hour):
    # TODO: Morning 6-10, Lunch 11-14, Afternoon 15-18, Evening 19-22.
    raise NotImplementedError


def clean_orders(path=RAW_PATH):
    """Apply the pinned cleaning rules IN THE ORDER GIVEN. Return (clean_df, results_dict).

    results_dict must hold every key in common.A_KEYS.
    """
    results = {}

    # 1. Duplicates: read raw, count rows, drop_exact_duplicates (keeps first), count removed.
    #    duplicate_rows = raw_rows - rows_after_dedupe (rows REMOVED, not rows that have a twin).

    # 2. Count the defects on the DE-DUPLICATED table, BEFORE any replacement:
    #    blank delivery_min, delivery_min > 90, distance_km > 10,
    #    distinct spellings of cluster and category as they stand (count_distinct, no cleaning yet).

    # 3. Standardise text with .map(function): cluster, then category.
    #    After this there must be exactly 6 clusters and 5 categories. Use that as your self-check.

    # 4. Impossible values -> median of the VALID values of that column.
    #    Valid: delivery_min <= 90, distance_km <= 10. Blank cells stay blank here.
    #    Compute both medians on the de-duplicated table BEFORE replacing anything.

    # 5. Drop rows with a blank delivery_min (dropna). rows_clean = rows after this step.

    # 6. Derived columns: order_date (to_datetime + dt.normalize), order_hour (int from the TEXT
    #    of order_ts), band, on_time (<= 10), on_time_strict (< 10), fruits_veg, evening_peak.

    # Finally fill the remaining keys (counts as int, rates as float) and return.
    raise NotImplementedError("Part A cleaning is not written yet")


if __name__ == "__main__":
    write_fingerprint()
    if "fingerprint" not in sys.argv[1:]:
        clean_df, results = clean_orders()
        write_results("outputs/part_a_results.txt", A_KEYS, results)
