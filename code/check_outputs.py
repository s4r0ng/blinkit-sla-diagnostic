#!/usr/bin/env python3
"""Self-check for the Blinkit capstone repository. Optional: delete it before submitting if you like.

Run from the repository root:
    python3 code/check_outputs.py              # everything
    python3 code/check_outputs.py repo a       # only some sections: repo, a, b, c, d
    python3 code/check_outputs.py --list       # also print every PASS line

Levels:  FAIL = would lose marks or break a rule.  WARN = look at it.  PASS = fine.
Exit code is 1 if any FAIL.

The key lists below are typed again from the brief on purpose (not imported from common.py),
so a typo in one place is caught by the other. The cross-checks only use definitions that
are pinned in the brief (for example rows_clean = rows_after_dedupe - blank_delivery_min).
"""
import csv
import os
import re
import subprocess
import sys
from collections import defaultdict

TOL = 0.00051  # brief: 4 decimals, band max(0.0005, 0.0005 * |ref|)

FINGERPRINT = [
    "orders_raw.csv rows = 9060",
    "sum of items = 37016",
    "sum of store_id = 59229",
]

# key -> kind.  int: whole number (x or x.0000 accepted)  float: 4 decimals
#                text: any text   yesno: yes|no
A_SPEC = [
    ("raw_rows", "int"), ("duplicate_rows", "int"), ("rows_after_dedupe", "int"),
    ("blank_delivery_min", "int"), ("impossible_delivery", "int"), ("impossible_distance", "int"),
    ("distinct_cluster_spellings_before", "int"), ("distinct_category_spellings_before", "int"),
    ("distinct_cluster_after", "int"), ("distinct_category_after", "int"),
    ("median_valid_delivery", "float"), ("median_valid_distance", "float"),
    ("rows_clean", "int"), ("distinct_order_dates", "int"),
    ("orders_mumbai", "int"), ("orders_bengaluru", "int"),
    ("on_time_pct", "float"), ("on_time_pct_strict", "float"),
    ("mean_delivery_min", "float"), ("median_delivery_min", "float"),
    ("fruits_veg_orders", "int"), ("evening_peak_orders", "int"),
]
B_SPEC = [
    ("cells_with_150_or_more", "int"),
    ("bottleneck_1", "text"), ("bottleneck_1_on_time_pct", "float"),
    ("bottleneck_2", "text"), ("bottleneck_2_on_time_pct", "float"),
    ("bottleneck_3", "text"), ("bottleneck_3_on_time_pct", "float"),
    ("fourth_lowest_cell", "text"), ("fourth_lowest_on_time_pct", "float"),
    ("lowest_band", "text"), ("lowest_band_on_time_pct", "float"),
    ("lowest_category", "text"), ("lowest_category_on_time_pct", "float"),
    ("lowest_cluster", "text"), ("lowest_cluster_on_time_pct", "float"),
    ("bottleneck_orders", "int"),
    ("test1_mean_a", "float"), ("test1_mean_b", "float"), ("test1_t", "float"),
    ("test1_df", "float"), ("test1_p_one_tail", "float"), ("test1_reject_h0", "yesno"),
    ("test2_mean_a", "float"), ("test2_mean_b", "float"), ("test2_t", "float"),
    ("test2_df", "float"), ("test2_p_one_tail", "float"), ("test2_reject_h0", "yesno"),
]
C_SPEC = [
    ("corr_riders_evening_peak", "float"), ("corr_items_distance", "float"),
    ("full_model_r2", "float"), ("full_model_coef_evening_peak", "float"),
    ("full_model_coef_riders", "float"),
    ("model_n", "int"), ("model_r2", "float"),
    ("coef_intercept", "float"), ("p_intercept", "float"),
    ("coef_items", "float"), ("p_items", "float"),
    ("coef_distance_km", "float"), ("p_distance_km", "float"),
    ("coef_evening_peak", "float"), ("p_evening_peak", "float"),
    ("coef_fruits_veg", "float"), ("p_fruits_veg", "float"),
    ("fix_rank_1", "text"), ("fix_rank_1_minutes_saved", "float"),
    ("fix_rank_2", "text"), ("fix_rank_2_minutes_saved", "float"),
    ("fix_rank_3", "text"), ("fix_rank_3_minutes_saved", "float"),
    ("clusters_flagged_residual_gt_0_5", "text"),
    ("top_residual_cluster", "text"), ("top_residual_cluster_mean", "float"),
]

TABLE_HEADERS = {
    "outputs/part_b_cell_table.csv": ["cell", "orders", "on_time_pct", "mean_delivery_min"],
    "outputs/part_b_band_table.csv": ["band", "orders", "on_time_pct", "mean_delivery_min"],
    "outputs/part_b_category_table.csv": ["category", "orders", "on_time_pct", "mean_delivery_min"],
    "outputs/part_b_cluster_table.csv": ["cluster", "orders", "on_time_pct", "mean_delivery_min"],
    "outputs/part_c_regression.csv": ["term", "coef", "std_err", "t", "p_value"],
    "outputs/part_c_residual_by_cluster.csv": ["cluster", "residual"],
}
REG_TERMS = ["intercept", "items", "distance_km", "evening_peak", "fruits_veg"]
FIX_NAMES = {"evening_peak_capacity", "fruits_veg_picking", "shorter_radius_0_5km"}

LAYOUT_FILES = [
    "README.md", "requirements.txt", "generate_data.py", "helpers.py",
    "code/part_a.py", "code/part_b.py", "code/part_c.py",
    "outputs/fingerprint.txt", "outputs/part_a_results.txt", "outputs/part_b_results.txt",
    "outputs/part_c_results.txt",
    "outputs/part_b_cell_table.csv", "outputs/part_b_band_table.csv",
    "outputs/part_b_category_table.csv", "outputs/part_b_cluster_table.csv",
    "outputs/part_c_regression.csv", "outputs/part_c_residual_by_cluster.csv",
    "docs/kpi_tree.md", "docs/data_dictionary.md", "docs/part_b_findings.md",
    "docs/part_c_findings.md", "docs/chart_spec.md", "docs/executive_memo.md",
    "agent/agent_spec.md", "agent/grounding_pack.md", "agent/baseline_run.md",
    "agent/run_1.md", "agent/verification_log.md",
]

FORBIDDEN_EXT = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg", ".pdf", ".ppt", ".pptx",
                 ".mp4", ".mov", ".mp3", ".wav", ".ipynb", ".xlsx", ".twbx"}

counts = {"PASS": 0, "WARN": 0, "FAIL": 0}
SHOW_PASS = False


def say(level, msg):
    counts[level] += 1
    if level != "PASS" or SHOW_PASS:
        print(f"  {level:<4} {msg}")


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError):
        return None


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def close(a, b):
    return a is not None and b is not None and abs(a - b) <= max(TOL, 0.0005 * abs(b))


# ---------------------------------------------------------------- results files
def parse_results(path):
    text = read(path)
    if text is None:
        return None, None
    pairs, bad = [], []
    for i, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        m = re.match(r"^(\S+) = (.*)$", line)
        if m:
            pairs.append((m.group(1), m.group(2)))
        else:
            bad.append(i)
    return pairs, bad


def check_results(path, spec):
    """Check keys, order and value format. Return {key: value} or None."""
    pairs, bad = parse_results(path)
    if pairs is None:
        say("FAIL", f"{path} is missing")
        return None
    if bad:
        say("FAIL", f"{path}: lines {bad} are not in 'key = value' form")
    got = [k for k, _ in pairs]
    want = [k for k, _ in spec]
    if got == want:
        say("PASS", f"{path}: all {len(want)} keys present in the brief's order")
    else:
        missing = [k for k in want if k not in got]
        extra = [k for k in got if k not in want]
        dup = sorted({k for k in got if got.count(k) > 1})
        if missing:
            say("FAIL", f"{path}: missing keys {missing}")
        if extra:
            say("FAIL", f"{path}: unexpected keys {extra} (a misspelt key scores zero)")
        if dup:
            say("FAIL", f"{path}: duplicated keys {dup}")
        if not missing and not extra and not dup:
            say("FAIL", f"{path}: keys are all there but not in the brief's order")
    values = dict(pairs)
    for key, kind in spec:
        v = values.get(key)
        if v is None:
            continue
        if v == "" or v.upper().startswith("TODO"):
            say("FAIL", f"{path}: {key} has no value yet")
        elif kind == "int" and not re.fullmatch(r"-?\d+(\.0+)?", v):
            say("FAIL", f"{path}: {key} = {v!r} should be a whole number")
        elif kind == "float" and not re.fullmatch(r"-?\d+\.\d{4}", v):
            say("WARN", f"{path}: {key} = {v!r} should print with exactly 4 decimals (use fmt())")
        elif kind == "yesno" and v not in ("yes", "no"):
            say("FAIL", f"{path}: {key} = {v!r} should be yes or no")
    # A missing key reads as None below, so one missing key never crashes the other checks.
    return defaultdict(lambda: None, values)


def read_table(path):
    text = read(path)
    if text is None:
        say("FAIL", f"{path} is missing")
        return None, None
    rows = list(csv.reader(text.splitlines()))
    if not rows:
        say("FAIL", f"{path} is empty")
        return None, None
    return rows[0], rows[1:]


def check_table(path):
    header, rows = read_table(path)
    if header is None:
        return None
    want = TABLE_HEADERS[path]
    if header == want:
        say("PASS", f"{path}: header is exact")
    else:
        say("FAIL", f"{path}: header is {','.join(header)} but must be {','.join(want)}")
        return None
    bad = [i for i, r in enumerate(rows, 2) if len(r) != len(want)]
    if bad:
        say("FAIL", f"{path}: rows with the wrong number of columns: lines {bad[:5]}")
        return None
    return rows


def sorted_by(rows, col, descending):
    vals = [num(r[col]) for r in rows]
    if any(v is None for v in vals):
        return False
    return vals == sorted(vals, reverse=descending)


# ------------------------------------------------------------------- sections
def part_of(path):
    """Which Part a layout file belongs to (None = always required)."""
    b = os.path.basename(path)
    if path.startswith("agent/") or b in ("chart_spec.md", "executive_memo.md"):
        return "d"
    m = re.match(r"part_([abc])", b)
    if m:
        return m.group(1)
    if b in ("fingerprint.txt", "kpi_tree.md", "data_dictionary.md"):
        return "a"
    if b in ("part_b_findings.md",):
        return "b"
    if b in ("part_c_findings.md",):
        return "c"
    return None


def section_repo(parts):
    print("\n[repo] layout, provided files, rules")
    for p in LAYOUT_FILES:
        owner = part_of(p)
        if owner is not None and owner not in parts:
            continue   # a later Part is not due yet
        if not os.path.exists(p):
            say("FAIL", f"{p} is missing (required by the layout)")
    h = read("helpers.py") or ""
    if all(s in h for s in ("def welch_test", "def ols_report", "def fmt", "def load_csv")):
        say("PASS", "helpers.py contains the provided functions")
    else:
        say("FAIL", "helpers.py is not the provided file yet (paste it from the LMS, verbatim)")
    g = read("generate_data.py") or ""
    if "orders_raw.csv" in g and len(g) > 800 and "PASTE" not in g:
        say("PASS", "generate_data.py looks like the provided script")
    else:
        say("FAIL", "generate_data.py is not the provided file yet (paste it from the LMS, verbatim)")
    if "Random(4040)" not in g:
        say("WARN", "generate_data.py does not contain Random(4040): check you copied it fully")
    for p in ("code/part_a.py", "code/part_b.py", "code/part_c.py"):
        t = read(p)
        if t is None:
            continue
        if 'sys.path.insert(0, ".")' not in t:
            say("FAIL", f'{p}: must contain sys.path.insert(0, ".") near the top')
        if '__name__ == "__main__"' not in t:
            say("FAIL", f'{p}: file writing must sit under if __name__ == "__main__":')
        if "NotImplementedError" in t:
            say("WARN", f"{p}: still has NotImplementedError (not finished)")
    req = (read("requirements.txt") or "").lower()
    for pkg in ("pandas", "numpy", "scipy"):
        if pkg not in req:
            say("FAIL", f"requirements.txt does not list {pkg}")
    if os.path.exists("requirements.txt"):
        n = len([l for l in req.splitlines() if l.strip()])
        if n != 3:
            say("WARN", f"requirements.txt has {n} lines; the brief says three (pandas, numpy, scipy)")
    gi = read(".gitignore") or ""
    if "data/" not in gi:
        say("WARN", ".gitignore does not ignore data/ (the brief says do not commit it)")
    # forbidden files and tracked data/
    tracked = None
    try:
        out = subprocess.run(["git", "ls-files"], capture_output=True, text=True, check=True)
        tracked = out.stdout.splitlines()
    except (OSError, subprocess.CalledProcessError):
        pass
    files = tracked if tracked is not None else [
        os.path.relpath(os.path.join(d, f)) for d, ds, fs in os.walk(".")
        for f in fs if ".git" not in d.split(os.sep)]
    bad = [f for f in files if os.path.splitext(f)[1].lower() in FORBIDDEN_EXT]
    if bad:
        say("FAIL", f"images/PDF/notebook/other forbidden files in the repo: {bad[:6]}")
    else:
        say("PASS", "no images, PDFs, notebooks or videos in the repo")
    if tracked is not None and any(f.startswith("data/") for f in tracked):
        say("FAIL", "data/ is committed (git ls-files shows it). Run: git rm -r --cached data")
    # links and dollar signs in written files
    written = ["README.md"] + [f"docs/{f}" for f in sorted(os.listdir("docs"))] if os.path.isdir("docs") else ["README.md"]
    written += [f"agent/{f}" for f in sorted(os.listdir("agent"))] if os.path.isdir("agent") else []
    for p in written:
        if not p.endswith(".md"):
            continue
        t = read(p) or ""
        verbatim = os.path.basename(p) in ("baseline_run.md", "run_1.md")
        if re.search(r"https?://|www\.|colab\.research|\.ipynb", t, re.I):
            say("WARN" if verbatim else "FAIL",
                f"{p}: contains a link or notebook/Colab reference (refer to files by plain path)")
        if "$" in t:
            say("WARN", f"{p}: contains a dollar sign (money must be written INR 400 or 400 Rupees)")
    # README essentials
    r = read("README.md") or ""
    if all(line in r for line in FINGERPRINT):
        say("PASS", "README contains the three fingerprint lines")
    else:
        say("FAIL", "README does not contain the three fingerprint lines exactly")
    for cmd in ("python3 generate_data.py", "python3 code/part_a.py", "python3 code/part_b.py",
                "python3 code/part_c.py"):
        if cmd not in r:
            say("FAIL", f"README run order is missing: {cmd}")
    if not re.search(r"assistant|chatgpt|gemini|claude|copilot", r, re.I):
        say("WARN", "README has no AI-help note (state which parts an assistant helped with)")
    if parts >= {"a", "b", "c", "d"}:   # the README is only finished at the very end
        todo_scan(["README.md"])


def todo_scan(paths):
    for p in paths:
        t = read(p)
        if t is None:
            continue
        n = len(re.findall(r"TODO", t))
        if n:
            say("FAIL", f"{p}: {n} TODO marker(s) still to fill")


def section_a():
    print("\n[a] Part A")
    fp = read("outputs/fingerprint.txt")
    if fp is None:
        say("FAIL", "outputs/fingerprint.txt is missing")
    else:
        lines = [l.strip() for l in fp.strip().splitlines()]
        if lines == FINGERPRINT:
            say("PASS", "fingerprint matches the brief exactly")
        else:
            say("FAIL", f"fingerprint differs from the brief: got {lines}. Your data is not the reference data")
    v = check_results("outputs/part_a_results.txt", A_SPEC)
    if v:
        n = defaultdict(lambda: None, {k: num(x) for k, x in v.items()})

        def eq(label, got, want):
            """Compare only when every number involved exists; otherwise the key check already failed."""
            if got is None or want is None:
                return
            say("PASS" if abs(got - want) < 1e-9 else "FAIL", f"{label}: {got:g} vs {want:g}")

        def diff(x, y):
            return None if x is None or y is None else x - y

        def add(x, y):
            return None if x is None or y is None else x + y

        eq("duplicate_rows = raw_rows - rows_after_dedupe", n["duplicate_rows"],
           diff(n["raw_rows"], n["rows_after_dedupe"]))
        eq("rows_clean = rows_after_dedupe - blank_delivery_min", n["rows_clean"],
           diff(n["rows_after_dedupe"], n["blank_delivery_min"]))
        eq("orders_mumbai + orders_bengaluru = rows_clean", add(n["orders_mumbai"], n["orders_bengaluru"]),
           n["rows_clean"])
        eq("distinct_cluster_after is 6", n["distinct_cluster_after"], 6)
        eq("distinct_category_after is 5", n["distinct_category_after"], 5)
        if n["on_time_pct"] is not None and n["on_time_pct_strict"] is not None:
            say("PASS" if n["on_time_pct"] >= n["on_time_pct_strict"] else "FAIL",
                "on_time_pct (<= 10) must be at least on_time_pct_strict (< 10)")
        if n["raw_rows"] is not None and n["raw_rows"] != 9060:
            say("FAIL", "raw_rows is not 9060")
    todo_scan(["docs/kpi_tree.md", "docs/data_dictionary.md"])
    dd = read("docs/data_dictionary.md") or ""
    cols = ["order_id", "store_id", "cluster", "city", "category", "order_ts", "items",
            "distance_km", "riders_per_open_order", "delivery_min"]
    miss = [c for c in cols if c not in dd]
    if dd and miss:
        say("FAIL", f"docs/data_dictionary.md is missing columns: {miss}")
    kt = read("docs/kpi_tree.md") or ""
    for need in ("on_time_pct", "on_time_pct_strict", "median_delivery_min", "blank_delivery_min"):
        if kt and need not in kt:
            say("FAIL", f"docs/kpi_tree.md does not mention {need}")
    traceable(["docs/kpi_tree.md", "docs/data_dictionary.md"])


def section_b():
    print("\n[b] Part B")
    v = check_results("outputs/part_b_results.txt", B_SPEC)
    tabs = {p: check_table(p) for p in TABLE_HEADERS if "part_b" in p}
    a = parse_results("outputs/part_a_results.txt")[0]
    a = dict(a) if a else {}
    rows_clean = num(a.get("rows_clean"))
    for p, rows in tabs.items():
        if rows is None:
            continue
        if sorted_by(rows, 2, False):
            say("PASS", f"{p}: sorted by on_time_pct ascending (worst first)")
        else:
            say("FAIL", f"{p}: must be sorted by on_time_pct ascending")
        if "cell" not in p and rows_clean is not None:
            total = sum(num(r[1]) or 0 for r in rows)
            say("PASS" if total == rows_clean else "FAIL",
                f"{p}: orders add up to rows_clean ({total:g} vs {rows_clean:g})")
    exp_rows = {"band": 4, "category": 5, "cluster": 6}
    for name, n in exp_rows.items():
        rows = tabs.get(f"outputs/part_b_{name}_table.csv")
        if rows is not None and len(rows) != n:
            say("FAIL", f"part_b_{name}_table.csv has {len(rows)} rows, expected {n}")
    cell = tabs.get("outputs/part_b_cell_table.csv")
    if v and cell:
        if any((num(r[1]) or 0) < 150 for r in cell):
            say("FAIL", "cell table contains a cell with fewer than 150 orders")
        if num(v["cells_with_150_or_more"]) == len(cell):
            say("PASS", "cells_with_150_or_more equals the number of cell-table rows")
        else:
            say("FAIL", f"cells_with_150_or_more = {v['cells_with_150_or_more']} but the table has {len(cell)} rows")
        if len(cell) >= 4:
            for i, (kc, kp) in enumerate([("bottleneck_1", "bottleneck_1_on_time_pct"),
                                          ("bottleneck_2", "bottleneck_2_on_time_pct"),
                                          ("bottleneck_3", "bottleneck_3_on_time_pct"),
                                          ("fourth_lowest_cell", "fourth_lowest_on_time_pct")]):
                ok = v[kc] == cell[i][0] and close(num(v[kp]), num(cell[i][2]))
                say("PASS" if ok else "FAIL", f"{kc} agrees with row {i + 1} of the cell table")
            top3 = sum(num(r[1]) or 0 for r in cell[:3])
            say("PASS" if num(v["bottleneck_orders"]) == top3 else "FAIL",
                f"bottleneck_orders equals the orders of the top three cells ({top3:g})")
            for pre in ("1", "2"):
                pass
    for name in ("band", "category", "cluster"):
        rows = tabs.get(f"outputs/part_b_{name}_table.csv")
        if v and rows:
            ok = v[f"lowest_{name}"] == rows[0][0] and close(num(v[f"lowest_{name}_on_time_pct"]), num(rows[0][2]))
            say("PASS" if ok else "FAIL", f"lowest_{name} agrees with the first row of its table")
    if v:
        for t in ("test1", "test2"):
            p = num(v[f"{t}_p_one_tail"])
            if p is not None:
                want = "yes" if p < 0.05 else "no"
                say("PASS" if v[f"{t}_reject_h0"] == want else "FAIL",
                    f"{t}_reject_h0 = {v[f'{t}_reject_h0']} but p_one_tail = {v[f'{t}_p_one_tail']} (alpha 0.05 -> {want})")
    todo_scan(["docs/part_b_findings.md"])
    f = read("docs/part_b_findings.md") or ""
    if f:
        for need, label in (("H0", "H0"), ("H1", "H1"), ("0.05", "alpha 0.05"), ("Type I", "Type I error"),
                            ("Type II", "Type II error"), ("lurking", "a lurking variable")):
            if need.lower() not in f.lower():
                say("FAIL", f"docs/part_b_findings.md never mentions {label}")
    traceable(["docs/part_b_findings.md"])


def section_c():
    print("\n[c] Part C")
    v = check_results("outputs/part_c_results.txt", C_SPEC)
    reg = check_table("outputs/part_c_regression.csv")
    res = check_table("outputs/part_c_residual_by_cluster.csv")
    a = parse_results("outputs/part_a_results.txt")[0]
    a = dict(a) if a else {}
    if reg is not None:
        terms = [r[0] for r in reg]
        say("PASS" if terms == REG_TERMS else "FAIL",
            f"part_c_regression.csv rows are {terms}; must be {REG_TERMS}")
        if v and terms == REG_TERMS:
            for r in reg:
                t = r[0]
                ok = close(num(v.get(f"coef_{t}")), num(r[1])) and close(num(v.get(f"p_{t}")), num(r[4]))
                say("PASS" if ok else "FAIL", f"coef_{t} and p_{t} agree with part_c_regression.csv")
    if res is not None:
        if sorted_by(res, 1, True):
            say("PASS", "part_c_residual_by_cluster.csv is sorted descending")
        else:
            say("FAIL", "part_c_residual_by_cluster.csv must be sorted by residual descending")
        if v and res:
            ok = v["top_residual_cluster"] == res[0][0] and close(num(v["top_residual_cluster_mean"]), num(res[0][1]))
            say("PASS" if ok else "FAIL", "top_residual_cluster agrees with the first residual row")
            flagged = sorted(r[0] for r in res if (num(r[1]) or 0) > 0.5)
            want = "; ".join(flagged) if flagged else "none"
            say("PASS" if v["clusters_flagged_residual_gt_0_5"] == want else "FAIL",
                f"clusters_flagged_residual_gt_0_5 = {v['clusters_flagged_residual_gt_0_5']!r}; the residual table gives {want!r}")
    if v:
        if num(a.get("rows_clean")) is not None and num(v["model_n"]) is not None:
            say("PASS" if num(v["model_n"]) == num(a["rows_clean"]) else "FAIL",
                "model_n equals rows_clean from Part A")
        ranks = [(v[f"fix_rank_{i}"], num(v[f"fix_rank_{i}_minutes_saved"])) for i in (1, 2, 3)]
        names = {r[0] for r in ranks}
        say("PASS" if names == FIX_NAMES else "FAIL",
            f"the three ranked fixes are {sorted(names)}; must be {sorted(FIX_NAMES)}")
        mins = [r[1] for r in ranks]
        if None not in mins:
            say("PASS" if mins == sorted(mins, reverse=True) else "FAIL",
                "fixes are ranked by minutes saved, largest first")
        try:
            want = {
                "evening_peak_capacity": num(v["coef_evening_peak"]) * num(a["evening_peak_orders"]),
                "fruits_veg_picking": num(v["coef_fruits_veg"]) * num(a["fruits_veg_orders"]),
                "shorter_radius_0_5km": num(v["coef_distance_km"]) * 0.5 * num(v["model_n"]),
            }
            for name, val in ranks:
                if name in want and val is not None:
                    say("PASS" if close(val, want[name]) else "FAIL",
                        f"{name}: minutes saved {val:.4f} vs pinned formula {want[name]:.4f}")
        except (KeyError, TypeError):
            say("WARN", "could not recompute the fix sizes (need Part A results and Part C coefficients)")
    todo_scan(["docs/part_c_findings.md"])
    f = read("docs/part_c_findings.md") or ""
    if f:
        for need, label in (("H0", "H0"), ("H1", "H1"), ("alpha", "alpha"), ("random", "randomisation"),
                            ("control", "a control group")):
            if need.lower() not in f.lower():
                say("FAIL", f"docs/part_c_findings.md never mentions {label}")
    traceable(["docs/part_c_findings.md"])


def section_d():
    print("\n[d] Part D")
    todo_scan(["agent/agent_spec.md", "agent/grounding_pack.md", "agent/baseline_run.md",
               "agent/run_1.md", "agent/verification_log.md", "docs/chart_spec.md",
               "docs/executive_memo.md"])
    spec = (read("agent/agent_spec.md") or "").lower()
    if spec:
        for need in ("name", "description", "system instructions", "knowledge", "tools",
                     "autonomy", "guardrail", "personally identifiable"):
            if need not in spec:
                say("FAIL", f"agent/agent_spec.md does not mention '{need}'")
    gp = read("agent/grounding_pack.md") or ""
    if gp:
        items = len([l for l in gp.splitlines() if re.match(r"^\s*([-*]|\d+\.)\s+\S", l) or re.match(r"^\|\s*[^|-]", l)])
        say("PASS" if items >= 12 else "WARN",
            f"grounding_pack.md has about {items} list/table lines (need at least 8 facts and 4 guidelines)")
    vl = (read("agent/verification_log.md") or "").lower()
    if vl:
        verdicts = len(re.findall(r"\b(unsupported|contradicted|supported)\b", vl))
        say("PASS" if verdicts >= 5 else "FAIL", f"verification_log.md has {verdicts} verdict words (need at least 5 claims)")
        if "defect" not in vl:
            say("FAIL", "verification_log.md never mentions the defects found")
    cs = read("docs/chart_spec.md") or ""
    if cs:
        charts = len(re.findall(r"^#+\s*.*chart\s*\d|^#+\s*chart\s*\d", cs, re.I | re.M))
        say("PASS" if charts >= 3 else "WARN", f"chart_spec.md has {charts} chart headings (need 3)")
        if "dashboard" not in cs.lower():
            say("FAIL", "chart_spec.md has no dashboard paragraph")
    memo = read("docs/executive_memo.md")
    if memo is not None:
        words = len(re.findall(r"\S+", memo))
        say("PASS" if words <= 300 else "FAIL", f"executive_memo.md is {words} words (limit 300, headings included)")
        low = memo.lower()
        for need, label in (("problem", "problem"), ("challenge", "challenge"), ("resolution", "resolution")):
            if need not in low:
                say("FAIL", f"executive_memo.md has no '{label}' beat")
        if "inr" not in low:
            say("WARN", "executive_memo.md never writes money as INR (fine if it quotes no money)")
        say("PASS" if len(re.findall(r"\d+\.?\d*", memo)) >= 3 else "WARN", "memo should quote at least three numbers")
    traceable(["docs/chart_spec.md", "docs/executive_memo.md", "agent/grounding_pack.md",
               "agent/verification_log.md"])


# ------------------------------------------------- number traceability (hint only)
BRIEF_CONSTANTS = {0.5, 0.05, 0.7, 0.70, 10.0, 90.0, 150.0, 300.0, 100.0, 4.0, 1.0, 0.0, 2026.0}


def output_numbers():
    pool = set()
    if not os.path.isdir("outputs"):
        return pool
    for f in os.listdir("outputs"):
        t = read(os.path.join("outputs", f)) or ""
        for tok in re.findall(r"-?\d+\.?\d*", t):
            x = num(tok)
            if x is not None:
                pool.add(x)
    return pool


def traceable(paths):
    pool = output_numbers()
    if not pool:
        return
    for p in paths:
        t = read(p)
        if not t or "TODO" in t:
            continue
        t = re.sub(r"`[^`]*`", " ", t)           # ignore code spans (file names, formulas)
        unseen = []
        for tok in re.findall(r"(?<![\w.])-?\d[\d,]*\.?\d*", t):
            tok = tok.replace(",", "").rstrip(".")
            x = num(tok)
            if x is None or x in BRIEF_CONSTANTS or 1900 <= x <= 2100:
                continue
            d = len(tok.split(".")[1]) if "." in tok else 0
            if d == 0 and abs(x) < 100:
                continue
            if any(abs(round(pv, d) - x) < 1e-9 for pv in pool):
                continue
            unseen.append(tok)
        if unseen:
            say("WARN", f"{p}: numbers not found in outputs/ (fine only if a simple ratio or "
                        f"difference with the arithmetic shown): {sorted(set(unseen))[:8]}")


def main(argv):
    global SHOW_PASS
    args = [a for a in argv if not a.startswith("--")]
    SHOW_PASS = "--list" in argv
    wanted = args or ["repo", "a", "b", "c", "d"]
    table = {"repo": section_repo, "a": section_a, "b": section_b, "c": section_c, "d": section_d}
    for w in wanted:
        if w not in table:
            print(f"unknown section {w!r}; choose from {list(table)}")
            return 2
    if not os.path.exists("helpers.py") and not os.path.isdir("code"):
        print("Run this from the repository root (the folder that contains code/ and outputs/).")
        return 2
    parts = set(wanted) - {"repo"} or {"a", "b", "c", "d"}   # "repo" alone means everything
    for w in wanted:
        table[w](parts) if w == "repo" else table[w]()
    print(f"\nSummary: {counts['PASS']} pass, {counts['WARN']} warn, {counts['FAIL']} fail")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
