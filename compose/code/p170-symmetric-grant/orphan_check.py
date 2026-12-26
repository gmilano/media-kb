#!/usr/bin/env python3
"""Orphan / placeholder row detector. Fence-aware: pass 167's version matched the `|` of an
ASCII diagram inside a code fence and produced 3 false positives. A row is a PLACEHOLDER if
its cells are template words (Nombre/Repo/Licencia/TBD/...) and it is NOT the header of its
own table, i.e. it sits BELOW a `|---|` separator."""
import os, re, sys
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
PLACEHOLDER = re.compile(r"^(nombre|name|repo|repositorio|licencia|license|licence|descripcion|"
                         r"descripción|description|tbd|todo|xxx|placeholder|ejemplo|example|"
                         r"\.\.\.|-|n/?a|foo|bar|agente|agent)$", re.I)
SEP = re.compile(r"^\|[\s:|-]+\|$")
rows = orphan = placeholder = 0
for f in FILES:
    p = os.path.join(sys.argv[1] if len(sys.argv)>1 else ".", f)
    if not os.path.exists(p): continue
    infence = False; after_sep = False
    for i, line in enumerate(open(p, encoding="utf-8"), 1):
        st = line.strip()
        if st.startswith("```"): infence = not infence; after_sep = False; continue
        if infence: continue
        if SEP.match(st): after_sep = True; continue
        if not st.startswith("|"): after_sep = False; continue
        rows += 1
        cells = [c.strip().strip("*`_ ") for c in st.strip("|").split("|")]
        cells = [c for c in cells if c]
        if not cells:
            orphan += 1; print(f"  ORPHAN(empty) {f}:{i}"); continue
        if after_sep and len(cells) >= 2 and all(PLACEHOLDER.match(c) for c in cells):
            placeholder += 1; print(f"  PLACEHOLDER {f}:{i}  {st[:110]}")
print(f"rows analysed: {rows}   orphan: {orphan}   placeholder: {placeholder}")
sys.exit(1 if (orphan or placeholder) else 0)
