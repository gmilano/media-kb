---
industry: media
region: Global
updated: 2026-12-25
---

# Scored predictions — pass 142

Envelope: `compose/predictions_pass142.md`, sealed and committed **before the first web search** of
this pass (`126-R5`; the envelope itself is never annotated).

## Scorecard

**10 HIT · 2 REFUTED.** 🥇 **And for the sixth consecutive pass in this KB, the two refutations are
where the findings are.**

| # | Claim | Outcome | Evidence |
|---|---|---|---|
| `142-P1` | Step 6 ships: the voucher renders to a signed, dated export whose consent field validates against `fcc-provenance-consent` **without inventing a term** | ✅ **HIT** | Validates against the vendored `fcc.consent_request@1` on the first attempt. **Invented terms: 0.** But see `142-P12` — the vocabulary was complete and the *record* was not |
| `142-P2` | `Pattern 400`'s three bargained duties expressible in SQL on the pass-141 schema **+ exactly one column** | ✅ **HIT** | `vasg_ScanNoticeAt`, **1 column**, 18 → 19. All three expressed; **all three negative controls FAIL as required** |
| `142-P3` | The C2PA vocabulary is unreachable at its own host and reachable only as a **mirror inside a GitHub repository** | ✅ **HIT, and stronger than sealed** | `c2pa.org` and `spec.c2pa.org` = **NO_DNS**. The CAWG CDDL and the FilmCrewCodex schemas were read by **clone + bytes**. 🥇 **And the consent specification the claim assumed does not exist at all** |
| `142-P4` | The export verifies **offline**, tamper detected, with no C2PA tooling, so the C2PA limb is **vocabulary-only and labelled as such** | ✅ **HIT** | Ed25519, 64 B over 2,413 B canonical JSON; verified from files alone; flipping one letter of `territories` invalidates it. `c2patool` **ABSENT**; `external.manifest` declared `"none"` |
| `142-P5` | At **≥100 audited rows** the composite-licence rate **holds above 10%** | 🔴 **REFUTED** | **194 sampled, 164 read, 10 COMPOSITE = 6.1%.** Pass 141's 2-in-12 (16.7%) **was the adopted-platform tail**, exactly as the falsifier said |
| `142-P6` | **≥1 in 20** `search/repositories` results cannot be confirmed by `ls-remote` + raw GET | 🔴 **REFUTED — and the defect runs the other way** | **20/20 confirmed, 20/20 raw GET 200.** But `user:creator-assertions` returns **3** where `ls-remote` confirms **≥5**, and 🥇 **the three it hides are the three specification repos** |
| `142-P7` | The `141-R1` fix changes OpenCATS's `primary` off GPL **while leaving a genuinely dual-licensed control unchanged** | ✅ **HIT ×2** | OpenCATS → `CATS-PL` + `mplsecondary-mention-only`; `SonyResearch/Woosh` and `contentauth/c2pa-rs` stay COMPOSITE; `ChurchCRM` stays MIT single; `OpenMontage` stays AGPL-3.0 |
| `142-P8` | **≥3 of 4 regions** have a 2026-active instrument naming digital replicas / AI likeness | ✅ **HIT** | NA (NY 2026-06-09, CA signed 2026-09-16, WA 2026-06-11, NO FAKES advanced 2026-06-18) · EMEA (AI Act Art. 50 applying **2026-08-02**) · APAC (CAC measures + 日俳連 AI voice guideline **2026-10-15**). **LATAM: none in force** |
| `142-P9` | Probing **Colombia and Chile** surfaces an audiovisual-performer instrument in **≥1 of 2** | ✅ **HIT, 2 of 2 — closes `141-G6`** | Colombia: **Ley 1403 de 2010** (+ Ley 23/1982, Ley 1835/2017), cited by **Decreto 0658 de 2026**. Chile: **Ley 20.243** |
| `142-P10` | A census of `C2PA` / `content credentials` returns **≥1 permissive repo above 1,000★** | ✅ **HIT — and it inverts the plane** | **Three**: 31,156★ MIT, 6,855★ Apache-2.0 … 🔴 **and all three REMOVE watermarks.** The reference implementation is **470★** |
| `142-P11` | `rotation.json`'s `media` counter stale an **11th** consecutive pass | ✅ **HIT** | Field reads **198** against local maximum **`#302`** — **104 behind**. Corrections by passes 138, 139, 140 **and 141** all clobbered |
| `142-P12` | **Both directions** of the vocabulary gap are non-empty | ✅ **HIT** | A: **9 of 13** voucher fields unnamed. B: **21 of 24** terms with no column of their own, **16 of them REQUIRED** |

## The four results that are the pass

### 1. `Pattern 392` step 6 ships — and the specification it was written against does not exist

Pass 141 discharged `G66-7` with a query result. **Pass 142 produces a file a verifier can be
handed:** `compose/code/p142-evidence-export/out/` holds a 3,381 B evidence document, its 2,413 B
canonical serialisation, a 64 B Ed25519 signature and the 32 B public key, all committed, with an
independent 30-line verifier that reads **only those files** — no database, no network, no C2PA
tooling. It exits 0.

🔴 **And `Pattern 392` step 6's own premise is wrong in three independent ways.** It told three
passes to speak *"C2PA's vocabulary via `FilmCrewCodex`'s `fcc-provenance-consent` (Apache-2.0,
vendorable)"*. Measured: **there is no C2PA/CAWG consent assertion** (four candidate repos absent by
`ls-remote`; the DIF Consent Task Force exists, the specification does not); the CAWG repos that do
exist are **W3C Patent Policy (2004) for their normative text**, not Apache-2.0, and `LICENSE`
**404s** on all three while `license.md` answers at **880 B byte-identical**; and the only published
CAWG consent vocabulary is **four terms, all about training**. **Only the FilmCrewCodex half was
right** — and it is right: canonical Apache-2.0, 11,358 B, and its `fcc.consent_request@1` models
`likeness_kinds`, `alteration_types`, `replica_assets[].kind: scan`, `post_mortem` and a **required
`revocation`**. `Patterns 405` and `407`.

### 2. Validation was the cheap part; the provenance of each value was the finding

The consent document validated **first time, zero invented terms** — and that number alone would
have been publishable and useless. Instrumenting the mapper to label where each value came from
gave the real reading: **3 of 23 from the database, 11 derived from one string, 9 unavailable** —
with `territories` defaulting to **`worldwide`** and `valid_until` to **a guess**, and `revocation`
**required by the schema with no column anywhere in ChurchCRM**. 🥇 **A consent you cannot withdraw
in the database is not a consent record; it is a receipt**, and that is the product boundary.

### 3. "A mention is not a grant" is a property of every copyleft licence, and this KB fixed it one family per pass

`141-R1` was filed as an MPL quirk. Repairing it exposed **the same defect in two families nobody had
checked**: **GPL-3.0 §13 names the Affero GPL**, so every GPL-3.0 file scored AGPL-3.0; and the
**AGPL's own text contains the string `GNU GENERAL PUBLIC LICENSE`**, so every single-licence AGPL
repository scored **COMPOSITE — inflating the exact rate `142-P5` exists to measure**. The general
fix — **decide the family from the TITLE LINE, tie-break on bytes** (GPL-3.0 = 35,149 B,
AGPL-3.0 = 34,523 B, MIT-0 = 946 B) — replaced six one-off patches. `Pattern 408`.

### 4. The plane's adoption runs 66:1 against the plane

`guillaumemeyer/watermarks-remover` (MIT, **31,156★**) and `wiltodelta/remove-ai-watermarks`
(Apache-2.0, **6,855★**) against `contentauth/c2pa-rs` at **470★**, all pushed 2026-12-24.
Corroborated from the demand side by a July 2026 report of newsroom software **stripping the
manifest**. 🔴 **The engineering problem on this plane is not signing. It is survival.**
`Pattern 404`.

## Instrument breaks this pass — tenth consecutive, and this time SIX, all caught by controls

1. **`export_evidence.py` duty D3 asserted the wrong direction** — `(engaged + replicated) <=
   minimum` returned **PASS** for **1** engagement against a bargained minimum of **120**, rewarding
   the under-hiring the clause prevents. Invisible on the happy path; immediate under a negative
   control. v2 asserts the clause and adds a third verdict, **`NOT-ENGAGED`**. `Pattern 409`.
2. **Licence instrument v3 → three defects** (AGPL leaked through the MPL repair; every AGPL repo
   scored COMPOSITE; the probe **manufactured two absences**, one of them the reference
   implementation of the standard).
3. **Licence instrument v4 → three more** (`at your option` matched the GPL's **version**-choice
   clause; **every GPL-3.0 file read as AGPL-3.0**; **MIT-0 read as MIT**). v3, v4 and v5 are all
   published side by side.
4. 🔴 **The inherited quality gate reported clean on tables it never examined.**
   `p141-orphan-check/orphan_rows.py` only treats a row as a header candidate when **every** cell
   matches a closed list of generic column words; this pass's tables use descriptive headers, so
   **not one of them was examined** and the gate printed 0. v2 examined them and reported **12
   defects — all twelve its own false positives**, from two causes: it split rows on **escaped**
   pipes (`\|` inside shell snippets) and it matched the word *placeholder* anywhere in a row, which
   in a corpus that **reports other people's placeholders** flags the findings as the defect.
5. **v3 is clean and its coverage is printed per rule:** over the eight content files plus both
   prediction files — **15,855 data rows, 2,183 tables**, five rules with coverage **13,671–15,855**,
   **0 defects**. It found **two TRUE positives on the way**: a row published by an earlier pass
   carrying **6 cells against a 5-column header** (shifting `Consequence` to a bare date), and 🔴 **an
   empty header row `| | |` written by THIS pass**, in the licence-distribution table in
   `repos/foundations.md`. Both corrected in place, losing no information. **The gate caught its own
   author**, which is the only evidence that it is doing anything.

## 🔴 Residual, declared

- **`142-R1` — the 194-row audit was produced by v4, which carries the GPL→AGPL defect.** The
  **COMPOSITE verdict is unaffected** (both are single-family), so **`142-P5`'s 6.1% stands**; the
  **`primary` column's GPL-family split does not**, and the affected rows were re-derived with v5
  separately rather than left to be read wrongly.
- **`142-R2` — `vocab_gap.py`'s Direction B matches COLUMN NAMES, not meanings**, and says so in its
  own output. At least 3 of the 21 "missing" terms are **packed into one TEXT column**. **A term you
  must parse is not a term you can query**, but it is not a term that is absent.
- **`142-R3` — the export's signing key is generated per run.** The committed `.canonical` / `.sig` /
  `.pub` triple is internally consistent and independently verifiable; re-running the build replaces
  all four files. It attests **the export's integrity**, never the performer's consent, and the
  artefact says so in its own `signer.note`.

## Pre-registered shelf — debt for pass 143, in priority order

1. 🥇🥇🥇 **`revocation` IS THE PRODUCT. Build it.** Pass 142 found the one schema-required term with
   no column anywhere in the base, and a consent that cannot be withdrawn is a receipt.
   **Prediction to seal: revocation costs 1 table + 1 column, and a revoked consent can be made to
   invalidate the signed export by construction** (the export carries the consent's `status` and a
   content hash, so a revocation must either re-sign or demonstrably break verification).
   **Falsifier: it needs more than 1 table + 1 column, or revocation cannot be expressed without
   re-signing every historical export.** 🔴 **Do not start a new craft tier until this ships** — two
   consecutive execution passes have now each refuted their own specification, which is the argument
   for a third, not against it.
2. 🥇🥇 **Close `142-G6`: identify China's mandatory national labelling standard by its identifier.**
   It is the largest **enforced** market on this plane and **no repository in the census implements
   it**. **Prediction to seal: the standard has a GB/T-style identifier reachable via `search/code`,
   and ≥1 repository references it.** Falsifier: zero references, in which case the gap is real and
   is the opportunity. Probe in Chinese (**`标识`**, **`人工智能生成合成内容`**) per `3052-R7`.
3. 🥇🥇 **CHASE THE 30. One in six audited repositories has NO LICENCE FILE at any of 17 names on
   either branch (15.5%), and this KB publishes them in tables beside licensed rows.** They are not
   permissive by default; they are all rights reserved. **Prediction to seal: ≥1 in 5 of those 30
   state a licence somewhere OTHER than a licence file — in `README`, in `package.json`/`pyproject.toml`,
   or in a source header — so the absence is a PROBE artefact for at least a fifth of them.**
   Falsifier: fewer than 6 of 30, in which case the absence is real and every one of those rows needs
   a 🔴 marker in the published tables.
   *(The v5 re-audit that was going to be this item was run inside pass 142 instead: 11 of 35
   GPL-family rows reclassified, including `audacity/audacity`, and the corrected distribution is
   published in `repos/foundations.md`.)*
4. 🥇 **Test the manifest-survival claim (`Pattern 404`) instead of citing it.** Take one signed
   asset, run it through a transcode and a resize, and measure whether the credential survives.
   **Prediction to seal: it does not survive a re-encode by a tool that is not provenance-aware.**
   **This is the first debt on this list that needs no new vocabulary and no new region — only a
   file and `ffmpeg`.**
5. **Re-measure `141-G8`** (China's *"122,000 of 128,000 Q1 2026 short dramas"*, single-sourced) —
   **ranked 6th by pass 141 and displaced again by the build; it is now two passes old.**
   And **`142-G7`**: read `PL 2338/2023`'s text for synthetic-media labelling provisions, since its
   *status* is sourced and its *content* is not.
6. **`142-G9`:** China's enforcement counts (13,000 accounts / 543,000 items) are **single-channel,
   via law-firm and trade secondary sources.** No CAC release was read.
7. **Unusable-token list carries forward and gains:** **`content credentials` as a census query**
   (🔴 652 repos; top five are `redesigned-pancake`, a 2011 social-publishing app and a GPL-3.0
   dash-named repo — **zero on-plane**); **`c2pa` sorted by stars** (🔴 returns **watermark
   REMOVERS** in the top two — the plane's own noun ranks its opposite first); **`search/repositories`
   as a census of an ORGANISATION** (🔴 `user:creator-assertions` = 3 against ≥5 confirmed —
   `Pattern 406`); plus all of pass 141's: `call sheet`, `extras` in Spanish, `production management
   film`, `background actor`, `supporting artist`, `voucher`, `avail`, `casting`, `crowd simulation`
   qualified, `awk IGNORECASE` under `mawk`. **`curl -sI` and `WebFetch` remain RETIRED from this
   list as environment limits, not tokens** (`Pattern 403`), and 🔴 **`c2pa.org` / `spec.c2pa.org`
   join `eur-lex.europa.eu` and `www.sagaftra.org` on the NO_DNS list — probed once this pass, and
   no consecutive-pass counter incremented against them.**
8. **Noise series from the LOCAL counter: took `#303`–`#310` (Trends 520–527)** from local maximum
   `#302`. 🔴 **`rotation.json`'s `media` field read 198 — 104 behind, ELEVENTH consecutive stale
   reading; the corrections written by passes 138 (→283), 139 (→288), 140 (→295) and 141 (→302) ALL
   failed to survive.** Corrected to **310** at close in the knowledge that it may be clobbered
   again; **the LOCAL maximum in the files is the authoritative record and the field is advisory**
   (`Trend 527`). **`noise_series_next` belongs to other runners and was NOT touched — fourteenth
   consecutive pass.**
