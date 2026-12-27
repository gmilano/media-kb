#!/usr/bin/env python3
"""pass 180: novelty-check every candidate slug at 0 occurrences before it is verified.
180-D1: never `--` before a grep pattern. Done in Python here, so the corpus is explicit."""
import os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
corpus = "".join(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read() for f in FILES)
rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "candidates.tsv"), encoding="utf-8") if l.strip()]
novel, held = [], []
for r in rows:
    if len(r) < 4: continue
    slug = r[0]
    # 173-R7: check the SLUG, never a bare project name across sibling repositories
    n = corpus.count(slug)
    (novel if n == 0 else held).append((slug, int(r[1]), r[2], r[3], r[4] if len(r) > 4 else ""))
novel.sort(key=lambda x: -x[1])
print(f"candidate slugs : {len(rows)}")
print(f"already held    : {len(held)}  ({100*len(held)/len(rows):.1f} %)")
print(f"NOVEL (0 occurrences) : {len(novel)}   [180-P2 bar: >= 40]")
print("\n-- novel, by stars --")
for s, st, lic, push, desc in novel[:60]:
    print(f"  {st:7d}  {lic:16s} {push}  {s:46s} {desc[:70]}")
json.dump([{"slug": s, "stars": st, "badge": lic, "pushed": p, "desc": d} for s, st, lic, p, d in novel],
          open(os.path.join(HERE, "novel_slugs.json"), "w"), indent=1)
