#!/usr/bin/env python3
r"""Pass 142 — v3 of the table-hygiene gate. The chain is the finding:

  v1 (pass 141)  REPORTED CLEAN ON TABLES IT NEVER EXAMINED.
  v2 (this pass) examined them and reported 12 defects. 🔴 ALL TWELVE WERE ITS
                 OWN FALSE POSITIVES, from two causes:
                   - R5 split rows on EVERY `|`, including pipes ESCAPED as `\|`
                     inside shell snippets (`... \| wc -l`), so it miscounted the
                     columns of six perfectly well-formed rows.
                   - R3 matched the word "placeholder" ANYWHERE in a row. This KB
                     publishes rows that REPORT placeholders found in other
                     people's repositories ("PLACEHOLDER NEVER FILLED IN",
                     "appendix holder placeholder unfilled"). 🥇 A placeholder
                     detector run over a corpus ABOUT placeholders flags the
                     findings as the defect.
  v3             splits on UNESCAPED pipes only, and fires R3 only when a
                 placeholder token is the WHOLE CELL rather than a substring of
                 prose. Coverage is printed either way, because a rule that did
                 not run must not be reported as a rule that passed.

Original v2 docstring follows.

v2 of the table-hygiene gate, and the reason for v2 is that v1
REPORTED CLEAN ON TABLES IT NEVER EXAMINED.

v1 (`compose/code/p141-orphan-check/orphan_rows.py`) only considered a row a
header candidate when EVERY one of its cells matched a closed list of generic
column words (`repo`, `license`, `stars`, `nombre`, ...). Pass 142's own tables
use descriptive headers -- `Licence (read, not badged)`, `What it is under the
agents`, `Bytes` -- so not one of them matched, and v1 walked past all of them
and printed 0 defects. 🔴 A gate that reports clean because it did not look is
worse than no gate: it is a clean result on the record.

v2 keeps v1's two guards (code-fence tracking, separator lookahead) and adds the
check the ingest brief actually asks for, which does not depend on a word list:

  R1  a data row IDENTICAL to its own table's header row
  R2  an all-em-dash / all-empty row
  R3  a row carrying a placeholder token (TBD, por completar, lorem, FIXME, ...)
  R4  v1's generic-header-as-data rule, kept verbatim
  R5  a row whose cell count disagrees with its table's header (a malformed row
      silently drops or merges columns in a compiled entity)

And it prints COVERAGE: how many rows each rule actually examined. A rule with
coverage 0 is reported as a rule that did not run.

    python3 -I orphan_rows_v2.py <file> [<file> ...]
"""
import re, sys, os

GENERIC = re.compile(r'^(nombre|name|repo|repositorio|licencia|license|licence|'
                     r'descripci[oó]n|description|url|stars|estrellas|last push|'
                     r'note|notes|status|why it is here this week|por completar|'
                     r'tbd|todo|n/?a|xxx|ejemplo|example|placeholder)$', re.I)
PLACEHOLDER = re.compile(r'\b(por completar|a completar|tbd|to ?be ?determined|'
                         r'lorem ipsum|fixme|placeholder|rellenar|<[a-z_]+>|'
                         r'ejemplo de fila|example row)\b', re.I)

# v3: a `\|` inside a code span is CONTENT, not a column boundary.
_SPLIT = re.compile(r'(?<!\\)\|')

def cells_of(line):
    body = line.strip()
    body = re.sub(r'^\|', '', body)
    body = re.sub(r'(?<!\\)\|$', '', body)
    return [c.strip() for c in _SPLIT.split(body)]

def is_sep(cs):
    return len(cs) > 1 and all(c and set(c) <= set('-: ') for c in cs)

def norm(c):
    return re.sub(r'[*`\[\]\s]+', ' ', c).strip().lower()

def check(paths):
    rows = 0
    cov = {f'R{i}': 0 for i in range(1, 6)}
    hits = {f'R{i}': 0 for i in range(1, 6)}
    hdrs = 0
    for f in paths:
        lines = open(f, encoding='utf-8').read().split('\n')
        infence = False
        header = None          # normalised cells of the current table's header
        for i, line in enumerate(lines):
            st = line.strip()
            if st.startswith('```'):
                infence = not infence; continue
            if infence:
                continue
            if not st.startswith('|'):
                header = None          # a blank line or prose ends the table
                continue
            cs = cells_of(st)
            if is_sep(cs):
                # the row before a separator was this table's header
                prev = lines[i-1].strip()
                if prev.startswith('|'):
                    header = [norm(c) for c in cells_of(prev)]
                    hdrs += 1
                continue
            rows += 1
            ncs = [norm(c) for c in cs]

            if header is not None:
                cov['R1'] += 1
                if ncs == header:
                    hits['R1'] += 1
                    print(f'R1 HEADER-AS-DATA  {f}:{i+1}: {st[:90]}')
                cov['R5'] += 1
                if len(cs) != len(header):
                    hits['R5'] += 1
                    print(f'R5 COLUMN-COUNT {len(cs)} vs header {len(header)}  {f}:{i+1}: {st[:90]}')

            cov['R2'] += 1
            if all(c in ('—', '-', '–', '') for c in cs):
                hits['R2'] += 1
                print(f'R2 EM-DASH/EMPTY   {f}:{i+1}: {st[:90]}')

            # v3: the token must BE the cell, not appear inside a sentence that
            # reports someone else's placeholder.
            cov['R3'] += 1
            bare = [re.sub(r'^[*`_\s🔴🥇⛔]+|[*`_\s]+$', '', c) for c in cs]
            if any(c and PLACEHOLDER.fullmatch(c) for c in bare):
                hits['R3'] += 1
                print(f'R3 PLACEHOLDER     {f}:{i+1}: {st[:90]}')

            real = [re.sub(r'[*`\[\]]', '', c) for c in cs if c]
            if len(real) >= 3:
                cov['R4'] += 1
                if all(GENERIC.match(c) for c in real):
                    nxt = cells_of(lines[i+1]) if i+1 < len(lines) \
                          and lines[i+1].strip().startswith('|') else []
                    if not is_sep(nxt):
                        hits['R4'] += 1
                        print(f'R4 GENERIC-ORPHAN  {f}:{i+1}: {st[:90]}')

    print(f'\nfiles                   : {len(paths)}')
    print(f'data rows analysed      : {rows}')
    print(f'tables (separator rows)  : {hdrs}')
    print('\nrule                       examined      defects')
    names = {'R1': 'header repeated as data', 'R2': 'all em-dash / empty',
             'R3': 'placeholder token', 'R4': 'generic header, no separator',
             'R5': 'column count != header'}
    for k in sorted(cov):
        flag = '   <-- RULE DID NOT RUN' if cov[k] == 0 else ''
        print(f'{k} {names[k]:28} {cov[k]:8}    {hits[k]:8}{flag}')
    total = sum(hits.values())
    print(f'\nTOTAL DEFECTS: {total}')
    return 1 if total else 0

if __name__ == '__main__':
    # ------------------------------------------------------------------ v4
    # 144-R8: v3 reports "TOTAL DEFECTS: 0" when handed NO FILES. Every rule
    # prints "RULE DID NOT RUN" and the total still reads clean -- which is
    # pass 142's "gate reporting clean on tables it never examined" in a new
    # form: clean on the EMPTY SET. A gate that cannot distinguish "nothing is
    # wrong" from "nothing was checked" is not a gate. v4 refuses to exit 0
    # unless it actually examined something, and defaults to this KB's eight
    # content files plus its prediction envelopes when given no arguments.
    args = sys.argv[1:]
    if not args:
        import glob as _g
        args = ["agents/top.md", "agents/trending.md",
                "repos/foundations.md", "repos/trending.md",
                "verticals/solutions.md", "intel/market.md",
                "intel/trends.md", "compose/patterns.md"]
        args += sorted(_g.glob("compose/predictions_pass*.md"))
        args = [a for a in args if os.path.exists(a)]
        print(f"v4: no arguments given -- defaulting to {len(args)} files "
              f"(run from the repository root)\n")
    if not args:
        print("v4 REFUSES TO REPORT: no files to examine. "
              "Run from the repository root or name the files.")
        sys.exit(2)
    rc = check(args)
    sys.exit(rc)
