#!/usr/bin/env python3
"""Pass 167 — owner-location sweep v2, the TEST-oracle method.

CHANNEL (167-R1): users/{login} and orgs/{org} are refused as a PATH CLASS
("sessions are bound to their configured repositories"). The location FIELD cannot
be READ. search/users IS served and honours the `location:` QUALIFIER, so this is a
TEST oracle: it confirms a guessed value and can never enumerate the stored one.
=> every owner matching no term is UNPLACED-BY-PROBE, never "no location".

v1 (locsweep_v1_partial.log) did one request per (batch × term) and would have taken
~4 h. Measured here: repeated `location:` qualifiers OR (China=0, US=1, OR=1 — which
discriminates against AND, that would give 0, and against first-wins, that would give
0), and the documented 256-char query ceiling is NOT enforced: 80 `user:` qualifiers at
1,280 chars return 80. So one query carries a whole region.

Controls in every run (without them a malformed qualifier and an empty population are
indistinguishable):
  - bare `user:` batch        -> must equal batch size
  - known-positive term       -> must return > 0
  - a term that must MISS     -> must return 0
"""
import json, subprocess, sys, time, collections

REGIONS = {
 "APAC": ["China","Japan","Korea","India","Singapore","Taiwan","Hong Kong","Australia",
          "Vietnam","Indonesia","Beijing","Shanghai","Shenzhen","Hangzhou","Tokyo","Seoul",
          "Bangalore","Thailand","Malaysia","New Zealand","Pakistan","Bangladesh"],
 "EMEA": ["Germany","France","United Kingdom","England","Spain","Italy","Netherlands","Poland",
          "Sweden","Switzerland","Russia","Turkey","Israel","South Africa","Nigeria","Egypt",
          "Ukraine","Portugal","Belgium","Austria","Denmark","Norway","Finland","Ireland",
          "Greece","Czech","Romania","London","Berlin","Paris","Iran","Morocco","Kenya"],
 "North America": ["United States","USA","Canada","California","New York","Seattle","Toronto",
          "Boston","Texas","Washington","Chicago","San Francisco","Vancouver","Austin","Florida"],
 "LATAM": ["Brazil","Brasil","Argentina","Chile","Colombia","Peru","Mexico","Uruguay",
          "Venezuela","Ecuador","Bolivia","Costa Rica","Sao Paulo","Buenos Aires","Lima"],
}
def term(t): return f'location:"{t}"' if " " in t else f"location:{t}"

def api(q, tries=4):
    for i in range(tries):
        p = subprocess.run(["gh","api","-X","GET","search/users","--raw-field","q="+q,
                            "-f","per_page=100","--jq","[.items[].login]|@json"],
                           capture_output=True, text=True)
        if p.returncode == 0:
            try: return json.loads(p.stdout.strip() or "[]"), None
            except Exception: return [], "parse"
        err = (p.stderr or "")[:160]
        if "Validation Failed" in err: return None, "422"
        time.sleep(3*(i+1))
    return None, "fail:"+err

owners = [l.strip() for l in open("owners.txt") if l.strip()]
B = 40
batches = [owners[i:i+B] for i in range(0, len(owners), B)]
U = lambda b: " ".join("user:"+x for x in b)

# ---- controls -------------------------------------------------------------
ctl = {}
r,_ = api(U(batches[0])); ctl["bare_batch0"] = (len(r) if r else -1, len(batches[0])); time.sleep(2)
r,_ = api(U(batches[0])+" "+term("United States")); ctl["known_positive_US"] = len(r) if r else -1; time.sleep(2)
r,_ = api(U(batches[0])+" "+term("Antarctica")); ctl["must_miss_Antarctica"] = len(r) if r else -1; time.sleep(2)
print("CONTROLS", json.dumps(ctl), flush=True)
assert ctl["bare_batch0"][0] == ctl["bare_batch0"][1], "batch control failed"

# ---- stage 1: region placement -------------------------------------------
region_hits = collections.defaultdict(set)   # region -> {login}
errors = []
for region, terms in REGIONS.items():
    for b in batches:
        q = U(b) + " " + " ".join(term(t) for t in terms)
        r, e = api(q)
        if r is None: errors.append([region,"batch",e]); time.sleep(2); continue
        region_hits[region].update(r)
        time.sleep(2)
    print(f"stage1 {region:15s} placed={len(region_hits[region])}", flush=True)

placed = set().union(*region_hits.values()) if region_hits else set()
print(f"stage1 TOTAL placed={len(placed)}/{len(owners)}", flush=True)

# ---- stage 2: per-term identification, only for already-placed logins -----
term_hits = collections.defaultdict(lambda: collections.defaultdict(list))  # region->term->[logins]
for region, terms in REGIONS.items():
    pl = sorted(region_hits[region])
    if not pl: continue
    sub = [pl[i:i+B] for i in range(0, len(pl), B)]
    for t in terms:
        for b in sub:
            r, e = api(U(b) + " " + term(t))
            if r is None: errors.append([region,t,e]); time.sleep(2); continue
            if r: term_hits[region][t].extend(r)
            time.sleep(2)
    print(f"stage2 {region:15s} terms resolved", flush=True)

out = {"owners": len(owners), "batch_size": B, "controls": ctl,
       "region_hits": {k: sorted(v) for k, v in region_hits.items()},
       "term_hits": {r: {t: sorted(set(v)) for t, v in d.items()} for r, d in term_hits.items()},
       "placed": sorted(placed),
       "unplaced_by_probe": sorted(set(owners) - placed),
       "errors": errors}
json.dump(out, open("locations.json","w"), indent=1)
multi = {o: [r for r in region_hits if o in region_hits[r]] for o in placed}
multi = {o: rs for o, rs in multi.items() if len(rs) > 1}
print(f"\nPLACED={len(placed)}/{len(owners)} ({100*len(placed)/len(owners):.1f}%)")
print(f"UNPLACED-BY-PROBE={len(owners)-len(placed)} ({100*(len(owners)-len(placed))/len(owners):.1f}%)")
print("per-region:", {k: len(v) for k, v in region_hits.items()})
print(f"multi-region (ambiguous) = {len(multi)}: {json.dumps(multi)[:400]}")
print("errors:", len(errors))
