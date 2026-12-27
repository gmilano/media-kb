#!/usr/bin/env python3
"""pass 181 -- the successor to `Pattern 529`'s classifier, with the four defects this pass measured
in it FIXED. Each fix is a defect found by running pass 180's committed classifier over a population
wider than the 43 bodies it was validated on.

  181-D4  `Unlicense` was spelled `unrestricted` where the licence says `unencumbered`. The pattern
          could never match ANY Unlicense file. It shipped in a pass that published "0 UNKNOWN over
          43 bodies" -- because none of those 43 was an Unlicense file. 172-R3's sixteenth
          reproduction, and the catalogue was RIGHT about both affected rows.
  181-D2  no `zlib` title pattern at all, so `ErsatzTV/ErsatzTV` returned UNKNOWN against a cell
          this KB publishes as `zlib, LICENSE 863 B` -- with the BYTES agreeing exactly.
  181-D3  the TITLE window is the first 400 characters, a parameter no pass has measured.
          `SkyworkAI/SkyReels-V1` names `Apache License` at char 807. ⚠️ And WIDENING the window is
          the wrong fix: the text above it reads *"In case of any conflict between the two licenses,
          the Tencent Hunyuan Community License Agreement shall govern."* The governing grant is the
          one in the PREAMBLE, not the one in the title.
  181-D5  an INDEX file -- `freetype/freetype`'s `LICENSE.TXT` is titled "FREETYPE LICENSES" and
          points at two others -- is not a grant and must be reported as an index, not UNKNOWN.
"""
import re

TITLE = [("AGPL",      r"GNU AFFERO GENERAL PUBLIC LICENSE"),
         ("LGPL",      r"GNU LESSER GENERAL PUBLIC LICENSE"),
         ("GPL",       r"GNU GENERAL PUBLIC LICENSE"),
         ("MPL",       r"Mozilla Public License"),
         ("Apache",    r"Apache License"),
         ("CC0",       r"CC0 1\.0 Universal"),
         ("CC-BY-NC",  r"Creative Commons Attribution-NonCommercial"),
         ("CC-BY-SA",  r"Creative Commons Attribution-ShareAlike"),
         ("CC-BY",     r"Creative Commons Attribution"),
         # 181-D4: `unencumbered`, the word the licence actually uses.
         ("Unlicense", r"This is free and unencumbered software released into the public domain"),
         ("ISC",       r"ISC License"),
         ("BSD",       r"BSD \d-Clause"),
         ("MIT",       r"(The )?MIT License"),
         ("EUPL",      r"European Union Public Licence"),
         # 181-D2
         ("zlib",      r"zlib License|This software is provided 'as-is', without any express"),
         ("FTL",       r"FREETYPE LICENSES|The FreeType Project LICENSE")]
BODY = [("MIT", r"Permission is hereby granted, free of charge"),
        ("ISC", r"Permission to use, copy, modify, and/or distribute"),
        ("BSD", r"Redistributions of source code must retain"),
        ("Unlicense", r"Anyone is free to copy, modify, publish, use, compile, sell"),
        ("zlib", r"altered source versions must be plainly marked as such")]
# 181-D5: a file that names two or more grants and resolves between them is an INDEX.
INDEX = re.compile(r"\b(two|three|several) (of these )?licen[cs]es\b|choose (between|either)|"
                   r"LICENSES?\b.*\band\b.*\bLICENSE", re.I)
# 181-D3: a preamble that SUBORDINATES whatever follows it.
SUBORD = re.compile(r"in case of any conflict.{0,80}?shall govern|"
                    r"where the .{0,40}licen[cs]e and these terms differ|"
                    r"subject to the .{0,60}Community License Agreement", re.I)

def classify181(raw: bytes, head_chars: int = 400):
    """Returns (family, how, note). `raw` MUST be binary (164-R6 / 178-D1)."""
    txt  = raw.decode("utf-8", "replace")
    head = re.sub(r"\s+", " ", txt.strip()[:head_chars])
    flat = re.sub(r"\s+", " ", txt)
    sub  = SUBORD.search(flat)
    for name, pat in TITLE:
        if re.search(pat, head, re.I):
            return name, "title", ("SUBORDINATED by a preamble" if sub else "")
    if sub:
        return "SUBORDINATED", "preamble", sub.group(0)[:90]
    # 181-D6: the BODY test MUST run before the widened window. The first draft ran the widened
    # TITLE first and refamilied `AOMediaCodec/libavif` (BSD head, `Apache License` at char 7,365)
    # and `TypesettingTools/Aegisub` (BSD head, `MIT License` at char 1,805) -- both MULTI-GRANT
    # files whose OWN grant is the one in the head. Pass 180 had both right. This is 179-D3 and
    # 180-D6 a third time: in a licence classifier the ORDER of the stages is the classifier.
    for name, pat in BODY:
        if re.search(pat, flat, re.I):
            extra = [n for n, pt in TITLE if n != name and re.search(pt, flat, re.I)]
            return name, "body(no title)", (f"ALSO names {'/'.join(extra)} below" if extra else "")
    for name, pat in TITLE:                      # the widened window, reported as such, LAST
        if re.search(pat, flat, re.I):
            if INDEX.search(flat[:600]): return "INDEX", "index file", ""
            return name, f"title beyond {head_chars} ch", ""
    return "UNKNOWN", "none", ""
