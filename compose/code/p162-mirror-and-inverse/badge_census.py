#!/usr/bin/env python3
"""Pass 162 - badge census over BOTH published populations (nominations 2 and 3).

One network channel answers both nominations: `gh api -X GET search/repositories`
carries `license.spdx_id`, and pass 161 proved it is SERVED from here while
`repos/.../contents` is not (`157-R3`, `161-R2`).

Batching: multiple `repo:` qualifiers in one query OR together. Measured at 12/query
before use. A repo that does NOT come back is NOT evidence of non-existence -- that is
the documented 422/absence ambiguity (`158-R1`) -- it is recorded as ABSENT and no
verdict is written from it.

The badge is a FIRST-PASS CLASSIFIER, not an identity test (`148-R3`, `161-R3`).
Every disagreement this emits is a LEAD to be adjudicated by reading the licence
file over `raw`.
"""
import json, subprocess, sys, time

BATCH = 12
PERMISSIVE_SPDX = {"MIT","MIT-0","Apache-2.0","BSD-2-Clause","BSD-3-Clause","BSD-4-Clause",
                   "0BSD","ISC","Unlicense","CC0-1.0","Zlib","BSL-1.0","PostgreSQL",
                   "WTFPL","MS-PL","Apache-1.1","BSD-3-Clause-Clear","CC-BY-4.0"}
RESTRICTIVE_SPDX = {"GPL-2.0","GPL-3.0","AGPL-3.0","LGPL-2.1","LGPL-3.0","MPL-2.0",
                    "EPL-1.0","EPL-2.0","OSL-3.0","EUPL-1.2","CECILL-2.1","CDDL-1.0",
                    "SSPL-1.0","BSD-3-Clause-Attribution","CC-BY-SA-4.0","CC-BY-NC-4.0",
                    "GPL-1.0","LGPL-2.0","AGPL-1.0","MS-RL","Artistic-2.0"}

def fetch(batch):
    q = " ".join("repo:" + r for r in batch)
    for attempt in range(4):
        p = subprocess.run(["gh","api","-X","GET","search/repositories",
                            "-f","q="+q,"-f","per_page=100"],
                           capture_output=True, text=True, timeout=90)
        if p.returncode == 0:
            try: return json.loads(p.stdout)
            except Exception: pass
        time.sleep(2 + 3*attempt)
    return {"items": [], "_error": True}

def main(popfile, outfile):
    pop = json.load(open(popfile))
    keys = sorted(pop)
    got = {}
    for i in range(0, len(keys), BATCH):
        batch = keys[i:i+BATCH]
        d = fetch(batch)
        for it in d.get("items", []):
            got[it["full_name"]] = {
                "spdx": (it.get("license") or {}).get("spdx_id"),
                "stars": it.get("stargazers_count"),
                "pushed": (it.get("pushed_at") or "")[:10],
                "archived": it.get("archived"),
            }
        if i % (BATCH*10) == 0:
            print(f"  ...{i+len(batch)}/{len(keys)}  matched={len(got)}", file=sys.stderr)
        time.sleep(2.1)   # 30/min is the search budget; 12-per-batch at 2.1s = ~28/min

    # case-insensitive remap: the API returns the CANONICAL owner/name spelling,
    # which may differ in case or be a RENAME of what this KB published (`147-R3`).
    lower = {k.lower(): v for k, v in got.items()}
    out = {}
    for k in keys:
        rec = got.get(k) or lower.get(k.lower())
        out[k] = {"published": pop[k], "badge": rec}
    json.dump(out, open(outfile, "w"), indent=1, sort_keys=True)
    absent = sum(1 for v in out.values() if v["badge"] is None)
    print(f"\npopulation         : {len(keys)}")
    print(f"badge retrieved    : {len(keys)-absent}")
    print(f"ABSENT (no verdict): {absent}   <- 158-R1 ambiguity, NOT non-existence")
    return out

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
