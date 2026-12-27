#!/usr/bin/env python3
"""pass 180 -- rebuild the denominators nominations 2, 3 and 4 price against. ZERO NETWORK.
Pattern 527: a nomination's figure is not a measurement until this pass has re-derived it."""
import os, re, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]

# ---------------- nomination 2: the sibling population ----------------
print("=" * 78); print("NOMINATION 2 -- how big is the 'resolved to LICENSE-MIT/-APACHE/-CODE' population?")
print("=" * 78)
TARGET = {"LICENSE-MIT", "LICENSE-APACHE", "LICENSE-CODE"}
by_path = collections.Counter(); slugs_at_target = {}
hits_per_slug = collections.Counter(); multi = {}
rf = json.load(open(os.path.join(ROOT, "compose/code/p176-uncovered-row/json/refingerprint.json")))
print(f"  refingerprint.json records           : {len(rf)}")
for r in rf:
    paths = [h["path"] for h in r.get("hits", [])]
    for p in paths: by_path[p] += 1
    hits_per_slug[r["slug"]] = len(paths)
    if len(paths) >= 2: multi[r["slug"]] = paths
    for p in paths:
        if p in TARGET: slugs_at_target.setdefault(r["slug"], []).append(p)
# every other committed verify_new / found artefact that records a cell
extra = {}
for f in glob.glob(os.path.join(ROOT, "compose/code/p*/verify_new.json")) + \
         glob.glob(os.path.join(ROOT, "compose/code/p*/crossprobe*_found.json")) + \
         glob.glob(os.path.join(ROOT, "compose/code/p*/reprobe_found.json")):
    try: d = json.load(open(f))
    except Exception: continue
    recs = d if isinstance(d, list) else d.get("found", []) if isinstance(d, dict) else []
    for r in recs:
        if not isinstance(r, dict): continue
        cell = r.get("cell") or r.get("path")
        s = r.get("slug")
        if cell and s:
            by_path[cell] += 1
            if cell in TARGET: extra.setdefault(s, []).append(cell)
print(f"  slugs resolving to a TARGET cell, refingerprint : {len(slugs_at_target)}")
print(f"  slugs resolving to a TARGET cell, other artefacts: {len(extra)}")
union = set(slugs_at_target) | set(extra)
print(f"  UNION (nomination 2's population)    : {len(union)}")
print(f"  slugs ALREADY recorded with >= 2 grant files in refingerprint : {len(multi)}")
for s, p in list(multi.items())[:12]: print(f"      {s:46s} {p}")
print(f"\n  top resolved cells across all committed artefacts:")
for p, n in by_path.most_common(12): print(f"      {p:24s} {n}")
json.dump({"target_population": sorted(union), "n": len(union),
           "already_multi": multi, "by_path": dict(by_path.most_common())},
          open(os.path.join(HERE, "preseal_n2.json"), "w"), indent=1)

# ---------------- nomination 3: the stem axis ----------------
print()
print("=" * 78); print("NOMINATION 3 -- the stem axis of spellings.py")
print("=" * 78)
import importlib.util
spec = importlib.util.spec_from_file_location("spellings", os.path.join(ROOT, "compose/code/spellings.py"))
sp = importlib.util.module_from_spec(spec); spec.loader.exec_module(sp)
sp.assert_ordering()
print(f"  cells in SPELL                       : {len(sp.SPELL)}  (prose says 135)")
print(f"  STEMS_GRANT {len(sp.STEMS_GRANT)} x EXTS {len(sp.EXTS)} = {len(sp.STEMS_GRANT)*len(sp.EXTS)}"
      f"  + IRREGULAR {len(sp.IRREGULAR)} + STEM_LAST {len(sp.STEM_LAST)}x{len(sp.EXTS)}"
      f" = {len(sp.STEMS_GRANT)*len(sp.EXTS)+len(sp.IRREGULAR)+len(sp.STEM_LAST)*len(sp.EXTS)}")
cand = ["LICENSE-BSD", "LICENCE-MIT", "LICENSE_1_0", "LICENSE.APACHE", "license-apache",
        "COPYING.md", "copying", "Copying", "COPYING.LIB", "LICENSE-APACHE-2.0", "LICENSE.BSD",
        "LICENSE-GPL", "LICENSE.Apache-2.0", "NOTICE", "LICENSES"]
absent = [c for c in cand if c not in set(sp.SPELL)]
print(f"  nomination 3's named candidates      : {len(cand)}")
print(f"  of those ABSENT from the 135 cells   : {len(absent)}")
print(f"      {absent}")
# which stems already appear in THIS KB's own prose as a read path -- zero network evidence
prose = "".join(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read() for f in FILES)
print("  stems named in this KB's OWN prose (a published path is evidence the cell exists):")
for c in cand:
    n = len(re.findall(r"(?<![\w.-])" + re.escape(c) + r"(?![\w-])", prose))
    mark = "ABSENT-from-SPELL" if c in absent else "in SPELL"
    print(f"      {c:22s} prose hits={n:5d}   {mark}")
pop = [r["slug"] for r in rf if not r.get("hits")]
print(f"  'no grant file at any probed cell' population (nomination 3's 780): {len(pop)} of {len(rf)}")
json.dump({"spell_n": len(sp.SPELL), "absent_candidates": absent,
           "nofile_population": len(pop), "refingerprint_n": len(rf)},
          open(os.path.join(HERE, "preseal_n3.json"), "w"), indent=1)

# ---------------- nomination 4: carve-out language already published ----------------
print()
print("=" * 78); print("NOMINATION 4 -- carve-out LANGUAGE already in the eight content files")
print("=" * 78)
TERMS = ["does not apply to", "are the property of", "not licensed for", "trademark of",
         "router, not a grant", "BESPOKE", "theme and related assets"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
REGISTER_START = None
hits = collections.defaultdict(set); term_hits = collections.Counter(); lines_seen = 0
for f in FILES:
    lines = open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read().split("\n")
    # 176-R2: exclude Pattern 524 (the register itself) from its own corpus
    skip = set()
    if f == "compose/patterns.md":
        start = None
        for i, l in enumerate(lines):
            if l.startswith("## Pattern 524"): start = i
            elif start is not None and l.startswith("## Pattern ") and i > start:
                skip = set(range(start, i)); break
        if start is not None and not skip: skip = set(range(start, len(lines)))
        print(f"  excluded Pattern 524's own section from the corpus: {len(skip)} lines")
    for i, l in enumerate(lines):
        if i in skip: continue
        lines_seen += 1
        for t in TERMS:
            if t.lower() in l.lower():
                term_hits[t] += 1
                for s in SLUG.findall(l):
                    hits[s.rstrip('.').rstrip('/')].add(t)
print(f"  lines scanned (register excluded)    : {lines_seen}")
print(f"  term occurrences:")
for t in TERMS: print(f"      {t:28s} {term_hits[t]}")
print(f"  DISTINCT slugs on a line carrying a carve-out term : {len(hits)}  (bar: >= 20)")
for s, t in sorted(hits.items())[:30]: print(f"      {s:50s} {sorted(t)}")
json.dump({"n_slugs": len(hits), "slugs": {k: sorted(v) for k, v in hits.items()},
           "term_hits": dict(term_hits)},
          open(os.path.join(HERE, "preseal_n4.json"), "w"), indent=1)
