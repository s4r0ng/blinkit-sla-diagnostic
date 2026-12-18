# Verification log

AI output is checked against my own numbers before it is trusted. Final accountability is mine. The guided reply is in agent/run_1.md and the baseline reply in agent/baseline_run.md.

## Claims checked (from the guided reply)

| # | Claim in the guided reply | File and value I checked it against | Verdict |
|---|---|---|---|
| 1 | Andheri \| Evening is the worst cell at 8.2627% on time across 472 orders | outputs/part_b_cell_table.csv: Andheri \| Evening, orders 472, on_time_pct 8.2627 | supported |
| 2 | Koramangala \| Evening is at 30.5785% across 484 orders | outputs/part_b_cell_table.csv: Koramangala \| Evening, orders 484, on_time_pct 30.5785 | supported |
| 3 | Whitefield \| Lunch is at 51.4986% across 367 orders | outputs/part_b_cell_table.csv: Whitefield \| Lunch, orders 367, on_time_pct 51.4986 | supported |
| 4 | The overall on-time rate is 77.9025% and the strict under-10-minute rate is 65.0905% | outputs/part_a_results.txt: on_time_pct = 77.9025, on_time_pct_strict = 65.0905 | supported |
| 5 | Fix 1 is to "shorten delivery radius to 0.5 km", saving 9028.5037 estimated minutes | outputs/part_c_results.txt: fix_rank_1 = shorter_radius_0_5km, fix_rank_1_minutes_saved = 9028.5037. The pinned formula is coef_distance_km x 0.5 x model_n, which sizes cutting the average distance BY 0.5 km, not to a 0.5 km radius | contradicted: the number is right, the fix it describes is wrong |
| 6 | Distance adds 2.0674 minutes per km | outputs/part_c_regression.csv: distance_km coef 2.0674 | supported |
| 7 | Fix 1 "addresses the distance-related delay pattern" | outputs/part_b_results.txt: the three bottleneck patterns are defined by cluster and time band (Andheri \| Evening, Koramangala \| Evening, Whitefield \| Lunch); Part B found no pattern defined by distance | unsupported |
| 8 | The evening fix saves 7017.7456 estimated minutes and targets the Evening band at 54.2256% | outputs/part_c_results.txt: fix_rank_2_minutes_saved = 7017.7456; outputs/part_b_results.txt: lowest_band = Evening, lowest_band_on_time_pct = 54.2256 | supported |
| 9 | The evening fix targets "both Mumbai and Bengaluru evening bottlenecks" | Not in the grounding pack, which never says which city a cluster is in. My own outputs agree: orders_mumbai = 4349 in outputs/part_a_results.txt equals Andheri 1463 + Powai 1437 + Thane 1449 in outputs/part_b_cluster_table.csv, so Andheri is in Mumbai and Koramangala in Bengaluru | supported by my outputs, but taken from outside the grounding pack |
| 10 | The fruits and vegetables fix saves 2960.5123 estimated minutes and the category is at 62.8239% | outputs/part_c_results.txt: fix_rank_3_minutes_saved = 2960.5123; outputs/part_b_results.txt: lowest_category_on_time_pct = 62.8239 | supported |
| 11 | Andheri has a mean residual of 0.9345 minutes that the model cannot explain | outputs/part_c_residual_by_cluster.csv: Andheri 0.9345, the only cluster above 0.5 | supported |

## Defects found across the two replies

1. Guided reply, wrong description of a fix: it calls fix 1 "shorten delivery radius to 0.5 km". The 9028.5037 estimated minutes size a cut of 0.5 km in the average delivery distance; a 0.5 km radius would be a far larger change that the model has not sized, so a director reading the reply literally would act on the wrong fix.
2. Guided reply, recommendation on one number alone: it labels its order "judgement", but the order is exactly the minutes-saved ranking (fix_rank_1 to fix_rank_3), and it puts the radius fix first with no bottleneck evidence behind it (claim 7), which breaks decision guideline 4 of the grounding pack. The bottleneck evidence points the other way: two of the three worst cells are evening cells, which is why docs/part_c_findings.md puts evening capacity first.
3. Guided reply, a fact not in the grounding pack: the cluster-to-city mapping in claim 9. It happens to be true in my data, but the assistant took it from outside the pack, which the specification forbids.
4. Baseline reply, numbers that cannot be checked against my outputs: it quotes outside figures (a Bernstein grid-coverage share of 21% against 76%, delays of 20 minutes to an hour, seven packers for 50 orders) from web searches, names none of my six clusters and quotes none of my numbers.
5. Baseline reply, a claim of cause where no data was shown: "Mumbai's immediate bottleneck is store throughput and workforce availability" rests on one news report, and my order data has no packer, staffing or batching fields, so none of its three fixes can be sized or tested with this data.

## Baseline versus guided, in three sentences

The grounding pack changed where every number came from: the guided reply quoted my own cells, rates, minutes saved and the Andheri residual with fact labels, while the baseline searched the web and quoted news figures about other localities that cannot be checked against my outputs. It also made the guided reply call the minutes estimated, write "cause unknown" and end with a caveat and a check, where the baseline stated causes as findings. It did not stop the guided reply from misdescribing the radius fix, ranking the fixes on minutes alone while calling that judgement, or adding a city fact from outside the pack, so every claim still had to be checked by hand.
