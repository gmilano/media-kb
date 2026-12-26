"""
dsa_gap.py — map Article 28's leaves onto the European Commission's DSA transparency
database schema, and count what has no counterpart.

Commission schema read this pass from
  digital-services-act/transparency-database @ main
  database/migrations/2025_02_25_130725_create_statements_beta_table.php  (3,173 B)
copied beside this file as dsa_statements_beta_migration.php.

Licence of that repository, measured this pass by READING the file (not the API field):
  LICENCE.txt  (BRITISH spelling)  15,170 B  = GNU GPL Version 2, June 1991
  composer.json says {"name":"laravel/laravel","license":"MIT"} -- the unmodified Laravel
  skeleton, NOT a grant by the Commission.
  resources/markdown/data-license.md licenses the DATA as CC BY 4.0 (Commission Decision
  2011/833/EU). Software GPL-2.0, data CC BY 4.0 -- two different licences, and the
  schema is expressed in the data.

Run:  python3 -I dsa_gap.py
"""
import re, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import schema_art28 as s

MIGRATION = "dsa_statements_beta_migration.php"

# Article 28 leaf -> Commission column(s) that could carry it. [] = no counterpart.
MAP = {
    "requests_received_count": [],            # statements records DECISIONS, not intake
    "art25p1i1_notified_count": [],
    "art25p1i2_notified_count": [],
    "art25p1_proviso_not_notified_reason": [],
    "art25p2_front_i1_notified_count": [],
    "art25p2_front_i2_notified_count": [],
    "art25p2_back_i1_notified_count": [],
    "art25p2_back_i2_notified_count": [],
    "art25p2_back_i3_notified_count_and_unavoidable_reason": [],
    "notice_measures_taken_count": ["decision_visibility", "decision_account"],
    "notice_measures_omitted_reason": [],
    "total_senders_or_suspended_senders_and_method": ["user_id"],
    "user_reported_taken_and_not_taken_count": ["source_type"],
    "self_detected_taken_count": ["source_type", "automated_detection"],
    "public_authority_requests_count": ["source_type", "source_identity"],
    "public_authority_taken_and_not_taken_count": ["source_type", "decision_ground"],
    "court_orders_count": ["source_type", "decision_ground"],
    "court_orders_taken_and_not_taken_count": ["source_type", "decision_ground"],
    "service_suspension_count": ["decision_provision", "decision_account"],
    "ai_assisted_takedown_count": ["automated_detection", "automated_decision"],
    "ai_assisted_service_suspension_count": ["automated_decision", "decision_provision"],
    "takedown_appeals_count": [],             # no redress surface in this schema
    "takedown_appeals_against_ai_count": [],
    "takedown_reversed_on_appeal_count": [],
    "takedown_reversed_on_appeal_ai_count": [],
    "suspension_appeals_count": [],
    "suspension_appeals_against_ai_count": [],
    "suspension_reversed_on_appeal_count": [],
    "suspension_reversed_on_appeal_ai_count": [],
    "specialists_expertise_and_training": [],
    "japanese_reading_reviewers_count_and_training": ["content_language"],
    "staffing_and_technical_measures_description": [],
    "art26p3_newly_covered_information_types": [],
    "art26p4_materials_publication_method": [],
    "eval_art22p1_request_method": [],
    "eval_art25_infringing_takedown_status": [],
    "eval_reasons_are_individual_and_specific": ["decision_facts"],
    "eval_japan_user_staffing_and_technical_measures": [],
    "eval_art26p1_published_criteria_content": [],
    "eval_japan_user_takedown_status_excl_item2": [],
    "eval_information_circulation_status": [],
    "evaluation_criteria_and_changes_with_reasons": [],
}


def commission_columns():
    src = open(MIGRATION, encoding="utf-8").read()
    cols = re.findall(r"\$table->(?:string|text|integer|timestamp|boolean)\(\s*'([a-z_]+)'", src)
    return sorted(set(cols))


def main():
    cols = set(commission_columns())
    print(f"Commission schema: {len(cols)} columns in statements_beta\n")

    # CONTROL: every column named in MAP must actually exist in the migration.
    named = {c for v in MAP.values() for c in v}
    bogus = named - cols
    print(f"CONTROL columns referenced by the map that do NOT exist in the migration: "
          f"{len(bogus)}" + (f" -> {sorted(bogus)}" if bogus else "  (map is honest)"))
    print()

    for rev in ("v2027",):
        print(f"=== Article 28 {rev}: item-by-item coverage by the Commission schema")
        tot = cov = 0
        for it in s.items_for(rev):
            leaves = it["leaves"]
            if not leaves:
                print(f"  item {it['ordinal'][rev]} {it['key']:28s} "
                      f"0 leaves (UNSPECIFIED in subordinate legislation)")
                continue
            c = sum(1 for l in leaves if MAP.get(l))
            tot += len(leaves); cov += c
            verdict = "FULL" if c == len(leaves) else ("NONE" if c == 0 else "PARTIAL")
            print(f"  item {it['ordinal'][rev]} {it['key']:28s} "
                  f"{c:>2}/{len(leaves):<2} mapped   {verdict}")
        print(f"\n  TOTAL: {cov}/{tot} Article 28 leaves have any counterpart column "
              f"({100*cov//tot}%)")
        print(f"  Leaves with NO counterpart: {tot-cov}")
        missing_items = [i["key"] for i in s.items_for(rev)
                         if i["leaves"] and not any(MAP.get(l) for l in i["leaves"])]
        print(f"  Article 28 items with ZERO mapped leaves: {len(missing_items)} "
              f"-> {missing_items}")
    print("\n  Cardinality: Commission = one row per moderation DECISION "
          "(uuid, puid, platform_id, softDeletes).")
    print("               Article 28  = one DOCUMENT per provider per publication year.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
