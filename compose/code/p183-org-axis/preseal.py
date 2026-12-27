#!/usr/bin/env python3
"""pass 183 PRE-SEAL -- zero network, run before the first web search of the pass.

`177-R1` / `Pattern 527` are standing law: A NOMINATION'S DENOMINATOR IS NOT A MEASUREMENT.
`Trend 883` adds the sharper form: both halves of a figure must come from the SAME tree, or the
figure is a chimera true of no commit at all.

So every number pass 182's four nominations quote is re-derived here, on ONE tree (the working tree
at the seal commit's parent), and frozen to preseal.json inside the seal commit.

Rules honoured in code:
  167-R5  flatten whitespace before matching a licence string
  48-L3 / 170-R9  case is an axis; probe it explicitly, never a glob
  178-D1  licence bodies are read as BYTES, never as text
  172-R1  never `git blame`; a slug is dated by the earliest `## ... pass N` section
  168-R1  controls are PRINTED, not asserted
"""
import os, re, json, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEC  = re.compile(r"^##+ .*?\bpass\s+(\d{1,3})\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
LICTOK = re.compile(r"\b(MIT|Apache-2\.0|BSD-[23]-Clause|BSD|GPL-[23]\.0|AGPL-3\.0|LGPL-[23]\.[01]|MPL-2\.0|ISC|Unlicense|CC0-1\.0|CC-BY[A-Z0-9.-]*|NOASSERTION|EPL-2\.0|Zlib|WTFPL|Proprietary)\b")

out = {}

# ---------------------------------------------------------------- A. the body corpus
bodies = []
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    base = os.path.basename(dp)
    if base.startswith("bodies") or base.startswith("exhibits") or base.startswith("nt_bodies"):
        for fn in fns:
            p = os.path.join(dp, fn)
            if os.path.isfile(p):
                bodies.append(p)
bodies.sort()
blobs = {}
for p in bodies:
    with open(p, "rb") as fh:
        blobs[os.path.relpath(p, ROOT)] = fh.read()
out["bodies_on_disk"] = len(blobs)
out["bodies_nomination_said"] = 721

# ---------------------------------------------------------------- B. the catalogue
first, cat, rows_with_both, rows_total = {}, set(), 0, 0
for f in FILES:
    cur = None
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        m = SEC.match(line)
        if m:
            cur = int(m.group(1)); continue
        ss = [s.rstrip(".").rstrip("/") for s in SLUG.findall(line)]
        if line.lstrip().startswith("|"):
            rows_total += 1
            if ss and LICTOK.search(line):
                rows_with_both += 1
        for s in ss:
            cat.add(s)
            if cur is not None and (s not in first or cur < first[s]):
                first[s] = cur
slugs_with_lic = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        if LICTOK.search(line):
            for s in SLUG.findall(line):
                slugs_with_lic.add(s.rstrip(".").rstrip("/"))
out["catalogued_slugs_distinct"] = len(cat)
out["slugs_with_url_and_licence_token"] = len(slugs_with_lic)
out["table_rows_with_url_and_licence_token"] = rows_with_both
out["table_rows_total"] = rows_total
out["nomination1_said_slugs"] = 3344
out["nomination1_said_rows"] = 5312
out["newest_pass_section"] = max(first.values()) if first else 0

# ---------------------------------------------------------------- C. the ORG axis, pre-committed
# The orgs are named HERE, before any probe, so the list cannot be re-chosen once a result is known.
ORGS = {
 "North America": ["nytimes", "nprorg", "cbcradiocanada", "WarnerBros", "pbs", "voxmedia"],
 "EMEA": ["bbc", "guardian", "ebu", "francetv", "zdf", "yle"],
 "APAC": ["abcnews-au", "nhk", "SBSdev", "naver", "rakuten"],
 "LATAM": ["globocom", "estadao", "lanacion", "grupoabril", "caracoltv", "elpais"],
}
known_owners = {}
for s in cat:
    o = s.split("/")[0]
    known_owners.setdefault(o.lower(), set()).add(s)
out["org_axis_probe_list"] = ORGS
out["org_axis_total_orgs"] = sum(len(v) for v in ORGS.values())
out["orgs_already_represented_in_catalogue"] = {
    r: {o: sorted(known_owners.get(o.lower(), []))[:8] for o in v if o.lower() in known_owners}
    for r, v in ORGS.items()}
out["catalogued_owner_count"] = len(known_owners)

# ---------------------------------------------------------------- D. matcher-string audit (nom. 2)
# Literal strings this KB's own patterns/rules key on, tested against the body corpus.
TESTS = {
 "Copyright (c) ":          b"Copyright (c) ",
 "Copyright (C) ":          b"Copyright (C) ",
 "copyright (c) [any case]": None,          # case-folded, handled below
 "Permission is hereby granted": b"Permission is hereby granted",
 "to deal in the Software without restriction": b"to deal in the Software without restriction",
 "MIT License":             b"MIT License",
 "Apache License":          b"Apache License",
 "GNU GENERAL PUBLIC LICENSE": b"GNU GENERAL PUBLIC LICENSE",
 "LESSER":                  b"LESSER",
 "AFFERO":                  b"AFFERO",
 "unencumbered":            b"unencumbered",
 "All rights reserved":     b"All rights reserved",
 "NonCommercial":           b"NonCommercial",
 "Redistribution and use":  b"Redistribution and use",
 "WITHOUT WARRANTY":        b"WITHOUT WARRANTY",
}
flat = {k: re.sub(rb"\s+", b" ", v) for k, v in blobs.items()}
n = len(flat) or 1
matcher = {}
for name, needle in TESTS.items():
    if needle is None:
        hits = sum(1 for v in flat.values() if b"copyright (c) " in v.lower())
    else:
        hits = sum(1 for v in flat.values() if re.sub(rb"\s+", b" ", needle) in v)
    matcher[name] = {"present": hits, "absent": len(flat) - hits,
                     "absent_pct": round(100 * (len(flat) - hits) / n, 1)}
out["matcher_strings"] = matcher
out["matcher_absent_ge_10pct"] = sorted(k for k, v in matcher.items() if v["absent_pct"] >= 10.0)
out["matcher_absent_majority"] = sorted(k for k, v in matcher.items() if v["absent_pct"] > 50.0)

# ---------------------------------------------------------------- E. numbering maxima
def maxnum(path, pat):
    mx, cnt = 0, 0
    for line in open(os.path.join(ROOT, path), encoding="utf-8", errors="replace"):
        m = re.match(pat, line)
        if m:
            cnt += 1; mx = max(mx, int(m.group(1)))
    return mx, cnt
pmax, pcnt = maxnum("compose/patterns.md", r"^## Pattern (\d+)")
tmax, tcnt = maxnum("intel/trends.md",   r"^## Trend (\d+)")
noise = 0
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        for m in re.finditer(r"`#(\d{2,4})`", line):
            noise = max(noise, int(m.group(1)))
out["pattern_max"], out["pattern_headings"] = pmax, pcnt
out["trend_max"],   out["trend_headings"]   = tmax, tcnt
out["noise_max_in_files"] = noise
out["noise_field_in_rotation_json"] = 198
out["noise_next"] = max(noise, 198) + 1

# ---------------------------------------------------------------- F. controls, PRINTED (168-R1)
out["control_must_hit_permission_opener"] = sum(
    1 for v in flat.values() if b"Permission is hereby granted" in v)
out["control_must_miss_both_mit_markers"] = sum(
    1 for v in flat.values()
    if b"Permission is hereby granted" not in v and b"MIT License" not in v)
out["control_largest_body_bytes"] = max((len(v) for v in blobs.values()), default=0)
out["control_smallest_body_bytes"] = min((len(v) for v in blobs.values()), default=0)

json.dump(out, open(os.path.join(HERE, "preseal.json"), "w"), indent=1, sort_keys=True)

print("=== pass 183 PRE-SEAL (zero network, one tree) ===")
print(f"A. licence bodies committed on THIS tree : {out['bodies_on_disk']}   "
      f"(nominations quote 721 -> drift {out['bodies_on_disk']-721:+d})")
print(f"B. catalogued distinct slugs             : {out['catalogued_slugs_distinct']}")
print(f"   slugs with URL + licence token        : {out['slugs_with_url_and_licence_token']}   "
      f"(nomination 1 says 3,344 -> {out['slugs_with_url_and_licence_token']-3344:+d})")
print(f"   TABLE ROWS with URL + licence token   : {out['table_rows_with_url_and_licence_token']}  "
      f"(nomination 1 says 5,312 -> {out['table_rows_with_url_and_licence_token']-5312:+d})"
      f"   [of {out['table_rows_total']} table rows]")
print(f"   newest pass section seen              : {out['newest_pass_section']}")
print(f"C. ORG axis pre-committed: {out['org_axis_total_orgs']} orgs over 4 regions; "
      f"catalogue holds {out['catalogued_owner_count']} distinct owners")
for r, v in out["orgs_already_represented_in_catalogue"].items():
    print(f"   already represented in {r:<14}: {sorted(v) if v else '(none)'}")
print("D. matcher strings keyed on by this KB's own rules, over the body corpus:")
for k, v in sorted(matcher.items(), key=lambda kv: -kv[1]["absent_pct"]):
    print(f"   {k:<44} absent {v['absent']:>4} / {out['bodies_on_disk']}  ({v['absent_pct']:>5.1f} %)")
print(f"   >= 10 % absent : {len(out['matcher_absent_ge_10pct'])}  {out['matcher_absent_ge_10pct']}")
print(f"   >  50 % absent : {len(out['matcher_absent_majority'])}  {out['matcher_absent_majority']}")
print(f"E. Pattern max {pmax} over {pcnt} headings; Trend max {tmax} over {tcnt} headings; "
      f"noise next #{out['noise_next']} (field 198, files #{noise})")
print(f"F. CONTROLS  must-hit permission opener {out['control_must_hit_permission_opener']}; "
      f"must-miss both MIT markers {out['control_must_miss_both_mit_markers']}; "
      f"bytes {out['control_smallest_body_bytes']}..{out['control_largest_body_bytes']}")
