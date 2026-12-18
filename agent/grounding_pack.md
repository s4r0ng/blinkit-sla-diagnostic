# Grounding pack

All facts come from my own committed outputs of Parts A to C. The data is synthetic.

## Grounding data (at least eight facts)

Each fact the assistant must treat as true, with its value copied from the committed output file named.

| Label | Fact | Value | Source file |
|---|---|---|---|
| F1 | Orders in the clean table; blank delivery times (266) and 60 duplicate rows were removed | 8734 orders | outputs/part_a_results.txt (rows_clean, blank_delivery_min, duplicate_rows) |
| F2 | On-time rate, orders delivered in 10 minutes or less, and the strict rate, under 10 minutes | 77.9025 percent and 65.0905 percent | outputs/part_a_results.txt (on_time_pct, on_time_pct_strict) |
| F3 | Worst cell: Andheri \| Evening | on_time_pct 8.2627 on 472 orders | outputs/part_b_results.txt, outputs/part_b_cell_table.csv |
| F4 | Second-worst cell: Koramangala \| Evening | on_time_pct 30.5785 on 484 orders | outputs/part_b_results.txt, outputs/part_b_cell_table.csv |
| F5 | Third-worst cell: Whitefield \| Lunch | on_time_pct 51.4986 on 367 orders | outputs/part_b_results.txt, outputs/part_b_cell_table.csv |
| F6 | Fourth-lowest cell, the first one outside the bottlenecks: Powai \| Evening | on_time_pct 70.1717 | outputs/part_b_results.txt (fourth_lowest_on_time_pct) |
| F7 | Lowest band, category and cluster | Evening 54.2256; Fruits & Vegetables 62.8239; Andheri 64.9351 (on_time_pct) | outputs/part_b_results.txt |
| F8 | Test 1: mean delivery time outside versus inside the three bottleneck cells; one-tailed p-value printed as 0.0000, so the difference is statistically significant at 0.05 | 8.1374 minutes versus 12.0907 minutes | outputs/part_b_results.txt (test1_*) |
| F9 | Test 2: Thane versus Powai mean delivery time; p-value 0.2697, so no significant difference was found (this does not prove they are equal) | 8.2602 minutes versus 8.3104 minutes | outputs/part_b_results.txt (test2_*) |
| F10 | Correlation between riders per open order and the evening peak; very high, so riders was dropped from the final model | -0.9607 | outputs/part_c_results.txt (corr_riders_evening_peak) |
| F11 | Final model, minutes added per unit: evening peak 2.5454; fruits and vegetables order 1.5656; each km of distance 2.0674; each item 0.3472 | R-squared 0.6790; n = 8734 | outputs/part_c_results.txt, outputs/part_c_regression.csv |
| F12 | Three fixes, estimated minutes saved over four weeks, largest first: shorter_radius_0_5km 9028.5037; evening_peak_capacity 7017.7456; fruits_veg_picking 2960.5123 | 9028.5037, 7017.7456, 2960.5123 minutes | outputs/part_c_results.txt (fix_rank_1 to fix_rank_3) |
| F13 | Andheri is the only cluster whose orders are slower than the model predicts by more than 0.5 minutes, so something specific to Andheri is missing from the model | mean residual 0.9345 minutes; next highest Koramangala 0.3145 | outputs/part_c_residual_by_cluster.csv |

## Decision guidelines (at least four)

1. Read a ranking from the worst cell up and only for cells with at least 150 orders; always write a cell as cluster, space, pipe, space, band and quote its on_time_pct with its orders.
2. A difference counts as real only when the one-tailed p-value is below 0.05; failing to reject is never proof that two things are equal, and a comparison between cells picked because they looked worst overstates the evidence (F8), so call it strong but not proof.
3. Coefficients and minutes saved are associations from observational data: write "cause unknown" for why, call the minutes "estimated", and never promise them.
4. Never recommend a fix on one number alone: pair its estimated minutes saved (F12) with the bottleneck evidence (F3 to F7), and when the recommended priority differs from the minutes ranking, say so and label it judgement.
5. When quoting an on-time rate, state that it counts 10 minutes or less and name the strict rate (F2) if the boundary matters.
6. If a cluster has a large residual (F13), say the model cannot explain it and recommend a local investigation before spending on it.
