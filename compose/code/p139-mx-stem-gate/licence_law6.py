#!/usr/bin/env python3
"""Pass 139 -- the licence law, with ISC added and the SCOPE PREAMBLE intercepted.

EXTENDS p138/licence_law5.py (which extends law4 -> law3) rather than replacing it.
law5's families and its titleless-MIT repair are correct and reproduce on every
inherited corpus; they are imported and delegated to, so no-regression holds BY
CONSTRUCTION. This module adds ONE family and ONE gate, both measured in the hand on
pass 139's corpus of 26 licence files read out of clones.

1. THE ISC FAMILY -- law5 returns class UNKNOWN for `librosa/librosa` (10,438*, badge
   ISC, 766 B). ISC is OSI-approved and PERMISSIVE: it is the shortest grant in common
   use, and it is the licence of this plane's cornerstone analysis library. Returning
   UNKNOWN on it is the sixth consecutive pass in which this instrument fails in the
   UNDER-GRANTING direction -- a team acting on the output walks away from a library it
   was entitled to use. Two further properties made it invisible to a title ladder:
   its title is a MARKDOWN HEADING (`## ISC License`) and its grant verb is
   `Permission to use, copy, modify, and/or distribute`, which is neither MIT's
   `Permission is hereby granted` nor BSD's `Redistribution and use`.

2. THE SCOPE PREAMBLE GATE -- the pass's structural finding (`139-R1`). Two repositories
   in a 26-file corpus carry a GENUINE, UNMODIFIED permissive grant preceded by prose
   that narrows WHAT THE GRANT COVERS, and in both cases the excluded artefact class is
   the MODEL WEIGHTS:

     Anjok07/ultimatevocalremovergui  28,285*  MIT grant verbatim, 804 B of preamble:
       "This license covers the UVR code only ... Models are not part of UVR: each model
        belongs to its authors, and its license is shown in the Download Center."
     CPJKU/madmom                      1,754*  BSD-2-Clause for `.py/.pyx/.pxd/.c`,
       and CC BY-NC-SA 4.0 -- NONCOMMERCIAL -- for `.npy/.npz/.h5/.hdf5/.pkl/.mat`.

   Neither is detectable from the badge: GitHub reports NOASSERTION for both. Neither is
   detectable by grant clause: the grant clause is canonical in both. It is detectable by
   ONE cheap measurement -- the number of lines BEFORE the grant verb.

   Measured over the 26-file corpus: of the 20 files whose class resolves to a SHORT-FORM
   family, THIRTEEN carry exactly 4 lines before the grant verb, `librosa` carries 4 and
   `deflacue` 3 -- and the only two above 4 are the two that narrow the grant, at 17
   (madmom) and 23 (UVR). The gap from 4 to 17 is empty. Threshold: >8.

   🔴 THE GATE IS A FLAG, NEVER A DENIAL (`138-R3`). It costs a read. On this corpus:
   2 flagged / 2 narrowed, 0 false positives over 20 short-form files. The long preambles
   of the GPL/AGPL/bespoke texts are NOT scope preambles -- they are the licence text
   itself -- and they are excluded for free, because no recognised grant verb is found
   and `preamble_lines` returns -1.

   🔴 HOW THE FIRST VERSION OF THIS GATE FAILED, recorded because the next pass will
   reach for the same tool: the census that set the original threshold was written in
   `awk` using `IGNORECASE`, which is a GAWK EXTENSION that `mawk` SILENTLY IGNORES. It
   reported 40 and 71 for these two files and 703/693/504 for the GPL texts -- numbers
   that measure the first LOWERCASE occurrence of a grant verb, which is nothing at all.
   The defect surfaced only because the gate then failed to fire on two files that had
   already been READ BY HAND. ✅ The hand-read was the positive control; without it, a
   gate that never fires and a corpus with nothing to find are the same observation
   (`134`'s twelve manufactured absences, in a new costume).

   FALSIFIER, stated: a short-form permissive licence with >8 lines of preamble that
   does NOT narrow the grant, or a repository that narrows the grant in <=8 lines.
"""
import re
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'p138-adr-gate'))
import licence_law5 as law5  # noqa: E402

SHORT_FAMILIES = ('MIT', 'BSD-2-Clause', 'BSD-3-Clause', 'ISC')

GRANT_VERBS = (
    r'permission is hereby granted',          # MIT
    r'redistribution and use',                # BSD
    r'permission to use, copy, modify',       # ISC
    r'licensed under the apache license',     # Apache
)

ISC_GRANT = re.compile(
    r'permission to use,\s*copy,\s*modify,?\s*(and/or\s+)?distribute this software',
    re.I | re.S)
ISC_FEE = re.compile(r'for any\s*purpose with or without fee', re.I | re.S)

SCOPE_WORDS = re.compile(
    r'\b(covers? the|does not cover|are not part of|this license covers|'
    r'model and data files|data/model files|each of those belongs)\b', re.I)


def preamble_lines(text: str) -> int:
    """Lines before the first grant verb. -1 if no grant verb is found."""
    low = text.lower()
    best = None
    for v in GRANT_VERBS:
        m = re.search(v, low)
        if m and (best is None or m.start() < best):
            best = m.start()
    if best is None:
        return -1
    return text[:best].count('\n')


def classify(blob: bytes):
    """Returns (class, predicted_bytes_or_None, terms). Delegates to law5 first."""
    text = blob.decode('utf-8', 'replace')
    lic, pred, terms = law5.predict(blob)

    # (1) ISC: only ever claimed where law5 could not decide. Never overrides law5.
    if lic in (None, 'UNKNOWN') and ISC_GRANT.search(text) and ISC_FEE.search(text):
        lic, pred = 'ISC', None
        terms = dict(terms or {})
        terms['note'] = 'ISC: permissive, no patent grant, shortest grant in use'

    return lic, pred, terms


def scope_flag(lic: str, text: str):
    """The gate. Returns a reason string when a read is required, else ''."""
    if lic not in SHORT_FAMILIES:
        return ''
    n = preamble_lines(text)
    if n > 8:
        hit = SCOPE_WORDS.search(text[:text.lower().find('permission') + 1] or text)
        return ('SCOPE PREAMBLE: %d lines before the grant verb%s -- READ IT: the grant '
                'may not cover the models' % (n, ', scoping prose present' if hit else ''))
    return ''


def check(path: str) -> bool:
    blob = open(path, 'rb').read()
    text = blob.decode('utf-8', 'replace')
    lic, pred, terms = classify(blob)
    name = os.path.basename(path)[:42]
    note = terms.get('note', '') if isinstance(terms, dict) else ''
    flag = scope_flag(lic or '', text)
    if pred is None:
        print('  %-42s %-18s %6d B  %8s  %s' % (name, lic, len(blob), 'n/a',
                                               flag or note))
        return not flag
    delta = len(blob) - pred
    print('  %-42s %-18s %6d B  pred=%6d  %s %s' % (
        name, lic, len(blob), pred,
        'EXACT' if not delta else '%+d READ IT' % delta, flag or note))
    return delta == 0 and not flag


if __name__ == '__main__':
    if not sys.argv[1:]:
        print(__doc__)
        sys.exit(2)
    print('  %-42s %-18s %8s' % ('file', 'class', 'bytes'))
    sys.exit(0 if all([check(a) for a in sys.argv[1:]]) else 1)
