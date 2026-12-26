#!/usr/bin/env python3
"""Pass 169, nomination 2 — what is the UNPLACED share made of?

NO new sweep (the nomination's mandatory clause, and 165-R9: a gate must not read
a cached census). This reads the partition pass 168 already produced and compares
the two arms on axes the probe can read.

Case folding is mandatory: 168's own note records that `placed` carries GitHub's
canonical casing and `owners` carries this KB's, which inflated unplaced to 479
against a true 477.
"""
import json, statistics as st, sys

P = "compose/code/p168-platform-ownership/"
loc = json.load(open(P + "locations_platform.json"))
rows = json.load(open(P + "platform_owner_rows.json"))
owners = [o.strip() for o in open(P + "platform_owners.txt") if o.strip()]

fold = lambda s: s.lower()
placed_set = {fold(x) for x in loc["placed"]}
all_set = {fold(o) for o in owners}
org = {fold(x) for x in loc["type_partition"]["org"]}
user = {fold(x) for x in loc["type_partition"]["user"]}

placed = all_set & placed_set
unplaced = all_set - placed_set
print(f"population (case-folded)      : {len(all_set)}")
print(f"placed                        : {len(placed)}")
print(f"unplaced_by_probe             : {len(unplaced)}   "
      f"(raw field: {len(loc['unplaced_by_probe'])})")
print(f"unplaced share                : {100*len(unplaced)/len(all_set):.1f} %")
print()

# --- AXIS 1: type:org share of each arm (169-P2) -------------------------------
def orgshare(arm, label):
    o = len(arm & org); u = len(arm & user); known = o + u
    pct = 100*o/known if known else float("nan")
    print(f"{label:<10} org {o:>4}  user {u:>4}  typed {known:>4} "
          f"(untyped {len(arm)-known:>3})   org share {pct:5.1f} %")
    return pct
a = orgshare(placed, "PLACED"); b = orgshare(unplaced, "UNPLACED")
print(f"{'':10} ---> gap = {abs(a-b):.1f} points")
print()

# --- AXIS 2: footprint in this KB (169-P3) -------------------------------------
def foot(arm, label):
    v = sorted(rows.get(k2, 0) for k2 in
               [next((o for o in rows if fold(o) == k), None) or "" for k in arm])
    v = [x for x in v if x]
    print(f"{label:<10} n={len(v):>4}  median {st.median(v):>5.1f}  mean {st.mean(v):>6.2f}  "
          f"max {max(v):>4}  rows total {sum(v):>6}")
    return v
fp = foot(placed, "PLACED"); fu = foot(unplaced, "UNPLACED")
print(f"{'':10} ---> median ratio = {st.median(fp)/st.median(fu):.2f}x, "
      f"mean ratio = {st.mean(fp)/st.mean(fu):.2f}x")

# Mann-Whitney-ish: share of each arm holding >1 row
g1 = lambda v: 100*sum(1 for x in v if x > 1)/len(v)
print(f"{'':10} ---> owners with >1 row: PLACED {g1(fp):.1f} %  UNPLACED {g1(fu):.1f} %  "
      f"gap {abs(g1(fp)-g1(fu)):.1f} pts")
