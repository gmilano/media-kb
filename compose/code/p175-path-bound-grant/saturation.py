#!/usr/bin/env python3
"""pass 175 -- `make sat`: HAS THE REGIONAL RESEARCH SATURATED?

174-R1 found that a NOMINATION can ask for what the catalogue already holds. This asks the same
question of the mandated REGIONAL SEARCHES, which no pass has ever asked. Each probe is a factual
token drawn from THIS pass's eight web searches -- an instrument number, a date, a figure or a
party -- counted against the eight content files as they stood BEFORE this pass wrote anything.

READ ORDER MATTERS. The 88.9 % figure is only meaningful when this runs BEFORE the pass writes its
sections. Run after, and it returns 27/27 by construction, because the pass has just added the three
missing facts. The published number is the PRE-WRITE one; a later run confirming 27/27 is the tool
working, not a contradiction.

168-R1: the controls are PRINTED. A token absent from the corpus proves nothing unless a token known
to be present registers, and a token known to be absent registers 0."""
import os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
         "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]
corpus = {f: open(os.path.join(ROOT, f), encoding="utf-8", errors="replace").read() for f in FILES}
PROBES = [
 ("EMEA",   "Regulation (EU) 2026/1744 (the Omnibus)",        ["2026/1744"]),
 ("EMEA",   "the 2026-12-02 legacy marking deadline",          ["2026-12-02", "2 December 2026"]),
 ("EMEA",   "Art. 111(4), the article the Omnibus INSERTED",   ["111(4)"]),
 ("EMEA",   "Art. 50 applicable since 2026-08-02",             ["2026-08-02"]),
 ("EMEA",   "EUR 15 million / 3 % turnover exposure",          ["15 million", "15 m", "3 % of worldwide"]),
 ("EMEA",   "the EBU joint letter on the deepfake definition", ["Virkkunen", "VAUNET"]),
 ("EMEA",   "EBU + NVIDIA sovereign AI for public service media", ["sovereign AI", "Ernotte"]),
 ("APAC",   "Korea AI Basic Act in force 2026-01-22",          ["2026-01-22"]),
 ("APAC",   "Japan AI Promotion Act",                          ["AI Promotion Act"]),
 ("APAC",   "India IT Amendment Rules 2026",                   ["IT Rules", "IT Amendment Rules"]),
 ("APAC",   "India's 3-hour takedown window",                  ["3-hour", "three-hour", "3 hour"]),
 ("APAC",   "India's 2-hour window for morphed intimate images", ["2-hour", "two-hour"]),
 ("APAC",   "Section 79 safe harbour made conditional",        ["Section 79", "safe harbour"]),
 ("NA",     "the FCC 2024 AI political-ad proposal, never finalised", ["never finalis", "never finaliz", "not finalis"]),
 ("NA",     "FCC 24-17 / AI voice under the TCPA",             ["24-17", "TCPA"]),
 ("NA",     "NCSL's 31-state count",                           ["31 states"]),
 ("NA",     "California's GenAI provider duty, Aug 2026",       ["AI Transparency Act", "SB 942"]),
 ("NA",     "the 39 % broadcast ownership cap",                ["39 %", "39%", "ownership cap"]),
 ("LATAM",  "Brazil Decree 12.880/2026",                       ["12.880", "12,880"]),
 ("LATAM",  "Brazil Decree 12.975/2026",                       ["12.975", "12,975"]),
 ("LATAM",  "TSE Resolution 23.755/2026",                      ["23.755"]),
 ("LATAM",  "Brazil's general AI Bill 025/2026",               ["025 of 2026", "Bill 025", "PL 025"]),
 ("LATAM",  "named Brazilian broadcaster deployments",          ["Grupo RBS", "CNN Brasil", "TV Record"]),
 ("LATAM",  "Mexico's performer/deepfake amendments",           ["Art. 29", "Article 29"]),
 ("Global", "Reuters Institute Trends & Predictions 2026",      ["Reuters Institute"]),
 ("Global", "under 1 % of news visuals carry C2PA",             ["1 % of news", "fewer than 1%", "less than 1 %"]),
 ("Global", "wiltodelta/remove-ai-watermarks",                  ["remove-ai-watermarks"]),
]
print("— make sat: did this pass's regional research return anything the catalogue lacked? —")
print(f"  corpus: 8 content files, {sum(len(v) for v in corpus.values()):,} chars, read BEFORE this pass wrote\n")
have = absent = 0
by_region = collections.Counter(); new_by_region = collections.Counter()
for region, label, keys in PROBES:
    n = sum(corpus[f].count(k) for f in FILES for k in keys)
    by_region[region] += 1
    if n:
        have += 1; mark = "ALREADY HELD"
    else:
        absent += 1; new_by_region[region] += 1; mark = "🥇 NEW"
    print(f"  [{mark:12s}] {region:6s} {label:52s} {n:5d} hits")
print(f"\n  probes            : {len(PROBES)}")
print(f"  ALREADY in the KB : {have}  ({100*have/len(PROBES):.1f} %)")
print(f"  NEW to the KB     : {absent}  ({100*absent/len(PROBES):.1f} %)")
print(f"  new, by region    : " + (", ".join(f"{k}={v}" for k, v in sorted(new_by_region.items())) or "none"))
print(f"\n  CONTROL +: 'Article 50' -> {sum(corpus[f].count('Article 50') for f in FILES)} hits (must be > 0)")
print(f"  CONTROL -: 'Zarquon Broadcasting Directive' -> "
      f"{sum(corpus[f].count('Zarquon Broadcasting Directive') for f in FILES)} hits (must be 0)")
