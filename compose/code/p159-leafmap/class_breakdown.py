#!/usr/bin/env python3
"""p159 — per-applicability-class population, so no rate is quoted on the wrong denominator.
Imports census_sections_v3 rather than re-implementing it (the v3 scan IS the oracle under test).
"""
import os, sys, json, importlib.util
spec = importlib.util.spec_from_file_location("v3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "census_sections_v3.py"))
v3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v3)

root = sys.argv[1]
filers = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
CLASSES = ["ALL", "HOSTING", "PLATFORM", "VLOP_ONLY", "UNMARKED", "NOCOL", "FREETEXT"]
print(f"{'section':28} " + " ".join(f"{c[:9]:>14}" for c in CLASSES))
print("-" * (28 + 15 * len(CLASSES)))
grand = {c: [0, 0] for c in CLASSES}
for s in v3.SECTIONS:
    shape = "LONG" if s in v3.LONG else "WIDE"
    acc = {c: [0, 0] for c in CLASSES}
    for f in filers:
        d = v3.scan(os.path.join(root, f, s + ".csv"), shape)
        for r in (d["rows"] if d else []):
            if r["ap"] in acc:
                acc[r["ap"]][0] += 1
                acc[r["ap"]][1] += bool(r["supplied"])
                grand[r["ap"]][0] += 1
                grand[r["ap"]][1] += bool(r["supplied"])
    cells = []
    for c in CLASSES:
        t, u = acc[c]
        cells.append(f"{u}/{t}" if t else "—")
    print(f"{s:28} " + " ".join(f"{x:>14}" for x in cells))
print("-" * (28 + 15 * len(CLASSES)))
print(f"{'TOTAL supplied/rows':28} " + " ".join(
    f"{(str(grand[c][1])+'/'+str(grand[c][0])) if grand[c][0] else '—':>14}" for c in CLASSES))
print()
for c in CLASSES:
    t, u = grand[c]
    if t:
        print(f"  {c:10} {u:7}/{t:7} supplied = {100*u/t:5.1f}%   blank {100*(t-u)/t:5.1f}%")
