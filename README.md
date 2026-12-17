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

1. **Exact duplicates are dropped (first copy kept):** TODO
2. **Defects are counted after de-duplication and before replacement:** TODO
3. **Cluster and category text is standardised:** TODO
4. **Impossible delivery times and distances are replaced by the median of the valid values:** TODO
5. **Blank delivery times are dropped, not filled:** TODO
6. **Derived columns (time band, on-time flags, fruits and vegetables, evening peak):** TODO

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
