"""
transcribe_meta.py — Meta's REAL, published Article 28 report -> the keyed shape validate.py reads.

Source document (PRIMARY, read verbatim this pass):
    "Japan Information Distribution Platform Act ('IDPA') Annual Transparency Report",
    Meta Platforms, Inc., dated on its cover page **May 31, 2026**.
    Reporting period stated at §1.1: **July 30, 2025 - March 31, 2026**.
    Vendored at krmayn/dsa-transparency-data
      japan-info-platform/raw/meta-japan-idpa-2026.pdf
      963,876 B, 47 pages, sha256 7025443514f0f92527f60cb8aa9ad5a3448c8884fcc317e4b155f9c465fcb447
    Extracted here with `pdftotext -layout` (poppler) -- never without -layout (157-R6).

THE RULE OF THIS FILE, inherited from p157/transcribe.py: a leaf is written ONLY where the
document supplies it. Nothing is inferred, rounded up, or filled from a sibling table.

WHAT PASS 158 ADDS TO THAT RULE. Pass 157's transcriber had two states, PRESENT and ABSENT.
Meta's filing does not fit in two states, and forcing it into two manufactures either a pass or
a failure. Three states are used here and every leaf carries its own:

  * "supplied"      -- the document gives the figure or the description the leaf names.
  * "by_reference"  -- the document cites the ordinance limb, supplies NO figure of its own,
                       and directs the reader to a table elsewhere in the same document.
                       Meta does this for 18(5)(ix) and (x), the two AI-attributed volumes.
  * "partial"       -- the document supplies PART of what the leaf names: e.g. the leaf
                       requires a count AND a description and only the description is given.

Both arms are scored, because the choice is not neutral: it moves Meta's C3 count by 2.

Usage:
    python3 -I transcribe_meta.py              # -> real_report_meta.json      (as published)
    python3 -I transcribe_meta.py --control    # -> control_complete_meta.json (absences filled)
"""
import json, sys, os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "p155-article28"))
import schema_art28 as s

PERIOD = "2025-07-30..2026-03-31"
SVC = ("Facebook", "Instagram", "Threads")


def per_service(fb, ig, th):
    return {"Facebook": fb, "Instagram": ig, "Threads": th}


# --------------------------------------------------------------------- figures
# Every number below is transcribed from the named table. Page/section refs are the
# document's own section numbers, which the extract preserves.

# Table 2.2 -- IDPA Article 23 requests received, by reason x service (Ord. Art. 18(2))
REQUESTS_RECEIVED = {
    "Right to honor & Feelings of honor": per_service(2458, 3070, 509),
    "Invasion of privacy":                per_service(1126, 1274, 323),
    "Peace in personal life":             per_service(814, 897, 190),
    "Portrait rights":                    per_service(251, 1869, 407),
    "Right to one's name":                per_service(652, 321, 15),
    "Right of publicity":                 per_service(217, 43, 8),
    "Trademarks, Copyrights, and neighboring rights": per_service(1338662, 150211, 2607),
    "Business interests":                 per_service(358, 222, 53),
    "Total":                              per_service(1344304, 156048, 3705),
}

# Table 3.1.1 -- decisions within 7 days that resulted in action (Ord. Art. 18(3)(i))
WITHIN7_ACTIONED = {
    "Right to honor & Feelings of honor": per_service(354, 638, 63),
    "Invasion of privacy":                per_service(203, 684, 97),
    "Peace in personal life":             per_service(84, 272, 20),
    "Portrait rights":                    per_service(109, 932, 203),
    "Right to one's name":                per_service(72, 118, 1),
    "Right of publicity":                 per_service(21, 7, 0),
    "Trademarks, Copyrights, and neighboring rights": per_service(647624, 35455, 850),
    "Business interests":                 per_service(33, 65, 6),
    "Total":                              per_service(648391, 37243, 1037),
}

# Table 3.1.2 -- decisions after 7 days that resulted in action (Ord. Art. 18(3)(iv))
AFTER7_ACTIONED = {
    "Right to honor & Feelings of honor": per_service(67, 436, 11),
    "Invasion of privacy":                per_service(17, 41, 6),
    "Peace in personal life":             per_service(4, 12, 2),
    "Portrait rights":                    per_service(25, 153, 25),
    "Right to one's name":                per_service(9, 5, 0),
    "Right of publicity":                 per_service(1, 0, 0),
    "Trademarks, Copyrights, and neighboring rights": per_service(677, 563, 2),
    "Business interests":                 per_service(2, 8, 2),
    "Total":                              per_service(778, 1065, 23),
}

# Table 4.2 / 4.3 -- Article 27 notifications = enforcement actions, by violation type
ACTIONS_ON_CONTENT = {
    "Local Law Violations":               per_service(11890, 3741, 342),
    "Adult Nudity and Sexual Activity":   per_service(73810, 249245, 48486),
    "Adult Sexual Exploitation":          per_service(8703, 10440, 1540),
    "Adult Sexual Solicitation and Sexually Explicit Language": per_service(37021, 95171, 115445),
    "Bullying and Harassment":            per_service(8904, 19404, 18161),
    "Child Sexual Exploitation, Abuse, and Nudity": per_service(55620, 51907, 7966),
    "Dangerous Organizations and Individuals": per_service(10376, 7931, 1623),
    "Fraud and Deception":                per_service(112817, 25229, 170905),
    "Hateful Conduct":                    per_service(4156, 3189, 16205),
    "Human Exploitation":                 per_service(36456, 10656, 1529),
    "Intellectual Property":              per_service(39321, 60103, 2350),
    "Restricted Goods and Services":      per_service(2285, 357, 642),
    "Spam":                               per_service(420954, 151519, 1059618),
    "Suicide and Self-Injury":            per_service(11949, 66468, 3071),
    "Violence and Incitement":            per_service(3566, 5116, 8274),
    "Violent and Graphic Content":        per_service(584, 295, 69),
    "Total (including other violations)": per_service(891693, 798330, 1461097),
}
ACTIONS_ON_ACCOUNTS = {
    "Local Law Violations":               per_service(9, 336, 184),
    "Account Integrity and Authentic Identity": per_service(10883834, 3827805, 331704),
    "Adult Sexual Solicitation and Sexually Explicit Language": per_service(3271, 13898, 270),
    "Child Sexual Exploitation, Abuse, and Nudity": per_service(12775, 109667, 177),
    "Fraud and Deception":                per_service(49801, 72014, 896),
    "Spam":                               per_service(152018, 513073, 1047),
    "Total (including other violations)": per_service(11199182, 4690678, 334361),
}

# Table 1.4 -- cumulative content and monthly active accounts (Ord. Art. 18(5)(i))
PLATFORM_TOTALS = {
    "pieces_of_content": {"Facebook": "633.5 million", "Instagram": "4.2 billion",
                          "Threads": "550.3 million"},
    "monthly_active_accounts": {"Facebook": "22.1 million", "Instagram": "82.0 million",
                                "Threads": "20.6 million"},
    "method": ("posts published by users located in Japan during the reporting period, "
               "cross-posts and reposts excluded; MAU = average of month-end 28-day actives; "
               "location estimated from IP address and self-reported location"),
}

# Table 5.3.1 -- actions after USER reports (Ord. Art. 18(5)(ii))
USER_REPORTED_ACTIONED = {
    "Adult Nudity and Sexual Activity":   per_service(11117, 49182, 3448),
    "Adult Sexual Exploitation":          per_service(8464, 38001, 3643),
    "Adult Sexual Solicitation and Sexually Explicit Language": per_service(3592, 41927, 5294),
    "Bullying and Harassment":            per_service(4081, 14756, 11418),
    "Child Sexual Exploitation, Abuse, and Nudity": per_service(9294, 37311, 2770),
    "Dangerous Organizations and Individuals": per_service(3875, 4050, 1810),
    "Fraud and Deception":                per_service(10647, 118104, 29949),
    "Hateful Conduct":                    per_service(5297, 10455, 21087),
    "Human Exploitation":                 per_service(727, 525, 109),
    "Restricted Goods and Services":      per_service(242, 290, 275),
    "Spam":                               per_service(16, 5928, 0),
    "Suicide and Self-Injury":            per_service(1353, 6930, 1193),
    "Violence and Incitement":            per_service(3734, 5815, 7985),
    "Violent and Graphic Content":        per_service(3325, 4996, 4037),
    "Total (including other violations)": per_service(67022, 377437, 94030),
}

# Table 5.3.3 -- proactive (self-detected) enforcement (Ord. Art. 18(5)(iii))
SELF_DETECTED = {
    "Adult Nudity and Sexual Activity":   per_service(71739, 233348, 46999),
    "Adult Sexual Exploitation":          per_service(7920, 8920, 1156),
    "Adult Sexual Solicitation and Sexually Explicit Language": per_service(33891, 70307, 108948),
    "Bullying and Harassment":            per_service(2182, 2656, 1408),
    "Child Sexual Exploitation, Abuse, and Nudity": per_service(54436, 44764, 6459),
    "Dangerous Organizations and Individuals": per_service(9926, 7604, 1196),
    "Fraud and Deception":                per_service(109037, 19689, 162147),
    "Hateful Conduct":                    per_service(615, 574, 1410),
    "Human Exploitation":                 per_service(35699, 9761, 1323),
    "Intellectual Property":              per_service(16231, 13131, 139),
    "Restricted Goods and Services":      per_service(1942, 257, 430),
    "Spam":                               per_service(419218, 148859, 1052737),
    "Suicide and Self-Injury":            per_service(11382, 63345, 2538),
    "Violence and Incitement":            per_service(1508, 2725, 902),
    "Violent and Graphic Content":        per_service(517, 170, 33),
    "Total (including other violations)": per_service(822163, 660882, 1390718),
}

# Table 5.3.4 -- requests from public authorities (Ord. Art. 18(5)(iv)~(v))
AUTHORITY_REQUESTS = {
    "Gambling and F&S etc. (National Police Agency)": 1216,
    "Unlicensed Money Lending, Illegal Regulated Services etc. (Financial Services Agency)": 5,
    "Human exploitation, Discrimination, Bullying and Harassment etc. (Ministry of Justice)": 10,
}
AUTHORITY_OUTCOMES = {
    "Gambling and F&S etc. (National Police Agency)": {
        "actioned": per_service(40, 118, 359), "no_action": per_service(16, 161, 279)},
    "Unlicensed Money Lending, Illegal Regulated Services etc. (Financial Services Agency)": {
        "actioned": per_service(0, 51, 0), "no_action": per_service(0, 9, 0)},
    "Human exploitation, Discrimination, Bullying and Harassment etc. (Ministry of Justice)": {
        "actioned": per_service(3, 10, 2), "no_action": per_service(0, 4, 0)},
}

# Table 5.3.5 -- court orders (Ord. Art. 18(5)(vi)~(vii)). A MEASURED ZERO, not an absence.
COURT_ORDERS = {"None received": per_service(0, 0, 0)}

# Table 7.1 -- appeals and reversals (Ord. Art. 18(5)(xi)~(xviii)). All eight limbs supplied.
APPEALS = {
    "takedown_appeals_count":              per_service(54682, 70297, 44489),     # (xi)
    "takedown_appeals_against_ai_count":   per_service(25856, 56200, 43279),     # (xii)
    "takedown_reversed_on_appeal_count":   per_service(18485, 25345, 14479),     # (xiii)
    "takedown_reversed_on_appeal_ai_count": per_service(10189, 18380, 13827),    # (xiv)
    "suspension_appeals_count":            per_service(517981, 1379466, 223881), # (xv)
    "suspension_appeals_against_ai_count": per_service(499504, 1298216, 219402), # (xvi)
    "suspension_reversed_on_appeal_count": per_service(127713, 548463, 139175),  # (xvii)
    "suspension_reversed_on_appeal_ai_count": per_service(121411, 515660, 138118),  # (xviii)
}

SPECIALISTS = {"Facebook": "Jun Usami", "Instagram": "Shinsuke Yakura",
               "Threads": "Toshio Dokei"}

# ---------------------------------------------------- what the document does NOT supply
# key -> (state, the report's own words)
NOT_SUPPLIED = {
  "art25_notifications.art25p1i2_notified_count": ("absent",
      "Table 3.1.3 reports non-actioned Requests in a single figure and Meta states: 'Meta is "
      "currently unable to disaggregate non-actioned Requests by response time, including for "
      "specialist consultations cases.' The ordinance's (ii) within-7-days and (v) after-7-days "
      "non-actioned limbs are therefore MERGED and neither is supplied."),
  "art25_notifications.art25p2_front_i2_notified_count": ("absent",
      "same merged Table 3.1.3; the after-7-days non-actioned figure is not separable"),
  "art25_notifications.art25p2_back_i1_notified_count": ("absent",
      "the document cites Ord. Art. 18(3)(i)~(v) only; no section is keyed to the remaining "
      "sub-items of ordinance para 3"),
  "art25_notifications.art25p2_back_i2_notified_count": ("absent", "as above"),
  "art25_notifications.art25p2_back_i3_notified_count_and_unavoidable_reason": ("absent",
      "as above. §3.1.2 states that no notification issued after the seven-day deadline was late "
      "'for reasons other than specialist consultation', which is adjacent in subject matter but "
      "is NOT keyed to this sub-item; mapping it here would be inference, not transcription"),
  "takedown_status.ai_assisted_takedown_count": ("by_reference",
      "§6.2 'AI-Assisted Actions (Ord. Art. 18(5)(ix), (x))' supplies NO figure of its own: "
      "'for AI-assisted actions on content, see Table 5.3.3 above ... see Table 5.3.1 above'. "
      "Meta's position is that its enforcement 'reflects a combination of these mechanisms "
      "working together as a system' and so no AI-attributed volume is separable."),
  "takedown_status.ai_assisted_service_suspension_count": ("by_reference",
      "§6.2, same treatment: 'for accounts, see Tables 5.4.2.1 - 5.4.2.3 above'"),
}

# Leaves supplied only in PART -- the substance defect a presence check cannot see.
PARTIAL = {
  "takedown_status.user_reported_taken_and_not_taken_count":
      "Table 5.3.1 is headed 'Number of pieces of content actioned after report'. The TAKEN half "
      "is supplied per reason per service; the NOT-TAKEN half the leaf also names is not.",
  "takedown_status.japanese_reading_reviewers_count_and_training":
      "§8.2.1 describes routing to 'reviewers with Japanese-language proficiency', onboarding, "
      "coaching and quality evaluation -- and gives NO COUNT of them. The leaf requires a count "
      "AND the training. Google/YouTube, which fails 26 other checks, publishes 293.",
  "takedown_status.public_authority_taken_and_not_taken_count":
      "Table 5.3.4 supplies actioned/no-action per agency per service, but Meta states it 'is "
      "currently unable to disaggregate requests received from regulators ... by actions on "
      "content and actions on accounts'.",
  "ministerial_catchall.evaluation_criteria_and_changes_with_reasons":
      "§10.1 states the Art. 18(7) self-assessment standards are given under each 18(6) area, and "
      "§10.3 lists technical limitations -- but no CHANGE to the evaluation criteria, and "
      "therefore no reason for a change, is stated.",
}

# Partitions the document declares and does not fully deliver (§10.3, Meta's own words).
PARTITION_DEFECTS = {
  "intake_requests.requests_received_count": [
      "'Right to honor' and 'Feelings of honor' combined due to a logging issue",
      "'Copyrights and neighbouring rights' and 'Trademark rights' combined due to a logging issue",
      "totals include Requests whose reason category was not logged (<30)"],
  "art25_notifications.art25p1i1_notified_count": [
      "same two merges; totals include <5 unlogged"],
  "art25_notifications.art25p2_front_i1_notified_count": [
      "same two merges; totals include <5 unlogged"],
}


def build(control=False):
    rep = {
        "report_id": "meta-japan-art28-2025h2",
        "provider": "Meta Platforms, Inc.",
        "service": "Facebook / Instagram / Threads",
        "source_grade": "PRIMARY — the published report itself, read verbatim",
        "source": ("krmayn/dsa-transparency-data :: japan-info-platform/raw/"
                   "meta-japan-idpa-2026.pdf (963,876 B, 47 pp)"),
        "source_format": "pdf",
        "arm": "control" if control else "as-published",
        "publication_year": "令和7年度",
        "period": PERIOD,
        "published": "2026-05-31",
        "statutory_item_count": 6,
        "publication_requirements": [
            {"ja": "インターネットを利用するものであること", "met": True,
             "how": "published as a PDF on the provider's transparency site"},
            {"ja": "電子情報処理組織により判読できるものであること", "met": False,
             "how": ("PDF prose and rendered tables; no machine-readable serialisation offered. "
                     "met=False is the honest value and p155 validate.py's C5 cannot see it — "
                     "157-D2, repaired in validate_v2.py.")},
        ],
        # The document's own cover date. 2026-03-31 period end + 2 months = 2026-05-31, which is
        # what p155's repaired 民法 143 deadline function computes. The regulated party's filing
        # date confirms it independently of the regulator's arithmetic.
        "publication_deadline_computed": "2026-05-31",
        "items": [],
    }

    data = {
        "intake_requests": {
            "requests_received_count": {"partition": "reason × service",
                                        "values": REQUESTS_RECEIVED},
        },
        "art25_notifications": {
            "art25p1i1_notified_count": {"partition": "reason × service",
                                         "values": WITHIN7_ACTIONED},
            "art25p1_proviso_not_notified_reason": {
                "partition": "reason",
                "values": {
                    "Duplicate notifications": "a prior notification had been sent to the same "
                                               "reporter for a substantially similar action",
                    "Fraudulent reports": "notifying the reporter could reveal sensitive "
                                          "information about Meta's detection infrastructure"}},
            "art25p2_front_i1_notified_count": {"partition": "reason × service",
                                                "values": AFTER7_ACTIONED},
        },
        "art27_sender_notice": {
            "notice_measures_taken_count": {
                "partition": "measure_type × violation_type × service",
                "values": {"actions_on_content_Ord18_4_i": ACTIONS_ON_CONTENT,
                           "actions_on_accounts_Ord18_4_i": ACTIONS_ON_ACCOUNTS}},
            "notice_measures_omitted_reason": {
                "partition": "reason",
                "values": {
                    "Safety and risk considerations": "notice could expose victims or reporters "
                                                      "to secondary harm",
                    "Interfering with a criminal investigation": "notice could interfere with an "
                                                                 "ongoing law-enforcement "
                                                                 "investigation",
                    "Exposing sensitive enforcement information": "notice could let bad actors "
                                                                  "circumvent detection"}},
        },
        "takedown_status": {
            "total_senders_or_suspended_senders_and_method": PLATFORM_TOTALS,
            "user_reported_taken_and_not_taken_count": {
                "partition": "reporting_reason × service",
                "covers": "taken only",
                "values": USER_REPORTED_ACTIONED},
            "self_detected_taken_count": {"partition": "violation_type × service",
                                          "values": SELF_DETECTED},
            "public_authority_requests_count": {"partition": "reason × requesting_agency",
                                                "values": AUTHORITY_REQUESTS},
            "public_authority_taken_and_not_taken_count": {
                "partition": "reason × requesting_agency × service",
                "covers": "actioned/no-action supplied; content vs account not disaggregated",
                "values": AUTHORITY_OUTCOMES},
            "court_orders_count": {"partition": "reason_for_petition × service",
                                   "values": COURT_ORDERS},
            "court_orders_taken_and_not_taken_count": {
                "partition": "reason_for_petition × service",
                "values": {"None received": per_service(0, 0, 0)}},
            "service_suspension_count": {
                "partition": "suspension_reason × detection_method × service",
                "values": {"Facebook": "over 11.1 million accounts suspended",
                           "Instagram": "4.69 million accounts suspended",
                           "Threads": "334k accounts suspended",
                           "breakdown": "Tables 5.4.2.1–5.4.2.3, by suspension reason and by "
                                        "detection method (proactive / report-based / regulator "
                                        "/ court-ordered), per service"}},
            # 158-D1: the eight appeal/reversal leaves were built into APPEALS above and
            # never written into the item. The CONTROL ARM caught it — the control is built to
            # fail on nothing and failed on exactly these eight. Without it, Meta would have been
            # published as omitting the one limb it is the only filer to supply in full.
            "takedown_appeals_count": {"partition": "service",
                                       "values": APPEALS["takedown_appeals_count"]},
            "takedown_appeals_against_ai_count": {
                "partition": "service", "values": APPEALS["takedown_appeals_against_ai_count"]},
            "takedown_reversed_on_appeal_count": {
                "partition": "service", "values": APPEALS["takedown_reversed_on_appeal_count"]},
            "takedown_reversed_on_appeal_ai_count": {
                "partition": "service", "values": APPEALS["takedown_reversed_on_appeal_ai_count"]},
            "suspension_appeals_count": {
                "partition": "service", "values": APPEALS["suspension_appeals_count"]},
            "suspension_appeals_against_ai_count": {
                "partition": "service", "values": APPEALS["suspension_appeals_against_ai_count"]},
            "suspension_reversed_on_appeal_count": {
                "partition": "service", "values": APPEALS["suspension_reversed_on_appeal_count"]},
            "suspension_reversed_on_appeal_ai_count": {
                "partition": "service",
                "values": APPEALS["suspension_reversed_on_appeal_ai_count"]},
            "specialists_expertise_and_training": {
                "nominated_specialists": SPECIALISTS,
                "expertise": "senior Japanese lawyers; statutes, court precedent and legal "
                             "standards for online rights infringement; social and cultural "
                             "matters relevant in Japan",
                "training": "ongoing review of legal developments, regular engagement with other "
                            "Japanese legal practitioners, periodic training on updates to "
                            "relevant laws and judicial interpretation"},
            "japanese_reading_reviewers_count_and_training": {
                "count": None,
                "training": "structured onboarding programme, regular ongoing coaching, policy "
                            "training with illustrative examples and rationale, continuous "
                            "quality evaluation; Japanese-language content routed to reviewers "
                            "with Japanese-language proficiency"},
            "staffing_and_technical_measures_description":
                "§8.2.2 Japanese-language AI capability and AI-augmented enforcement; §8.2.3 "
                "quality assurance and accuracy measures (Ord. Art. 18(5)(xxi)(c))",
            "art26p3_newly_covered_information_types": {
                "emergency_measures_changes": "none: Meta did not modify its Community Standards "
                                              "in response to any 'emergency' Transmission "
                                              "Prevention Measures arising from an IDPA report",
                "other_policy_updates": {
                    "Inauthentic Behavior policy": "updated 2025-12-11",
                    "Suicide, Self-Injury, and Eating Disorders policy": "updated 2026-02-27"}},
            "art26p4_materials_publication_method": {
                "Community Standards Enforcement Report": "semi-annual, Meta Transparency Center; "
                    "Q2 2025 (pub. Aug 2025), Q3 2025 (pub. Dec 2025), H2 2025 (pub. Mar 2026)",
                "Content Restrictions Report": "bi-annual, country-level local-law restrictions",
                "Intellectual Property Enforcement Report": "transparency.meta.com/reports/"
                                                            "intellectual-property",
                "Responsible Business Practices Report": "investor.atmeta.com",
                "Human Rights Report": "investor.atmeta.com"},
        },
        "self_assessment": {
            "eval_art22p1_request_method":
                "§10.2.1 (Ord. Art. 18(6)(i)) — assessed on accessibility, ease of use and "
                "utilization; dedicated Japanese-language IDPA forms for Facebook and for "
                "Instagram/Threads plus in-product entry points",
            "eval_art25_infringing_takedown_status":
                "§10.2.2 (Ord. Art. 18(6)(ii)) — implementation status of infringing-information "
                "transmission prevention measures",
            "eval_reasons_are_individual_and_specific":
                "§10.2.3 (Ord. Art. 18(6)(iii)) — effectiveness of notifications: whether reasons "
                "are individual and specific",
            "eval_japan_user_staffing_and_technical_measures":
                "§10.2.4 (Ord. Art. 18(6)(iv)) — human and technical measures",
            "eval_art26p1_published_criteria_content":
                "§10.2.5 (Ord. Art. 18(6)(v)) — details of the standards for implementation of "
                "transmission prevention measures",
            "eval_japan_user_takedown_status_excl_item2":
                "§10.2.6 (Ord. Art. 18(6)(vi)) — implementation status regarding users in Japan",
            "eval_information_circulation_status":
                "§10.2.7 (Ord. Art. 18(6)(vii)) — prevalence and responsiveness; prevalence "
                "<0.1 % of content views for many measured policy areas across Facebook and "
                "Instagram; proactive detection >90 % for several high-severity areas",
        },
        "ministerial_catchall": {
            "evaluation_criteria_and_changes_with_reasons":
                "§10.1 (Ord. Art. 18(6) and 18(7)) — the Art. 18(7) self-assessment standards are "
                "stated under each of the seven 18(6) areas; §10.3 states five technical "
                "limitations affecting the data",
        },
    }

    if control:
        # The control arm fills every absence with a marked placeholder, so that any failure the
        # validator reports against the control is MINE and not the document's. 157-D1 was caught
        # exactly this way.
        for dotted, (state, _why) in NOT_SUPPLIED.items():
            item, leaf = dotted.split(".", 1)
            data.setdefault(item, {})[leaf] = {
                "partition": "control-arm placeholder",
                "values": {"CONTROL-PLACEHOLDER": 0}}
        data["takedown_status"]["japanese_reading_reviewers_count_and_training"]["count"] = \
            "CONTROL-PLACEHOLDER"
        data["takedown_status"]["user_reported_taken_and_not_taken_count"]["covers"] = \
            "taken and not taken (control-arm placeholder)"
        data["takedown_status"]["public_authority_taken_and_not_taken_count"]["covers"] = \
            "fully disaggregated (control-arm placeholder)"
        data["ministerial_catchall"]["evaluation_criteria_and_changes_with_reasons"] = {
            "criteria": data["ministerial_catchall"]["evaluation_criteria_and_changes_with_reasons"],
            "changes_with_reasons": "CONTROL-PLACEHOLDER"}
    else:
        rep["not_supplied"] = {k: {"state": v[0], "document_says": v[1]}
                               for k, v in NOT_SUPPLIED.items()}
        rep["partial_leaves"] = PARTIAL
        rep["declared_partition_defects"] = PARTITION_DEFECTS

    for spec in s.items_for("v2026"):
        rep["items"].append({
            "key": spec["key"],
            "ordinal": spec["ordinal"]["v2026"],
            "statute_cite": spec["statute_cite"],
            "data": data.get(spec["key"], {}),
        })
    return rep


def main():
    control = "--control" in sys.argv
    rep = build(control)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "control_complete_meta.json" if control else "real_report_meta.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(f"wrote {out} (arm={rep['arm']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
