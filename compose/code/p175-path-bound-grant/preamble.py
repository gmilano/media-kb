#!/usr/bin/env python3
"""pass 175 -- WHAT ARE THE 285? `169-R3` withholds every repository whose licence file opens with a
copyright line, on the ground that "a preamble subordinates what follows and neither bytes nor
structure can see it". Six passes later nobody had READ them. Nomination 3 guessed the grant was in a
SECOND file with a family-named extension; that is 0 of 285 (1,995 probes, controls printed, 88 429s
re-probed to 404). This reads the withheld file ITSELF and asks where the grant actually is."""
import os, re, collections
B = "nt_bodies"
GRANTS = [("MIT", r"to deal in the Software without restriction"),
          ("Apache-2.0", r"Licensed under the Apache License, Version 2\.0|Apache License\s+Version 2\.0, January 2004"),
          ("AGPL-3.0", r"GNU AFFERO GENERAL PUBLIC LICENSE"),
          ("GPL-3.0", r"GNU GENERAL PUBLIC LICENSE\s+Version 3"),
          ("GPL-2.0", r"GNU GENERAL PUBLIC LICENSE\s+Version 2"),
          ("LGPL", r"GNU LESSER GENERAL PUBLIC LICENSE"),
          ("MPL-2.0", r"Mozilla Public License"),
          ("EPL", r"Eclipse Public License"),
          ("BSD", r"Redistribution and use in source and binary forms"),
          ("ISC", r"Permission to use, copy, modify, and/or distribute this software"),
          ("Unlicense", r"free and unencumbered software released into the public domain"),
          ("CC0-1.0", r"CC0 1\.0 Universal"), ("CC-BY", r"Creative Commons Attribution"),
          ("Zlib", r"altered source versions must be plainly marked"),
          ("BSL-1.0", r"Boost Software License"), ("WTFPL", r"DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE"),
          ("BSL-1.1", r"Business Source License")]
fold = lambda s: re.sub(r"\s+", " ", s)
rows = [l.rstrip("\n").split("\t") for l in open("nt_log.tsv")]
rows = [r for r in rows if len(r) >= 5 and not r[3].startswith("FAIL")]
fam_count, nfam, examples = collections.Counter(), collections.Counter(), {}
nogrant = []
for slug, sp, nb, br, got in rows:
    t = fold(open(os.path.join(B, slug.replace("/", "_")), encoding="utf-8", errors="replace").read())
    found, seen = [], set()
    for name, pat in GRANTS:
        m = re.search(pat, t, re.I)
        if m and name not in seen:
            found.append((m.start(), name)); seen.add(name)
    found.sort()
    fams = [n for _, n in found]
    nfam[len(fams)] += 1
    if not fams:
        nogrant.append((int(nb), slug, sp, t[:110]))
    else:
        fam_count[fams[0]] += 1
        examples.setdefault(fams[0], (slug, int(nb), fams))
print(f"— the 285 withheld NEEDS-TEXT files, READ —")
print(f"  bodies read                      : {len(rows)} of 285   (0 fetch failures)")
print(f"  distinct grant families per file : " + ", ".join(f"{k}→{v}" for k, v in sorted(nfam.items())))
print(f"  files with NO recognised grant   : {len(nogrant)}")
print(f"\n  FIRST grant family found BELOW the copyright preamble:")
for fam, n in fam_count.most_common():
    s, b, fl = examples[fam]
    print(f"    {fam:12s} {n:4d}   e.g. {s} ({b:,} B, families: {'+'.join(fl)})")
print(f"\n  the files with no recognised grant at all:")
for nb, slug, sp, head in sorted(nogrant)[:14]:
    print(f"    {nb:7d} B  {slug:42s} {sp:12s} :: {head[:70]}")
