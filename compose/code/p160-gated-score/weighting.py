#!/usr/bin/env python3
"""p160 — does the POSTURE-or-DEGREE answer depend on the WEIGHTING?

`159-R6` is that a rate published without its denominator is unusable. The aggregate gated
rate in `score_gated.py` is dominated by section 03 (member-state orders), which supplies
2,521 of LinkedIn's 3,137 binding rows and 2,828 of Reddit's 3,228. So the aggregate is
very nearly "did you answer section 03", and section 03 is the one section every filer
answers completely.

This instrument recomputes the same scorecard three ways and asks whether `160-P1`'s
verdict is stable under the choice:
  ROW-WEIGHTED      every binding row counts once (what score_gated.py reported)
  SECTION-WEIGHTED  every section with >=1 binding row counts once, unweighted mean
  SECTION-MEDIAN    median of the per-section rates, robust to one dominant section
"""
import sys, os, json, statistics
sys.path.insert(0, '../p159-leafmap')
from census_sections_v3 import scan, LONG, SECTIONS   # noqa: E402

BINDING = {"ALL", "VLOP_ONLY", "PLATFORM", "HOSTING"}
root = 'corpus/harmonised-reports/extracted'
VLOPS = ['linkedin', 'pinterest', 'reddit', 'roblox', 'wikipedia']

rows = {}
for f in VLOPS:
    per = {}
    for s in SECTIONS:
        d = scan(os.path.join(root, f, s + '.csv'), 'LONG' if s in LONG else 'WIDE')
        if not d or d.get('parse') != 'OK':
            continue
        b = sum(1 for r in d['rows'] if r['ap'] in BINDING)
        t = sum(1 for r in d['rows'] if r['ap'] in BINDING and r['supplied'])
        if b:
            per[s] = (t, b)
    rows[f] = per

print("=== the same five filers, weighted three ways ===")
h = f"{'filer':12} {'row-wtd':>9} {'sec-wtd':>9} {'sec-med':>9} {'secs':>5} {'sec03 share of denom':>22}"
print(h); print('-' * len(h))
table = {}
for f in VLOPS:
    per = rows[f]
    tot_b = sum(b for _, b in per.values()); tot_t = sum(t for t, _ in per.values())
    rw = 100.0 * tot_t / tot_b
    secrates = [100.0 * t / b for t, b in per.values()]
    sw = statistics.mean(secrates)
    sm = statistics.median(secrates)
    s3 = per.get('03_member_states_orders', (0, 0))[1]
    share = 100.0 * s3 / tot_b if tot_b else 0
    table[f] = dict(row_weighted=rw, section_weighted=sw, section_median=sm,
                    sections=len(per), sec03_share=share)
    print(f"{f:12} {rw:8.1f}% {sw:8.1f}% {sm:8.1f}% {len(per):5} {share:21.1f}%")

print("\n=== 160-P1 verdict under each weighting (band declared in advance: 25-75 %) ===")
for key, label in (('row_weighted', 'ROW-WEIGHTED'), ('section_weighted', 'SECTION-WEIGHTED'),
                   ('section_median', 'SECTION-MEDIAN')):
    vals = {f: table[f][key] for f in VLOPS}
    band = {f: v for f, v in vals.items() if 25.0 <= v <= 75.0}
    order = ', '.join(f"{f} {v:.1f}%" for f, v in sorted(vals.items(), key=lambda kv: -kv[1]))
    print(f"\n  {label}")
    print(f"    {order}")
    print(f"    in band: {len(band)} -> {', '.join(sorted(band)) if band else '(none)'}"
          f"   => {'TWO POPULATIONS' if not band else 'CONTINUUM'}")

json.dump(table, open('weighting.json', 'w'), indent=1)
print("\nwrote weighting.json")
