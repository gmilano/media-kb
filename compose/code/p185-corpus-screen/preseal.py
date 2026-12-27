#!/usr/bin/env python3
"""pass 185 PRE-SEAL -- zero network, run BEFORE the first web search of the pass.

`177-R1` / `Pattern 527` are standing law: A NOMINATION'S DENOMINATOR IS NOT A MEASUREMENT.
`Trend 883`: both halves of a figure must come from the SAME tree.
`Pattern 521`: a pass measures its corpus, then GROWS it, then nominates against the pre-growth
figure -- so every number pass 184's nominations quote is re-derived here, on ONE tree.
`176-R2` / `184-D2`: an instrument must not count its OWN pass's output. Scoped to prior passes.

Rules honoured in code:
  167-R5  flatten whitespace before matching a licence grant string
  48-L3 / 170-R9  case is an axis; probe it explicitly, never a glob
  178-D1  licence bodies are read as BYTES, never as text
  168-R1  controls are PRINTED, not asserted
  172-R3  read the ROW, never the count
"""
import os, re, json, glob
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEC  = re.compile(r"^##+ .*?\bpass\s+(\d{1,3})\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
LICTOK = re.compile(r"\b(MIT|Apache-2\.0|BSD-[23]-Clause|BSD|GPL-[23]\.0|AGPL-3\.0|LGPL-[23]\.[01]|MPL-2\.0|ISC|Unlicense|CC0-1\.0|CC-BY[A-Z0-9.-]*|NOASSERTION|EPL-2\.0|Zlib|WTFPL|Proprietary)\b")
out = {}

# ---------------------------------------------------------------- A. the body corpus
bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    base = os.path.basename(dp)
    if base.startswith("bodies") or base.startswith("exhibits") or base.startswith("nt_bodies"):
        for fn in fns:
            p = os.path.join(dp, fn)
            if os.path.isfile(p):
                with open(p, "rb") as fh:
                    bodies[os.path.relpath(p, ROOT)] = fh.read()
out["bodies_on_disk"] = len(bodies)
out["bodies_nomination_said"] = 1188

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
with_lic = set()
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        if LICTOK.search(line):
            for s in SLUG.findall(line):
                with_lic.add(s.rstrip(".").rstrip("/"))
out["catalogued_slugs_distinct"] = len(cat)
out["slugs_with_url_and_licence_token"] = len(cat & with_lic)
out["table_rows_total"] = rows_total
out["table_rows_with_url_and_licence_token"] = rows_with_both
out["nomination1_said"] = {"slugs": 4497, "slugs_with_lic": 3803, "rows": 22912, "bodies": 1188}

# ---------------------------------------------------------------- C. the MIT body population
# 185-P2 bar is priced on "all committed MIT bodies". Define MIT by the GRANT VERB, flattened
# (167-R5), never by filename or badge.
GRANT = b"to deal in the software without restriction"
mit = {}
for rel, b in bodies.items():
    if os.path.basename(rel).split("::")[-1].startswith("NOTICE"):
        continue
    flat = re.sub(rb"\s+", b" ", b).lower()
    if GRANT in flat:
        mit[rel] = b
out["mit_bodies_total"] = len(mit)
# de-duplicate by (org/repo, bytes, sha-ish) -- the SAME body is fetched by several passes
import hashlib
uniq = {}
for rel, b in mit.items():
    key = (os.path.basename(rel).split("::")[0], hashlib.sha256(b).hexdigest())
    uniq.setdefault(key, rel)
out["mit_bodies_distinct_repo_content"] = len(uniq)

OLD_TITLE = "The MIT License (MIT)"
def predict(blob, titleless=True):
    txt = blob.decode("utf-8", "replace")
    fl = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m:
        return None, fl, None
    v = 1052 + len(m.group(1).strip().encode())
    if fl.strip() == OLD_TITLE:
        v += 10
    elif titleless and fl.strip().lower().startswith("copyright"):
        v -= 13
    if not blob.endswith(b"\n"):
        v -= 1
    return v, fl, m.group(1).strip()

for label, tl in (("P544 (no titleless term)", False), ("P547 (+ titleless term)", True)):
    for popname, pop in (("all", mit), ("distinct", {v: mit[v] for v in uniq.values()})):
        e = s = u = 0
        for rel, b in pop.items():
            p, fl, h = predict(b, tl)
            if p is None:
                u += 1; continue
            s += 1; e += (len(b) == p)
        out.setdefault("screen_scores", {})[f"{label} :: {popname}"] = {
            "exact": e, "scoreable": s, "unscoreable": u,
            "rate": round(100 * e / s, 1) if s else None}

# residual decomposition on the DISTINCT population (the sealed bar's second clause)
CANON = {"MIT License", "The MIT License (MIT)", "The MIT License", "MIT LICENSE", ""}
causes = defaultdict(int)
for rel in uniq.values():
    b = mit[rel]
    p, fl, holder = predict(b, True)
    if p is None or len(b) == p:
        continue
    txt = b.decode("utf-8", "replace")
    d = len(b) - p
    bytechar = len(holder.encode()) - len(holder)
    ncopy = len(re.findall(r"Copyright \(c\)", txt, re.I))
    if bytechar and abs(d) == abs(bytechar):
        causes["byte/character difference in the holder"] += 1
    elif ncopy > 1:
        causes["a SECOND copyright line"] += 1
    elif fl.strip() not in CANON:
        causes["a non-canonical TITLE line"] += 1
    elif "\\\"" in txt or "\\n" in txt:
        causes["literal backslash escapes in the body"] += 1
    elif "  " in txt.replace("\n", " ").strip():
        causes["double spaces / reflowed whitespace"] += 1
    elif not re.search(r"THE SOFTWARE IS PROVIDED \"AS IS\"", txt, re.I):
        causes["a MODIFIED template (warranty clause altered)"] += 1
    else:
        causes["unexplained residual"] += 1
out["residual_causes_distinct"] = dict(causes)
out["residual_total_distinct"] = sum(causes.values())

# ---------------------------------------------------------------- D. the harvest remainder
# nomination 1: "read 60 of the remaining 196". Re-derive the remainder on THIS tree.
hv = json.load(open(os.path.join(ROOT, "compose", "code", "p184-roster-axis", "harvest_frozen.json")))
hv_list = hv if isinstance(hv, list) else hv.get("repos", list(hv.values()))
def slug_of(r):
    if isinstance(r, str): return r
    for k in ("full_name", "slug", "nameWithOwner", "repo"):
        if k in r: return r[k]
    return None
frozen = [s for s in (slug_of(r) for r in hv_list) if s]
out["harvest_frozen_population"] = len(frozen)
out["harvest_frozen_already_catalogued_now"] = len([s for s in frozen if s in cat])
out["harvest_frozen_still_absent"] = len([s for s in frozen if s not in cat])
out["nomination1_said_remaining"] = 196

# ---------------------------------------------------------------- E. the correction marker
# nomination 4: "introducing a single literal marker token drops the accusation count by >= 15 %".
# 184-D2: scope to PRIOR passes only. The marker does not exist yet -> baseline only.
out["marker_token_present_anywhere"] = sum(
    1 for f in FILES
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace")
    if "CORRECTION-OF-OWN-RECORD" in line)

# ---------------------------------------------------------------- F. series maxima
def maxhead(path, pat):
    mx = 0
    for line in open(os.path.join(ROOT, path), encoding="utf-8", errors="replace"):
        m = re.match(pat, line)
        if m:
            mx = max(mx, int(m.group(1)))
    return mx
out["pattern_max"] = maxhead("compose/patterns.md", r"^## Pattern (\d+)")
out["trend_max"] = maxhead("intel/trends.md", r"^## Trend (\d+)")
nz = 0
for f in FILES:
    for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"):
        for m in re.finditer(r"#(\d{1,4})\b", line):
            nz = max(nz, int(m.group(1)))
out["noise_max_in_files"] = nz
out["noise_field_in_rotation_json"] = 198
out["newest_pass_section"] = max(
    (int(m.group(1)) for f in FILES
     for line in open(os.path.join(ROOT, f), encoding="utf-8", errors="replace")
     if (m := SEC.match(line))), default=0)

# ---------------------------------------------------------------- G. CONTROLS, printed (168-R1)
out["control_smallest_mit_body_bytes"] = min(len(b) for b in mit.values()) if mit else None
out["control_largest_mit_body_bytes"] = max(len(b) for b in mit.values()) if mit else None
out["control_must_miss_grant_verb"] = len(bodies) - len(mit)
out["control_bodies_named_NOTICE"] = sum(
    1 for rel in bodies if os.path.basename(rel).split("::")[-1].startswith("NOTICE"))

json.dump(out, open(os.path.join(HERE, "preseal.json"), "w"), indent=1, sort_keys=True)
for k in sorted(out):
    print(f"{k} = {json.dumps(out[k], sort_keys=True)}")
