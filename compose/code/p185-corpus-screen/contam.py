#!/usr/bin/env python3
"""pass 185 -- `185-F2`: the flattened MIT grant verb (`167-R5`) is the test this KB uses to DEFINE
its MIT population. It admits bodies that are NOT MIT licences. Zero network.

A large Apache-2.0 file that appends a vendored third-party MIT notice CONTAINS the MIT grant verb.
The verb says a MIT grant is PRESENT somewhere in the file. It does not say the file IS an MIT
licence. The discriminant is the verb's POSITION, not its presence.
"""
import os, re, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
GRANT = b"to deal in the software without restriction"
APACHE_TITLE = b"apache license version 2.0, january 2004"

rows = []
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    b = os.path.basename(dp)
    if not (b.startswith("bodies") or b.startswith("exhibits") or b.startswith("nt_bodies")):
        continue
    for fn in fns:
        p = os.path.join(dp, fn)
        if not os.path.isfile(p) or fn.split("::")[-1].startswith("NOTICE"):
            continue
        blob = open(p, "rb").read()
        flat = re.sub(rb"\s+", b" ", blob).lower()
        if GRANT not in flat:
            continue
        pos = flat.find(GRANT)
        rows.append({"file": fn, "bytes": len(blob),
                     "verb_offset": pos,
                     "verb_frac": round(pos / max(len(flat), 1), 3),
                     "apache_title": APACHE_TITLE in flat,
                     "sha": hashlib.sha256(blob).hexdigest()[:12]})
uniq = {}
for r in rows:
    uniq.setdefault((r["file"].split("::")[0], r["sha"]), r)
pop = list(uniq.values())
print(f"bodies carrying the flattened MIT grant verb: {len(rows)}  distinct: {len(pop)}")

ap = [r for r in pop if r["apache_title"]]
print(f"\n=== of those, carrying the APACHE-2.0 TITLE LINE as well: {len(ap)} "
      f"= {100*len(ap)/len(pop):.1f} % ===")
print(f"    their byte range: {min(r['bytes'] for r in ap):,} - {max(r['bytes'] for r in ap):,} B")
print(f"    the MIT verb sits at {min(r['verb_frac'] for r in ap):.0%}-"
      f"{max(r['verb_frac'] for r in ap):.0%} of the way through the file")
pure = [r for r in pop if not r["apache_title"]]
print(f"\n=== MIT-only bodies: {len(pure)} ===")
print(f"    byte range: {min(r['bytes'] for r in pure):,} - {max(r['bytes'] for r in pure):,} B")
print(f"    the MIT verb sits at {min(r['verb_frac'] for r in pure):.0%}-"
      f"{max(r['verb_frac'] for r in pure):.0%} of the way through the file")

# the separating rule, measured -- NOT assumed (168-R1)
for thr in (0.5, 0.4, 0.3, 0.25, 0.2):
    fp = sum(1 for r in ap if r["verb_frac"] < thr)
    fn_ = sum(1 for r in pure if r["verb_frac"] >= thr)
    print(f"    verb_frac < {thr}: admits {len(ap)-fp}/{len(ap)} Apache as Apache, "
          f"wrongly drops {fn_}/{len(pure)} MIT")
for thr in (3000, 2500, 2000, 1500):
    fp = sum(1 for r in ap if r["bytes"] < thr)
    fn_ = sum(1 for r in pure if r["bytes"] >= thr)
    print(f"    bytes  < {thr}: Apache bodies under the bar {fp}, MIT bodies over it {fn_}")
json.dump({"verb_bodies": len(rows), "verb_bodies_distinct": len(pop),
           "apache_titled": len(ap), "apache_titled_pct": round(100*len(ap)/len(pop), 1),
           "apache_byte_min": min(r["bytes"] for r in ap),
           "apache_byte_max": max(r["bytes"] for r in ap),
           "mit_only": len(pure),
           "mit_byte_min": min(r["bytes"] for r in pure),
           "mit_byte_max": max(r["bytes"] for r in pure),
           "apache_titled_files": sorted(r["file"] for r in ap)},
          open(os.path.join(HERE, "contam.json"), "w"), indent=1, sort_keys=True)
