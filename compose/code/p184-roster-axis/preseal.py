#!/usr/bin/env python3
"""pass 184 PRE-SEAL -- zero network, run BEFORE the first web search of the pass.

`177-R1` / `Pattern 527` are standing law: A NOMINATION'S DENOMINATOR IS NOT A MEASUREMENT.
`Trend 883`: both halves of a figure must come from the SAME tree.
`Pattern 521`: a pass measures its corpus, then GROWS it, then nominates against the pre-growth
figure -- so every number pass 183's nominations quote is re-derived here, on one tree.

Rules honoured in code:
  167-R5  flatten whitespace before matching a licence string
  48-L3 / 170-R9  case is an axis; probe it explicitly, never a glob
  178-D1  licence bodies are read as BYTES, never as text
  172-R1  never `git blame`; a slug is dated by the earliest `## ... pass N` section
  168-R1  controls are PRINTED, not asserted
  172-R3  read the ROW, never the count
"""
import os, re, json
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
out["bodies_nomination_said"] = 828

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
out["nomination1_said_slugs"] = 4430
out["nomination1_said_slugs_with_lic"] = 3736
out["newest_pass_section"] = max(first.values()) if first else 0

# ------------------------------------------- C. nomination 1's HARVEST population, pre-committed
# The 296 permissive-and-new repositories pass 183 identified and did not read are ALREADY ON DISK
# in orgaxis.json. Freezing them here means "new to this KB" cannot be re-decided once results land.
ox = json.load(open(os.path.join(ROOT, "compose", "code", "p183-org-axis", "orgaxis.json")))
PERMISSIVE = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "ISC", "Unlicense", "CC0-1.0",
              "Zlib", "0BSD", "MIT-0", "BSL-1.0"}
harvest, per_org = [], {}
for org, rec in sorted(ox.items()):
    if str(rec.get("status")) != "200":   # 184-D1: orgaxis.json stores status as a STRING.
        continue                           # `!= 200` silently emptied the whole population.
    news = {i["slug"] for i in rec.get("new", [])}
    pn = [it for it in rec.get("permissive", []) if it["slug"] in news]
    per_org[org] = {"region": rec.get("region"), "count": len(pn)}
    harvest.extend({**it, "org": org, "region": rec.get("region")} for it in pn)
out["harvest_population"] = len(harvest)
out["harvest_by_org"] = per_org
out["harvest_nomination_said"] = 296
out["harvest_already_catalogued_now"] = sum(1 for it in harvest if it["slug"] in cat)
out["harvest_still_absent"] = sum(1 for it in harvest if it["slug"] not in cat)
json.dump(harvest, open(os.path.join(HERE, "harvest_frozen.json"), "w"), indent=1, sort_keys=True)

# ---- the ROSTER rule, pre-committed. The NAMES come from the rosters (post-seal, by necessity),
# ---- but the TRANSFORM is fixed here so candidates cannot be cherry-picked after a 404.
out["roster_rule"] = {
 "sources": ["EBU member list (tech.ebu.ch / ebu.ch members)",
             "ABU (Asia-Pacific Broadcasting Union) member list",
             "NABA (North American Broadcasters Association) member list"],
 "transform": ["take the member's own short name as published on the roster",
               "lowercase it; strip spaces, dots and legal-form suffixes (Trend 879 is DEAD as a "
               "region signal but the suffix is still noise in an ORG NAME)",
               "probe that literal string as a GitHub org via search/repositories org: qualifier",
               "a 422 is NOT evidence of absence (168-R5) -- print the org name"],
 "bar": ">= 20 names generated, >= 90 % resolve (pass 183 guessed 23 and got 73.9 %)",
}

# ------------------------------------------- D. nomination 3: pass 182's band, FOUR scoring rules
# The nomination asserts Pattern 544's repair (byte-length holder + title delta) will lift pass 182's
# 120-body older half by >= 20 points. Before any work: WHAT DID pass 182's scorer ACTUALLY DO?
band_rows = json.load(open(os.path.join(ROOT, "compose", "code", "p182-band-audit", "preseal.json")))
OLD_TITLE = "The MIT License (MIT)"
def predict(blob, holder_in_bytes, title_term, trailing_term):
    txt = blob.decode("utf-8", "replace")
    firstline = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m:
        return None
    rest = m.group(1).strip()
    n = len(rest.encode()) if holder_in_bytes else len(rest)
    v = 1052 + n + (10 * (firstline.strip() == OLD_TITLE) if title_term else 0)
    if trailing_term:
        v -= 1 * (not blob.endswith(b"\n"))
    return v
mit = [r for r in band_rows if r.get("mit_verb")]
band = [r for r in mit if r["bytes"] < 1500]
older = [r for r in band if "p181" not in r["dir"]]
fresh = [r for r in band if "p181" in r["dir"]]
def score(subset, **kw):
    e = s = u = 0
    nonascii_e = nonascii_s = 0
    for r in subset:
        p = os.path.join(ROOT, r["dir"], r["file"])
        if not os.path.exists(p):
            u += 1; continue
        blob = open(p, "rb").read()
        pred = predict(blob, **kw)
        if pred is None:
            u += 1; continue
        s += 1
        hit = (len(blob) == pred)
        e += hit
        m = re.search(r"Copyright \(c\) (.+)", blob.decode("utf-8", "replace"))
        holder = m.group(1).strip() if m else ""
        if len(holder.encode()) != len(holder):
            nonascii_s += 1; nonascii_e += hit
    return {"exact": e, "scoreable": s, "unscoreable": u,
            "rate": round(100 * e / s, 1) if s else None,
            "nonascii_scoreable": nonascii_s, "nonascii_exact": nonascii_e,
            "nonascii_rate": round(100 * nonascii_e / nonascii_s, 1) if nonascii_s else None}
RULES = {
 "P517 as WRITTEN (holder in CHARACTERS, no title term)": dict(holder_in_bytes=False, title_term=False, trailing_term=True),
 "holder in BYTES only":                                  dict(holder_in_bytes=True,  title_term=False, trailing_term=True),
 "P544 (holder in BYTES + title delta)":                   dict(holder_in_bytes=True,  title_term=True,  trailing_term=True),
 "P544 without the trailing-byte term":                    dict(holder_in_bytes=True,  title_term=True,  trailing_term=False),
}
out["band_population"] = {"band": len(band), "older_half": len(older), "fresh_half": len(fresh)}
out["band_scores"] = {name: {"older": score(older, **kw), "band": score(band, **kw)}
                      for name, kw in RULES.items()}
out["band517_source_used_bytes"] = "len(rest.encode())" in open(
    os.path.join(ROOT, "compose", "code", "p182-band-audit", "band517.py")).read()
out["band517_source_used_title_term"] = "first.strip() == OLD" in open(
    os.path.join(ROOT, "compose", "code", "p182-band-audit", "band517.py")).read()

# ------------------------------------------- E. nomination 2: the both-token rows, RE-DERIVED
PERM_TOK = re.compile(r"\b(MIT|Apache-2\.0|BSD-[23]-Clause|ISC|Unlicense|CC0-1\.0|Zlib)\b")
COPY_TOK = re.compile(r"\b(GPL-[23]\.0|AGPL-3\.0|LGPL-[23]\.[01]|MPL-2\.0|EPL-2\.0)\b")
both_rows, both_slugs, copyleft_rows = [], set(), 0
for f in FILES:
    for i, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"), 1):
        if not line.lstrip().startswith("|"):
            continue
        if COPY_TOK.search(line):
            copyleft_rows += 1
            if PERM_TOK.search(line):
                ss = [s.rstrip(".").rstrip("/") for s in SLUG.findall(line)]
                both_rows.append({"file": f, "line": i, "slugs": ss, "text": line.strip()[:400]})
                both_slugs.update(ss)
out["copyleft_token_rows"] = copyleft_rows
out["both_token_rows"] = len(both_rows)
out["both_token_slugs"] = len(both_slugs)
out["nomination2_said_rows"] = 134
out["nomination2_said_slugs"] = 56
out["nomination2_said_copyleft_rows"] = 1974
json.dump(both_rows, open(os.path.join(HERE, "both_token_rows.json"), "w"), indent=1)

# ------------------------------------------- F. nomination 4: the placeholder Apache bodies
APACHE = b"Apache License"
PH_SQ = b"[yyyy] [name of copyright owner]"
PH_CU = b"{yyyy} {name of copyright owner}"
flat = {k: re.sub(rb"\s+", b" ", v) for k, v in blobs.items()}
ap = [k for k, v in flat.items() if APACHE in v and b"Version 2.0" in v]
ph = [k for k in ap if PH_SQ in flat[k] or PH_CU in flat[k]]
out["apache_bodies"] = len(ap)
out["apache_placeholder_bodies"] = len(ph)
out["apache_placeholder_pct"] = round(100 * len(ph) / len(ap), 1) if ap else None
out["nomination4_said"] = {"placeholder": 89, "apache": 279, "pct": 31.9}
json.dump(sorted(ph), open(os.path.join(HERE, "apache_placeholder.json"), "w"), indent=1)

# ------------------------------------------- G. numbering maxima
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

# ------------------------------------------- H. controls, PRINTED (168-R1)
out["control_must_hit_permission_opener"] = sum(1 for v in flat.values() if b"Permission is hereby granted" in v)
out["control_must_miss_both_mit_markers"] = sum(
    1 for v in flat.values() if b"Permission is hereby granted" not in v and b"MIT License" not in v)
out["control_largest_body_bytes"] = max((len(v) for v in blobs.values()), default=0)
out["control_smallest_body_bytes"] = min((len(v) for v in blobs.values()), default=0)

json.dump(out, open(os.path.join(HERE, "preseal.json"), "w"), indent=1, sort_keys=True)

print("=== pass 184 PRE-SEAL (zero network, ONE tree) ===")
print(f"A. licence bodies committed on THIS tree : {out['bodies_on_disk']}   "
      f"(nominations quote 828 -> drift {out['bodies_on_disk']-828:+d})")
print(f"B. catalogued distinct slugs             : {out['catalogued_slugs_distinct']}   "
      f"(nomination 1 says 4,430 -> {out['catalogued_slugs_distinct']-4430:+d})")
print(f"   slugs with URL + licence token        : {out['slugs_with_url_and_licence_token']}   "
      f"(nomination 1 says 3,736 -> {out['slugs_with_url_and_licence_token']-3736:+d})")
print(f"   table rows w/ URL + licence token     : {out['table_rows_with_url_and_licence_token']}"
      f"   [of {out['table_rows_total']} table rows]   newest pass section {out['newest_pass_section']}")
print(f"C. HARVEST population frozen             : {out['harvest_population']} permissive-and-new "
      f"(nomination says 296 -> {out['harvest_population']-296:+d}); "
      f"{out['harvest_already_catalogued_now']} now catalogued, {out['harvest_still_absent']} still absent")
for org, r in sorted(per_org.items(), key=lambda kv: -kv[1]["count"])[:8]:
    print(f"     {org:<16} {r['region']:<14} {r['count']:>3}")
print(f"D. nomination 3 -- pass 182's band: {out['band_population']}")
print(f"   band517.py ALREADY counted the holder in BYTES? {out['band517_source_used_bytes']}")
print(f"   band517.py ALREADY carried a title term?        {out['band517_source_used_title_term']}")
for name, sc in out["band_scores"].items():
    o = sc["older"]
    print(f"   {name:<54} older {o['exact']:>3}/{o['scoreable']:<3} = {o['rate']:>5} %  "
          f"(non-ASCII holder {o['nonascii_exact']}/{o['nonascii_scoreable']})")
print(f"E. nomination 2 -- copyleft-token rows {out['copyleft_token_rows']} (said 1,974); "
      f"both-token rows {out['both_token_rows']} (said 134); distinct slugs {out['both_token_slugs']} (said 56)")
print(f"F. nomination 4 -- Apache-2.0 bodies {out['apache_bodies']} (said 279); "
      f"unfilled placeholder {out['apache_placeholder_bodies']} (said 89) = {out['apache_placeholder_pct']} %")
print(f"G. Pattern max {pmax} / {pcnt} headings; Trend max {tmax} / {tcnt} headings; "
      f"noise next #{out['noise_next']}")
print(f"H. CONTROLS  must-hit permission opener {out['control_must_hit_permission_opener']}; "
      f"must-miss both MIT markers {out['control_must_miss_both_mit_markers']}; "
      f"bytes {out['control_smallest_body_bytes']}..{out['control_largest_body_bytes']}")
