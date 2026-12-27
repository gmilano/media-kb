#!/usr/bin/env python3
"""pass 180: Pattern 517 (MIT byte formula as a SCREEN, never an identity test -- 148-R3),
Pattern 525's residue test on the Apache bodies, and the badge-vs-file comparison (172-R3)."""
import os, re, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
V = json.load(open(os.path.join(HERE, "verify180.json")))
NOV = {r["slug"]: r for r in json.load(open(os.path.join(HERE, "novel_slugs.json")))}

print("=== Pattern 517 -- MIT = 1,057 B + len(holder). A SCREEN (148-R3), never identity ===")
hits = miss = 0
for slug, gs in sorted(V["results"].items()):
    for g in gs:
        if g["family"] != "MIT": continue
        p = os.path.join(HERE, "exhibits", slug.replace("/", "__") + "::" + g["cell"].replace("/", "_"))
        raw = open(p, "rb").read()                      # 164-R6 BINARY
        txt = raw.decode("utf-8", "replace")
        m = re.search(r"Copyright\s*(?:\(c\)|\(C\))?\s*([^\n]*)", txt)
        holder_full = (m.group(1).strip() if m else "")
        # the template's variable part is everything after "Copyright (c) " on that line
        hol = re.sub(r"^\s*\[?\d{4}\]?(\s*-\s*\[?\d{4}\]?)?\s*", "", holder_full).strip()
        title = 13 if txt.lstrip().startswith("MIT License") else 0
        pred = 1057 + len(hol) + (title - 13 if title == 0 else 0)
        pred = 1057 + len(hol) if title else 1057 + len(hol) - 13
        d = g["bytes"] - pred
        ok = "HIT " if d == 0 else f"{d:+d} "
        if d == 0: hits += 1
        else: miss += 1
        print(f"  {ok} {slug:44s} {g['cell']:14s} {g['bytes']:6d} B  pred={pred:6d}  holder={hol!r}")
print(f"  screen: {hits} exact / {hits+miss} MIT bodies  ({100*hits/(hits+miss):.1f} %)")

print("\n=== Pattern 525 residue -- Apache canonical is 11,357 B; what is missing below it? ===")
for slug, gs in sorted(V["results"].items()):
    for g in gs:
        if g["family"] != "Apache": continue
        p = os.path.join(HERE, "exhibits", slug.replace("/", "__") + "::" + g["cell"].replace("/", "_"))
        raw = open(p, "rb").read(); txt = raw.decode("utf-8", "replace")
        flat = re.sub(r"\s+", " ", txt)
        has_appx = "APPENDIX: How to apply the Apache License" in flat
        has_s6 = "6. Trademarks." in flat
        has_boiler = "Copyright [yyyy] [name of copyright owner]" in flat or "Copyright [yyyy]" in flat
        named = re.findall(r"Copyright\s+(?:\(c\)\s*)?(?!\[yyyy\])(\d{4}[^\n]{0,60})", txt)
        print(f"  {slug:44s} {g['cell']:16s} {g['bytes']:6d} B  d={g['bytes']-11357:+6d}  "
              f"APPENDIX={has_appx} S6={has_s6} boilerplate={has_boiler}")
        if named: print(f"        named holder in body: {named[:2]}")

print("\n=== badge (SPDX, search/repositories) vs the FILE this pass read (172-R3) ===")
FAM2SPDX = {"MIT": {"MIT"}, "Apache": {"Apache-2.0"}, "BSD": {"BSD-3-Clause", "BSD-2-Clause"},
            "GPL": {"GPL-2.0", "GPL-3.0"}, "AGPL": {"AGPL-3.0"}, "MPL": {"MPL-2.0"},
            "ISC": {"ISC"}, "CC0": {"CC0-1.0"}, "Unlicense": {"Unlicense"}}
agree = dis = nofile = 0
for slug in NOV:
    if slug not in {s for s in V["results"]} and slug not in V["trunks"]: continue
    if slug not in V["trunks"]: continue
    badge = NOV[slug]["badge"]
    gs = V["results"].get(slug)
    if not gs:
        print(f"  NO FILE   {slug:46s} badge={badge}")
        nofile += 1; continue
    fams = {g["family"] for g in gs}
    ok = any(badge in FAM2SPDX.get(f, set()) for f in fams)
    if ok and len(gs) == 1: agree += 1
    elif ok and len(gs) > 1:
        print(f"  LOSSY     {slug:46s} badge={badge:14s} files={sorted(fams)} <- badge names ONE of {len(gs)}")
        agree += 1
    else:
        print(f"  DISAGREE  {slug:46s} badge={badge:14s} file={sorted(fams)}")
        dis += 1
print(f"  agreements {agree} / disagreements {dis} / badge-with-no-file {nofile}")
