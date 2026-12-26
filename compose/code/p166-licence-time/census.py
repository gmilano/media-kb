#!/usr/bin/env python3
"""Pass 166 population census (re-measured, 158-P0). Fence-aware. Local only - no network.
Rebuilt rather than inherited, per 158-P0: a nomination's claim about what is
on disk is on this KB's unusable-token list."""
import re, json, os, sys, collections

FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+)')
root = sys.argv[1] if len(sys.argv) > 1 else "."

rows = []
total_rows = 0
for f in FILES:
    p = os.path.join(root, f)
    if not os.path.exists(p): continue
    infence = False
    for n, line in enumerate(open(p, encoding="utf-8"), 1):
        s = line.strip()
        if s.startswith("```"):
            infence = not infence; continue
        if infence: continue
        if not s.startswith("|"): continue
        if re.match(r'^\|[\s:|-]+\|$', s): continue   # separator row
        total_rows += 1
        hits = SLUG.findall(line)
        if not hits: continue
        seen = []
        for o, r in hits:
            r = r.rstrip('.')
            sl = f"{o}/{r}"
            if sl.lower() not in [x.lower() for x in seen]:
                seen.append(sl)
        rows.append({"file": f, "line": n, "slugs": seen, "text": s})

bycase = collections.defaultdict(list)
for r in rows:
    for sl in r["slugs"]:
        bycase[sl.lower()].append(r)

multi = {k: v for k, v in bycase.items() if len(v) > 1}
multirepo_rows = [r for r in rows if len(r["slugs"]) > 1]

out = {"total_table_rows": total_rows, "repo_bearing_rows": len(rows),
       "distinct_slugs": len(bycase), "multi_row_slugs": len(multi),
       "multi_repo_rows": len(multirepo_rows)}
print(json.dumps(out, indent=2))
json.dump({"rows": rows, "slugs": {k: [[x["file"], x["line"]] for x in v] for k, v in bycase.items()}},
          open(os.path.join(root, "compose/code/p166-licence-time/repo_rows.json"), "w"), indent=1)
