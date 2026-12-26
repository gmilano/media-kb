"""
Article 28 report schema, Japan — 情報流通プラットフォーム対処法 (Act 413AC0000000137).

Built pass 155 from VERBATIM primary text, read via the repository-mirror channel
(the canonical host laws.e-gov.go.jp does not resolve in this environment — DNS, not 403).

Sources, both read this pass:
  * Act, both revisions, from wharfe/lex-diff (MIT):
      frontend/public/data/413AC0000000137_2027-02-28_2027-03-01.json  (62,160 B)
    revision_before = 413AC0000000137_20260717_508AC1000000058
    revision_after  = 413AC0000000137_20270301_508AC1000000058
  * Enforcement Regulation 令和四年総務省令第三十九号 Article 18, from
      kissge/elaws-history  all_xml/504/504M60000008039_20260527_508M60000008070/...xml  (74,324 B)
    and cross-read against lexifina/japan-law .../2022/039/art-018.md (8,739 B).

THE DESIGN DECISION THIS FILE EXISTS TO ENCODE
----------------------------------------------
The 2026 amendment INSERTS a new item at position 5 and RENUMBERS the two tail items.
Item ordinals are therefore NOT stable identifiers across 2027-03-01. Every item here is
keyed by its STATUTORY CROSS-REFERENCE (what the item points at), and the ordinal is a
per-revision attribute. A generator keyed on the ordinal silently reports the wrong figure
under the wrong heading on 2027-03-01.
"""

REVISIONS = {
    "v2026": {  # in force now, through 2027-02-28
        "law_revision_id": "413AC0000000137_20260717_508AC1000000058",
        "in_force_from": "2026-07-17",
        "in_force_to": "2027-02-28",
        "item_count": 6,
    },
    "v2027": {  # from 2027-03-01
        "law_revision_id": "413AC0000000137_20270301_508AC1000000058",
        "in_force_from": "2027-03-01",
        "in_force_to": None,
        "item_count": 7,
    },
}

# key -> stable identity. `ordinal` maps revision -> statutory item number.
# `ordinance_para` is the paragraph of 施行規則 art.18 that specifies it (None = unspecified).
ITEMS = [
    {
        "key": "intake_requests",
        "statute_cite": "法第二十三条",
        "text_ja": "第二十三条の申出の受付の状況",
        "text_en": "Status of receipt of requests under Article 23",
        "ordinal": {"v2026": 1, "v2027": 1},
        "ordinance_para": 2,
        "partition": ["reason"],
        # ordinance para 2 carries the 区分 clause at PARAGRAPH level: the single leaf is partitioned.
        "partitioned_leaves": {"requests_received_count"},
        "leaves": ["requests_received_count"],
    },
    {
        "key": "art25_notifications",
        "statute_cite": "法第二十五条",
        "text_ja": "第二十五条の規定による通知の実施状況",
        "text_en": "Status of notifications under Article 25",
        "ordinal": {"v2026": 2, "v2027": 2},
        "ordinance_para": 3,
        "partition": ["reason"],
        # ordinance para 3: 7 of 8 sub-items carry 区分; sub-item 三 is a REASON, not a count.
        "partitioned_leaves": {
            "art25p1i1_notified_count", "art25p1i2_notified_count",
            "art25p2_front_i1_notified_count", "art25p2_front_i2_notified_count",
            "art25p2_back_i1_notified_count", "art25p2_back_i2_notified_count",
            "art25p2_back_i3_notified_count_and_unavoidable_reason",
        },
        "leaves": [
            "art25p1i1_notified_count",
            "art25p1i2_notified_count",
            "art25p1_proviso_not_notified_reason",
            "art25p2_front_i1_notified_count",
            "art25p2_front_i2_notified_count",
            "art25p2_back_i1_notified_count",
            "art25p2_back_i2_notified_count",
            "art25p2_back_i3_notified_count_and_unavoidable_reason",
        ],
    },
    {
        "key": "art27_sender_notice",
        # NOTE: in v2026 the Act says 前条 ("the preceding Article"); in v2027 it says
        # 第二十七条. That 3-character edit is a pure reference repair forced by the
        # insertion of Article 27-2. The REFERENT is identical in both revisions.
        "statute_cite": "法第二十七条",
        "text_ja_v2026": "前条の規定による通知等の措置の実施状況",
        "text_ja_v2027": "第二十七条の規定による通知等の措置の実施状況",
        "text_en": "Status of notice-type measures to senders under Article 27",
        "ordinal": {"v2026": 3, "v2027": 3},
        "ordinance_para": 4,
        "partition": ["measure_type", "reason"],
        # ordinance para 4: both sub-items carry 区分.
        "partitioned_leaves": {"notice_measures_taken_count", "notice_measures_omitted_reason"},
        "leaves": [
            "notice_measures_taken_count",
            "notice_measures_omitted_reason",
        ],
    },
    {
        "key": "takedown_status",
        "statute_cite": "法第二十八条第四号",
        "text_ja": "送信防止措置の実施状況（前三号に掲げる事項を除く。）",
        "text_en": "Status of transmission-prevention measures (excluding the preceding three items)",
        "ordinal": {"v2026": 4, "v2027": 4},
        "ordinance_para": 5,
        "scope": "日本の利用者 (Japan users only)",
        "partition": ["reason", "measure_type"],
        # 🥇 ordinance para 5: ONLY sub-items 2..10 carry 区分 — 9 of 23. Sub-items 11-18,
        # which are the APPEAL and REVERSAL counts (including all four AI-specific ones),
        # carry NO breakdown obligation. The ordinance demands granularity on how MUCH AI
        # moderation happens and permits aggregation on how OFTEN it is overturned.
        "partitioned_leaves": {
            "user_reported_taken_and_not_taken_count",
            "self_detected_taken_count",
            "public_authority_requests_count",
            "public_authority_taken_and_not_taken_count",
            "court_orders_count",
            "court_orders_taken_and_not_taken_count",
            "service_suspension_count",
            "ai_assisted_takedown_count",
            "ai_assisted_service_suspension_count",
        },
        "leaves": [
            "total_senders_or_suspended_senders_and_method",
            "user_reported_taken_and_not_taken_count",
            "self_detected_taken_count",
            "public_authority_requests_count",
            "public_authority_taken_and_not_taken_count",
            "court_orders_count",
            "court_orders_taken_and_not_taken_count",
            "service_suspension_count",
            "ai_assisted_takedown_count",              # 九  人工知能関連技術
            "ai_assisted_service_suspension_count",    # 十  人工知能関連技術
            "takedown_appeals_count",
            "takedown_appeals_against_ai_count",       # 十二 人工知能関連技術
            "takedown_reversed_on_appeal_count",
            "takedown_reversed_on_appeal_ai_count",    # 十四 人工知能関連技術
            "suspension_appeals_count",
            "suspension_appeals_against_ai_count",     # 十六 人工知能関連技術
            "suspension_reversed_on_appeal_count",
            "suspension_reversed_on_appeal_ai_count",  # 十八 人工知能関連技術
            "specialists_expertise_and_training",
            "japanese_reading_reviewers_count_and_training",
            "staffing_and_technical_measures_description",
            "art26p3_newly_covered_information_types",
            "art26p4_materials_publication_method",
        ],
    },
    {
        # THE NEW ITEM. Inserted at position 5 by 508AC1000000058, effective 2027-03-01.
        # Does not exist in v2026 at all.
        "key": "art27_2_election_measures",
        "statute_cite": "法第二十七条の二第一項",
        "text_ja_v2027": "前条第一項の規定による措置の実施状況",
        "text_en": "Status of measures under Article 27-2(1) (election-integrity measures)",
        "ordinal": {"v2026": None, "v2027": 5},
        # 🔴 No paragraph of 施行規則 art.18 specifies this item as of the ordinance's
        # 2026-05-27 revision. See renumber_check.py.
        "ordinance_para": None,
        "partition": [],
        "partitioned_leaves": set(),
        "leaves": [],  # deliberately empty: unspecified in subordinate legislation
        "unspecified": True,
    },
    {
        "key": "self_assessment",
        "statute_cite": "法第二十八条 自ら行った評価",
        "text_ja": "前各号に掲げる事項について自ら行った評価",
        "text_en": "Self-assessment of the preceding items",
        "ordinal": {"v2026": 5, "v2027": 6},   # <-- RENUMBERED
        "ordinance_para": 6,
        "partition": [],
        "partitioned_leaves": set(),   # ordinance para 6: 0 of 7 sub-items carry 区分
        "leaves": [
            "eval_art22p1_request_method",
            "eval_art25_infringing_takedown_status",
            "eval_reasons_are_individual_and_specific",
            "eval_japan_user_staffing_and_technical_measures",
            "eval_art26p1_published_criteria_content",
            "eval_japan_user_takedown_status_excl_item2",
            "eval_information_circulation_status",
        ],
    },
    {
        "key": "ministerial_catchall",
        "statute_cite": "法第二十八条 総務省令で定める事項",
        "text_ja": "総務省令で定める事項",
        "text_en": "Matters prescribed by Ministry ordinance",
        "ordinal": {"v2026": 6, "v2027": 7},   # <-- RENUMBERED
        "ordinance_para": 7,
        "partition": [],
        "partitioned_leaves": set(),
        "leaves": ["evaluation_criteria_and_changes_with_reasons"],
    },
]

# 施行規則 art.18 para 1: the publication METHOD requirements. Both are mandatory.
PUBLICATION_REQUIREMENTS = {
    "deadline": "within 2 months after the end of each publication year (毎公表年度経過後二月以内)",
    "requirements": [
        {"id": 1, "ja": "インターネットを利用するものであること",
         "en": "must be published using the Internet"},
        {"id": 2, "ja": "電子情報処理組織により判読できるものであること",
         "en": "must be machine-readable by electronic data processing"},
    ],
}


def items_for(revision):
    """Items present in a revision, ordered by that revision's statutory ordinal."""
    if revision not in REVISIONS:
        raise KeyError(f"unknown revision {revision!r}; known: {list(REVISIONS)}")
    present = [i for i in ITEMS if i["ordinal"].get(revision) is not None]
    return sorted(present, key=lambda i: i["ordinal"][revision])


def leaf_count(revision):
    return sum(len(i["leaves"]) for i in items_for(revision))


def partitioned_leaf_count(revision):
    """Leaves the ordinance requires to be broken down (区分) rather than reported bare."""
    return sum(len(i.get("partitioned_leaves", set())) for i in items_for(revision))
