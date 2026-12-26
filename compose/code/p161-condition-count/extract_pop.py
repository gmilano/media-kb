#!/usr/bin/env python3
"""Pass 161 - extract the census population: rows this KB PUBLISHES as MIT.
Population = markdown table rows that contain BOTH a github.com/owner/repo URL
AND an MIT claim, in the three catalogue files. Header rows excluded by shape."""
import re, sys, json, collections

FILES = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
URL = re.compile(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+?)(?=[)\s/|#,]|$)')
# MIT claimed as a licence token, not the word inside prose like "MIT-licensed roundup"
MIT = re.compile(r'(?<![A-Za-z])MIT(?![A-Za-z])')
STARS = re.compile(r'\b([0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)\s*(?:★|stars?)?\b')

rows = collections.defaultdict(lambda: {"files": set(), "stars": None, "licence_cells": set()})
n_rows = n_hdr = n_mit = 0
in_fence = False
for fn in FILES:
    for line in open(fn, encoding="utf-8"):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s.startswith("|"):
            continue
        n_rows += 1
        cells = [c.strip() for c in s.strip("|").split("|")]
        # separator row
        if all(set(c) <= set("-: ") for c in cells if c):
            continue
        m = list(URL.finditer(s))
        if not m:
            n_hdr += 1
            continue
        if not MIT.search(s):
            continue
        n_mit += 1
        for mm in m:
            owner, repo = mm.group(1), mm.group(2)
            if repo.lower().endswith(".git"):
                repo = repo[:-4]
            key = f"{owner}/{repo}"
            rows[key]["files"].add(fn)
            # licence cell = the cell containing MIT
            for c in cells:
                if MIT.search(c):
                    rows[key]["licence_cells"].add(c[:70])
            # star guess: a cell that is purely a number
            for c in cells:
                cc = c.replace("★", "").replace(",", "").replace("*", "").strip()
                if cc.isdigit():
                    v = int(cc)
                    if rows[key]["stars"] is None or v > rows[key]["stars"]:
                        rows[key]["stars"] = v

out = {k: {"files": sorted(v["files"]), "stars": v["stars"],
           "licence_cells": sorted(v["licence_cells"])[:3]} for k, v in rows.items()}
json.dump(out, open(sys.argv[1], "w"), indent=1, sort_keys=True)
print(f"table rows scanned      : {n_rows}")
print(f"rows w/o any repo URL   : {n_hdr}  (headers + prose rows)")
print(f"rows claiming MIT + URL : {n_mit}")
print(f"DISTINCT repos as MIT   : {len(out)}")
print(f"with a star figure      : {sum(1 for v in out.values() if v['stars'] is not None)}")
