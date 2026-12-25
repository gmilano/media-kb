#!/usr/bin/env python3
"""Pass 140 -- the licence law, with the COPYLEFT FAMILIES named and the SPLIT-LICENCE
gate added.

EXTENDS p139/licence_law6.py (-> law5 -> law4 -> law3) rather than replacing it. law6's
families, its ISC repair and its scope-preamble gate are correct and reproduce on this
pass's corpus; they are imported and delegated to, so no-regression holds BY
CONSTRUCTION.

WHAT BROKE THIS PASS, measured in the hand on a 10-file corpus (`140-P12` HIT, EIGHTH
consecutive pass in which the instrument the previous pass recommended fails):

  RoadToMythicGlory/lancelot-ai   34,019 B   genuine AGPL-3.0 (11 'affero' hits) -> BESPOKE
  jviars/crewtavo                 34,523 B   genuine AGPL-3.0 (15 'affero' hits) -> BESPOKE
  opencats/OpenCATS               43,229 B   MPL-2.0 + CATS Public License 1.1a  -> BESPOKE

🔴 AND THE DIRECTION OF THE FAILURE IS THE FINDING. law6 resolves EVERY permissive file
in this corpus EXACTLY -- four MIT byte-predictions hit to the byte, Apache-2.0 to +1 (a
trailing blank line, read and cleared). It fails ONLY on the three files whose terms
actually constrain a consultancy: two network-copyleft and one split licence. **The
instrument is precise exactly where the answer does not change the decision, and silent
exactly where it does.** A team reading 'BESPOKE' against an AGPL-3.0 repository does not
know it must not offer it as a hosted service.

1. THE COPYLEFT FAMILIES -- AGPL-3.0, GPL-3.0, LGPL-3.0, MPL-2.0, EPL-2.0, CDDL.
   Detected by TITLE, not by byte count, because the byte counts do not hold: the two
   AGPL files differ by 504 B (one carries the 'How to Apply' appendix, one does not)
   and BOTH are genuine. `140-R1`: for a long-form licence the byte count is not even a
   checksum -- it is a statement about which optional appendix the packager pasted.

2. POSITION, NOT PRECEDENCE (`140-R3`) -- and this is where MY OWN law7 broke, in my
   hand, on its first run, caught by two files I had already read by hand.

   The first draft matched each family's title ANYWHERE in the document and took the
   first family in a hard-coded list (AGPL before GPL, because the AGPL title contains
   the GPL title's words). It reported:

     opencats/OpenCATS          -> AGPL-3.0   WRONG (it is MPL-2.0)
     koosoli/OpenShotDesigner   -> AGPL-3.0   WRONG (it is GPL-3.0)

   🔴 BECAUSE EVERY LONG-FORM COPYLEFT TEXT NAMES ITS OWN SIBLINGS. MPL-2.0 names the
   GNU Affero GPL in its 'Secondary Licenses' definition; GPL-3.0 names the Affero GPL
   in section 13. Measured offsets of the first title match:

     OpenCATS          MPL-2.0 @ 239    GPL @ 2,580   LGPL @ 2,625   AGPL @ 2,681
     OpenShotDesigner  GPL-3.0 @ 142    AGPL @ 29,636 (section 13)   LGPL @ 35,677
     lancelot-ai       AGPL-3.0 @ 0     GPL @ 1,845

   **The operative licence is the one whose title appears EARLIEST. Precedence between
   families is a tie-break for the SAME offset, never a document-level rule.** One
   `min(offset)` replaces the ordered list, and all three files then resolve correctly.
   🔴 The failure was silent: both wrong answers were plausible families, correctly
   spelled, on genuinely copyleft files. Only the hand-read caught it.

3. THE SPLIT-LICENCE GATE -- this pass's structural finding (`140-R2`). A single LICENSE
   file may govern DIFFERENT PARTS OF THE SAME REPOSITORY UNDER DIFFERENT TERMS:

     opencats/OpenCATS  803*  "This application is available under two licenses.
       1) OpenCATS code is under Mozilla Public License 2.0
       2) Original code from the 'CATS Project' circa 2007 is under CATS Public
          License Version 1.1a (a modified Mozilla Public License)"

   This is NOT law6's scope preamble. A scope preamble narrows WHAT ONE GRANT COVERS
   (UVR: code yes, weights no). A split licence applies TWO DIFFERENT GRANTS by
   PROVENANCE OF THE FILE -- and which grant binds a given file is knowable only from
   that file's own Exhibit A notice, never from the LICENSE file. The gate flags it so
   the per-file read is BUDGETED rather than discovered late.

   🔴 THE GATE IS A FLAG, NEVER A DENIAL (`138-R3`), and never a downgrade: MPL-2.0 is
   file-level weak copyleft and is USABLE. The flag says 'the repository is buildable AND
   you owe a per-file provenance read', which is the opposite of the 'NOASSERTION' this
   KB published for three passes.
"""
import re
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                '..', 'p139-mx-stem-gate'))
import licence_law6 as law6  # noqa: E402

# (1) Copyleft / weak-copyleft families, by title. Order matters: AGPL before GPL,
#     because the AGPL title CONTAINS the GPL title's words.
COPYLEFT = [
    ('AGPL-3.0', re.compile(r'GNU\s+AFFERO\s+GENERAL\s+PUBLIC\s+LICENSE', re.I)),
    ('LGPL-3.0', re.compile(r'GNU\s+LESSER\s+GENERAL\s+PUBLIC\s+LICENSE', re.I)),
    ('GPL-3.0',  re.compile(r'GNU\s+GENERAL\s+PUBLIC\s+LICENSE', re.I)),
    ('MPL-2.0',  re.compile(r'Mozilla\s+Public\s+License\s+Version\s+2\.0', re.I)),
    ('EPL-2.0',  re.compile(r'Eclipse\s+Public\s+License\s+-?\s*v?\s*2\.0', re.I)),
    ('CDDL-1.0', re.compile(r'COMMON\s+DEVELOPMENT\s+AND\s+DISTRIBUTION\s+LICENSE', re.I)),
]
# Network-copyleft set: the ones whose obligation is triggered by SERVING, not shipping.
NETWORK_COPYLEFT = {'AGPL-3.0'}
# Tie-break ONLY for an identical offset (longest/most-specific title first).
COPYLEFT_RANK = {n: i for i, (n, _) in enumerate(COPYLEFT)}

# (2) The split-licence gate.
SPLIT = re.compile(
    r'available\s+under\s+(two|three|both|multiple)\s+licen[cs]es?'
    r'|dual[-\s]licen[cs]ed'
    r'|is\s+licen[cs]ed\s+under\s+(?:either|both)'
    r'|\b1\)\s*.{0,80}licen[cs]e.{0,200}\b2\)\s*.{0,80}licen[cs]e',
    re.I | re.S)


def classify(blob: bytes):
    """Returns (class, predicted_bytes_or_None, terms). Delegates to law6 first."""
    text = blob.decode('utf-8', 'replace')
    lic, pred, terms = law6.classify(blob)
    terms = dict(terms or {})

    # Only ever claimed where law6 could not decide. NEVER overrides a resolved class.
    if lic in (None, 'UNKNOWN', 'BESPOKE') or 'MODIFIED' in (lic or ''):
        # `140-R3`: POSITION, not precedence. Every long-form copyleft text names its
        # siblings, so take the family whose title appears EARLIEST in the document.
        hits = []
        for name, rx in COPYLEFT:
            m = rx.search(text)
            if m:
                hits.append((m.start(), COPYLEFT_RANK[name], name))
        if hits:
            hits.sort()
            name = hits[0][2]
            modified = 'MODIFIED' in (lic or '')
            lic = name + (' (MODIFIED)' if modified else '')
            pred = None
            terms['family'] = 'copyleft'
            terms['title_offset'] = hits[0][0]
            if len(hits) > 1:
                terms['siblings_named'] = [h[2] for h in hits[1:]]
            if name in NETWORK_COPYLEFT:
                terms['network_copyleft'] = True
                terms['note'] = ('AGPL: obligation triggers on SERVING over a '
                                 'network, not only on shipping. Do not offer as '
                                 'a hosted service without releasing source.')
            elif name == 'MPL-2.0':
                terms['note'] = ('MPL-2.0: FILE-level weak copyleft. Usable in a '
                                 'commercial engagement; modified MPL files must be '
                                 'published, surrounding code need not be.')
    return lic, pred, terms


def split_flag(text: str):
    """Flag a LICENSE file that governs different parts under different terms."""
    m = SPLIT.search(text)
    return (True, text[m.start():m.start() + 160].replace('\n', ' ')) if m else (False, '')


if __name__ == '__main__':
    print(f"  {'file':<42} {'class':<22} {'bytes':>7}  flags")
    for path in sys.argv[1:]:
        with open(path, 'rb') as fh:
            blob = fh.read()
        lic, pred, terms = classify(blob)
        text = blob.decode('utf-8', 'replace')
        flags = []
        is_split, quote = split_flag(text)
        if is_split:
            flags.append('🔴 SPLIT-LICENCE → per-file provenance read owed')
        if (terms or {}).get('network_copyleft'):
            flags.append('🔴 NETWORK COPYLEFT')
        sf = law6.scope_flag(lic, text)
        if sf and (sf[0] if isinstance(sf, tuple) else sf):
            flags.append('🔴 SCOPE-PREAMBLE')
        if pred is not None:
            d = len(blob) - pred
            flags.append('EXACT' if d == 0 else f'{d:+d} READ IT')
        print(f"  {os.path.basename(path)[:42]:<42} {str(lic):<22} {len(blob):>5} B  "
              + '; '.join(flags))
        if is_split:
            print(f"      ↳ {quote[:150]}")
