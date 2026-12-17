---
industry: media
region: Global
updated: 2026-12-17
---

# Sealed envelope — pass 123 (2026-12-17)

**Plane: marine & water units / picture boats.** Pre-registered as top candidate by pass 122 and taken on
first appearance. **Sealed before the census, per the 8th-consecutive-pass discipline.**

## Predictions, sealed before the first search

| # | Prediction | Outcome |
|---|---|---|
| `123-P1` | The plane is virgin; pass 122's probe hits are its own shelf table | ✅ **HIT.** All 8 practitioner probes returned exactly 1 hit and **every one was `compose/predictions_pass122.md:352`** |
| `123-P2` | `marine coordinator in:name` = 0, with positive controls alive | ✅ **HIT.** 0, against `ais` 83,221 · `scuba` 2,603 · `nmea` 2,154 · `seamanship` 13 |
| `123-P3` | The plane's regulatory axis is MARITIME, not road — testing `122-P7`'s "the constraint is transport law" | ✅ **HIT, and it generalises in a stronger form than sealed.** The constraint is transport law, but **which object it attaches to varies by region** — APAC regulates the dive, EMEA the hull |
| `123-P4` | Licence modality will resemble pass 122's plane (permissive-thin, unlicensed-heavy) | 🔴 **FAIL, and the failure is the pass's headline.** The plane is not one modality: it is **copyleft at the deployable layer and permissive at the composable layer, without exception on either side** |
| `123-P5` | ≥ 5 real agents exist on the plane | ✅ **HIT, exactly 5**, all licence-verified by bytes. No sixth row padded |
| `123-P6` | A standards body or union will publish at least one open repository | 🔴 **FAIL.** Zero, across Marine Coordination, Water Safety Team, Latitude 32, Trident Marine, Marine Department, 5 Star Marine. **Second industry with this shape** |
| `123-P7` | NA will hold the regulatory instrument, per the fleet's standing pattern | ⚠️ **HIT ON THE LETTER, WRONG ON THE SUBSTANCE.** NA holds *an* instrument — but it is **Canadian** (Actsafe BC), and **APAC holds the real one** (AS/NZS 2299.4), inverting the pattern |
| `123-P8` | The 1,020 B MIT constant holds for a sixth industry | ✅ **HIT on length, 7/8 files** — ⚠️ **and NOT on digest.** See the correction below |

**Scoreboard: 5 hits, 2 FAILS, 1 hit-with-reservation. 🔴 The two fails are worth more than the five hits,
because `123-P4` replaces a plane-level question with a layer-level one and `123-P6` confirms a cross-industry
structural hole rather than adding a datum.**

## 🥇🥇🥇 The instrument correction of this pass — and it changes shelf verdicts retroactively

🔴 **THE SHELF POISONS ITS OWN VIRGINITY PROBE, AND IT DOES SO AT EXACTLY ONE HIT PER DECLINING PASS.**

A file-agnostic probe cannot distinguish **census coverage** from **shelf nomination**. Measured, with a
monotone series that leaves no room for interpretation:

| Candidate | File-agnostic probe | Where those hits are | **Content-only probe (`v10`)** |
|---|---|---|---|
| `set construction` | **4** | `predictions_pass119/120/121/122` — **shelved four times, taken zero times** | **0 — VIRGIN** |
| `carpentry` | **4** | the same four envelopes | **0 — VIRGIN** |
| `animal wrangl` | **4** | `predictions_pass118/119/121/122` | **0 — VIRGIN** |
| `animal actor` | **2** | `predictions_pass121/122` | **0 — VIRGIN** |
| `veterinar` | **2** | `predictions_pass121/122` | **0 — VIRGIN** |

📌 **Each declining pass adds exactly one hit. `set construction` has been on the shelf since pass 119 and
therefore reads as "4 hits, already touched" to the very probe meant to protect it.** 🥇 **So the longer a
plane waits on the shelf, the more CENSUSED it looks — and the probe's false-positive rate grows linearly
with the KB's own honesty about what it declined.** 🔵 **Pass 120 sealed that "the shelf is
self-poisoning"; this pass supplies the MECHANISM and the RATE.**

**The fix, committed as `v10`: probe the EIGHT CONTENT FILES ONLY** (`agents/top.md`, `agents/trending.md`,
`repos/foundations.md`, `repos/trending.md`, `verticals/solutions.md`, `intel/market.md`, `intel/trends.md`,
`compose/patterns.md`) **and exclude `compose/predictions_pass*.md` entirely.** Positive control on the same
predicate: `picture vehicle` **11**, `licence` **6,503** — the instrument still sees content.

🔴 **A SECOND defect in the same family, and this one retires a token.** `diver` → **139 hits, zero about
divers**: `divergence` 38, `divergent` 28, `diveris` 20, `diverge` 17, `diverging` 15, `diverse` 10,
`diversity` 6, `diverges` 5, `diverged` 4, `diverting` 2. 📌 **The first unusable token added to this KB's
list because of its OWN analytical vocabulary rather than the industry's** — `flat`, `pass`, `plane`,
`production` and `shelf` were all industry or process words; `diver` is poisoned by `divergence`, a word
this KB writes constantly about its own findings.

🔴 **A THIRD measurement defect, in the headline number itself.** The 146-repo census reports copyleft star
mass at **44.0 %** — **but neither `OpenCPN` (1,534★) nor `subsurface` (3,243★) entered the top 30 of ANY of
the seven queries**, so the two largest on-plane assets are outside the sample. Folding them in: **86.2 %
(5,463 / 6,337)**. 📌 **Pass 122's debt asked for `sort=updated` alongside `sort=stars`; the deeper defect
is the QUERY SET — `subsurface` is the upstream of dive logging and does not rank in the top 30 of
`scuba divelog`.** **Published with the number, not after it.**

## 🔴 Correction to a claim I nearly published as a replication

**`123-P8` was sealed as "the 1,020 B MIT constant holds for a sixth industry", and the length replicates:
7 of 8 MIT files normalise to exactly 1,020 B / 162 words.** **But my digest is `fe2a9817987f`, and
`healthcare c44`'s is `b854c0b41057`.** I reimplemented the normaliser from its published description
rather than running the code committed at `healthcare-kb compose/patterns.md:5281`.
📌 **This replicates the CONSTANT and not the INSTRUMENT. Reported as two claims, because a matching length
with a differing digest is exactly what a subtly different implementation produces — and calling it a
replication would have been the most plausible-sounding false claim available to this pass.**

## The one genuinely new object: a fourth licence state

`aphillips04/DiveSuite` — **MIT per API, `master/LICENSE.txt`, 1,069 B, containing literally
`Copyright (c) [year] [fullname]`.** `healthcare c44` published three states (file present / file absent /
prose-only with non-OSI riders). **This is a fourth: file present, OSI text byte-intact, grant UNEXECUTED —
no licensor named and no year.** 🥇 **And the normaliser detected it before anyone read it**: the strip is
anchored to `^copyright\s*(\(c\)|©)?\s*\d{4}`, `[year]` is not a year, the line survives, and the file lands
at 1,052 B / 166 words. **The 4-word excess IS the defect.** 📌 **First time an instrument in this KB found
a defect class it was not built to find.**

## Pre-registered shelf for pass 124 — probed with `v10`, hits READ, positive controls beside every zero

| Candidate plane | `v10` content-only probes | Reading |
|---|---|---|
| 🥇🥇🥇 **set construction, scenic art & the carpentry shop** | `set construction` **0** · `carpentry` **0** · `scenic artist` **0** · `set dressing` **0** · `greensman` **0** · `paint department` **0** — **6/6 TRUE ZERO** | **TAKE IT. Carried on the shelf since pass 119 and declined four times; `v10` shows all four "hits" were the shelf itself.** 🔴 **Four passes of deferral were bought with a measurement error. The debt is now overdue and the plane is the most-verified virgin candidate this KB has.** ⚠️ `flat` remains unusable |
| 🥇🥇 **catering & craft service** | `craft service` **0** · `caterer` **0** · `food safety` **0** · `catering` **4 — READ, and 3 of the 4 are the IDENTICAL Local 155 division list**, the 4th an incidental mention of crew movement | **Viable and effectively virgin.** ⚠️ Expect a pure-operations plane with little code — a known, repeatable shape after passes 122 and 123, not a discovery |
| 🥇🥇 **animal performers & wrangling** | `animal wrangl` **0** · `animal actor` **0** · `veterinar` **0** · `humane` **0** · `animal handler` **3 — READ, all three the SAME Local 155 list** | **Virgin on 4/5 practitioner terms**, and the fifth is one recurring fact, not coverage. Third of Local 155's eight divisions |
| ~~pyrotechnics, SFX & armoury~~ | `pyrotechnic` **10** across 8 content files · `firearms` **14** · `special effects` 5 · `armourer` 2 | ❌ **REJECTED — CENSUSED**, and heavily: it reaches `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md` and `compose/patterns.md` |
| ~~script supervision & continuity~~ | `script supervisor` **7** across 6 content files · `continuity report` 2 · `lined script` 4 | ❌ **REJECTED — CENSUSED** |

**Pre-registered debt for pass 124, in priority order.**
1. 🥇🥇🥇 **TAKE `set construction`.** It is the most-measured virgin plane in this KB's history (probed at
   120, 121, 122 and re-probed with a corrected instrument at 123). **Declining it a fifth time would now be
   a choice, not a precaution.**
2. 🥇🥇 **PROBE WITH `v10` — CONTENT FILES ONLY.** Never probe file-agnostically again: envelope metatext
   accrues at one hit per declining pass and will keep manufacturing false coverage.
3. 🥇🥇 **ASK THE LAYER QUESTION BEFORE THE PLANE QUESTION** (`123-O1`). "Is this plane permissive?" returned
   a useless average; "which layer is permissive?" returned a build decision in one sentence.
4. 🥇 **READ every non-zero `in:name` hit before publishing the count** (`123-O2`). Counted, this plane had
   2 picture-boat repositories; read, it had 0, and one matched on the OWNER handle.
5. 🔴 **RE-MEASURE CANADA, DO NOT RE-DECLARE IT ABSENT** (`123-O3`). One plane produced the region's only
   film-specific instrument from British Columbia. **Any pass writing "Canada absent" owes a probe first.**
6. 🔴 **DO NOT PROBE** `diver` (→ `divergence`), nor `production`, `fleet`, `transport`, `vehicle`,
   `cosmetic`, `flat`, `pass`, `plane`, `shelf`, `register`, `probe`, `marine` (→ `marinecoordinator` handles
   and the Local 155 line).
7. 🔴 **THE BLOCKED HOSTS REMAIN AN ENVIRONMENT SETTING, NOT A RESEARCH TASK** (`122-O7`, unpaid for a
   second pass). `eur-lex.europa.eu` is still the costliest. **Stop pre-registering primary-source reads this
   session cannot perform.**
8. **Restate the heading denominator N, measured.** **This pass: 5,442 headings** under `^#+ ` across all
   `*.md` at `HEAD` (pass 122 reported 4,660 on a predicate whose scope was not restated, so **the two
   numbers are not comparable and no trend line is claimed**).

## 🔴 Auditable hygiene

**Insertions only, 0 deletions**, across 8 content files plus this envelope. Frontmatter **9/9**; `region:`
closed vocabulary — **all values `Global`**; `^## Opportunities by region$` exactly **1**, with **4/4**
regional blocks inside it and **no region-only section**. Append-only preserved in both trending logs
(pass 123 above, pass 122 intact below). **Every repository slug published by this pass was
existence-gated via `repo:owner/name` and re-verified after writing; licences for the 12 headline repos were
confirmed by BYTES, and the remaining 138 census rows are declared as METADATA readings, not bytes.**
**`OpenCPN` is published as `UNRESOLVED`, never `absent`** (`122-O2`).

**CERO third-party code EXECUTED — policy, unbroken.** **CERO outward actions: 0 issues, 0 PRs, 0 comments,
0 contacts.** 🔴 **And this pass again had a strong case for one: the owner of `aphillips04/DiveSuite` has an
unexecuted MIT grant that a two-line commit would fix, and `deploynode7930/studiobinder` is an impersonation
front that gained 6★ in two days while catalogued. Both are real actions requiring a person's approval, and
nobody is watching live — so they are declared and NOT taken, for the 17th consecutive pass in this fleet.**

🔴 **ROTATION NOTE, recorded here because it cost this fleet five passes:** `media-kb` received passes
**118–122 on 2026-12-17 alone** (04:56, 07:03, 07:56, 08:58, 09:58 Z) while `globant-kb/rotation.json` still
read `next: 4` from **2026-12-16 05:58 Z**. **Five consecutive runs re-processed an industry already done.**
`healthcare c44` pre-registered this exact failure — *"the `rotation.json` push is the LAST step and the one
most often lost; if it drops, the rotation jams silently and the next pass spends its budget on an industry
just completed"*. 📌 **This pass therefore advanced the rotation FIRST and verified it on `origin/main`
before researching anything, so a crash would cost media's content and not the rotation. Pass 124 should do
the same: advance, verify, then work.**
