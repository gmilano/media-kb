#!/usr/bin/env python3
"""Orphan / placeholder row detector. Fence-aware (163-R9). Run AFTER the writes (161-R6)."""
import re, os, sys
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
PLACEHOLDER = re.compile(r'^\s*(nombre|name|repo|licencia|licen[sc]e|descripci[oó]n|description|'
                         r'por completar|tbd|todo|xxx|placeholder|ejemplo|example|\.\.\.|—|-)\s*$', re.I)
root = sys.argv[1] if len(sys.argv) > 1 else "."
total = emdash = placeholder = 0
hits = []
for f in FILES:
    p = os.path.join(root, f)
    infence = False
    for n, line in enumerate(open(p, encoding="utf-8"), 1):
        s = line.strip()
        if s.startswith("```"): infence = not infence; continue
        if infence or not s.startswith("|"): continue
        if re.match(r'^\|[\s:|-]+\|$', s): continue
        total += 1
        cells = [c.strip() for c in s.strip().strip("|").split("|")]
        if cells and all(re.fullmatch(r'[—\-–\s]*', c) for c in cells):
            emdash += 1; hits.append((f, n, "ALL-EM-DASH", s[:110])); continue
        filled = [c for c in cells if c]
        if len(filled) >= 2 and all(PLACEHOLDER.match(c) for c in filled):
            placeholder += 1; hits.append((f, n, "PLACEHOLDER", s[:110]))
print(f"table rows analysed : {total}")
print(f"all-em-dash rows    : {emdash}")
print(f"placeholder rows    : {placeholder}")
for h in hits[:25]: print("  ", h)
