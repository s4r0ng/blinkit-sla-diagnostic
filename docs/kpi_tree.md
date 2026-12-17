# KPI tree: on-time delivery rate

Plain Markdown, no pictures. Every value comes from outputs/part_a_results.txt. Where a value is a ratio of two printed keys, show the arithmetic.

## North Star

| Metric | Definition | Value | Owning team |
|---|---|---|---|
| on_time_pct | mean(on_time) x 100 over the clean rows; an order is on time when delivery_min <= 10 | TODO | TODO |

## Influencing metrics (at least three)

Choose metrics operations can actually move. Brief's examples: evening_peak_orders / rows_clean, fruits_veg_orders / rows_clean, mean_delivery_min, rows_clean / distinct_order_dates.

| Metric | Formula or column | Value | How it moves the North Star | Owning team |
|---|---|---|---|---|
| TODO | TODO | TODO | TODO (one sentence) | TODO |
| TODO | TODO | TODO | TODO | TODO |
| TODO | TODO | TODO | TODO | TODO |

## Guardrails (at least three, must include these three)

Metrics that must not be harmed while the North Star is pushed. For each, one sentence on how pushing the North Star could damage it.

| Guardrail | Formula or column | Current value | How pushing the North Star could damage it | Owning team |
|---|---|---|---|---|
| on_time_pct_strict | mean(on_time_strict) x 100; on time only when delivery_min < 10 | TODO | TODO | TODO |
| median_delivery_min | median of delivery_min over the clean rows | TODO | TODO | TODO |
| blank share | blank_delivery_min / rows_after_dedupe | TODO (show the arithmetic) | TODO | TODO |

## What kind of tree is this?

TODO: one sentence saying whether this tree is descriptive (what happened), predictive (what will happen) or prescriptive (what should be done), and what Part C adds to it.
