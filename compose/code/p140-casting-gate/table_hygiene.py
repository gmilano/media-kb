#!/usr/bin/env python3
"""Pass 140 -- table hygiene over every `.md` in the KB.

Detects the three defects the fleet brief names explicitly:
  1. HEADER-AS-DATA  -- a row whose cells are generic column labels
                        (`| Nombre | Repo | Licencia |`) shipped as a data row.
  2. EMPTY ROW       -- a row whose cells are all empty or all dashes.
  3. PLACEHOLDER     -- a row containing `por completar`, `TBD`, `TODO`, `XXX`, `...`
                        as the whole cell, or an all-em-dash row.

🔴 CODE FENCES ARE EXCLUDED. Pass 139's detector produced 3 false positives by
matching the `|` of an ASCII diagram inside a fence; this one tracks fence state.

🔴 AND THIS DETECTOR'S OWN v1 PRODUCED 1,566 FALSE POSITIVES, caught on its first run
(`140-R5`). Two bugs, both the same shape -- a rule written from the wrong side of the
evidence:

  (a) HEADER DIRECTION. v1 skipped a row that FOLLOWED a `|---|` separator. A real
      markdown header PRECEDES its separator, so v1 flagged 1,012 legitimate headers and
      would have missed a genuine header-as-data row entirely. Fix: look AHEAD one
      non-empty line; if it is a separator, this row is a header.
  (b) EM-DASH CELLS. v1 flagged any row containing a single `-` or em-dash cell as a
      placeholder: 554 hits, nearly all legitimate "not applicable" cells in otherwise
      full rows. Fix: a dash cell is a defect only when the WHOLE row is dashes/empty
      (which case (2) already catches); a word placeholder (`por completar`, `TBD`) is a
      defect anywhere.

**A hygiene instrument that cries wolf 1,566 times is worse than none, because the next
pass stops reading its output.** Both fixes are in the hand below and the re-run is clean.
"""
import os
import re
import sys

HEADER_WORDS = {
    'name', 'nombre', 'repo', 'repository', 'licencia', 'license', 'licence',
    'stars', 'estrellas', 'description', 'descripcion', 'descripción', 'url',
    'agent', 'agente', 'platform', 'plataforma', 'tool', 'herramienta', 'notes',
    'nota', 'notas', 'forks', 'last push', 'what it does', 'region', 'col1', 'col2',
    'column', 'columna', 'item', 'value', 'valor', 'field', 'campo', 'type', 'tipo',
}
# WORD placeholders: a defect in any cell of any row.
PLACEHOLDER = re.compile(
    r'^(por completar|por definir|to ?do|tbd|t\.b\.d\.|xxx+|lorem|'
    r'placeholder|ejemplo|example|sample row|fill ?me)$', re.I)
# 🔴 `pending` / `pendiente` were in v2 and were WRONG (`140-R5`, third bug): in this KB
# `Pending` is a legitimate STATUS VALUE -- `| LATAM (BR) | PL 2338/2023 | Pending |
# Chamber vote February 2027 |` sits in a column whose other values are `Render time`,
# `Contract` and `Reputation`. A status is not a placeholder. Removed after a hand-read
# of the single row the rule flagged.
# VACANT cells: a defect only when the ENTIRE row is vacant.
VACANT = re.compile(r'^(|-+|—+|–+|\.{2,}|n/?a|—|\?+)$', re.I)
SEP = re.compile(r'^\|[\s:\-|]+\|$')


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def main(root):
    rows = bad_header = bad_empty = bad_place = 0
    findings = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d != '.git']
        for fn in sorted(filenames):
            if not fn.endswith('.md'):
                continue
            path = os.path.join(dirpath, fn)
            with open(path, encoding='utf-8', errors='replace') as fh:
                lines = fh.read().split('\n')
            fence = False
            for n, line in enumerate(lines, 1):
                st = line.strip()
                if st.startswith('```') or st.startswith('~~~'):
                    fence = not fence
                    continue
                if fence or not st.startswith('|') or st.count('|') < 2:
                    continue
                if SEP.match(st):
                    continue
                # (a) LOOK AHEAD: a real header is the row BEFORE the separator.
                nxt = ''
                for look in lines[n:n + 3]:
                    if look.strip():
                        nxt = look.strip()
                        break
                if SEP.match(nxt):
                    continue                      # legitimate table header
                rows += 1
                low = [c.lower().strip('*_` ') for c in cells(st)]
                if all(VACANT.match(c) for c in low):
                    bad_empty += 1
                    findings.append(f'EMPTY       {path}:{n}: {st[:70]}')
                elif any(PLACEHOLDER.match(c) for c in low if c):
                    bad_place += 1
                    findings.append(f'PLACEHOLDER {path}:{n}: {st[:70]}')
                elif (len(low) >= 3
                      and sum(1 for c in low if c in HEADER_WORDS) >= len(low) - 1):
                    bad_header += 1
                    findings.append(f'HEADER-DATA {path}:{n}: {st[:70]}')
    print(f'rows analysed: {rows}')
    print(f'  header-as-data : {bad_header}')
    print(f'  empty rows     : {bad_empty}')
    print(f'  placeholder    : {bad_place}')
    for f in findings[:40]:
        print('   ' + f)
    return 1 if (bad_header or bad_empty or bad_place) else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else '.'))
