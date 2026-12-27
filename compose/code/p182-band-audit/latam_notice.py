#!/usr/bin/env python3
"""Nomination 3's committed-corpus half, pre-seal. Zero network.
Honours 44-R1 / 181-R2: FRONTIER CHECK every short token BEFORE using it.
"""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(HERE, "preseal.json")))

# Read the FULL notice line, not a grep of the file (180-R4: a notice read without its body)
import glob
ROOT = os.path.join(HERE, "..", "..", "..")

SUFFIXES = {
    "Ltda":          r"\bLtda\b",
    "S.A. de C.V.":  r"S\.\s?A\.\s?de\s?C\.\s?V\.",
    "S.A.":          r"\bS\.\s?A\.(?!\s?de)",
    "EIRELI":        r"\bEIRELI\b",
    "SciELO":        r"\bSciELO\b",
    "S.A.S":         r"\bS\.\s?A\.\s?S\b",
    "C.A.":          r"\bC\.\s?A\.\b",
}

print("=== FRONTIER CHECK FIRST (44-R1, 181-R2) ===")
print("Each short token measured word-bound vs substring over the 721 committed bodies.")
texts = {}
for r in rows:
    fp = os.path.join(ROOT, r["dir"], r["file"])
    with open(fp, "rb") as fh:
        texts[(r["dir"], r["file"])] = fh.read().decode("utf-8", "replace")

for name, pat in SUFFIXES.items():
    wb = [k for k, t in texts.items() if re.search(pat, t)]
    sub = [k for k, t in texts.items() if name.replace("\\", "") in t]
    print(f"  {name:14s} regex-bound {len(wb):4d}   naive-substring {len(sub):4d}")

print()
print("=== LATAM legal-form suffix in a COPYRIGHT NOTICE line (not anywhere in file) ===")
NOTICE = re.compile(r"^.*(copyright|\(c\)|©).*$", re.I | re.M)
hits = []
for (d, f), t in texts.items():
    for line in NOTICE.findall(t) and [m.group(0) for m in NOTICE.finditer(t)]:
        for name, pat in SUFFIXES.items():
            if re.search(pat, line):
                hits.append((d.split("/")[-2], f, name, line.strip()[:100]))
                break
seen = set(); uniq = []
for h in hits:
    if h[1] not in seen:
        seen.add(h[1]); uniq.append(h)
print("bodies whose NOTICE line carries a LATAM legal-form suffix :", len(uniq))
for h in uniq:
    print("   ", h[2], "|", h[1], "|", h[3])
