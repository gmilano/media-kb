#!/usr/bin/env python3
"""p160 — CONFORMANCE against the Commission's own vendored Annex I part-templates.

Nomination 4 / `160-P4`: do at least 10 of the 85 filers disagree with the vendored template
on COLUMN COUNT or COLUMN ORDER in at least one section? This is the first conformance test
on this plane that needs no regulator and no network -- the templates are vendored under MIT
inside `johnou/dsa-transparency-report-generator` (LICENSE 1,066 B, MIT by GRANT VERB).

`159-R4` constrains the design: 15 of 85 filers LOCALISE their headers, so a column-ORDER
comparison keyed on header text would score a German filing as non-conformant for being in
German. Therefore two separate verdicts, never merged:
  COUNT  -- language-independent, applies to all 85
  ORDER  -- only where the filer's headers are recognisably the template's language
"""
import sys, os, csv, json

TPL = "gen/src/main/resources"
PARTS = {
    "01_report_identification": "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_1_summary.csv",
    "02_categories_names":      "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_2_categories_names.csv",
    "03_member_states_orders":  "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_3_member_states_orders.csv",
    "04_notices":               "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_4_notices.csv",
    "05_own_initiative_illegal":"4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_5_own_initiative_illegal.csv",
    "06_own_initiative_TC":     "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_6_own_initiative_TC.csv",
    "07_appeals_and_recidivism":"4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_7_appeals_and_recidivism.csv",
    "08_automated_means":       "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_8_automated_means.csv",
    "09_human_resources":       "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_9_human_resources.csv",
    "10_AMAR":                  "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_10_AMAR.csv",
    "11_qualitative":           "4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_11_qualitative.csv",
}
root = "corpus/harmonised-reports/extracted"


def header_of(path):
    if not os.path.exists(path):
        return None
    with open(path, newline="", encoding="utf-8-sig", errors="replace") as fh:
        for row in csv.reader(fh):
            if any(c.strip() for c in row):
                return [c.strip() for c in row]
    return None


tpl_hdr = {}
for sec, fn in PARTS.items():
    h = header_of(os.path.join(TPL, fn))
    if h is None:
        print(f"!! template missing for {sec}", file=sys.stderr)
    tpl_hdr[sec] = h

print("=== the Commission's vendored Annex I templates, as columns ===")
for sec in PARTS:
    h = tpl_hdr[sec]
    print(f"  {sec:28} {len(h) if h else 0:2} cols: {', '.join(h)[:96] if h else '(absent)'}")

filers = sorted(d for d in os.listdir(root) if os.path.isdir(os.path.join(root, d)))
count_bad, order_bad, both_ok, order_untestable = set(), set(), set(), set()
detail = {}
for f in filers:
    rec = {}
    for sec in PARTS:
        t = tpl_hdr[sec]
        h = header_of(os.path.join(root, f, sec + ".csv"))
        if t is None or h is None:
            rec[sec] = dict(status="ABSENT")
            continue
        same_count = (len(h) == len(t))
        tl = [c.lower() for c in t]
        hl = [c.lower() for c in h]
        # ORDER is testable only if the filer's header vocabulary overlaps the template's
        overlap = len(set(tl) & set(hl))
        testable = overlap >= max(2, len(tl) // 2)
        same_order = (hl == tl) if testable else None
        rec[sec] = dict(status="OK", tpl_cols=len(t), filer_cols=len(h),
                        same_count=same_count, order_testable=testable,
                        same_order=same_order)
        if not same_count:
            count_bad.add(f)
        if testable and same_order is False:
            order_bad.add(f)
        if not testable:
            order_untestable.add(f)
    detail[f] = rec

disagree = count_bad | order_bad
print(f"\n=== 160-P4: filers disagreeing with the vendored template ===")
print(f"  filers measured                                   : {len(filers)}")
print(f"  disagree on COLUMN COUNT in >=1 section           : {len(count_bad)}")
print(f"  disagree on COLUMN ORDER in >=1 testable section  : {len(order_bad)}")
print(f"  disagree on EITHER (the prediction's metric)      : {len(disagree)}")
print(f"  had >=1 section whose ORDER was untestable (localised headers, 159-R4): {len(order_untestable)}")
print(f"  threshold declared in advance by 160-P4: at least 10")
print(f"  VERDICT on 160-P4: {'CONFIRMED' if len(disagree) >= 10 else 'REFUTED'} ({len(disagree)} of {len(filers)})")

print("\n=== where the disagreement is, by section ===")
h2 = f"{'section':28} {'count-mismatch':>15} {'order-mismatch':>15} {'absent':>7}"
print(h2); print('-' * len(h2))
for sec in PARTS:
    cm = sum(1 for f in filers if detail[f][sec].get("same_count") is False)
    om = sum(1 for f in filers if detail[f][sec].get("same_order") is False)
    ab = sum(1 for f in filers if detail[f][sec]["status"] == "ABSENT")
    print(f"{sec:28} {cm:15} {om:15} {ab:7}")

json.dump(dict(template_headers=tpl_hdr, detail=detail,
               count_bad=sorted(count_bad), order_bad=sorted(order_bad)),
          open("conformance.json", "w"), indent=1)
print("\nwrote conformance.json")
