# Chart specification

Three charts that would carry the decision. Nothing is drawn or submitted as a picture. Every table of values is copied from outputs/. The palette everywhere is the colour-blind-friendly Okabe-Ito set: grey for ordinary values, orange (#E69F00) for what needs action, blue (#0072B2) for the opposite side; no rainbow.

## Chart 1: Where the 10-minute promise breaks

- Question it answers: which cluster and time-band cells have the lowest on-time rate, and how far the three bottleneck cells sit from the rest?
- Chart type and the rule that justifies it: horizontal bar chart, sorted worst first. Rule: comparison (one value across 24 categories), and long cell names read best on the vertical axis.
- X axis (with units): on-time rate, percent of orders delivered in 10 minutes or less (on_time_pct), from 0 to 100.
- Y axis (with units): cell, written cluster \| band (no unit), worst at the top.
- Is the baseline zero, and why that matters: yes. Bar length encodes the rate, so a cut axis would exaggerate the gaps (a lie factor above 1); starting at 0 keeps Andheri \| Evening at its true share of the overall rate, 8.2627 / 77.9025 = 0.1061, and the overall rate of 77.9025 is drawn as a thin reference line.
- Colour use: hue marks the category of each bar: the three bottleneck cells in orange, the other 21 cells in grey. No colour encodes magnitude, because bar length already does.
- Table of values the chart would show (outputs/part_b_cell_table.csv):

| Cell | Orders | on_time_pct | Bottleneck |
|---|---|---|---|
| Andheri \| Evening | 472 | 8.2627 | yes |
| Koramangala \| Evening | 484 | 30.5785 | yes |
| Whitefield \| Lunch | 367 | 51.4986 | yes |
| Powai \| Evening | 466 | 70.1717 | no |
| HSR Layout \| Evening | 458 | 72.0524 | no |
| Thane \| Evening | 452 | 73.0088 | no |
| Whitefield \| Evening | 425 | 75.5294 | no |
| HSR Layout \| Morning | 306 | 89.5425 | no |
| Thane \| Morning | 338 | 89.9408 | no |
| Thane \| Lunch | 379 | 90.2375 | no |
| Powai \| Afternoon | 278 | 90.2878 | no |
| Powai \| Lunch | 378 | 90.4762 | no |
| Koramangala \| Lunch | 397 | 90.9320 | no |
| Whitefield \| Afternoon | 314 | 91.0828 | no |
| HSR Layout \| Lunch | 374 | 91.4439 | no |
| Whitefield \| Morning | 341 | 91.4956 | no |
| Thane \| Afternoon | 280 | 91.7857 | no |
| Andheri \| Afternoon | 317 | 91.7981 | no |
| HSR Layout \| Afternoon | 318 | 91.8239 | no |
| Andheri \| Morning | 297 | 91.9192 | no |
| Andheri \| Lunch | 377 | 92.0424 | no |
| Powai \| Morning | 315 | 92.0635 | no |
| Koramangala \| Morning | 317 | 92.4290 | no |
| Koramangala \| Afternoon | 284 | 92.6056 | no |

## Chart 2: Estimated minutes saved by each fix

- Question it answers: how many minutes over the four weeks would each candidate fix save, by the final model?
- Chart type and rule: vertical bar chart. Rule: comparison of one value across three options.
- X axis (with units): fix (no unit), sorted by estimated minutes saved, largest first, as in the table below; a label above each bar gives its recommended priority from docs/part_c_findings.md (1 evening_peak_capacity, 2 fruits_veg_picking, 3 shorter_radius_0_5km).
- Y axis (with units): estimated minutes saved over the four weeks, from 0.
- Baseline zero, and why: yes. The bars compare totals, so a cut axis would make the smallest fix look far smaller than it is (a lie factor above 1).
- Colour use: saturation for ordered magnitude: one orange hue, darker for more minutes saved. A label on each bar says "estimated", and a note under the chart says the order differs from the minutes ranking by judgement.
- Table of values (outputs/part_c_results.txt, ranked largest first as printed):

| Fix | Estimated minutes saved over four weeks |
|---|---|
| shorter_radius_0_5km | 9028.5037 |
| evening_peak_capacity | 7017.7456 |
| fruits_veg_picking | 2960.5123 |

## Chart 3: What the model cannot explain, by cluster

- Question it answers: in which cluster are orders slower than the model predicts, so that something local is missing from the model?
- Chart type and rule: diverging horizontal bar chart around zero, sorted from the largest residual down. Rule: comparison (one value across six clusters, above or below zero).
- X axis (with units): mean residual in minutes (actual delivery_min minus the model's prediction), with a dashed line at +0.5, the flag threshold.
- Y axis (with units): cluster (no unit).
- Baseline zero, and why: yes. Zero is the meaning of the chart (the model is right on average), so bars start at 0 and run left or right; moving the baseline would make every cluster look either slow or fast.
- Colour use: a diverging pair of hues: orange for clusters slower than predicted, blue for faster; the flagged cluster at full saturation and the others lighter.
- Table of values (outputs/part_c_residual_by_cluster.csv):

| Cluster | Mean residual (minutes) | Flagged (above +0.5) |
|---|---|---|
| Andheri | 0.9345 | yes |
| Koramangala | 0.3145 | no |
| Whitefield | 0.1895 | no |
| Powai | -0.4657 | no |
| HSR Layout | -0.4916 | no |
| Thane | -0.4986 | no |

## Dashboard layout

The three charts sit in a tiled layout on one dashboard, with no floating tiles. Chart 1 spans the top row because it carries the diagnosis. Chart 3 sits bottom left and Chart 2 bottom right. Chart 3 acts as the filter for Chart 1: clicking a cluster narrows Chart 1 to that cluster's four time bands, so the reader can see, for example, that Andheri's problem is its evening. Chart 2 is not filtered, because the minutes saved come from one model fitted on all 8734 orders and do not split by cluster. The reader also gets one city filter (Mumbai or Bengaluru) at the top, which applies to Charts 1 and 3.
