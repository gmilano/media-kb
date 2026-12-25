#!/usr/bin/env python3
"""Pass 137 — the licence law, with the BSD FAMILY added and BESPOKE made reachable.

EXTENDS p136/licence_law3.py rather than replacing it. law3's MIT and Apache byte
decomposition is correct and reproduces 21/21 on the pass-135/136 corpora; it is
imported and delegated to, so no-regression holds BY CONSTRUCTION rather than by
re-measurement. This module intercepts ONLY the two cases law3 gets wrong, both
measured in the hand on pass 137's corpus:

  (1) FALSE POSITIVE THAT DELETES A PERMISSIVE GRANT -- the dangerous direction.
      `bbc/bmx` (88*, the ONLY open implementation of AS-11 UK DPP, the EMEA
      delivery spec this plane runs on) ships a COPYING of 1,555 B granting

          "Redistribution and use in source and binary forms, with or without
           modification, are permitted provided that the following conditions
           are met"

      That is the BSD family's grant. law3 matches only MIT's "to deal in the
      Software without restriction" and Apache's terms header, and every BSD file
      contains the string "All rights reserved" -- so law3's reservation guard
      fires and returns PROPRIETARY / "GRANTS NOTHING".
      => `135-R1`'s defect, reproduced on a DIFFERENT LICENCE FAMILY.
      => Not hypothetical for this KB: `repos/foundations.md` already catalogues
         THREE BSD rows -- OpenColorIO (BSD-3-Clause), openexr (BSD-3-Clause) and
         Netflix/vmaf (BSD-2-Clause-Patent). Run over its own catalogue, law3 calls
         three of this KB's flagship foundations "GRANTS NOTHING".

  (2) BESPOKE WAS DEFINED BUT UNREACHABLE for the case that matters commercially.
      The Fraunhofer FDK MPEG-H licence (3,955 B) -- decoder for the audio system
      BRAZIL (DTV+, formalised 2025-08) and JAPAN (ARIB, 2025-03) have BOTH selected
      for next-generation broadcast -- grants a royalty-free COPYRIGHT licence and
      then states, in its own section 3:

          "3. No PATENT LICENSE
           NO EXPRESS OR IMPLIED LICENSES TO ANY PATENT CLAIMS ... ARE GRANTED"

      with commercial patent licences to be obtained from Via LA. law3 returns
      PROPRIETARY / "GRANTS NOTHING": the right FLAG for the wrong REASON, and the
      reason is the entire commercial point.
      => "Grants nothing" and "grants copyright, withholds patents" are different
         procurement facts and MUST NOT SHARE A LABEL. One sends you to find another
         decoder; the other sends you to budget for a patent pool.

Order matters: the BSD grant is tested BEFORE law3 is consulted, because law3's
reservation guard would consume it; the no-patent reservation is tested BEFORE the
BSD grant, because the Fraunhofer file opens its section 2 with BSD-shaped words
("Redistribution and use in source and binary forms ... are permitted without
payment of copyright license fees") and a prefix match alone reads it as BSD-2.

Usage: licence_law4.py FILE [FILE ...]      exit 0 if every predicted delta is 0.
"""
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'p136-walla-gate'))
import licence_law3 as law3  # noqa: E402  (path must be set first)

# The BSD grant, as one line after whitespace folding (`136-R4`).
BSD_GRANT = re.compile(
    rb'Redistribution and use in source and binary forms, with or without\s+'
    rb'modification, are permitted provided that the following conditions are met',
    re.I)
# The Fraunhofer-class variant: BSD-shaped opening, fee language spliced in.
FEE_SPLICE = re.compile(rb'are permitted without payment of copyright license fees', re.I)
NO_PATENT = re.compile(rb'No PATENT LICENSE|NO EXPRESS OR IMPLIED LICENSES TO ANY PATENT',
                       re.I)
NO_ENDORSE = re.compile(rb'Neither the name', re.I)
PATENT_GRANT = re.compile(rb'patent', re.I)


def predict(blob: bytes):
    """-> (class, predicted_bytes_or_None, note_dict). Delegates to law3 by default."""
    folded = law3.fold(blob)

    # (2) first: a copyright grant that WITHHOLDS patents is bespoke, not proprietary,
    #     and not BSD however BSD-shaped its opening sentence is.
    if NO_PATENT.search(folded) and FEE_SPLICE.search(folded):
        return 'BESPOKE', None, {
            'note': 'GRANTS COPYRIGHT ROYALTY-FREE, WITHHOLDS ALL PATENT CLAIMS '
                    '-- commercial use needs a patent licence from the pool'}

    # (1) then: the BSD family, before law3's reservation guard can eat it.
    if BSD_GRANT.search(folded) and law3.MIT_GRANT not in folded:
        cls = 'BSD-3-Clause' if NO_ENDORSE.search(folded) else 'BSD-2-Clause'
        note = {}
        if PATENT_GRANT.search(folded):
            cls += '-Patent'
            note = {'note': 'express patent grant -- rarer and STRONGER than plain BSD'}
        return cls, None, note

    return law3.predict(blob)


def check(path: str) -> bool:
    blob = open(path, 'rb').read()
    lic, pred, terms = predict(blob)
    name = path.split('/')[-1][:42]
    note = terms.get('note', '') if isinstance(terms, dict) else ''
    if pred is None:
        flag = {'PROPRIETARY': 'GRANTS NOTHING',
                'BESPOKE': 'grants on its own terms: READ IT',
                }.get(lic, '')
        print('  %-42s %-18s %6d B  %8s  %s' % (
            name, lic, len(blob), 'n/a', note or flag))
        return True
    delta = len(blob) - pred
    print('  %-42s %-18s %6d B  pred=%6d  %s %s' % (
        name, lic, len(blob), pred, 'EXACT' if not delta else '%+d READ IT' % delta,
        note))
    return delta == 0


if __name__ == '__main__':
    if not sys.argv[1:]:
        print(__doc__)
        sys.exit(2)
    print('  %-42s %-18s %8s' % ('file', 'class', 'bytes'))
    sys.exit(0 if all([check(a) for a in sys.argv[1:]]) else 1)
