#!/usr/bin/env python3
"""p159 — the NULL/ZERO question. Implementing Reg. (EU) 2024/2835 fixes the grid but not a
null convention. If some filers write an explicit 0 where others leave the cell blank, then a
blank is ambiguous between "nothing happened" and "not answered", and the 83.4 % blank rate
over applicable rows cannot be read as non-compliance. Measured per filer, not asserted.
"""
import csv, os, sys, collections
root = sys.argv[1]
WIDE = ["03_member_states_orders", "04_notices", "05_own_initiative_illegal", "06_own_initiative_TC"]
per = {}
for f in sorted(os.listdir(root)):
    if not os.path.isdir(os.path.join(root, f)):
        continue
    z = b = m = 0
    for s in WIDE:
        p = os.path.join(root, f, s + ".csv")
        if not os.path.exists(p):
            continue
        with open(p, newline="", encoding="utf-8-sig", errors="replace") as fh:
            rows = list(csv.reader(fh))
        for r in rows[1:]:
            cells = [c.strip() for c in r[5:]]          # right of the category/description lead
            if not any(c for c in r):
                continue
            filled = [c for c in cells if c]
            if not filled:
                b += 1
            elif all(c in ("0", "0.0", "0.00") for c in filled):
                z += 1
            else:
                m += 1
    per[f] = (z, b, m)

zo = [f for f, (z, b, m) in per.items() if z and not b]
bo = [f for f, (z, b, m) in per.items() if b and not z]
both = [f for f, (z, b, m) in per.items() if b and z]
print(f"filers measured: {len(per)}   (wide sections 03-06 only)")
print(f"  explicit-ZERO rows only, never an all-blank row : {len(zo):3}")
print(f"  all-blank rows only, never an explicit zero     : {len(bo):3}")
print(f"  BOTH conventions in the same filing             : {len(both):3}")
print()
tz = sum(v[0] for v in per.values()); tb = sum(v[1] for v in per.values()); tm = sum(v[2] for v in per.values())
print(f"  rows all-zero  : {tz:7}")
print(f"  rows all-blank : {tb:7}")
print(f"  rows with data : {tm:7}")
print()
print("  => a blank and an explicit zero are used for the SAME fact by different filers"
      if (zo or both) and bo else "  => one convention dominates")
print()
print("filers mixing both conventions inside one filing (the hardest case for any consumer):")
print("   " + ", ".join(sorted(both)[:30]))
