#!/usr/bin/env python3
"""pass 177 -- nomination 4: this KB cites 2026-12-02 many times. Trend 843 established that the
Omnibus delay reaches AI Act Art. 50(2) ALONE, and that 50(1)/(3)/(4) have applied since 2026-08-02.
So: how many of those citations frame 2026-12-02 as the deadline for a duty that is NOT 50(2)?

172-P2 / 173-R4: a dated section cannot be rewritten. This produces a FORWARD CORRECTION that NAMES
the rows; it edits nothing.
176-R2: a substring match is not a held fact -- every hit is printed with its line for a hand-read.
"""
import os, re, collections

FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))

# a citation is SCOPED if 50(2) / deepfake / the delay itself is named in the same line or either neighbour
SCOPED = re.compile(r"50\(2\)|art\.?\s*50\(2\)|deep\s?fake|deepfake|omnibus|digital omnibus|"
                    r"delay|postpon|grace period|already on the market|pre-existing systems", re.I)
# a citation is MIS-SCOPED if it is attached to a duty that is 50(1), 50(3) or 50(4)
OTHER = re.compile(r"50\(1\)|50\(3\)|50\(4\)|machine-readable|machine readable|disclos|"
                   r"emotion recognition|biometric categor|inform(?:ing)? (?:the )?(?:natural )?person|"
                   r"interact(?:ing|ion) with an ai|label(?:ling|ing)? obligation", re.I)

tot = 0
rows = collections.defaultdict(list)
for f in FILES:
    lines = open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read().splitlines()
    for i, l in enumerate(lines):
        if "2026-12-02" not in l:
            continue
        n = l.count("2026-12-02")
        tot += n
        ctx = " ".join(lines[max(0, i - 2): i + 3])
        if SCOPED.search(ctx):
            rows["SCOPED (50(2)/Omnibus named nearby)"].append((f, i + 1, n, l.strip()[:150]))
        elif OTHER.search(ctx):
            rows["MIS-SCOPED (attached to a 50(1)/(3)/(4) duty)"].append((f, i + 1, n, l.strip()[:150]))
        else:
            rows["BARE (no scope either way)"].append((f, i + 1, n, l.strip()[:150]))

print(f"  occurrences of 2026-12-02 in the eight content files: {tot}")
print(f"  nomination 4's denominator: 178   =>  {'REPRODUCES' if tot == 178 else 'DOES NOT REPRODUCE'}\n")
for k in ["SCOPED (50(2)/Omnibus named nearby)", "MIS-SCOPED (attached to a 50(1)/(3)/(4) duty)",
          "BARE (no scope either way)"]:
    v = rows[k]
    print(f"  {k:46} lines={len(v):4}  occurrences={sum(x[2] for x in v):4}")
mis = rows["MIS-SCOPED (attached to a 50(1)/(3)/(4) duty)"]
print(f"\n  bar (177-P4 clause 2): >= 20 mis-scoped occurrences AND >= 1 in compose/patterns.md")
inpat = [x for x in mis if x[0] == "compose/patterns.md"]
print(f"  result: {sum(x[2] for x in mis)} mis-scoped occurrences, {len(inpat)} line(s) in compose/patterns.md\n")
print("  MIS-SCOPED rows, NAMED for the forward correction (hand-read each -- 176-R2):")
for f, i, n, t in mis:
    print(f"   {f}:{i}  {t}")
