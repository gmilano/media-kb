#!/usr/bin/env python3
"""pass 183 -- read the LICENCE FILE for every row this pass intends to publish.

Rules honoured IN CODE:
  181-R1  `curl -sI | head -1` is the agent proxy's CONNECT. Read the SECOND status line.
  170-R9  the host is case-sensitive: spellings are enumerated EXPLICITLY, never globbed.
  173-R1 / 179-D5  never return after the first grant -- EVERY spelling is probed, every hit kept.
  165-R12 a NOTICE is not a grant; it is fetched, labelled, and never classified as one.
  178-D1  bodies are read as BYTES.
  167-R5  whitespace is flattened before matching.
  180-D6  family by TITLE -- imported from the COMMITTED p180 classifier so the two cannot drift.
  181-R3  the Unlicense pattern in that committed classifier spells the licence `unrestricted`
          where the licence says `unencumbered`; pass 181 published that and it is STILL shipped.
          A corrected pattern is applied HERE, and both verdicts are printed.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "compose", "code", "p180-frozen-oracle"))
from family import classify, CANON            # the COMMITTED classifier, imported not copied

SPELLINGS = ["LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.rst",
             "LICENCE", "LICENCE.md", "LICENCE.txt",
             "License", "License.md", "License.txt", "license", "license.md", "license.txt",
             "COPYING", "COPYING.txt", "COPYING.md", "COPYING.LESSER",
             "LICENSE-APACHE", "LICENSE-MIT", "LICENSE-APACHE-2.0", "LICENSE.APACHE2",
             "docs/LICENSE", "LICENSE/LICENSE", "NOTICE"]
BODYDIR = os.path.join(HERE, "bodies")

def fetch(url):
    """Returns (code, bytes|None). 181-R1: the SECOND status line is the real one."""
    out = os.path.join(BODYDIR, "._tmp")
    r = subprocess.run(["curl", "-sS", "-D", "-", "-o", out, "--max-time", "30", url],
                       capture_output=True, text=True)
    codes = re.findall(r"^HTTP/[\d.]+ (\d{3})", r.stdout, re.M)
    real = codes[-1] if codes else "ERR"
    if real == "200" and os.path.exists(out):
        return real, open(out, "rb").read()
    return real, None

CANDS = json.load(open(os.path.join(HERE, "candidates.json")))
results = {}
for c in CANDS:
    slug, br = c["slug"], c.get("branch", "main")
    got = []
    for sp in SPELLINGS:
        code, raw = fetch(f"https://raw.githubusercontent.com/{slug}/{br}/{sp}")
        if code != "200" or raw is None:
            continue
        fn = slug.replace("/", "__") + "::" + sp.replace("/", "_")
        open(os.path.join(BODYDIR, fn), "wb").write(raw)
        fam, how = classify(raw)
        flat = re.sub(rb"\s+", b" ", raw)
        unlic_fixed = b"free and unencumbered software released into the public domain" in flat.lower()
        unlic_shipped = b"free and unrestricted software released into the public domain" in flat.lower()
        got.append({"spelling": sp, "bytes": len(raw), "family": fam, "how": how,
                    "is_notice": sp == "NOTICE",
                    "mit_verb": b"to deal in the Software without restriction" in flat,
                    "unlicense_fixed_pattern": unlic_fixed,
                    "unlicense_shipped_pattern": unlic_shipped,
                    "canon": [k for k, v in CANON.items() if v == len(raw)]})
    results[slug] = {**c, "grants": got}
tmp = os.path.join(BODYDIR, "._tmp")
if os.path.exists(tmp): os.remove(tmp)
json.dump(results, open(os.path.join(HERE, "verify.json"), "w"), indent=1, sort_keys=True)

print(f"=== bodies READ this pass: {sum(len(v['grants']) for v in results.values())} "
      f"over {len(results)} repositories ===")
print(f"{'slug':<42}{'badge':<14}{'file(s) read':<46}{'family(ies)'}")
disagree, nogrant = [], []
for slug, v in sorted(results.items()):
    gs = [g for g in v["grants"] if not g["is_notice"]]
    if not gs:
        nogrant.append(slug)
        print(f"{slug:<42}{v['badge']:<14}{'(no grant file at 24 spellings)':<46}—")
        continue
    files = ", ".join(f"{g['spelling']}({g['bytes']}B)" for g in gs)
    fams  = "/".join(sorted({g["family"] for g in gs}))
    print(f"{slug:<42}{v['badge']:<14}{files[:44]:<46}{fams}")
    badge_fam = v["badge"].split("-")[0].replace("BSD", "BSD").replace("Apache", "Apache")
    if v["badge"] != "NOASSERTION" and not any(
            v["badge"].upper().startswith(f.upper()) or f.upper().startswith(badge_fam.upper())
            for f in {g["family"] for g in gs}):
        disagree.append((slug, v["badge"], fams))
print(f"\nNO GRANT FILE at any of {len(SPELLINGS)} spellings: {len(nogrant)}  {nogrant}")
print(f"BADGE-vs-FILE family disagreements: {len(disagree)}")
for s, b, f in disagree:
    print(f"   {s}: badge {b}  file {f}")
nf = sum(1 for v in results.values() for g in v["grants"] if g["is_notice"])
print(f"NOTICE files fetched and NOT counted as grants (165-R12): {nf}")
uf = sum(1 for v in results.values() for g in v["grants"] if g["unlicense_fixed_pattern"])
us = sum(1 for v in results.values() for g in v["grants"] if g["unlicense_shipped_pattern"])
print(f"181-R3 CONTROL — Unlicense by CORRECTED pattern (`unencumbered`): {uf}; "
      f"by the pattern STILL SHIPPED in p180/family.py (`unrestricted`): {us}")
