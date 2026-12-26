#!/usr/bin/env python3
"""166 ORACLE GATE — the gap the 165 repair gate cannot reach.

The 165 gate compares this KB's rows AGAINST EACH OTHER: it fires on INTERNAL
inconsistency. A licence this KB states WRONGLY BUT CONSISTENTLY in every row is
invisible to it (thecont1/c2pa-viewer: "Apache-2.0" in both of its rows, BSL 1.1 in
its file). This gate adds the missing EXTERNAL oracle: the licence FILE.

Rules enforced:
  165-R1  family decided by the earliest TITLE, never by a mention of a sibling
  164-R4  a licence cell belongs to a REPO, not a ROW -> skip multi-repo rows
  164-R5  licence column matched as a PATTERN
  163-R7  NOASSERTION / UNKNOWN is a badge value, not a claim
  165-R8  family patterns are case-INSENSITIVE
  164-R6  bytes come from the FILE on disk, never from $(curl -s ...)
  166     a time-converting grant (FSL/BUSL) is source-available TODAY
"""
import json, os, re, sys, collections

LIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lic")
TITLE_WINDOW = 240   # the title region; a sibling named in the BODY must not decide

FAM = [("FSL-1.1",   r'Functional Source License|FSL-1\.1'),
       ("BUSL-1.1",  r'Business Source License|BUSL'),
       ("AGPL-3.0",  r'GNU AFFERO GENERAL PUBLIC LICENSE'),
       ("LGPL-3.0",  r'GNU LESSER GENERAL PUBLIC LICENSE'),
       ("GPL-3.0",   r'GNU GENERAL PUBLIC LICENSE'),
       ("MPL-2.0",   r'Mozilla Public License'),
       ("EUPL-1.2",  r'European Union Public Licence'),
       ("Apache-2.0",r'Apache License'),
       ("BSD-3-Clause", r'BSD[ -]3-?Clause'),
       ("BSD-2-Clause", r'BSD[ -]2-?Clause|BSD\+Patent'),
       ("ISC",       r'ISC License'),
       ("Unlicense", r'This is free and unencumbered software'),
       ("CC0-1.0",   r'CC0 1\.0|Creative Commons Legal Code'),
       ("CC-BY-4.0", r'Creative Commons Attribution 4\.0'),
       ("Zlib",      r'zlib License'),
       ("BSL-1.0",   r'Boost Software License'),
       ("MIT",       r'MIT License|The MIT License|Permission is hereby granted, free of charge')]
FAMRE = [(f, re.compile(p, re.I)) for f, p in FAM]
PERMISSIVE = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense","CC0-1.0",
              "Zlib","BSL-1.0","CC-BY-4.0","MPL-2.0"}

def title_family(path):
    raw = open(path, "rb").read()
    flat = re.sub(rb'[\s]+', b' ', raw).decode("utf-8", "replace")
    head = flat[:TITLE_WINDOW]
    # 165-R1 says the EARLIEST TITLE decides. Implemented as list order on the first run,
    # this gate tagged netflix/vmaf -- whose file opens "LICENSE - BSD+Patent" -- as GPL-3.0
    # because a GPL mention sat later in the window and GPL sits earlier in the LIST. The
    # rule is about position in the TEXT, never position in the pattern table.
    best = None
    for f, rx in FAMRE:
        m = rx.search(head)
        if m and (best is None or m.start() < best[1]):
            best = (f, m.start())
    if best is None: return None, len(raw), head[:90]
    return best[0], len(raw), head[:90]

# 166-R1: in an APPEND-ONLY KB that documents its own repairs, every correction table
# plants a row that QUOTES the defect it fixed. A quotation is indistinguishable from a
# claim at row level, so the quoting CONTEXT must be read: 31 of this pass's 38 false
# positives were correction tables. The noise floor RISES with every honest repair.
QUOTING_HEADER = re.compile(
    r'roundup said|KB cell|\bsaid\b|published elsewhere|what this KB|claimed|'
    r'measured|before\s*\|\s*after|was\s*\|', re.I)
# 165 gate's qualifier check, which this gate shipped WITHOUT on its first run
QUALIFIER = re.compile(
    r'not MIT|misreport|said\s*[`"\']?(MIT|Apache)|was\s+MIT|published .*as|elsewhere as|'
    r'claims?\s+|wrong|defect|corrected|🔴|⚠️|BESPOKE|AND |OR |dual|carve-?out|'
    r'Enterprise Edition|by linkage|copyleft|additional terms|not open source', re.I)

LICCOL = re.compile(r'licen[sc]e', re.I)
BADGE  = re.compile(r'^\s*(UNKNOWN|NOASSERTION|—|-|n/?a|\?|null)\s*$', re.I)
CELLFAM = [(f, re.compile(p, re.I)) for f, p in [
    ("FSL-1.1", r'FSL-1\.1|Functional Source'), ("BUSL-1.1", r'BUSL|Business Source|BSL 1\.1'),
    ("AGPL-3.0", r'AGPL'), ("LGPL-3.0", r'LGPL[- ]?3'), ("LGPL-2.1", r'LGPL[- ]?2'),
    ("GPL-3.0", r'GPL[- ]?3|GPLv3'), ("GPL-2.0", r'GPL[- ]?2|GPLv2'), ("MPL-2.0", r'MPL[- ]?2'),
    ("EUPL-1.2", r'EUPL'), ("SSPL", r'SSPL'), ("Elastic", r'Elastic License'),
    ("Commons-Clause", r'Commons Clause'), ("PolyForm", r'PolyForm'),
    ("PROPRIETARY", r'proprietar|not open source|non-?commercial'),
    ("Apache-2.0", r'Apache[- ]?2'), ("BSD-3-Clause", r'BSD[- ]?3'), ("BSD-2-Clause", r'BSD[- ]?2'),
    ("ISC", r'\bISC\b'), ("Unlicense", r'\bUnlicense\b'), ("CC0-1.0", r'CC0'),
    ("CC-BY-4.0", r'CC[- ]BY'), ("Zlib", r'\bzlib\b'), ("BSL-1.0", r'Boost Software'),
    ("MIT", r'\bMIT\b')]]

def cell_families(cell):
    out = [f for f, rx in CELLFAM if rx.search(cell)]
    if "FSL-1.1" in out:  out = [x for x in out if x not in ("MIT","Apache-2.0")]
    if "BUSL-1.1" in out: out = [x for x in out if x not in ("MIT","Apache-2.0")]
    if "AGPL-3.0" in out: out = [x for x in out if x != "GPL-3.0"]
    if "LGPL-3.0" in out: out = [x for x in out if x != "GPL-3.0"]
    return out

def main(root="."):
    # 165-R9, reproduced BY THIS FILE on its first run: the repair gate rebuilds the census
    # and this one read the cached copy, so it reported the PRE-repair cell of a row that had
    # just been repaired correctly. The rule was quoted in the docstring above and not obeyed
    # in the code below. Rebuild, always.
    import subprocess
    subprocess.run([sys.executable, "-I",
                    os.path.join(root, "compose/code/p166-licence-time/census.py"), root],
                   check=True, capture_output=True)
    rr = json.load(open(os.path.join(root, "compose/code/p166-licence-time/repo_rows.json")))
    # slug -> verified file family, from the sweep (external oracle)
    oracle = {}
    for fn in os.listdir(LIC_DIR):
        if "::" not in fn: continue
        safe = fn.split("::")[0]
        slug = safe.replace("__", "/", 1).lower()
        fam, nbytes, head = title_family(os.path.join(LIC_DIR, fn))
        if fam is None: continue
        # keep the FIRST licence file by this KB's spelling order; 158-R3: a DATED second
        # file is handled by hand, never by the gate
        oracle.setdefault(slug, (fam, nbytes, fn.split("::")[1], head))

    defects = []
    for slug, locs in rr["slugs"].items():
        if slug not in oracle: continue
        ofam, nbytes, spelling, head = oracle[slug]
        for f, line in locs:
            row = next((r for r in rr["rows"] if r["file"] == f and r["line"] == line), None)
            if row is None or len(row["slugs"]) > 1: continue      # 164-R4
            # read the table HEADER above this row: a quoting table is not a claiming table
            try:
                lines = open(os.path.join(root, f), encoding="utf-8").read().split("\n")
            except OSError:
                lines = []
            # The header is the TOP of the contiguous table block, not simply the
            # furthest "|" line within a fixed look-back: the first version of this loop
            # returned another DATA row for any table more than ten rows long, which is
            # most of this KB's tables, and the guard never fired.
            k = line - 1
            while k >= 1 and lines[k - 1].strip().startswith("|"):
                k -= 1
            hdr = lines[k] if k < len(lines) else ""
            if QUOTING_HEADER.search(hdr):
                continue
            cs = [c.strip() for c in row["text"].strip().strip("|").split("|")]
            for c in cs:
                if BADGE.match(c) or not c: continue
                fams = cell_families(c)
                if not fams: continue
                # a cell that names the oracle family, or hedges, is fine
                if ofam in fams: break
                # only PERMISSIVE claims are reported: an over-claim is the costly direction
                if QUALIFIER.search(c):      # a hedged cell is not a bare claim
                    break
                if any(x in PERMISSIVE for x in fams) and ofam not in PERMISSIVE:
                    defects.append({"slug": slug, "file": f, "line": line,
                                    "claimed": fams, "oracle": ofam, "bytes": nbytes,
                                    "spelling": spelling, "cell": c[:70], "title": head[:60]})
                    break
            else:
                continue
    # one entry per (slug,file,line)
    seen = set(); uniq = []
    for d in defects:
        k = (d["slug"], d["file"], d["line"])
        if k in seen: continue
        seen.add(k); uniq.append(d)
    print(f"repos with an external oracle (licence file read): {len(oracle)}")
    print(f"OVER-CLAIMS (KB says permissive, file says otherwise): {len(uniq)}")
    by = collections.Counter(d["slug"] for d in uniq)
    for slug, n in by.most_common(40):
        d = next(x for x in uniq if x["slug"] == slug)
        print(f"  {slug:46s} KB={','.join(d['claimed']):14s} FILE={d['oracle']:11s} "
              f"{d['bytes']:>7d}B {d['spelling']:12s} rows={n}")
    json.dump(uniq, open(os.path.join(root, "compose/code/p166-licence-time/oracle_defects.json"), "w"), indent=1)
    return 1 if uniq else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
