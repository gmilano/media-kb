#!/usr/bin/env python3
"""pass 179 -- the discriminant the nomination does not name: BOILERPLATE vs BESPOKE.

Hand-reading the 44 candidates shows the predicate list the nomination specifies
(`trademark`, `logo`, `assets`, `except the` ...) fires on the CANONICAL BODY of at least five
licence templates, not on carve-outs:

  Apache-2.0  section 6 "Trademarks." AND section 4 "copyright, patent, trademark, and attribution
              notices"      -> 2+ hits in EVERY Apache file (179-D2: pass 179's own first stripper
              removed only the section-6 clause and so changed the count by ZERO)
  GPL-3/AGPL-3 section 7(e) "declining to grant rights under trademark law" AND section 10
              "transfer of all assets"  -> `trademark`+`assets` in EVERY GPL-3 file
  CC (all)    the closing "Creative Commons does not authorize the use of the trademark" trailer
  EUPL-1.2 / BSL-1.1  their own trademark clauses

A carve-out is BESPOKE only when the excluded artefact survives removal of the canonical body of
its family -- i.e. it lives in the RESIDUE. 176-R2: every row below was hand-read.
"""
import json, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
recs = json.load(open(os.path.join(HERE, "carveout.json")))
read = [r for r in recs if r.get("read")]

FAM = [
 ("GPL-3/AGPL-3", re.compile(r"GNU (AFFERO )?GENERAL PUBLIC LICENSE\s+Version 3", re.I)),
 ("GPL-2",        re.compile(r"GNU GENERAL PUBLIC LICENSE\s+Version 2", re.I)),
 ("LGPL",         re.compile(r"GNU LESSER GENERAL PUBLIC LICENSE", re.I)),
 ("CC",           re.compile(r"Creative Commons (Legal Code|Attribution|Corporation)", re.I)),
 ("EUPL",         re.compile(r"European Union Public Licence", re.I)),
 ("BSL-1.1",      re.compile(r"Business Source License|Licensed Work.{0,80}Change Date", re.I|re.S)),
 ("MPL",          re.compile(r"\bMozilla Public License\b", re.I)),
 ("Apache-2.0",   re.compile(r"Apache License,? Version 2\.0", re.I)),
 ("MIT",          re.compile(r"Permission is hereby granted, free of charge", re.I)),
 ("BSD",          re.compile(r"Redistribution and use in source and binary forms", re.I)),
]
# canonical body sizes, measured in this KB: a file at or below the template's size + holder line
# carries no residue. Apache 11,357 B, GPL-3 35,149 B, AGPL-3 34,523 B, CC0 7,048 B, CC-BY-4 18,xxx.
def family(flat):
    for name, rx in FAM:
        if rx.search(flat): return name
    return "unknown"

rows = []
for r in read:
    fam = None
    # family from the first line + predicates already recorded; re-read the body for certainty
    p = os.path.join(HERE, "bodies", r["slug"].replace("/","__") + "." + r["path"].replace("/","__"))
    if not os.path.exists(p): continue
    txt = open(p, "rb").read().decode("utf-8","replace")
    flat = re.sub(r"\s+", " ", txt)
    fam = family(flat)
    rows.append((r, fam, txt, flat))

byfam = collections.Counter(f for _, f, _, _ in rows)
print(f"  bodies classified: {len(rows)}")
print("  family distribution:", dict(byfam.most_common()))

PRED_ANY = re.compile(r"\btrade ?marks?\b|\blogos?\b|\bfonts?\b|\btypefaces?\b|\bassets?\b|"
                      r"\bdoes not apply to\b|\b(?:are|is|remains?) the (?:sole |exclusive )?property of\b|"
                      r"\bmay not be reproduced\b|\bexcept (?:for )?the\b|\bexcluding the\b", re.I)
hit = [t for t in rows if PRED_ANY.search(t[3])]
print(f"\n  predicate fires on                 : {len(hit)} of {len(rows)} bodies "
      f"({100*len(hit)/len(rows):.1f} %)")
fam_hit = collections.Counter(f for _, f, _, _ in hit)
print("  ... by family:", dict(fam_hit.most_common()))
print("\n  => `trademark`/`assets` over a licence corpus is a count of TEMPLATES, not of carve-outs.")
json.dump([{"slug":t[0]["slug"],"path":t[0]["path"],"bytes":t[0]["bytes"],"family":t[1],
            "predicate_hit":bool(PRED_ANY.search(t[3]))} for t in rows],
          open(os.path.join(HERE,"families.json"),"w"), indent=1)
