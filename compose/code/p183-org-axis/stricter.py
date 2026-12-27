#!/usr/bin/env python3
"""pass 183, `183-P5` / nomination 3 -- IS THE CATALOGUE EVER STRICTER THAN THE FILE?

Pass 182 found `grame-cncm/faust` catalogued GPL-2.0 with a file stating LGPL-2.1: the first
catalogue error that costs a client FREEDOM IT WAS ENTITLED TO. The question is whether that is a
class or a slip.

The population is chosen by the DIRECTION of the possible error: rows this KB publishes with a
COPYLEFT cell. A permissive cell cannot be "stricter than the file" -- there is nothing stricter
below it -- so screening permissive rows would be 181-D4 again, a test on a population where it
cannot fire.

173-R1/179-D5: every spelling probed, nothing returned early. 170-R9: spellings explicit.
181-R1: the SECOND status line. 180-R8: a FORK's notice is not a statement about the fork.
"""
import json, os, re, subprocess, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "compose", "code", "p180-frozen-oracle"))
from family import classify
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
COPYLEFT = re.compile(r"\b(AGPL-3\.0|GPL-3\.0|GPL-2\.0)\b")
SP = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "LICENCE.txt",
      "COPYING", "COPYING.txt", "COPYING.md", "COPYING.LESSER", "COPYING.LIB",
      "LICENSE.LESSER", "license", "License"]
BD = os.path.join(HERE, "bodies_strict"); os.makedirs(BD, exist_ok=True)
STRICTNESS = {"AGPL": 4, "GPL": 3, "LGPL": 2, "MPL": 1.5, "EUPL": 1.5,
              "Apache": 1, "MIT": 1, "BSD": 1, "ISC": 1, "CC0": 1, "Unlicense": 1,
              "CC-BY": 1, "CC-BY-SA": 1.5, "CC-BY-NC": 2}

# ---- population: catalogued rows with a COPYLEFT cell, newest sections first
pop = collections.OrderedDict()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        if not line.lstrip().startswith("|"): continue
        m = COPYLEFT.search(line)
        if not m: continue
        for s in SLUG.findall(line):
            s = s.rstrip(".").rstrip("/")
            pop.setdefault(s, {"cell": m.group(1), "file": f})
print(f"POPULATION: {len(pop)} catalogued slugs published with a COPYLEFT cell "
      f"(AGPL-3.0 / GPL-3.0 / GPL-2.0) across {len(FILES)} content files")
cells = collections.Counter(v["cell"] for v in pop.values())
print(f"  cell histogram: {dict(cells)}")

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 45
targets = list(pop.items())[:LIMIT]

def fetch(url):
    out = os.path.join(BD, "._tmp")
    r = subprocess.run(["curl", "-sS", "-D", "-", "-o", out, "--max-time", "25", url],
                       capture_output=True, text=True)
    codes = re.findall(r"^HTTP/[\d.]+ (\d{3})", r.stdout, re.M)
    real = codes[-1] if codes else "ERR"
    return (real, open(out, "rb").read()) if real == "200" and os.path.exists(out) else (real, None)

res, read_n = {}, 0
for slug, meta in targets:
    grants = []
    for br in ("main", "master"):
        for sp in SP:
            code, raw = fetch(f"https://raw.githubusercontent.com/{slug}/{br}/{sp}")
            if raw is None: continue
            fam, how = classify(raw)
            fn = slug.replace("/", "__") + f"::{br}::" + sp
            open(os.path.join(BD, fn), "wb").write(raw)
            grants.append({"branch": br, "spelling": sp, "bytes": len(raw), "family": fam})
            read_n += 1
        if grants: break           # the branch is resolved once one spelling answers; spellings are NOT
    res[slug] = {**meta, "grants": grants}
if os.path.exists(os.path.join(BD, "._tmp")): os.remove(os.path.join(BD, "._tmp"))
json.dump(res, open(os.path.join(HERE, "stricter.json"), "w"), indent=1, sort_keys=True)

print(f"\nBODIES READ: {read_n} over {len(targets)} repositories probed\n")
print(f"{'slug':<44}{'cell':<11}{'file family(ies)':<22}{'verdict'}")
stricter, agree, looser, unreach = [], [], [], []
for slug, v in res.items():
    if not v["grants"]:
        unreach.append(slug); continue
    fams = sorted({g["family"] for g in v["grants"]})
    cell_fam = "AGPL" if v["cell"].startswith("AGPL") else "GPL"
    cs = STRICTNESS[cell_fam]
    fs = max(STRICTNESS.get(f, 99) for f in fams)
    verdict = ("STRICTER THAN FILE" if cs > fs else
               "looser than file" if cs < fs else "agrees")
    (stricter if cs > fs else looser if cs < fs else agree).append((slug, v["cell"], "/".join(fams)))
    flag = "  <<<<<" if cs > fs else ""
    print(f"{slug:<44}{v['cell']:<11}{'/'.join(fams):<22}{verdict}{flag}")
print(f"\nUNREACHABLE at {len(SP)} spellings x 2 branches: {len(unreach)}  {unreach}")
print(f"AGREES {len(agree)} | STRICTER THAN FILE {len(stricter)} | looser than file {len(looser)}")
for s, c, f in stricter:
    print(f"   STRICTER: {s}  cell {c}  file {f}")
