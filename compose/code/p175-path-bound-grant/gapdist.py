#!/usr/bin/env python3
"""pass 175, nomination 4: does the oracle's coverage gap CONCENTRATE in the rows that matter?
174-P6 measured 780 of 4,284 catalogued slugs absent from the committed oracle and a perfect
containment control. A uniform gap is harmless; a gap concentrated in recent rows is a silent hole
in `make gate`.

DATING RULE. 172-R1 forbids `git blame` as a row-CREATION date, and `make term` proved the `## `
section heading buys 100 % of the as-of attribution. So a slug is dated by the EARLIEST pass section
it appears in -- the same bound, zero network calls, zero `git log`."""
import os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEC = re.compile(r"^##+ .*?\bpass\s+(\d{1,3})\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
first = {}
for f in FILES:
    cur = None
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        m = SEC.match(line)
        if m:
            cur = int(m.group(1)); continue
        for s in SLUG.findall(line):
            s = s.rstrip(".").rstrip("/")
            if cur is None: continue
            if s not in first or cur < first[s]: first[s] = cur
oracle = set()
for l in open(os.path.join(HERE, "..", "p167-ownership", "multi_hits.tsv"), encoding="utf-8", errors="replace"):
    p = l.split("\t")
    if p: oracle.add(p[0].strip())
cat = set()
for l in open(os.path.join(HERE, "..", "p173-redundant-terminator", "census_slugs.txt"), encoding="utf-8", errors="replace"):
    if l.strip(): cat.add(l.strip())
absent = {s for s in cat if s not in oracle}
print("— nomination 4: is the oracle gap UNIFORM? —")
print(f"  catalogued slugs (committed census) : {len(cat)}")
print(f"  oracle slugs                        : {len(oracle)}")
print(f"  absent from oracle                  : {len(absent)}  ({100*len(absent)/len(cat):.1f} %)")
print(f"  CONTAINMENT CONTROL, oracle slugs not in the census: {len(oracle - cat)} (174-P6 measured 0)")
dated = {s: p for s, p in first.items() if s in cat}
print(f"  catalogued slugs datable by SECTION : {len(dated)} of {len(cat)} "
      f"({100*len(dated)/len(cat):.1f} %) -- the rest sit above any pass heading")
buckets = [("pass <= 149 (older than 150)", lambda p: p <= 149),
           ("pass 150-164", lambda p: 150 <= p <= 164),
           ("pass 165-174 (the last 10)", lambda p: 165 <= p <= 174)]
rates = {}
for name, fn in buckets:
    g = [s for s, p in dated.items() if fn(p)]
    a = [s for s in g if s in absent]
    r = 100 * len(a) / len(g) if g else 0.0
    rates[name] = (len(g), len(a), r)
    print(f"    {name:30s} n={len(g):5d}  absent={len(a):5d}  rate={r:5.1f} %")
old = rates["pass <= 149 (older than 150)"][2]; new = rates["pass 165-174 (the last 10)"][2]
print(f"\n  RATIO recent / old : {new/old:.2f}x" if old else "  old rate is 0")
print(f"  nomination 4's bar : >= 3.00x    => {'CONFIRMED' if old and new/old >= 3 else 'REFUTED'}")
