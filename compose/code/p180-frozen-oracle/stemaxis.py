#!/usr/bin/env python3
"""pass 180, nomination 3 / 180-P4: audit the STEM axis of spellings.py the way 179-R1 audited the
EXTENSION axis. 147-R3: reuse the committed trunks, never re-spend ls-remote. 175-D4: a 429 is never
a 404. 165-R12: NOTICE is not a grant and is excluded, not counted."""
import os, re, json, subprocess, concurrent.futures as cf, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
import sys; sys.path.insert(0, os.path.join(HERE, ".."))
from spellings import SPELL
CELLS = set(SPELL)

ABSENT_STEMS = ["LICENSE-BSD", "LICENCE-MIT", "LICENSE_1_0", "LICENSE.APACHE", "license-apache",
                "copying", "Copying", "COPYING.LIB", "LICENSE-APACHE-2.0", "LICENSE.BSD",
                "LICENSE-GPL", "LICENSE.Apache-2.0", "LICENSES", "LICENSE-APACHE.md",
                "LICENSE-MIT.md", "LICENSE.APACHE-2.0", "COPYING.GPL"]
ABSENT_STEMS = [c for c in ABSENT_STEMS if c not in CELLS]
print(f"absent-from-SPELL cells under test: {len(ABSENT_STEMS)}")
print(f"  {ABSENT_STEMS}")

rf = json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/json/refingerprint.json")))
nofile = [r for r in rf if not r.get("hits")]
def trunk_of(r):
    for k in r.get("probe_status", {}):
        p = k.split(":")
        if len(p) >= 3: return p[1]
    return None
pop = [(r["slug"], trunk_of(r)) for r in nofile]
pop = [(s, t) for s, t in pop if t]
random.seed(180); sample = random.sample(pop, min(60, len(pop)))
# plus this pass's own three no-grant slugs, with trunks resolved in verify180
V = json.load(open(os.path.join(HERE, "verify180.json")))
newnofile = [(s, V["trunks"][s]) for s in V["trunks"] if s not in V["results"]]
sample = newnofile + sample
print(f"population: {len(nofile)} slugs with no grant file at any of 135 cells "
      f"(the nomination's '780' re-derives at {len(nofile)})")
print(f"bounded sample under probe: {len(sample)} slugs x {len(ABSENT_STEMS)} cells "
      f"= {len(sample)*len(ABSENT_STEMS)} probes")

def probe(a):
    slug, t, cell = a
    url = f"https://raw.githubusercontent.com/{slug}/{t}/{cell}"
    r = subprocess.run(["curl","-s","-o","/dev/null","-w","%{http_code}","--max-time","25",url],
                       capture_output=True, text=True)
    return slug, t, cell, r.stdout.strip(), url

jobs = [(s, t, c) for s, t in sample for c in ABSENT_STEMS]
found, codes = [], {}
with cf.ThreadPoolExecutor(24) as ex:
    for slug, t, cell, c, url in ex.map(probe, jobs):
        codes[c] = codes.get(c, 0) + 1
        if c == "200": found.append((slug, t, cell, url)); print(f"  200 !! {slug} :: {cell}")
        elif c == "429": print(f"  429 (175-D4, NOT a 404): {slug} {cell}")
print(f"\nstatus distribution: {codes}")
print(f"grants recovered at a stem ABSENT from the 135 cells: {len(found)}   [180-P4 bar: >= 1]")
os.makedirs(os.path.join(HERE,"stem_bodies"), exist_ok=True)
out = []
for slug, t, cell, url in found:
    d = os.path.join(HERE,"stem_bodies", slug.replace("/","__")+"::"+cell.replace("/","_"))
    subprocess.run(["curl","-s","-o",d,"--max-time","40",url], capture_output=True)
    raw = open(d,"rb").read(); flat = re.sub(r"\s+"," ", raw.decode("utf-8","replace"))
    out.append({"slug":slug,"cell":cell,"bytes":len(raw),"first":flat.strip()[:100]})
    print(f"  READ {slug} :: {cell} = {len(raw)} B :: {flat.strip()[:70]}")
json.dump({"absent_cells":ABSENT_STEMS,"sample":len(sample),"probes":len(jobs),
           "codes":codes,"found":out}, open(os.path.join(HERE,"stemaxis.json"),"w"), indent=1)
