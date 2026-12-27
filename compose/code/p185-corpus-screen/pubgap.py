#!/usr/bin/env python3
"""pass 185 -- `185-P5`: is the read-and-unpublished gap GENERAL, or local to pass 184?
Zero network. Every body is already committed.

A body on disk is evidence the file was READ. A slug in a table is evidence it was PUBLISHED.
This measures the difference, per pass directory.

`185-D2`, printed (168-R1): the FIRST version of this instrument assumed one filename convention
(`owner__repo::SPELLING`) and silently dropped the 544 bodies of 1,188 (45.8 %) written by passes
174-182, which use a SINGLE underscore. An instrument that cannot parse a name must PRINT it, never
treat it as absent. Both conventions are parsed below, and the single-underscore case is resolved
CONSERVATIVELY: every candidate split is tried, and the slug counts as PUBLISHED if ANY candidate
is in the catalogue. That biases the result AGAINST the sealed prediction.
"""
import os, re, json
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
cat = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        for s in SLUG.findall(line):
            cat.add(s.rstrip(".").rstrip("/").lower())

def candidates(name):
    """Every slug this filename could denote. '__' is unambiguous; '_' is not."""
    if "__" in name:
        o, _, r = name.partition("__")
        return [f"{o}/{r}".lower()]
    parts = name.split("_")
    if len(parts) < 2:
        return []
    return [f"{'_'.join(parts[:i])}/{'_'.join(parts[i:])}".lower()
            for i in range(1, len(parts))]

per = defaultdict(lambda: {"bodies": 0, "slugs": {}, "unparsed": 0})
total_bodies = unparsed = 0
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    base = os.path.basename(dp)
    if not (base.startswith("bodies") or base.startswith("exhibits") or base.startswith("nt_bodies")):
        continue
    passdir = os.path.basename(os.path.dirname(dp))
    for fn in fns:
        if not os.path.isfile(os.path.join(dp, fn)):
            continue
        total_bodies += 1
        per[passdir]["bodies"] += 1
        cands = candidates(fn.split("::")[0])
        if not cands:
            unparsed += 1
            per[passdir]["unparsed"] += 1
            print(f"  UNPARSEABLE: {passdir}/{base}/{fn}")
            continue
        hit = next((c for c in cands if c in cat), None)
        key = hit if hit else cands[0]
        per[passdir]["slugs"][key] = bool(hit)

rows = []
for d in sorted(per):
    s = per[d]["slugs"]
    u = sum(1 for v in s.values() if not v)
    rows.append({"dir": d, "bodies": per[d]["bodies"], "slugs": len(s), "unpublished": u,
                 "unparsed": per[d]["unparsed"],
                 "rate": round(100 * u / len(s), 1) if s else None})
allslugs, allunpub = {}, set()
for d in per:
    for k, v in per[d]["slugs"].items():
        allslugs[k] = allslugs.get(k, False) or v
allunpub = {k for k, v in allslugs.items() if not v}

# --- CONTROLS, printed not asserted (168-R1).
# A control must be chosen by READING the catalogue, never by assuming. The first version of this
# instrument asserted `bbc/bbc-a11y` was catalogued; it is NOT (its body is on disk and it is in no
# table), which is the finding, not a bug. Controls are now DERIVED.
pub = sorted(k for k, v in allslugs.items() if v)
print(f"\nCONTROL  bodies walked = {total_bodies}  (preseal said 1188)  -> {total_bodies == 1188}")
print(f"CONTROL  unparseable filenames = {unparsed}  (must be 0)")
print(f"CONTROL  a slug with a body that IS catalogued: {pub[0] if pub else 'NONE'}  "
      f"-> in catalogue = {pub[0] in cat if pub else None}  (must be True)")
print(f"CONTROL  bbc/bbc-a11y has a body on disk and in-catalogue = {'bbc/bbc-a11y' in cat}  "
      f"(False is the FINDING, not a defect)")
print()
print(f"=== 185-P5 -- distinct slugs with a committed licence body: {len(allslugs)} ===")
print(f"    absent from EVERY table in this KB: {len(allunpub)} = "
      f"{100*len(allunpub)/len(allslugs):.1f} %      (sealed clause 1 bar: >= 20 %)")
over = [r for r in rows if r["slugs"] >= 5 and r["rate"] is not None and r["rate"] >= 20]
print(f"    pass directories with >= 5 slugs AND a rate >= 20 %: {len(over)}"
      f"      (sealed clause 2 bar: >= 3)")
print()
print(f"{'pass dir':<28} {'bodies':>7} {'slugs':>6} {'unpub':>6} {'rate':>8}")
for r in sorted(rows, key=lambda r: -(r["rate"] or 0)):
    print(f"{r['dir']:<28} {r['bodies']:>7} {r['slugs']:>6} {r['unpublished']:>6} {r['rate']:>7.1f} %")
json.dump({"rows": rows, "all_slugs": len(allslugs), "all_unpublished": len(allunpub),
           "all_rate": round(100*len(allunpub)/len(allslugs), 1) if allslugs else None,
           "dirs_over_20pct_min5": len(over), "unparsed": unparsed,
           "unpublished_slugs": sorted(allunpub)},
          open(os.path.join(HERE, "pubgap.json"), "w"), indent=1, sort_keys=True)
