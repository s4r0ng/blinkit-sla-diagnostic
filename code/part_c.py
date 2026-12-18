"""Part C: explain and decide.

Run from the repository root:   python3 code/part_c.py
Needs Part A's clean_orders(). Writes outputs/part_c_results.txt, part_c_regression.csv and
part_c_residual_by_cluster.csv.
"""
import sys

sys.path.insert(0, ".")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from helpers import ols_report, fmt  # noqa: E402
from common import C_KEYS, write_results, write_csv  # noqa: E402
from part_a import clean_orders  # noqa: E402

ALL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg", "riders_per_open_order"]
FINAL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg"]  # riders dropped

def predict(row, table):
    """Final-model prediction for one order: intercept plus coefficient times value."""
    total = table.loc["intercept", "coef"]
    for term in FINAL_PREDICTORS:
        total += table.loc[term, "coef"] * row[term]
    return total


if __name__ == "__main__":
    df, a_results = clean_orders()   # a_results holds evening_peak_orders and fruits_veg_orders
    results = {}

    # 1. Double-counting check between predictors.
    corr = df[ALL_PREDICTORS].corr()
    results["corr_riders_evening_peak"] = float(corr.loc["riders_per_open_order", "evening_peak"])
    results["corr_items_distance"] = float(corr.loc["items", "distance_km"])

    # 2. Full model on all five predictors.
    full_table, full_r2, full_n = ols_report(df[ALL_PREDICTORS], df["delivery_min"])
    results["full_model_r2"] = float(full_r2)
    results["full_model_coef_evening_peak"] = float(full_table.loc["evening_peak", "coef"])
    results["full_model_coef_riders"] = float(full_table.loc["riders_per_open_order", "coef"])

    # 3. Final model: riders_per_open_order dropped.
    table, r2, n = ols_report(df[FINAL_PREDICTORS], df["delivery_min"])
    write_csv(table, "outputs/part_c_regression.csv", "term")
    results["model_n"] = int(n)
    results["model_r2"] = float(r2)
    for term in ["intercept"] + FINAL_PREDICTORS:
        results["coef_" + term] = float(table.loc[term, "coef"])
        results["p_" + term] = float(table.loc[term, "p_value"])

    # 4. Three fixes sized in estimated minutes saved (pinned formulas), ranked largest first.
    fixes = {
        "evening_peak_capacity": results["coef_evening_peak"] * a_results["evening_peak_orders"],
        "fruits_veg_picking": results["coef_fruits_veg"] * a_results["fruits_veg_orders"],
        "shorter_radius_0_5km": results["coef_distance_km"] * 0.5 * results["model_n"],
    }
    ranked = sorted(fixes.items(), key=lambda item: item[1], reverse=True)
    for i, (name, minutes) in enumerate(ranked, start=1):
        results[f"fix_rank_{i}"] = name
        results[f"fix_rank_{i}_minutes_saved"] = float(minutes)

    # 5. What the model misses: residual per order, then the mean per cluster.
    df["prediction"] = df.apply(predict, axis=1, table=table)
    df["residual"] = df["delivery_min"] - df["prediction"]
    residual_by_cluster = df.groupby("cluster")["residual"].mean().sort_values(ascending=False)
    write_csv(residual_by_cluster.to_frame("residual"), "outputs/part_c_residual_by_cluster.csv", "cluster")

    flagged = sorted(residual_by_cluster[residual_by_cluster > 0.5].index)
    results["clusters_flagged_residual_gt_0_5"] = "; ".join(flagged) if flagged else "none"
    results["top_residual_cluster"] = residual_by_cluster.index[0]
    results["top_residual_cluster_mean"] = float(residual_by_cluster.iloc[0])

    # 6. Results file in the brief's key order.
    write_results("outputs/part_c_results.txt", C_KEYS, results)
