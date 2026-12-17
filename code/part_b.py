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
    """One-key summary table, worst first.

    Return a DataFrame indexed by `key_column` with columns:
        orders             count of rows
        on_time_pct        mean(on_time) * 100
        mean_delivery_min  mean of delivery_min
    sorted by on_time_pct ASCENDING.

    Hint from the brief: groupby on ONE column at a time; wrap several groupby results in
    pd.DataFrame({"orders": s1, "on_time_pct": s2, ...}); they share the group key as index.
    """
    # TODO
    raise NotImplementedError


def run_tests(df, bottleneck_cells):
    """Two Welch tests with welch_test(a, b); H0: mean(a) >= mean(b), H1: mean(a) < mean(b).

    Test 1: a = delivery_min of orders NOT in the three bottleneck cells,
            b = delivery_min of orders IN them.
    Test 2: a = delivery_min of Thane orders, b = delivery_min of Powai orders.
    reject H0 only when p_one_tail < 0.05 (yes / no).
    """
    # TODO
    raise NotImplementedError


if __name__ == "__main__":
    df, _ = clean_orders()

    # TODO 1: derived key column  df["cell"] = cluster + ' | ' + band   (space, pipe, space)
    # TODO 2: build the four tables with summarise(): cell, band, category, cluster.
    #         Cell table keeps only cells with at least MIN_ORDERS orders.
    # TODO 3: the three bottleneck cells are the top three rows of the cell table.
    #         Also record the fourth-lowest cell and the lowest band, category and cluster.
    # TODO 4: bottleneck_orders = number of clean orders inside the three bottleneck cells.
    # TODO 5: run_tests(...) and collect the test1_* and test2_* keys.
    # TODO 6: write_csv(table, "outputs/part_b_cell_table.csv", "cell") ... for the four tables
    #         header must be exactly: <key>,orders,on_time_pct,mean_delivery_min
    # TODO 7: write_results("outputs/part_b_results.txt", B_KEYS, results)
    raise NotImplementedError("Part B is not written yet")
