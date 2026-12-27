#!/usr/bin/env python3
"""pass 184 -- 184-P3: if `Pattern 544`'s repair is worth 0.0 points on 120 bodies, WHAT explains
the 88 misses? Zero network: every body is already committed.

Each miss is classified by reading the body, cheapest cause first. A body is charged to exactly one
cause -- the FIRST that applies -- so the percentages sum.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
rows = json.load(open(os.path.join(ROOT, "compose", "code", "p182-band-audit", "preseal.json")))
OLD_TITLE = "The MIT License (MIT)"
CANON_TITLES = {"MIT License", "The MIT License (MIT)", "The MIT License", "MIT LICENSE", ""}

def predict(blob, holder_bytes=True, title=True, trailing=True):
    txt = blob.decode("utf-8", "replace")
    firstline = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m:
        return None, None, firstline
    rest = m.group(1).strip()
    n = len(rest.encode()) if holder_bytes else len(rest)
    v = 1052 + n + (10 * (firstline.strip() == OLD_TITLE) if title else 0)
    if trailing:
        v -= 1 * (not blob.endswith(b"\n"))
    return v, rest, firstline

mit = [r for r in rows if r.get("mit_verb")]
band = [r for r in mit if r["bytes"] < 1500]
older = [r for r in band if "p181" not in r["dir"]]

causes, detail = {}, []
for r in older:
    p = os.path.join(ROOT, r["dir"], r["file"])
    if not os.path.exists(p):
        continue
    blob = open(p, "rb").read()
    pred, holder, firstline = predict(blob)
    if pred is None:
        continue                                   # unscoreable, not a miss
    d = len(blob) - pred
    if d == 0:
        continue                                   # a hit
    txt = blob.decode("utf-8", "replace")
    flat = re.sub(r"\s+", " ", txt)
    ncopy = len(re.findall(r"Copyright \(c\)", txt, re.I))
    pred_char, _, _ = predict(blob, holder_bytes=False)
    bytechar = len(holder.encode()) - len(holder)
    # --- cheapest cause first; each body charged to exactly ONE
    if bytechar and abs(d) == abs(bytechar):
        cause = "byte/character difference in the holder"
    elif ncopy > 1:
        cause = "a SECOND copyright line"
    elif firstline.strip() not in CANON_TITLES:
        cause = "a non-canonical TITLE line"
    elif '\\"' in txt or '\\n' in txt:
        cause = "literal backslash escapes in the body"
    elif "  " in txt.replace("\n", " ").strip():
        cause = "double spaces / reflowed whitespace"
    elif not re.search(r"THE SOFTWARE IS PROVIDED \"AS IS\"", txt, re.I):
        cause = "a MODIFIED template (warranty clause altered)"
    else:
        cause = "unexplained residual"
    causes[cause] = causes.get(cause, 0) + 1
    detail.append({"file": r["file"], "dir": r["dir"], "bytes": len(blob), "delta": d,
                   "holder": holder[:60], "bytechar": bytechar, "ncopy": ncopy,
                   "title": firstline.strip()[:50], "cause": cause})

json.dump(detail, open(os.path.join(HERE, "misses.json"), "w"), indent=1, sort_keys=True)
tot = sum(causes.values())
print(f"=== 184-P3 -- the {tot} misses in pass 182's 120-body older half, classified by READING ===")
for c, n in sorted(causes.items(), key=lambda kv: -kv[1]):
    print(f"  {n:>3}  ({100*n/tot:>5.1f} %)  {c}")
bc = causes.get("byte/character difference in the holder", 0)
nonenc = tot - bc
print(f"\nNOT holder-encoding : {nonenc}/{tot} = {100*nonenc/tot:.1f} %   (sealed bar >= 50 %)")
print(f"holder-encoding     : {bc}/{tot} = {100*bc/tot:.1f} %   (sealed bar <= 10 %)")
