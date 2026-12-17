---
industry: media
region: Global
updated: 2026-12-17
---

# Sealed predictions — pass 118

**Plane taken this pass: `sports broadcast graphics & officiating`** — the plane pre-registered by
pass 117.
**Plane predicted for pass 119: `costume, props & continuity`.**

🔴 **ORDERING DISCLOSURE.** Pass 116's standing errand — *"SEAL PREDICTIONS BEFORE THE CENSUS"* — is
executed for the second consecutive pass. The prediction table below (`118-P1`…`118-P12`) was written
to this file at **04:34:51Z**, **before the first `WebSearch` and before the first
`gh api search/repositories` call of this pass.** Only `grep` over this repository — which touches no
network — preceded it. The scorecard of pass 117's predictions, further down, was written afterwards
and is labelled as such.

---

## 🥇🥇🥇 `118-O1` — `117-O3` FIRES ON THE PLANE `117-O3` ITSELF RECOMMENDED, AND THE NOMINATION SURVIVES ONLY BECAUSE IT IS RE-SCOPED

This was found by `grep` before any network call, and it is the most consequential pre-census result
this KB has produced.

Pass 117 sealed `117-O3`: *"The shelf predicate must include at least one probe at the plane's own
canonical name or acronym, or it will keep nominating sub-vocabularies of ground already censused."*
It then nominated `sports broadcast graphics & officiating` on a **7/8 zero** reading and annotated it
*"the canonical-name probe is `scorebug`/`sports graphics`, both zero."*

**Re-run under `virgin_v2`, the eight published probes reproduce exactly:**

| probe | pass 117 published | pass 118 raw | pass 118 **outside envelopes** |
|---|---|---|---|
| `sports graphics` | 0 | 3 | **0** |
| `instant replay` | 0 | 2 | **0** |
| `VAR system` | 0 | 2 | **0** |
| `Hawk-Eye` | 0 | 2 | **0** |
| `scorebug` | 0 | 3 | **0** |
| `lower third` | 0 | 2 | **0** |
| `goal-line` | 0 | 2 | **0** |
| `play-by-play` | 9 | 11 | **9** |

📌 **`virgin_v2` WORKS: 8/8 reproduced, where pass 117's raw re-run of pass 116's probes reproduced
0/8.** That is `117-O1`'s fix, validated out of sample. **But the reading built on it is still wrong**,
because the probe set was drawn entirely from **one vocabulary** — US broadcast-graphics jargon — and
the prior coverage of this plane sits in **another**:

| probe the shelf DID NOT RUN | hits outside envelopes | what is already published there |
|---|---|---|
| `officiating` | **4** | 🔴 **pass 19 published an EXPLICIT ZERO**: *"No open agent for officiating, VAR or rules adjudication was located at any star level"* (`agents/top.md:1911`) and *"No open-source officiating or VAR tooling"* (`verticals/solutions.md:1166`) |
| `scoreboard` | **10** | 🔴 **An entire censused section**: *"Group 2 — Scoreboard & overlay utilities (permissive, tiny, and the honest finding is their size)"* (`verticals/solutions.md:1133`) |
| `broadcast graphics` | **4** | `CasparCG/server` (GPL-3.0, 1,117★) censused three times over as the playout/graphics server |
| `VAR` (bare) | **6** | the officiating acronym, inside pass 19's zero |

🔴 **And the sports DOMAIN has been censused twice before**: pass 19 (`sports-media, live-event &
fan-engagement`) and pass 81 (`sports-rights, listed-events & live-sports-data`).

📌 **The correction, and it is sharper than `117-O3`.** `117-O3` said to probe *the canonical name*.
Both canonical-name probes (`scorebug`, `sports graphics`) returned a TRUE zero — the predicate was
obeyed to the letter and still failed. **The missing requirement is not canonicality but
REGISTER COVERAGE: a plane must be probed in the vocabulary of the PRACTITIONER (`scorebug`,
`lower third`) *and* in the vocabulary of the KB's own prior indexing (`officiating`, `scoreboard`),
because the KB indexes planes under the words IT chose, not the words the trade uses.**
⇒ Adopted as `virgin_v4`: **a plane is virgin only if it is zero under both registers, and the second
register is obtained by grepping the KB's own prior pass headings for the domain noun (`sport` ⇒ 523
hits across 8 files ⇒ the plane is NOT virgin).**

🔵 **The nomination is NOT abandoned — it is RE-SCOPED, and the re-scoping is the pass's thesis.**
Pass 19 measured the **data substrate** (`play-by-play`, `floodlight`, `roboflow/sports`) and published
a zero at the **agent** layer. Pass 81 measured the **rights** layer. What neither measured is the
**render and decision** layer between them: tracking-data→graphics compositing, AR virtual advertising,
replay/EVS operation, semi-automated offside, and goal-line adjudication. 📌 **And pass 19's zero is a
DATED CLAIM (2026-11-26), which makes it the rarest thing in this KB: a published absence this pass can
RE-TEST rather than re-assert.** Re-testing it is `118-P9`.

## 🥇🥇 `118-O2` — `117-O2` RECURS AT 100.0 %, AND THE FIX FOR IT REINTRODUCED IT

`117-O2` measured `dance` = 272 as **92.3 %** substring noise and prescribed: use tokens that cannot be
substrings of common words. Building the pass-119 shelf, I probed the **bare canonical noun** of each
candidate plane — the direct implementation of `117-O3` — and that is precisely what reintroduces
`117-O2`:

| token | `grep -F` raw | word-boundary raw | word-boundary, outside envelopes | substring noise |
|---|---|---|---|---|
| **`prop`** | **1,590** | **0** | **0** | 🔴 **100.0 %** |
| `casting` | 224 | 72 | 68 | 67.9 % (`broadcasting`, `podcasting`, `forecasting`) |
| `jury` | 23 | 5 | 2 | 78.3 % (`injury`, `jurisdiction`) |
| `festival` | 18 | 14 | 8 | 22.2 % |
| `continuity` | 64 | 58 | 54 | 9.4 % |
| `payroll` / `residuals` / `stunts` | 50 / 86 / 9 | 50 / 86 / 9 | 50 / 86 / 9 | 0.0 % |

📌 **`prop` = 1,590 raw and 0 real is the most extreme substring artefact this KB has measured — it
beats `dance`'s 92.3 % with a perfect 100.0 %**, and it would have read as the most heavily worked
plane on the entire shelf. ⇒ `virgin_v3` = **word-boundary match AND envelope exclusion**, applied to
every probe in the pass-119 shelf below. 🔴 **Three of six tokens are at 0.0 % noise, which is the
control: the predicate is not uniformly destructive, it is selective — so the correction is real and
not an artefact of the correction.**

🔴 **Consequence for the shelf pass 117 handed me: `costume, props & continuity` was rated *"3/5 zero,
⚠️ `costume` 11 still unread — read before spending"*. Under `virgin_v3` the plane's head noun `prop`
is at ZERO and `costume` at 8. The warning flag pass 117 attached to it was itself noise.**

---

## Predictions for pass 118 — sealed BEFORE this pass's census

| # | Prediction | Falsifier |
|---|---|---|
| **118-P1** | 📜 **Licence-metadata disagreement, FOURTEENTH consecutive industry.** ≥ 1 on-plane repository's API `license` field disagrees with its `LICENSE` **bytes**, and the modal mode is **`NOASSERTION`-vs-real-licence**. | no disagreement, **or** the modal mode is a mis-named licence |
| **118-P2** | 📭 **Licence absence remains the modal state.** Across the strict on-plane top 20, **≥ 50 %** ship **no licence file at all**, confirmed by bytes on both `main` and `master`. | fewer than 50 % |
| **118-P3** | 🔤 **Semantic capture, species named in advance.** The plane's most natural two-word English probe (`sports graphics`) is captured **≥ 80 %** at top-10 by **sports-results / fantasy / betting apps and charting libraries** — i.e. by the *subject* or the *generic graph*, not the *broadcast overlay*. 🔴 **Sealed as a REPEAT of `117-P3`, which FAILED at 0 % capture on `dance notation`. Re-predicting the same species on a different plane is the honest test of whether `117-P3` failed because the species is wrong or because `dance notation` is an unusually clean term.** | fewer than 80 %, **or** the captor is a collocation of the head noun |
| **118-P4** | ⭐ **The star census is blind again.** Head by `sort=stars` and head by `sort=updated` are **DISJOINT**, and the plane's most on-plane live artefact has **≤ 2★**. 🔴 **`117-P4`'s "head" ambiguity — which forced `116-P4` to be REFUSED as unscoreable — is closed here by definition: "head" = **the top 10 rows returned**, and "disjoint" = **zero `owner/repo` in common across those two sets of 10**. | the two heads share ≥ 1 repository, **or** the best on-plane artefact has ≥ 3★ |
| **118-P5** | 🌍 **Regional, gap class declared at sealing.** **≥ 60 %** of strictly on-plane repositories carry **no repo-declared, jurisdiction-bearing signal** and are assigned no region. 🔴 **Any "no code in region X" this pass publishes will have been probed on product, rule AND native-language handles, or it is published as "NOT SEARCHED".** | fewer than 60 % |
| **118-P6** | 🤖 **The agent layer is ≤ 2 artefacts.** At most two strictly on-plane repositories expose an LLM or agent integration (MCP server, function calling, embedded model, or an agent *skill*). 🔴 **Sealed knowing `117-P6` FAILED at 4. Repeating it on a plane where pass 19 already published a zero at the agent layer is a direct test of whether that zero has decayed.** | ≥ 3 expose one |
| **118-P7** | ⚖️ **Exclusive pair, arm A — binary with `118-P8`; exactly one MUST fail.** The plane's most-starred strictly on-plane artefact is **permissively licensed** (MIT / Apache-2.0 / BSD). | it is copyleft, proprietary or unlicensed |
| **118-P8** | ⚖️ **Exclusive pair, arm B.** It is **not** permissively licensed. 🔵 **Prior leaning, stated so the pair is not a free point: the plane's two known incumbents from earlier passes (`CasparCG/server`, `fly-scoreboard`) are GPL, so arm B is the expected winner and arm A is the one that would teach something.** | it is permissive |
| **118-P9** | 🏛️ **THE RE-TEST OF A PUBLISHED ZERO, and the pass's distinctive prediction.** Pass 19 published, on 2026-11-26, that **no** open agent for officiating/VAR/rules adjudication exists at any star level, and that there is **no** open-source officiating or VAR tooling. **That zero still HOLDS at the agent layer** — no league, federation, officiating authority or standards body publishes a maintained, permissively-licensed officiating repository. 🔴 **This also carries the institutional-supply law to `n = 5` if it holds.** | ≥ 1 such repository exists — in which case the law breaks AND a 3-week-old published zero is shown to have decayed, which is the more valuable outcome |
| **118-P10** | 📚 **Corpus.** **ZERO** on-plane artefacts **originate** a primary dataset (re-publishing a public dataset does not count). 🔴 **`117-P10` FAILED here (`michelledebock/Labanotation` originated a 240-image corpus). Re-sealed unchanged rather than weakened — a prediction edited after it fails is not a prediction.** | ≥ 1 originates one |
| **118-P11** | 🔬 **The measurer prediction.** This pass will find **≥ 1** defect in an instrument it built or inherited. 🔴 **ALREADY SATISFIED AT SEALING TIME, and declared as such rather than banked silently: `118-O1` (the shelf's register blindness) and `118-O2` (`prop` at 100 % noise) are both instrument defects found before the first network call. The prediction is therefore re-pointed to be non-trivial: the pass will find ≥ 1 FURTHER instrument defect AFTER the census begins.** | no post-census instrument defect found |
| **118-P12** | 🥇 **The register prediction — scoring an admittedly malformed seal.** `117-P12` predicted ≥ 1 law at `n⁺ ≥ 2` by the end of this pass, on a premise its own author annotated as FALSE before sealing it shut. **Prediction: it FAILS, and it fails on FORM — the register stays at zero laws at `n⁺ ≥ 2`, because `117-P12` was made contingent on pass 117's own future verdict rather than on a measurement.** 🔴 **Pass 118 does NOT get credit for the register being empty; it gets credit only for refusing to rescue a malformed prediction.** | the register reaches `n⁺ ≥ 2` by some other route, **or** this pass rescues `117-P12` by reinterpretation |

---

## The shelf for pass 119 — probes under `virgin_v3` (word-boundary **and** envelope-excluded)

🔴 **Every number below is word-boundary matched. The `grep -F` raw counts are shown where they differ,
because `118-O2` is the reason this column exists.**

| candidate plane | probe set, word-boundary, outside envelopes | reading |
|---|---|---|
| **costume, props & continuity** | **`prop` 0** (raw 1,590 — `118-O2`) · `props master` **0** · `continuity photo` **0** · `set decoration` **0** · `costuming` **0** · `wardrobe` 1 · `costume` 8 · `continuity` 54 ⚠️ | 🥇 **5/8 zero including the head noun at a TRUE zero.** ⚠️ **`continuity` 54 is near-certainly *business* continuity / *continuity of service*, NOT script continuity — pass 119 MUST decompose it by collocation before spending, exactly as this pass decomposed `prop`.** RECOMMENDED, conditional on that check |
| **film-festival submission & programming** | `FilmFreeway` **0** · `Sundance` **0** · `film festival` **0** · `festival programming` **0** · `submission fee` 1 · `screener` 3 · `festival` 8 · `Cannes` 3 · `Berlinale` 2 · `premiere` 12 | **4/10 zero.** Carried from pass 116 and 117's shelves, now in its third measurement. ⚠️ **`premiere` 12 is likely Adobe *Premiere*, a brand collocation — the `117-P4`/`aspirational-manifests` shape. Decompose before reading** |
| **stunts, safety & on-set risk** | `safety officer` **0** · `animal wrangl` **0** · `insurance bond` **0** · `intimacy coordinator` 1 · `stunts` 9 · `stunt` 16 | **3/6 zero.** 🔵 **Named here for the first time. Adjacent to the `production-finance & incentive` plane (pass 27) through `completion bond` 11 — scope that overlap first** |
| **below-the-line payroll, residuals & union rate cards** | `union rate` **0** · `SAG-AFTRA` 53 · `IATSE` 9 · `payroll` 50 · `residuals` 86 | 🔴 **REJECTED under `virgin_v4` — 1/5 zero and the two union acronyms are at 53 and 9 with ZERO substring noise. This is a WORKED plane and the one zero is a vocabulary gap inside it. `118-O1` applied prospectively to stop pass 119 repeating this pass's own error** |
| ~~sports broadcast graphics & officiating~~ | 8/8 zero in the practitioner register, **NOT zero in the KB's own register** (`118-O1`) | **WORKED THIS PASS**, re-scoped to the render-and-decision layer |
| ~~corporate AV & conference production~~ | 4/4 zero outside envelopes | **STILL VIRGIN**, still not taken: declared adjacency to `enterprise`, a separate industry in this rotation |
| ~~DOOH / digital signage~~ | `DOOH` 74 | **STILL REJECTED** — `117-O3` |

---

# POST-CENSUS — written AFTER the measurements, and labelled as such

🔴 **Everything above this line was written before the first network call of this pass, at 04:34:51Z.
Everything below it was written after. The division is the point of the file.**

## Scorecard — pass 118's twelve predictions: **3 hold · 9 fail**

🔴 **This is the worst scorecard in this KB's 118 passes, and the cause is nameable rather than
mysterious: the plane was sealed on the strength of pass 19's published zero at the officiating layer,
and that zero was false. Nine failures are largely one error propagating through nine predictions that
all assumed an empty plane.** The count is reported and not dressed up; the full working is in
`agents/trending.md`, the regional detail in `intel/market.md`, the byte evidence in
`repos/foundations.md`.

| # | Verdict | Measurement |
|---|---|---|
| `118-P1` | ✅ **HOLDS** (14th consecutive industry) | 10 of 11 disagreements are `NOASSERTION`-vs-real-licence ⇒ modal mode confirmed. 🔴 **Held on an artefact class the prediction never contemplated: a ten-member impersonation family** |
| `118-P2` | ❌ **FAILS** | **3 of 20 = 15.0 %** lack a licence file, against ≥ 50 % predicted. **MIT is modal at 11 of 20 = 55.0 %** — the first plane in 118 passes where absence is not modal |
| `118-P3` | ❌ **FAILS on clause 2** | Capture at top-10 of `sports graphics` is **80 %** (8 of 10 off-plane) ✅, **but the captor is `EA SPORTS` video games — a brand collocation of the head noun, which is the stated falsifier.** Same shape as `117-P4`'s .NET *Aspire* |
| `118-P4` | ❌ **DOUBLE FAIL** | The two heads **share `gpac/gpac`**; and the best on-plane live artefact is `nodecg` at **1,314★**, not ≤ 2★. 📌 **Scored cleanly because "head" and "disjoint" were defined at sealing — the ambiguity that made `116-P4` unscoreable is closed** |
| `118-P5` | ❌ **FAILS** | **16 of 34 = 47.1 %** unassigned, against ≥ 60 % predicted. The most regionally attributable plane this KB has censused (pass 116: 93.0 %) |
| `118-P6` | ❌ **FAILS** (2nd consecutive) | **≥ 6** agent-native artefacts, including an **MCP server for live broadcast graphics** at 0★ |
| `118-P7` | ✅ **HOLDS** | `nodecg/nodecg`, 1,314★, **MIT** 1,121 B → `858`/`6ba6d7415021`. **Robust to the "head" reading**: `SPX-GC` (444★) is also MIT |
| `118-P8` | ❌ **FAILS** | Correct — the exclusive pair behaved, exactly one arm failed. 🔴 **And the sealed "prior leaning" toward arm B was WRONG. Stating a leaning made the pair cost something, and it cost me** |
| `118-P9` | ❌ **DOUBLE FAIL — the pass's most valuable failure** | (a) pass 19's officiating zero **falsified** by `heldJan/X-VARS` (2024) and four MIT repos (2021-22); (b) **`ebu/ograf` — EBU, MIT, 158★, maintained — breaks the institutional-supply law at `n = 4`** |
| `118-P10` | ❌ **FAILS** (2nd consecutive) | `SoccerNet-XFoul`: **22,000 video-QA triplets annotated by 70+ referees**, originated on-plane. 🔴 **Re-sealed unchanged after failing in pass 117 rather than weakened, and it failed again — which is the correct outcome for an honest prediction** |
| `118-P11` | ✅ **HOLDS** | **Two post-census instrument defects**, both found by cross-check: the **404-body md5** fake family and the **existence gate's 422 false-negative**. Plus a third by pre-condition (pattern numbering) |
| `118-P12` | ✅ **HOLDS** | `117-P12` **fails on FORM**, as predicted; the register stays at **zero** laws at `n⁺ ≥ 2`; this pass declined to rescue it by reinterpretation |

### 🔴 Scoring `117-P12`, the prediction its own author annotated as malformed

`117-P12` predicted ≥ 1 law at `n⁺ ≥ 2` by the end of this pass, contingent on `R110-4`'s second
confirmation — a confirmation pass 117 then refused to grant, and said so in an annotation beneath the
seal. **Scored as written: it FAILS.** 📌 **And pass 117's own diagnosis is upheld in full — the defect
is in the prediction's FORM, not in its evidence. It was made contingent on the predicting pass's own
future judgement call rather than on a measurement of the world.** 🔵 **The rule stands and is
re-affirmed: predictions must be contingent on measurements, never on the predicting pass's verdicts.**

## Instrument defects found this pass — **four, and three were mine**

| # | defect | how it surfaced | fix |
|---|---|---|---|
| **1** | 🔴 **The shelf's register blindness** (`118-O1`): 8/8 practitioner-vocabulary probes read zero while `officiating` (4), `scoreboard` (10) and `broadcast graphics` (4) were non-zero, two of them carrying **published findings about this very plane** | `grep`, **before the first network call** | `virgin_v4` — probe the practitioner register **and** the KB's own prior indexing register |
| **2** | 🔴 **`prop` = 1,590 raw → 0 real: 100.0 % substring noise** (`118-O2`), the most extreme instance this KB has measured, and introduced by the bare-noun probe that was itself `117-O3`'s fix | `grep`, before the census, with 3 of 6 tokens at 0.0 % noise as the control | `virgin_v3` — word-boundary match **and** envelope exclusion |
| **3** | 🔴 **The `404`-body hash.** My `md5(LICENSE)` cluster detector ran `curl -sS` without `-f` or a status check; GitHub's 14-byte `404: Not Found` body hashes to a stable `3be7b8b182cc`, **fabricating a second "licence template family" of three repos that shared nothing but a missing file** — one of them legitimate | **Cross-check**: a known-good project appeared in a slop family | `curl -fsS` + reject bodies < 30 B |
| **4** | 🔴 **The existence gate false-negatives.** `search/repositories` returns 422 for `AllLiver/Froggi` and `AllLiver/FOSSO` while `raw.githubusercontent.com` serves both with HTTP 200. **The gate this KB certifies "43/43 URLs present" with fails CLOSED, in the direction that silently deletes real findings** | **Cross-check** against a second gate | 422 is **not** evidence of absence; metadata from search, existence from raw |

🔴 **Defect 3 is the one that should sting, and it is published in full: `compose/patterns.md`'s own
documentation of `norm_v18` warns, in its own words, *"Verify the fetched byte count before trusting it
— one control in this pass silently fetched a 14-byte 404 body."* I read that file this pass and
committed the documented defect anyway, in a NEW instrument.** 📌 **The lesson is not that the warning
was missing. It is that a warning written as prose does not propagate into the next instrument — only a
shared fetch helper would have. Prose documentation of an instrument defect is necessary and
demonstrably insufficient.**

🔵 **A fifth, caught by a pre-condition rather than after the fact:** the numbering notice at the head
of `compose/patterns.md` states the file holds **206** `## Pattern N` headings; it holds **390, with a
maximum of 350.** A collision check before writing caught that Patterns 207–209 were already taken;
this pass's recipes are **351–353**. 📌 **`117-O4`'s post-condition discipline worked, and a
pre-condition was cheaper than a post-condition here. Both are worth having.**

## Coinage

🔴 **Coinage freeze HELD for a third consecutive pass: ZERO `R` numbers coined.** The three candidate
laws — the **brand-collocation capture law**, the **register-coverage law** and the
**specification-hygiene law** — are written into `intel/trends.md` with their evidence **and their
refutation conditions** attached, where pass 119 can promote or refute them. 📌 **Coining a law in the
pass that watched a four-industry law die to a single counter-example would be exactly the error this
freeze exists to prevent.**

## Debt executed this pass, each named

(1) **Seal before the census: DONE**, 04:34:51Z, before the first network call; ordering disclosed.
(2) **`117-O1`'s `virgin_v2`: VALIDATED out of sample** — 8/8 published probes reproduced, where pass
117's raw re-run of pass 116's probes reproduced 0/8. (3) **`117-O3`'s canonical-name requirement:
OBEYED TO THE LETTER AND STILL INSUFFICIENT** — both canonical probes returned true zeros and the plane
was still worked (`118-O1`). (4) **`117-O4`'s structural post-condition on every market splice: RUN** —
`^## Opportunities by region$` = 1, **4/4** blocks inside it, each verified to sit after its own region
header and before the next. (5) **`healthcare` `c45`'s `sort=updated` census: 18th execution**, and it
earned its keep — the plane's most agent-relevant artefact has **0★**. (6) **Pass 104's
licence-by-BYTES discipline: executed on all 36 published rows**, producing a **sixth** licence state.
(7) **The fleet MIT byte-constant: `norm_v19` HOLDS 12/12** at `858`/`6ba6d7415021`, raw range
1,057–1,121 B, both negative controls refusing, **denominator declared as 11 on-plane files + 1 control
and not inflated** — and its **limit named** for the first time. (8) **Pass 109's URL hygiene:
36/36 re-verified present after writing**, 2/2 invented controls refused by both gates. (9) **Pass 102's
`G102-0`: positive controls beside every published zero** — `scoreboard overlay` = 252 beside the
Iberian zeros, `scorebug` = 175 beside `放送グラフィックス` = 0. (10) **Pass 103's star:fork detector:
fires TEN times**, after firing zero times in pass 117. (11) **Pass 114's operator control: one term per
query, zero boolean `OR`.** (12) **Pass 117's table auditor, in its CORRECTED form: 14,280 data rows,
1,921 separators, 0 empty rows, 0 header-as-data across the whole KB.**

## 🔴 A bad probe, published as a bad probe

`表格比分` (Chinese) returned **237** hits whose head is an 85,086★ Chinese NLP library and a book list —
pure substring noise. **No conclusion is drawn about the Chinese-language channel in either direction.**
📌 **This pass spent two of its four defects on exactly the confusion between a measured zero and a
broken instrument. It will not add a third by reporting a bad probe as a finding.** Korean
(`체육 중계`) returned a clean **0**, and Japanese `放送グラフィックス` a clean **0**, both with
`スコアボード` = 42 as the positive control.

## Standing policy, executed as sealed

🔴 **NO third-party code executed — 41st consecutive pass, and it is POLICY, not caution about this
particular malware family. The ten impersonation repositories' GitHub Pages download targets were
deliberately NOT fetched.** 🔴 **NO action toward any outside party: 0 issues, 0 pull requests, 0
comments, 0 contacts.** The `X-VARS` authors — whose unlicensed repository holds the best asset on the
plane — Vizrt, Ross Video, Telestream and Grass Valley, whose products ten repositories impersonate,
and GitHub itself all have someone worth notifying. **Each is a real outward action requiring a
person's approval, and nobody is watching live, so it is declared and NOT taken. Nineteenth
consecutive pass in this fleet.**
