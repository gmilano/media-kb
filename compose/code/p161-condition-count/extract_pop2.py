#!/usr/bin/env python3
"""Pass 161 - population extraction, v2.
v1 DEFECT (D4), found by reading its own output against the KB text:
  v1 matched MIT anywhere in the LINE and attributed it to every repo URL in that line.
  It therefore scored `vercel/satori` -- whose cell reads "**MPL-2.0** (**not MIT** --
  commonly misreported)" -- as a KB mislabel. The KB had it RIGHT and the instrument
  called it wrong. Same bug put AGPL/GPL rows in the MIT population.
v2: the licence claim is read from the LICENCE CELL ONLY (the cell holding a licence
  token), negations are honoured, and dual licences are recorded as dual."""
import re, sys, json, collections

FILES = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
URL = re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?=[)\s/|#,]|$)')
MIT = re.compile(r'(?<![A-Za-z-])MIT(?![A-Za-z])')
OTHER_LIC = re.compile(r'\b(AGPL|GPL|LGPL|Apache|BSD|MPL|ISC|CC0|CC-BY|EPL|Unlicense|'
                       r'Zlib|BSL|Proprietary|NOASSERTION|SSPL|Elastic|Non-?Commercial)', re.I)
NEG = re.compile(r'not\s+MIT|non-?MIT|≠\s*MIT|instead of MIT|misreport|mislabel|rather than MIT', re.I)
DUAL = re.compile(r'MIT\s*(?:\*\*)?\s*(?:or|/|\+|OR)\s*(?:\*\*)?\s*(?:Apache|BSD|CC)', re.I)

rows = collections.defaultdict(lambda: {"files": set(), "stars": None, "cell": None,
                                        "dual": False})
stats = collections.Counter()
in_fence = False
for fn in FILES:
    for line in open(fn, encoding="utf-8"):
        s = line.rstrip("\n")
        if s.strip().startswith("```"):
            in_fence = not in_fence; continue
        if in_fence or not s.strip().startswith("|"): continue
        cells = [c.strip() for c in s.strip().strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells if c): continue
        stats["rows"] += 1
        # the repo this row is ABOUT = first URL in the FIRST cell that has one
        subject = None
        for c in cells:
            m = URL.search(c)
            if m:
                rp = m.group(2)
                if rp.lower().endswith(".git"): rp = rp[:-4]
                subject = f"{m.group(1)}/{rp}"; break
        if not subject: stats["no_subject"] += 1; continue
        # the LICENCE CELL = a cell naming a licence, excluding the subject cell
        lic_cell = None
        for c in cells:
            if URL.search(c): continue
            if MIT.search(c) or OTHER_LIC.search(c):
                lic_cell = c; break
        if lic_cell is None: stats["no_licence_cell"] += 1; continue
        if not MIT.search(lic_cell): stats["licence_not_mit"] += 1; continue
        if NEG.search(lic_cell):     stats["mit_negated"] += 1; continue
        stats["published_MIT"] += 1
        e = rows[subject]
        e["files"].add(fn); e["cell"] = lic_cell[:100]
        if DUAL.search(lic_cell) or re.search(r'dual', lic_cell, re.I): e["dual"] = True
        for c in cells:
            cc = c.replace("★", "").replace(",", "").replace("*", "").strip()
            if cc.isdigit():
                v = int(cc)
                if e["stars"] is None or v > e["stars"]: e["stars"] = v

out = {k: {"files": sorted(v["files"]), "stars": v["stars"], "cell": v["cell"],
           "dual": v["dual"]} for k, v in rows.items()}
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True)
for k, v in stats.most_common(): print(f"  {k:20s} {v}")
print(f"\nDISTINCT repos PUBLISHED AS MIT (v2) : {len(out)}")
print(f"  of which flagged dual-licensed      : {sum(1 for v in out.values() if v['dual'])}")
