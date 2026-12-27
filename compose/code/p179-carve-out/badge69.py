#!/usr/bin/env python3
"""pass 179 -- nomination 4: THE BADGE WITHOUT A FILE, over a population that already exists.

The nomination asks for ">= 40 catalogued rows whose badge and file layer are both known". That
population is already derivable with zero new censuses: p177's silence.json holds 597 slugs with NO
grant file at any of the 85 cells, of which 69 are rows this KB publishes a POSITIVE licence family
for, from a NON-FILE source (README, composer.json, package.json). File layer: known, and empty.
Only the badge is missing. 69 >= 40, so the bar is met by the population, not by a new sweep.

168-R5 armed: a total_count of 0 or a 422 is NOT evidence about the repository -- it is printed as
itself, with a must-hit control in the same batch (168-R1: controls are PRINTED, not asserted).
"""
import json, os, subprocess, sys, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sil  = json.load(open(os.path.join(HERE, "..", "p177-unreproducible-denominator", "silence.json")))
pos  = sil["positive"]
pop  = [p[0] for p in pos]
cells = {p[0]: p[1] for p in pos}
CONTROLS = ["videojs/video.js", "o3de/o3de", "gmilano/this-repo-does-not-exist-179"]
print(f"  population: {len(pop)} slugs -- no grant file at 85 cells AND a positive published family")
print(f"  nomination 4's bar: >= 40 rows with badge and file layer both known")

def badge(slug):
    p = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q=repo:{slug}",
                        "-f","per_page=1"], capture_output=True, text=True, timeout=90)
    if p.returncode != 0:
        return {"slug":slug,"channel":"ERROR","msg":p.stderr.strip()[:160]}
    d = json.loads(p.stdout)
    tc = d.get("total_count", 0)
    if tc == 0:
        return {"slug":slug,"channel":"total_count:0","spdx":None}
    it = d["items"][0]
    lic = it.get("license") or {}
    return {"slug":slug,"channel":"ok","total_count":tc,"spdx":lic.get("spdx_id"),
            "key":lic.get("key"),"name":lic.get("name"),"stars":it["stargazers_count"],
            "pushed":it["pushed_at"][:10],"full_name":it["full_name"]}

res = {}
for i, s in enumerate(CONTROLS + pop):
    res[s] = badge(s); time.sleep(1.2)
    if (i+1) % 20 == 0:
        json.dump(res, open(os.path.join(HERE,"badge69.json"),"w"), indent=1)
        print(f"   ... {i+1}/{len(pop)+len(CONTROLS)}"); sys.stdout.flush()
json.dump(res, open(os.path.join(HERE,"badge69.json"),"w"), indent=1)

print("\n  CONTROLS, PRINTED (168-R1):")
for c in CONTROLS:
    r = res[c]; print(f"    {c:44s} {r.get('channel'):14s} spdx={r.get('spdx')}")

POSITIVE = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","GPL-3.0","AGPL-3.0","LGPL-3.0",
            "MPL-2.0","ISC","Unlicense","CC0-1.0","GPL-2.0","EPL-2.0","BSL-1.0","MIT-0","CC-BY-4.0"}
body = {k:v for k,v in res.items() if k not in CONTROLS}
by = collections.Counter(v.get("spdx") for v in body.values())
print(f"\n  badges resolved: {sum(1 for v in body.values() if v.get('channel')=='ok')} of {len(body)}")
print("  badge distribution:", dict(by.most_common()))
hits = {k:v for k,v in body.items() if v.get("spdx") in POSITIVE}
print(f"\n  BADGE-WITHOUT-FILE cases (positive SPDX, no grant file at 85 cells): {len(hits)}")
print(f"  nomination 4's bar: >= 3 further cases\n")
for k,v in sorted(hits.items(), key=lambda x:-(x[1].get('stars') or 0)):
    cell = cells[k][0][2][:88] if cells.get(k) else ""
    print(f"    {k:46s} badge={v['spdx']:14s} {v.get('stars',0):6d}*  KB cell: {cell}")
json.dump({"population":len(body),"resolved":sum(1 for v in body.values() if v.get('channel')=='ok'),
           "badge_without_file":{k:{"spdx":v.get("spdx"),"stars":v.get("stars"),
            "pushed":v.get("pushed"),"kb_cell":cells.get(k)} for k,v in hits.items()},
           "controls":{c:res[c] for c in CONTROLS}},
          open(os.path.join(HERE,"badge69_result.json"),"w"), indent=1)
