#!/usr/bin/env python3
"""Pass 163 - THE CONFLICTING-ROW CENSUS.

Discovered by reading the output of the licence sweep, not predicted.

Every non-trending content file in this KB APPENDS AT EOF. So when a later pass
corrects a licence, it publishes a NEW ROW and the WRONG ROW stays in the file.
`meilisearch/meilisearch` carries both `| MIT |` and `MIT core + Business Source
License 1.1 Enterprise Edition`; `inovector/mixpost` carries both `**MIT**,
1,120 B -> 1,020 B` and `**AGPL-3.0** 34,523 B ... copyleft as MIT`.

A compiler building typed entities from these tables sees BOTH and cannot tell
which is current. This census counts how many repos this KB states a PERMISSIVE
licence for in one row and a RESTRICTIVE one for in another.

Reads the LICENCE CELL ONLY, never the whole line (161-R5), skips fences and
separator rows, and honours negations (161-R5/D4b).
"""
import re, sys, json, collections

FILES = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
URL = re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?=[)\s/|#,]|$)')
PERMISSIVE = re.compile(r'(?<![A-Za-z-])(MIT|Apache|BSD|ISC|Unlicense|CC0|Zlib|WTFPL|0BSD|MIT-0|Boost|PostgreSQL)(?![A-Za-z])', re.I)
RESTRICTIVE = re.compile(r'(?<![A-Za-z-])(AGPL|GPL|LGPL|MPL|EPL|SSPL|BSL|Business Source|CDDL|OSL|EUPL|CeCILL|Commons Clause|Elastic|Proprietary|Source-available|Non-?Commercial|CC-BY-NC|CC BY-NC|Polyform|Fair Source|RSAL)(?![A-Za-z])', re.I)
UNKNOWN = re.compile(r'(NOASSERTION|^\?$|\bno licence\b|\bno license\b|\bunlicensed\b|\bunknown\b)', re.I)
NEG = re.compile(r'not\s+(AGPL|GPL|LGPL|MPL|proprietary)|non-?GPL|misreport|mislabel|rather than|commonly misreported', re.I)

claims = collections.defaultdict(list)
in_fence = False
rows = 0
for fn in FILES:
    for ln, line in enumerate(open(fn, encoding="utf-8"), 1):
        s = line.rstrip("\n")
        if s.strip().startswith("```"):
            in_fence = not in_fence; continue
        if in_fence or not s.strip().startswith("|"): continue
        cells = [c.strip() for c in s.strip().strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells if c): continue
        rows += 1
        subject = None
        for c in cells:
            m = URL.search(c)
            if m:
                rp = m.group(2)
                if rp.lower().endswith(".git"): rp = rp[:-4]
                subject = f"{m.group(1)}/{rp}"; break
        if not subject: continue
        # the LICENCE CELL: the first non-URL cell naming a licence
        for c in cells:
            if URL.search(c): continue
            if not (PERMISSIVE.search(c) or RESTRICTIVE.search(c) or UNKNOWN.search(c)): continue
            has_r = bool(RESTRICTIVE.search(c)) and not NEG.search(c)
            has_p = bool(PERMISSIVE.search(c))
            if has_r and has_p: k = "MIXED"
            elif has_r:         k = "RESTRICTIVE"
            elif has_p:         k = "PERMISSIVE"
            elif UNKNOWN.search(c): k = "UNKNOWN"
            else: k = None
            if k: claims[subject].append({"file": fn, "line": ln, "klass": k, "cell": c[:96]})
            break

conflicts = {}
for repo, cl in claims.items():
    ks = {c["klass"] for c in cl}
    if "PERMISSIVE" in ks and "RESTRICTIVE" in ks:
        conflicts[repo] = cl

print(f"  table rows scanned                        : {rows}")
print(f"  distinct repos with >=1 licence claim     : {len(claims)}")
print(f"  repos with MORE THAN ONE licence claim    : {sum(1 for v in claims.values() if len(v)>1)}")
print(f"  repos claimed BOTH permissive AND restrictive : {len(conflicts)}")
print()
for repo, cl in sorted(conflicts.items()):
    print(f"  {repo}")
    for c in sorted(cl, key=lambda z: (z['file'], z['line'])):
        print(f"      [{c['klass']:<11}] {c['file']}:{c['line']:<6} {c['cell']}")
json.dump({k: v for k, v in conflicts.items()}, open(sys.argv[1], "w"), indent=1)
