#!/usr/bin/env python3
"""pass 180, nomination 1 -- the REMEDY. `make coverage` read THREE frozen things, and the
nomination named only two of them.

    p167-ownership/multi_hits.tsv            the oracle, frozen at pass 167
    p173-redundant-terminator/census_slugs.txt   the catalogue, frozen at pass 173
    gapdist.py's own source                  `pass 165-174 (the last 10)`, HARDCODED  <-- unnamed

Measured at pass 180: rebuilding the census moves the ratio by -0.01x and moving the window moves it
by +1.98x. **The stale artefact that produced the published number was the one in the gate's own
source.** So this successor takes the census from the WORKING TREE and derives every bucket boundary
from the newest pass section it can see. Nothing to re-freeze, nothing to forget to rebuild.

172-R1: never `git blame`. A slug is dated by the earliest `## ...pass N` section it appears in --
the bound `make term` proved buys 100 % of the as-of attribution. ZERO network calls.
"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEC  = re.compile(r"^##+ .*?\bpass\s+(\d{1,3})\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")

first, cat = {}, set()
for f in FILES:
    cur = None
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        m = SEC.match(line)
        if m: cur = int(m.group(1)); continue
        for s in SLUG.findall(line):
            s = s.rstrip(".").rstrip("/")
            cat.add(s)
            if cur is not None and (s not in first or cur < first[s]): first[s] = cur

oracle = set()
for l in open(os.path.join(ROOT, "compose/code/p167-ownership/multi_hits.tsv"),
              encoding="utf-8", errors="replace"):
    p = l.split("\t")
    if p and p[0].strip(): oracle.add(p[0].strip())

NEWEST = max(first.values()) if first else 0          # derived, never hardcoded
absent = {s for s in cat if s not in oracle}
dated  = {s: p for s, p in first.items() if s in cat}

print("— make coverage, rebuilt (pass 180). Census: WORKING TREE. Window: DERIVED —")
print(f"  newest pass section seen            : {NEWEST}   (bucket boundaries follow from this)")
print(f"  catalogued slugs (working tree)     : {len(cat)}")
print(f"  oracle slugs (p167, still frozen)   : {len(oracle)}")
print(f"  absent from oracle                  : {len(absent)}  ({100*len(absent)/len(cat):.1f} %)")
print(f"  CONTAINMENT CONTROL oracle-not-in-census : {len(oracle - cat)}  (174-P6 measured 0)")
print(f"  datable by SECTION                  : {len(dated)} of {len(cat)} "
      f"({100*len(dated)/len(cat):.1f} %)")

bounds = [(f"pass <= {NEWEST-30}", lambda p: p <= NEWEST-30),
          (f"pass {NEWEST-29}-{NEWEST-10}", lambda p: NEWEST-29 <= p <= NEWEST-10),
          (f"pass {NEWEST-9}-{NEWEST} (last 10)", lambda p: NEWEST-9 <= p <= NEWEST)]
rates = {}
for name, fn in bounds:
    g = [s for s, p in dated.items() if fn(p)]
    a = [s for s in g if s in absent]
    r = 100*len(a)/len(g) if g else 0.0
    rates[name] = r
    print(f"    {name:34s} n={len(g):5d}  absent={len(a):5d}  rate={r:5.1f} %")
old = rates[f"pass <= {NEWEST-30}"]; new = rates[f"pass {NEWEST-9}-{NEWEST} (last 10)"]
print(f"  RATIO last-10 / old : {new/old:.2f}x" if old else "  old rate is 0")
print(f"\n  165-R9 STATUS: the oracle (p167) is {NEWEST-167} passes old. The CENSUS and the WINDOW "
      f"are no longer frozen —\n  they are derived on every run, so neither can go stale again. "
      f"Rebuilding the ORACLE still needs network\n  and is the standing debt; the two cheap thirds "
      f"of 165-R9 are paid.")
json.dump({"newest_pass": NEWEST, "catalogued": len(cat), "oracle": len(oracle),
           "absent": len(absent), "rate": round(100*len(absent)/len(cat), 2),
           "containment_control": len(oracle - cat),
           "ratio": None if not old else round(new/old, 2),
           "buckets": {k: round(v, 2) for k, v in rates.items()}},
          open(os.path.join(HERE, "coverage180.json"), "w"), indent=1)
