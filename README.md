# Blinkit Delivery SLA Diagnostic: Where the 10-Minute Promise Breaks, and the Three Fixes to Make First

A Decision Pack for the regional operations director of a quick-commerce company. It answers three questions: can the order extract be trusted, where exactly does the 10-minute promise break (and is the pattern real), and which three fixes should operations make first.

The data is **synthetic**: every row is produced by `generate_data.py`. No real company data is used; the company is only the setting for the decisions.

## 60-second summary

TODO: write this last, in four or five lines, using only numbers that appear in outputs/. Say: the decision, the three bottleneck patterns, the three fixes in priority order with minutes saved, and the one caveat that could change the recommendation.

## Fingerprint

My own code (outputs/fingerprint.txt) reproduces the reference data exactly:

```
orders_raw.csv rows = 9060
sum of items = 37016
sum of store_id = 59229
```

## Run order

Run every command from the repository root, not from inside `code/`.

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

`generate_data.py` writes `data/orders_raw.csv` (the `data/` folder is not committed). Each script rewrites its own files in `outputs/`. Parts B and C import the cleaning function from `code/part_a.py`.

## Part A: why each pinned rule is reasonable

One sentence per rule. Values used to replace anything (the two medians) were computed on the de-duplicated table before any replacement was made.

1. **Exact duplicates are dropped (first copy kept):** an order recorded twice would be counted twice in every rate and test, so the 60 exact duplicate rows were removed, leaving 9000 rows with a unique order_id.
2. **Defects are counted after de-duplication and before replacement:** counting at this point describes the extract as it was received (266 blank delivery times, 23 delivery times above 90 minutes, 42 distances above 10 km) without the duplicates inflating the counts or the fixes hiding them.
3. **Cluster and category text is standardised:** the 17 raw cluster spellings and 10 raw category spellings describe only 6 clusters and 5 categories, and leaving them would split one group's orders across several rows, so every spelling is mapped to one name.
4. **Impossible delivery times and distances are replaced by the median of the valid values:** a delivery time above 90 minutes or a distance above 10 km cannot be real, and the median (9.0000 minutes and 1.8000 km) is not pulled by extreme values; both medians were computed on the de-duplicated table before anything was replaced.
5. **Blank delivery times are dropped, not filled:** a blank means the outcome being measured is unknown, so filling it with a typical value would invent on-time results; the 266 rows are dropped, leaving 8734 clean rows.
6. **Derived columns (time band, on-time flags, fruits and vegetables, evening peak):** they turn the raw timestamp, delivery time and category into the groups and 0/1 flags that Parts B and C analyse; on_time uses 10 minutes or less (the promise), on_time_strict uses under 10, and every order falls in one of the four time bands.

## Repository layout

```
README.md             this file
requirements.txt      pandas, numpy, scipy
generate_data.py      provided script, committed verbatim
helpers.py            provided helpers, committed verbatim
code/                 part_a.py, part_b.py, part_c.py (plus common.py and check_outputs.py)
outputs/              fingerprint, results files and CSV tables written by the scripts
docs/                 kpi_tree.md, data_dictionary.md, part_b_findings.md, part_c_findings.md,
                      chart_spec.md, executive_memo.md
agent/                agent_spec.md, grounding_pack.md, baseline_run.md, run_1.md,
                      verification_log.md
```

## AI assistance

TODO: state plainly which parts of the code an AI assistant helped with (for example drafting or debugging a function in code/part_b.py) and which parts you wrote yourself. State that every number comes from code you ran and that you can explain every line. The assistant runs and checks for Part D are in agent/.
