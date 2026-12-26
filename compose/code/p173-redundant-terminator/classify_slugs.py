#!/usr/bin/env python3
"""pass 173 — 173-D1/173-D2: a slug extractor that reads the KB's own PRINTED NEGATIVE CONTROLS
and its documentation PLACEHOLDERS as catalogue rows.

The branch census swept every `github.com/<a>/<b>` in eight files. 31 did not resolve. Re-probed
serially (a -P6 timeout is not a dead repository) all 31 stayed dead — but they are not all rot:
this KB PRINTS invented slugs on purpose (168-R1: a control is printed, never asserted) and prints
`repos/{owner}/{repo}` inside `gh api` command examples. Both land in a naive sweep.

Classification is by CONTEXT, not by name: a slug is a CATALOGUE ROW only if it appears in a
markdown table row (`| ... |`) that is not itself a control line.
"""
import re, sys, os, json
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)')
PLACEHOLDER = re.compile(r'^(OWNER|owner|repos|search|USER|user)$')
CONTROL_HINT = re.compile(r'INVENTED|DOES-NOT-EXIST|negative-control|invented-|must-miss|not-a-real',
                          re.I)
root = sys.argv[1] if len(sys.argv) > 1 else "."
rows, prose, controls, placeholders = {}, {}, {}, {}
for p in FILES:
    for ln, line in enumerate(open(os.path.join(root, p), encoding="utf-8"), 1):
        s = line.strip()
        in_row = s.startswith("|") and not re.fullmatch(r'\|[-:\s|]+\|', s)
        for a, b in SLUG.findall(line):
            slug = f"{a}/{b}".rstrip('.,);:')
            if PLACEHOLDER.match(a) or PLACEHOLDER.match(b) or '{' in slug:
                placeholders.setdefault(slug, []).append(f"{p}:{ln}")
            elif CONTROL_HINT.search(slug):   # 173-D3: keyed to the SLUG, never to the LINE --
                # a row whose PROSE says "invented" or "must-miss" is a row ABOUT a control, and
                # keying on the line reclassified three real catalogued repositories as controls
                # (ColinGPT9/clips-studio among them). Same family as 170-R3 and 171-D2.
                controls.setdefault(slug, []).append(f"{p}:{ln}")
            elif in_row:
                rows.setdefault(slug, []).append(f"{p}:{ln}")
            else:
                prose.setdefault(slug, []).append(f"{p}:{ln}")
print(f"distinct slugs in TABLE ROWS      : {len(rows)}")
print(f"distinct slugs in PROSE only      : {len(set(prose) - set(rows))}")
print(f"distinct PRINTED NEGATIVE CONTROLS: {len(controls)}  <- 173-D1, not rot")
print(f"distinct DOC PLACEHOLDERS         : {len(placeholders)}  <- 173-D2, not rot")
json.dump({"rows": sorted(rows), "prose_only": sorted(set(prose) - set(rows)),
           "controls": sorted(controls), "placeholders": sorted(placeholders)},
          open(os.path.join(root, "compose/code/p173-redundant-terminator/slug_classes.json"), "w"),
          indent=1)
