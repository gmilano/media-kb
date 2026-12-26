"""
transcribe_lycorp.py — LY Corporation's report -> the keyed shape validate.py reads.

Source document (PRIMARY, read verbatim this pass):
    「メディア透明性レポート（2024 年度版）」 LINE ヤフー株式会社, 2025 年 5 月.
    Vendored at krmayn/dsa-transparency-data
      japan-info-platform/raw/lycorp-transparency-2024.pdf
      2,072,754 B, 72 pages, sha256 642423a2a77a75ad24011853410972fad57ae23fcb96b87a5ab5bdfca59af8db
    Extracted with `pdftotext -layout`.

WHAT THIS DOCUMENT IS, AND WHY THAT IS THE FINDING. It is a **media transparency report for
FY2024, published 2025-05** — before the first Article 28 publication year. It cites neither the
Act's Article 28 nor the Ordinance's Article 18: pass 157 measured 0/15 provisions cited and this
pass reproduces that. But it is NOT off-topic. It opens by identifying LY Corporation as a
特定電気通信役務提供者 under the 情プラ法, and each of its five service chapters runs the same
seven-section shape:

    1 被侵害者等からの請求に関する対応状況   (requests from rights-holders)
    2 削除と投稿停止の実施状況の概要         (takedown and suspension totals)
    3 削除・投稿停止の端緒別の状況           (by detection origin)
    4 ユーザーからの違反報告に関するデータ   (user reports)
    5 自ら探知して行った削除                 (self-detection)
    6 非表示措置                              (hiding measures)
    7 異議申立ての状況                        (appeals — WITH AI sub-counts)

That shape parallels ordinance para 5's sub-items (ii), (iii), (viii) and (xi)-(xviii) without
citing one of them. **Every mapping below is BY SUBJECT MATTER, never by citation**, and each item
carries `"mapping": "BY SUBJECT — the document cites no statutory provision"` so that the
distinction survives into the JSON. A validator that reads the mapping as a citation would report
this document as keyed to a statute it never names.

Usage:
    python3 -I transcribe_lycorp.py            # -> real_report_lycorp.json
    python3 -I transcribe_lycorp.py --control  # -> control_complete_lycorp.json
"""
import json, sys, os

SERVICES = ["知恵袋", "ファイナンス掲示板", "LINEオープンチャット", "LINE VOOM", "ヤフコメ"]

# ---- ch.1 知恵袋 §1: requests (裁判外 / 公的機関 / 裁判上), with the document's own 内訳
CHIEBUKURO_REQUESTS = {
    "裁判外の請求": {
        "削除請求件数": 99, "前年度": 116,
        "内訳": {"名誉・信用・プライバシーの侵害": 96, "知的財産": 1, "その他": 2},
        "うち削除（一部削除を含む）に至った件数": 19, "前年度_削除到達": 44,
        "削除到達内訳": {"名誉・信用・プライバシーの侵害": 18, "知的財産": 1},
        "開示請求件数": 5, "前年度_開示請求": 9,
        "開示請求内訳": {"名誉・信用・プライバシー": 4, "知的財産": 1},
        "うち開示に至った件数": 0,
    },
    "公的機関からの要請": {
        "削除請求件数": 7, "前年度": 8,
        "内訳": {"法令違反": 3, "部落差別": 2, "名誉・信用・プライバシー": 2},
        "うち削除に至った件数": 7, "前年度_削除到達": 4,
    },
    "裁判上の請求": {"削除請求件数": 11, "前年度": 9},
}

# ---- §2 totals (知恵袋), the document's own figures and its own ratio
CHIEBUKURO_TOTALS = {
    "投稿件数": 66199309, "月平均": "551.7万件", "前年度": "5626.6万件",
    "投稿削除件数": 444727, "月平均削除": "3.7万件", "前年度削除": "70.4万件",
    "投稿数に対する削除件数の割合": "0.7%",
    "プロフィールのリセットを含めた削除件数": 445493,
    "投稿停止件数": 1156,
    "注記": "23年度までは投稿停止を受けたID数、24年度からは投稿停止を行った件数 — "
            "同一IDへの2回の措置は2件。基準が年度間で変わっている。",
}

# ---- §5 self-detected deletions by reason (知恵袋), as published with 構成比
CHIEBUKURO_SELF_DETECTED = {
    "荒らし行為・文意不明": {"件数": 120872, "構成比": "31.7%"},
    "誹謗中傷等":           {"件数": 85143,  "構成比": "22.3%"},
    "わいせつな内容":       {"件数": 50812,  "構成比": "13.3%"},
}

# ---- §7 appeals, ALL FIVE SERVICES, with the AI sub-count the ordinance's (xii)/(xiv)/(xvi)/
# (xviii) limbs ask for. Format in the document: 件数（うち…が AI 等によるもの）.
APPEALS = {
    "知恵袋": {
        "削除に対する問い合わせ": {"件数": 65, "うちAI等": 0},
        "再表示に至った":         {"件数": 16, "うちAI等": 0},
        "投稿停止に対する問い合わせ": {"件数": 170, "うちAI等": 0},
        "解除に至った":           {"件数": 4,  "うちAI等": 0},
        "対象期間": "24年12月～25年3月 (FOUR MONTHS, stated in the document)",
    },
    "ファイナンス掲示板": {
        "削除に対する問い合わせ": {"件数": 4,   "うちAI等": 0},
        "再表示に至った":         {"件数": 0,   "うちAI等": 0},
        "投稿停止に対する問い合わせ": {"件数": 273, "うちAI等": 0},
        "解除に至った":           {"件数": 0,   "うちAI等": 0},
    },
    "LINEオープンチャット": {
        "削除に対する問い合わせ": {"件数": 279,  "うちAI等": 8},
        "再表示に至った":         {"件数": 2,    "うちAI等": 0},
        "投稿停止に対する問い合わせ": {"件数": 3186, "うちAI等": 61},
        "解除に至った":           {"件数": 2,    "うちAI等": 2},
    },
    "LINE VOOM": {
        "削除に対する問い合わせ": {"件数": 42, "うちAI等": 0},
        "再表示に至った":         {"件数": 1,  "うちAI等": 0},
        "投稿停止に対する問い合わせ": {"件数": 7,  "うちAI等": 0},
        "解除に至った":           {"件数": 0,  "うちAI等": 0},
        "対象期間": "24年度 (FULL YEAR) for suspension appeals — a DIFFERENT window from "
                    "知恵袋's four months, in the same document, for the same measure",
    },
    "ヤフコメ": {
        "削除に対する問い合わせ": {"件数": 120,  "うちAI等": 3},
        "再表示に至った":         {"件数": 0,    "うちAI等": 0},
        "投稿停止に対する問い合わせ": {"件数": 1249, "うちAI等": 0},
        "解除に至った":           {"件数": 3,    "うちAI等": 0},
    },
}

# ---- requests per service, §1 of each chapter (the figure every chapter supplies)
REQUESTS_BY_SERVICE = {
    "知恵袋":              {"裁判外削除請求": 99,  "前年度": 116, "公的機関": 7, "裁判上": 11},
    "ファイナンス掲示板":  {"裁判外削除請求": 56,  "前年度": 20,  "公的機関": 4},
    "LINEオープンチャット": {"裁判外削除請求": 752, "前年度": 346, "公的機関": 0},
    "LINE VOOM":           {"裁判外削除請求": 116, "前年度": 234},
    "ヤフコメ":            {"裁判外削除請求": 4,   "前年度": 3,   "公的機関": 0},
}

# ---- 共通編: the AI posture, stated per service and NOT aggregated
AI_POSTURE = {
    "知恵袋": "AI モデルを用いた自動削除は行っていません — automatic deletion by AI model is "
              "NOT performed. AI flags high-probability violations for human review only.",
    "ファイナンス掲示板": "24年度より生成AIを利用し、わいせつ・暴力的と判断された画像を自動削除; "
                          "advertising-intent scored by machine learning and posts above a "
                          "threshold deleted automatically — introduced THIS reporting year.",
    "共通": "25年3月 cross-service revision of the deletion and suspension criteria, unified into "
            "one set of terms per service, informed by 総務省's 違法情報ガイドライン "
            "(soumu.go.jp/main_content/001001531.pdf).",
}

NOT_SUPPLIED = {
  "ALL": ("absent",
      "The document is a FY2024 media transparency report published 2025-05, before the first "
      "Article 28 publication year. It declares no statutory item count, cites neither 法第二十八条 "
      "nor 施行規則第十八条, and supplies no publication-method assertion and no filing deadline. "
      "C1 and C2 therefore fail by construction, and that is the measurement, not a defect in it."),
  "takedown_status.specialists_expertise_and_training": ("absent",
      "no 専門家 nomination section: the document describes 専門チーム (specialist in-house teams) "
      "rather than the nominated legal specialists the ordinance's (xix) limb names"),
  "takedown_status.japanese_reading_reviewers_count_and_training": ("absent",
      "no reviewer count is published; the service is Japan-facing throughout "
      "(知恵袋 footnote 2: all figures are treated as relating to users in Japan)"),
}


def build(control=False):
    rep = {
        "report_id": "lycorp-media-transparency-fy2024",
        "provider": "LY Corporation (LINE ヤフー株式会社)",
        "service": " / ".join(SERVICES),
        "source_grade": "PRIMARY — the published report itself, read verbatim",
        "source": ("krmayn/dsa-transparency-data :: japan-info-platform/raw/"
                   "lycorp-transparency-2024.pdf (2,072,754 B, 72 pp)"),
        "source_format": "pdf",
        "arm": "control" if control else "as-published",
        "document_self_description": "メディア透明性レポート（2024年度版）, published 2025年5月",
        "publication_year": "24年度 (FY2024) — NOT a 法第二十八条 publication year",
        "period": "2024-04-01..2025-03-31 (FY2024), except where a chapter states otherwise",
        "published": "2025-05",
        "instrument_keyed_to": None,
        "items": [],
    }

    if control:
        # The control arm asks: if THIS document had been built to the Act, would the adapter
        # pass it? Everything the document does not supply is filled with a marked placeholder.
        rep["statutory_item_count"] = 6
        rep["publication_requirements"] = [
            {"ja": "インターネットを利用するものであること", "met": True,
             "how": "CONTROL-PLACEHOLDER"},
            {"ja": "電子情報処理組織により判読できるものであること", "met": True,
             "how": "CONTROL-PLACEHOLDER"},
        ]
        rep["publication_deadline_computed"] = "CONTROL-PLACEHOLDER"
    else:
        rep["statutory_item_count"] = None
        rep["publication_requirements"] = []
        rep["publication_deadline_computed"] = None
        rep["not_supplied"] = {k: {"state": v[0], "document_says": v[1]}
                               for k, v in NOT_SUPPLIED.items()}

    # Mapped BY SUBJECT only. statute_cite is deliberately None in the as-published arm: the
    # document gives none, and writing one would manufacture a citation.
    subject_map = {
        "intake_requests": {
            "requests_received_count": {
                "partition": "請求種別 × 理由 × サービス",
                "values": {"知恵袋": CHIEBUKURO_REQUESTS, "全サービス": REQUESTS_BY_SERVICE}},
        },
        "takedown_status": {
            "total_senders_or_suspended_senders_and_method": CHIEBUKURO_TOTALS,
            "self_detected_taken_count": {
                "partition": "削除理由", "values": CHIEBUKURO_SELF_DETECTED,
                "covers": "知恵袋 only in this transcription; each chapter publishes its own"},
            "service_suspension_count": {
                "partition": "サービス",
                "values": {"知恵袋": 1156, "ファイナンス掲示板": 4408}},
            "takedown_appeals_count": {"partition": "サービス",
                "values": {k: v["削除に対する問い合わせ"]["件数"] for k, v in APPEALS.items()}},
            "takedown_appeals_against_ai_count": {"partition": "サービス",
                "values": {k: v["削除に対する問い合わせ"]["うちAI等"] for k, v in APPEALS.items()}},
            "takedown_reversed_on_appeal_count": {"partition": "サービス",
                "values": {k: v["再表示に至った"]["件数"] for k, v in APPEALS.items()}},
            "takedown_reversed_on_appeal_ai_count": {"partition": "サービス",
                "values": {k: v["再表示に至った"]["うちAI等"] for k, v in APPEALS.items()}},
            "suspension_appeals_count": {"partition": "サービス",
                "values": {k: v["投稿停止に対する問い合わせ"]["件数"] for k, v in APPEALS.items()}},
            "suspension_appeals_against_ai_count": {"partition": "サービス",
                "values": {k: v["投稿停止に対する問い合わせ"]["うちAI等"]
                           for k, v in APPEALS.items()}},
            "suspension_reversed_on_appeal_count": {"partition": "サービス",
                "values": {k: v["解除に至った"]["件数"] for k, v in APPEALS.items()}},
            "suspension_reversed_on_appeal_ai_count": {"partition": "サービス",
                "values": {k: v["解除に至った"]["うちAI等"] for k, v in APPEALS.items()}},
            "art26p3_newly_covered_information_types": AI_POSTURE,
        },
    }

    if control:
        # 158-D2. A control built only from report-level placeholders fails 20 — and those 20
        # are the ADAPTER's, not the document's. For a filing keyed to no instrument the thing
        # that is absent IS the keying, so the control has to synthesise the whole item set.
        # It then proves what a control is for and no more: that the adapter path itself is
        # sound, so that every failure of the as-published arm is attributable to the document.
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                        "..", "p155-article28"))
        import schema_art28 as s
        for spec in s.items_for("v2026"):
            have = subject_map.get(spec["key"], {})
            data = dict(have)
            for leaf in spec["leaves"]:
                if leaf not in data:
                    data[leaf] = {"partition": "control-arm placeholder",
                                  "values": {"CONTROL-PLACEHOLDER": 0}}
            rep["items"].append({
                "key": spec["key"],
                "ordinal": spec["ordinal"]["v2026"],
                "statute_cite": spec["statute_cite"],
                "mapping": "CONTROL ARM — statutory keying synthesised, not read",
                "data": data,
            })
        return rep

    for key, data in subject_map.items():
        rep["items"].append({
            "key": key,
            "ordinal": None,
            "statute_cite": None,
            "mapping": "BY SUBJECT — the document cites no statutory provision",
            "data": data,
        })
    return rep


def main():
    control = "--control" in sys.argv
    rep = build(control)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "control_complete_lycorp.json" if control else "real_report_lycorp.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    print(f"wrote {out} (arm={rep['arm']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
