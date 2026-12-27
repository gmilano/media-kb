#!/usr/bin/env python3
"""pass 177 -- verify this pass's candidate rows BY READING THE LICENCE FILE.

Eats this pass's own finding (177-R2): the spelling list is the CROSS PRODUCT of case x stem x
extension, not a hand-enumerated list. Pass 176 swept 31 of 81 and missed `LICENCE.txt` -- a
spelling this KB published at repos/foundations.md:13823 thirty-three passes earlier.

147-R3: git ls-remote proves REACHABILITY, not ownership and not a licence.
curl: the agent proxy prints `HTTP/1.1 200 Connection Established` BEFORE the origin status, so the
code is taken from -w '%{http_code}', never from -I's first line.
"""
# ---- pass 179, nomination 3: THE SPELLING SPACE IS IMPORTED, NOT TYPED ----------------------
# The list below is kept as PROVENANCE -- it is what this script ran with when its committed JSON
# was produced -- and is no longer the live space. `compose/code/spellings.py` is the single
# definition; it fixes 176-D2 (COPYRIGHT sorted last, asserted at import) and 179-R1 (the
# extension-case asymmetry: the old EXTS uppercased `.MD` and nothing else, so `LICENSE.TXT` was
# not a cell of the "complete" product and six grants were sitting behind it).
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..")))
from spellings import SPELL as _SPELL_SHARED, assert_ordering as _assert_ordering

import os, re, subprocess, sys, json
from concurrent.futures import ThreadPoolExecutor

STEMS = ["LICENSE", "LICENCE", "License", "Licence", "license", "licence", "COPYING", "COPYRIGHT",
         "UNLICENSE", "MIT-LICENSE"]
EXTS = ["", ".md", ".txt", ".html", ".rst", ".adoc", ".markdown", ".MD"]
_SPELL_AS_RUN = [s + e for s in STEMS for e in EXTS] + ["LICENSE-MIT", "LICENSE-APACHE", "LICENSE-CODE",
                                                "COPYING.LESSER", "LICENSE.APACHE2"]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bodies_new")
os.makedirs(OUT, exist_ok=True)

CANDS = [l.strip() for l in sys.stdin if l.strip()]

def sh(cmd, t=90):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=t)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"

def trunk(slug):
    rc, out, _ = sh(["git", "ls-remote", "--symref", f"https://github.com/{slug}", "HEAD"])
    if rc != 0:
        return None, "ls-remote-REFUSED"
    m = re.search(r"ref:\s+refs/heads/(\S+)\s+HEAD", out)
    return (m.group(1), "resolved") if m else (None, "no-symref")

GRANT = {
    "MIT": r"permission is hereby granted, free of charge",
    "Apache-2.0": r"to you a perpetual, worldwide, non-exclusive, no-charge",
    "BSD": r"redistribution and use in source and binary forms",
    "MPL-2.0": r"each contributor hereby grants you a world-wide",
    "GPL/AGPL/LGPL": r"everyone is permitted to copy and distribute verbatim",
    "Unlicense": r"anyone is free to copy, modify, publish, use",
    "CC0": r"to the extent possible under law",
}

def verify(slug):
    tr, how = trunk(slug)
    rec = {"slug": slug, "trunk": tr, "trunk_how": how, "hits": []}
    if not tr:
        return rec
    for sp in SPELL:
        dest = os.path.join(OUT, f"{slug.replace('/','__')}.{sp}")
        rc, out, _ = sh(["curl", "-s", "--max-time", "40", "-o", dest, "-w", "%{http_code}",
                         f"https://raw.githubusercontent.com/{slug}/{tr}/{sp}"], 60)
        code = (out or "000").strip()[-3:]
        if code == "200" and os.path.getsize(dest) > 0:
            b = open(dest, "rb").read()
            txt = b.decode("utf-8", "replace")
            flat = re.sub(r"\s+", " ", txt).lower()     # 167-R5: never a per-LINE grep for the verb
            fams = [f for f, p in GRANT.items() if re.search(p, flat)]
            title = next((l.strip() for l in txt.splitlines() if l.strip()), "")[:90]
            rec["hits"].append({"path": sp, "bytes": len(b), "title": title, "grant_verb": fams})
            break
        if os.path.exists(dest):
            os.remove(dest)
    return rec

print(f"  spellings swept: {len(SPELL)} (cross product, vs pass 176's hand-listed 31)")
res = []
with ThreadPoolExecutor(max_workers=6) as ex:
    for r in ex.map(verify, CANDS):
        res.append(r)
        if not r["trunk"]:
            print(f"  🔴 {r['slug']:44} {r['trunk_how']}")
        elif not r["hits"]:
            print(f"  ⚠️  {r['slug']:44} trunk={r['trunk']:8} NO licence file at {len(SPELL)} spellings")
        else:
            h = r["hits"][0]
            print(f"  ✅ {r['slug']:44} trunk={r['trunk']:8} {h['path']:14} {h['bytes']:7} B  "
                  f"grant_verb={h['grant_verb']}  “{h['title'][:50]}”")
json.dump(res, open(os.path.join(HERE, "verify_new.json"), "w"), indent=1)


# the LIVE space (pass 179+). The as-run list above is provenance only.
SPELL = _SPELL_SHARED
_assert_ordering(SPELL)
_AS_RUN = _SPELL_AS_RUN
