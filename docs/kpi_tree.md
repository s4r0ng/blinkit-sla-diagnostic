# KPI tree: on-time delivery rate

Plain Markdown, no pictures. Every value comes from outputs/part_a_results.txt. Where a value is a ratio of two printed keys, the arithmetic is shown.

## North Star

| Metric | Definition | Value | Owning team |
|---|---|---|---|
| on_time_pct | mean(on_time) x 100 over the clean rows; an order is on time when delivery_min <= 10 | 77.9025 (on_time_pct) | City Operations Head |

## Influencing metrics

| Metric | Formula or column | Value | How it moves the North Star | Owning team |
|---|---|---|---|---|
| Evening peak share | evening_peak_orders / rows_clean | 2757 / 8734 = 0.3157 (31.57%) | A larger share of orders in the 19-22 evening band puts more load on the same riders and stores at once, so it is expected to pull the on-time rate down; Part B and Part C test this. | Demand Planning Manager |
| Fruits and vegetables share | fruits_veg_orders / rows_clean | 1891 / 8734 = 0.2165 (21.65%) | These orders need more picking and handling time, so a larger share is expected to lower the on-time rate; Part C measures the effect. | Category Manager |
| Mean delivery time | mean_delivery_min | 8.7362 minutes (mean_delivery_min) | Every minute removed from the average moves orders from just late to on time, so it is the most direct lever on the on-time rate. | Dark Store Operations Manager |
| Daily order volume | rows_clean / distinct_order_dates | 8734 / 28 = 311.93 orders per day | More orders per day need more riders and pickers, so volume growth without extra capacity is expected to lower the on-time rate. | Capacity Planning Lead |

## Guardrails

| Guardrail | Formula or column | Current value | How pushing the North Star could damage it | Owning team |
|---|---|---|---|---|
| on_time_pct_strict | mean(on_time_strict) x 100; on time only when delivery_min < 10 | 65.0905 (on_time_pct_strict) | Pushing orders to finish at exactly 10 minutes lifts the on-time rate but not the strict rate, so the gap (77.9025 - 65.0905 = 12.8120 points) could widen without any real speed-up. | Dark Store Operations Manager |
| median_delivery_min | median of delivery_min over the clean rows | 9.0000 minutes (median_delivery_min) | Rushing only the orders that are close to the 10-minute line can leave the typical order no faster, or slow it by pulling riders away from other orders. | Rider Fleet Manager |
| Blank share | blank_delivery_min / rows_after_dedupe | 266 / 9000 = 0.0296 (2.96%) | If late orders are left without a recorded delivery time, the on-time rate looks better because they drop out of the data. | Order Tracking Data Lead |

## What kind of tree is this?

This tree is descriptive: it shows what happened over the 28 days in the extract, and Part C adds regression estimates of how many minutes each driver costs, which turn it into a prescriptive ranking of the fixes to make first.
