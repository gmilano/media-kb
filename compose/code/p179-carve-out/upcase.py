#!/usr/bin/env python3
"""pass 179 -- nomination 3's measured consequence, and nomination 4's bound.

`Pattern 516` exists so the licence-spelling space is GENERATED, not hand-typed. Measured this pass:
the generated space is STILL hand-typed where it matters -- `EXTS` uppercases exactly ONE extension:

    EXTS = ["", ".md", ".txt", ".html", ".rst", ".adoc", ".markdown", ".MD"]
                                                                       ^^^^ the only uppercase one

so `LICENSE.MD` is a cell of the 85 and `LICENSE.TXT` is not. And `project-osrm/osrm-backend` is
published in this KB as *"BSD-2-Clause -- LICENSE.TXT, 1,297 B raw / 1,293 B norm,
sha 45a06380adb0"* -- a file this KB has READ, at a spelling its own "complete" product cannot reach.
170-R9's eleventh exemplar, and the first where the case is in the EXTENSION rather than the stem.

175-D4 armed (a 429 is never a 404). 178-D4 honoured (incremental writes).
"""
import json, os, subprocess, sys, collections
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
STEMS = ["LICENSE","LICENCE","License","Licence","license","licence","COPYING","COPYRIGHT",
         "UNLICENSE","MIT-LICENSE"]
NEW_EXTS = [".TXT", ".RST", ".HTML", ".ADOC", ".MARKDOWN", ".Txt", ".Md"]
NEW_CELLS = [s + e for s in STEMS for e in NEW_EXTS]
print(f"  NEW cells (uppercase/mixed extension, absent from the 85): {len(NEW_CELLS)}")

targets = json.load(open(os.path.join(HERE, "badge69_result.json")))["badge_without_file"]
fp = {r["slug"]: r for r in json.load(open(os.path.join(HERE, "..",
      "p176-uncovered-row","json","refingerprint.json")))}
print(f"  targets: {len(targets)} badge-without-file slugs\n")

def probe(args):
    slug, cell = args
    tr = (fp.get(slug) or {}).get("trunk") or "main"        # trunk from the fingerprint, not guessed
    url = f"https://raw.githubusercontent.com/{slug}/{tr}/{cell}"
    try:
        p = subprocess.run(["curl","-s","--max-time","25","-o","/dev/null","-w","%{http_code}",url],
                           capture_output=True, text=True, timeout=40)
        code = (p.stdout or "000").strip()[-3:]
    except subprocess.TimeoutExpired:
        code = "124"
    return (slug, cell, code)

jobs = [(s, c) for s in targets for c in NEW_CELLS]
print(f"  probes: {len(jobs)}")
found, codes, done = [], collections.Counter(), 0
with ThreadPoolExecutor(max_workers=14) as ex:
    for slug, cell, code in ex.map(probe, jobs):
        codes[code] += 1; done += 1
        if code == "200":
            found.append({"slug": slug, "cell": cell})
            print(f"   *** 200  {slug}  ->  {cell}"); sys.stdout.flush()
        if done % 300 == 0:
            json.dump({"found":found,"codes":dict(codes),"done":done},
                      open(os.path.join(HERE,"upcase.json"),"w"), indent=1)
            print(f"   ... {done}/{len(jobs)}  codes={dict(codes)}"); sys.stdout.flush()
json.dump({"found":found,"codes":dict(codes),"probes":len(jobs),"cells":NEW_CELLS,
           "targets":sorted(targets)}, open(os.path.join(HERE,"upcase.json"),"w"), indent=1)
print(f"\n  HTTP codes: {dict(codes)}   (175-D4: a 429 is NOT a 404)")
print(f"  grants recovered at a cell absent from the 85: {len(found)}")
for f in found: print(f"    {f['slug']:46s} {f['cell']}")
