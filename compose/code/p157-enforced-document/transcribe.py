"""
transcribe.py — a REAL, published Article 28 report -> the keyed shape validate.py reads.

Source document (PRIMARY, read verbatim this pass):
    "Japan Information Platform Act YouTube Transparency Report
     (26 July 2025 - 31 March 2026)", Google LLC, published May 2026.
    Vendored at krmayn/dsa-transparency-data
      japan-info-platform/raw/youtube-japan-2025h2-en.pdf
      406,956 B, 15 pages, sha256 recorded in pdf_provenance.txt
    Extracted here with `pdftotext -layout` (poppler, /usr/local/bin/pdftotext).

THE RULE OF THIS FILE: a leaf is written ONLY where the document supplies it.
Nothing is inferred, rounded up, or filled from a sibling table. Where the report
cites the statute and then supplies prose instead of figures, the leaf is OMITTED
and the omission is recorded in ABSENT with the report's own words.

Usage:
    python3 -I transcribe.py            # -> real_report_youtube.json  (as published)
    python3 -I transcribe.py --control  # -> control_complete.json     (absences filled)
"""
import json, sys

PERIOD = "2025-07-26..2026-03-31"

# ---------------------------------------------------------------- the figures
# Every number below is transcribed from the named table on the named page.
LEGAL_REQUESTS = {                       # p.2 "Requests received for Legal Removals"
    "Total": 2450, "Circumvention": 4, "Counterfeit": 110, "Defamation": 1002,
    "Other Legal": 987, "Privacy": 21, "Trademark": 326,
}
LEGAL_REMOVALS = {                       # p.3 "Legal Removal reason"
    "Total": 289, "Circumvention": 0, "Counterfeit": 3, "Defamation": 155,
    "Other Legal": 13, "Privacy": 1, "Trademark": 117,
}
POLICY_REMOVALS = {                      # p.7 "Policy Removal reason" (extract truncates
    "Total": 162390, "Child Safety": 43211,            # the tail; only the rows actually
    "Harassment and Cyberbullying": 70695,             # read are transcribed)
}
SUSPENSIONS = {                          # p.10 "Suspension Reason"
    "Total": 152103, "Child Safety": 2026, "Harassment and Cyberbullying": 375,
    "Harmful or Dangerous": 1369, "Hateful or Abusive": 835, "Misinformation": 1727,
    "Multiple policy violations": 110, "Nudity or Sexual": 6000, "Other": 26,
    "Promotion of Violence and Violent Extremism": 177,
    "Spam, Deceptive Practices, and Scams": 139405, "Violent or Graphic": 53,
}
APPEALS = {"appeals": 20759, "reinstatements": 3090}   # p.11 "Appeals against Policy Removals"
PLATFORM = {"monthly_active_users": 106400000,          # p.1
            "qualified_reviewers_japan": 293,           # p.12
            "expert_investigation_cases": 6,            # p.12
            "notifications_withheld": 0}                # p.9 ("zero instances")

# ------------------------------------------------- what the document does NOT supply
# Key -> the report's own words, or "" where the report is simply silent.
ABSENT = {
  "takedown_status.public_authority_requests_count":
      "p.4, cites Art.28(iv), then: 'We will continue to collaborate with MIC to provide "
      "content moderation data that meets the requirements of the Information Platform Act "
      "in future iterations of this report.' No figures given.",
  "takedown_status.public_authority_taken_and_not_taken_count": "same section, no figures",
  "takedown_status.court_orders_count": "same section, no figures",
  "takedown_status.court_orders_taken_and_not_taken_count": "same section, no figures",
  "takedown_status.ai_assisted_takedown_count":
      "no AI-attributed volume anywhere; VVR is given as a qualitative band instead",
  "takedown_status.ai_assisted_service_suspension_count": "silent",
  "takedown_status.takedown_appeals_against_ai_count": "silent",
  "takedown_status.takedown_reversed_on_appeal_ai_count": "silent",
  "takedown_status.suspension_appeals_count":
      "the appeals table is videos only; channel-termination appeals are described in prose "
      "('Appeal a channel termination') with no count",
  "takedown_status.suspension_appeals_against_ai_count": "silent",
  "takedown_status.suspension_reversed_on_appeal_count": "silent",
  "takedown_status.suspension_reversed_on_appeal_ai_count": "silent",
  "takedown_status.art26p3_newly_covered_information_types": "silent",
  "art25_notifications.*":
      "the report cites Art.28(i) and (ii) over ONE table of requests received. No figures "
      "keyed to Art.25's paragraph/item structure (p1 i1/i2, p2 front i1/i2, p2 back i1-i3) "
      "appear anywhere in the document.",
  "self_assessment.eval_art25_infringing_takedown_status": "prose section covers 3 of 7 limbs",
  "self_assessment.eval_reasons_are_individual_and_specific": "silent",
  "self_assessment.eval_japan_user_takedown_status_excl_item2": "silent",
  "self_assessment.eval_information_circulation_status": "silent",
  "ministerial_catchall.evaluation_criteria_and_changes_with_reasons":
      "no statement of evaluation criteria or of changes to them with reasons",
}

def by_reason(d):
    """A 区分 mapping: the report's breakdown, Total kept beside it as the report prints it."""
    return {"partition": "reason", "values": dict(d)}

def build(control=False):
    import schema_art28 as s
    items = [
      {"key": "intake_requests", "ordinal": 1, "statute_cite": "法第二十三条",
       "data": {"requests_received_count": by_reason(LEGAL_REQUESTS)}},

      {"key": "art25_notifications", "ordinal": 2, "statute_cite": "法第二十五条",
       "data": {}},                      # <-- empty AS PUBLISHED

      {"key": "art27_sender_notice", "ordinal": 3, "statute_cite": "法第二十七条",
       "data": {
         "notice_measures_taken_count": {
            "partition": "measure_type",
            "values": {"video_removal_notification": "sent in all standard enforcement cases "
                                                    "(primary features); no count published",
                       "channel_termination_notice": "sent to all suspended users",
                       "legal_removals": LEGAL_REMOVALS["Total"]}},
         "notice_measures_omitted_reason": {
            "partition": "reason",
            "values": {"ancillary_features_incl_comments":
                         "no notification for comments and other ancillary features",
                       "justifiable_reason_withheld":
                         PLATFORM["notifications_withheld"]}}}},

      {"key": "takedown_status", "ordinal": 4, "statute_cite": "法第二十八条第四号",
       "data": {
         "total_senders_or_suspended_senders_and_method":
             {"suspended_senders": SUSPENSIONS["Total"], "method": "channel termination"},
         "user_reported_taken_and_not_taken_count": by_reason(LEGAL_REQUESTS),
         "self_detected_taken_count": by_reason(POLICY_REMOVALS),
         "service_suspension_count": by_reason(SUSPENSIONS),
         "takedown_appeals_count": APPEALS["appeals"],
         "takedown_reversed_on_appeal_count": APPEALS["reinstatements"],
         "specialists_expertise_and_training":
             f"Infringing Information Investigation Specialists referred under Art.24(1); "
             f"{PLATFORM['expert_investigation_cases']} cases",
         "japanese_reading_reviewers_count_and_training":
             f"{PLATFORM['qualified_reviewers_japan']} qualified Japanese-language reviewers; "
             f"e-learning plus live facilitated subject-matter training",
         "staffing_and_technical_measures_description":
             "machine-learning detection combined with human moderators; Intelligence Desk; "
             "GTIG partnership; VVR 0.11-0.15% globally as the accuracy indicator",
         "art26p4_materials_publication_method":
             "Community Guidelines page plus a dedicated Policies and Guidelines site"}},

      {"key": "self_assessment", "ordinal": 5, "statute_cite": "法第二十八条 自ら行った評価",
       "data": {
         "eval_art22p1_request_method":
             "request method reachable from the UI and from search; contact points notified "
             "to MIC under Art.21",
         "eval_art26p1_published_criteria_content":
             "Community Guidelines published as the Art.26(1) criteria",
         "eval_japan_user_staffing_and_technical_measures":
             "293 Japanese-language reviewers; VVR as system-effectiveness metric"}},

      {"key": "ministerial_catchall", "ordinal": 6,
       "statute_cite": "法第二十八条 総務省令で定める事項", "data": {}},
    ]

    if control:
        # CONTROL ARM: fill every ABSENT leaf with a well-formed placeholder, to prove the
        # failures reported for the real arm come from the DOCUMENT and not from this adapter
        # or from the schema. Values here are NOT from the report and are marked so.
        for spec in s.items_for("v2026"):
            tgt = next(i for i in items if i["key"] == spec["key"])
            for leaf in spec["leaves"]:
                if leaf in tgt["data"]:
                    continue
                tgt["data"][leaf] = (by_reason({"Total": 0, "CONTROL": 0})
                                     if leaf in spec.get("partitioned_leaves", set())
                                     else "CONTROL-FILL — not from the report")

    return {
      "report_id": "youtube-japan-art28-2025h2",
      "provider": "Google LLC", "service": "YouTube",
      "source_grade": "PRIMARY — the published report itself, read verbatim",
      "source": "krmayn/dsa-transparency-data :: japan-info-platform/raw/"
                "youtube-japan-2025h2-en.pdf (406,956 B, 15 pp)",
      "arm": "control-complete" if control else "as-published",
      "publication_year": "令和7年度", "period": PERIOD,
      "published": "2026-05",
      "statutory_item_count": 6,
      # INSTRUMENT DEFECT 157-D1, caught by the control arm: these two `ja` strings were
      # first written from memory of the ordinance instead of being read from
      # schema_art28.PUBLICATION_REQUIREMENTS, so BOTH C5 checks fired on the control too.
      # The control was supposed to fail on nothing; it failed on two, and the two were mine.
      # They are now taken from the schema by id, so a drift in the schema cannot be
      # silently absorbed here.
      "publication_requirements": [
        {"ja": s.PUBLICATION_REQUIREMENTS["requirements"][0]["ja"], "met": True,
         "how": "published as a PDF on the provider's transparency site"},
        {"ja": s.PUBLICATION_REQUIREMENTS["requirements"][1]["ja"], "met": False,
         "how": "PDF prose and rendered tables; no machine-readable serialisation offered. "
                "Recorded as met=False: the ordinance's second limb is NOT satisfied by a "
                "PDF, and validate.py's C5 only checks that the limb is ASSERTED, not that "
                "it is met -- see 157-D2."},
      ],
      "publication_deadline_computed": "2026-05-31",
      "items": items,
      "absent_leaves_as_published": {} if control else ABSENT,
    }

if __name__ == "__main__":
    sys.path.insert(0, "../p155-article28")
    control = "--control" in sys.argv
    rep = build(control)
    out = "control_complete.json" if control else "real_report_youtube.json"
    with open(out, "w", encoding="utf-8") as f:
        json.dump(rep, f, ensure_ascii=False, indent=1)
    print(f"wrote {out}  (arm={rep['arm']}, items={len(rep['items'])})")
