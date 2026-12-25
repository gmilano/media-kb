#!/usr/bin/env python3
"""Pattern 412, applied: classify a licence by its GRANT VERB, never by byte count.

Reads a fetched licence file from disk and reports the grant it actually makes.
Whitespace is collapsed before matching (step 2) because the GitHub MIT template
wraps `to deal in the Software without restriction` at column 76.
UNCLASSIFIED is emitted rather than a guess (step 4).
"""
import re, sys, pathlib

# Order matters: AFFERO before GENERAL, or AGPL reports as GPL (step 3).
LAW = [
    ("MIT",        "to deal in the software without restriction"),
    ("AGPL-3.0",   "gnu affero"),
    ("LGPL",       "gnu lesser"),
    ("GPL",        "gnu general public"),
    ("MPL-2.0",    "mozilla public license"),
    ("BSD",        "redistribution and use in source and binary"),
    ("Unlicense",  "this is free and unencumbered software released into the public domain"),
    ("CC0-1.0",    "creative commons legal code"),
]

def classify(text: str):
    flat = re.sub(r"[\s\u00a0]+", " ", text).strip().lower()
    if "apache license" in flat and "version 2.0" in flat:
        return "Apache-2.0", "Apache License + Version 2.0"
    for spdx, verb in LAW:
        if verb in flat:
            return spdx, verb
    # Step 4: say so, do not guess.
    if "all rights reserved" in flat:
        return "UNCLASSIFIED/PROPRIETARY", "all rights reserved, no grant verb"
    return "UNCLASSIFIED", "no grant verb matched"

if __name__ == "__main__":
    for p in sys.argv[1:]:
        f = pathlib.Path(p)
        if not f.exists():
            print(f"{f.name}\tMISSING\t-\t-"); continue
        b = f.read_bytes()
        spdx, why = classify(b.decode("utf-8", "replace"))
        print(f"{f.name}\t{spdx}\t{len(b)}\t{why}")
