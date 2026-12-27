#!/usr/bin/env python3
"""pass 187 PRE-SEAL -- zero network, run BEFORE the first web search of the pass.

Standing law honoured here IN CODE, not in prose:
  177-R1 / Pattern 527  a nomination's denominator is NOT a measurement -- re-derive it
  Trend 883             both halves of a figure must come from the SAME tree
  Pattern 521           re-derive BEFORE this pass grows the tree, and freeze
  176-R2 / 184-D2       an instrument must not count its OWN pass's output
  167-R5                flatten whitespace before matching a licence grant verb
  Trend 907             the flattened grant verb is NOT a test of licence IDENTITY
  178-D1                licence bodies are read as BYTES, never as text
  186-D1                a series maximum read as ZERO is a broken instrument, not a drift
  186-D4                a `\\s` inside a year run crosses the line it was written to read
  186-D5                the holder of an Apache-2.0 body is in the APPENDIX, the LAST match
  168-R1                controls are PRINTED, not asserted
  Trend 909             a residual class named by a classifier whose branches are ordered wrong

Pass 186's nomination 1 froze EIGHT figures in p186-publication-debt/postgrowth.json AFTER its own
growth. Every one is re-derived below, on one tree, before this pass writes a line of content.
"""
import os, re, json, hashlib
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
LICTOK = re.compile(r"\b(MIT|Apache-2\.0|BSD-[23]-Clause|BSD|GPL-[23]\.0|AGPL-3\.0|LGPL-[23]\.[01]|MPL-2\.0|ISC|Unlicense|CC0-1\.0|CC-BY[A-Z0-9.-]*|NOASSERTION|EPL-2\.0|Zlib|WTFPL|Proprietary)\b")

NOM = json.load(open(os.path.join(ROOT, "compose/code/p186-publication-debt/postgrowth.json")))
out = {"nomination_said": NOM}

# ----------------------------------------------------------- A. the catalogue, ONE tree
cat, with_lic, rows_total, rows_with_both = set(), set(), 0, 0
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

# ----------------------------------------------------------- B. the committed body corpus
bodies = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    if not os.path.basename(dp).startswith(("bodies", "exhibits", "nt_bodies")):
        continue
    for fn in fns:
        p = os.path.join(dp, fn)
        if os.path.isfile(p):
            with open(p, "rb") as fh:
                bodies[os.path.relpath(p, ROOT)] = fh.read()
out["bodies"] = len(bodies)

def candidates(name):
    if "__" in name:
        o, _, r = name.partition("__")
        return [f"{o}/{r}".lower()]
    parts = name.split("_")
    if len(parts) < 2:
        return []
    return [f"{'_'.join(parts[:i])}/{'_'.join(parts[i:])}".lower() for i in range(1, len(parts))]

slug2body, unparsed = {}, []
for rel, blob in bodies.items():
    fn = os.path.basename(rel)
    cands = candidates(fn.split("::")[0])
    if not cands:
        unparsed.append(rel); continue
    hit = next((c for c in cands if c in cat_lower), None)
    key = hit if hit else cands[0]
    # keep the LARGEST body per slug as its representative grant file
    if key not in slug2body or len(blob) > len(bodies[slug2body[key]]):
        slug2body[key] = rel
out["body_slugs_distinct"] = len(slug2body)
out["unpublished_body_slugs"] = sum(1 for k in slug2body if k not in cat_lower)
out["unparseable_filenames"] = unparsed

# ----------------------------------------------------------- C. the three series maxima (186-D1)
def maxseries(path, pat):
    txt = open(os.path.join(ROOT, path), encoding="utf-8", errors="replace").read()
    vals = [int(m) for m in re.findall(pat, txt, re.M)]
    return max(vals) if vals else 0
out["pattern_max_read"] = maxseries("compose/patterns.md", r"^## Pattern (\d+)")
out["trend_max_read"]   = max(maxseries(f, r"Trend (\d+)") for f in FILES)
out["noise_max_read"]   = max(maxseries(f, r"#(\d{3,4})\b") for f in FILES)

# ----------------------------------------------------------- D. holder reader (186-D4 / 186-D5)
HOLDER = re.compile(rb"Copyright[ \t]*(?:\(c\)|\(C\)|\xc2\xa9)?[ \t]*[0-9,\-]*(?:\xe2\x80\x93)?[0-9,\-]*[ \t]*([^\n\r]{0,120})")
FSF  = re.compile(r"free software foundation", re.I)
APPX = re.compile(r"owner or entity authorized by|name of copyright owner|\[yyyy\]", re.I)
MITPH = re.compile(r"^\[year\]\s*\[fullname\]$|^\[fullname\]$|^\[year\]$", re.I)
ANON = re.compile(r"^(the )?(software |project )?(authors|contributors|maintainers)$", re.I)
UPSTREAM = {"videolan and librist authors"}
# ORGANISATION decided by READING the body. Pass 186's hand-read set, carried forward verbatim and
# extended only by hand in this pass; every holder string this instrument meets is PRINTED below so
# the call stays auditable (168-R1). A legal-form suffix makes a holder an ORGANISATION; it does NOT
# make it placeable in a region (Trend 879) -- two different questions, kept apart.
ORGS = {s.lower() for s in {
    "AudienceProject", "AudienceProject A/S", "travel audience. All rights reserved",
    "Deutsche Welle", "Edgeware AB", "Edgeware AB, 2021-2022 Agile Content",
    "Edgeware AB, Agile Content 2021-2022", "Grupo Folha", "HBO Code Labs, Inc",
    "Local News Lab @ The Brown Institute", "Nebraska Journalism AI Workshop contributors",
    "Verso Lab LLC", "WarnerMedia Direct, LLC"}}
ORGSIG = re.compile(r"\b(inc|inc\.|llc|ltd|ltd\.|limited|gmbh|a/?s|ab|aps|bv|b\.v\.|nv|s\.?a\.?s?|sarl|srl|oy|plc|corp|corp\.|corporation|company|foundation|institute|university|universit[ée]|college|school|labs?|laboratory|group|holdings|media|broadcasting|technologies|technology|software|systems|networks|team|project|consortium|association|society|trust|research|studios?|press|news|gazette|tribune|times)\b", re.I)
FAMTOK = [("AGPL-3.0", rb"GNU AFFERO GENERAL PUBLIC LICENSE"), ("GPL-3.0", rb"GNU GENERAL PUBLIC LICENSE"),
          ("LGPL", rb"GNU LESSER GENERAL PUBLIC LICENSE"), ("MPL-2.0", rb"Mozilla Public License"),
          ("Apache-2.0", rb"Apache License"), ("EPL-2.0", rb"Eclipse Public License"),
          ("CC0-1.0", rb"CC0 1\.0"), ("CC-BY", rb"Creative Commons"), ("Unlicense", rb"This is free and unencumbered"),
          ("ISC", rb"ISC License"), ("BSD", rb"Redistributions of source code must retain"),
          ("MIT", rb"to deal in the Software without restriction")]
def family(blob):
    flatb = re.sub(rb"\s+", b" ", blob)
    for name, tok in FAMTOK:
        if re.search(tok, flatb, re.I):
            return name
    return "UNKNOWN"
def holder(blob, fam):
    ms = list(HOLDER.finditer(blob))
    if not ms: return None
    m = ms[-1] if fam == "Apache-2.0" else ms[0]
    return m.group(1).decode("utf-8", "replace").strip().strip(".").strip()
def classify(h):
    if h is None:                      return "NO-COPYRIGHT-LINE"
    if h == "":                        return "EMPTY-HOLDER"
    if FSF.search(h):                  return "BOILERPLATE-FSF"
    if APPX.search(h):                 return "BOILERPLATE-APACHE-APPENDIX"
    if MITPH.match(h):                 return "UNFILLED-MIT-TEMPLATE"
    if h.lower() in UPSTREAM:          return "VENDORED-UPSTREAM"
    if ANON.match(h):                  return "ANONYMOUS-COLLECTIVE"
    if h.lower() in ORGS:              return "ORGANISATION"
    if ORGSIG.search(h):               return "ORGANISATION"
    return "INDIVIDUAL"

COPYLEFT = {"GPL-3.0", "GPL-2.0", "AGPL-3.0", "LGPL", "MPL-2.0"}

# ----------------------------------------------------------- E. nomination 1: region cells >= p185
REGIONS = {"north america", "emea", "apac", "latam", "global"}
PASSHDR = re.compile(r"^#{2,3} .*?\bpass\s*(\d{2,3})\b", re.I)
PASSHDR2 = re.compile(r"^#{2,3} Pass (\d{2,3}) ", re.I)
placed, cur = [], {}
for f in FILES:
    cur_pass = 0
    for ln, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"), 1):
        m = PASSHDR2.match(line) or PASSHDR.match(line)
        if m:
            cur_pass = int(m.group(1))
            continue
        if cur_pass < 185 or not line.lstrip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        regcell = next((c for c in cells if re.sub(r"[^a-z ]", "", c.lower()).strip() in REGIONS), None)
        unpl = any("unplaced" in c.lower() for c in cells)
        ss = [s.rstrip(".").rstrip("/") for s in SLUG.findall(line)]
        if not ss or not (regcell or unpl):
            continue
        placed.append({"file": f, "line": ln, "pass": cur_pass, "slug": ss[0],
                       "region": re.sub(r"[^a-z ]", "", regcell.lower()).strip() if regcell else "UNPLACED"})
seen = set(); uniq_placed = []
for r in placed:
    k = (r["slug"].lower(), r["region"])
    if k in seen: continue
    seen.add(k); uniq_placed.append(r)
for r in uniq_placed:
    rel = slug2body.get(r["slug"].lower())
    if rel is None:
        r.update({"body": None, "family": None, "holder": None, "class": "NO-BODY-ON-DISK"})
        continue
    blob = bodies[rel]
    fam = family(blob); h = holder(blob, fam)
    r.update({"body": rel, "bytes": len(blob), "family": fam, "holder": h, "class": classify(h)})
out["region_cells_since_185"] = uniq_placed
real = [r for r in uniq_placed if r["region"] != "UNPLACED"]
withbody = [r for r in real if r["class"] != "NO-BODY-ON-DISK"]
notorg = [r for r in withbody if r["class"] != "ORGANISATION"]
fsf_cl = [r for r in notorg if r["class"] == "BOILERPLATE-FSF" and r["family"] in COPYLEFT]
out["n1"] = {"region_cells_total": len(uniq_placed), "placed_cells": len(real),
             "placed_with_body_on_disk": len(withbody), "placed_NOT_organisation": len(notorg),
             "placed_FSF_copyleft": len(fsf_cl),
             "by_class": dict(sorted(Counter(r["class"] for r in withbody).items())),
             "by_region": dict(sorted(Counter(r["region"] for r in real).items())),
             "no_body_on_disk": len(real) - len(withbody)}

# ----------------------------------------------------------- F. nomination 3: the publication debt
stars = {}
for dp, dns, fns in os.walk(os.path.join(ROOT, "compose", "code")):
    for fn in fns:
        if not fn.endswith(".json"): continue
        try:
            d = json.load(open(os.path.join(dp, fn), encoding="utf-8", errors="replace"))
        except Exception:
            continue
        def walk(o):
            if isinstance(o, dict):
                s = o.get("slug"); st = o.get("stars")
                if isinstance(s, str) and "/" in s and isinstance(st, int):
                    stars[s.lower()] = max(stars.get(s.lower(), -1), st)
                for v in o.values(): walk(v)
            elif isinstance(o, list):
                for v in o: walk(v)
        walk(d)
unpub = sorted((k for k in slug2body if k not in cat_lower),
               key=lambda k: (-stars.get(k, -1), k))
out["n3"] = {"body_slugs_distinct": len(slug2body), "unpublished": len(unpub),
             "unpublished_rate_pct": round(100*len(unpub)/len(slug2body), 1),
             "with_star_data": sum(1 for k in unpub if k in stars),
             "top100_star_known": sum(1 for k in unpub[:100] if k in stars),
             "top100": unpub[:100]}
fams100 = Counter()
for k in unpub[:100]:
    fams100[family(bodies[slug2body[k]])] += 1
out["n3"]["top100_families"] = dict(sorted(fams100.items()))

# ----------------------------------------------------------- G. nomination 4: the 127 residual
GRANT  = b"to deal in the software without restriction"
APACHE = b"apache license version 2.0, january 2004"
def flat(b): return re.sub(rb"\s+", b" ", b).lower()
pop = {}
for rel, b in bodies.items():
    if os.path.basename(rel).split("::")[-1].startswith("NOTICE"): continue
    fb = flat(b)
    if GRANT not in fb: continue
    if APACHE in fb and len(b) >= 3000: continue          # Pattern 552
    pop[rel] = b
u = {}
for rel, b in pop.items():
    u.setdefault((os.path.basename(rel).split("::")[0], hashlib.sha256(b).hexdigest()), rel)
pop_d = {v: pop[v] for v in u.values()}
OLD_TITLE = "The MIT License (MIT)"
def predict(blob):
    txt = blob.decode("utf-8", "replace")
    fl = next((l for l in txt.splitlines() if l.strip()), "")
    m = re.search(r"Copyright \(c\) (.+)", txt)
    if not m: return None, fl
    hold = m.group(1).strip()
    n = 1052 + len(hold.encode("utf-8"))
    if fl.strip() == OLD_TITLE: n += 10
    if fl.strip().lower().startswith("copyright"): n -= 13
    if not blob.endswith(b"\n"): n -= 1
    return n, fl
resid, exact, unscore = [], 0, 0
for rel, b in pop_d.items():
    n, fl = predict(b)
    if n is None: unscore += 1; continue
    if n == len(b): exact += 1
    else: resid.append((rel, len(b), n, fl))
out["n4"] = {"population_distinct": len(pop_d), "scoreable": len(pop_d)-unscore,
             "exact": exact, "residual": len(resid), "unscoreable": unscore,
             "rate_pct": round(100*exact/(len(pop_d)-unscore), 1)}

# ----------------------------------------------------------- H. nomination 2: the LATAM baseline
LATAM_ORGS = sorted({s.split("/")[0] for s in cat_lower
                     if s.split("/")[0] in {"globocom", "globoi", "folhasp", "caracoltv", "televisa",
                                            "rcnradio", "uol", "terra", "clarin", "grupoabril"}})
out["n2"] = {"latam_orgs_already_catalogued": LATAM_ORGS,
             "catalogued_orgs_total": len({s.split("/")[0] for s in cat_lower})}

# ----------------------------------------------------------- CONTROLS, PRINTED (168-R1)
print("=== CONTROLS (168-R1: printed, never asserted) ===")
print(f"  unparseable body filenames            : {len(unparsed)}  (must be 0; printed if not)")
for x in unparsed: print(f"      UNPARSEABLE: {x}")
print(f"  positive control, a known slug        : bbc/bbc-a11y in catalogue = {'bbc/bbc-a11y' in cat_lower}")
print(f"  must-miss control                     : nosuchorg/nosuchrepo in catalogue = {'nosuchorg/nosuchrepo' in cat_lower}")
print(f"  pass-section parser, sections >= 185  : {len({(r['file'], r['pass']) for r in placed})} file/pass pairs seen")
print(f"  region-cell rows found (pre-dedupe)   : {len(placed)}   deduped: {len(uniq_placed)}")
print(f"  family reader, positive control       : AGPL body -> {family(open(os.path.join(ROOT,'compose/code/p186-publication-debt/bodies/dw-innovation__SPOT::LICENSE'),'rb').read()) if os.path.exists(os.path.join(ROOT,'compose/code/p186-publication-debt/bodies/dw-innovation__SPOT::LICENSE')) else 'FILE ABSENT'}")
print()
print("=== PASS 186's FROZEN DENOMINATORS, RE-DERIVED ON ONE TREE (Pattern 521) ===")
print(f"{'figure':<36} {'nomination said':>16} {'re-derived':>12} {'drift':>8}")
pairs = [("catalogued slugs", "catalogued_slugs", "catalogued_slugs"),
         ("slugs with URL + licence token", "slugs_with_lic", "slugs_with_lic"),
         ("table rows", "table_rows", "table_rows"),
         ("rows with URL + licence token", "rows_with_both", "rows_with_both"),
         ("committed licence bodies", "bodies", "bodies"),
         ("distinct body slugs", "body_slugs_distinct", "body_slugs_distinct"),
         ("unpublished body slugs", "unpublished_body_slugs", "unpublished_body_slugs"),
         ("Pattern max", "pattern_max", "pattern_max_read"),
         ("Trend max", "trend_max", "trend_max_read"),
         ("noise max", "noise_max", "noise_max_read")]
drifts = {}
for label, nk, ok in pairs:
    said, got = NOM.get(nk), out[ok]
    drifts[label] = None if said is None else got - said
    print(f"{label:<36} {str(said):>16} {got:>12} {('%+d' % (got-said)) if said is not None else 'n/a':>8}")
out["drifts"] = drifts
print()
print("=== NOMINATION 1 -- REGION CELLS ATTACHED SINCE PASS 185 ===")
for k, v in out["n1"].items(): print(f"  {k:<32} {v}")
print("\n  holders met, PRINTED so the ORGANISATION call is auditable (168-R1):")
for h, c in Counter((r.get("holder") or "<none>") + "  [" + r["class"] + "]" for r in withbody).most_common():
    print(f"      {c:>3}x  {h}")
print()
print("=== NOMINATION 3 -- THE PUBLICATION DEBT ===")
for k, v in out["n3"].items():
    print(f"  {k:<32} {v if not isinstance(v, list) else str(len(v)) + ' slugs'}")
print(f"  first 10 by star order           : {unpub[:10]}")
print()
print("=== NOMINATION 4 -- THE BYTE SCREEN RESIDUAL ===")
for k, v in out["n4"].items(): print(f"  {k:<32} {v}")
print()
print("=== NOMINATION 2 -- LATAM BASELINE ===")
for k, v in out["n2"].items(): print(f"  {k:<32} {v}")
json.dump(out, open(os.path.join(HERE, "preseal.json"), "w"), indent=1, sort_keys=True, default=str)
print(f"\nwrote {os.path.join(HERE, 'preseal.json')}")
