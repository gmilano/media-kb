#!/usr/bin/env python3
"""pass 177 -- nomination 3: for the 597 slugs with NO grant file at 31 spellings, is this KB's
licence cell a CLAIM or a SILENCE?

172-R3: the census is not an oracle for the prose. So this reads the published CELL out of the
table row, exactly as accuse.py and make gate do, and never the census.
176-R2: a substring match is not a held fact -- every positive family claim is printed in full for
a hand-check, because those are the rows that would be the first real correctness defect.
"""
import json, os, re, collections

FILES = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
         "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SLUG = re.compile(r'github\.com/([A-Za-z0-9][-A-Za-z0-9_.]*/[-A-Za-z0-9_.]+?)(?:[)>\s/#?]|$)')

FAM = [("AGPL", r"\bagpl"), ("LGPL", r"\blgpl"), ("GPL", r"\bgpl|general public"),
       ("Apache", r"apache"), ("MIT", r"\bmit\b"), ("BSD", r"\bbsd\b"), ("MPL", r"\bmpl|mozilla"),
       ("EPL", r"\bepl|eclipse"), ("ISC", r"\bisc\b"), ("CC", r"\bcc[\s-]?by|\bcc0\b|creative commons"),
       ("Unlicense", r"unlicense"), ("zlib", r"zlib"), ("PolyForm", r"polyform"),
       ("BUSL", r"\bbusl|business source"), ("SSPL", r"\bsspl"), ("Elastic", r"elastic licen"),
       ("FSL", r"\bfsl\b|functional source"), ("Prosperity", r"prosperity"),
       ("CommonsClause", r"commons clause"), ("ECL", r"\becl-?2|educational community")]

SILENT = re.compile(r"noassertion|^\s*\??\s*$|^\s*[—–-]+\s*$|unlicensed|no licen|none|unknown|"
                    r"not stated|no file|absent|n/?a", re.I)

def fams_of(s):
    s = s.lower()
    return {f for f, p in FAM if re.search(p, s)}

recs = json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/json/refingerprint.json")))
extra = {s.lower() for s, p, b, t in json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/reprobe_found.json")))}

nofile = []
for r in recs:
    s = r["slug"].lower()
    if r.get("gone") or r["hits"] or s in extra:
        continue
    nofile.append(s)
nofile = set(nofile)
print(f"  population: slugs with NO grant file at 31 spellings = {len(nofile)}")

cells = collections.defaultdict(list)
for f in FILES:
    for i, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"), 1):
        if not line.lstrip().startswith("|"):
            continue
        parts = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(parts) < 2:
            continue
        ms = SLUG.findall(line)
        if len(set(m.lower() for m in ms)) != 1:      # 164-R4: one repo per row
            continue
        slug = ms[0].lower()
        if slug not in nofile:
            continue
        for c in parts[1:4]:
            cf = fams_of(c)
            if cf or SILENT.search(c):
                cells[slug].append((f, i, c[:130], sorted(cf)))
                break

positive, silent, nocell = [], [], []
for s in sorted(nofile):
    rows = cells.get(s)
    if not rows:
        nocell.append(s); continue
    if any(r[3] for r in rows):
        positive.append((s, [r for r in rows if r[3]]))
    else:
        silent.append((s, rows))

print(f"  no parsable licence cell anywhere (ABSENT)      : {len(nocell)}")
print(f"  cell present and SILENT (?, NOASSERTION, dash)  : {len(silent)}")
print(f"  cell makes a POSITIVE licence-family claim      : {len(positive)}")
print(f"  => silent-or-absent total                       : {len(nocell)+len(silent)}")
print(f"\n  bar: >= 400 silent-or-absent  AND  <= 20 positive")
print(f"  result: {len(nocell)+len(silent)} silent-or-absent, {len(positive)} positive\n")
print("  EVERY POSITIVE FAMILY CLAIM OVER A REPO WITH NO GRANT FILE (hand-check these):")
for s, rows in positive:
    for f, i, c, cf in rows:
        print(f"   [{','.join(cf):22}] {s}\n        {f}:{i}  cell: {c}")
json.dump({"nofile": sorted(nofile), "positive": [[s, r] for s, r in positive],
           "silent": [s for s, _ in silent], "nocell": nocell},
          open(os.path.join(HERE, "silence.json"), "w"), indent=1)
