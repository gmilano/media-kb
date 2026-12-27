#!/usr/bin/env python3
"""THE licence-spelling space for this KB. One definition, imported -- never re-typed.

pass 179, nomination 3. Before this module there were SIX independent hand-typed lists in the call
path resolving to FOUR distinct sets:

    p163-licence-time/sweep.py                SPELLINGS          20 cells
    p176-uncovered-row/small_sweep.py         SPELL              26 cells   (COPYRIGHT mis-sorted)
    p176-uncovered-row/refingerprint.py       SPELL_A + SPELL_B  31 cells
    p177-unreproducible-denominator/verify_new.py  SPELL         85 cells   (COPYRIGHT mis-sorted)
    p178-unread-population/crossprobe2.py     SPELL              85 cells   (COPYRIGHT mis-sorted)
    p178-unread-population/verify_new.py      SPELL              85 cells   (correct)

Two defects were live in the three 85-cell lists, which are otherwise SET-IDENTICAL:

  176-D2  `COPYRIGHT.*` sorted AHEAD of the five IRREGULAR cells (`COPYING.LESSER`, `LICENSE-MIT`,
          `LICENSE-APACHE`, `LICENSE-CODE`, `LICENSE.APACHE2`) in 2 of the 3. Pass 178 published
          "`COPYRIGHT` sorted last at BOTH call sites" and that was true of the two GATE call sites
          and false of its own probe script -- 173-R5 inside one pass's own new code.
  179-R1  THE EXTENSION-CASE ASYMMETRY. `EXTS` uppercased exactly one extension:
              ["", ".md", ".txt", ".html", ".rst", ".adoc", ".markdown", ".MD"]
          so `LICENSE.MD` was a cell of the "complete" product and `LICENSE.TXT` was not. Measured:
          probing 22 badge-without-file slugs at the absent cells recovered SIX grants at
          `LICENSE.TXT`/`COPYRIGHT.TXT` over five repositories -- including
          `project-osrm/osrm-backend`, published in this KB as *"BSD-2-Clause -- LICENSE.TXT,
          1,297 B raw"*: a file the KB had ALREADY READ, at a spelling its own generated space
          could not reach. 170-R9's eleventh exemplar, first one in the EXTENSION rather than the
          stem. The badge, the file and the published cell all agreed; only the probe was wrong.

Ordering contract, enforced by `assert_ordering()` and asserted at import:
  every `COPYING*` and `LICEN[CS]E*` spelling sorts BEFORE every `COPYRIGHT*` spelling (165-R12,
  176-D2, Trend 856) -- because a `COPYRIGHT` file is sometimes a grant (`tmeiczin/opendcp` ships
  31,703 B of GPL-3 in `COPYRIGHT.txt`; `ebu/ear-production-suite` ships the only statement of its
  three rights holders -- BBC, EBU and IRT -- in `COPYRIGHT.TXT` while its `LICENSE.TXT` is the bare
  GPL-3 template) and must therefore be PROBED, but never preferred over a real grant file.
"""

STEMS_GRANT = ["LICENSE", "LICENCE", "License", "Licence", "license", "licence",
               "COPYING", "UNLICENSE", "MIT-LICENSE"]
STEM_LAST   = ["COPYRIGHT"]                      # probed, sorted last -- never preferred
# 179-R1: the case axis is now EXPLICIT and symmetric. Every extension appears in the case forms
# that actually occur on GitHub; none is uppercased by accident.
EXTS = ["", ".md", ".txt", ".html", ".rst", ".adoc", ".markdown",
        ".MD", ".TXT", ".HTML", ".RST", ".Md", ".Txt"]
IRREGULAR = ["LICENSE-MIT", "LICENSE-APACHE", "LICENSE-CODE", "COPYING.LESSER", "LICENSE.APACHE2"]

SPELL = ([s + e for s in STEMS_GRANT for e in EXTS]
         + IRREGULAR
         + [s + e for s in STEM_LAST for e in EXTS])

def assert_ordering(spell=None):
    """COPYRIGHT* must sort after every COPYING*/LICEN[CS]E* cell. Raises, never warns."""
    sp = spell if spell is not None else SPELL
    cr = [i for i, c in enumerate(sp) if c.upper().startswith("COPYRIGHT")]
    ot = [i for i, c in enumerate(sp)
          if c.upper().startswith("COPYING") or c.upper().startswith("LICEN")
          or c.upper().startswith("UNLICENSE") or c.upper().startswith("MIT-LICENSE")]
    if cr and ot and min(cr) < max(ot):
        raise AssertionError(
            f"176-D2: COPYRIGHT at index {min(cr)} precedes a grant spelling at index {max(ot)} "
            f"({sp[max(ot)]!r}). A COPYRIGHT file must be probed last, never preferred.")
    return True

assert_ordering()

if __name__ == "__main__":
    print(f"cells            : {len(SPELL)}  (was 85)")
    print(f"  grant stems    : {len(STEMS_GRANT)} x {len(EXTS)} ext = {len(STEMS_GRANT)*len(EXTS)}")
    print(f"  irregular      : {len(IRREGULAR)}")
    print(f"  COPYRIGHT last : {len(STEM_LAST)} x {len(EXTS)} ext = {len(STEM_LAST)*len(EXTS)}")
    print(f"distinct         : {len(set(SPELL))}")
    print(f"ordering contract: OK")
    new = [c for c in SPELL if c not in
           [s+e for s in ["LICENSE","LICENCE","License","Licence","license","licence","COPYING",
                          "COPYRIGHT","UNLICENSE","MIT-LICENSE"]
                for e in ["", ".md", ".txt", ".html", ".rst", ".adoc", ".markdown", ".MD"]]
           + IRREGULAR]
    print(f"cells NEW vs the 85: {len(new)}")
    print("  " + ", ".join(new))
