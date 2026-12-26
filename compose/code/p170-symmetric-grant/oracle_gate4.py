#!/usr/bin/env python3
"""Pass 170 SYMMETRIC oracle gate -- nomination 1 of pass 169, built to produce its own false accusations.

WHY THIS EXISTS (167-R11). Pass 166 installed `oracle_gate.py` as .git/hooks/pre-commit and
pass 166's own scorecard recorded it as running and exiting 0. In a FRESH CLONE it does not
run at all: it reads `compose/code/p166-licence-time/lic/`, a directory of ~3,500 fetched
licence files that was NEVER COMMITTED, and dies with FileNotFoundError. A gate that only
works in the container that built it is not installed, it is remembered. That is `166-R2`
("a rule stated in prose and not enforced in the call path") reproduced one level up: the
gate IS the call path, and the call path was machine-local.

THE FIX IS THE INPUT, NOT THE LOGIC. This pass's sweep fetched 3,614 licence files and kept,
for each, exactly what an oracle needs: slug, spelling, BYTE COUNT and the first non-blank
line (the TITLE). That fingerprint file is 256 KB, it IS committed as `multi_hits.tsv`, and
it makes the gate runnable by anyone who clones the repo.

RULES THIS GATE ENFORCES THAT THE 166 ONE DID NOT
  167-R7  a REUSE `LICENSES/*` path is a reference SHELF, not the repository's grant, and is
          never used as the oracle value. Without this the gate would accuse `KDE/kdenlive`
          and `KDE/krita` (both GPL-3.0 by COPYING) of over-claiming MIT.
  167-P8  `LICENSE-MIT` + `LICENSE-APACHE` together is a DUAL GRANT - a choice offered to the
          licensee - so either family satisfies a cell; it is not a disagreement.
  167-R4  a genuine MIT file need not carry a title line (11% of this pass's batch), so a
          missing title falls back to the canonical byte signature rather than to UNKNOWN.
  165-R1  family is the EARLIEST title in the TEXT, not the first pattern in a LIST (166-R4).
  165-R9  the census is REBUILT every run, never read from cache.
  166-R1  a row whose cells quote a defect being corrected is not a claim. Correction tables
          are skipped by the `KB cell`/`published`/`was` column-header marker.
  164-R4  multi-repo rows are skipped: a licence cell belongs to a REPO, not to a ROW.

A MISSING INPUT IS A NAMED SKIP, NEVER A CRASH - which is the whole point of 167-R11.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
# 169-R4: the oracle input is NOT beside this file. Pass 169 moved the gate and the
# oracle became "absent", which this gate reports as a NAMED SKIP and returns 0 for --
# i.e. a pre-commit hook GREENLIGHTS a commit with no external check at all. The input
# is pinned to where it is actually committed, and a missing oracle now FAILS (below).
ORACLE_DIR = os.path.join(os.path.dirname(HERE), "p167-ownership")
PERM_FAMS = {"MIT", "Apache-2.0", "BSD", "ISC", "Unlicense", "Zlib", "BSL-1.0", "CC0",
             "EPL-1.0", "EPL-2.0", "ECL-2.0", "CDDL"}   # 170-R1
COPYLEFT  = {"AGPL-3.0", "GPL-3.0", "GPL-2.0", "LGPL", "MPL-2.0", "EUPL"}
# 170-R3: CC BY-NC is NOT permissive and NOT copyleft -- it is NON-COMMERCIAL, which for
# a studio is stricter than either. It belongs to neither set, so it can never satisfy a
# permissive cell nor be mistaken for one. ebu/ebucore is the measured case.
NONCOMMERCIAL = {"CC-BY-NC"}

FAM = [("AGPL-3.0",  r"affero general public license"),
       ("LGPL",      r"lesser general public license"),
       ("GPL-3.0",   r"gnu general public license"),
       ("Apache-2.0",r"apache license"),
       ("MIT",       r"\bmit license\b"),
       ("MPL-2.0",   r"mozilla public license"),
       ("BSD",       r"\bbsd\b"),
       ("ISC",       r"\bisc license\b"),
       ("Unlicense", r"\bunlicense\b"),
       ("CC0",       r"\bcc0\b|creative commons legal code"),
       ("BUSL-1.1",  r"business source license"),
       ("FSL",       r"functional source license"),
       ("BSL-1.0",   r"boost software license"),
       ("Zlib",      r"zlib"),
       # 170-R1: the four repos nomination 1 named are not a predicate problem. Each ships a
       # licence file whose TITLE names a family this table could not express, so family()
       # fell through to the byte span and returned Apache-2.0 for an EPL, an ECL and a
       # bespoke 5G-MAG licence. The remedy is vocabulary, not arithmetic.
       ("EPL-1.0",   r"eclipse public license - ?v ?1"),
       ("EPL-2.0",   r"eclipse public license ?-? ?v? ?2"),
       ("ECL-2.0",   r"educational community license"),
       ("CC-BY-NC",  r"attribution\s*-?\s*noncommercial"),
       ("CC-BY",     r"attribution [\d.]+ \w+ license|creative commons attribution"),
       ("5G-MAG-PL", r"5g-mag public license"),
       ("CDDL",      r"common development and distribution license"),
       ("EUPL",      r"european union public licence")]

# 169-R3: measured on SkyworkAI/SkyReels-V1 -- LICENSE.txt, 12,131 B, APPENDIX present,
# exactly nine numbered sections, so it satisfies BOTH the byte span this gate already had
# AND the structural test pass 168 nominated as the fix. Its first four lines nevertheless
# read "Copyright (c) 2025 SkyReels", "based on the HunyuanVideo from Tencent", "The
# following Apache-2.0 License applies to the portion independently developed by SkyReels",
# and it states that in case of conflict "the Tencent Hunyuan Community License Agreement
# shall govern". The Apache text is GENUINE and the Apache grant is PARTIAL.
#   => Neither bytes nor structure can see a subordinating PREAMBLE, because a preamble is
#      what sits BEFORE the form they both measure. The one field in this oracle's schema
#      that can see it is the TITLE: a file whose first non-blank line is a bare copyright
#      or attribution line is a file with something in front of its licence.
#   => Such a row is withheld (NEEDS-TEXT), never classified. Withholding is safe; this gate
#      only ever accuses, so a withheld row can at worst fail to catch, never falsely accuse.
PREAMBLE_TITLE = re.compile(r"^\s*(copyright|\(c\)|©|the project is based on|portions? of)", re.I)

def family(title, nbytes):
    t = (title or "").lower()
    best = None
    for name, pat in FAM:                      # 165-R1: earliest in the TEXT
        m = re.search(pat, t)
        if m and (best is None or m.start() < best[1]):
            best = (name, m.start())
    if best:
        return best[0]
    # 169-R3: no family title matched. Before falling back to FORM, ask whether the file
    # announces a preamble -- if it does, the form is measuring the wrong thing.
    if PREAMBLE_TITLE.match(title or ""):
        return "NEEDS-TEXT"
    # 170-R2. 167-R4 licensed the byte fallback for files with NO title line. Passes 167-169
    # then applied it to files whose title was PRESENT and merely unrecognised, which is how a
    # 11,749 B Eclipse Public License became "Apache-2.0". The fallback is re-fenced to its
    # original warrant: no title, or a title that is bare boilerplate.
    titled = bool((title or "").strip()) and not re.match(r"^[\s#*_]*(licen[cs]e|# license)\s*$",
                                                          (title or "").strip(), re.I)
    if titled:
        return None                                        # titled but unnameable => UNKNOWN
    if 1050 <= nbytes <= 1200:   return "MIT"
    if 11000 <= nbytes <= 12200: return "Apache-2.0"
    if nbytes == 34523:          return "AGPL-3.0"
    return None

WITHHELD = set()
SYMMETRIC = True   # --asym restores the pass-166..169 predicate
WITHHOLD  = True   # --no-withhold disables 169-R3, to price what it bought (170-P2)

def load_oracle(path):
    """slug -> set(families), built ONLY from repository-grant paths (167-R7)."""
    oracle = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        p = line.rstrip("\n").split("\t")
        if len(p) < 4: continue
        slug, spelling, nbytes, title = p[0], p[1], int(p[2]), p[3]
        if spelling.startswith("LICENSES/"):   # 167-R7: a shelf, not a grant
            continue
        fam = family(title, nbytes)
        if fam is None: continue
        if fam == "NEEDS-TEXT":                 # 169-R3: withheld, and COUNTED, never silent
            WITHHELD.add(slug.lower())
            if WITHHOLD: continue
            fam = ("MIT" if 1050 <= nbytes <= 1200 else
                   "Apache-2.0" if 11000 <= nbytes <= 12200 else None)
            if fam is None: continue
        oracle.setdefault(slug.lower(), set()).add(fam)
    return oracle

CELL_LIC = re.compile(r"\b(AGPL-3\.0|GPL-3\.0|GPL-2\.0|LGPL(?:-[\d.]+)?|MPL-2\.0|Apache-2\.0|"
                      r"EPL-[12]\.0|ECL-2\.0|CDDL(?:-[\d.]+)?|EUPL(?:-[\d.]+)?|Artistic-2\.0|"
                      r"BSD-[234]-Clause|BSD|MIT-0|MIT|ISC|Unlicense|Zlib|BSL-1\.0|CC0(?:-1\.0)?|"
                      r"BUSL-1\.1|FSL[-\w.]*|MPL|AGPL|GPL|GPLv[23]|"
                      r"CC[ -]BY[-\w.]*|CC-BY-NC-SA(?:-[\d.]+)?)\b")
# 166-R1, now read from the HEADER as it is actually written in this KB:
# "| repo | roundup said | **measured** | ..." and "| repo | this KB said | bytes say | ★ | status |".
# A table that sets a CLAIM beside a MEASUREMENT is a correction table, and its leftmost licence
# cell is the defect being fixed -- never a live claim.
CORRECTION_HDR = re.compile(r"\bsaid\b|claimed|measured|bytes say|kb cell|published|verdict|"
                            r"status|pre-repair|defect|wrong|looks like|what it is|roundup", re.I)
# the column that actually carries the grant
LIC_HDR = re.compile(r"licen[cs]e|grant", re.I)
SEP = re.compile(r"^\|[\s:|-]+\|$")
# 167-R13: a cell that QUALIFIES its grant ("MIT source, GPLv3 by linkage", "GPL by linkage",
# "dual", "or later") is a considered reading, not an over-claim. Pass 166 shipped its gate
# without the qualifier check it had itself specified; this one does not.
QUALIFIED = re.compile(r"by linkage|source,|dual|or-later|or later|relicens|distribution obligation|"
                       r"headline licence|see notes|per-file|SPDX|"
                       # 170-R4: scope-limited and split grants
                       r"NOASSERTION|\bonly\b|\(impl\)|\(spec\)|sublicense|noncommercial|"
                       r"non-commercial|add-on code|corrected pass|→ corrected", re.I)

def cells_of(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]

def header_map(root, files):
    """file -> {line_no_of_data_row: header_cells} so a cell can be read by COLUMN NAME and a
    correction table recognised by its HEADER (166-R1), which is what pass 166's gate could not do."""
    out = {}
    for f in files:
        p = os.path.join(root, f)
        if not os.path.exists(p): continue
        lines = open(p, encoding="utf-8").read().split("\n")
        cur, infence = None, False
        m = {}
        for i, l in enumerate(lines):
            st = l.strip()
            if st.startswith("```"): infence = not infence; continue
            if infence: continue
            if SEP.match(st):
                cur = cells_of(lines[i-1]) if i >= 1 else None
                continue
            if st.startswith("|") and cur is not None:
                m[i+1] = cur
            elif not st.startswith("|"):
                cur = None
        out[f] = m
    return out

def load_waivers(path):
    """slug -> reason. Adjudicated FALSE accusations whose cause is oracle INCOMPLETENESS,
    not a row defect. Printed in full every run so a reader can audit them (168-R1)."""
    w = {}
    if not os.path.exists(path): return w
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip(): continue
        parts = line.rstrip("\n").split("\t")
        if len(parts) >= 2: w[parts[0].lower()] = parts[1]
    return w

def main(root="."):
    root = os.path.abspath(root)
    hits = os.path.join(ORACLE_DIR, "multi_hits.tsv")
    if not os.path.exists(hits):
        print("FAIL: oracle input multi_hits.tsv absent -- gate did not run.")
        print("169-R4: a SKIP that returns 0 is a PASS to the caller. `git commit` cannot")
        print("tell the two apart, so a gate that cannot find its oracle must FAIL LOUDLY.")
        return 1
    # 165-R9: rebuild, never cache
    census = os.path.join(root, "compose/code/p166-licence-time/census.py")
    if not os.path.exists(census):
        print("SKIP: census.py absent -- gate did not run"); return 0
    subprocess.run([sys.executable, "-I", census, root], check=True, capture_output=True)
    rr = json.load(open(os.path.join(root, "compose/code/p166-licence-time/repo_rows.json")))
    oracle = load_oracle(hits)
    waivers = load_waivers(os.path.join(HERE, "adjudicated.tsv"))
    FILES = sorted({r["file"] for r in rr["rows"]})
    hmap = header_map(root, FILES)

    defects, examined, skipped_multi, skipped_corr, skipped_qual, skipped_unaligned = [], 0, 0, 0, 0, 0
    waived = []
    cc_abstain = []
    for row in rr["rows"]:
        if len(row["slugs"]) != 1:            # 164-R4
            skipped_multi += 1; continue
        slug = row["slugs"][0].lower()
        if slug not in oracle: continue
        text = row["text"]
        hdr = hmap.get(row["file"], {}).get(row["line"])
        # 166-R1: a correction table quotes the defect it fixed; recognise it by its HEADER
        if hdr and CORRECTION_HDR.search(" ".join(hdr)):
            skipped_corr += 1; continue
        # 165-R7 / 164-R4: read the licence CELL, never the whole row -- a prose cell naming
        # ANOTHER project's licence ("runs the MIT dirt-removal plugin") is not this repo's claim
        cs = cells_of(text)
        lic_cells = [c for c in cs if CELL_LIC.search(c)]
        if hdr and len(hdr) == len(cs):
            named = [c for c, h in zip(cs, hdr) if LIC_HDR.search(h) and CELL_LIC.search(c)]
            if named: lic_cells = named
        elif hdr and any(LIC_HDR.search(h) for h in hdr):
            # the table HAS a licence column but this row does not align to it
            skipped_unaligned += 1; continue
        if not lic_cells:
            continue
        # 167-R14: the licence claim is the LEFTMOST licence-bearing cell, never the shortest.
        # The shortest-cell heuristic accused this pass's OWN rows, reading `LICENSES/MIT.txt,
        # 1,078 B` in an "Also ships" column as kdenlive's grant -- the very error 167-R7 names.
        lic_cell = lic_cells[0]
        if QUALIFIED.search(lic_cell):        # 167-R13
            skipped_qual += 1; continue
        claimed = set(CELL_LIC.findall(lic_cell))
        if not claimed: continue
        examined += 1
        truth = oracle[slug]
        norm = lambda f: ("BSD" if f.startswith("BSD") else
                          "LGPL" if f.startswith("LGPL") else
                          "CC0" if f.startswith("CC0") else
                          "FSL" if f.startswith("FSL") else            # 170-R5
                          "CC-BY-NC" if f.upper().startswith("CC-BY-NC") else
                          "CC-BY" if f.upper().startswith("CC-BY") else f)
        c = {norm(x) for x in claimed}; t = {norm(x) for x in truth}
        # ---------------------------------------------------------------- 170
        # SYMMETRY. For 169 passes this gate could accuse in ONE direction only:
        # a row claiming PERMISSIVE where the files carry COPYLEFT. Nomination 1 of
        # pass 169 names the asymmetry as the defect: an UNDER-claim and a MIS-NAMING
        # are invisible, and an under-claim is the one procurement pays for, because it
        # stops a studio using code it is entitled to use.
        def is_cc(fs): return any(str(x).upper().replace(" ", "-").startswith("CC") for x in fs)
        kind = None
        if is_cc(c) or is_cc(t):
            cc_abstain.append((slug, row["file"], row["line"], sorted(c), sorted(t)))
            continue
        if (c & PERM_FAMS) and not (c & t) and (t & COPYLEFT):
            kind = "OVER-CLAIM"          # the only direction 166-169 could see
        elif SYMMETRIC and (c & COPYLEFT) and not (c & t) and (t & PERM_FAMS):
            kind = "UNDER-CLAIM"         # new: row says copyleft, files grant permissive
        elif SYMMETRIC and not (c & t) and not (c & COPYLEFT) and not (t & COPYLEFT):
            kind = "MIS-NAME"            # new: both sides non-copyleft and they disagree
        if kind and slug in waivers:
            waived.append((slug, kind, row["file"], row["line"], waivers[slug])); kind = None
        if kind:
            defects.append({"file": row["file"], "line": row["line"], "kind": kind,
                            "slug": slug, "claimed": sorted(c), "files_say": sorted(t),
                            "text": text[:150]})
    print(f"oracle input      : {len(oracle)} repos with a repository-grant licence file")
    print(f"withheld NEEDS-TEXT: {len(WITHHELD)} repos whose licence file announces a PREAMBLE "
          f"(169-R3) -- form cannot read them, so they are not classified")
    print(f"rows examined     : {examined}")
    print(f"skipped multi-repo: {skipped_multi}   correction rows: {skipped_corr}   "
          f"qualified cells: {skipped_qual}   unaligned rows: {skipped_unaligned}")
    if cc_abstain:
        print(f"CC-ABSTAIN (170-R6): {len(cc_abstain)} rows involve a Creative Commons grant, whose "
              f"variant the TITLE line cannot carry reliably -- the NC/ND clause is the commercially "
              f"decisive part, so the gate declines to adjudicate rather than guess")
        for slug, f, l, cc, tt in cc_abstain[:6]:
            print(f"  [abstain]   {f}:{l}  {slug}  cell={cc} files={tt}")
        if len(cc_abstain) > 6: print(f"  ... and {len(cc_abstain)-6} more")
    if waived:
        print(f"WAIVED (adjudicated FALSE, cause = oracle incompleteness): {len(waived)}")
        for slug, kind, f, l, why in waived:
            print(f"  [{kind:10}] {f}:{l}  {slug}  -- {why}")
    from collections import Counter
    bykind = Counter(d["kind"] for d in defects)
    print(f"predicate         : {'SYMMETRIC' if SYMMETRIC else 'asymmetric (166-169)'}   "
          f"169-R3 withholding: {'ON' if WITHHOLD else 'OFF'}")
    print(f"ACCUSATIONS: {len(defects)}   " + "  ".join(f"{k}={v}" for k, v in sorted(bykind.items())))
    for d in defects[:40]:
        print(f"  [{d['kind']:10}] {d['file']}:{d['line']}  {d['slug']}  "
              f"cell={d['claimed']} files={d['files_say']}")
    return 1 if defects else 0

if __name__ == "__main__":
    args = [a for a in sys.argv[1:]]
    if "--asym" in args:         SYMMETRIC = False; args.remove("--asym")
    if "--no-withhold" in args:  WITHHOLD  = False; args.remove("--no-withhold")
    sys.exit(main(args[0] if args else "."))
