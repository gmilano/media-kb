#!/usr/bin/env python3
"""pass 186 -- `186-F1`: is `Pattern 551` (place a repository by its own grant file) a channel,
or is it a channel FOR ONE LICENCE FAMILY?

Zero network; every body is committed in ./bodies. `178-D1`: read as bytes.
The test: for each grant file actually read, does its copyright line name an ENTITY that can be
placed, or does it name BOILERPLATE? Two boilerplate classes are known in advance and both are
printed, never inferred:
  - the GPL/AGPL/LGPL family prints `Copyright (C) <year> Free Software Foundation, Inc.` as part
    of the LICENCE TEXT ITSELF -- it is the licence's own copyright, not the repository's.
  - the Apache-2.0 appendix prints `Copyright [yyyy] [name of copyright owner]`, and the phrase
    `owner or entity authorized by` belongs to the DEFINITIONS section, not to any holder.
`168-R1`: both classes are counted by reading the body, and the residue is printed by name.
"""
import json, os, re
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "harvest_read.json")))

FSF  = re.compile(r"free software foundation", re.I)
APPX = re.compile(r"owner or entity authorized by|name of copyright owner|\[yyyy\]", re.I)
rows, per_family = [], defaultdict(lambda: {"read": 0, "entity": 0, "boiler": 0, "none": 0})
for r in d:
    for h in r["hits"]:
        if h["is_notice"] or not h["family"]:
            continue
        fam = h["family"][0]
        hold = h["holder"] or ""
        if not hold:
            cls = "none"
        elif FSF.search(hold):
            cls = "boiler-FSF"
        elif APPX.search(hold):
            cls = "boiler-APACHE-APPENDIX"
        else:
            cls = "entity"
        per_family[fam]["read"] += 1
        per_family[fam]["entity" if cls == "entity" else ("none" if cls == "none" else "boiler")] += 1
        rows.append({"slug": r["slug"], "org": r["org"], "family": fam, "spelling": h["spelling"],
                     "bytes": h["bytes"], "holder": h["holder"], "class": cls})
        break

PERMISSIVE = {"MIT", "Apache-2.0", "BSD", "ISC", "Unlicense"}
COPYLEFT   = {"GPL-3.0", "GPL-2.0", "AGPL-3.0", "LGPL", "MPL-2.0"}
print(f"=== grant files read: {len(rows)} ===\n")
print(f"{'family':<14} {'read':>5} {'names an ENTITY':>16} {'BOILERPLATE':>12} {'no line':>8} {'placeable':>10}")
for fam in sorted(per_family, key=lambda f: -per_family[f]["read"]):
    v = per_family[fam]
    rate = 100 * v["entity"] / v["read"] if v["read"] else 0
    print(f"{fam:<14} {v['read']:>5} {v['entity']:>16} {v['boiler']:>12} {v['none']:>8} {rate:>9.1f} %")
tot = {"read": len(rows), "entity": sum(1 for r in rows if r["class"] == "entity")}
perm = [r for r in rows if r["family"] in PERMISSIVE]
cl   = [r for r in rows if r["family"] in COPYLEFT]
print()
print(f"ALL            {tot['read']:>5} {tot['entity']:>16} "
      f"{sum(1 for r in rows if r['class'].startswith('boiler')):>12} "
      f"{sum(1 for r in rows if r['class']=='none'):>8} "
      f"{100*tot['entity']/tot['read']:>9.1f} %")
print(f"  PERMISSIVE families  : {sum(1 for r in perm if r['class']=='entity')}/{len(perm)} = "
      f"{100*sum(1 for r in perm if r['class']=='entity')/len(perm):.1f} % name an entity")
print(f"  COPYLEFT families    : {sum(1 for r in cl if r['class']=='entity')}/{len(cl)} = "
      f"{100*sum(1 for r in cl if r['class']=='entity')/len(cl) if cl else 0:.1f} % name an entity")
print()
print("=== every COPYLEFT body, printed (168-R1: the claim is checkable) ===")
for r in cl:
    print(f"  {r['slug']:<48} {r['family']:<9} {r['bytes']:>7} B  holder={r['holder']!r}")
print()
print("=== every Apache body whose appendix is UNFILLED (Trend 891) ===")
for r in rows:
    if r["family"] == "Apache-2.0" and r["class"] == "boiler-APACHE-APPENDIX":
        print(f"  {r['slug']:<48} {r['bytes']:>7} B")
print()
print("=== the ENTITIES this channel actually yielded, by org ===")
byorg = defaultdict(set)
for r in rows:
    if r["class"] == "entity":
        byorg[r["org"]].add(r["holder"])
for o in sorted(byorg):
    print(f"  {o:<24} {sorted(byorg[o])}")
json.dump({"rows": rows, "per_family": dict(per_family)},
          open(os.path.join(HERE, "placeability.json"), "w"), indent=1, sort_keys=True)
