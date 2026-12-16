#!/usr/bin/env python3
"""Table-hygiene auditor for the media KB.

WHY THIS FILE EXISTS
--------------------
Pass 112 found its table auditor defective (header rows mis-scored as data) and
described the fix in prose.  Pass 113 made the SAME discovery about the SAME
predicate -- five HEADER-AS-DATA false positives -- and again described the fix
in prose.  Pass 113's closing note:

    "A fixed instrument that lives only in a paragraph is not fixed."

Pass 114 commits it as code.  The two corrections both passes described are
implemented here and are the reason the predicate is not the naive one:

  FIX 1 (pass 112/113) -- header position.  A header-shaped row is only a
      HEADER-AS-DATA defect when it is NOT followed by a `|---|` separator.
      Scoring header-shaped text without checking for the separator produced
      every false positive both passes reported.

  FIX 2 (pass 113) -- fenced blocks.  ASCII diagrams inside ``` fences contain
      pipe characters and are not tables.  Rows inside a fence are skipped.

  FIX 3 (pass 114) -- transposed tables.  A table whose FIRST COLUMN holds the
      labels (healthcare c44 found one) legitimately looks header-ish on every
      row.  Such tables are reported separately, never as defects.

Usage:  python3 -I scripts/table_hygiene.py [path ...]      (default: repo root)
Exit status 0 = clean, 1 = defects found.
"""
import os, re, sys, glob

SEP = re.compile(r'^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$')
ROW = re.compile(r'^\s*\|.*\|\s*$')
# a cell that looks like a column label rather than a datum
LABELISH = re.compile(r'^[\s*`_]*[A-Za-zÀ-ÿ][\w\s/&().,\'’-]{0,40}[\s*`_]*$')

def cells(line):
    s = line.strip()
    if s.startswith('|'): s = s[1:]
    if s.endswith('|'):   s = s[:-1]
    return [c.strip() for c in s.split('|')]

def audit(path):
    out = {"data": 0, "header": 0, "sep": 0, "empty": [], "header_as_data": [], "transposed": 0}
    lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
    fenced = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith('```'):          # FIX 2
            fenced = not fenced; i += 1; continue
        if fenced or not ROW.match(line):
            i += 1; continue
        nxt = lines[i+1] if i+1 < len(lines) else ''
        if SEP.match(nxt):                            # FIX 1: real header
            out["header"] += 1; out["sep"] += 1
            i += 2
            # walk the table body
            body = []
            while i < len(lines) and ROW.match(lines[i]) and not lines[i].lstrip().startswith('```'):
                body.append((i+1, lines[i])); i += 1
            first_col_labelish = sum(
                1 for _, b in body if cells(b) and LABELISH.match(cells(b)[0]))
            if body and first_col_labelish == len(body) and len(cells(body[0][1])) <= 3:
                out["transposed"] += 1                # FIX 3
            for ln, b in body:
                cs = cells(b)
                out["data"] += 1
                if all(c in ('', '-', '—', '–', '*', '**') for c in cs):
                    out["empty"].append((ln, b.strip()[:90]))
            continue
        if SEP.match(line):
            out["sep"] += 1; i += 1; continue
        # a pipe row that is neither a header (no separator under it) nor body
        cs = cells(line)
        out["data"] += 1
        if all(c in ('', '-', '—', '–', '*', '**') for c in cs):
            out["empty"].append((i+1, line.strip()[:90]))
        elif len(cs) >= 2 and all(LABELISH.match(c) for c in cs if c):
            # header-shaped AND not followed by a separator => the real defect
            out["header_as_data"].append((i+1, line.strip()[:90]))
        i += 1
    return out

def main(argv):
    targets = argv[1:] or [os.path.join(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))))]
    files = []
    for t in targets:
        files += sorted(glob.glob(os.path.join(t, '**', '*.md'), recursive=True)) \
                 if os.path.isdir(t) else [t]
    tot = {"data":0,"header":0,"sep":0,"transposed":0}
    empt, had = [], []
    for f in files:
        r = audit(f)
        for k in tot: tot[k] += r[k]
        empt += [(f,)+e for e in r["empty"]]
        had  += [(f,)+e for e in r["header_as_data"]]
    print(f"files           : {len(files)}")
    print(f"data rows       : {tot['data']}")
    print(f"headers         : {tot['header']}")
    print(f"separators      : {tot['sep']}")
    print(f"transposed      : {tot['transposed']}  (reported, NOT a defect -- FIX 3)")
    print(f"empty rows      : {len(empt)}")
    print(f"header-as-data  : {len(had)}")
    for f, ln, txt in empt[:20]: print(f"   EMPTY  {f}:{ln}  {txt}")
    for f, ln, txt in had[:20]:  print(f"   HDR    {f}:{ln}  {txt}")
    return 1 if (empt or had) else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))
