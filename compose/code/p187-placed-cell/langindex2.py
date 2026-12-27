#!/usr/bin/env python3
"""pass 187 -- `187-P2` v2. `187-D3`, printed (168-R1): v1 enriched every organisation through
`gh api users/{login}`, which this session REFUSES with HTTP 403 ("sessions are bound to their
configured repositories"). Because `new_to_catalogue` was computed INSIDE the success branch, the
run reported **416 organisations returned, 0 new to this catalogue** -- an impossible pair, and a
plausible-looking one. Same class as `186-D1`: a figure read as ZERO is a broken instrument, not a
measurement. The controls are the only reason it was caught.

Channels REFUSED by this session, measured not assumed: `repos/{slug}`, `users/{login}`.
Channels that WORK: `search/users`, `search/repositories`, `raw.githubusercontent.com`.
So the region comes from the index's OWN `location:` qualifier (the ORG axis, `Pattern 548`) and the
placement of any row comes from the GRANT FILE (`Pattern 551`, `168-R7`) -- two different claims,
kept apart.
"""
import json, os, re, subprocess, time
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
cat = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        cat.update(s.rstrip(".").rstrip("/").lower() for s in SLUG.findall(line))
cat_orgs = {s.split("/")[0] for s in cat}

TERMS = ["laboratório", "inovação", "dados", "produtos digitais", "núcleo de tecnologia",
         "laboratorio de innovación"]
# the region is the index's own `location:` qualifier -- NOT the writing system (Trend 888), NOT a
# legal-form suffix (Trend 879), NOT the documentation language (168-R7).
PLACES = ["Brazil", "Mexico", "Argentina", "Chile", "Colombia", "Peru"]

def gh(path, params, tries=5):
    for i in range(tries):
        cmd = ["gh", "api", "-X", "GET", path]
        for k, v in params.items():
            cmd += ["-f", f"{k}={v}"]
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0:
            try: return json.loads(p.stdout), None
            except Exception as e: return None, f"PARSE {e}"
        err = (p.stderr or p.stdout).strip().replace("\n", " ")[:160]
        if "rate limit" in err.lower() or "429" in err or "403" in err and "secondary" in err.lower():
            time.sleep(10 * (i + 1)); continue     # 175-D4: a 429 is never a 404
        return None, err
    return None, "RATE-LIMITED after retries"

found = defaultdict(lambda: {"terms": set(), "places": set()})
errs = []
for t in TERMS:
    for pl in PLACES:
        d, err = gh("search/users", {"q": f"{t} type:org location:{pl}", "per_page": "100"})
        if err:
            errs.append((t, pl, err)); print(f"  [{t} / {pl}] ERR {err}"); continue
        items = d.get("items", [])
        print(f"  [{t:<24} / {pl:<10}] total={d.get('total_count'):>4} returned={len(items):>3}")
        for it in items:
            found[it["login"]]["terms"].add(t)
            found[it["login"]]["places"].add(pl)
        time.sleep(2.2)

rows = []
for login, v in sorted(found.items()):
    rows.append({"login": login, "terms": sorted(v["terms"]), "places": sorted(v["places"]),
                 "new_to_catalogue": login.lower() not in cat_orgs})
json.dump({"rows": rows, "errors": errs, "terms": TERMS, "places": PLACES},
          open(os.path.join(HERE, "langindex2.json"), "w"), indent=1, sort_keys=True)

new = [r for r in rows if r["new_to_catalogue"]]
print(f"\n=== CONTROLS (168-R1: printed, never asserted) ===")
print(f"  catalogued organisations, one tree       : {len(cat_orgs)}")
print(f"  positive control, a known org            : bbc in catalogue = {'bbc' in cat_orgs}")
print(f"  positive control, a known LATAM org      : globocom in catalogue = {'globocom' in cat_orgs}")
print(f"  must-miss control                        : nosuchorg--xyz = {'nosuchorg--xyz' in cat_orgs}")
print(f"  searches issued                          : {len(TERMS)*len(PLACES)}   errors: {len(errs)}")
print(f"  distinct organisations returned          : {len(rows)}")
print(f"  NEW to this catalogue                    : {len(new)}")
print(f"  already catalogued (the overlap control) : {len(rows)-len(new)}")
print()
for r in new[:80]:
    print(f"  {r['login']:<42} {','.join(r['places']):<22} {','.join(r['terms'])[:46]}")
print(f"\n({len(new)} new organisations written to langindex2.json)")
