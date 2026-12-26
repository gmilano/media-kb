#!/usr/bin/env python3
"""p159 — 159-P4: can Taiwan's Art. 42 DNS-suspension registry be JOINED to a platform's own
statutory filing? Nomination 4 called this 'the only machine-readable enforcement output on
this plane'. A join needs a shared key with overlapping VALUES, not merely a shared column
name, so all three candidate keys are tested for value overlap, not for presence.
"""
import json, sys, collections
d = json.load(open(sys.argv[1]))
cols = d["columns"]; ix = {c: i for i, c in enumerate(cols)}
gov = [r for r in d["rows"] if r[ix["section"]] == "dns_blocked_sites"]
plat = [r for r in d["rows"] if r[ix["section"]] == "afa_transparency_report"]
enf = [r for r in d["rows"] if r[ix["section"]] == "platform_enforcement"]
print(f"rows: gov registry {len(gov)}  platform filings {len(plat)}  platform enforcement {len(enf)}")
print(f"gov publishers    : {sorted({r[ix['publisher']] for r in gov})}")
print(f"platform publishers: {sorted({r[ix['publisher']] for r in plat})}")
print()

def months(rows):
    out = set()
    for r in rows:
        p = r[ix["period"]]
        out.add(p) if ".." not in p else out.update({p.split("..")[0], p.split("..")[1]})
    return out

for key in ("category", "period"):
    g = {r[ix[key]] for r in gov if r[ix[key]] != ""}
    p = {r[ix[key]] for r in plat if r[ix[key]] != ""}
    print(f"KEY {key!r}")
    print(f"   gov distinct      : {len(g)}  {sorted(g)[:6]}")
    print(f"   platform distinct : {len(p)}  {sorted(p)[:6]}")
    print(f"   INTERSECTION      : {len(g & p)}  {sorted(g & p)[:6]}")
    print()

gm, pm = months(gov), months(plat)
print("KEY 'period', normalised to endpoint months (the most generous reading possible)")
print(f"   gov months      : {sorted(gm)}")
print(f"   platform months : {sorted(pm)}")
print(f"   INTERSECTION    : {sorted(gm & pm)}")
gmin, gmax = min(gm), max(gm)
pmin, pmax = min(pm), max(pm)
print(f"   gov window {gmin}..{gmax}   platform window {pmin}..{pmax}")
print(f"   windows overlap : {not (gmax < pmin or pmax < gmin)}")
print()
print("KEY 'domain'")
print(f"   present in the aggregated extract? {'domain' in cols}")
print("   The domain-level registry exists only in raw/dns-blocked-sites.csv; no platform")
print("   filing names a domain at all, so the key has no counterpart to join TO.")
print()
shared = [k for k in ("category", "period", "domain")
          if ({r[ix[k]] for r in gov if k in ix and r[ix[k]] != ""} &
              {r[ix[k]] for r in plat if k in ix and r[ix[k]] != ""})]
print(f"=== 159-P4 verdict: shared keys with overlapping values = {len(shared)} {shared} ===")
print("REFUTED — no shared key." if not shared else f"CONFIRMED on {shared}")
