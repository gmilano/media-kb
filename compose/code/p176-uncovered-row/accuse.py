#!/usr/bin/env python3
"""pass 176 -- nomination 1, the ACCUSATION step: does a re-fingerprinted row disagree with the
licence cell this KB publishes for it?

172-R3 warns that this KB's CENSUS is not an oracle for its PROSE. So this does NOT reuse the
census: it reads the licence CELL out of the published table row, the way `make gate` does, and
compares it with the family read from the FILE this pass fetched. Every accusation is printed with
the row, the cell and the file so a human can read it -- an accusation is a thing to CHECK."""
import json, re, os, sys, collections

FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
SLUG = re.compile(r'github\.com/([A-Za-z0-9][-A-Za-z0-9_.]*/[-A-Za-z0-9_.]+?)(?:[)>\s/#?]|$)')

FAM = [("AGPL", r"\bagpl"), ("LGPL", r"\blgpl"), ("GPL", r"\bgpl|general public"),
       ("Apache", r"apache"), ("MIT", r"\bmit\b"), ("BSD", r"\bbsd\b"), ("MPL", r"\bmpl|mozilla"),
       ("EPL", r"\bepl|eclipse"), ("ISC", r"\bisc\b"), ("CC", r"\bcc[\s-]?by|\bcc0\b|creative commons"),
       ("Unlicense", r"unlicense"), ("zlib", r"zlib"), ("PolyForm", r"polyform"),
       ("BUSL", r"\bbusl|business source"), ("SSPL", r"\bsspl"), ("Elastic", r"elastic licen"),
       ("FSL", r"\bfsl\b|functional source"), ("Prosperity", r"prosperity"),
       ("CommonsClause", r"commons clause")]

def fams_of(s):
    s = s.lower()
    return {f for f, p in FAM if re.search(p, s)}

def main():
    recs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "json", "refingerprint.json")))
    extra = {s: (p, b, t) for s, p, b, t in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "reprobe_found.json")))}
    file_fam, gone, nofile = {}, set(), set()
    for r in recs:
        s = r["slug"].lower()
        if r.get("gone"): gone.add(s); continue
        if r["hits"]:
            # 176-D2 / Pattern 516, FIXED pass 178: COPYRIGHT is an ATTRIBUTION file, not a grant
            # file (165-R12). It must rank AFTER every COPYING*/LICEN[CS]E* spelling, or it wins on
            # projects whose grant is named something else -- which is exactly jgm/pandoc, read as
            # MIT from an attribution notice while its GPL-2.0 grant sits in COPYING.md.
            h = sorted(r["hits"], key=lambda x: x["path"].upper().startswith("COPYRIGHT"))[0]
            file_fam[s] = (set(h["fams"]), h["path"], h["bytes"], h["title"])
        elif s in extra:
            p, b, t = extra[s]; file_fam[s] = (fams_of(t) or set(), p, b, t)
        else:
            nofile.add(s)
    # published cells
    cells = collections.defaultdict(list)
    for f in FILES:
        for i, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"), 1):
            if not line.lstrip().startswith("|"): continue
            parts = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(parts) < 2: continue
            ms = SLUG.findall(line)
            if len(set(m.lower() for m in ms)) != 1: continue      # 164-R4: one repo per row only
            slug = ms[0].lower()
            if slug not in file_fam: continue
            for c in parts[1:3]:
                cf = fams_of(c)
                if cf or re.search(r"noassertion|^\?$|unlicensed|no licen|none", c, re.I):
                    cells[slug].append((f, i, c[:110], cf)); break
    acc, agree, nocell = [], 0, 0
    for slug, (ff, path, b, title) in file_fam.items():
        rows = cells.get(slug)
        if not rows: nocell += 1; continue
        for f, i, c, cf in rows:
            if not cf:                       # cell is NOASSERTION / '?' -- not a family claim
                continue
            if ff and not (cf & ff):
                acc.append((slug, f, i, c, sorted(cf), sorted(ff), path, b, title))
            else: agree += 1
    print(f"  absent slugs re-fingerprinted : {len(recs)}")
    print(f"  GONE (ls-remote refused)      : {len(gone)}")
    print(f"  licence FILE found            : {len(file_fam)}")
    print(f"  NO licence file, 31 spellings : {len(nofile)}")
    print(f"  of the file-found, no parsable published licence cell: {nocell}")
    print(f"  cell AGREES with file         : {agree}")
    print(f"\n  ACCUSATIONS (cell disagrees with the file): {len(acc)}")
    for a in acc:
        print(f"   [ACCUSE] {a[0]}\n            {a[1]}:{a[2]}  cell={a[4]} file={a[5]} ({a[6]}, {a[7]} B)")
        print(f"            cell text : {a[3]}")
        print(f"            file title: {a[8][:88]}")
    json.dump([list(a) for a in acc], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "accusations.json"), "w"), indent=1)

main()
