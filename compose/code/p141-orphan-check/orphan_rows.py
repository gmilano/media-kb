#!/usr/bin/env python3
"""Pass 141 — the quality gate the ingest brief demands: never leave a header or
example row as data.

v1 of this check reported 2 ORPHANS that were GENUINE table headers (Spanish
column names `| Nombre | Licencia | Descripción | Stars |` in the 2026-07-02
legacy pipeline tails of both trending files).  It skipped the separator LINE
but never asked whether the suspicious row was FOLLOWED by one.

A genuine header is followed by a separator row and then data.  An orphan is
not.  That single lookahead is the whole difference, and without it this gate
would have reported a defect that is not there -- the same false-positive class
healthcare's pass c52 hit when its detector did not know about code fences.
Both guards are implemented here: fence tracking AND the separator lookahead.
"""
import re, sys

BAD = re.compile(r'^(nombre|name|repo|repositorio|licencia|license|descripci[oó]n|'
                 r'description|url|stars|estrellas|last push|note|status|'
                 r'why it is here this week|por completar|tbd|todo|n/?a|xxx|'
                 r'ejemplo|example|placeholder)$', re.I)

def is_sep(cells):
    return len(cells) > 1 and all(c and set(c) <= set('-: ') for c in cells)

def cells_of(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]

def check(paths):
    rows = orph = em = hdr = 0
    for f in paths:
        lines = open(f, encoding='utf-8').read().split('\n')
        infence = False
        for i, line in enumerate(lines):
            st = line.strip()
            if st.startswith('```'):
                infence = not infence; continue
            if infence or not st.startswith('|'):
                continue
            cs = cells_of(st)
            if is_sep(cs):
                continue
            rows += 1
            if all(c in ('—', '-', '–', '') for c in cs):
                em += 1; print(f'EM-DASH PLACEHOLDER {f}:{i+1}: {st[:80]}')
            real = [re.sub(r'[*`\[\]]', '', c) for c in cs if c]
            if len(real) >= 3 and all(BAD.match(c) for c in real):
                nxt = cells_of(lines[i+1]) if i+1 < len(lines) \
                      and lines[i+1].strip().startswith('|') else []
                if is_sep(nxt):
                    hdr += 1          # genuine header
                else:
                    orph += 1
                    print(f'ORPHAN (no separator, no data) {f}:{i+1}: {st[:80]}')
    print(f'\ndata rows analysed      : {rows}')
    print(f'genuine table headers   : {hdr}')
    print(f'ORPHAN header-as-data   : {orph}')
    print(f'all-em-dash placeholders: {em}')
    return 1 if (orph or em) else 0

if __name__ == '__main__':
    sys.exit(check(sys.argv[1:] or [
        'agents/top.md', 'agents/trending.md', 'repos/foundations.md',
        'repos/trending.md', 'verticals/solutions.md', 'intel/market.md',
        'intel/trends.md', 'compose/patterns.md']))
