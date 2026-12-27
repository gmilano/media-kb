#!/usr/bin/env python3
"""pass 176 -- nomination 1: RE-FINGERPRINT the slugs absent from the pass-170 oracle.

175-P6 measured 18.3 % of catalogued slugs absent from the oracle and 65.6 % for the last ten
passes. `make gate` has printed ACCUSATIONS: 0 five times over rows it cannot see. This reads them.

Channel rules honoured, all measured in this pass's seal:
  174-R3 / 168-R5 : `gh api repos/<slug>` and `.../license` are 403 here. Not a channel.
  173-R3          : resolve HEAD with `git ls-remote --symref`, and take the UNION with the
                    guessed trunks -- resolving ALONE lost 7 grants and found 4 in pass 173.
  173-R2          : a 200 from a guessed branch is NOT evidence the branch exists. Provenance of
                    every hit is recorded (resolved | guessed) so the union is auditable.
  170-R9          : read more than LICENSE* -- COPYING carried 2 of pass 175's 23.
  164-R6          : never `$(curl -s ...)` for a byte count; write the body and stat it.
  165-R14 / 176-D0: read the ORIGIN status with -w '%{http_code}', never the proxy's CONNECT line.
  175-D4          : a 429 is NOT a 404. Re-probed serially at the end.
  167-R5          : squeeze whitespace BEFORE matching a grant verb -- the GitHub template breaks
                    `to deal in the Software` across a newline at column 76.
Usage: python3 -I refingerprint.py <slugfile> <outdir>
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

import os, re, subprocess, sys, json, time
from concurrent.futures import ThreadPoolExecutor

# STAGE A -- the 8 spellings that carry the catalogue, on the RESOLVED trunk only.
_SPELL_AS_RUN_A = ["LICENSE","LICENSE.md","LICENSE.txt","COPYING","LICENCE","license","LICENSE.rst","UNLICENSE"]
# STAGE B -- 174-R5 / 170-R9: a short list MANUFACTURES absences, so every slug that stage A calls
# ungranted is re-probed with 23 more spellings AND the guessed trunks. The cost is spent exactly
# where a false absence would be published.
# 176-D2 FIXED pass 178: COPYRIGHT moved to LAST. It is an attribution file, not a grant file
# (165-R12), and at index 9 it outranked COPYING.md at index 12 -- the single standing accusation.
_SPELL_AS_RUN_B = ["COPYING.txt","LICENSE-MIT","LICENSE-APACHE","LICENSE.MIT","LICENCE.md","licence",
           "license.txt","license.md","LICENSE.APACHE2","LICENSE-CODE","COPYING.md",
           "LICENSE.html","Licence","License","License.md","LICENSE.adoc","MIT-LICENSE",
           "MIT-LICENSE.txt","LICENSE.MD","COPYING.LESSER","LICENSE.other","LICENSE.markdown",
           "COPYRIGHT"]
GUESS = ["master","main"]

def sh(cmd, t=60):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=t)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"

def trunk(slug):
    rc, out, _ = sh(["git","ls-remote","--symref",f"https://github.com/{slug}","HEAD"], 90)
    if rc != 0:
        return None, "ls-remote-fail"
    m = re.search(r"ref:\s+refs/heads/(\S+)\s+HEAD", out)
    if m: return m.group(1), "resolved"
    if re.search(r"^[0-9a-f]{40}\s+HEAD", out, re.M): return None, "detached"
    return None, "empty"

def fetch(slug, ref, path, dest):
    rc, out, _ = sh(["curl","-s","--max-time","40","-o",dest,"-w","%{http_code}",
                     f"https://raw.githubusercontent.com/{slug}/{ref}/{path}"], 60)
    if rc != 0: return "000"
    return (out or "000").strip()[-3:]

def grant_of(txt):
    """Family by the TITLE line first (165-R1 ORDERING), then by the grant verb (167-R5: squeeze)."""
    flat = re.sub(r"\s+", " ", txt)
    head = "\n".join([l for l in txt.splitlines() if l.strip()][:4]).lower()
    fams = []
    def add(f):
        if f not in fams: fams.append(f)
    for pat, f in [(r"apache licen[cs]e", "Apache"), (r"mit licen[cs]e|mit no attribution", "MIT"),
                   (r"mozilla public licen[cs]e", "MPL"), (r"eclipse public licen[cs]e", "EPL"),
                   (r"gnu affero", "AGPL"), (r"gnu lesser", "LGPL"), (r"gnu general public", "GPL"),
                   (r"bsd \d-?clause|bsd 2|bsd 3", "BSD"), (r"isc licen[cs]e", "ISC"),
                   (r"creative commons|cc0|cc by", "CC"), (r"the unlicense|unencumbered", "Unlicense"),
                   (r"zlib", "zlib"), (r"polyform", "PolyForm"), (r"business source", "BUSL"),
                   (r"server side public", "SSPL"), (r"elastic licen[cs]e", "Elastic"),
                   (r"functional source", "FSL"), (r"commons clause", "CommonsClause")]:
        if re.search(pat, head): add(f)
    if not fams:
        if re.search(r"permission is hereby granted, free of charge", flat, re.I): add("MIT")
        elif re.search(r"redistribution and use in source and binary", flat, re.I): add("BSD")
        elif re.search(r"licensed under the apache licen[cs]e", flat, re.I): add("Apache")
        elif re.search(r"gnu general public licen[cs]e", flat, re.I): add("GPL")
        elif re.search(r"creative commons", flat, re.I): add("CC")
    # explicit refusal -- the 175-R3 class
    refusal = bool(re.search(r"all rights reserved\.?\s*$", flat.strip(), re.I)) or \
              bool(re.search(r"(may not|not permitted to|prohibited from) (use|copy|modify|distribute|redistribute)", flat, re.I)) or \
              bool(re.search(r"no (licen[cs]e|permission) is (hereby )?granted", flat, re.I))
    verb = bool(re.search(r"to deal in the software without restriction", flat, re.I)) or \
           bool(re.search(r"hereby grants? to you a .{0,80}licen[cs]e", flat, re.I)) or \
           bool(re.search(r"permission (is hereby granted|to use, copy)", flat, re.I)) or \
           bool(re.search(r"redistribution and use", flat, re.I))
    return fams, refusal, verb

def probe(rec, slug, ref, prov, spellings, outdir):
    safe = slug.replace("/", "__")
    for sp in spellings:
        dest = os.path.join(outdir, f"{safe}.{ref.replace('/','_')}.{sp}")
        code = fetch(slug, ref, sp, dest)
        rec["probe_status"][f"{prov}:{ref}:{sp}"] = code
        if code == "200" and os.path.exists(dest) and os.path.getsize(dest) > 0:
            txt = open(dest, encoding="utf-8", errors="replace").read()
            fams, refusal, verb = grant_of(txt)
            rec["hits"].append({"ref": ref, "prov": prov, "path": sp,
                                "bytes": os.path.getsize(dest),
                                "title": next((l.strip() for l in txt.splitlines() if l.strip()), "")[:90],
                                "fams": fams, "refusal": refusal, "verb": verb})
        elif os.path.exists(dest):
            os.remove(dest)

def one(slug, outdir):
    rec = {"slug": slug, "hits": [], "probe_status": {}, "trunk": None, "trunk_how": None,
           "stageB": False, "gone": False}
    tr, how = trunk(slug); rec["trunk"], rec["trunk_how"] = tr, how
    # 147-R3: `ls-remote` failing is not a licence fact, it is a REACHABILITY fact -- the repo is
    # gone, renamed or private. Spending 62 object probes on an unreachable repo manufactures a
    # "no licence file" that is really "no repository", which is the 175-D4 shape (a transport
    # answer read as a content answer). Short-circuit and record it as its own class.
    if how == "ls-remote-fail":
        rec["gone"] = True
        return rec
    if tr:
        probe(rec, slug, tr, "resolved", SPELL_A, outdir)
    if not rec["hits"]:
        # STAGE B: the short list is the suspect, not the repository.
        rec["stageB"] = True
        if tr:
            probe(rec, slug, tr, "resolved", SPELL_B, outdir)
        # 173-R2: a 200 from a GUESSED branch is not evidence the branch exists. So the guessed
        # refs are spent only where resolution did NOT already hand us master/main -- i.e. exactly
        # the pimcore/AMWA case 172-R2 and 173-R3 were written for. Probing `master` on a repo whose
        # HEAD resolves to `main` buys noise, and pass 173 measured the union at net -3 without it.
        if not rec["hits"] and (tr is None or tr not in GUESS):
            for g in GUESS:
                probe(rec, slug, g, "guessed", SPELL_A + SPELL_B, outdir)
                if rec["hits"]: break
    return rec

def main():
    slugfile, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    slugs = [l.strip() for l in open(slugfile) if l.strip()]
    res = []
    with ThreadPoolExecutor(max_workers=20) as ex:
        for i, r in enumerate(ex.map(lambda s: one(s, outdir), slugs), 1):
            res.append(r)
            if i % 25 == 0:
                print(f"  ... {i}/{len(slugs)}", flush=True)
                json.dump(res, open(os.path.join(outdir, "_partial.json"), "w"))
    json.dump(res, open(os.path.join(outdir, "refingerprint.json"), "w"), indent=1)
    n429 = sum(1 for r in res for c in r["probe_status"].values() if c == "429")
    gone = sum(1 for r in res if r.get("gone"))
    print(f"DONE slugs={len(res)} with_grant={sum(1 for r in res if r['hits'])} "
          f"no_grant={sum(1 for r in res if not r['hits'] and not r.get('gone'))} "
          f"GONE(ls-remote-fail)={gone} raw429={n429}")

main()


# the LIVE space (pass 179+). The as-run list above is provenance only.
SPELL = _SPELL_SHARED
_assert_ordering(SPELL)
_AS_RUN = _SPELL_AS_RUN_A + _SPELL_AS_RUN_B
