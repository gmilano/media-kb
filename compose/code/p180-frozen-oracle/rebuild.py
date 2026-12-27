#!/usr/bin/env python3
"""pass 180, nomination 1: REBUILD the census `make coverage` reads.

165-R9 is six passes unrebuilt. `make coverage` reads two artefacts frozen at passes 167 and 173
(`p167-ownership/multi_hits.tsv`, `p173-redundant-terminator/census_slugs.txt`), so every figure it
prints is a statement about the KB as it stood at pass 170.

ZERO NETWORK. Same slug regex and same DATING RULE as `gapdist.py` (172-R1: never `git blame`; a slug
is dated by the earliest `## ...pass N` section it appears in). The only thing that changes is that
the catalogued population is read from the WORKING TREE instead of from a file written at pass 173.
"""
import os, re, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEC = re.compile(r"^##+ .*?\bpass\s+(\d{1,3})\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")

first, allslugs = {}, set()
for f in FILES:
    cur = None
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        m = SEC.match(line)
        if m:
            cur = int(m.group(1)); continue
        for s in SLUG.findall(line):
            s = s.rstrip(".").rstrip("/")
            allslugs.add(s)
            if cur is None: continue
            if s not in first or cur < first[s]: first[s] = cur

frozen_cat = {l.strip() for l in open(os.path.join(ROOT, "compose/code/p173-redundant-terminator/census_slugs.txt"),
                                     encoding="utf-8", errors="replace") if l.strip()}
oracle = set()
for l in open(os.path.join(ROOT, "compose/code/p167-ownership/multi_hits.tsv"), encoding="utf-8", errors="replace"):
    p = l.split("\t")
    if p and p[0].strip(): oracle.add(p[0].strip())

print("=" * 78)
print("NOMINATION 1 -- the oracle rebuilt from the working tree (zero network)")
print("=" * 78)
print(f"  frozen census (p173 artefact)        : {len(frozen_cat)}")
print(f"  REBUILT census (working tree)        : {len(allslugs)}")
print(f"  movement                             : {len(allslugs)-len(frozen_cat):+d}  "
      f"(nomination 1's bar: >= +150 or <= -150)")
print(f"  in rebuilt, not in frozen            : {len(allslugs - frozen_cat)}")
print(f"  in frozen, not in rebuilt            : {len(frozen_cat - allslugs)}")
print(f"  oracle slugs                         : {len(oracle)}")
print(f"  CONTAINMENT CONTROL oracle-not-in-REBUILT : {len(oracle - allslugs)}")
print(f"  CONTAINMENT CONTROL oracle-not-in-frozen  : {len(oracle - frozen_cat)}")

def report(name, cat):
    absent = {s for s in cat if s not in oracle}
    rate = 100*len(absent)/len(cat)
    dated = {s: p for s, p in first.items() if s in cat}
    print(f"\n  --- {name} ---")
    print(f"  catalogued : {len(cat)}   absent from oracle : {len(absent)}  ({rate:.1f} %)")
    print(f"  datable by SECTION : {len(dated)} of {len(cat)} ({100*len(dated)/len(cat):.1f} %)")
    buckets = [("pass <= 149", lambda p: p <= 149),
               ("pass 150-164", lambda p: 150 <= p <= 164),
               ("pass 165-169", lambda p: 165 <= p <= 169),
               ("pass 170-179 (the real last 10)", lambda p: 170 <= p <= 179)]
    out = {}
    for bn, fn in buckets:
        g = [s for s, p in dated.items() if fn(p)]
        a = [s for s in g if s in absent]
        r = 100*len(a)/len(g) if g else 0.0
        out[bn] = (len(g), len(a), r)
        print(f"    {bn:34s} n={len(g):5d}  absent={len(a):5d}  rate={r:5.1f} %")
    old = out["pass <= 149"][2]; new = out["pass 170-179 (the real last 10)"][2]
    ratio = new/old if old else float('nan')
    print(f"    RATIO (real last 10) / old : {ratio:.2f}x")
    # the bucket gapdist.py actually prints, kept so the two are comparable
    g = [s for s, p in dated.items() if 165 <= p <= 174]
    a = [s for s in g if s in absent]
    r165 = 100*len(a)/len(g) if g else 0.0
    print(f"    [gapdist's frozen bucket 165-174] n={len(g):5d} absent={len(a):5d} rate={r165:5.1f} %"
          f"  ratio={r165/old if old else float('nan'):.2f}x")
    return {"n": len(cat), "absent": len(absent), "rate": round(rate, 2),
            "ratio_real_last10": None if old == 0 else round(ratio, 2),
            "ratio_frozen_bucket": None if old == 0 else round(r165/old, 2),
            "buckets": {k: {"n": v[0], "absent": v[1], "rate": round(v[2], 2)} for k, v in out.items()}}

a = report("FROZEN census (what make coverage prints)", frozen_cat)
b = report("REBUILT census (working tree)", allslugs)
print("\n  MOVEMENT, frozen -> rebuilt:")
print(f"    catalogued count   : {a['n']} -> {b['n']}   ({b['n']-a['n']:+d})   bar >= 150 abs")
print(f"    absent-from-oracle : {a['rate']} % -> {b['rate']} %   ({b['rate']-a['rate']:+.2f} pp)   bar >= 2.00 pp")
print(f"    recent/old ratio   : {a['ratio_frozen_bucket']}x -> {b['ratio_real_last10']}x")

# how many slugs sit in pass sections NEWER than the census freeze
newer = sorted({p for s, p in first.items() if p >= 174})
cnt = len([s for s, p in first.items() if p >= 174])
print(f"\n  slugs whose EARLIEST pass section is >= 174 (after the census freeze): {cnt}")
print(f"  of those, absent from the oracle BY CONSTRUCTION: "
      f"{len([s for s,p in first.items() if p>=174 and s not in oracle])}")

json.dump({"frozen": a, "rebuilt": b,
           "rebuilt_minus_frozen": sorted(allslugs - frozen_cat)[:50],
           "frozen_minus_rebuilt": sorted(frozen_cat - allslugs)[:50],
           "n_rebuilt_minus_frozen": len(allslugs - frozen_cat),
           "n_frozen_minus_rebuilt": len(frozen_cat - allslugs),
           "oracle_n": len(oracle)},
          open(os.path.join(HERE, "rebuild.json"), "w"), indent=1)
print("\n  wrote rebuild.json")
