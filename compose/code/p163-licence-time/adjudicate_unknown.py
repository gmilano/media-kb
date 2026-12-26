#!/usr/bin/env python3
"""Pass 163 - adjudicate the UNKNOWN arm.

DEFECT FIX 3, caught by reading output: "488 rows published UNKNOWN" is NOT
"488 rows this KB publishes as unlicensed". The extractor classes a row UNKNOWN
when its licence cell CONTAINS an unknown-marker token, and many such cells
RESOLVE the licence in the same breath -- `**BSD-3-Clause** (reported
NOASSERTION)`, `**ISC** (COPYING, 792 B; API reports NOASSERTION)`. Finding a
licence file for those rows is not a defect; the row already says so.

A defect is only a row that ASSERTS ABSENCE and for which a file exists.
"""
import json, re, sys

ASSERTS_ABSENCE = re.compile(
    r"no licence file|no license file|sin (?:fichero de )?licencia|"
    r"⛔\s*no licence|⛔\s*no license|"
    r"\bno licence\b|\bno license\b|\bunlicensed\b|"
    r"licence file (?:is )?absent|without a licence file", re.I)
RESOLVES = re.compile(
    r"(?<![A-Za-z-])(MIT|Apache-2\.0|BSD-[0-9]|ISC|CC0|Unlicense|Zlib|MPL-2\.0|"
    r"GPL-[0-9]|AGPL-[0-9]|LGPL-[0-9]|EPL-[0-9]|Artistic)(?![A-Za-z])")
BARE_UNKNOWN = re.compile(r"^\s*(`?NOASSERTION`?|\?|unknown)\s*(\(.*\))?\s*$", re.I)

res = json.load(open(sys.argv[1]))
pop = json.load(open(sys.argv[2]))

buckets = {"asserts_absence_FILE_EXISTS": [], "asserts_absence_confirmed": [],
           "bare_unknown_FILE_EXISTS": [], "bare_unknown_no_file": [],
           "already_resolved_FILE_EXISTS": [], "other_FILE_EXISTS": [],
           "other_no_file": []}
for r in res:
    cell = (pop.get(r["repo"], {}).get("cell") or "")
    has = bool(r["files"])
    if ASSERTS_ABSENCE.search(cell):
        buckets["asserts_absence_FILE_EXISTS" if has else "asserts_absence_confirmed"].append(r)
    elif BARE_UNKNOWN.match(cell.strip()):
        buckets["bare_unknown_FILE_EXISTS" if has else "bare_unknown_no_file"].append(r)
    elif RESOLVES.search(cell) and has:
        buckets["already_resolved_FILE_EXISTS"].append(r)
    else:
        buckets["other_FILE_EXISTS" if has else "other_no_file"].append(r)

print(f"  population          : {len(res)}")
for k, v in buckets.items():
    print(f"  {k:<34}: {len(v)}")
print()
print("=== GENUINE DEFECTS: the row asserts ABSENCE and a file EXISTS ===")
for r in sorted(buckets["asserts_absence_FILE_EXISTS"], key=lambda z: z["repo"]):
    f = min(r["files"], key=lambda z: z["spelling_index"])
    cell = pop[r["repo"]]["cell"]
    print(f"  {r['repo']:<46} {f['name']:<14} {f['bytes']:>7}B  [{f['spelling_index']:>2}]")
    print(f"      cell: {cell[:104]}")
json.dump({k: [r["repo"] for r in v] for k, v in buckets.items()},
          open(sys.argv[3], "w"), indent=1)
