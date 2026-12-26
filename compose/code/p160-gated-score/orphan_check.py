#!/usr/bin/env python3
"""p160 — orphan/placeholder row detector, fence-aware AND header-aware.

Two generations of this detector have now been wrong in the same direction:
  * pass 159's matched the `|` of ASCII diagrams inside code fences (3 false positives);
  * this pass's FIRST version matched legitimate table HEADERS -- `| Nombre | Licencia |
    Descripción | Stars |` in the 2026-07-02 history blocks -- which are immediately
    followed by a separator row and nine real data rows. Flagging those would have argued
    for deleting a valid header out of an append-only file.

A row followed by a separator row is a HEADER, by definition of the format. The defect the
brief is about is a header or example row shipped *as data*: no separator beneath it, or
placeholder cells in the body of a real table. This version tests for exactly that.
"""
import re, sys, glob

SEP = re.compile(r'^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?$')
BAD_CELL = re.compile(r'^(nombre|repo|repositorio|licencia|license|agente|agent|name|url|'
                      r'descripcion|descripción|description|por completar|to be filled|tbd|'
                      r'pendiente|placeholder|xxx|lorem ipsum)$', re.I)


def rows_of(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    fence = False
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith('```'):
            fence = not fence
            continue
        if fence or not s.startswith('|'):
            continue
        if SEP.match(s):
            continue
        nxt = next((l.strip() for l in lines[i + 1:i + 2] if True), '')
        is_header = bool(SEP.match(nxt))
        yield i + 1, s, is_header


total = orphans = headers = 0
for p in sorted(glob.glob('*/*.md')) + sorted(glob.glob('*.md')):
    for n, s, is_header in rows_of(p):
        total += 1
        if is_header:
            headers += 1
            continue                      # a header is not data
        cells = [c.strip() for c in s.strip('|').split('|')]
        nonempty = [c for c in cells if c]
        if not nonempty:
            continue
        if all(re.fullmatch(r'[—\-–\s]*', c) for c in nonempty):
            print(f"  ORPHAN(em-dash)  {p}:{n}: {s[:110]}"); orphans += 1
        elif sum(1 for c in nonempty if BAD_CELL.fullmatch(c)) >= max(2, len(nonempty) - 1):
            print(f"  ORPHAN(template) {p}:{n}: {s[:110]}"); orphans += 1

print(f"\nrows analysed: {total}   of which legitimate headers: {headers}   "
      f"orphan/placeholder rows: {orphans}")
sys.exit(1 if orphans else 0)
