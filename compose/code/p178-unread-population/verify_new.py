#!/usr/bin/env python3
"""pass 178 -- verify candidate rows by READING the licence file, over the GENERATED 85-cell space
(Pattern 516), with nomination 3's fix applied: COPYRIGHT sorts AFTER every COPYING* and LICEN[CS]E*
spelling, because COPYRIGHT is an attribution file, not a grant file (165-R12 / 176-D2).
167-R5 honoured: whitespace is FLATTENED before matching a grant verb (the GitHub template breaks
`to deal in the Software` at column 76). 165-R14: a 000 is never read as a 404.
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

import json, os, subprocess, sys, re
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "bodies_new"); os.makedirs(OUT, exist_ok=True)

STEMS_GRANT = ["LICENSE","LICENCE","License","Licence","license","licence","COPYING","UNLICENSE","MIT-LICENSE"]
EXTS = ["", ".md", ".txt", ".html", ".rst", ".adoc", ".markdown", ".MD"]
IRREGULAR = ["LICENSE-MIT","LICENSE-APACHE","LICENSE-CODE","COPYING.LESSER","LICENSE.APACHE2"]
# 176-D2 FIX: COPYRIGHT last, after every grant-file spelling.
_SPELL_AS_RUN = [s+e for s in STEMS_GRANT for e in EXTS] + IRREGULAR + ["COPYRIGHT"+e for e in EXTS]
assert len(SPELL) == 85, len(SPELL)

CAND = [l.strip() for l in open(os.path.join(HERE, "candidates.txt")) if l.strip() and not l.startswith("#")]

FAMILY = [
    ("Apache-2.0", r"Apache License\s*,?\s*Version 2\.0"),
    ("MIT",        r"Permission is hereby granted, free of charge"),
    ("BSD-3",      r"Redistribution and use in source and binary forms.*?3\. Neither the name"),
    ("BSD-2",      r"Redistribution and use in source and binary forms"),
    ("GPL-3.0",    r"GNU GENERAL PUBLIC LICENSE\s*Version 3"),
    ("GPL-2.0",    r"GNU GENERAL PUBLIC LICENSE\s*Version 2"),
    ("AGPL-3.0",   r"GNU AFFERO GENERAL PUBLIC LICENSE"),
    ("LGPL",       r"GNU LESSER GENERAL PUBLIC LICENSE"),
    ("MPL-2.0",    r"Mozilla Public License Version 2\.0"),
    ("ISC",        r"Permission to use, copy, modify, and/or distribute this software"),
    ("Unlicense",  r"This is free and unencumbered software released into the public domain"),
    ("CC0-1.0",    r"CC0 1\.0 Universal"),
]
GRANT_VERBS = [r"to deal in the Software without restriction",
               r"Redistribution and use", r"hereby grants", r"You may obtain a copy of the License",
               r"permission to use, copy, modify", r"released into the public domain",
               r"copy, modify, and distribute", r"grants? you", r"License is hereby granted"]

def trunk(slug):
    try:
        p = subprocess.run(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"],
                           capture_output=True, text=True, timeout=60)
        for ln in p.stdout.splitlines():
            if ln.startswith("ref:"):
                return ln.split()[1].rsplit("/",1)[-1]
    except Exception: pass
    return None

def fetch(slug, tr, sp):
    dest = os.path.join(OUT, f"{slug.replace('/','__')}.{sp.replace('/','__')}")
    try:
        p = subprocess.run(["curl","-s","--max-time","40","-o",dest,"-w","%{http_code}",
                            f"https://raw.githubusercontent.com/{slug}/{tr}/{sp}"],
                           capture_output=True, text=True, timeout=60)
        code = (p.stdout or "000").strip()[-3:]
    except subprocess.TimeoutExpired:
        code = "124"
    if code == "200" and os.path.getsize(dest) > 0:
        return dest, os.path.getsize(dest)
    if os.path.exists(dest): os.remove(dest)
    return None, code

def classify(path):
    raw = open(path, encoding="utf-8", errors="replace").read()
    flat = re.sub(r"[\s]+", " ", raw)                      # 167-R5
    fam = next((f for f,pat in FAMILY if re.search(pat, flat, re.I|re.S)), None)
    verb = next((v for v in GRANT_VERBS if re.search(v, flat, re.I)), None)
    title = next((l.strip() for l in raw.splitlines() if l.strip()), "")[:90]
    holder = None
    m = re.search(r"Copyright \(c\)\s*[0-9,\-\s]*([^\n]{0,70})", raw)
    if m: holder = m.group(1).strip().rstrip(".")
    return fam, verb, title, holder, len(raw.encode())

def one(slug):
    tr = trunk(slug)
    if not tr: return {"slug":slug,"error":"ls-remote-REFUSED"}
    for sp in SPELL:
        dest, info = fetch(slug, tr, sp)
        if dest:
            fam, verb, title, holder, nb = classify(dest)
            return {"slug":slug,"trunk":tr,"spelling":sp,"bytes":nb,"family":fam,
                    "grant_verb":verb,"title":title,"holder":holder}
    return {"slug":slug,"trunk":tr,"spelling":None,"error":"no grant file at any of 85 cells"}

print(f"  candidates: {len(CAND)}   spellings (generated, COPYRIGHT last): {len(SPELL)}")
print("  CONTROLS (168-R1):")
c = one("Zulko/moviepy");      print(f"   positive Zulko/moviepy -> {c.get('spelling')} {c.get('bytes')} B {c.get('family')}")
c2 = one("gmilano/nope-178-xyz"); print(f"   negative invented slug -> {c2.get('error')}")
sys.stdout.flush()
res = []
with ThreadPoolExecutor(max_workers=5) as ex:
    for r in ex.map(one, CAND):
        res.append(r); print("   ", json.dumps(r)[:200]); sys.stdout.flush()
json.dump(res, open(os.path.join(HERE,"verify_new.json"),"w"), indent=1)
print(f"\n  read a licence file for {sum(1 for r in res if r.get('spelling'))} of {len(res)}")


# the LIVE space (pass 179+). The as-run list above is provenance only.
SPELL = _SPELL_SHARED
_assert_ordering(SPELL)
_AS_RUN = _SPELL_AS_RUN
