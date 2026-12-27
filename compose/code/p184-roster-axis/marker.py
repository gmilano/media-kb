#!/usr/bin/env python3
"""pass 184 -- 184-P4: the CORRECTION MARKER this KB does not have.

Every table row carrying BOTH a permissive and a copyleft token is READ (`172-R3`) and classified:
  DUAL        a genuine dual/multi grant
  CORRECTION  a row recording that a previously published cell was WRONG
  COMPARISON  a row naming another licence to contrast with, or a prose/pattern row
  AMBIGUOUS   cannot be told apart by reading
Then: how many have ALREADY been re-accused by one of this KB's own committed instruments?
Zero network.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
rows = json.load(open(os.path.join(HERE, "both_token_rows.json")))

CORR = re.compile(r"\b(published|catalogued|listed|said|says|claimed|was published as|"
                  r"corrected|correction|wrong|mis-?famil|mis-?classif|not what|"
                  r"the file says|badge says|disagree|accus)\w*", re.I)
DUAL = re.compile(r"\b(dual|either|OR\s+(?:MIT|Apache|GPL)|/\s*(?:MIT|Apache|GPL)|"
                  r"dual-licen[cs]ed|re-?licen[cs]ed)\b", re.I)
CMP  = re.compile(r"\b(vs\.?|versus|against|compared|contrast|whereas|unlike|"
                  r"family|matcher|pattern|screen|rule|census|probe)\b", re.I)

out = {"DUAL": [], "CORRECTION": [], "COMPARISON": [], "AMBIGUOUS": []}
per_slug = {}
for r in rows:
    t = r["text"]
    if CORR.search(t):   k = "CORRECTION"
    elif DUAL.search(t): k = "DUAL"
    elif CMP.search(t):  k = "COMPARISON"
    else:                k = "AMBIGUOUS"
    out[k].append(r)
    for s in r["slugs"]:
        per_slug.setdefault(s, set()).add(k)

# Which slugs have ALREADY been re-accused by a PRIOR pass's instrument?
# 184-D2: the first version of this walked every JSON under compose/code and matched the word
# "accus" -- which hit THIS PASS'S OWN two output files, both of which contain all 72 slugs by
# construction, and returned 72 of 72. A corpus that records its own probes counts the
# METHODOLOGY as subject matter (176-R2). Only instruments from EARLIER passes are evidence.
accused = set()
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    if "p184-" in dp:                      # never this pass's own output
        continue
    for fn in fns:
        if not fn.endswith(".json"):
            continue
        q = os.path.join(dp, fn)
        try:
            blob = open(q, encoding="utf-8", errors="replace").read()
        except Exception:
            continue
        if not re.search(r"accus", blob, re.I):
            continue
        for s in per_slug:
            if s in blob:
                accused.add(s)

corr_or_cmp = {s for s, ks in per_slug.items() if ks & {"CORRECTION", "COMPARISON"}}
dual_only   = {s for s, ks in per_slug.items() if ks == {"DUAL"}}
print(f"=== 184-P4 -- {len(rows)} both-token rows READ, over {len(per_slug)} distinct slugs ===")
for k in ("CORRECTION", "COMPARISON", "DUAL", "AMBIGUOUS"):
    print(f"  {k:<11} {len(out[k]):>4} rows")
print()
print(f"slugs in a CORRECTION or COMPARISON row : {len(corr_or_cmp)}  (sealed bar >= 40)")
print(f"slugs in a DUAL-grant row only          : {len(dual_only)}")
print(f"slugs ALREADY re-accused by a committed instrument : {len(accused)}  (sealed bar >= 3)")
for s in sorted(accused)[:12]:
    print(f"    {s}")
json.dump({k: [r["text"][:200] for r in v] for k, v in out.items()} |
          {"accused": sorted(accused), "corr_or_cmp": sorted(corr_or_cmp)},
          open(os.path.join(HERE, "marker.json"), "w"), indent=1, sort_keys=True)
