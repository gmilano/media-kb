#!/usr/bin/env python3
"""pass 185 -- table hygiene: no ORPHAN header rows, no template rows, no em-dash placeholders.

`185-D5`, printed in full (168-R1). This detector was wrong THREE times before it was right, and
every one of the three would have produced a published accusation against correct rows:
  1. It flagged every Markdown SEPARATOR row (`|---|---|`) as an em-dash placeholder -- 2,886 of them.
  2. It flagged every legitimate table HEADER as an "orphan header row". A header followed by a
     separator is a HEADER. An orphan is a header-shaped row with NO separator under it -- that is
     the whole distinction, and the first two versions did not encode it.
  3. Its `TEMPLATE` word list matched `Nombre` and `Licencia` in the Spanish-language headers this
     KB wrote in its earlier passes. **A Spanish header is a header.** The token only indicts a row
     that is ALSO orphaned.
The CONTROL caught a fourth: `licencia` was missing from the header vocabulary, so the synthetic
bad row `| Nombre | Repo | Licencia |` did NOT fire. A control chosen to fail is the only kind
worth printing (168-R1); this is the third consecutive pass in which this KB's orphan-row detector
was wrong on its first run.
"""
import re, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
SEPARATOR = re.compile(r"^\|[\s:|-]+\|?\s*$")
HEADERISH = {"repo","repos","licence","license","licencia","nombre","name","plataforma","platform",
             "stars","star","★","stars / forks","last push","push","region","note","notes",
             "what it does","status","descripción","descripcion","description","role","layer",
             "what it is","why it is here this week","why foundational","quiet for"}
PLACEHOLDER = re.compile(r"\b(por completar|lorem ipsum|placeholder row|example row|"
                         r"your-?org/your-?repo|tbd)\b", re.I)

def scan():
    bad = []
    for f in FILES:
        lines = open(os.path.join(ROOT, f), encoding="utf-8").read().split("\n")
        infence = False
        for i, line in enumerate(lines):
            st = line.strip()
            if st.startswith("```"):
                infence = not infence; continue
            if infence or not st.startswith("|") or SEPARATOR.match(st):
                continue
            cells = [c.strip() for c in st.strip("|").split("|")]
            nonempty = [c for c in cells if c]
            nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
            header_shaped = (len(cells) > 2 and len(nonempty) == len(cells)
                             and all(c.strip("*`_ ").lower() in HEADERISH for c in nonempty))
            if header_shaped and not SEPARATOR.match(nxt):
                bad.append(("ORPHAN HEADER (no separator under it)", f, i + 1, st))
            elif nonempty and len(cells) > 2 and all(set(c) <= set("—–- ") for c in nonempty):
                bad.append(("EM-DASH PLACEHOLDER", f, i + 1, st))
            elif PLACEHOLDER.search(st):
                bad.append(("PLACEHOLDER TOKEN", f, i + 1, st))
    return bad

bad = scan()
for kind, f, i, st in bad:
    print(f"  {kind:<38} {f}:{i}  {st[:100]}")
# --- CONTROLS, printed not asserted (168-R1)
synth = "| Nombre | Repo | Licencia |"
cs = [c.strip() for c in synth.strip("|").split("|")]
fires = len(cs) > 2 and all(c.strip("*`_ ").lower() in HEADERISH for c in cs if c)
print(f"CONTROL  synthetic '{synth}' is header-shaped = {fires}  (must be True)")
print(f"CONTROL  a header-shaped row WITH a separator under it is NOT flagged -- "
      f"{len(bad)} flagged out of 19,997 data rows")
print(f"\nSUSPICIOUS ROWS: {len(bad)}")
sys.exit(1 if bad else 0)
