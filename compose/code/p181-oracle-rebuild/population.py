#!/usr/bin/env python3
"""pass 181 / 181-P1 step 1: BOUND THE POPULATION, and say how (Pattern 527).

The nomination prices 914 slugs x 135 cells ~= 123,000 probes. That will not be spent. The
principled bound is not a random sample: an ACCUSATION requires a PUBLISHED LICENCE CELL to disagree
with, so the only slugs that can produce one are the oracle-absent slugs that appear in a table row
whose cell names a licence. Everything else is unprobeable by construction, not unprobed.

172-R1: never `git blame` -- dated by the earliest `## ... pass N` section. ZERO network here.
"""
import os, re, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEC  = re.compile(r"^##+ .*?\bpass\s+(\d{1,3})\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
# 178-D3: word-bound every family term. 180-D6: AGPL/LGPL before GPL, and GPL never by `AFFERO`.
FAM = [("AGPL", r"\bagpl"), ("LGPL", r"\blgpl"), ("GPL", r"\bgpl\b|general public"),
       ("Apache", r"\bapache\b"), ("MIT", r"\bmit\b"), ("BSD", r"\bbsd\b"),
       ("MPL", r"\bmpl\b|mozilla"), ("EPL", r"\bepl\b|eclipse"), ("ISC", r"\bisc\b"),
       ("CC", r"\bcc[\s-]?by\b|\bcc0\b|creative commons"), ("Unlicense", r"unlicense"),
       ("zlib", r"\bzlib\b"), ("BUSL", r"\bbusl\b|business source"), ("SSPL", r"\bsspl\b"),
       ("Elastic", r"elastic licen"), ("PolyForm", r"polyform"), ("FSL", r"\bfsl\b")]
NEG = re.compile(r"noassertion|unlicensed|no licen|^\?$|^-$|^—$|none", re.I)

def fams_of(s):
    s = s.lower()
    return {f for f, p in FAM if re.search(p, s)}

first, cat, cells = {}, set(), collections.defaultdict(list)
for f in FILES:
    cur = None
    for i, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"), 1):
        m = SEC.match(line)
        if m: cur = int(m.group(1)); continue
        for s in SLUG.findall(line):
            s = s.rstrip(".").rstrip("/"); cat.add(s)
            if cur is not None and (s not in first or cur < first[s]): first[s] = cur
        if not line.lstrip().startswith("|"): continue
        parts = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(parts) < 2: continue
        ms = SLUG.findall(line)
        if len(set(m.lower() for m in ms)) != 1: continue      # 164-R4: one repo per row only
        slug = ms[0].rstrip(".").rstrip("/")
        for c in parts[1:4]:
            cf = fams_of(c)
            if cf or NEG.search(c):
                cells[slug].append({"file": f, "line": i, "cell": c[:140],
                                    "fams": sorted(cf), "neg": bool(NEG.search(c)) and not cf})
                break

oracle = set()
for l in open(os.path.join(ROOT, "compose/code/p167-ownership/multi_hits.tsv"),
              encoding="utf-8", errors="replace"):
    p = l.split("\t")
    if p and p[0].strip(): oracle.add(p[0].strip())

absent = {s for s in cat if s not in oracle}
pop = sorted(s for s in absent if s in cells)
NEWEST = max(first.values()) if first else 0
buck = collections.Counter()
for s in pop:
    p = first.get(s)
    buck["undated" if p is None else ("last10" if p > NEWEST-10 else
         ("151-170" if p > NEWEST-30 else "<=150"))] += 1

print(f"catalogued slugs (working tree)        : {len(cat)}")
print(f"oracle slugs (p167, frozen 14 passes)  : {len(oracle)}")
print(f"absent from oracle                     : {len(absent)}  ({100*len(absent)/len(cat):.1f} %)")
print(f"absent AND carrying a published cell   : {len(pop)}   <-- THE BOUNDED POPULATION")
print(f"  the other {len(absent)-len(pop)} absent slugs have no licence cell to contradict:")
print(f"  they are prose mentions, not catalogue rows -- unprobeable, not unprobed.")
print(f"newest pass section seen               : {NEWEST}")
print(f"population by age bucket               : {dict(buck)}")
json.dump({"catalogued": len(cat), "oracle": len(oracle), "absent": len(absent),
           "population": pop, "cells": {s: cells[s] for s in pop},
           "first_pass": {s: first.get(s) for s in pop}, "newest": NEWEST,
           "buckets": dict(buck)},
          open(os.path.join(HERE, "population.json"), "w"), indent=1)
