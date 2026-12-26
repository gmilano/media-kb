"""
generate.py — produce the Article 28 annual report from operational data.

  python3 -I generate.py --ops synthetic_ops.json --revision v2027 --out report_v2027.json
  python3 -I generate.py --ops synthetic_ops.json --revision v2026 --out report_v2026.json

Emits machine-readable JSON, as 施行規則 art.18 para 1 item 2 requires
(電子情報処理組織により判読できるものであること). Items are emitted under the ordinal of
the REQUESTED revision, but sourced by stable key — so the same operational data produces
the correct document on either side of 2027-03-01.
"""
import argparse, json, sys, datetime
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import schema_art28 as s

# stable key -> how to pull it out of the ops document
SOURCE = {
    "intake_requests":          lambda o: {"requests_received_count": o["intake"]["requests_received"]},
    "art25_notifications":      lambda o: {
        "art25p1i1_notified_count": o["art25"]["p1_i1_notified"],
        "art25p1i2_notified_count": o["art25"]["p1_i2_notified"],
        "art25p1_proviso_not_notified_reason": o["art25"]["p1_proviso_not_notified_reasons"],
        "art25p2_front_i1_notified_count": o["art25"]["p2_front_i1_notified"],
        "art25p2_front_i2_notified_count": o["art25"]["p2_front_i2_notified"],
        "art25p2_back_i1_notified_count": o["art25"]["p2_back_i1_notified"],
        "art25p2_back_i2_notified_count": o["art25"]["p2_back_i2_notified"],
        "art25p2_back_i3_notified_count_and_unavoidable_reason": o["art25"]["p2_back_i3"],
    },
    "art27_sender_notice":      lambda o: {
        "notice_measures_taken_count": o["art27"]["notice_measures_taken"],
        "notice_measures_omitted_reason": o["art27"]["notice_measures_omitted_reasons"],
    },
    "takedown_status":          lambda o: _takedown(o["takedown_japan_users"]),
    "art27_2_election_measures": lambda o: o.get("art27_2_election_measures", {}),
    "self_assessment":          lambda o: o["self_assessment"],
    "ministerial_catchall":     lambda o: o["ministerial_catchall"],
}

def deadline(period_end_iso):
    """毎公表年度経過後二月以内 -> the LAST lawful publication date.

    民法 143: the period starts the day after the year end (初日不算入) and a period fixed
    in months ends on the day BEFORE the corresponding day of the final month. So a year
    ending 2028-03-31 starts the period 2028-04-01 and the deadline is 2028-05-31 — NOT
    2028-06-01. See INSTRUMENT DEFECT 155-D2 in README.md: the first version of this
    function returned the corresponding day itself, one day late, and the first control
    re-derived the same wrong rule and so reported 0 mismatches over 24 cases.
    """
    start = datetime.date.fromisoformat(period_end_iso) + datetime.timedelta(days=1)
    m = start.month + 2
    y = start.year + (m - 1) // 12
    m = (m - 1) % 12 + 1
    corresponding = datetime.date(y, m, min(start.day, _last_day(y, m)))
    return corresponding - datetime.timedelta(days=1)


def _last_day(y, m):
    import calendar
    return calendar.monthrange(y, m)[1]


def _takedown(t):
    return {
        "total_senders_or_suspended_senders_and_method": t["total_senders"],
        "user_reported_taken_and_not_taken_count": {"taken": t["user_reported"]["taken"],
                                                    "not_taken": t["user_reported"]["not_taken"]},
        "self_detected_taken_count": t["self_detected_taken"],
        "public_authority_requests_count": t["public_authority_requests"],
        "public_authority_taken_and_not_taken_count": t["public_authority_outcome"],
        "court_orders_count": t["court_orders"],
        "court_orders_taken_and_not_taken_count": t["court_orders_outcome"],
        "service_suspension_count": t["service_suspension"],
        "ai_assisted_takedown_count": t["ai_assisted_takedown"],
        "ai_assisted_service_suspension_count": t["ai_assisted_service_suspension"],
        "takedown_appeals_count": t["takedown_appeals"],
        "takedown_appeals_against_ai_count": t["takedown_appeals_against_ai"],
        "takedown_reversed_on_appeal_count": t["takedown_reversed_on_appeal"],
        "takedown_reversed_on_appeal_ai_count": t["takedown_reversed_on_appeal_ai"],
        "suspension_appeals_count": t["suspension_appeals"],
        "suspension_appeals_against_ai_count": t["suspension_appeals_against_ai"],
        "suspension_reversed_on_appeal_count": t["suspension_reversed_on_appeal"],
        "suspension_reversed_on_appeal_ai_count": t["suspension_reversed_on_appeal_ai"],
        "specialists_expertise_and_training": t["specialists"],
        "japanese_reading_reviewers_count_and_training": t["japanese_reading_reviewers"],
        "staffing_and_technical_measures_description": t["staffing_and_technical"],
        "art26p3_newly_covered_information_types": t["art26p3_newly_covered_types"],
        "art26p4_materials_publication_method": t["art26p4_publication_method"],
    }

def build(ops, revision):
    meta = s.REVISIONS[revision]
    items = []
    for it in s.items_for(revision):
        payload = SOURCE[it["key"]](ops)
        entry = {
            "ordinal": it["ordinal"][revision],
            "key": it["key"],
            "statute_cite": it["statute_cite"],
            "text_ja": it.get(f"text_ja_{revision}") or it.get("text_ja"),
            "text_en": it["text_en"],
            "ordinance_para": it["ordinance_para"],
            "partition": it["partition"],
            "expected_leaves": it["leaves"],
            "data": payload,
        }
        if it.get("unspecified"):
            entry["implementing_specification"] = (
                "NONE. No paragraph of 施行規則 art.18 (rev 504M60000008039_20260527_508M60000008070) "
                "specifies this item. Payload shape is provisional and follows the 指針案 decided "
                "2026-12-15, not subordinate legislation."
            )
        items.append(entry)
    pubyear = ops["publication_year"]
    due = deadline(pubyear["end"])
    return {
        "report_type": "法第二十八条 措置の実施状況等の公表",
        "act": "413AC0000000137 (特定電気通信による情報の流通によって発生する権利侵害等への対処に関する法律)",
        "act_revision": meta["law_revision_id"],
        "act_in_force_from": meta["in_force_from"],
        "ordinance": "令和四年総務省令第三十九号 art.18 (rev 504M60000008039_20260527_508M60000008070)",
        "provider": ops["provider"],
        "publication_year": pubyear,
        "publication_deadline": s.PUBLICATION_REQUIREMENTS["deadline"],
        "publication_deadline_computed": due.isoformat(),
        "publication_requirements": s.PUBLICATION_REQUIREMENTS["requirements"],
        "statutory_item_count": meta["item_count"],
        "items": items,
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ops", required=True)
    ap.add_argument("--revision", default="v2027", choices=list(s.REVISIONS))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ops = json.load(open(a.ops, encoding="utf-8"))
    rep = build(ops, a.revision)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print(f"wrote {a.out}: revision={a.revision} items={len(rep['items'])} "
          f"bytes={len(open(a.out,'rb').read())}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
