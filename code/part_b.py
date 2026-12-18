"""Part B: diagnose and test.

Run from the repository root:   python3 code/part_b.py
Needs Part A's clean_orders(). Writes outputs/part_b_results.txt and four CSV tables.
"""
import sys

sys.path.insert(0, ".")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from helpers import welch_test, fmt  # noqa: E402
from common import B_KEYS, write_results, write_csv  # noqa: E402
from part_a import clean_orders  # noqa: E402

MIN_ORDERS = 150   # guard for the cell table (no cell is removed on this data)
ALPHA = 0.05


def summarise(df, key_column):
    """One-key summary table, worst first (sorted by on_time_pct ascending)."""
    g = df.groupby(key_column)
    table = pd.DataFrame({
        "orders": g["on_time"].count(),
        "on_time_pct": g["on_time"].mean() * 100,
        "mean_delivery_min": g["delivery_min"].mean(),
    })
    return table.sort_values("on_time_pct")


def run_tests(df, bottleneck_cells):
    """Two Welch tests, H0: mean(a) >= mean(b), H1: mean(a) < mean(b); reject H0 when p < ALPHA."""
    in_bottleneck = df["cell"].isin(bottleneck_cells)

    # Test 1: orders NOT in the three bottleneck cells (a) versus orders in them (b).
    a1 = df.loc[~in_bottleneck, "delivery_min"]
    b1 = df.loc[in_bottleneck, "delivery_min"]
    m_a1, m_b1, t1, df1, p1 = welch_test(a1, b1)

    # Test 2: Thane orders (a) versus Powai orders (b).
    a2 = df.loc[df["cluster"] == "Thane", "delivery_min"]
    b2 = df.loc[df["cluster"] == "Powai", "delivery_min"]
    m_a2, m_b2, t2, df2, p2 = welch_test(a2, b2)

    return {
        "test1_mean_a": m_a1, "test1_mean_b": m_b1, "test1_t": t1, "test1_df": df1,
        "test1_p_one_tail": p1, "test1_reject_h0": bool(p1 < ALPHA),
        "test2_mean_a": m_a2, "test2_mean_b": m_b2, "test2_t": t2, "test2_df": df2,
        "test2_p_one_tail": p2, "test2_reject_h0": bool(p2 < ALPHA),
    }


if __name__ == "__main__":
    df, _ = clean_orders()

    # The combined key: cluster, space, pipe, space, band.
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell_table = summarise(df, "cell")
    cell_table = cell_table[cell_table["orders"] >= MIN_ORDERS]
    band_table = summarise(df, "band")
    category_table = summarise(df, "category")
    cluster_table = summarise(df, "cluster")

    bottleneck_cells = list(cell_table.index[:3])

    results = {"cells_with_150_or_more": len(cell_table)}
    for i in range(3):
        results[f"bottleneck_{i + 1}"] = cell_table.index[i]
        results[f"bottleneck_{i + 1}_on_time_pct"] = float(cell_table["on_time_pct"].iloc[i])
    results["fourth_lowest_cell"] = cell_table.index[3]
    results["fourth_lowest_on_time_pct"] = float(cell_table["on_time_pct"].iloc[3])
    results["lowest_band"] = band_table.index[0]
    results["lowest_band_on_time_pct"] = float(band_table["on_time_pct"].iloc[0])
    results["lowest_category"] = category_table.index[0]
    results["lowest_category_on_time_pct"] = float(category_table["on_time_pct"].iloc[0])
    results["lowest_cluster"] = cluster_table.index[0]
    results["lowest_cluster_on_time_pct"] = float(cluster_table["on_time_pct"].iloc[0])
    results["bottleneck_orders"] = int(df["cell"].isin(bottleneck_cells).sum())
    results.update(run_tests(df, bottleneck_cells))

    write_csv(cell_table, "outputs/part_b_cell_table.csv", "cell")
    write_csv(band_table, "outputs/part_b_band_table.csv", "band")
    write_csv(category_table, "outputs/part_b_category_table.csv", "category")
    write_csv(cluster_table, "outputs/part_b_cluster_table.csv", "cluster")
    write_results("outputs/part_b_results.txt", B_KEYS, results)
