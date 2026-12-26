#!/usr/bin/env python3
"""Pass 168 — PLATFORM-layer owner-location sweep, plus the owner-TYPE partition.

Inherits the channel findings of pass 167 verbatim and does not re-derive them:
  167-R1  users/{login} and orgs/{org} are refused as a PATH CLASS. The location
          FIELD cannot be read. search/users IS served and honours location:.
  167-R2  => this is a TEST oracle. It confirms a guessed value and can never
          enumerate the stored one. Every owner matching no term is
          UNPLACED-BY-PROBE, NEVER "has no location".

What is NEW here, and why it is not the same measurement as 167:
  - the population is the PLATFORM layer (owners of every repo-bearing row of
    verticals/solutions.md, 746 owners) and not the agent layer (319);
  - the owner-TYPE arm uses `type:org` / `type:user`, which unlike location: is a
    COMPLETE partition of the population: every GitHub account is exactly one of
    the two, so the two probes must SUM to the batch size. That sum is itself a
    control, and it is the one 167 could not have (it read owner.type from
    repos/{owner}/{repo}, which only serves ATTACHED repositories).

Controls in every run — without all three a malformed qualifier and an
unplaceable population are indistinguishable:
  - bare `user:` batch          -> must equal batch size
  - known-positive term         -> must be > 0
  - a term that must MISS       -> must be 0
  - type:org + type:user        -> must sum to the batch size (new this pass)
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
    err = ""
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

owners = [l.strip() for l in open(sys.argv[1] if len(sys.argv)>1 else "platform_owners.txt") if l.strip()]
B = 40
batches = [owners[i:i+B] for i in range(0, len(owners), B)]
U = lambda b: " ".join("user:"+x for x in b)
print(f"population={len(owners)} batches={len(batches)}", flush=True)

# ---- controls -------------------------------------------------------------
ctl = {}
r,e = api(U(batches[0])); ctl["bare_batch0"] = [-1 if r is None else len(r), len(batches[0]), e]; time.sleep(2)
r,e = api(U(batches[0])+" "+term("United States")); ctl["known_positive_US"] = [-1 if r is None else len(r), e]; time.sleep(2)
r,e = api(U(batches[0])+" "+term("Antarctica")); ctl["must_miss_Antarctica"] = [-1 if r is None else len(r), e]; time.sleep(2)
print("CONTROLS", json.dumps(ctl), flush=True)
assert ctl["bare_batch0"][0] == ctl["bare_batch0"][1], "batch control failed"
assert ctl["must_miss_Antarctica"][0] == 0, "must-miss control failed: "+json.dumps(ctl["must_miss_Antarctica"])
assert ctl["known_positive_US"][0] > 0, "known-positive control failed"

# ---- stage 0: the owner-TYPE partition (complete, not a test oracle) -------
# Every account is Organization xor User, so org+user must equal the batch size.
types = {"org": set(), "user": set()}
type_err = []
for b in batches:
    for k in ("org","user"):
        r, e = api(U(b) + f" type:{k}")
        if r is None: type_err.append([k, e]); time.sleep(2); continue
        types[k].update(r)
        time.sleep(2)
tot = len(types["org"]) + len(types["user"])
print(f"stage0 org={len(types['org'])} user={len(types['user'])} sum={tot}/{len(owners)} "
      f"overlap={len(types['org'] & types['user'])} errors={len(type_err)}", flush=True)

# ---- stage 1: region placement -------------------------------------------
region_hits = collections.defaultdict(set)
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
term_hits = collections.defaultdict(lambda: collections.defaultdict(list))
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

# ---- owner-type x placement cross-tab -------------------------------------
def rate(s):
    n = len(s)
    return (len(s & placed), n, round(100*len(s & placed)/n, 1) if n else None)
cross = {"Organization": rate(types["org"]), "User": rate(types["user"])}

out = {"population": len(owners), "batch_size": B, "controls": ctl,
       "type_partition": {"org": sorted(types["org"]), "user": sorted(types["user"]),
                          "sum": tot, "overlap": sorted(types["org"] & types["user"]),
                          "unclassified": sorted(set(owners) - types["org"] - types["user"]),
                          "errors": type_err},
       "region_hits": {k: sorted(v) for k, v in region_hits.items()},
       "term_hits": {r: {t: sorted(set(v)) for t, v in d.items()} for r, d in term_hits.items()},
       "placed": sorted(placed),
       "unplaced_by_probe": sorted(set(owners) - placed),
       "cross_type_placement": cross,
       "errors": errors}
json.dump(out, open("locations_platform.json","w"), indent=1)

n = len(owners); up = n - len(placed)
print(f"\nPLACED={len(placed)}/{n} ({100*len(placed)/n:.1f}%)")
print(f"UNPLACED-BY-PROBE={up} ({100*up/n:.1f}%)   [agent layer p167: 62.7%]")
print("per-region:", {k: len(v) for k, v in region_hits.items()})
print("cross type x placement:", json.dumps(cross))
multi = {o: [r for r in region_hits if o in region_hits[r]] for o in placed}
multi = {o: rs for o, rs in multi.items() if len(rs) > 1}
print(f"multi-region (ambiguous) = {len(multi)}")
print("errors:", len(errors), "type_errors:", len(type_err))
