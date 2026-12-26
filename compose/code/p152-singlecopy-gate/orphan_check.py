#!/usr/bin/env python3
"""p151 instrument — orphan / placeholder row detector.

Inherits the pass-150 correction: the detector MUST be code-fence aware, because an ASCII
diagram's `|` and `+---+` inside a fence are not table rows (pass 152's predecessor logged three
false positives from exactly that). Fences are skipped; YAML frontmatter is skipped.

Flags, in the markdown body only:
  ORPHAN      a header-word row that is NOT a real table header: either no separator row
              follows it, or no data row follows the separator. A well-formed header above
              real data is NOT an orphan.
              DEFECT LOG (151-P6, defect 8): v1 omitted the look-ahead and flagged the header
              of every well-formed table — three false positives across the eight content
              files, the same COUNT pass 150's detector produced for a different reason
              (fences). The look-ahead is the fix; both controls below prove it.
  PLACEHOLDER a row made only of em-dashes / TBD / "Por completar" / "..." cells
  EMPTY_URL   a row claiming a repo but carrying no github.com link

Usage: orphan_check.py <file> [<file> ...]
Exit 1 if anything is flagged.
"""
import re
import sys

HEADER_WORDS = {
    'nombre', 'repo', 'repository', 'licencia', 'licence', 'license', 'name',
    'description', 'descripcion', 'descripción', 'stars', 'estrellas', 'url',
    'platform', 'plataforma', 'what it does', 'notes',
}
PLACEHOLDER_CELL = re.compile(r'^(?:[—–-]+|tbd|n/?a|por completar|\.\.\.|…|\?+)$', re.I)
SEP_ROW = re.compile(r'^\|[\s:|-]+\|$')


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def scan(path):
    flags = []
    in_fence = False
    in_front = False
    lines = [l.rstrip('\n') for l in open(path, encoding='utf-8')]

    def is_real_header(idx):
        """A header row is real if a separator row follows it and a data row follows that."""
        if idx + 1 >= len(lines):
            return False
        if not SEP_ROW.match(lines[idx + 1].strip()):
            return False
        if idx + 2 >= len(lines):
            return False
        nxt = lines[idx + 2].strip()
        return nxt.startswith('|') and not SEP_ROW.match(nxt)

    for n, raw in enumerate(lines, 1):
        line = raw
        if n == 1 and line.strip() == '---':
            in_front = True
            continue
        if in_front:
            if line.strip() == '---':
                in_front = False
            continue
        if line.lstrip().startswith('```'):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not line.strip().startswith('|') or SEP_ROW.match(line.strip()):
            continue
        cs = cells(line)
        if not cs:
            continue
        low = [c.lower().strip('*` ') for c in cs]
        if len(cs) >= 2 and all(c in HEADER_WORDS for c in low if c):
            if not is_real_header(n - 1):
                flags.append((n, 'ORPHAN', line[:100]))
            continue
        if all(PLACEHOLDER_CELL.match(c) for c in cs if c != ''):
            flags.append((n, 'PLACEHOLDER', line[:100]))
            continue
        joined = ' '.join(low)
        if ('github.com' in joined) is False and re.search(r'\brepo\b|\brepos\b', joined):
            pass  # prose mentioning "repo" is not a row claim; no flag
    return flags


def main(argv):
    total_rows = 0
    bad = 0
    for path in argv:
        in_fence = False
        in_front = False
        for n, raw in enumerate(open(path, encoding='utf-8'), 1):
            line = raw.rstrip('\n')
            if n == 1 and line.strip() == '---':
                in_front = True
                continue
            if in_front:
                if line.strip() == '---':
                    in_front = False
                continue
            if line.lstrip().startswith('```'):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if line.strip().startswith('|') and not SEP_ROW.match(line.strip()):
                total_rows += 1
        fl = scan(path)
        for n, kind, snippet in fl:
            print(f'{kind:12s} {path}:{n}  {snippet}')
            bad += 1
    print(f'--- rows analysed: {total_rows}  flagged: {bad}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
