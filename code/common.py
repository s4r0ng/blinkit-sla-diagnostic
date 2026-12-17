"""Shared constants and writers for Parts A, B and C.

Not graded. The brief allows shared helper files inside code/.
It only holds the key order printed in the brief and two small writers, so that a typo
in a key name or a CSV call cannot silently cost marks. All analysis logic lives in
part_a.py, part_b.py and part_c.py.
"""
import os
import sys

sys.path.insert(0, ".")

from helpers import fmt  # noqa: E402  (provided helper, committed verbatim)

# Key order for each results file, exactly as printed in the brief.
A_KEYS = [
    "raw_rows", "duplicate_rows", "rows_after_dedupe", "blank_delivery_min",
    "impossible_delivery", "impossible_distance",
    "distinct_cluster_spellings_before", "distinct_category_spellings_before",
    "distinct_cluster_after", "distinct_category_after",
    "median_valid_delivery", "median_valid_distance", "rows_clean",
    "distinct_order_dates", "orders_mumbai", "orders_bengaluru",
    "on_time_pct", "on_time_pct_strict", "mean_delivery_min", "median_delivery_min",
    "fruits_veg_orders", "evening_peak_orders",
]

B_KEYS = [
    "cells_with_150_or_more",
    "bottleneck_1", "bottleneck_1_on_time_pct",
    "bottleneck_2", "bottleneck_2_on_time_pct",
    "bottleneck_3", "bottleneck_3_on_time_pct",
    "fourth_lowest_cell", "fourth_lowest_on_time_pct",
    "lowest_band", "lowest_band_on_time_pct",
    "lowest_category", "lowest_category_on_time_pct",
    "lowest_cluster", "lowest_cluster_on_time_pct",
    "bottleneck_orders",
    "test1_mean_a", "test1_mean_b", "test1_t", "test1_df", "test1_p_one_tail", "test1_reject_h0",
    "test2_mean_a", "test2_mean_b", "test2_t", "test2_df", "test2_p_one_tail", "test2_reject_h0",
]

C_KEYS = [
    "corr_riders_evening_peak", "corr_items_distance",
    "full_model_r2", "full_model_coef_evening_peak", "full_model_coef_riders",
    "model_n", "model_r2",
    "coef_intercept", "p_intercept",
    "coef_items", "p_items",
    "coef_distance_km", "p_distance_km",
    "coef_evening_peak", "p_evening_peak",
    "coef_fruits_veg", "p_fruits_veg",
    "fix_rank_1", "fix_rank_1_minutes_saved",
    "fix_rank_2", "fix_rank_2_minutes_saved",
    "fix_rank_3", "fix_rank_3_minutes_saved",
    "clusters_flagged_residual_gt_0_5",
    "top_residual_cluster", "top_residual_cluster_mean",
]


def write_results(path, keys, values):
    """Write `key = value` lines in the exact key order, formatting with the provided fmt().

    `values` is a dict. Fails loudly if a key is missing or misspelled, which is the
    mistake that scores zero for that key.
    """
    missing = [k for k in keys if k not in values]
    extra = [k for k in values if k not in keys]
    if missing or extra:
        raise ValueError(f"results keys do not match the brief. missing={missing} unexpected={extra}")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        for k in keys:
            f.write(f"{k} = {fmt(values[k])}\n")
    print(f"wrote {path} ({len(keys)} keys)")


def write_csv(table, path, key_name=None):
    """Write a table exactly as the brief pins it.

    key_name given  -> the key is the index: to_csv(path, index_label=key_name, float_format="%.4f")
    key_name is None -> the key is already a column: to_csv(path, index=False, float_format="%.4f")
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if key_name:
        table.to_csv(path, index_label=key_name, float_format="%.4f")
    else:
        table.to_csv(path, index=False, float_format="%.4f")
    print(f"wrote {path} ({len(table)} rows)")
