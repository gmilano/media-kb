#!/usr/bin/env python3
"""pass 186 PRE-SEAL -- zero network, run BEFORE the first web search of the pass.

Standing law honoured here, in code and not in prose:
  177-R1 / Pattern 527  a nomination's denominator is NOT a measurement -- re-derive it
  Trend 883             both halves of a figure must come from the SAME tree
  Pattern 521           re-derive BEFORE this pass grows the tree, and freeze
  176-R2 / 184-D2       an instrument must not count its OWN pass's output
  167-R5                flatten whitespace before matching a licence grant verb
  Trend 907             the flattened grant verb is NOT a test of licence IDENTITY
  178-D1                licence bodies are read as BYTES, never as text
  170-R9 / 48-L3        case is an axis; probe it, never glob it
  168-R1                controls are PRINTED, not asserted
  185-D2                a filename an instrument cannot parse must be PRINTED, never dropped

Pass 185's nomination 1 prices pass 186's first prediction on SEVEN figures frozen in
p185-corpus-screen/postgrowth.json. Every one of them is re-derived below.
"""
import os, re, json, hashlib
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
LICTOK = re.compile(r"\b(MIT|Apache-2\.0|BSD-[23]-Clause|BSD|GPL-[23]\.0|AGPL-3\.0|LGPL-[23]\.[01]|MPL-2\.0|ISC|Unlicense|CC0-1\.0|CC-BY[A-Z0-9.-]*|NOASSERTION|EPL-2\.0|Zlib|WTFPL|Proprietary)\b")
NOM = {"bodies": 1281, "catalogued_slugs": 4532, "slugs_with_lic": 3838, "table_rows": 23042,
       "unpublished_candidate_bodies": 33, "remainder_unread": 136,
       "pattern_max": 554, "trend_max": 913, "noise_max": 760}
out = {"nomination_said": NOM}

# ------------------------------------------------------------------ A. the catalogue, one tree
cat, cat_lower, rows_total, rows_with_both = set(), set(), 0, 0
with_lic = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        ss = [s.rstrip(".").rstrip("/") for s in SLUG.findall(line)]
        if line.lstrip().startswith("|"):
            rows_total += 1
            if ss and LICTOK.search(line):
                rows_with_both += 1
        if LICTOK.search(line):
            with_lic.update(ss)
        cat.update(ss)
cat_lower = {s.lower() for s in cat}
out["catalogued_slugs"] = len(cat)
out["slugs_with_lic"] = len(cat & with_lic)
out["table_rows"] = rows_total
out["rows_with_both"] = rows_with_both

# ------------------------------------------------------------------ B. the committed body corpus
bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    base = os.path.basename(dp)
    if base.startswith(("bodies", "exhibits", "nt_bodies")):
        for fn in fns:
            p = os.path.join(dp, fn)
            if os.path.isfile(p):
                with open(p, "rb") as fh:
                    bodies[os.path.relpath(p, ROOT)] = fh.read()
out["bodies"] = len(bodies)

# ------------------------------------------------------------------ C. the publication gap
def candidates(name):
    if "__" in name:
        o, _, r = name.partition("__")
        return [f"{o}/{r}".lower()]
    parts = name.split("_")
    if len(parts) < 2:
        return []
    return [f"{'_'.join(parts[:i])}/{'_'.join(parts[i:])}".lower() for i in range(1, len(parts))]

allslugs, unparsed = {}, []
for rel in bodies:
    fn = os.path.basename(rel)
    cands = candidates(fn.split("::")[0])
    if not cands:
        unparsed.append(rel); continue
    hit = next((c for c in cands if c in cat_lower), None)
    key = hit if hit else cands[0]
    allslugs[key] = allslugs.get(key, False) or bool(hit)
out["body_slugs_distinct"] = len(allslugs)
out["body_slugs_unpublished"] = sum(1 for v in allslugs.values() if not v)
out["unparseable_filenames"] = unparsed

# ------------------------------------------------------------------ D. the 33 frozen candidates
froz = json.load(open(os.path.join(ROOT, "compose/code/p185-corpus-screen/unpublished_frozen.json")))
froz = [r for r in froz if isinstance(r, dict) and r.get("slug")]
still, now_published = [], []
for r in froz:
    (now_published if r["slug"].lower() in cat_lower else still).append(r["slug"])
out["frozen_candidate_records"] = len(froz)
out["frozen_still_unpublished"] = len(still)
out["frozen_now_published"] = now_published
out["frozen_still_unpublished_slugs"] = sorted(still)
from collections import Counter
out["frozen_regions"] = dict(sorted(Counter(
    str(r.get("region") or "UNPLACED") for r in froz if r["slug"] in still).items()))
out["frozen_families"] = dict(sorted(Counter(
    str(r.get("read_family") or "UNKNOWN") for r in froz if r["slug"] in still).items()))

# the candidate set pass 185 read, and its publication rate (nomination 1's "36.5 %")
hr = json.load(open(os.path.join(ROOT, "compose/code/p185-corpus-screen/harvest_read.json")))
hr_slugs = set()
if isinstance(hr, dict):
    for k, v in hr.items():
        if isinstance(v, dict) and v.get("slug"): hr_slugs.add(v["slug"])
        elif "/" in str(k): hr_slugs.add(str(k))
elif isinstance(hr, list):
    for v in hr:
        if isinstance(v, dict) and v.get("slug"): hr_slugs.add(v["slug"])
        elif isinstance(v, list) and len(v) > 1 and "/" in str(v[1]): hr_slugs.add(str(v[1]))
        elif isinstance(v, str) and "/" in v: hr_slugs.add(v)
pub = sum(1 for s in hr_slugs if s.lower() in cat_lower)
out["candidate_set_read_p185"] = len(hr_slugs)
out["candidate_set_published"] = pub
out["candidate_set_publication_rate"] = round(100 * pub / len(hr_slugs), 1) if hr_slugs else None

# ------------------------------------------------------------------ E. remainder still unread
rem = json.load(open(os.path.join(ROOT, "compose/code/p185-corpus-screen/remainder_frozen.json")))
rem_slugs = set()
for r in rem:
    if isinstance(r, list) and len(r) > 1: rem_slugs.add(str(r[1]))
    elif isinstance(r, dict) and r.get("slug"): rem_slugs.add(r["slug"])
body_keys = set(allslugs)
out["remainder_total"] = len(rem_slugs)
out["remainder_unread"] = sum(1 for s in rem_slugs if s.lower() not in body_keys)
out["remainder_unpublished"] = sum(1 for s in rem_slugs if s.lower() not in cat_lower)

# ------------------------------------------------------------------ F. MIT population, cleaned
GRANT = b"to deal in the software without restriction"
APACHE = b"apache license"
mit, apache_contam = {}, []
for rel, b in bodies.items():
    if os.path.basename(rel).split("::")[-1].startswith("NOTICE"):
        continue
    flat = re.sub(rb"\s+", b" ", b).lower()
    if GRANT in flat:
        mit[rel] = b
        if APACHE in flat:
            apache_contam.append(rel)
uniq = {}
for rel, b in mit.items():
    uniq.setdefault((os.path.basename(rel).split("::")[0], hashlib.sha256(b).hexdigest()), rel)
out["mit_by_grant_verb"] = len(mit)
out["mit_distinct_repo_content"] = len(uniq)
out["apache_admitted_by_grant_verb"] = len(apache_contam)
distinct = {v: mit[v] for v in uniq.values()}
out["mit_distinct_cleaned"] = sum(
    1 for rel, b in distinct.items() if APACHE not in re.sub(rb"\s+", b" ", b).lower())

# ------------------------------------------------------------------ G. the three series maxima
def maxseries(path, pat):
    # 186-D1, printed (168-R1): the FIRST version of this function omitted re.MULTILINE, so the
    # anchored `^## Pattern (\d+)` matched NOTHING and the Pattern series read as 0 against a
    # nomination that said 554. A series maximum read as ZERO is not a drift, it is a BROKEN
    # INSTRUMENT -- and it would have reset the Pattern series 554 headings below its own floor,
    # re-emitting ids already published. The same class as gaming's noise-series reset.
    vals = [int(m) for m in re.findall(pat, open(os.path.join(ROOT, path), encoding="utf-8", errors="replace").read(), re.M)]
    return max(vals) if vals else 0
out["pattern_max_read"] = maxseries("compose/patterns.md", r"^## Pattern (\d+)")
out["trend_max_read"]   = max(maxseries(f, r"Trend (\d+)") for f in FILES)
out["noise_max_read"]   = max(maxseries(f, r"#(\d{3,4})\b") for f in FILES)

# ------------------------------------------------------------------ CONTROLS, printed (168-R1)
print("=== CONTROLS (168-R1: printed, never asserted) ===")
sample_pub = sorted(k for k, v in allslugs.items() if v)
print(f"  a body-slug that IS catalogued      : {sample_pub[0] if sample_pub else 'NONE'} -> {bool(sample_pub)}  (must be True)")
print(f"  unparseable body filenames          : {len(unparsed)}  (must be 0; printed if not)")
for u in unparsed: print(f"      UNPARSEABLE: {u}")
print(f"  positive control, a known slug      : bbc/bbc-a11y in catalogue = {'bbc/bbc-a11y' in cat_lower}")
print(f"  grant-verb population is NOT clean  : {out['apache_admitted_by_grant_verb']} Apache bodies admitted (Trend 907)")
print()
print("=== NOMINATION 1 DENOMINATORS, RE-DERIVED ON ONE TREE (Pattern 521) ===")
print(f"{'figure':<34} {'nomination said':>16} {'re-derived':>12} {'drift':>8}")
pairs = [("catalogued slugs", "catalogued_slugs"), ("slugs with URL + licence token", "slugs_with_lic"),
         ("table rows", "table_rows"), ("committed licence bodies", "bodies"),
         ("unpublished candidate bodies", "frozen_still_unpublished"),
         ("remainder still unread", "remainder_unread"), ("Pattern max", "pattern_max_read"),
         ("Trend max", "trend_max_read"), ("noise max", "noise_max_read")]
drifts = {}
for label, key in pairs:
    said = NOM.get({"frozen_still_unpublished": "unpublished_candidate_bodies",
                    "remainder_unread": "remainder_unread", "pattern_max_read": "pattern_max",
                    "trend_max_read": "trend_max", "noise_max_read": "noise_max"}.get(key, key))
    got = out[key]
    drifts[label] = got - said
    print(f"{label:<34} {said:>16} {got:>12} {got-said:>+8}")
out["drifts"] = drifts
print()
print("=== THE POPULATION PASS 186 PROPOSES TO PUBLISH ===")
print(f"  frozen candidate records            : {out['frozen_candidate_records']}")
print(f"  still absent from EVERY table       : {out['frozen_still_unpublished']}")
print(f"  by region                           : {out['frozen_regions']}")
print(f"  by licence family (read, not badge) : {out['frozen_families']}")
print(f"  pass-185 candidate set read         : {out['candidate_set_read_p185']}")
print(f"  of those, published                 : {out['candidate_set_published']} = {out['candidate_set_publication_rate']} %")
print(f"  whole body corpus unpublished       : {out['body_slugs_unpublished']} of {out['body_slugs_distinct']}")
print()
print("=== MIT POPULATION (Trend 907) ===")
print(f"  admitted by flattened grant verb    : {out['mit_by_grant_verb']} ({out['mit_distinct_repo_content']} distinct repo+content)")
print(f"  of the distinct, NOT Apache-bearing  : {out['mit_distinct_cleaned']}")
print(f"  Apache bodies the verb admits       : {out['apache_admitted_by_grant_verb']}")
json.dump(out, open(os.path.join(HERE, "preseal.json"), "w"), indent=1, sort_keys=True, default=str)
