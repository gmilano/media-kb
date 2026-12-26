#!/usr/bin/env python3
"""p160 — THE NULL/ZERO SEPARATOR, nomination 2.

`159-R3`: Implementing Reg. (EU) 2024/2835 fixes the grid and fixes NO null convention, so a
blank is ambiguous between "nothing happened" and "not answered". 35 of 85 filers use both
spellings in one document. `160-P2` asks whether that choice is a property of the TABLE or of
the CELL: if a filer is consistent WITHIN a table and inconsistent ACROSS tables, the
separator is per-table and cheap; if a filer mixes both inside one table, it is per-cell and
needs that filer's own schema.

DEFECT IN THE PASS-159 PROBE, found by READING it (`160-P10`):
`p159-leafmap/zero_vs_blank.py` takes `r[5:]` as the figures and `rows[1:]` as the body --
column 5 and header row 0 HARDCODED. v3 measured `lead_col` per FILE and found it varies
(LinkedIn's 02 has lead 2; several filers' 03-06 have lead 4), and `find_header` locates
header rows below row 0. So the p159 probe read a category/description column as a figure
for every file whose lead is not 4, and skipped a real body row for every file whose header
is not row 0. This instrument takes BOTH from v3's own measurement, never from a constant.
"""
import sys, os, json, csv, collections
sys.path.insert(0, '../p159-leafmap')
from census_sections_v3 import scan, find_header, applic_class, NULLISH, LONG, SECTIONS  # noqa

root = 'corpus/harmonised-reports/extracted'
WIDE = ["03_member_states_orders", "04_notices", "05_own_initiative_illegal", "06_own_initiative_TC"]
ZEROS = {"0", "0.0", "0.00", "0,0", "0,00"}


def classify_section(path):
    """Return (n_zero_rows, n_blank_rows, n_data_rows) using v3's measured geometry."""
    if not os.path.exists(path):
        return None
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        rows = list(csv.reader(fh))
    hi, hdr = find_header(rows)
    if hdr is None:
        return None
    lead = max([i for i, h in enumerate(hdr)
                if h.startswith("category of ") or h.startswith("description of the sub-category")
                or h in {"category of illegal content", "category label", "category description",
                         "scope", "zakres", "wertebereich", "champ d’application"}] or [-1])
    z = b = d = 0
    for r in rows[hi + 1:]:
        if not any(c.strip() for c in r):
            continue
        cells = [c.strip() for c in r[lead + 1:]] if lead >= 0 else []
        filled = [c for c in cells if c and c.lower() not in NULLISH]
        if not cells:
            continue
        if not filled:
            b += 1
        elif all(c in ZEROS for c in filled):
            z += 1
        else:
            d += 1
    return z, b, d


per = {}
for f in sorted(os.listdir(root)):
    if not os.path.isdir(os.path.join(root, f)):
        continue
    secs = {}
    for s in WIDE:
        r = classify_section(os.path.join(root, f, s + ".csv"))
        if r:
            secs[s] = r
    per[f] = secs

# filer-level convention
both_filers = []
for f, secs in per.items():
    z = sum(v[0] for v in secs.values()); b = sum(v[1] for v in secs.values())
    if z and b:
        both_filers.append(f)

print(f"filers measured: {len(per)}   sections per filer: {WIDE}")
print(f"filers using BOTH an explicit zero and an all-blank row: {len(both_filers)}\n")

print("=== 160-P2: is the convention a property of the TABLE or of the CELL? ===")
print("  per-table  = no single table mixes both conventions, and >=2 tables differ")
print("  per-cell   = at least one table contains BOTH an all-zero row and an all-blank row\n")
h = f"{'filer':16} " + " ".join(f"{s.split('_')[0]:>10}" for s in WIDE) + f" {'verdict':>10}"
print(h); print('-' * len(h))
per_table = per_cell = 0
detail = {}
for f in sorted(both_filers):
    secs = per[f]
    marks = []
    mixed_any = False
    conv = set()
    for s in WIDE:
        v = secs.get(s)
        if not v:
            marks.append("-"); continue
        z, b, d = v
        if z and b:
            marks.append("BOTH"); mixed_any = True; conv.add("BOTH")
        elif z:
            marks.append("zero"); conv.add("zero")
        elif b:
            marks.append("blank"); conv.add("blank")
        else:
            marks.append("data"); conv.add("data")
    differ = len({c for c in conv if c in ("zero", "blank")}) >= 2 or ("BOTH" in conv)
    verdict = "PER-CELL" if mixed_any else ("PER-TABLE" if differ else "uniform")
    if verdict == "PER-TABLE":
        per_table += 1
    elif verdict == "PER-CELL":
        per_cell += 1
    detail[f] = dict(marks=dict(zip(WIDE, marks)), verdict=verdict)
    print(f"{f:16} " + " ".join(f"{m:>10}" for m in marks) + f" {verdict:>10}")

print(f"\n  PER-TABLE filers (convention fixed within a table, differs across tables): {per_table}")
print(f"  PER-CELL  filers (a single table mixes both conventions)                 : {per_cell}")
print(f"  threshold declared in advance by 160-P2: at least 10 PER-TABLE")
print(f"  VERDICT on 160-P2: {'CONFIRMED' if per_table >= 10 else 'REFUTED'} "
      f"({per_table} per-table of {len(both_filers)} both-convention filers)")

json.dump(dict(per_filer_sections={f: per[f] for f in per}, both_filers=both_filers,
               detail=detail, per_table=per_table, per_cell=per_cell),
          open('separator.json', 'w'), indent=1)
print("\nwrote separator.json")
