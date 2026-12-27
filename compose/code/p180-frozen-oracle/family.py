#!/usr/bin/env python3
"""pass 180 -- the licence FAMILY test, classified by the TITLE and corroborated by BYTES.

180-D6: the first version ordered AGPL before GPL and matched `AFFERO` anywhere in the body.
**GPL-3.0 section 13 is titled "Use with the GNU Affero General Public License"**, so EVERY GPL-3.0
file was misfamilied as AGPL -- including `shahradelahi/drm`, whose badge said GPL-3.0 and was RIGHT
(35,149 B = the GPL-3 canonical count this KB publishes; the word AFFERO first occurs at char
28,979). 172-R3's fifteenth reproduction, in the catalogue's favour.

This is 179-D3 one licence to the left: that pass found MPL-2.0 names the LGPL as a Secondary
License and fixed the ORDER. Ordering is not enough -- a GPL-3 body names Affero no matter where
AGPL sits in the list. **Match the TITLE, which is the one line a template cannot borrow.**
"""
import re
CANON = {"GPL-3.0": 35149, "AGPL-3.0": 34523, "Apache-2.0": 11357, "MPL-2.0": 16725,
         "CC0-1.0": 7048, "GPL-2.0": 18092}
TITLE = [("AGPL",      r"GNU AFFERO GENERAL PUBLIC LICENSE"),
         ("LGPL",      r"GNU LESSER GENERAL PUBLIC LICENSE"),
         ("GPL",       r"GNU GENERAL PUBLIC LICENSE"),
         ("MPL",       r"Mozilla Public License"),
         ("Apache",    r"Apache License"),
         ("CC0",       r"CC0 1\.0 Universal"),
         ("CC-BY-NC",  r"Creative Commons Attribution-NonCommercial"),
         ("CC-BY-SA",  r"Creative Commons Attribution-ShareAlike"),
         ("CC-BY",     r"Creative Commons Attribution"),
         ("Unlicense", r"This is free and unrestricted software released into the public domain"),
         ("ISC",       r"ISC License"),
         ("BSD",       r"BSD \d-Clause"),
         ("MIT",       r"(The )?MIT License"),
         ("EUPL",      r"European Union Public Licence")]
BODY = [("MIT", r"Permission is hereby granted, free of charge"),
        ("ISC", r"Permission to use, copy, modify, and/or distribute"),
        ("BSD", r"Redistributions of source code must retain")]

def classify(raw: bytes):
    """Returns (family, how). `raw` MUST be the binary body (164-R6 / 178-D1)."""
    txt  = raw.decode("utf-8", "replace")
    head = re.sub(r"\s+", " ", txt.strip()[:400])        # 167-R5: flattened
    flat = re.sub(r"\s+", " ", txt)
    for name, pat in TITLE:
        if re.search(pat, head, re.I):
            return name, "title"
    for name, pat in BODY:                                # bare templates with no title line
        if re.search(pat, flat, re.I):
            return name, "body(no title)"
    return "UNKNOWN", "none"

if __name__ == "__main__":
    import os, json, glob
    HERE = os.path.dirname(os.path.abspath(__file__))
    print("=== re-classifying EVERY body this pass read, by TITLE (180-D6 fixed) ===")
    rows, changed = [], 0
    for p in sorted(glob.glob(os.path.join(HERE, "exhibits", "*"))):
        raw = open(p, "rb").read()
        f, how = classify(raw)
        base = os.path.basename(p)
        slug, cell = base.split("::", 1)
        corrob = ""
        for k, v in CANON.items():
            if len(raw) == v: corrob = f"  == canonical {k}"
        rows.append((slug.replace("__", "/"), cell, len(raw), f, how, corrob))
    for s, c, b, f, how, corrob in rows:
        print(f"  {s:50s} {c:16s} {b:7d} B  {f:10s} by {how}{corrob}")
    print(f"  bodies classified: {len(rows)}   UNKNOWN: {sum(1 for r in rows if r[3]=='UNKNOWN')}")
    json.dump([{"slug": s, "cell": c, "bytes": b, "family": f, "how": how}
               for s, c, b, f, how, _ in rows],
              open(os.path.join(HERE, "family.json"), "w"), indent=1)
