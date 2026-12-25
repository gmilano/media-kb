#!/usr/bin/env python3
"""p150 — orphan/filler-row check.

The fleet rule: NEVER leave a header or example row as data. A row reading
`| Nombre | Repo | Licencia |` has been compiled into a KB entity literally named "nombre".
Pass 149's detector produced 3 FALSE POSITIVES by not knowing fenced code blocks, so this one
skips fences explicitly and is run over the files this pass touched.
"""
import re
import sys

PLACEHOLDERS = {
    "nombre", "name", "repo", "licencia", "license", "licence", "descripcion", "description",
    "url", "stars", "xxx", "todo", "tbd", "ejemplo", "example", "foo", "bar", "lorem",
    "agente", "agent", "...", "-", "n/a",
}

def rows(path):
    out, in_fence = [], False
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s.startswith("|"):
            continue
        cells = [c.strip().strip("*`").lower() for c in s.strip("|").split("|")]
        # A separator row (|---|---|) is structure, not data.
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        out.append((i, cells, s))
    return out

bad = 0
total = 0
for path in sys.argv[1:]:
    for ln, cells, raw in rows(path):
        total += 1
        meaningful = [c for c in cells if c]
        if not meaningful:
            continue
        # Orphan = EVERY cell is a placeholder token. A header whose row is followed by a
        # separator is legitimate; one that stands alone as data is not.
        if all(c in PLACEHOLDERS for c in meaningful):
            print(f"ORPHAN  {path}:{ln}  {raw[:90]}")
            bad += 1
print(f"\nrows analysed={total}  orphaned={bad}")
sys.exit(1 if bad else 0)
