#!/usr/bin/env python3
"""pass 181 pre-seal: rebuild the denominators of pass 180's four nominations. ZERO network except
one printed control probe (recorded in preseal_control.json). 177-R1/Pattern 527: a nomination's
denominator is not a measurement.

Three defects the previous pass armed are honoured here:
  180-D1  no `--` before any grep pattern (this script does not shell out to grep at all)
  178-D3  every family/vocabulary term is WORD-BOUND
  167-R5  the grant verb is matched on FLATTENED whitespace, never per line
  180-D6  family by TITLE -- and this script measures what that rule COSTS outside its own population
"""
import os, re, json, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/trends.md", "intel/market.md", "compose/patterns.md"]
BODYDIRS = ["compose/code/p175-path-bound-grant/nt_bodies", "compose/code/p175-path-bound-grant/bodies",
            "compose/code/p180-frozen-oracle/exhibits", "compose/code/p174-absent-exemplar/bodies",
            "compose/code/p179-carve-out/exhibits", "compose/code/p179-carve-out/bodies_new",
            "compose/code/p179-carve-out/bodies_upcase", "compose/code/p176-uncovered-row/exhibits"]

VERB  = re.compile(r"to deal in the Software without restriction", re.I)
TITLE = re.compile(r"\bMIT License\b", re.I)

def flat(raw):                      # 167-R5
    return re.sub(r"\s+", " ", raw.decode("utf-8", "replace"))

# ---------- nomination 3: the MIT-body population ----------
bodies, per = [], {}
for d in BODYDIRS:
    p = os.path.join(ROOT, d); n = t = v = 0
    for f in sorted(os.listdir(p)):
        fp = os.path.join(p, f)
        if not os.path.isfile(fp): continue
        raw = open(fp, "rb").read(); fl = flat(raw)
        is_t = bool(TITLE.search(fl[:400])); is_v = bool(VERB.search(fl))
        n += 1; t += is_t; v += is_v
        if is_v: bodies.append({"dir": d, "file": f, "bytes": len(raw), "titled": is_t})
    per[d] = {"files": n, "mit_by_title": t, "mit_by_verb": v}
tot = sum(x["files"] for x in per.values())
mit_v = sum(1 for b in bodies); mit_t = sum(1 for b in bodies if b["titled"])
untitled = mit_v - mit_t

# ---------- nomination 4: the circumvention vocabulary, with the frontier check FIRST (44-R1) ----------
corpus = {f: open(os.path.join(ROOT, f), encoding="utf-8").read() for f in FILES}
CIRC = ["vinetrimmer", "cdm", "l3", "keybox", "wvd", "pyplayready", "widevineleak", "dumper"]
circ = {}
for term in CIRC:
    wb  = sum(len(re.findall(r"\b" + re.escape(term) + r"\b", c, re.I)) for c in corpus.values())
    sub = sum(len(re.findall(re.escape(term), c, re.I)) for c in corpus.values())
    circ[term] = {"word_bound": wb, "substring": sub, "captor_ratio": (sub / wb) if wb else None}

# ---------- nomination 2: the directory-field vocabulary ----------
DIRTERMS = ["openalternative", "sourceforge", "gitlab.com/explore", "listed as",
            "per the directory", "the directory states", "awesome-selfhosted", "directory states"]
dirf = {t: sum(len(re.findall(re.escape(t), c, re.I)) for c in corpus.values()) for t in DIRTERMS}

out = {"bodies_total": tot, "per_dir": per,
       "mit_by_verb": mit_v, "mit_by_title": mit_t, "mit_verb_without_title": untitled,
       "untitled_share": round(untitled / mit_v, 4) if mit_v else None,
       "nomination3_denominator_claimed": 159,
       "circumvention": circ, "directory_field": dirf,
       "mit_bodies": bodies}
json.dump(out, open(os.path.join(HERE, "preseal.json"), "w"), indent=1)

print(f"bodies committed on disk        : {tot}")
print(f"MIT by GRANT VERB (flattened)   : {mit_v}   [nomination 3 says 159]")
print(f"MIT by TITLE (first 400 chars)  : {mit_t}")
print(f"MIT with verb and NO title line : {untitled}  ({untitled/mit_v:.1%} of the MIT population)")
print("\nper directory:")
for d, x in per.items(): print(f"  {d:52s} {x}")
print("\ncircumvention vocabulary (frontier check BEFORE the census, 44-R1):")
for t, x in circ.items(): print(f"  {t:14s} word-bound={x['word_bound']:4d}  substring={x['substring']:4d}")
print("\ndirectory-field vocabulary:")
for t, n in dirf.items(): print(f"  {t:22s} {n}")
