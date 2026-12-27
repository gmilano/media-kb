#!/usr/bin/env python3
"""pass 181 / 181-P3 + 181-P5: score `Pattern 517` and `Pattern 529` over EVERY licence body this
KB has committed -- 563 files across passes 174-180, not the 19 and 43 of one pass.

179-D4: this module is never EXECUTED to test that it parses. 164-R6/178-D1: every read is BINARY.
180-D6: the family classifier is IMPORTED from the committed p180 implementation, not re-typed, so
the two cannot drift (173-R5).
"""
import os, re, json, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "compose/code/p180-frozen-oracle"))
from family import classify, TITLE, BODY, CANON

BODYDIRS = ["compose/code/p175-path-bound-grant/nt_bodies", "compose/code/p175-path-bound-grant/bodies",
            "compose/code/p180-frozen-oracle/exhibits", "compose/code/p174-absent-exemplar/bodies",
            "compose/code/p179-carve-out/exhibits", "compose/code/p179-carve-out/bodies_new",
            "compose/code/p179-carve-out/bodies_upcase", "compose/code/p176-uncovered-row/exhibits"]
OLD = "The MIT License (MIT)"

def mit_predict_v517(blob: bytes):
    """Pattern 517 exactly as published at pass 177 and scored 14/19 at pass 180."""
    txt   = blob.decode("utf-8", "replace")
    first = next((l for l in txt.splitlines() if l.strip()), "")
    m     = re.search(r"Copyright \(c\) (.+)", txt)
    if not m: return None
    rest  = m.group(1).strip()
    return (1052 + len(rest.encode()) + 10 * (first.strip() == OLD)
            - 1 * (not blob.endswith(b"\n")))

# 181-D1: the first draft included `subject to the following`, which is a CLAUSE OF THE CANONICAL
# MIT GRANT -- it matched all 169 MIT bodies and made the new form unscoreable everywhere. Trend 861
# reproducing in this pass's own code. The surviving terms occur in NO canonical MIT template; each
# is checked against the committed corpus below and printed, never asserted (168-R1).
MODIFIED = re.compile(r"all rights reserved|additional terms|these terms apply|"
                      r"enterprise edition|where the apache license", re.I)

def mit_predict_v181(blob: bytes):
    """181-P3: the three terms pass 180 decomposed, added.
         T1  the `The MIT License (MIT)` title variant costs its REAL width, not a flat +10
         T2  the notice may carry NO `(c)` marker -- `Copyright 2023 Oliver Lau` is scoreable
         T3  a MODIFIED notice is declared UNSCOREABLE rather than scored and missed
    Returns (predicted_bytes | None, reason_if_none)."""
    txt   = blob.decode("utf-8", "replace")
    first = next((l for l in txt.splitlines() if l.strip()), "")
    flat  = re.sub(r"\s+", " ", txt)
    if MODIFIED.search(flat):
        return None, "modified notice (T3)"
    m = re.search(r"Copyright \(c\) (.+)", txt)
    marker = 0
    if not m:                                              # T2
        m = re.search(r"Copyright (?:\u00a9 )?(\d.+)", txt)
        marker = -4                                        # `(c) ` is 4 bytes
        if not m: return None, "no copyright notice at all"
    rest = m.group(1).strip()
    t = first.strip()
    title_cost = 0
    if t == OLD: title_cost = len(OLD.encode()) - len("MIT License")      # T1: the REAL width
    elif re.fullmatch(r"MIT License", t): title_cost = 0
    elif not re.search(r"MIT", t, re.I): title_cost = -len("MIT License\n\n".encode())
    return (1052 + len(rest.encode()) + title_cost + marker
            - 1 * (not blob.endswith(b"\n"))), None

rows = []
for d in BODYDIRS:
    p = os.path.join(ROOT, d)
    for f in sorted(os.listdir(p)):
        fp = os.path.join(p, f)
        if not os.path.isfile(fp): continue
        raw = open(fp, "rb").read()
        fam, how = classify(raw)
        rows.append({"dir": d, "file": f, "bytes": len(raw), "family": fam, "how": how, "raw": raw})

# ---------- 181-P5: Pattern 529, each stage scored SEPARATELY ----------
def title_only(raw):
    head = re.sub(r"\s+", " ", raw.decode("utf-8", "replace").strip()[:400])
    for n, pat in TITLE:
        if re.search(pat, head, re.I): return n
    return "UNKNOWN"

tot = len(rows)
unk_full  = sum(1 for r in rows if r["family"] == "UNKNOWN")
unk_title = sum(1 for r in rows if title_only(r["raw"]) == "UNKNOWN")
by_how = collections.Counter(r["how"] for r in rows)
fams   = collections.Counter(r["family"] for r in rows)
mit    = [r for r in rows if r["family"] == "MIT"]
mit_title_stage = sum(1 for r in mit if title_only(r["raw"]) == "MIT")

print(f"=== Pattern 529 over ALL {tot} committed bodies (published: 0 UNKNOWN over 43) ===")
print(f"  UNKNOWN, TITLE STAGE ALONE : {unk_title}  ({100*unk_title/tot:.1f} %)")
print(f"  UNKNOWN, full two-stage    : {unk_full}  ({100*unk_full/tot:.1f} %)   [181-P5 bar: >= 100]")
print(f"  resolved by               : {dict(by_how)}")
print(f"  families                  : {dict(fams.most_common())}")
print(f"  MIT bodies                : {len(mit)}; the TITLE stage alone reaches "
      f"{mit_title_stage} ({100*mit_title_stage/len(mit):.1f} %), "
      f"the BODY fallback carries {len(mit)-mit_title_stage}")

# ---------- 181-P3: Pattern 517, old form vs the three added terms ----------
res = []
for r in mit:
    raw = r["raw"]
    old = mit_predict_v517(raw)
    new, why = mit_predict_v181(raw)
    res.append({"file": f"{r['dir']}/{r['file']}", "bytes": len(raw),
                "v517": old, "v181": new, "unscoreable": why})
def score(key):
    sc = [x for x in res if x[key] is not None]
    ex = [x for x in sc if x[key] == x["bytes"]]
    return len(sc), len(ex)
n_old, e_old = score("v517"); n_new, e_new = score("v181")
print(f"\n=== Pattern 517 over the {len(mit)} committed MIT bodies ===")
print(f"  published form : scoreable {n_old:3d}  exact {e_old:3d}  "
      f"({100*e_old/n_old:.1f} % of scoreable, {100*e_old/len(mit):.1f} % of MIT)")
print(f"  + three terms  : scoreable {n_new:3d}  exact {e_new:3d}  "
      f"({100*e_new/n_new:.1f} % of scoreable, {100*e_new/len(mit):.1f} % of MIT)"
      f"   [181-P3 bar: >= 90 % of MIT]")
del_new = collections.Counter(x["v181"] - x["bytes"] for x in res if x["v181"] is not None)
print(f"  delta histogram (new form), most common: {dict(del_new.most_common(10))}")
print(f"  declared UNSCOREABLE by the new form: "
      f"{collections.Counter(x['unscoreable'] for x in res if x['unscoreable'])}")
json.dump({"bodies": tot, "unknown_title_stage": unk_title, "unknown_two_stage": unk_full,
           "by_how": dict(by_how), "families": dict(fams), "mit": len(mit),
           "mit_reached_by_title": mit_title_stage,
           "p517": {"scoreable": n_old, "exact": e_old},
           "p181": {"scoreable": n_new, "exact": e_new},
           "deltas": {str(k): v for k, v in del_new.items()},
           "rows": [{k: v for k, v in x.items()} for x in res]},
          open(os.path.join(HERE, "screen517.json"), "w"), indent=1)
