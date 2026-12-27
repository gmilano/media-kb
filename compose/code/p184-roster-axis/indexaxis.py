#!/usr/bin/env python3
"""pass 184 -- the INDEX axis: the substitute for an unreachable roster.

184-P1's input (EBU/ABU/NABA member rosters) is unreachable on THREE channels:
  - the canonical hosts return HTTP 403 at the network layer of this session (ebu.ch, en.wikipedia.org)
  - the search channel returns membership COUNTS and CATEGORIES, not NAMES, for both unions probed
  - the code-mirror channel (`3052-R7`'s remedy) returns `public_suffix_list.dat` -- the phrase
    "European Broadcasting Union" appears in a TLD comment -- over 5,168 "hits", none a roster
So the roster clause is scored NOT RUN, and this is run instead: GitHub's OWN organisation index,
where every candidate EXISTS by construction and the resolution rate is 100 % without a probe.
"""
import json, os, re, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
CAT, OWNERS = set(), set()
for f in ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
          "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        for s in SLUG.findall(line):
            s = s.rstrip(".").rstrip("/")
            CAT.add(s); OWNERS.add(s.split("/")[0].lower())

# Returned by `gh api search/users -f q=... type:org` -- EVERY ONE EXISTS BY CONSTRUCTION.
# Region assigned from the organisation's own country of establishment, never from the writing
# system (`Trend 888`, dead), the legal-form suffix (`Trend 879`, dead) or the docs language
# (`168-R7`, dead).
INDEX = {
 "Yleisradio": ("EMEA", "Finland -- Yle. Pass 183 GUESSED `yle` and got a 422."),
 "nrkno":      ("EMEA", "Norway -- NRK."),
 "drdk":       ("EMEA", "Denmark -- DR."),
 "svt":        ("EMEA", "Sweden -- Sveriges Television."),
 "SRGSSR":     ("EMEA", "Switzerland -- SRG SSR."),
 "channel4":   ("EMEA", "UK -- Channel Four Television Corporation."),
 "bayerischer-rundfunk": ("EMEA", "Germany -- Bayerischer Rundfunk, an ARD member."),
 "nos-nl":     ("EMEA", "Netherlands -- NOS."),
 "sveriges-utbildningsradio": ("EMEA", "Sweden -- UR, the educational broadcaster."),
 "swisstxt":   ("EMEA", "Switzerland -- SWISS TXT, an SRG SSR subsidiary."),
 "ebu-it":     ("EMEA", "EBU's second org, distinct from `ebu`."),
 "channels-television": ("EMEA", "Nigeria -- Channels TV."),
 "hearsttv":   ("North America", "US -- Hearst Television."),
 "abcnews":    ("North America", "US -- ABC News. Pass 183 probed `abcnews-au` (Australia)."),
 "rodeofx":    ("North America", "Canada -- Rodeo FX, a VFX house."),
 "ptstaiwan":  ("APAC", "Taiwan -- PTS."),
 "skytvnz":    ("APAC", "New Zealand -- Sky Network Television."),
 "nhkrd":      ("APAC", "Japan -- NHK R&D. Pass 183 probed `nhk`."),
 "RadioTaiwanInternational": ("APAC", "Taiwan -- RTI."),
}
PERMISSIVE = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "ISC", "Unlicense", "CC0-1.0",
              "Zlib", "0BSD", "MIT-0", "BSL-1.0"}

def api(args):
    for a in range(4):
        r = subprocess.run(["gh", "api"] + args, capture_output=True, text=True)
        if r.returncode == 0:
            return json.loads(r.stdout)
        if "rate limit" in (r.stderr or "").lower() or "422" in (r.stderr or ""):
            if "422" in (r.stderr or ""):
                return {"_status": "422"}
            time.sleep(10 * (a + 1)); continue
        return {"_status": "ERR", "_err": (r.stderr or "")[:200]}
    return {"_status": "ERR"}

out = {}
for org, (region, note) in INDEX.items():
    d = api(["-X", "GET", "search/repositories", "-f", f"q=org:{org} fork:false",
             "-f", "per_page=100", "-f", "sort=updated"])
    if d.get("_status"):
        out[org] = {"status": d["_status"], "region": region, "note": note}
        print(f"{org:<28} {d['_status']}"); time.sleep(3); continue
    items = d.get("items", [])
    recs = [{"slug": it["full_name"], "stars": it["stargazers_count"],
             "push": (it.get("pushed_at") or "")[:10],
             "lic": ((it.get("license") or {}).get("spdx_id") or "NONE"),
             "branch": it.get("default_branch") or "main",
             "desc": (it.get("description") or "")[:110]} for it in items]
    perm = [r for r in recs if r["lic"] in PERMISSIVE]
    new  = [r for r in perm if r["slug"] not in CAT]
    out[org] = {"status": "200", "region": region, "note": note,
                "total": d.get("total_count"), "examined": len(recs),
                "permissive": perm, "new_permissive": new,
                "already_owner_in_catalogue": org.lower() in OWNERS}
    print(f"{org:<28} 200  examined {len(recs):>3}  permissive {len(perm):>3}  "
          f"NEW {len(new):>3}  (owner already in catalogue: {org.lower() in OWNERS})")
    time.sleep(3)

json.dump(out, open(os.path.join(HERE, "indexaxis.json"), "w"), indent=1, sort_keys=True)
ok = [v for v in out.values() if v.get("status") == "200"]
nn = sum(len(v.get("new_permissive", [])) for v in ok)
print(f"\n=== the INDEX axis ===")
print(f"candidates from GitHub's org index : {len(INDEX)}")
print(f"resolved                           : {len(ok)} / {len(INDEX)} = "
      f"{100*len(ok)/len(INDEX):.1f} %   (pass 183's GUESS: 17/23 = 73.9 %)")
print(f"new permissive repositories        : {nn}")
