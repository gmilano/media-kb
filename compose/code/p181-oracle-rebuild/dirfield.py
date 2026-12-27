#!/usr/bin/env python3
"""pass 181 / 181-P2: how many catalogued rows rest on a claim NOBODY READ?

180-R7 found a directory stating Apache-2.0 for a GPL-3 project; 180-R8 found a fork whose grant
names its upstream. Both were caught only because the FILE was read. This finds every catalogue row
whose licence cell cites a DIRECTORY, a LISTING or a SIBLING rather than a file.

178-D3 word-bound; 180-D1 no `--` before a pattern (no shell at all); 180-D2 split on the LAST colon.
"""
import os, re, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
# the vocabulary of a claim that was LISTED rather than READ
CITED = [("directory", r"\blisted as\b|\bper the directory\b|\bthe directory (?:states|says)\b|"
                       r"\bdirectory (?:field|listing)\b"),
         ("openalternative", r"\bopenalternative\b"),
         ("sourceforge", r"\bsourceforge\b"),
         ("gitlab-explore", r"gitlab\.com/explore"),
         ("badge-only", r"\bbadge(?: only|\b[^|]{0,30}not read)"),
         ("sibling", r"\bsame (?:licence|license) as\b|\bas (?:its )?upstream\b|\bper the parent\b")]
# a cell that says the file WAS read is the control group -- it must NOT be counted
READ = re.compile(r"\bread in full\b|\bB raw\b|\bbytes? read\b|\bfile read\b|\d{3,6}\s*B\b", re.I)

rows, byclass = [], collections.Counter()
for f in FILES:
    for i, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"), 1):
        if not line.lstrip().startswith("|"): continue
        ms = SLUG.findall(line)
        if len(set(m.lower() for m in ms)) != 1: continue        # 164-R4: one repo per row
        slug = ms[0].rstrip(".").rstrip("/")
        parts = [c.strip() for c in line.strip().strip("|").split("|")]
        for c in parts[1:5]:
            hit = [k for k, p in CITED if re.search(p, c, re.I)]
            if hit:
                rows.append({"slug": slug, "file": f, "line": i, "cell": c[:150],
                             "classes": hit, "also_says_read": bool(READ.search(c))})
                for k in hit: byclass[k] += 1
                break

print(f"catalogue rows whose licence cell CITES rather than READS: {len(rows)}   [181-P2 bar: >= 6]")
print(f"  by class: {dict(byclass)}")
print(f"  of these, cells that ALSO report bytes/read: "
      f"{sum(1 for r in rows if r['also_says_read'])} (control group -- not pure citations)")
pure = [r for r in rows if not r["also_says_read"]]
print(f"  PURE citations (nothing read): {len(pure)}")
print(f"  distinct slugs: {len({r['slug'] for r in pure})}")
for r in pure:
    print(f"    {r['slug']:42s} {r['file']}:{r['line']}  {r['classes']}  {r['cell'][:88]!r}")
json.dump({"rows": rows, "pure": pure, "byclass": dict(byclass)},
          open(os.path.join(HERE, "dirfield.json"), "w"), indent=1)
