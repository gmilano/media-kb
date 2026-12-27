#!/usr/bin/env python3
"""Pass 182 pre-seal denominator rebuild. Zero network.
Honours: 178-D1 (binary read), 167-R5 (grant verb on FLATTENED whitespace),
179-D1 (no shell-interpolated patterns), 168-R1 (controls PRINTED, not asserted).
"""
import os, json, re, hashlib

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
DIRS = [
    "compose/code/p174-absent-exemplar/bodies",
    "compose/code/p175-path-bound-grant/bodies",
    "compose/code/p175-path-bound-grant/nt_bodies",
    "compose/code/p176-uncovered-row/exhibits",
    "compose/code/p179-carve-out/bodies_new",
    "compose/code/p179-carve-out/bodies_upcase",
    "compose/code/p179-carve-out/exhibits",
    "compose/code/p180-frozen-oracle/exhibits",
    "compose/code/p181-oracle-rebuild/bodies",
]

GRANT = "to deal in the software without restriction"          # 167-R5
PERMISSION = "permission is hereby granted, free of charge"

def flat(b):
    return re.sub(r"\s+", " ", b.decode("utf-8", "replace")).strip().lower()

rows = []
for d in DIRS:
    p = os.path.join(ROOT, d)
    for fn in sorted(os.listdir(p)):
        fp = os.path.join(p, fn)
        if not os.path.isfile(fp):
            continue
        with open(fp, "rb") as fh:              # 178-D1 binary
            raw = fh.read()
        f = flat(raw)
        rows.append({
            "dir": d, "file": fn, "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest()[:16],
            "mit_verb": GRANT in f,
            "mit_permission": PERMISSION in f,
            "first_line": raw.decode("utf-8", "replace").split("\n")[0].strip()[:90],
        })

mit = [r for r in rows if r["mit_verb"]]
sub1500 = [r for r in mit if r["bytes"] < 1500]
print("=== PRE-SEAL DENOMINATOR REBUILD (pass 182) ===")
print("bodies committed TOTAL          :", len(rows))
print("  of which pass 174-180         :", len([r for r in rows if "p181" not in r["dir"]]))
print("  of which pass 181             :", len([r for r in rows if "p181" in r["dir"]]))
print("MIT by GRANT VERB               :", len(mit))
print("MIT by verb AND under 1,500 B   :", len(sub1500))
print("MIT by verb AND >= 1,500 B      :", len(mit) - len(sub1500))

# ---- PRINTED CONTROLS (168-R1): never asserted ----
print()
print("=== CONTROLS, PRINTED ===")
must_hit = [r for r in rows if r["bytes"] in (1057, 1058) and r["mit_verb"]]
print("MUST-HIT  bodies at 1,057/1,058 B matching the verb :", len(must_hit), "(expect > 0)")
nonmit = [r for r in rows if not r["mit_verb"] and not r["mit_permission"]]
print("MUST-MISS bodies matching NEITHER MIT marker        :", len(nonmit), "(expect > 0)")
print("verb-hits that do NOT carry the permission opener   :",
      len([r for r in mit if not r["mit_permission"]]), "(a widened-window check)")

json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "preseal.json"), "w"), indent=1)
print()
print("frozen ->", "compose/code/p182-band-audit/preseal.json")
