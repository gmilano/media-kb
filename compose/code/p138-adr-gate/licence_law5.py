#!/usr/bin/env python3
"""Pass 138 -- the licence law, with the TITLELESS MIT made exact.

EXTENDS p137/licence_law4.py (which extends p136/licence_law3.py) rather than
replacing either. law4's BSD family and its BESPOKE/no-patent interception are
correct and reproduce 61/61 on the pass-134/135/136/137 corpora; they are imported
and delegated to, so no-regression holds BY CONSTRUCTION. This module intercepts
ONE case law4 gets wrong, measured in the hand on pass 138's corpus:

  THE TITLELESS MIT -- `iluvcapra/pycmx` (MIT by badge, MIT by grant clause,
  1,056 B). Its LICENSE has NO "MIT License" title line; byte 0 is the copyright
  line itself:

      Copyright (c) 2026 Jamie Hardt.

      Permission is hereby granted, free of charge, to any person obtaining a copy
      of this software ... to deal in the Software without restriction ...

  law3's MIT model is  MIT_BASE(1025) + len(lines[0]) + sum(len(cp)+1) + trailing.
  It takes lines[0] as THE TITLE. When the title is absent, lines[0] IS the
  copyright line, so the copyright line is counted TWICE -- once as a title and
  once as a copyright -- and MIT_BASE still carries the two newlines of a title
  block that is not there. law4 inherits this unchanged and predicts 1,089 B
  against an actual 1,056 B: **-33**.

  Decomposition, measured against a canonical sibling by the same holder
  (`iluvcapra/bwavfile`, 1,068 B, MIT WITH title):

      pycmx = bwavfile - len("MIT License\\n") - len("\\n") + len(".")
            = 1068     - 12                   - 1          + 1      = 1056   EXACT

  So the title BLOCK costs len(title) + 2, and MIT_BASE has those 2 bytes baked
  into it. Fix: when byte 0 begins a copyright line, set title = 0 and take 2 off
  the base.

WHY THIS MATTERS, and the direction it fails in:
  `137-R6` published the MIT "constant" as a formula, `1,057 B + len(holder)`.
  A titleless MIT lands **13 B BELOW** the floor of that formula at zero holder
  length, so a census that tests the published range REJECTS A GENUINE MIT FILE.
  That is `135-R1`'s direction -- UNDER-granting -- for the fourth licence family
  running: a team acting on the range walks away from a permissively licensed tool
  it was entitled to use.

  🟢 BUT, and this is the first good news about this instrument in six passes:
  law4 did NOT silently misclassify pycmx. It returned class MIT (the grant clause
  is matched correctly and the reservation guard did not fire) and printed
  `-33 READ IT`. **The class was right, only the arithmetic was wrong, and the
  arithmetic announced itself.** `138-R3`: once classification is done by GRANT
  CLAUSE and byte arithmetic is demoted to a CHECKSUM, a defect in the arithmetic
  costs a read, not a licence.

Usage: licence_law5.py FILE [FILE ...]      exit 0 if every predicted delta is 0.
"""
import os
import re
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, '..', 'p137-stem-gate'))
sys.path.insert(0, os.path.join(_HERE, '..', 'p136-walla-gate'))
import licence_law3 as law3   # noqa: E402  (path must be set first)
import licence_law4 as law4   # noqa: E402

# A copyright line at byte 0 means the title block is absent.
COPYRIGHT_AT_HEAD = re.compile(rb'^\s*Copyright\s*(\(c\)|\xc2\xa9)', re.I)
# The two newlines of the title block ("MIT License\n" + "\n") that MIT_BASE
# carries unconditionally and that a titleless file does not spend.
TITLE_BLOCK_NEWLINES = 2


def predict(blob: bytes):
    """-> (class, predicted_bytes_or_None, note_dict). Delegates to law4 by default."""
    lic, pred, terms = law4.predict(blob)

    if lic == 'MIT' and pred is not None and COPYRIGHT_AT_HEAD.match(blob):
        # law3 charged lines[0] as a title AND as a copyright line. Refund the
        # title, and refund the title block's two newlines from the base.
        cps = law3.copyright_lines(blob)
        fixed = {'base': law3.MIT_BASE - TITLE_BLOCK_NEWLINES,
                 'title': 0,
                 'copyright': sum(len(c) + 1 for c in cps),
                 'terminator': law3.trailing_ws(blob)}
        return 'MIT (titleless)', sum(fixed.values()), dict(
            fixed, note='NO "MIT License" title line -- genuine MIT by grant clause; '
                        'lands BELOW the published 1,057 B floor (`137-R6`)')

    return lic, pred, terms


def check(path: str) -> bool:
    blob = open(path, 'rb').read()
    lic, pred, terms = predict(blob)
    name = path.split('/')[-1][:42]
    note = terms.get('note', '') if isinstance(terms, dict) else ''
    if pred is None:
        flag = {'PROPRIETARY': 'GRANTS NOTHING',
                'BESPOKE': 'grants on its own terms: READ IT'}.get(lic, '')
        print('  %-42s %-18s %6d B  %8s  %s' % (name, lic, len(blob), 'n/a',
                                                note or flag))
        return True
    delta = len(blob) - pred
    print('  %-42s %-18s %6d B  pred=%6d  %s %s' % (
        name, lic, len(blob), pred,
        'EXACT' if not delta else '%+d READ IT' % delta, note))
    return delta == 0


if __name__ == '__main__':
    if not sys.argv[1:]:
        print(__doc__)
        sys.exit(2)
    print('  %-42s %-18s %8s' % ('file', 'class', 'bytes'))
    sys.exit(0 if all([check(a) for a in sys.argv[1:]]) else 1)
