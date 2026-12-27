#!/usr/bin/env python3
"""pass 183, `183-P2` -- THE MATCHER-STRING AUDIT, re-specified.

Pass 182's nomination 2 asked for matcher strings absent from >= 10 % of the whole corpus. The
pre-seal showed that is vacuous: 15 of 15 clear it, because a family matcher MUST be absent from
every body not of its family. `AFFERO` is absent from 97.9 % of the corpus and that is arithmetic,
not a defect -- 181-D4's class (a rule measured where it cannot fail) arriving inside a nomination.

Re-specified: each string is scored ONLY against the bodies it CLAIMS TO COVER, where membership is
decided by the COMMITTED title classifier (p180/family.py), never by the string under test.
167-R5 flattened; 178-D1 bytes; 48-L3 case as an explicit axis.
"""
import os, re, sys, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "compose", "code", "p180-frozen-oracle"))
from family import classify

bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    b = os.path.basename(dp)
    if b.startswith("bodies") or b.startswith("exhibits") or b.startswith("nt_bodies"):
        for fn in fns:
            p = os.path.join(dp, fn)
            if os.path.isfile(p) and not fn.startswith("._"):
                bodies[os.path.relpath(p, ROOT)] = open(p, "rb").read()
fam = {k: classify(v)[0] for k, v in bodies.items()}
flat = {k: re.sub(rb"\s+", b" ", v) for k, v in bodies.items()}
print(f"corpus: {len(bodies)} licence bodies committed on this tree")
print("  family census:", dict(collections.Counter(fam.values()).most_common()))

# string -> (the family it CLAIMS to cover, the bytes it keys on)
CLAIMS = [
 ("Copyright (c) ",                              "MIT",       b"Copyright (c) "),
 ("Permission is hereby granted",                "MIT",       b"Permission is hereby granted"),
 ("to deal in the Software without restriction", "MIT",       b"to deal in the Software without restriction"),
 ("MIT License (as a TITLE)",                    "MIT",       b"MIT License"),
 ("Apache License",                              "Apache",    b"Apache License"),
 ("GNU GENERAL PUBLIC LICENSE",                  "GPL",       b"GNU GENERAL PUBLIC LICENSE"),
 ("LESSER",                                      "LGPL",      b"LESSER"),
 ("AFFERO",                                      "AGPL",      b"AFFERO"),
 ("unencumbered (Unlicense, CORRECT)",           "Unlicense", b"unencumbered"),
 ("unrestricted (Unlicense, AS SHIPPED)",        "Unlicense", b"unrestricted"),
 ("Redistribution and use",                      "BSD",       b"Redistribution and use"),
 ("NonCommercial",                               "CC-BY-NC",  b"NonCommercial"),
 ("Mozilla Public License",                      "MPL",       b"Mozilla Public License"),
 ("ISC License",                                 "ISC",       b"ISC License"),
 ("CC0 1.0 Universal",                           "CC0",       b"CC0 1.0 Universal"),
]
print(f"\n{'string':<46}{'claims':<11}{'in-family n':>12}{'absent':>8}{'absent %':>10}  case-fold Δ")
ge10, maj, rows = [], [], []
for name, claim, needle in CLAIMS:
    pop = [k for k, f in fam.items() if f == claim]
    if not pop:
        print(f"{name:<46}{claim:<11}{0:>12}{'—':>8}{'NOT RUN':>10}  (no in-family body)")
        rows.append({"string": name, "claims": claim, "n": 0}); continue
    nd = re.sub(rb"\s+", b" ", needle)
    hit  = sum(1 for k in pop if nd in flat[k])
    hitf = sum(1 for k in pop if nd.lower() in flat[k].lower())
    ab, pct = len(pop) - hit, 100 * (len(pop) - hit) / len(pop)
    print(f"{name:<46}{claim:<11}{len(pop):>12}{ab:>8}{pct:>9.1f}%  {hitf-hit:+d}")
    rows.append({"string": name, "claims": claim, "n": len(pop), "absent": ab,
                 "absent_pct": round(pct, 1), "casefold_gain": hitf - hit})
    if pct >= 10.0: ge10.append((name, claim, ab, len(pop), round(pct, 1)))
    if pct > 50.0:  maj.append((name, claim, ab, len(pop), round(pct, 1)))
json.dump(rows, open(os.path.join(HERE, "infamily.json"), "w"), indent=1)
print(f"\n183-P2 SEALED BAR: >= 2 strings absent from >= 10 % of their OWN in-family population,")
print(f"                   and >= 1 absent from a MAJORITY of it.")
print(f"  >= 10 % absent in-family : {len(ge10)}")
for n, c, a, t, p in ge10: print(f"     {n:<46}{a} of {t} ({p} %) of the {c} bodies")
print(f"  >  50 % absent in-family : {len(maj)}")
for n, c, a, t, p in maj: print(f"     {n:<46}{a} of {t} ({p} %) of the {c} bodies")
