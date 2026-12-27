#!/usr/bin/env python3
"""pass 177 -- 177-R2: the licence-spelling list is a CROSS PRODUCT (case x stem x extension),
and pass 176 enumerated it by hand. 31 of 81 plausible spellings were swept (38.3 %), and 36 of the
unswept ones have BOTH their stem and their extension already in the list, just never in combination.

This re-probes the 597 slugs that 31 spellings called ungranted, using ONLY spellings absent from
that list. Any 200 here is an absence the sweep MANUFACTURED -- 174-R5 / 170-R9 turned on the
instrument that was built to honour them.

175-D4 is honoured: a 429 is NOT a 404. Every 429 is recorded and re-probed serially afterwards.
Trunks are reused from the committed refingerprint.json -- no ls-remote is re-spent (147-R3).
"""
# ---- pass 179, nomination 3: THE SPELLING SPACE IS IMPORTED, NOT TYPED ----------------------
# The list below is kept as PROVENANCE -- it is what this script ran with when its committed JSON
# was produced -- and is no longer the live space. `compose/code/spellings.py` is the single
# definition; it fixes 176-D2 (COPYRIGHT sorted last, asserted at import) and 179-R1 (the
# extension-case asymmetry: the old EXTS uppercased `.MD` and nothing else, so `LICENSE.TXT` was
# not a cell of the "complete" product and six grants were sitting behind it).
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..")))
from spellings import SPELL as _SPELL_SHARED, assert_ordering as _assert_ordering

import json, os, re, subprocess, sys, collections
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
MISSING = ["License.txt", "LICENCE.txt", "Licence.txt", "licence.txt",
           "License.html", "LICENCE.html", "licence.md", "License.rst"]
OUT = os.path.join(HERE, "bodies_cross")
os.makedirs(OUT, exist_ok=True)

recs = json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/json/refingerprint.json")))
extra = {s.lower() for s, p, b, t in json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/reprobe_found.json")))}
targets = [(r["slug"], r["trunk"]) for r in recs
           if not r.get("gone") and not r["hits"] and r.get("trunk") and r["slug"].lower() not in extra]
print(f"  targets (597 no-file slugs with a resolved trunk): {len(targets)}")
print(f"  spellings probed, ALL absent from pass 176's 31  : {MISSING}")

def probe(slug, tr, sp):
    dest = os.path.join(OUT, f"{slug.replace('/','__')}.{sp.replace('/','__')}")
    try:
        p = subprocess.run(["curl", "-s", "--max-time", "40", "-o", dest, "-w", "%{http_code}",
                            f"https://raw.githubusercontent.com/{slug}/{tr}/{sp}"],
                           capture_output=True, text=True, timeout=60)
        code = (p.stdout or "000").strip()[-3:]
    except subprocess.TimeoutExpired:
        code = "124"
    if code == "200" and os.path.exists(dest) and os.path.getsize(dest) > 0:
        txt = open(dest, encoding="utf-8", errors="replace").read()
        title = next((l.strip() for l in txt.splitlines() if l.strip()), "")[:100]
        return (slug, sp, code, os.path.getsize(dest), title)
    if os.path.exists(dest):
        os.remove(dest)
    return (slug, sp, code, 0, "")

jobs = [(s, t, sp) for s, t in targets for sp in MISSING]
print(f"  probes: {len(jobs)}")
res, codes = [], collections.Counter()
with ThreadPoolExecutor(max_workers=12) as ex:
    for r in ex.map(lambda j: probe(*j), jobs):
        codes[r[2]] += 1
        if r[2] == "200" or r[2] == "429":
            res.append(r)
print(f"  status histogram: {dict(codes)}")

# 175-D4: re-probe every 429 SERIALLY before calling it anything.
r429 = [(s, sp) for s, sp, c, b, t in res if c == "429"]
trunks = dict(targets)
flipped = []
if r429:
    print(f"  429s to re-probe serially (175-D4): {len(r429)}")
    import time
    for s, sp in r429:
        time.sleep(1.0)
        r = probe(s, trunks[s], sp)
        if r[2] == "200":
            flipped.append(r)
    print(f"  of those, flipped to 200 on serial re-probe: {len(flipped)}")

found = [r for r in res if r[2] == "200"] + flipped
print(f"\n  *** GRANTS FOUND AT A SPELLING THE 31-LIST DOES NOT CONTAIN: {len(found)} ***")
by_spell = collections.Counter(r[1] for r in found)
print(f"  by spelling: {dict(by_spell)}")
print(f"  distinct repositories rescued from a manufactured absence: {len(set(r[0] for r in found))}\n")
for s, sp, c, b, t in sorted(found):
    print(f"   {s:52} {sp:14} {b:7} B  {t[:62]}")
json.dump([list(r) for r in found], open(os.path.join(HERE, "crossprobe_found.json"), "w"), indent=1)
json.dump(dict(codes), open(os.path.join(HERE, "crossprobe_codes.json"), "w"), indent=1)
