#!/usr/bin/env python3
"""pass 184 -- the MIT byte screen with the term 184-P3 actually found: TITLELESSNESS.

`Pattern 517`  : MIT = 1,057 + len(holder)
`Pattern 544`  : + holder in BYTES, + title delta for 'The MIT License (MIT)'   -> +0.0 points on 120
HERE           : + a TITLELESS term. 42 of 88 misses sit at delta exactly -13, and their first line
                 IS the copyright line: the body has no title at all, and 'MIT License\\n\\n' is
                 exactly 13 bytes. Pass 181 named the titleless GRANT and never put it in the SCREEN.
Zero network. Every body already committed.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
rows = json.load(open(os.path.join(ROOT, "compose", "code", "p182-band-audit", "preseal.json")))
OLD = "The MIT License (MIT)"

def predict(blob, titleless_term):
    txt = blob.decode("utf-8", "replace")
    firstline = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m:
        return None
    rest = m.group(1).strip()
    v = 1052 + len(rest.encode())
    if firstline.strip() == OLD:
        v += 10
    elif titleless_term and firstline.strip().lower().startswith("copyright"):
        v -= 13                      # no title line at all: 'MIT License' + 2 newlines
    if not blob.endswith(b"\n"):
        v -= 1
    return v

def score(subset, titleless_term):
    e = s = u = 0
    for r in subset:
        p = os.path.join(ROOT, r["dir"], r["file"])
        if not os.path.exists(p):
            u += 1; continue
        blob = open(p, "rb").read()
        pred = predict(blob, titleless_term)
        if pred is None:
            u += 1; continue
        s += 1; e += (len(blob) == pred)
    return e, s, (round(100 * e / s, 1) if s else None), u

mit = [r for r in rows if r.get("mit_verb")]
band = [r for r in mit if r["bytes"] < 1500]
older = [r for r in band if "p181" not in r["dir"]]
fresh = [r for r in band if "p181" in r["dir"]]
print("=== the MIT byte screen, with and without the TITLELESS term ===")
print(f"{'population':<34}{'P544 (no titleless)':>22}{'+ titleless':>16}{'lift':>9}")
for name, sub in (("pass 182 older half (THE BAR)", older), ("pass 181 fresh half", fresh),
                  ("the whole sub-1,500 B band", band)):
    a = score(sub, False); b = score(sub, True)
    print(f"{name:<34}{f'{a[0]}/{a[1]} = {a[2]} %':>22}{f'{b[0]}/{b[1]} = {b[2]} %':>16}"
          f"{f'{b[2]-a[2]:+.1f} pt':>9}")
