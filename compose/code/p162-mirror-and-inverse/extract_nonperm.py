#!/usr/bin/env python3
"""Pass 162 - INVERSE population extraction (nomination 2).

Pass 161 censused the rows this KB publishes as MIT (n=1,374) and found 0.80 %
defective. This extracts the OTHER direction: the rows this KB publishes as
NON-permissive (GPL/AGPL/LGPL/MPL/EPL/SSPL/BSL/proprietary/source-available) or
as NOASSERTION / unknown. A wrong restrictive label costs a studio a usable
starting point and nobody ever complains.

Inherits every defect fix from p161/extract_pop2.py:
  D4 - the licence claim is read from the LICENCE CELL ONLY, never the whole line
  D4b - negations honoured
  fences skipped, separator rows skipped
and adds:
  D-new - a cell naming BOTH a permissive and a restrictive licence is recorded
          as MIXED and excluded from the restrictive population, because
          "GPL-2.0 (core) / MIT (SDK)" is not a restrictive claim about the repo.
"""
import re, sys, json, collections

FILES = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
URL = re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?=[)\s/|#,]|$)')
PERMISSIVE = re.compile(r'(?<![A-Za-z-])(MIT|Apache|BSD|ISC|Unlicense|CC0|Zlib|WTFPL|0BSD|MIT-0|Boost|PostgreSQL)(?![A-Za-z])', re.I)
RESTRICTIVE = re.compile(r'(?<![A-Za-z-])(AGPL|GPL|LGPL|MPL|EPL|SSPL|BSL|Business Source|CDDL|OSL|EUPL|CeCILL|Commons Clause|Elastic|Proprietary|Source-available|Non-?Commercial|CC-BY-NC|CC BY-NC|Polyform|Fair Source|RSAL)(?![A-Za-z])', re.I)
UNKNOWN = re.compile(r'(NOASSERTION|^\?$|\bno licence\b|\bno license\b|\bunlicensed\b|\bunknown\b|sin licencia)', re.I)
NEG = re.compile(r'not\s+(AGPL|GPL|LGPL|MPL|proprietary)|non-?GPL|misreport|mislabel|rather than', re.I)

rows = collections.defaultdict(lambda: {"files": set(), "stars": None, "cell": None, "klass": None})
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
        subject = None
        for c in cells:
            m = URL.search(c)
            if m:
                rp = m.group(2)
                if rp.lower().endswith(".git"): rp = rp[:-4]
                subject = f"{m.group(1)}/{rp}"; break
        if not subject: stats["no_subject"] += 1; continue
        lic_cell = None
        for c in cells:
            if URL.search(c): continue
            if PERMISSIVE.search(c) or RESTRICTIVE.search(c) or UNKNOWN.search(c):
                lic_cell = c; break
        if lic_cell is None: stats["no_licence_cell"] += 1; continue
        has_r = bool(RESTRICTIVE.search(lic_cell)) and not NEG.search(lic_cell)
        has_p = bool(PERMISSIVE.search(lic_cell))
        has_u = bool(UNKNOWN.search(lic_cell))
        if has_r and has_p:
            stats["MIXED_excluded"] += 1; continue
        if has_r:   klass = "RESTRICTIVE"
        elif has_u: klass = "UNKNOWN"
        elif has_p: stats["permissive_skipped"] += 1; continue
        else:       stats["unclassified"] += 1; continue
        stats[klass] += 1
        e = rows[subject]
        e["files"].add(fn); e["cell"] = lic_cell[:110]; e["klass"] = klass
        for c in cells:
            cc = c.replace("★","").replace(",","").replace("*","").strip()
            if cc.isdigit():
                v = int(cc)
                if e["stars"] is None or v > e["stars"]: e["stars"] = v

out = {k: {"files": sorted(v["files"]), "stars": v["stars"], "cell": v["cell"],
           "klass": v["klass"]} for k, v in rows.items()}
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True)
for k, v in stats.most_common(): print(f"  {k:22s} {v}")
nr = sum(1 for v in out.values() if v["klass"] == "RESTRICTIVE")
nu = sum(1 for v in out.values() if v["klass"] == "UNKNOWN")
print(f"\nDISTINCT repos published NON-PERMISSIVE : {len(out)}")
print(f"  RESTRICTIVE (GPL/AGPL/MPL/BSL/...)    : {nr}")
print(f"  UNKNOWN (NOASSERTION / ? / none)      : {nu}")
