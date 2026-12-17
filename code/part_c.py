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

if __name__ == "__main__":
    df, a_results = clean_orders()   # a_results holds evening_peak_orders and fruits_veg_orders

    # TODO 1: corr = df[ALL_PREDICTORS].corr(); record corr_riders_evening_peak and corr_items_distance.
    #         |corr| > 0.70 means two predictors carry nearly the same information.
    # TODO 2: full model: ols_report(df[ALL_PREDICTORS], df["delivery_min"]) -> (table, r2, n).
    #         Record full_model_r2, full_model_coef_evening_peak, full_model_coef_riders.
    # TODO 3: final model on FINAL_PREDICTORS. Write the table to outputs/part_c_regression.csv
    #         (header term,coef,std_err,t,p_value; rows intercept, items, distance_km, evening_peak,
    #         fruits_veg in that order). Record model_n, model_r2, coef_<term> and p_<term>.
    # TODO 4: size the three fixes (pinned formulas, estimated minutes saved over the four weeks):
    #           evening_peak_capacity = coef_evening_peak * evening_peak_orders
    #           fruits_veg_picking    = coef_fruits_veg   * fruits_veg_orders
    #           shorter_radius_0_5km  = coef_distance_km  * 0.5 * model_n
    #         rank largest first -> fix_rank_1..3 and fix_rank_k_minutes_saved.
    # TODO 5: for every clean order: prediction (intercept + coef * value) with the FINAL model
    #         (df.apply(function, axis=1)), residual = delivery_min - prediction.
    #         Mean residual per cluster (groupby('cluster')), sorted DESCENDING, to
    #         outputs/part_c_residual_by_cluster.csv (header cluster,residual).
    #         Flag clusters with mean residual above +0.5 minutes: names joined as "A; B"
    #         in alphabetical order, or "none". Record top_residual_cluster and its mean.
    # TODO 6: write_results("outputs/part_c_results.txt", C_KEYS, results)
    raise NotImplementedError("Part C is not written yet")
