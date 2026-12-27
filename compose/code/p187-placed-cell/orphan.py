#!/usr/bin/env python3
"""pass 187 -- the orphan-row / header-as-data gate, run before commit.

`187-D6`, printed (168-R1): v1 flagged **10 EMPTY ROWS**, and all ten are the deliberately blank
HEADER of a two-column headerless table (`| | |` immediately followed by `|---|---|`), every one of
them from a prior pass. A blank row that a separator follows is a header, not an orphan. Same family
as pass 186's three false positives from not knowing code fences: **a detector that does not know the
idiom accuses the corpus.** Corrected here, and the correction is published rather than the draft.
"""
import re, sys
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEP = re.compile(r"^\|[\s:|-]+\|$")
GENERIC = {"repo", "repository", "nombre", "name", "licencia", "license", "licence", "stars",
           "last push", "region", "what it is", "descripcion", "description", "que es", "figure",
           "clause", "bar", "measured", "verdict", "branch", "bodies", "delta", "tbd", "todo", "xxx"}
rows = empty = hdr = fence = 0
for f in FILES:
    lines = open(f, encoding="utf-8").read().split("\n")
    infence = False
    for i, line in enumerate(lines):
        st = line.strip()
        if st.startswith("```"):
            infence = not infence; fence += 1; continue
        if infence or not st.startswith("|"):
            continue
        nxt = lines[i+1].strip() if i+1 < len(lines) else ""
        if SEP.match(st):
            continue                                   # the separator itself is not a row
        rows += 1
        cells = [c.strip() for c in st.strip("|").split("|")]
        if all(c in ("", "—", "-", "–") for c in cells):
            if SEP.match(nxt):
                continue                               # 187-D6: a blank HEADER of a headerless table
            empty += 1; print(f"  EMPTY DATA ROW  {f}:{i+1}")
        low = [c.lower().strip("*` ") for c in cells]
        if len(cells) >= 3 and all(any(g == c or c.startswith(g) for g in GENERIC) for c in low):
            if not SEP.match(nxt):
                hdr += 1; print(f"  HEADER-AS-DATA  {f}:{i+1}  {st[:90]}")
print(f"  table DATA rows analysed ({fence} code-fence markers excluded) : {rows:,}")
print(f"  empty data rows                         : {empty}   (must be 0)")
print(f"  header rows not followed by a separator  : {hdr}   (must be 0)")
print(f"  CONTROL, the detector can still fire     : "
      f"{'YES' if all(any(g == c for g in GENERIC) for c in ['repo', 'licence', 'stars']) else 'NO -- BROKEN'}")
sys.exit(1 if (empty or hdr) else 0)
