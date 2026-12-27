#!/usr/bin/env python3
"""pass 178 -- nomination 2, at the FULL generated cross product rather than a hand-typed slice.

177-R2 re-probed 8 unswept cells and recovered 9 grants. The nomination priced the remainder at
"42 cells over 588 slugs". Both numbers are arithmetic on Pattern 516's PROSE (81) rather than on
its own code block (85), and 2 of pass 176's 31 spellings are not cells of the product at all.
Measured: 48 cells remain, over 584 slugs.

175-D4 armed: a 429 is NOT a 404; every 429 is re-probed serially before being called anything.
147-R3 honoured: trunks are reused from the committed fingerprint, no ls-remote re-spent.
168-R1 honoured: both controls are PRINTED -- a known grant at a known spelling, and an invented slug.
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

import json, os, subprocess, collections, time, sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = os.path.join(HERE, "bodies_cross2"); os.makedirs(OUT, exist_ok=True)

STEMS = ["LICENSE","LICENCE","License","Licence","license","licence","COPYING","COPYRIGHT","UNLICENSE","MIT-LICENSE"]
EXTS  = ["", ".md", ".txt", ".html", ".rst", ".adoc", ".markdown", ".MD"]
IRREGULAR = ["LICENSE-MIT","LICENSE-APACHE","LICENSE-CODE","COPYING.LESSER","LICENSE.APACHE2"]
_SPELL_AS_RUN = [s+e for s in STEMS for e in EXTS] + IRREGULAR          # 85, generated (Pattern 516)
P176 = ["LICENSE","LICENSE.md","LICENSE.txt","COPYING","LICENCE","license","LICENSE.rst","UNLICENSE",
        "COPYING.txt","LICENSE-MIT","LICENSE-APACHE","LICENSE.MIT","LICENCE.md","licence","license.txt",
        "license.md","COPYRIGHT","LICENSE.APACHE2","LICENSE-CODE","COPYING.md","LICENSE.html","Licence",
        "License","License.md","LICENSE.adoc","MIT-LICENSE","MIT-LICENSE.txt","LICENSE.MD",
        "COPYING.LESSER","LICENSE.other","LICENSE.markdown"]
P177 = ["License.txt","LICENCE.txt","Licence.txt","licence.txt","License.html","LICENCE.html","licence.md","License.rst"]
done = set(P176) | set(P177)
REMAIN = [s for s in SPELL if s not in done]

recs = json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/json/refingerprint.json")))
extra = {s.lower() for s,p,b,t in json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/reprobe_found.json")))}
r177 = {c[0].lower() for c in json.load(open(os.path.join(ROOT, "compose/code/p177-unreproducible-denominator/crossprobe_found.json")))}
targets = [(r["slug"], r["trunk"]) for r in recs
           if not r.get("gone") and not r["hits"] and r.get("trunk") and r["slug"].lower() not in extra
           and r["slug"].lower() not in r177]

print(f"  generated cross product            : {len(SPELL)}  (Pattern 516 PROSE says 81)")
print(f"  pass176 list n product             : {len(set(P176)&set(SPELL))} of 31  (LICENSE.MIT, LICENSE.other are not cells)")
print(f"  cells REMAINING unprobed           : {len(REMAIN)}  (nomination 2 priced 42)")
print(f"  target slugs                       : {len(targets)}  (nomination 2 priced 588)")
print(f"  probes                             : {len(targets)*len(REMAIN)}")
sys.stdout.flush()

def probe(slug, tr, sp):
    dest = os.path.join(OUT, f"{slug.replace('/','__')}.{sp.replace('/','__')}")
    try:
        p = subprocess.run(["curl","-s","--max-time","40","-o",dest,"-w","%{http_code}",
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

# --- 168-R1: controls, PRINTED not asserted -------------------------------------------------
print("\n  CONTROLS (168-R1):")
c_pos = probe("Zulko/moviepy", "master", "LICENCE.txt")
print(f"   positive  Zulko/moviepy@master:LICENCE.txt -> {c_pos[2]} {c_pos[3]} B  (expect 200, known grant)")
c_neg = probe("gmilano/this-repo-does-not-exist-178", "main", "LICENSE")
print(f"   negative  invented slug:LICENSE            -> {c_neg[2]}  (expect 404)")
if c_pos[2] != "200":
    print("   *** POSITIVE CONTROL FAILED -- URL template or network is wrong; results below are NOT evidence of absence ***")
sys.stdout.flush()

jobs = [(s,t,sp) for s,t in targets for sp in REMAIN]
res, codes = [], collections.Counter()
t0 = time.time(); n = 0
with ThreadPoolExecutor(max_workers=14) as ex:
    for r in ex.map(lambda j: probe(*j), jobs):
        codes[r[2]] += 1; n += 1
        if r[2] in ("200","429"): res.append(r)
        if n % 4000 == 0:
            print(f"   ... {n}/{len(jobs)} probes, {time.time()-t0:.0f}s, hits so far {len([x for x in res if x[2]=='200'])}")
            sys.stdout.flush()
print(f"\n  status histogram: {dict(codes)}")

r429 = [(s,sp) for s,sp,c,b,t in res if c == "429"]
trunks = dict(targets); flipped = []
if r429:
    print(f"  429s to re-probe SERIALLY (175-D4): {len(r429)}")
    for s,sp in r429:
        time.sleep(1.0)
        r = probe(s, trunks[s], sp)
        if r[2] == "200": flipped.append(r)
    print(f"  of those, flipped to 200 on serial re-probe: {len(flipped)}")

found = [r for r in res if r[2] == "200"] + flipped
print(f"\n  *** GRANTS FOUND AT A CELL NO PRIOR SWEEP PROBED: {len(found)} ***")
print(f"  by spelling: {dict(collections.Counter(r[1] for r in found))}")
print(f"  distinct repositories: {len(set(r[0] for r in found))}\n")
for s,sp,c,b,t in sorted(found):
    print(f"   {s:50} {sp:22} {b:7} B  {t[:60]}")
json.dump([list(r) for r in found], open(os.path.join(HERE,"crossprobe2_found.json"),"w"), indent=1)
json.dump({"codes":dict(codes),"cells":REMAIN,"n_targets":len(targets),
           "control_pos":list(c_pos),"control_neg":list(c_neg)},
          open(os.path.join(HERE,"crossprobe2_meta.json"),"w"), indent=1)


# the LIVE space (pass 179+). The as-run list above is provenance only.
SPELL = _SPELL_SHARED
_assert_ordering(SPELL)
_AS_RUN = _SPELL_AS_RUN
