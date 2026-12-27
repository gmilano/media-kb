#!/usr/bin/env python3
"""pass 175 -- `175-D1`: a URL inside the grant's OWN boilerplate read as a PATH that scopes a
second grant. Apache-2.0 says "You may obtain a copy of the License at
http://www.apache.org/licenses/LICENSE-2.0"; pass 174's PATH regex matches
`//www.apache.org/licenses/LICENSE-2.0` as dir/file, so EVERY Apache file with a second grant whose
window includes that sentence is published as "binding a named path".

This reader classifies the same windows with URLs excluded, over the UNION of both passes' bodies,
and prints BOTH controls (168-R1: a control is PRINTED, never asserted)."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
URLISH = re.compile(r"(^//|https?:|www\.|apache\.org|gnu\.org|mozilla\.org|opensource\.org|"
                    r"creativecommons\.org|^enses/|/licenses?/LICENSE)", re.I)
SRC = re.compile(r"\.(g4|java|js|ts|py|c|h|cc|cpp|go|rs|css|html|patch|json|yaml|yml|md|txt|sh|pl|rb|swift|kt)$", re.I)

def load(p):
    return json.load(open(os.path.join(HERE, p))) if os.path.exists(os.path.join(HERE, p)) else []

rows = [("p174", r) for r in load("../p174-absent-exemplar/composite.json")] + \
       [("p175", r) for r in load("composite125.json")]
ap = [(src, r) for src, r in rows if r["family_titled"] == "APACHE"]
comp = [(s, r) for s, r in ap if r["n_distinct"] >= 2]
print(f"— pass 175 scope reader: URL-excluded path binding over the Apache tail —")
print(f"  Apache-titled bodies read (both passes) : {len(ap)}")
print(f"  composite (>= 2 grant families)         : {len(comp)}")
pub = [(s, r) for s, r in comp if not r.get('notice_framed') and r.get('scope_paths')]
print(f"  PUBLISHED as path-bound (pass 174 rule) : {len(pub)}")
clean, urlonly = [], []
for s, r in pub:
    ps = r.get("scope_paths") or []
    keep = [p for p in ps if not URLISH.search(p) and SRC.search(p)]
    (clean if keep else urlonly).append((s, r, keep, ps))
print(f"  path-bound after URL exclusion          : {len(clean)}")
print(f"  reclassified URL-ONLY (175-D1)          : {len(urlonly)}")
print(f"\n  CONTROL +: '//www.apache.org/licenses/LICENSE-2.0' matches URLISH -> "
      f"{bool(URLISH.search('//www.apache.org/licenses/LICENSE-2.0'))} (must be True)")
print(f"  CONTROL -: 'jena-core/src/main/java/org/apache/jena/rdf/arp/ARP.java' matches URLISH -> "
      f"{bool(URLISH.search('jena-core/src/main/java/org/apache/jena/rdf/arp/ARP.java'))} (must be False)")
print(f"\n  GENUINE path-bound second grants:")
for s, r, keep, ps in sorted(clean, key=lambda x: -x[1]["bytes"]):
    print(f"    {r['bytes']:7d} B  {r['slug']:34s} {'+'.join(r['grants']):28s} -> {keep[:2]}")
print(f"\n  RECLASSIFIED (the 'path' was the licence's own URL):")
for s, r, keep, ps in sorted(urlonly, key=lambda x: -x[1]["bytes"]):
    print(f"    {r['bytes']:7d} B  {r['slug']:34s} {'+'.join(r['grants']):28s} -> {ps[:1]}")
