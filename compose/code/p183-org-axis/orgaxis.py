#!/usr/bin/env python3
"""pass 183, `183-P1` -- THE ORG AXIS, run as a method.

Pass 182 found its only new rows by opening ONE organisation (`globocom`) rather than by searching
for a capability: 6 new rows against 3 from seven ranked queries. This runs that axis deliberately
over the 23 organisations FROZEN in preseal.json, before any result was known.

168-R5 is armed: a `search/repositories` 422 is NOT a zero. Every org that does not resolve is
PRINTED BY NAME and counted separately from the orgs that resolve and return nothing.
Trend 883 is armed: the already-held set comes from the SAME tree as the probe.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PRE  = json.load(open(os.path.join(HERE, "preseal.json")))
ORGS = PRE["org_axis_probe_list"]
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")

held = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        for s in SLUG.findall(line):
            held.add(s.rstrip(".").rstrip("/").lower())

PERMISSIVE = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "ISC", "Unlicense",
              "0BSD", "BSD-3-Clause-Clear", "Zlib", "MIT-0", "BSL-1.0", "CC0-1.0"}

def probe(org):
    cmd = ["gh", "api", "-X", "GET", "search/repositories",
           "-f", f"q=org:{org} fork:false", "-f", "sort=stars", "-f", "order=desc",
           "-f", "per_page=60"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        err = (r.stderr or "")[:200].replace("\n", " ")
        code = "422" if "422" in err else ("403" if "403" in err else "ERR")
        return {"status": code, "err": err, "total": None, "items": []}
    d = json.loads(r.stdout)
    items = []
    for it in d.get("items", []):
        lic = (it.get("license") or {}).get("spdx_id") or "NOASSERTION"
        items.append({"slug": it["full_name"], "lic": lic, "stars": it["stargazers_count"],
                      "push": (it.get("pushed_at") or "")[:10],
                      "desc": (it.get("description") or "").replace("\n", " ")[:150],
                      "branch": it.get("default_branch") or "main"})
    return {"status": "200", "total": d.get("total_count"), "items": items}

res, summary = {}, []
for region, orgs in ORGS.items():
    for org in orgs:
        p = probe(org)
        res[org] = {"region": region, **p}
        if p["status"] != "200":
            summary.append((region, org, p["status"], 0, 0, 0))
            continue
        perm = [i for i in p["items"] if i["lic"] in PERMISSIVE]
        new  = [i for i in perm if i["slug"].lower() not in held]
        res[org]["permissive"], res[org]["new"] = perm, new
        summary.append((region, org, "200", p["total"] or 0, len(perm), len(new)))

json.dump(res, open(os.path.join(HERE, "orgaxis.json"), "w"), indent=1, sort_keys=True)

print("=== 183-P1 THE ORG AXIS — 23 pre-committed orgs, probed one by one ===")
print(f"{'region':<15}{'org':<18}{'st':<5}{'repos':>7}{'perm':>6}{'NEW':>6}")
tot_r = tot_p = tot_n = 0
unresolved = []
for region, org, st, t, pm, nw in summary:
    print(f"{region:<15}{org:<18}{st:<5}{t:>7}{pm:>6}{nw:>6}")
    if st != "200":
        unresolved.append((region, org, st))
    else:
        tot_r += t; tot_p += pm; tot_n += nw
print(f"\nRESOLVED {len([s for s in summary if s[2]=='200'])} of {len(summary)} orgs; "
      f"{tot_r} repos seen, {tot_p} permissive, {tot_n} permissive AND NEW to this KB")
print("168-R5 — orgs that did NOT resolve, PRINTED BY NAME, not counted as zero:")
for region, org, st in unresolved:
    print(f"   {st}  {org}  ({region})")
zero_new = [o for r, o, st, t, pm, nw in summary if st == "200" and nw == 0]
print(f"RESOLVED-BUT-NO-NEW-PERMISSIVE ({len(zero_new)}): {zero_new}")
print(f"\nalready-held denominator: {len(held)} slugs, SAME TREE as the probe (Trend 883)")
