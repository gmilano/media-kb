#!/usr/bin/env python3
"""Pass 133 — the licence law, closed on both licences.

    MIT_bytes     = 1025 + len(title) + SUM(len(cp_i)+1) + len(trailing whitespace)
    Apache2_bytes = 11357 + leading_blank + (len(filled_identifier) - 32)

Supersedes the two-term MIT formula (1037 + len(copyright) + 1), which bakes the
canonical title "MIT License" into its base and so misreports any grant titled
"The MIT License (MIT)" as modified -- including markreidvfx/pyaaf2 (179*).

Usage:  python3 licence_law.py FILE [FILE ...]      # classify + check each file
        python3 licence_law.py --selftest           # run on the pass-133 corpus
"""
import sys

MIT_BASE, APACHE_BASE = 1025, 11357
PLACEHOLDER = b'[yyyy] [name of copyright owner]'
GRANT_VERB = b'to deal in the Software without restriction'


def fold(b: bytes) -> bytes:
    """Collapse all whitespace to single spaces (healthcare 3052-R4).

    The GitHub MIT template wraps between 'to deal' and 'in the Software' at
    column 76, so a LINE-based match returns 0 on virtually every canonical MIT
    file. Fold first, then match.
    """
    return b' '.join(b.split())


def copyright_lines(blob: bytes):
    """ALL copyright lines, not just the first (pass 134: MarkerMatic has two)."""
    return [l for l in blob.split(b'\n') if l.strip().startswith(b'Copyright')]


def trailing_ws(blob: bytes) -> int:
    """Bytes of trailing whitespace after the final 'SOFTWARE.' (pass 134:
    ardour-mcp ends 'SOFTWARE. ' with a space and NO newline)."""
    n = 0
    while n < len(blob) and blob[len(blob) - 1 - n:len(blob) - n].isspace():
        n += 1
    return n


def predict(blob: bytes):
    """Return (licence, predicted_bytes, terms) or (None, None, {}) if neither."""
    folded = fold(blob)
    if GRANT_VERB in folded:
        lines = blob.split(b'\n')
        title = lines[0]
        cps = copyright_lines(blob)
        terms = {'base': MIT_BASE, 'title': len(title),
                 'copyright': sum(len(c) + 1 for c in cps),
                 'terminator': trailing_ws(blob),
                 'n_copyright': len(cps),
                 'title_text': title.decode('utf-8', 'replace')}
        return 'MIT', sum(v for k, v in terms.items()
                          if k not in ('title_text', 'n_copyright')), terms
    if b'Apache License' in folded:
        lead = 1 if blob.startswith(b'\n') else 0
        # last Copyright line is the appendix one; identifier follows "Copyright "
        cp = copyright_lines(blob)
        ident = cp[-1].strip()[len(b'Copyright '):] if cp else b''
        terms = {'base': APACHE_BASE, 'leading_blank': lead,
                 'identifier_delta': len(ident) - len(PLACEHOLDER),
                 'identifier': ident.decode('utf-8', 'replace'),
                 'filled': ident != PLACEHOLDER}
        return 'Apache-2.0', APACHE_BASE + lead + (len(ident) - len(PLACEHOLDER)), terms
    return None, None, {}


def check(path: str) -> bool:
    blob = open(path, 'rb').read()
    lic, pred, terms = predict(blob)
    if lic is None:
        print('  %-44s  NOT a recognised MIT/Apache grant' % path[-44:])
        return True
    delta = len(blob) - pred
    ok = delta == 0
    print('  %-40s %-11s %6d B  pred=%6d  %-6s %s'
          % (path[-40:], lic, len(blob), pred,
             '%+d' % delta if delta else 'EXACT',
             '' if ok else '<-- OFF FORMULA: inspect before trusting the badge'))
    if lic == 'MIT' and terms['title'] != 11:
        # What the retired two-term formula (1037 + len(copyright) + 1) would say.
        two_term = 1037 + terms['copyright'] + 1
        print('       NOTE: non-canonical title %r (%d B) -- the retired two-term '
              'formula gives %d, off by %+d'
              % (terms['title_text'], terms['title'], two_term, len(blob) - two_term))
    if lic == 'Apache-2.0' and not terms['filled']:
        print('       NOTE: appendix placeholder UNFILLED (template as shipped)')
    return ok


if __name__ == '__main__':
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    if args[0] == '--selftest':
        import glob, os
        here = os.path.dirname(os.path.abspath(__file__))
        files = sorted(glob.glob(os.path.join(here, 'corpus', '*.txt')))
        if not files:
            print('no corpus/ directory -- see README.md for how to refetch it')
            sys.exit(2)
        results = [check(f) for f in files]
        print('\n  %d/%d EXACT' % (sum(results), len(results)))
        sys.exit(0 if all(results) else 1)
    sys.exit(0 if all([check(a) for a in args]) else 1)
