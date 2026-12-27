#!/usr/bin/env python3
"""pass 187 POST-GROWTH freeze. `Pattern 521`: a nomination's denominators are re-derived AFTER this
pass's own growth, on ONE tree, and frozen here so pass 188 does not re-choose the population once a
result is known. Same definitions as preseal.py, verbatim.
"""
import os, re, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
LICTOK = re.compile(r"\b(MIT|Apache-2\.0|BSD-[23]-Clause|BSD|GPL-[23]\.0|AGPL-3\.0|LGPL-[23]\.[01]|MPL-2\.0|ISC|Unlicense|CC0-1\.0|CC-BY[A-Z0-9.-]*|NOASSERTION|EPL-2\.0|Zlib|WTFPL|Proprietary)\b")
cat, with_lic, rows, both = set(), set(), 0, 0
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        ss = [s.rstrip(".").rstrip("/") for s in SLUG.findall(line)]
        if line.lstrip().startswith("|"):
            rows += 1
            if ss and LICTOK.search(line): both += 1
        if LICTOK.search(line): with_lic.update(ss)
        cat.update(ss)
cat_lower = {s.lower() for s in cat}
bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    if not os.path.basename(dp).startswith(("bodies", "exhibits", "nt_bodies")): continue
    for fn in fns:
        p = os.path.join(dp, fn)
        if os.path.isfile(p):
            with open(p, "rb") as fh: bodies[os.path.relpath(p, ROOT)] = fh.read()
def cands(name):
    if "__" in name:
        o, _, r = name.partition("__"); return [f"{o}/{r}".lower()]
    pp = name.split("_")
    return [f"{'_'.join(pp[:i])}/{'_'.join(pp[i:])}".lower() for i in range(1, len(pp))] if len(pp) >= 2 else []
bs = {}
for rel, blob in bodies.items():
    cs = cands(os.path.basename(rel).split("::")[0])
    if not cs: continue
    k = next((c for c in cs if c in cat_lower), cs[0])
    if k not in bs or len(blob) > len(bodies[bs[k]]): bs[k] = rel
def mx(path, pat):
    v = [int(m) for m in re.findall(pat, open(os.path.join(ROOT, path), encoding="utf-8", errors="replace").read(), re.M)]
    return max(v) if v else 0
out = {"catalogued_slugs": len(cat), "slugs_with_lic": len(cat & with_lic), "table_rows": rows,
       "rows_with_both": both, "bodies": len(bodies), "body_slugs_distinct": len(bs),
       "unpublished_body_slugs": sum(1 for k in bs if k not in cat_lower),
       "pattern_max": mx("compose/patterns.md", r"^## Pattern (\d+)"),
       "trend_max": max(mx(f, r"Trend (\d+)") for f in FILES),
       "noise_max": max(mx(f, r"#(\d{3,4})\b") for f in FILES),
       "prior_pass186": json.load(open(os.path.join(ROOT, "compose/code/p186-publication-debt/postgrowth.json")))}
json.dump(out, open(os.path.join(HERE, "postgrowth.json"), "w"), indent=1, sort_keys=True)
for k, v in sorted(out.items()):
    if k != "prior_pass186": print(f"  {k:<26} {v}")
