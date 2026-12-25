#!/usr/bin/env python3
"""Pass 135 — the licence law, with the GRANT-SCOPE guard added.

Supersedes p134/licence_law2.py, which is CORRECT on arithmetic and WRONG on
identity: it classifies by keyword-matching `Apache License` anywhere in the
file. Measured failure (135-R1): atharvabankarsound/Gesture-foley ships a
1,089 B file named LICENSE that reads

    "All rights reserved ... No licence is granted to copy, modify, distribute"

and whose ONLY occurrence of `Apache License` sits in a THIRD-PARTY ATTRIBUTION
section naming MediaPipe. law2 reported it Apache-2.0. The byte delta (-10,281)
caught it only because the delta was enormous; a proprietary notice of ~11,370 B
would have passed SILENTLY as Apache.

    => A licence detector must match the GRANTING CLAUSE, never the licence NAME,
       because the name also appears where a project credits what it DEPENDS on.

Classes: PROPRIETARY (explicit reservation, no grant) / MIT / Apache-2.0 / UNKNOWN.

    MIT_bytes     = 1025 + len(title) + SUM(len(cp_i)+1) + len(trailing whitespace)
    Apache2_bytes = 11357 + leading_blank + (len(filled_identifier) - 32)

Usage: python3 -I licence_law3.py FILE [FILE ...]
"""
import re
import sys

MIT_BASE, APACHE_BASE = 1025, 11357
PLACEHOLDER = b'[yyyy] [name of copyright owner]'
MIT_GRANT = b'to deal in the Software without restriction'
# The Apache GRANT, not the Apache NAME. Either the long-form terms header or the
# canonical one-line grant. Both are clauses a licensor writes about ITS OWN work.
APACHE_GRANT = (b'TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION',
                b'Licensed under the Apache License, Version 2.0')
RESERVATION = (b'all rights reserved', b'no licence is granted',
               b'no license is granted', b'proprietary work')
# 135-R2: a RESERVATION is not a refusal to grant. Measured on
# Tencent-Hunyuan/HunyuanVideo-Foley (1,114*, 15,544 B), which carries
# "All Rights Reserved" AND "grant You, for the Territory only, a non-exclusive,
# non-transferable and royalty-free limited license". law3's first draft called it
# PROPRIETARY/GRANTS NOTHING. It grants -- with a TERRITORIAL EXCLUSION (no EU, no
# UK, no South Korea). A bespoke grant is a THIRD class, not an absence of one.
BESPOKE_GRANT = re.compile(rb'grants?\s+You[^.]{0,200}?licen[sc]e', re.I | re.S)


# 135: two further classes met on this plane. Byte constants, canonical forms:
#   GPL-3.0 = 35,149 B exactly (cross-confirmed in the healthcare KB on an
#   unrelated repo -- the first licence constant verified across two Globant KBs).
GPL3_BYTES = 35149
GPL3_TITLE = b'GNU GENERAL PUBLIC LICENSE'
CC_MARK = b'Creative Commons Attribution'


def fold(b: bytes) -> bytes:
    """Collapse whitespace (healthcare 3052-R4: the GitHub template wraps the MIT
    grant verb at column 76, so a line-based match misses virtually every MIT)."""
    return b' '.join(b.split())


def copyright_lines(blob):
    return [l for l in blob.split(b'\n') if l.strip().startswith(b'Copyright')]


def trailing_ws(blob: bytes) -> int:
    n = 0
    while n < len(blob) and blob[len(blob) - 1 - n:len(blob) - n].isspace():
        n += 1
    return n


def predict(blob: bytes):
    folded = fold(blob)
    low = folded.lower()
    # Classify the copyleft/CC families BEFORE the bespoke guard, or GPL (which
    # contains grant language) is misreported as BESPOKE -- measured on
    # Huckrick/SoundBot, canonical GPL-3.0 at exactly 35,149 B.
    if GPL3_TITLE in folded:
        exact = ' (canonical)' if len(blob) == GPL3_BYTES else ' (MODIFIED)'
        return 'GPL-3.0' + exact, None, {}
    if CC_MARK in folded:
        sa = 'ShareAlike' in folded.decode('utf8', 'replace')
        return 'CC-BY-SA-4.0' if sa else 'CC-BY-4.0', None, {}
    has_mit = MIT_GRANT in folded
    has_apache_grant = any(g in folded for g in APACHE_GRANT)
    reserved = [r for r in RESERVATION if r in low]

    # Guard: an explicit reservation with NO grant clause of its own is proprietary,
    # however many licence NAMES it cites for its dependencies.
    if reserved and not has_mit and not has_apache_grant:
        if BESPOKE_GRANT.search(blob):
            return 'BESPOKE', None, {'reservation': reserved[0].decode()}
        return 'PROPRIETARY', None, {'reservation': reserved[0].decode()}
    if not has_mit and not has_apache_grant and BESPOKE_GRANT.search(blob):
        return 'BESPOKE', None, {}
    if has_mit:
        lines = blob.split(b'\n')
        title = lines[0]
        cps = copyright_lines(blob)
        terms = {'base': MIT_BASE, 'title': len(title),
                 'copyright': sum(len(c) + 1 for c in cps),
                 'terminator': trailing_ws(blob)}
        return 'MIT', sum(terms.values()), terms
    if has_apache_grant:
        lead = 1 if blob.startswith(b'\n') else 0
        cp = copyright_lines(blob)
        ident = cp[-1].strip()[len(b'Copyright '):] if cp else b''
        return 'Apache-2.0', APACHE_BASE + lead + (len(ident) - len(PLACEHOLDER)), \
               {'filled': ident != PLACEHOLDER}
    return 'UNKNOWN', None, {}


def check(path: str) -> bool:
    blob = open(path, 'rb').read()
    lic, pred, terms = predict(blob)
    name = path.split('/')[-1][:42]
    if pred is None:
        flag = {'PROPRIETARY': '<-- GRANTS NOTHING',
                'BESPOKE': '<-- grants, but on its own bespoke terms: READ IT',
                }.get(lic, '')
        print('  %-42s %-11s %6d B  %s %s' % (name, lic, len(blob), '    n/a', flag))
        return True
    delta = len(blob) - pred
    print('  %-42s %-11s %6d B  pred=%6d  %s' % (
        name, lic, len(blob), pred, 'EXACT' if not delta else '%+d <-- OFF' % delta))
    return delta == 0


if __name__ == '__main__':
    if not sys.argv[1:]:
        print(__doc__); sys.exit(2)
    print('  %-42s %-11s %8s' % ('file', 'class', 'bytes'))
    sys.exit(0 if all([check(a) for a in sys.argv[1:]]) else 1)
