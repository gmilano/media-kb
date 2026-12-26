#!/usr/bin/env python3
"""166 REPAIR GATE (extends the 165 gate) — the 164-R2 rule made executable.

FAILS when a REPO (not a row) has a live UNQUALIFIED PERMISSIVE licence cell in one row
while another row of this KB names a copyleft/source-available licence for the same repo.

Constraints this KB paid for, all enforced here:
  164-R4  a licence cell belongs to a REPO, not a ROW -> skip multi-repo rows
  164-R5  match the licence column as a PATTERN licen[sc]e, never from a list of 149 headers
  163-R6  resolve the COLUMN: a row may hold several licence cells
  161-R5  never take a licence claim from a whole table LINE
  163-R7  UNKNOWN / NOASSERTION is a BADGE VALUE, not an absence and not a claim
  165-R1  decide a family by the earliest TITLE, never by a mention of a sibling licence

Exit 1 on any defect. Intended as a pre-commit gate.
"""
import json, re, sys, collections, os

PERMISSIVE = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","ISC","Unlicense","CC0-1.0","Zlib","BSL-1.0"}
COPYLEFT   = {"AGPL-3.0","GPL-3.0","GPL-2.0","LGPL-3.0","LGPL-2.1","MPL-2.0","EUPL-1.2",
              "BUSL-1.1","FSL-1.1","SSPL","Elastic","Commons-Clause","PolyForm","JSON","PROPRIETARY","Sleepycat"}

FAMPAT = [("AGPL-3.0", r'AGPL[- ]?3|AGPLv3|Affero'), ("LGPL-3.0", r'LGPL[- ]?3|LGPLv3'),
          ("LGPL-2.1", r'LGPL[- ]?2'), ("GPL-3.0", r'GPL[- ]?3|GPLv3'), ("GPL-2.0", r'GPL[- ]?2|GPLv2'),
          ("MPL-2.0", r'MPL[- ]?2'), ("EUPL-1.2", r'EUPL'), ("FSL-1.1", r'FSL-1\.1|Functional Source License'), ("BUSL-1.1", r'BUSL|Business Source'),
          ("SSPL", r'SSPL'), ("Elastic", r'Elastic License'), ("Commons-Clause", r'Commons Clause'),
          ("PolyForm", r'PolyForm'), ("JSON", r'JSON License|used for Good, not Evil'),
          ("PROPRIETARY", r'[Pp]roprietary'), ("Sleepycat", r'Sleepycat'),
          ("Apache-2.0", r'Apache[- ]?2'), ("BSD-3-Clause", r'BSD[- ]?3'), ("BSD-2-Clause", r'BSD[- ]?2'),
          ("ISC", r'\bISC\b'), ("Unlicense", r'\bUnlicense\b'), ("CC0-1.0", r'CC0'),
          ("Zlib", r'\bzlib\b'), ("BSL-1.0", r'Boost Software'), ("MIT", r'\bMIT\b')]
FAMRE = [(f, re.compile(p, re.I)) for f, p in FAMPAT]

# A cell is QUALIFIED when it carries any hedge: this KB's correction rows look like
# "MIT (not MIT - commonly misreported)" and must not be read as a bare MIT claim.
QUALIFIER = re.compile(
    r'not MIT|misreport|said\s*[`"\']?MIT|was\s+MIT|published .*as|elsewhere as|'
    r'claims?\s+MIT|wrong|defect|corrected|🔴|⚠️|read 20\d\d|AND |OR |dual|per `LICENSE|'
    r'carve-out|Enterprise Edition|core is|as a whole|by default|instead of', re.I)
# 163-R7: badge values are not claims
BADGE = re.compile(r'^\s*(UNKNOWN|NOASSERTION|—|-|n/?a|\?)\s*$', re.I)
LICCOL = re.compile(r'licen[sc]e', re.I)          # 164-R5: a PATTERN, never a list

def families(cell):
    out = []
    for f, rx in FAMRE:
        if rx.search(cell): out.append(f)
    # 166: a time-converting licence is SOURCE-AVAILABLE TODAY whatever it converts to
    # later. FSL-1.1-MIT / FSL-1.1-ALv2 name their FUTURE licence in their own title, so a
    # reader that stops at the family name reads "MIT" or "Apache-2.0" off a grant that is
    # neither today. The future licence is dropped, never the present one.
    if "FSL-1.1" in out:
        out = [x for x in out if x not in ("MIT", "Apache-2.0")]
    if "BUSL-1.1" in out:
        out = [x for x in out if x not in ("MIT", "Apache-2.0")]
    if "AGPL-3.0" in out:
        out = [x for x in out if x != "GPL-3.0"]
    if "LGPL-3.0" in out:
        out = [x for x in out if x != "GPL-3.0"]
    if "LGPL-2.1" in out:
        out = [x for x in out if x != "GPL-2.0"]
    return out

SECOND_PROJECT = re.compile(
    r'(?:fed by|feeds|depends on|bundles|vendors|links|uses|built on|'
    r'\(.{0,24}(?:app|standalone|server|library|core|suite|desktop)\)|'
    r'`[a-z0-9_.-]{3,}`\s*,?\s*which)', re.I)

CARVEOUT = re.compile(
    r'except|carve-?out|\bee/|/ee\b|enterprise|non-?commercial|'
    r'\bunless\b|other than|apart from|excluding', re.I)

def cells(text):
    return [c.strip() for c in text.strip().strip("|").split("|")]

def dominant(cs):
    """The licence-DOMINANT cell (164-R4): among cells naming a family, prefer the one
    whose content is MOSTLY the licence name rather than prose that mentions one."""
    best, best_score = None, -1.0
    for c in cs:
        fams = families(c)
        if not fams: continue
        plain = re.sub(r'[*`\[\]()_]', '', c)
        names = sum(len(m) for f, rx in FAMRE for m in rx.findall(plain))
        score = names / max(len(plain), 1)
        if score > best_score: best, best_score = c, score
    # 161-R5: a licence claim never comes from a prose cell. A genuine licence cell is
    # mostly the licence NAME; catalalang/catala was accused off a sentence about tax
    # credits that merely contained "Apache-2.0".
    if best is not None and (best_score < 0.08 or len(re.sub(r'[*`\[\]()_]', '', best)) > 160):
        return None, 0.0
    return best, best_score

def main(root="."):
    # 165-R9: ALWAYS rebuild the census from the working tree. Reading the cached
    # repo_rows.json made this gate report pre-repair state after a correct repair.
    import subprocess
    subprocess.run([sys.executable, "-I",
                    os.path.join(root, "compose/code/p166-licence-time/census.py"), root],
                   check=True, stdout=subprocess.DEVNULL)
    rr = json.load(open(os.path.join(root, "compose/code/p166-licence-time/repo_rows.json")))
    byslug = collections.defaultdict(list)
    skipped_multirepo = 0
    for r in rr["rows"]:
        if len(r["slugs"]) > 1:              # 164-R4
            skipped_multirepo += 1; continue
        byslug[r["slugs"][0].lower()].append(r)

    defects = []
    for slug, rows in sorted(byslug.items()):
        perm_rows, copy_rows = [], []
        for r in rows:
            cs = cells(r["text"])
            cell, _ = dominant(cs)
            if cell is None or BADGE.match(cell): continue
            fams = set(families(cell))
            # 165-R6: a second project named in prose owns its own licence
            if SECOND_PROJECT.search(r["text"]):
                continue
            # 165-R7: the qualification may live in a DIFFERENT COLUMN than the licence
            if CARVEOUT.search(r["text"]):
                continue
            if QUALIFIER.search(cell) or QUALIFIER.search(r["text"]):
                if fams & COPYLEFT: copy_rows.append((r, cell, sorted(fams)))
                continue                     # qualified -> never a bare claim
            if fams & COPYLEFT: copy_rows.append((r, cell, sorted(fams)))
            elif fams & PERMISSIVE and len(fams) == 1: perm_rows.append((r, cell, sorted(fams)))
        if perm_rows and copy_rows:
            defects.append({"slug": slug,
                            "permissive": [{"file": r["file"], "line": r["line"], "cell": c, "fams": f} for r, c, f in perm_rows],
                            "copyleft":   [{"file": r["file"], "line": r["line"], "cell": c, "fams": f} for r, c, f in copy_rows]})

    print(f"repos examined (single-repo rows only): {len(byslug)}")
    print(f"multi-repo rows skipped per 164-R4:     {skipped_multirepo}")
    print(f"DEFECTS: {len(defects)}")
    for d in defects:
        print(f"\n  🔴 {d['slug']}")
        for p in d["permissive"]: print(f"      permissive  {p['file']}:{p['line']}  {p['fams']}  {p['cell'][:110]}")
        for c in d["copyleft"][:3]: print(f"      copyleft    {c['file']}:{c['line']}  {c['fams']}  {c['cell'][:110]}")
    json.dump(defects, open(os.path.join(root, "compose/code/p165-manifest-gate/gate_defects.json"), "w"), indent=1)
    return 1 if defects else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
