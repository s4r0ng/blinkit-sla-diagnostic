# Data dictionary: orders_raw.csv

One row per raw column (10 rows). Meanings are from the brief. For the five columns with a planted defect (cluster, category, delivery_min, distance_km, order_id) the risk must name the defect and its count from outputs/part_a_results.txt. For every other column, state one concrete risk of using it in this analysis.

Hints for the counts: cluster uses distinct_cluster_spellings_before; category uses distinct_category_spellings_before; delivery_min uses blank_delivery_min and impossible_delivery; distance_km uses impossible_distance; order_id uses duplicate_rows.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| orders_raw.csv | order_id | Order number | TODO | TODO | TODO |
| orders_raw.csv | store_id | Dark store that served the order | TODO | TODO | TODO |
| orders_raw.csv | cluster | Dark-store cluster (spelled inconsistently) | TODO | TODO | TODO |
| orders_raw.csv | city | Mumbai or Bengaluru | TODO | TODO | TODO |
| orders_raw.csv | category | Product category of the order (spelled inconsistently) | TODO | TODO | TODO |
| orders_raw.csv | order_ts | Order timestamp, text YYYY-MM-DD HH:MM:SS | TODO | TODO | TODO |
| orders_raw.csv | items | Number of items in the order | TODO | TODO | TODO |
| orders_raw.csv | distance_km | Distance from the dark store to the customer, in km | TODO | TODO | TODO |
| orders_raw.csv | riders_per_open_order | Riders online per open order when the order was placed | TODO | TODO | TODO |
| orders_raw.csv | delivery_min | Minutes from order to delivery (some blank, some impossible) | TODO | TODO | TODO |
