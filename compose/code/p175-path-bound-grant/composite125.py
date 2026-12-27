#!/usr/bin/env python3
"""pass 174 -- the COMPOSITE detector. 173-R1: a classifier that returns after the FIRST grant
cannot read a licence file that contains two. This one finds EVERY grant-family signature and,
for each one after the first, records the SCOPE -- which path it binds (nomination 1's mandatory
clause). 167-R5: whitespace-normalise before matching. 165-R12: a NOTICE/attribution appendix is
NOT a grant and is counted separately."""
import os, re, sys, json

HERE = os.path.dirname(os.path.abspath(__file__))

# A GRANT is identified by its operative verb, not by a mention (165-R1).
GRANTS = [
    ("MIT",        r"to deal in the Software without restriction"),
    ("Apache-2.0", r"Licensed under the Apache License, Version 2\.0|"
                   r"Apache License\s+Version 2\.0, January 2004"),
    ("AGPL-3.0",   r"GNU AFFERO GENERAL PUBLIC LICENSE"),
    ("GPL-3.0",    r"GNU GENERAL PUBLIC LICENSE\s+Version 3"),
    ("GPL-2.0",    r"GNU GENERAL PUBLIC LICENSE\s+Version 2"),
    ("LGPL",       r"GNU LESSER GENERAL PUBLIC LICENSE"),
    ("MPL-2.0",    r"Mozilla Public License"),
    ("EPL",        r"Eclipse Public License"),
    ("BSD",        r"Redistribution and use in source and binary forms"),
    ("ISC",        r"Permission to use, copy, modify, and/or distribute this software"),
    ("Unlicense",  r"free and unencumbered software released into the public domain"),
    ("CC0-1.0",    r"CC0 1\.0 Universal"),
    ("CC-BY",      r"Creative Commons Attribution"),
    ("Zlib",       r"altered source versions must be plainly marked"),
    ("BSL-1.0",    r"Boost Software License"),
]
COPYLEFT = {"AGPL-3.0", "GPL-3.0", "GPL-2.0", "LGPL", "MPL-2.0", "EPL", "CC-BY"}
PERMISSIVE = {"MIT", "Apache-2.0", "BSD", "ISC", "Unlicense", "CC0-1.0", "Zlib", "BSL-1.0"}

# 165-R12: these head an ATTRIBUTION appendix. Text under them is somebody else's notice,
# not a grant this repository makes.
NOTICE_HDR = re.compile(
    r"third[- ]party|3rd[- ]party|bundled|vendored|dependenc|attribution|acknowledg|"
    r"this (product|software) includes|portions? of this|the following (software|components|libraries)|"
    r"credits|notices? for", re.I)
# A scope marker binds a grant to a PATH.
PATH = re.compile(r"[\w./-]*?[\w-]+/[\w.-]+\.\w{1,6}|[\w-]+\.(?:patch|py|js|ts|c|h|cpp|go|rs|java|css|html|md|json|yaml|yml)\b")

def folded(s):
    return re.sub(r"\s+", " ", s)

def main():
    log = [l.rstrip("\n").split("\t") for l in open(os.path.join(HERE, "fetch_log125.tsv"))]
    log = [r for r in log if len(r) >= 6 and r[4] != "NONE"]
    out = []
    for fam, slug, spelling, nb, br, got in log:
        p = os.path.join(HERE, "bodies", slug.replace("/", "_"))
        raw = open(p, encoding="utf-8", errors="replace").read()
        f = folded(raw)
        found = []
        for name, pat in GRANTS:
            for m in re.finditer(pat, f, re.I):
                found.append((m.start(), name))
        found.sort()
        # collapse consecutive duplicates of the same family (one grant, matched twice)
        fams, seen = [], None
        for pos, name in found:
            if name != seen:
                fams.append((pos, name)); seen = name
        distinct = []
        for pos, name in fams:
            if name not in [d[1] for d in distinct]:
                distinct.append((pos, name))
        rec = {"family_titled": fam, "slug": slug, "spelling": spelling, "bytes": int(nb),
               "branch": br, "grants": [d[1] for d in distinct],
               "n_distinct": len(distinct)}
        if len(distinct) >= 2:
            # Is the SECOND grant under a notice/attribution header, or does it bind a path?
            second_pos = distinct[1][0]
            window = f[max(0, second_pos - 600):second_pos + 400]
            rec["notice_framed"] = bool(NOTICE_HDR.search(window))
            paths = [m.group(0) for m in PATH.finditer(window)]
            rec["scope_paths"] = sorted(set(paths))[:6]
            gset = set(d[1] for d in distinct)
            rec["crossing"] = bool(gset & PERMISSIVE) and bool(gset & COPYLEFT)
            rec["context"] = re.sub(r"\s+", " ", window[500:900]).strip()[:300]
        out.append(rec)
    json.dump(out, open(os.path.join(HERE, "composite125.json"), "w"), indent=1)

    comp = [r for r in out if r["n_distinct"] >= 2]
    print(f"files read                      : {len(out)}")
    print(f"files with >= 2 grant families  : {len(comp)}")
    for grp in ("MIT", "APACHE"):
        g = [r for r in out if r["family_titled"] == grp]
        c = [r for r in g if r["n_distinct"] >= 2]
        nf = [r for r in c if r.get("notice_framed")]
        bp = [r for r in c if not r.get("notice_framed") and r.get("scope_paths")]
        cross = [r for r in c if r.get("crossing")]
        print(f"\n--- titled {grp}: {len(g)} read ---")
        print(f"  composite (>=2 families)      : {len(c)}")
        print(f"  of those, NOTICE-framed (165-R12, not a grant): {len(nf)}")
        print(f"  of those, binding a named PATH: {len(bp)}")
        print(f"  permissive -> copyleft CROSSING: {len(cross)}")
        for r in sorted(c, key=lambda x: -x["bytes"]):
            tag = "NOTICE" if r.get("notice_framed") else ("PATH" if r.get("scope_paths") else "BARE")
            print(f"   [{tag:6s}] {r['bytes']:7d} {r['slug']:50s} {'+'.join(r['grants'])}"
                  + ("  CROSSING" if r.get("crossing") else ""))
    return 0

sys.exit(main())
