#!/usr/bin/env python3
"""pass 186 -- `186-F1` CORRECTED. Zero network; every body is committed in ./bodies.

`186-D3`, printed (168-R1): placeability.py v1 recognised TWO boilerplate classes (the GPL's own
FSF copyright line and the Apache appendix) and scored EVERY OTHER read as "names an entity" --
48 of 54 permissive bodies, 88.9 %. Reading the 48 by hand found FOUR more classes it had scored
as successes: an individual person, an anonymous collective ("the software authors", "the project
contributors"), a VENDORED upstream grant ("VideoLAN and librist authors" inside OwnZones/rist-cpp,
which places VideoLAN and not OwnZones), and an EMPTY holder. This is `Trend 909` exactly -- a
residual class named by a classifier whose branches are ordered wrong -- reproduced in the
instrument built to measure a DIFFERENT thing one hour later.

`186-D4`, printed: v1's holder regex was `Copyright\\s*(?:\\(c\\))?\\s*[0-9,\\-\\s]*([^\\n\\r]{2,120})`.
The `\\s` inside the YEAR run matches a NEWLINE, so on `Copyright (c) 2024\\n\\nPermission is hereby
granted...` it walked past the end of the line and returned the first line of the GRANT as the
HOLDER. The body is `dw-innovation/kid2-you-stitch-it-api` and its holder is genuinely EMPTY --
the MIT analogue of the unfilled Apache appendix (`Trend 891`). **A regex that crosses the line it
was written to read does not fail loudly; it returns a plausible wrong answer.** Same class as
`167-R5` and as this pass's own `186-D1`.
"""
import json, os, re
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "harvest_read.json")))

# 186-D4: the year run may NOT contain a newline.
HOLDER = re.compile(rb"Copyright[ \t]*(?:\(c\)|\(C\)|\xc2\xa9)?[ \t]*[0-9,\-]*(?:\xe2\x80\x93)?[0-9,\-]*[ \t]*([^\n\r]{0,120})")
def holder(blob, family=None):
    """186-D5, printed (168-R1): the THIRD wrong answer from the same two lines of code.

    v2 fixed the newline-crossing year run (186-D4) and promptly broke the Apache family: the
    FIRST occurrence of the word `Copyright` in an Apache-2.0 body is the heading of section 2,
    `2. Grant of Copyright License. Subject to the terms and conditions of ...`, so v2 returned
    `License. Subject to the terms and conditions of` as the HOLDER for all six Apache bodies and
    classified them INDIVIDUAL. v1 returned the appendix for the same six and classified them
    BOILERPLATE. **Two versions, two different wrong answers, both plausible on inspection.**
    An Apache-2.0 repository states its own holder in the APPENDIX, which is the LAST occurrence.
    """
    ms = list(HOLDER.finditer(blob))
    if not ms:
        return None
    m = ms[-1] if family == "Apache-2.0" else ms[0]
    return m.group(1).decode("utf-8", "replace").strip().strip(".").strip()

FSF  = re.compile(r"free software foundation", re.I)
APPX = re.compile(r"owner or entity authorized by|name of copyright owner|\[yyyy\]", re.I)
# 186-F2: the UNFILLED TEMPLATE class is NOT Apache-specific. MIT has it too, in two literal
# forms -- the stock `[year] [fullname]` placeholder, and a copyright line with nothing after the
# year at all. Both are counted here as UNFILLED-MIT-TEMPLATE / EMPTY-HOLDER, never as a holder.
MITPH = re.compile(r"^\[year\]\s*\[fullname\]$|^\[fullname\]$|^\[year\]$", re.I)
ANON = re.compile(r"^(the )?(software |project )?(authors|contributors|maintainers)$", re.I)
# an ORGANISATION, decided by READING the body and printed here so the call is auditable (168-R1).
ORGS = {"AudienceProject", "AudienceProject A/S", "travel audience. All rights reserved", "Deutsche Welle", "Edgeware AB", "Edgeware AB, 2021-2022 Agile Content",
        "Edgeware AB, Agile Content 2021-2022", "Grupo Folha", "HBO Code Labs, Inc",
        "Local News Lab @ The Brown Institute", "Nebraska Journalism AI Workshop contributors",
        "Verso Lab LLC", "WarnerMedia Direct, LLC"}
# a grant file VENDORED from upstream places the UPSTREAM, never the repository's owner.
UPSTREAM = {"VideoLAN and librist authors"}

PERMISSIVE = {"MIT", "Apache-2.0", "BSD", "ISC", "Unlicense"}
COPYLEFT   = {"GPL-3.0", "GPL-2.0", "AGPL-3.0", "LGPL", "MPL-2.0"}

def classify(h):
    if h is None:            return "NO-COPYRIGHT-LINE"
    if h == "":              return "EMPTY-HOLDER"
    if FSF.search(h):        return "BOILERPLATE-FSF"
    if APPX.search(h):       return "BOILERPLATE-APACHE-APPENDIX"
    if MITPH.match(h):       return "UNFILLED-MIT-TEMPLATE"
    if h in UPSTREAM:        return "VENDORED-UPSTREAM"
    if ANON.match(h):        return "ANONYMOUS-COLLECTIVE"
    if h in ORGS:            return "ORGANISATION"
    return "INDIVIDUAL"

rows = []
for r in d:
    for hit in r["hits"]:
        if hit["is_notice"] or not hit["family"]:
            continue
        path = os.path.join(HERE, "bodies", r["slug"].replace("/", "__") + "::" + hit["spelling"])
        blob = open(path, "rb").read() if os.path.exists(path) else b""
        h = holder(blob, hit["family"][0])
        rows.append({"slug": r["slug"], "org": r["org"], "family": hit["family"][0],
                     "bytes": hit["bytes"], "holder": h, "class": classify(h),
                     "spelling": hit["spelling"], "stars": r["stars"], "push": r["push"],
                     "desc": r["desc"], "badge": r["badge"]})
        break

print(f"=== {len(rows)} grant files read; CORRECTED taxonomy (186-D3) ===\n")
cnt = Counter(r["class"] for r in rows)
for k, v in cnt.most_common():
    print(f"  {k:<30} {v:>4}")
perm = [r for r in rows if r["family"] in PERMISSIVE]
cl   = [r for r in rows if r["family"] in COPYLEFT]
po   = sum(1 for r in perm if r["class"] == "ORGANISATION")
co   = sum(1 for r in cl   if r["class"] == "ORGANISATION")
print()
print(f"{'population':<28} {'read':>5} {'names an ORGANISATION':>22} {'rate':>8}")
print(f"{'PERMISSIVE families':<28} {len(perm):>5} {po:>22} {100*po/len(perm):>7.1f} %")
print(f"{'COPYLEFT families':<28} {len(cl):>5} {co:>22} {100*co/len(cl) if cl else 0:>7.1f} %")
print(f"{'ALL':<28} {len(rows):>5} {po+co:>22} {100*(po+co)/len(rows):>7.1f} %")
print()
print(f"  v1 claimed {sum(1 for r in perm if r['class'] not in ('BOILERPLATE-FSF','BOILERPLATE-APACHE-APPENDIX'))}"
      f"/{len(perm)} permissive bodies 'name an entity' = "
      f"{100*sum(1 for r in perm if r['class'] not in ('BOILERPLATE-FSF','BOILERPLATE-APACHE-APPENDIX'))/len(perm):.1f} %")
print(f"  v2 measures {po}/{len(perm)} naming an ORGANISATION = {100*po/len(perm):.1f} %   "
      f"-> v1 overstated the channel by {100*sum(1 for r in perm if r['class'] not in ('BOILERPLATE-FSF','BOILERPLATE-APACHE-APPENDIX'))/len(perm) - 100*po/len(perm):.1f} points")
print()
print("=== the classes v1 scored as successes, printed by name (168-R1) ===")
for k in ("INDIVIDUAL", "ANONYMOUS-COLLECTIVE", "VENDORED-UPSTREAM", "EMPTY-HOLDER"):
    sel = [r for r in rows if r["class"] == k]
    print(f"  {k} ({len(sel)}):")
    for r in sel:
        print(f"      {r['slug']:<58} {r['bytes']:>6} B  holder={r['holder']!r}")
print()
print("=== ORGANISATIONS the channel yielded, with the region each one PLACES ===")
byorg = defaultdict(set)
for r in rows:
    if r["class"] == "ORGANISATION":
        byorg[r["org"]].add(r["holder"])
for o in sorted(byorg):
    print(f"  {o:<24} {sorted(byorg[o])}")
json.dump({"rows": rows, "counts": dict(cnt)},
          open(os.path.join(HERE, "placeability2.json"), "w"), indent=1, sort_keys=True)
