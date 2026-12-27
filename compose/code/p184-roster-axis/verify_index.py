#!/usr/bin/env python3
"""pass 184 -- read the LICENCE FILE for the index-axis rows this pass intends to publish.
Same rules as harvest.py: 181-R1, 170-R9, 173-R1, 165-R12, 178-D1, 167-R5, 180-D6, 175-D4.
Selection is DETERMINISTIC and stated: per organisation, the most-starred new permissive
repositories, capped so no single org dominates, then sorted by stars.
"""
import json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "compose", "code", "p180-frozen-oracle"))
from family import classify
SPELLINGS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.rst", "LICENCE", "LICENCE.md",
             "LICENCE.txt", "License", "License.md", "License.txt", "license", "license.md",
             "license.txt", "COPYING", "COPYING.txt", "COPYING.md", "COPYING.LESSER",
             "LICENSE-APACHE", "LICENSE-MIT", "LICENSE-APACHE-2.0", "LICENSE.APACHE2",
             "docs/LICENSE", "LICENSE/LICENSE", "NOTICE"]
BODYDIR = os.path.join(HERE, "bodies_index"); os.makedirs(BODYDIR, exist_ok=True)
def fetch(url, tag):
    out = os.path.join(BODYDIR, "._t_" + tag)
    for a in range(3):
        r = subprocess.run(["curl", "-sS", "-D", "-", "-o", out, "--max-time", "30", url],
                           capture_output=True, text=True)
        c = re.findall(r"^HTTP/[\d.]+ (\d{3})", r.stdout, re.M)
        real = c[-1] if c else "ERR"
        if real == "429":
            time.sleep(3 * (a + 1)); continue
        break
    raw = open(out, "rb").read() if (real == "200" and os.path.exists(out)) else None
    if os.path.exists(out): os.remove(out)
    return real, raw
ix = json.load(open(os.path.join(HERE, "indexaxis.json")))
CAP = 6
sel = []
for org, rec in sorted(ix.items()):
    if rec.get("status") != "200":
        continue
    rows = sorted(rec.get("new_permissive", []), key=lambda r: -r["stars"])[:CAP]
    for r in rows:
        sel.append({**r, "org": org, "region": rec["region"], "note": rec["note"]})
sel.sort(key=lambda r: -r["stars"])
print(f"selected {len(sel)} rows (<= {CAP} per org, most-starred first)", flush=True)
def one(h):
    slug, br = h["slug"], h.get("branch") or "main"
    hits = []
    for sp in SPELLINGS:
        code, raw = fetch(f"https://raw.githubusercontent.com/{slug}/{br}/{sp}",
                          slug.replace("/", "__") + "_" + sp.replace("/", "_"))
        if code != "200" or raw is None:
            continue
        open(os.path.join(BODYDIR, slug.replace("/", "__") + "::" + sp.replace("/", "_")), "wb").write(raw)
        fam, how = classify(raw)
        flat = re.sub(rb"\s+", b" ", raw).lower()
        hits.append({"spelling": sp, "bytes": len(raw), "family": fam, "is_notice": sp == "NOTICE",
                     "mit_verb": b"to deal in the software without restriction" in flat,
                     "apache_placeholder": (b"[yyyy] [name of copyright owner]" in flat
                                            or b"{yyyy} {name of copyright owner}" in flat),
                     "copyright_line": (lambda m: m.group(1).strip()[:120] if m else None)(
                         re.search(r"Copyright \(c\) (.+)", raw.decode("utf-8", "replace"), re.I))})
    g = [x for x in hits if not x["is_notice"]]
    return {**h, "hits": hits, "n_grants": len(g), "read_family": g[0]["family"] if g else None}
res = []
with ThreadPoolExecutor(max_workers=12) as ex:
    for i, r in enumerate(ex.map(one, sel), 1):
        res.append(r)
        if i % 15 == 0: print(f"  ... {i}/{len(sel)}", flush=True)
json.dump(res, open(os.path.join(HERE, "verify_index.json"), "w"), indent=1, sort_keys=True)
def norm(x):
    x = (x or "").upper()
    return "APACHE-2.0" if x.startswith("APACHE") else x
ok = [r for r in res if r["n_grants"]]
dis = [r for r in ok if not (
    (norm(r["read_family"]) == "MIT" and r["lic"] == "MIT") or
    (norm(r["read_family"]) == "APACHE-2.0" and r["lic"] == "Apache-2.0") or
    (norm(r["read_family"]).startswith("BSD") and r["lic"].startswith("BSD")) or
    (norm(r["read_family"]).startswith("CC0") and r["lic"] == "CC0-1.0") or
    (norm(r["read_family"]) == "ISC" and r["lic"] == "ISC"))]
print(f"\nread {len(res)}; grant file found {len(ok)}; badge/file DISAGREEMENTS {len(dis)}")
for d in dis: print(f"   {d['slug']:<42} badge {d['lic']:<14} file says {d['read_family']}")
