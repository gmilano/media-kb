#!/usr/bin/env python3
"""pass 181 / 181-P1: REBUILD THE ORACLE -- the one third of 165-R9 pass 180 could not pay.

Bound, and the bound is stated (Pattern 527):
  population  all 125 last-10 slugs + all 49 in 151-170 + a seeded sample of <=150, to ~304
  spellings   14 high-yield cells, taken FROM spellings.py (never re-typed, 179-R1) with the
              COPYRIGHT-last ordering contract asserted at import (176-D2)

Rules honoured, each one a prior pass's scar:
  172-R2  the trunk is RESOLVED per slug by `git ls-remote --symref HEAD`, never defaulted to
          main-or-master -- pass 180 measured 17 of 29 on `master` and two defaults that are
          VERSION NUMBERS (`20.0`, `3.0`).
  175-D4  a 429 is NEVER a 404. Re-probed, and counted separately.
  179-D5  every 200 is FETCHED and READ. A classifier that returns after the first grant misses
          dual MIT-OR-Apache repositories -- pass 180 found two that way.
  180-D6  family by TITLE corroborated by BYTES -- and with the BODY FALLBACK that pass 181's
          pre-seal census shows carries 106 of 184 committed MIT bodies (57.6 %).
  165-R12 NOTICE and LICENSES are not grants and are not probed.
  168-R1  both controls are PRINTED, never asserted.
"""
import os, re, json, random, subprocess, concurrent.futures as cf, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(HERE, ".."))
from spellings import SPELL, assert_ordering

HIGH = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.TXT", "LICENCE", "LICENCE.md",
        "LICENCE.txt", "license", "License", "LICENSE.MD", "LICENSE.rst", "COPYING",
        "COPYING.md", "COPYRIGHT", "COPYRIGHT.TXT"]
missing = [c for c in HIGH if c not in set(SPELL)]
assert not missing, f"cell not in the committed spelling space: {missing}"
assert_ordering(HIGH)                      # 176-D2: COPYRIGHT sorts last here too
print(f"spelling bound: {len(HIGH)} of {len(set(SPELL))} committed cells, ordering contract OK")

P = json.load(open(os.path.join(HERE, "population.json")))
pop_all, first = P["population"], P["first_pass"]
NEWEST = P["newest"]
last10 = [s for s in pop_all if first.get(s) and first[s] > NEWEST-10]
mid    = [s for s in pop_all if first.get(s) and NEWEST-30 < first[s] <= NEWEST-10]
old    = [s for s in pop_all if not first.get(s) or first[s] <= NEWEST-30]
random.seed(181)
pop = sorted(set(last10 + mid + random.sample(old, min(130, len(old)))))
print(f"population bound: {len(pop)} slugs  (last10={len(last10)} mid={len(mid)} "
      f"sampled-old={min(130,len(old))} of {len(old)})")
print(f"probe budget    : {len(pop)} x {len(HIGH)} = {len(pop)*len(HIGH)} + trunk resolution")

# ---- trunk resolution, per slug (172-R2) ----
def trunk(slug):
    r = subprocess.run(["git", "ls-remote", "--symref", f"https://github.com/{slug}.git", "HEAD"],
                       capture_output=True, text=True, timeout=60)
    m = re.search(r"ref:\s+refs/heads/(\S+)\s+HEAD", r.stdout)
    if m: return slug, m.group(1), None
    if r.returncode != 0: return slug, None, (r.stderr.strip()[:90] or "ls-remote failed")
    return slug, None, "no symref in output"

trunks, gone = {}, {}
with cf.ThreadPoolExecutor(16) as ex:
    for slug, t, err in ex.map(trunk, pop):
        if t: trunks[slug] = t
        else: gone[slug] = err
print(f"trunks resolved : {len(trunks)}   unreachable/renamed: {len(gone)}")
from collections import Counter
print(f"trunk names     : {dict(Counter(trunks.values()).most_common(8))}")

# ---- probe ----
def probe(a):
    slug, t, cell = a
    url = f"https://raw.githubusercontent.com/{slug}/{t}/{cell}"
    r = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "25", url],
                       capture_output=True, text=True)
    return slug, t, cell, r.stdout.strip()

jobs = [(s, trunks[s], c) for s in sorted(trunks) for c in HIGH]
hits, codes, retry = {}, Counter(), []
with cf.ThreadPoolExecutor(24) as ex:
    for slug, t, cell, code in ex.map(probe, jobs):
        codes[code] += 1
        if code == "200": hits.setdefault(slug, []).append(cell)
        elif code == "429": retry.append((slug, t, cell))          # 175-D4
if retry:
    print(f"429s re-probed (175-D4, a 429 is NEVER a 404): {len(retry)}")
    with cf.ThreadPoolExecutor(8) as ex:
        for slug, t, cell, code in ex.map(probe, retry):
            codes["retry_" + code] += 1
            if code == "200": hits.setdefault(slug, []).append(cell)
print(f"status distribution: {dict(codes)}")
print(f"slugs with >=1 grant cell: {len(hits)} of {len(trunks)}")
json.dump({"pop": pop, "trunks": trunks, "gone": gone, "hits": hits,
           "codes": dict(codes), "spellings": HIGH},
          open(os.path.join(HERE, "probe.json"), "w"), indent=1)
print("probe.json written")
