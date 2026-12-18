# Blinkit Delivery SLA Diagnostic: Where the 10-Minute Promise Breaks, and the Three Fixes to Make First

A Decision Pack for the regional operations director of a quick-commerce company. It answers three questions: can the order extract be trusted, where exactly does the 10-minute promise break (and is the pattern real), and which three fixes should operations make first.

The data is **synthetic**: every row is produced by `generate_data.py`. No real company data is used; the company is only the setting for the decisions.

## 60-second summary

- **Decision:** which three fixes operations should make first. The 10-minute promise holds for 77.9025% of 8734 clean orders over 28 days.
- **Where it breaks:** Andheri | Evening (8.2627% on time), Koramangala | Evening (30.5785%) and Whitefield | Lunch (51.4986%). Orders in these three cells average 12.0907 minutes against 8.1374 elsewhere (one-tailed Welch test, p below 0.05).
- **Fixes, in recommended order:** evening rider capacity (an estimated 7017.7456 minutes saved over four weeks), fruits and vegetables picking (2960.5123), and a 0.5 km cut in average delivery distance (9028.5037, the largest estimate, placed third by judgement because it needs network changes).
- **Caveat:** Andheri runs 0.9345 minutes slower than the model explains (cause unknown), so these fixes may not repair it. The evening fix should be proven with an A/B test before it is rolled out.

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

I used an AI assistant (Claude), which the brief allows for code.

What the assistant helped with:
- It drafted the project scaffold and the two support files in code/: common.py (the key order and the two file writers) and check_outputs.py (my own self-checker, which is not graded).
- It drafted the code in code/part_a.py, code/part_b.py and code/part_c.py with me, one pinned rule at a time. I ran each step first as a notebook cell, compared the result with the brief and my own exploration of the raw file (for example 60 duplicate rows, 266 blank delivery times, 6 clusters and 5 categories), and only then moved it into the script.
- It helped draft the written files in docs/ and agent/ from my committed outputs. I checked every number in them against outputs/ with the checker.

What I did myself:
- I ran every script and every check.
- I ran both assistant chats myself in a free ChatGPT account (agent/baseline_run.md, agent/run_1.md). These are separate from the coding assistant.
- I reviewed every recommendation and judgement call before committing it.

The provided generate_data.py and helpers.py are committed unchanged. Every number in this repository comes from code I ran, and I can explain every line I submit.
