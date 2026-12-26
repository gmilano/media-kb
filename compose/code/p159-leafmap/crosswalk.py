#!/usr/bin/env python3
"""p159 — the cross-jurisdiction leaf map: Implementing Reg. (EU) 2024/2835's 11 sections
against the Information Distribution Platform Act's 42 Article 28 leaves.

Sealed constraint for this pass: NO word matching. `147-R4` bans case-insensitive substring
greps as evidence, and the EU section names and the Japanese leaves are translations of
different statutes, so a title match would manufacture correspondences. Every pair below
names the EU TABLE NUMBER and the Japanese LEAF KEY, and is justified by the indicator the
two instruments actually ask for. Leaf keys come from `../p155-article28/schema_art28.py`
at revision v2026 and are asserted against it, so a renamed leaf breaks this file loudly.

Strength: STRONG  = the same figure, asked the same way.
          MEDIUM  = the same subject matter, different cut or different speech act.
Unmapped leaves are listed, not silently dropped.
"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p155-article28"))
import schema_art28 as S

EU = {
    "01": "report_identification", "02": "categories_names", "03": "member_states_orders",
    "04": "notices", "05": "own_initiative_illegal", "06": "own_initiative_TC",
    "07": "appeals_and_recidivism", "08": "automated_means", "09": "human_resources",
    "10": "AMAR", "11": "qualitative",
}

MAP = {
 "02": ("MEDIUM", ["art26p3_newly_covered_information_types"],
        "EU 02 is the category TAXONOMY the filer used; Japan's only taxonomy leaf is the "
        "Art. 26(3) list of newly covered information types. Same object, one is a census "
        "and one is a delta."),
 "03": ("STRONG", ["public_authority_requests_count", "public_authority_taken_and_not_taken_count",
                   "court_orders_count", "court_orders_taken_and_not_taken_count"],
        "Orders from Member State authorities (EU) vs requests from public authorities and "
        "court orders (JP). Japan splits authority from court; the EU table splits by Member "
        "State. Both report received and acted-upon."),
 "04": ("STRONG", ["requests_received_count", "user_reported_taken_and_not_taken_count",
                   "art25p1i1_notified_count", "art25p1i2_notified_count"],
        "DSA Art. 16 notices vs Art. 23 receipt of requests. Both count third-party reports "
        "and the action taken on them."),
 "05": ("STRONG", ["self_detected_taken_count"],
        "Own-initiative measures against illegal content (EU) vs self-detected takedowns (JP)."),
 "06": ("MEDIUM", ["service_suspension_count", "total_senders_or_suspended_senders_and_method"],
        "EU 06 is own-initiative enforcement of the provider's OWN terms; Japan has no "
        "terms-and-conditions limb, and the nearest reported fact is account/service "
        "suspension. Subject matter overlaps; the legal trigger does not."),
 "07": ("STRONG", ["takedown_appeals_count", "takedown_reversed_on_appeal_count",
                   "suspension_appeals_count", "suspension_reversed_on_appeal_count"],
        "Internal complaints and their outcomes. Note the EU also asks for RECIDIVISM, for "
        "which Japan has no leaf at all."),
 "08": ("STRONG", ["ai_assisted_takedown_count", "ai_assisted_service_suspension_count",
                   "takedown_appeals_against_ai_count", "takedown_reversed_on_appeal_ai_count",
                   "suspension_appeals_against_ai_count", "suspension_reversed_on_appeal_ai_count"],
        "The automated-means limb. The DENSEST correspondence in the whole map: six Japanese "
        "leaves against one EU table, and both instruments ask the same two questions — how "
        "many measures were machine-made, and how many of those were overturned."),
 "09": ("STRONG", ["specialists_expertise_and_training",
                   "japanese_reading_reviewers_count_and_training",
                   "staffing_and_technical_measures_description"],
        "Human resources for moderation. Japan's cut is NARROWER and language-specific — "
        "reviewers who read Japanese — where the EU asks for linguistic expertise per "
        "official language of the Union."),
 "11": ("MEDIUM", ["eval_art22p1_request_method", "eval_art25_infringing_takedown_status",
                   "eval_reasons_are_individual_and_specific",
                   "eval_japan_user_staffing_and_technical_measures",
                   "eval_art26p1_published_criteria_content",
                   "eval_japan_user_takedown_status_excl_item2",
                   "eval_information_circulation_status",
                   "evaluation_criteria_and_changes_with_reasons"],
        "Both are free text, but the SPEECH ACT differs: EU 11 is a DESCRIPTION of measures, "
        "Japan item 5 is a SELF-ASSESSMENT (評価) of the filer's own performance against the "
        "preceding items. A description does not satisfy an assessment."),
}
NO_JP = {"01": "Report identification is metadata, not a reported matter under Art. 28.",
         "10": "Average monthly active recipients has NO Japanese counterpart: the Act's "
               "designation threshold is set by ordinance, not self-reported annually."}


def main():
    items = S.items_for("v2026")
    all_leaves = [l for it in items for l in it["leaves"]]
    assert len(all_leaves) == 42, f"expected 42 leaves, schema gives {len(all_leaves)}"
    leafset = set(all_leaves)
    assert len(leafset) == 42, "duplicate leaf key in schema"

    mapped, rows = {}, []
    for sec, (strength, leaves, why) in sorted(MAP.items()):
        unknown = [l for l in leaves if l not in leafset]
        assert not unknown, f"EU {sec} cites leaf keys absent from schema v2026: {unknown}"
        for l in leaves:
            assert l not in mapped, f"leaf {l} mapped twice ({mapped.get(l)} and {sec})"
            mapped[l] = sec
        rows.append((sec, EU[sec], strength, leaves, why))

    strict = sum(len(l) for s, _, st, l, _ in rows if st == "STRONG")
    generous = len(mapped)
    unmapped = sorted(leafset - set(mapped))

    print(f"Japanese leaves at v2026: {len(all_leaves)}")
    print(f"EU sections: {len(EU)}   mapped: {len(MAP)}   with no JP counterpart: {len(NO_JP)}")
    print()
    for sec, name, st, leaves, why in rows:
        print(f"EU {sec} {name:26} [{st:6}] -> {len(leaves)} leaf(s)")
        for l in leaves:
            print(f"      {l}")
    print()
    for sec, why in sorted(NO_JP.items()):
        print(f"EU {sec} {EU[sec]:26} [NONE  ] -> no Japanese leaf. {why}")
    print()
    print(f"=== 159-P1b: 'fewer than half of the 42 leaves have ANY EU counterpart' ===")
    print(f"  generous reading (STRONG + MEDIUM): {generous}/42 mapped = {100*generous/42:.1f}%")
    print(f"  strict reading   (STRONG only)    : {strict}/42 mapped = {100*strict/42:.1f}%")
    verdict = "REFUTED" if generous >= 21 and strict >= 21 else (
              "SPLIT" if generous >= 21 else "CONFIRMED")
    print(f"  verdict: {verdict}  (threshold 21 = half of 42)")
    print()
    print(f"=== the {len(unmapped)} Japanese leaves with NO EU counterpart ===")
    for l in unmapped:
        print(f"  {l}")
    print()
    fam = [l for l in unmapped if l.startswith(("art25", "notice_measures"))]
    print(f"  {len(fam)} of {len(unmapped)} belong to ONE family: Art. 25 / Art. 27 "
          f"SENDER-NOTIFICATION — telling the person who posted, and the reason for not telling them.")
    print("  The EU has this duty too (DSA Art. 17 statements of reasons) but files it as a")
    print("  PER-DECISION artefact to the Commission's Transparency Database, not as an annual")
    print("  aggregate. That is why it is absent from the 11-section workbook — and it is exactly")
    print("  what `afkzonagroup/rationale` (Apache-2.0) generates.")
    json.dump({"eu_sections": EU, "map": {k: {"strength": v[0], "leaves": v[1], "why": v[2]}
                                          for k, v in MAP.items()},
               "eu_without_jp": NO_JP, "unmapped_jp_leaves": unmapped,
               "counts": {"jp_leaves": 42, "mapped_generous": generous,
                          "mapped_strict": strict, "unmapped": len(unmapped)}},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "crosswalk.json"), "w"),
              indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
