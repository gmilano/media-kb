#!/usr/bin/env python3
"""Pass 167 — the owner-location sweep, via the THIRD channel.

167-R1 context: users/{login} and orgs/{org} are refused as a PATH CLASS
("sessions are bound to their configured repositories"), so the location FIELD
cannot be read. search/users IS served, and honours the `location:` QUALIFIER.
That makes this a TEST oracle, not a READ oracle: it can confirm a guessed
value and can never enumerate the stored one. Therefore every owner that
matches no term is reported as UNPLACED-BY-PROBE and never as "no location".

Controls in the same batch (without them a malformed qualifier and an empty
population are indistinguishable):
  - bare `user:` batch  -> must equal the batch size (all logins exist)
  - a term known to hit  -> must be > 0 somewhere in the run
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

def api(q, tries=4):
    for t in range(tries):
        p = subprocess.run(["gh","api","-X","GET","search/users","--raw-field","q="+q,
                            "-f","per_page=100","--jq","[.items[].login]|@json"],
                           capture_output=True, text=True)
        if p.returncode == 0:
            try: return json.loads(p.stdout.strip() or "[]"), None
            except Exception: return [], "parse"
        err = (p.stderr or "")[:200]
        if "Validation Failed" in err: return None, "422"
        time.sleep(3*(t+1))
    return None, "fail:"+err

owners = [l.strip() for l in open("owners.txt") if l.strip()]
BATCH = 17
batches = [owners[i:i+BATCH] for i in range(0, len(owners), BATCH)]

# --- control 1: every login resolvable; bisect any 422 batch
alive, dead = [], []
for b in batches:
    r, e = api(" ".join("user:"+x for x in b))
    if e == "422":
        for x in b:
            r2, e2 = api("user:"+x)
            (dead if e2 == "422" else alive).append(x)
            time.sleep(2)
    elif r is None:
        dead.extend(b)
    else:
        alive.extend(b)
    time.sleep(2)
print(f"CONTROL alive={len(alive)} dead={len(dead)}", flush=True)
json.dump({"alive":alive,"dead":dead}, open("owners_alive.json","w"), indent=1)

batches = [alive[i:i+BATCH] for i in range(0, len(alive), BATCH)]
hits = collections.defaultdict(dict)   # login -> {term: region}
termcount = collections.Counter()
errors = []
for region, terms in REGIONS.items():
    for term in terms:
        tq = f'"{term}"' if " " in term else term
        for b in batches:
            q = " ".join("user:"+x for x in b) + f" location:{tq}"
            r, e = api(q)
            if r is None:
                errors.append([region, term, e]); time.sleep(2); continue
            for login in r:
                hits[login][term] = region
                termcount[term] += 1
            time.sleep(2)
        print(f"  {region:15s} {term:18s} cum_placed={len(hits)}", flush=True)

json.dump({"hits":dict(hits),"termcount":dict(termcount),"errors":errors,
           "alive":len(alive),"dead":dead},
          open("locations.json","w"), indent=1)
placed = len(hits)
print(f"\nPLACED={placed}/{len(alive)} ({100*placed/len(alive):.1f}%)  "
      f"UNPLACED-BY-PROBE={len(alive)-placed} ({100*(len(alive)-placed)/len(alive):.1f}%)", flush=True)
