#!/usr/bin/env python3
"""pass 176 -- nominations 3 and 4, on two SMALL named populations.

N3: the 26 bare `NOASSERTION` licence cells in the two legacy trending tables (175-R3 found the only
    two mis-stated cells among 285 withheld repos were both of this shape, and both meant "no").
N4: the 40 sub-1,500 B oracle rows whose TITLE LINE names a family whose canonical text cannot fit
    in the file -- the offline grant-by-reference screen. 175-D1 says a URL in a copyright line is
    NOT a path, and the 9 POINTER candidates are where that defect would reproduce.

Same channel rules as refingerprint.py. Reads the BODY, never the badge."""
# ---- pass 179, nomination 3: THE SPELLING SPACE IS IMPORTED, NOT TYPED ----------------------
# The list below is kept as PROVENANCE -- it is what this script ran with when its committed JSON
# was produced -- and is no longer the live space. `compose/code/spellings.py` is the single
# definition; it fixes 176-D2 (COPYRIGHT sorted last, asserted at import) and 179-R1 (the
# extension-case asymmetry: the old EXTS uppercased `.MD` and nothing else, so `LICENSE.TXT` was
# not a cell of the "complete" product and six grants were sitting behind it).
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..")))
from spellings import SPELL as _SPELL_SHARED, assert_ordering as _assert_ordering

import os, sys, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib.util
spec = importlib.util.spec_from_file_location("rf", os.path.join(os.path.dirname(os.path.abspath(__file__)), "refingerprint.py"))
# refingerprint.py runs main() at import, so re-implement the two helpers instead of importing.
import subprocess
from concurrent.futures import ThreadPoolExecutor

def sh(cmd, t=60):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=t)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"

def trunk(slug):
    rc, out, _ = sh(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"], 90)
    if rc != 0: return None, "ls-remote-fail"
    m = re.search(r"ref:\s+refs/heads/(\S+)\s+HEAD", out)
    if m: return m.group(1), "resolved"
    return None, "detached-or-empty"

_SPELL_AS_RUN = ["LICENSE","LICENSE.md","LICENSE.txt","COPYING","LICENCE","license","LICENSE.rst","UNLICENSE",
         "COPYING.txt","LICENSE-MIT","LICENSE-APACHE","LICENSE.MIT","LICENCE.md","licence",
         "license.txt","license.md","COPYRIGHT","LICENSE.APACHE2","LICENSE-CODE","COPYING.md",
         "Licence","License","License.md","MIT-LICENSE","LICENSE.MD","COPYING.LESSER"]

REFUSAL = [r"all rights reserved\.?\s*$", r"(may not|not permitted to|prohibited from) (use|copy|modify|distribute|redistribute)",
           r"no (licen[cs]e|permission) is (hereby )?granted", r"not (open source|free software)",
           r"unauthori[sz]ed (use|copying|reproduction|distribution)",
           r"permission .{0,40}must be obtained", r"proprietary"]
GRANTV  = [r"to deal in the software without restriction", r"hereby grants? to you a",
           r"permission is hereby granted", r"redistribution and use", r"permission to use, copy",
           r"you may obtain a copy of the license", r"waive[sd]? all .{0,30}rights",
           r"copy, modify, and distribute", r"freely (usable|available)"]

def classify(txt):
    flat = re.sub(r"\s+", " ", txt)                      # 167-R5
    low  = flat.lower()
    refusal = [p for p in REFUSAL if re.search(p, low)]
    grant   = [p for p in GRANTV if re.search(p, low)]
    # grant-by-REFERENCE: names a family but does not quote it. Quoting is detected by the
    # family's own operative body, not by its name (165-R1 ORDERING).
    names, quotes = [], []
    for pat, fam, body in [
        (r"apache licen[cs]e", "Apache", r"to you a perpetual, worldwide, non-exclusive, no-charge"),
        (r"\bmit licen[cs]e\b|mit no attribution", "MIT", r"permission is hereby granted, free of charge"),
        (r"mozilla public licen[cs]e", "MPL", r"each contributor hereby grants you a world-wide"),
        (r"eclipse public licen[cs]e", "EPL", r"recipient a non-exclusive, worldwide, royalty-free"),
        (r"gnu affero", "AGPL", r"everyone is permitted to copy and distribute verbatim"),
        (r"gnu lesser", "LGPL", r"everyone is permitted to copy and distribute verbatim"),
        (r"gnu general public licen[cs]e", "GPL", r"everyone is permitted to copy and distribute verbatim"),
        (r"bsd \d-?clause", "BSD", r"redistribution and use in source and binary forms"),
        (r"creative commons|\bcc0\b|cc by", "CC", r"(to the extent possible under law|by exercising the licensed rights)"),
        (r"polyform", "PolyForm", r"ZZZ-no-canonical-body-known"),
        (r"business source|\bbusl\b", "BUSL", r"ZZZ"), (r"server side public|\bsspl\b", "SSPL", r"ZZZ"),
        (r"elastic licen[cs]e", "Elastic", r"ZZZ"), (r"commons clause", "CommonsClause", r"ZZZ"),
        (r"functional source|\bfsl\b", "FSL", r"ZZZ")]:
        if re.search(pat, low):
            names.append(fam)
            if re.search(body, low): quotes.append(fam)
    byref = [f for f in names if f not in quotes]
    return {"refusal": refusal, "grant": grant, "names": names, "quotes": quotes, "byref": byref}

def read_one(slug, outdir, want=None):
    rec = {"slug": slug, "trunk": None, "files": []}
    tr, how = trunk(slug); rec["trunk"], rec["trunk_how"] = tr, how
    if not tr: return rec
    order = ([want] if want else []) + [s for s in SPELL if s != want]
    safe = slug.replace("/", "__")
    for sp in order:
        dest = os.path.join(outdir, f"{safe}.{sp}")
        rc, out, _ = sh(["curl","-s","--max-time","40","-o",dest,"-w","%{http_code}",
                         f"https://raw.githubusercontent.com/{slug}/{tr}/{sp}"], 60)
        code = (out or "000").strip()[-3:]
        if code == "200" and os.path.exists(dest) and os.path.getsize(dest) > 0:
            txt = open(dest, encoding="utf-8", errors="replace").read()
            c = classify(txt)
            c.update({"path": sp, "bytes": os.path.getsize(dest),
                      "title": next((l.strip() for l in txt.splitlines() if l.strip()), "")[:100]})
            rec["files"].append(c)
            break
        elif os.path.exists(dest): os.remove(dest)
    return rec

def main():
    which, listfile, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(outdir, exist_ok=True)
    items = []
    for l in open(listfile):
        l = l.strip()
        if not l: continue
        parts = l.split("\t")
        items.append((parts[0], parts[1] if len(parts) > 1 else None))
    out = []
    with ThreadPoolExecutor(max_workers=10) as ex:
        for r in ex.map(lambda it: read_one(it[0], outdir, it[1]), items):
            out.append(r)
    json.dump(out, open(os.path.join(outdir, f"{which}.json"), "w"), indent=1)
    print(f"{which}: n={len(out)} with_file={sum(1 for r in out if r['files'])} "
          f"no_file={sum(1 for r in out if not r['files'] and r['trunk'])} "
          f"unreachable={sum(1 for r in out if not r['trunk'])}")

main()


# the LIVE space (pass 179+). The as-run list above is provenance only.
SPELL = _SPELL_SHARED
_assert_ordering(SPELL)
_AS_RUN = _SPELL_AS_RUN
