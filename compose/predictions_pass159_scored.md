---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 159 — predictions, scored

> Scored against `predictions_pass159.md`, which was sealed in its own commit (`2ebc5b9`) before
> the first search of this pass. **4 HIT · 5 REFUTED · 3 PARTIAL** — and for the sixth
> consecutive pass of this KB, the refuted lines produce the headlines.

| id | verdict | what was measured |
|---|---|---|
| `159-P0` | 🥇 **HIT, both clauses** | The corpus was absent from disk before the pass began, and after the 57 MB sparse checkout the Japanese side was **still** not local: `p157-enforced-document/` vendors bytes, pages and sha256 but no text, so the crosswalk's Japanese column was rebuilt from `schema_art28.py` and the committed JSON. `158-P0` reproduces in both halves |
| `159-P1` | 🔴 **REFUTED** | Section 08 is **not** among the two emptiest on any measure — 4th at section level (4.7 %), 5th applicability-gated (45.9 %). And section 09's emptiness is **not a filer behaviour at all**: 1,023 of its 1,024 Applicability cells read `Only for VLOPs` and this corpus is the **non-VLOP** population. Pass 158's choice of 08/09 was a fact about LY Corporation |
| `159-P1a` | 🟡 **PARTIAL — numerically HIT, and withdrawn as meaningless** | 74 of 85 (87.1 %) leave ≥1 of 08/09 unpopulated, far above the 20 % threshold. But the figure is carried almost entirely by section 09, whose rows the template marks inapplicable to these filers. **A prediction can clear its own bar and still measure nothing.** Scored as a hit and argued against by this pass |
| `159-P1b` | 🔴 **REFUTED under BOTH readings** | Predicted < 21 of 42 leaves would map. Measured **33/42 (78.6 %)** generous, **22/42 (52.4 %)** strict. The two regimes are far closer than this KB has assumed for five passes, and one generator can serve both |
| `159-P2` | 🟡 **PARTIAL** | Not reached as a conformance run. The reason is itself the finding: `LINE`'s five populated sections cannot be validated against (EU) 2024/2835 by the shape this KB had, because **sections 02–06 carry no `Value` column** and the validator keys on one. `158-G5` stays open, with its blocker now named |
| `159-P3` | 🟡 **PARTIAL** | Deficiency density not computed. The three Article 28 filings were not re-scored this pass; the corpus work consumed the window. Carried to pass 160 unchanged |
| `159-P4` | 🔴 **REFUTED** | **Zero** shared keys with overlapping values. `category`: 16 government labels against **0** on the platform side. `period`: the registry is a rolling monthly feed covering **2025-12…2026-05**; the filings are annual and cover **2023-06…2025-09** — the windows **do not overlap at all**. `domain` has no counterpart to join to. The only machine-readable enforcement output on this plane still cannot be reconciled with the filings |
| `159-P5` | 🔴 **REFUTED at its fifth pass** | `johnou/dsa-transparency-report-generator` — **MIT (1,066 B, verb-verified), 0★, pushed 2025-04-25, 870 lines of Java** — generates the **annual Annex I harmonised-template report**. It vendors the Commission's own Annex I CSV templates for all 11 parts and the Annex II instructions PDF, and carries one `Processor` + one `TemplateRow` per section. Plus `bytepotato-ug/eu-dsa` (MIT, 217 files, npm) |
| `159-P5a` | 🥇 **HIT, with the mechanism corrected** | On the one query whose `total_count` (592) exceeds `per_page`, **7 of 10** relevance rows were absent from the stars-ordered window. On the 5-, 6- and 8-row totals, **0** were cut. 📌 **`158-R4` bites only when `total_count > per_page`** — and this pass proves the corollary: `159-P5`'s refutation was **not** caused by ordering, because a 5-row total cannot be cut by it. **The census simply never asked the phrase that is the repository's own name** |
| `159-P6` | 🥇 **HIT** | North America returned **no new in-force AI-media instrument** this pass, and it is written down as `159-G1` rather than omitted. `151-R9` honoured |
| `159-P7` | 🟡 **PARTIAL, third pass, and the caveat is new** | No LATAM country other than Brazil has a binding **synthetic-media labelling** instrument in force. But **Peru's Law 31814 regulation took effect January 2026** as a general risk-based AI regime, and **Mexico's copyright and labour amendments passed both chambers in April 2026 and await DOF publication**. Whether 31814 carries a labelling duty is **unverified from here** (`159-G2`) — the prediction is not scored a clean hit while its decisive fact is unread |
| `159-P8` | 🥇 **HIT** | `158-G1`'s 指針 was **not probed** this pass and the 告示 has not issued. Recorded as NOT PROBED, distinct from probed-and-empty (`151-R9`) |
| `159-P9` | 🔴 **REFUTED by overshoot — five defects, three in the oracle** | Predicted "at least twice, at least one in an oracle". Measured **five** (D1–D5 in `compose/code/p159-leafmap/README.md`), all localisation, all inflating POPULATED. D5 would have published "every filer leaves 100 % of its notices table blank" against a document reporting 13,630 notices. The line is scored REFUTED because it **understated**, and that direction is the dangerous one |
| `159-P10` | 🥇 **HIT, 17th pass, and `158-R2` reproduced exactly** | `curl -sI` returned `HTTP/1.1 200 Connection Established` for **both** `afkzonagroup/rationale` **and** an invented `afkzonagroup/this-repo-does-not-exist-p159`. The controlled `git ls-remote` pair discriminated correctly: SHA for the real one, refusal for the invented one |
| `159-P11` | 🥇 **HIT, 8th reproduction of `148-R4`** | `gh api repos/.../contents` refused **both** unattached repositories while `git ls-remote` and `git clone` served them |
| `159-P12` | 🔴 **REFUTED** | The corpus is **exactly rectangular**: 85 filers × 11 sections = **935 files, no filer with any other count**. The "85 platforms" figure reproduces precisely and can be cited as a census of that snapshot |

## What this pass got wrong about itself

The sealed failure condition demanded a three-state verdict and got one — then needed a
**fourth** state (`TEMPLATE_ONLY`, for a file whose data rows are the template's own
pre-filled placeholders) and a **fifth** structural axis (`LONG` vs `WIDE`) that no state
count would have supplied. **The sealed line protected against the defect it could name and
not against the one it could not.** The thing that caught D5 was not a predicted state but
`head -2` on a single file whose number looked wrong.

Second: `159-P1a` is the clearest case this KB has produced of a prediction that **clears its
threshold and measures nothing**. It asked whether ≥ 20 % of filers leave 08 or 09 empty. The
answer is 87.1 % and the answer is worthless, because the template itself says the section does
not apply to them. **A falsifier has to be able to fail for the right reason.**
