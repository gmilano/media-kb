#!/usr/bin/env python3
"""pass 181 / 181-P4: is the CDM-circumvention class catalogued anywhere in this KB -- or did it
enter at pass 180, as a FINDING, one pass before the nomination asked?

176-R2 is closed IN CODE: pass 180's own dated sections are EXCLUDED from their own corpus, so the
pass that discovered the class cannot be counted as evidence the class was already held.
44-R1: `cdm` and `l3` are 3 and 2 characters. The frontier check runs BEFORE the census and both
controls are PRINTED (168-R1).
"""
import os, re, json, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
SEC  = re.compile(r"^##+ .*?\bpass\s+(\d{1,3})\b", re.I)
SLUG = re.compile(r"github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+?)(?=[)\s`,\"'>|\]]|/(?:blob|tree|releases|issues|pull|raw|wiki|commit)\b|$)")
TERMS = ["vinetrimmer", "cdm", "l3", "keybox", "wvd", "pyplayready", "widevineleak", "dumper"]

# ---- the frontier check FIRST (44-R1) ----
print("=== frontier check, BEFORE the census ===")
whole = {f: open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read() for f in FILES}
front = {}
for t in TERMS:
    wb  = sum(len(re.findall(r"\b" + re.escape(t) + r"\b", c, re.I)) for c in whole.values())
    sub = sum(len(re.findall(re.escape(t), c, re.I)) for c in whole.values())
    front[t] = (wb, sub)
    flag = "  <-- CAPTOR" if sub > wb * 1.5 else ""
    print(f"  {t:14s} word-bound {wb:4d}   substring {sub:4d}{flag}")
cap = [t for t in TERMS if front[t][1] > front[t][0] * 1.5]
print(f"  captors excluded from the SUBSTRING census, kept word-bound only: {cap}")

# ---- the census, with pass 180's own sections excluded (176-R2) ----
rows = collections.defaultdict(list)
for f in FILES:
    cur = None
    for i, line in enumerate(open(os.path.join(ROOT, f), encoding="utf-8", errors="replace"), 1):
        m = SEC.match(line)
        if m: cur = int(m.group(1)); continue
        low = line.lower()
        hits = [t for t in TERMS if re.search(r"\b" + re.escape(t) + r"\b", low)]
        if not hits: continue
        slugs = [s.rstrip(".").rstrip("/") for s in SLUG.findall(line)]
        istable = line.lstrip().startswith("|")
        rows[cur].append({"file": f, "line": i, "pass": cur, "terms": hits,
                          "slugs": slugs, "table_row": istable, "text": line.strip()[:150]})

allrows = [r for v in rows.values() for r in v]
pre180  = [r for r in allrows if r["pass"] is not None and r["pass"] < 180]
at180   = [r for r in allrows if r["pass"] == 180]
undated = [r for r in allrows if r["pass"] is None]
print(f"\n=== census: {len(allrows)} lines carry a circumvention term ===")
print(f"  in pass-180 sections (EXCLUDED, 176-R2) : {len(at180)}")
print(f"  in sections of passes 1-179             : {len(pre180)}")
print(f"  outside any dated section (file headers) : {len(undated)}")

def slugs_in(rs, tableonly):
    out = set()
    for r in rs:
        if tableonly and not r["table_row"]: continue
        for s in r["slugs"]: out.add(s.lower())
    return out
pre_rows = slugs_in(pre180, True)
print(f"\n  distinct slugs in CATALOGUE ROWS of passes 1-179 : {len(pre_rows)}   [181-P4 bar: 0-2 = HIT]")
for s in sorted(pre_rows): print(f"     {s}")
print(f"  distinct slugs in catalogue rows at pass 180      : {len(slugs_in(at180, True))}")
for r in pre180:
    print(f"    pass {r['pass']:>3} {r['file']}:{r['line']} {r['terms']} table={r['table_row']} :: {r['text'][:110]!r}")
# 181-D8: the first draft wrote the control patterns as r'\\bwidevine\\b' INSIDE an f-string, so the
# regex saw a literal backslash and the MUST-HIT control returned 0 -- indistinguishable from
# "this KB has never mentioned Widevine", which would have been published as the finding.
# 168-R1 paid for itself a second time in one pass. Built with re.escape and a plain concat.
def wb_count(term):
    pat = r"\b" + re.escape(term) + r"\b"
    return sum(len(re.findall(pat, c, re.I)) for c in whole.values())
print(f"\n  CONTROL + : 'widevine' word-bound = {wb_count('widevine')} (must be > 0)")
print(f"  CONTROL - : 'zarquonkeybox'        = {wb_count('zarquonkeybox')} (must be 0)")
# 181-R2: `l3` is word-bound-CLEAN and still a captor, because this KB's own rule-identifier
# namespace contains `48-L3`. A frontier check on word boundaries cannot see a namespace collision.
print(f"  NAMESPACE CONTROL: occurrences of `48-L3`, a FLEET RULE ID, inside the `l3` hits = "
      f"{wb_count('48-L3')} of {front['l3'][0]}")
json.dump({"frontier": {k: {"word_bound": v[0], "substring": v[1]} for k, v in front.items()},
           "captors": cap, "pre180_rows": pre180, "at180": len(at180),
           "pre180_catalogue_slugs": sorted(pre_rows)},
          open(os.path.join(HERE, "circumvention.json"), "w"), indent=1)
