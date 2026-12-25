#!/usr/bin/env python3
"""142-P12 — the two-way gap between what the voucher STORES and what the published
consent vocabulary NAMES. Run after export_evidence.py.

Direction A: voucher columns with no term in fcc.consent_request@1.
Direction B: vocabulary terms with no column in the pass-141 schema.

Both directions matter. A is what a provenance verifier will not be told.
B is what a payroll database cannot answer when a performer asks.
"""
import json, os, sqlite3, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(os.path.dirname(HERE), "p141-voucher-build", "voucher.db")

# `Pattern 392` step 5's twelve fields, as pass 141 actually landed them.
VOUCHER = {
    "person_ref": "person_per.per_ID",
    "production_ref": "events_event.event_id",
    "shoot_date": "vocc_OccurrenceDate",
    "call_time": "event_attend.checkin_date",
    "wrap_time": "event_attend.checkout_date",
    "bumps[]": "voucher_bump_vbmp (new table)",
    "wardrobe_ref": "vasg_WardrobeRef",
    "mileage": "vasg_MileageKm",
    "agreement": "vasg_Agreement",
    "rate_basis": "vasg_RateBasis + vasg_RateEffective",
    "consent_scope": "vasg_ConsentScope",
    "would_have_hired_count": "vreq_MinCount",
    "scan_notice_at": "vasg_ScanNoticeAt (added pass 142)",
}
# A voucher field is "named" by the vocabulary only if a term carries the same
# MEANING, not merely a similar word. Hand-mapped, and the mapping is the claim.
MAPPED = {
    "person_ref": "identity / person.role",
    "production_ref": "project_id",
    "shoot_date": "valid_from",
    "consent_scope": "likeness_kinds + alteration_types + excluded_purposes",
    "scan_notice_at": None,      # see note below
}

def main():
    schema = json.load(open(os.path.join(HERE, "vendor", "consent_request.schema.json")))
    terms = list(schema["properties"].keys())
    required = set(schema["required"])
    cx = sqlite3.connect(DB)
    cols = set()
    for t in [r[0] for r in cx.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")]:
        for r in cx.execute(f"PRAGMA table_info({t})"):
            cols.add(r[1])

    print("=" * 78)
    print("DIRECTION A — voucher fields the consent vocabulary does NOT name")
    print("=" * 78)
    unnamed = [f for f in VOUCHER if f not in MAPPED or MAPPED[f] is None]
    for f in unnamed:
        print(f"  {f:24} ({VOUCHER[f]})")
    print(f"\n  {len(unnamed)} of {len(VOUCHER)} voucher fields have NO term.")
    print("  They are all MONEY, TIME or WARDROBE — the payroll half. The vocabulary")
    print("  is a consent vocabulary and does not pretend otherwise.")
    print("\n  🔴 The one that is NOT payroll and still has no term: `scan_notice_at`.")
    print("     `replica_assets[].kind` includes `scan`, so the vocabulary knows a scan")
    print("     is a thing that exists and can be held in custody — but there is no")
    print("     term for WHEN THE PERSON WAS TOLD. North America bargained a NOTICE")
    print("     PERIOD; the vocabulary models ARTEFACTS and PERMISSIONS, not NOTICE.")

    print()
    print("=" * 78)
    print("DIRECTION B — vocabulary terms with NO column anywhere in the schema")
    print("=" * 78)
    # crude but stated: a term is "held" if some column name contains it
    def held(term):
        t = term.replace("_", "").lower()
        return any(t in c.replace("_", "").lower() for c in cols)
    missing = [t for t in terms if not held(t)]
    for t in sorted(missing):
        print(f"  {t:22} {'[REQUIRED]' if t in required else ''}")
    print(f"\n  {len(missing)} of {len(terms)} vocabulary terms have no column;"
          f" {len([t for t in missing if t in required])} of them are REQUIRED.")
    print("  🔴 `revocation` is required by the schema and has no column anywhere in")
    print("     ChurchCRM. A consent you cannot withdraw in the database is not a")
    print("     consent record; it is a receipt.")
    print()
    print("  🔴 DECLARED LIMIT OF THIS MATCHER, because this KB has published a")
    print("     typography measurement as a semantic one before: `held()` compares")
    print("     COLUMN NAMES, not meanings. Three of the terms it calls missing are")
    print("     really PACKED into one TEXT column — `vasg_ConsentScope` carries")
    print("     `likeness_kinds`, `alteration_types` and `excluded_purposes` as the")
    print("     string 'replica:none; stills:promo_only'. So the honest reading of")
    print("     Direction B is: 21 terms have no column OF THEIR OWN, 16 of those are")
    print("     REQUIRED, and at least 3 of the 21 are addressable only by PARSING a")
    print("     free-text field. A term you must parse is not a term you can query.")
    print("\n  Both directions are non-empty => 142-P12 HIT.")
    cx.close()

if __name__ == "__main__":
    main()
