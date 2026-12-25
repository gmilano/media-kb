#!/usr/bin/env python3
"""Classify a licence by its GRANT VERB (Pattern 412), never by byte count.

healthcare 3052-R4: the GitHub template breaks "to deal in the Software" across
column 76, so a line-wise grep returns 0 on canonical MIT. Normalise whitespace
BEFORE matching or the census deletes genuine licences.
"""
import glob, os, re, sys

def norm(t):
    return re.sub(r'\s+', ' ', t)

TESTS = [
    ("MIT",            r'to deal in the Software without restriction'),
    ("Apache-2.0",     r'Licensed under the Apache License, Version 2\.0|"License" shall mean the terms and conditions for use'),
    ("AGPL-3.0",       r'GNU AFFERO GENERAL PUBLIC LICENSE'),
    ("GPL-3.0",        r'GNU GENERAL PUBLIC LICENSE\b(?!.*AFFERO)'),
    ("LGPL",           r'GNU LESSER GENERAL PUBLIC LICENSE'),
    ("BSD-3-Clause",   r'Neither the name of .{0,80} nor the names of its contributors'),
    ("BSD-2-Clause",   r'Redistribution and use in source and binary forms'),
    ("MPL-2.0",        r'Mozilla Public License Version 2\.0'),
    ("CC0-1.0",        r'CC0 1\.0 Universal'),
    ("CC-BY-SA-4.0",   r'Attribution-ShareAlike 4\.0 International'),
    ("CC-BY-4.0",      r'Attribution 4\.0 International'),
    ("Unlicense",      r'This is free and unencumbered software released into the public domain'),
    ("ISC",            r'Permission to use, copy, modify, and/or distribute this software'),
]

APACHE_PATENT = r'grant of patent license|Grant of Patent License'

def classify(path):
    raw = open(path, 'rb').read()
    t = norm(raw.decode('utf-8', 'replace'))
    hits = [name for name, pat in TESTS if re.search(pat, t, re.I | re.S)]
    # AGPL/GPL both contain "GNU ... GENERAL PUBLIC LICENSE"; prefer the specific.
    if "AGPL-3.0" in hits:
        hits = [h for h in hits if h != "GPL-3.0"]
    if "BSD-3-Clause" in hits:
        hits = [h for h in hits if h != "BSD-2-Clause"]
    if "Apache-2.0" in hits:
        hits = [h for h in hits if h != "BSD-2-Clause"]
    return {
        "file": os.path.basename(path), "bytes": len(raw),
        "verdict": hits[0] if len(hits) == 1 else ("/".join(hits) if hits else "UNCLASSIFIED"),
        "all_matches": hits,
        "patent_grant": bool(re.search(APACHE_PATENT, t)),
    }

if __name__ == "__main__":
    files = sys.argv[1:] or sorted(glob.glob("corpus/*.txt"))
    byrepo = {}
    for f in files:
        base = os.path.basename(f)
        repo = base.split("__")[0]
        byrepo.setdefault(repo, []).append(classify(f))
    print(f"{'repo':<48} {'file':<34} {'bytes':>7}  {'verdict':<16} patent")
    print("-" * 120)
    for repo in sorted(byrepo):
        seen = {}
        for r in sorted(byrepo[repo], key=lambda x: x["file"]):
            key = (r["verdict"], r["bytes"])
            if key in seen:      # same licence on both branches — report once
                continue
            seen[key] = 1
            print(f"{repo:<48} {r['file'].split('__',1)[-1][:34]:<34} {r['bytes']:>7}  {r['verdict']:<16} {'YES' if r['patent_grant'] else '-'}")
        if len({v for v, _ in seen}) > 1:
            print(f"{'':<48} \033[1m=> DUAL/MULTIPLE: {sorted({v for v,_ in seen})}\033[0m")
