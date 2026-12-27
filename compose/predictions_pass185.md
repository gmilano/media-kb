---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 185 (the UNPUBLISHED-READ plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176`–`184` scorecards): a prediction is **HIT only if
> every clause holds**; a clause that cannot be tested is scored **NOT RUN / unpaid**, never HIT and
> never vacuous-pass (`172-P2`, `177-P3`).

## Facts measured BEFORE the seal (zero network, ONE tree)

`177-R1` / `Pattern 527` are standing law: **a nomination's denominator is not a measurement.**
`Trend 883`: both halves of a figure must come from the **same tree**. All four of pass 184's
nominations were re-derived first, frozen in
`compose/code/p185-corpus-screen/{preseal.py,preseal.json,remainder_frozen.json}` inside this seal
commit, so no population can be re-chosen once a result is known.

- 🥇🥇🥇 **EVERY DENOMINATOR OF NOMINATION 1 REPRODUCES EXACTLY — THE FIRST TIME IN THIRTEEN PASSES
  THAT A NOMINATION'S FIGURES DRIFT BY ZERO ON ALL AXES.** Nomination 1 prices the catalogue at
  **4,497** distinct slugs, **3,803** carrying a URL and a licence token, **22,912** table rows, a
  committed body corpus of **1,188**, and **196** unread permissive rows. Re-derived here on one tree,
  with the definitions printed in `preseal.py`:

  | figure | nomination 1 said | re-derived, this tree | drift |
  | --- | --- | --- | --- |
  | distinct catalogued slugs | 4,497 | **4,497** | **0** |
  | slugs with URL **and** licence token | 3,803 | **3,803** | **0** |
  | table rows | 22,912 | **22,912** | **0** |
  | committed licence bodies | 1,188 | **1,188** | **0** |
  | unread permissive rows from the 19 orgs | 196 | **196** | **0** |

  ⚠️ **This is not luck and it is not a reprieve for `Pattern 521`.** Pass 184 is the first pass that
  re-derived its denominators **after its own growth** and froze them in
  `p184-roster-axis/postgrowth.json`. **The remedy works; the twelve prior drifts were caused by
  pricing a nomination against the pre-growth tree, exactly as `Pattern 521` says.** The claim being
  retired is not "denominators drift" but "denominators drift *unavoidably*".
- 🥇🥇🥇 **NOMINATION 2 IS HALF-REFUTED BEFORE THE SEAL, ON ITS OWN POPULATION — AND THE CLASS
  `Pattern 544` WAS BUILT TO FIX IS `0` OF `135` RESIDUALS.** It asks that scoring `Pattern 547` over
  "all ~300 committed MIT bodies" put the exact rate **≥ 60 %** *and* that the residual be dominated
  (**≥ 50 %**) by the **second-copyright-line** class. Measured over every MIT body this KB holds —
  MIT defined by the **flattened grant verb** (`167-R5`), never by filename or badge:

  | population | `Pattern 544` | `Pattern 547` | lift |
  | --- | --- | --- | --- |
  | **all 468 committed MIT bodies** (415 scoreable, 53 not) | 232/415 = 55.9 % | **278/415 = 67.0 %** | **+11.1 pt** |
  | **446 distinct (repo, content) bodies** (395 scoreable, 51 not) | 214/395 = 54.2 % | **260/395 = 65.8 %** | **+11.6 pt** |

  **Clause 1 HOLDS** (67.0 % ≥ 60 %). ⚠️ **But the corpus is `468`, not "~300" — the nomination
  understated its own population by 56 %**, which is the thirteenth instance of `Trend 851`, surviving
  in the *size* of a population even in the pass where every *catalogue* figure reproduced.
  🔴 **Clause 2 is REFUTED, and by the wrong class winning:** of the **135** residuals on the distinct
  population — **a non-canonical TITLE line 52 (38.5 %)**, **double spaces / reflowed whitespace 45
  (33.3 %)**, **a SECOND copyright line 36 (26.7 %)**, literal backslash escapes 1, unexplained **1**.
  **The second-copyright-line class is 26.7 %, not ≥ 50 %.** And
  🥇🥇🥇 **`byte/character difference in the holder` — the single class pass 183 built `Pattern 544`
  to repair and was credited 63.6 points for — accounts for `0` of the `135`.** Pass 184 proved the
  repair was worth **0.0 points** on 120 bodies; on **446** its target class **does not occur at all**.
  ⚠️ **Only 1 of 135 residuals is unexplained, so this decomposition is not a shrug** — it is a closed
  account, and it says the next term is about **titles and whitespace**, not holders.
- 🥇🥇🥇 **`185-F1`, FOUND IN THE PRE-SEAL AND NOT IN THE PLAN: PASS 184 READ `53` LICENCE FILES AND
  PUBLISHED `19` ROWS.** Of the 53 index-axis repositories whose grant file pass 184 fetched and
  verified, **34 (64.2 %) appear in no table in this KB**. **33 of the 34 have their licence body
  committed to disk** under `p184-roster-axis/bodies_index/` — read, byte-measured, family-resolved,
  and unpublished. The one exception is `swisstxt/cloudstack-cloud-controller-manager`, whose body is
  absent. ⚠️ **This KB has spent five passes nominating cheaper ways to FETCH and never once measured
  what it fetched and failed to PUBLISH.** The 34 are frozen by name in this seal.
- ✅ **Nomination 1's remainder population is PRE-COMMITTED.** The 196 unread permissive rows are frozen
  in `remainder_frozen.json` with org, licence badge, branch, stars and last push, from
  `indexaxis.json` — **zero network calls to build it**. By org: `abcnews` 64, `nrkno` 49, `SRGSSR` 44,
  `Yleisradio` 14, `svt` 10, `drdk` 9, `swisstxt` 6. **All 196 are absent from the catalogue**, so
  "new to this KB" cannot be re-decided later.
- 🔴 **`185-D1`, this pass's own defect, printed before it can be hidden (`168-R1`).** The first version
  of `preseal.py` reported `newest_pass_section = 185` — on a tree where **no pass-185 section exists**.
  Cause: the section regex `^##+ .*?\bpass\s+(\d{1,3})\b` matches
  **`## Nominations for pass 185`**, a *forward* reference written by pass 184. **A "newest section"
  detector that reads nominations counts the future as the past.** The figure is reported as
  `newest_pass_section = 185` in `preseal.json` and is **wrong**; the true newest *content* section is
  **184**. It changed no other figure, because slug dating uses the minimum.
- ✅ **CONTROLS, PRINTED NOT ASSERTED (`168-R1`):** of 1,188 committed bodies, **468 carry the flattened
  MIT grant verb and 720 do not**; **29** are named `NOTICE` and are excluded by name; the smallest MIT
  body is **927 B** and the largest **155,036 B** — the latter proving the population is *not*
  pre-filtered to the sub-1,500 B band every prior score was measured in.
- ✅ **Series maxima, read from the files, never from `rotation.json` (gaming's rule):**
  `Pattern` **550**, `Trend` **905**, noise `#752`. `rotation.json`'s `media` field says **198** and is
  **554 behind**; it is not a channel. Pass 185 publishes from **`#753`**.

## The sealed predictions

### `185-P1` — HARVEST THE FROZEN 196, AND RE-POINT THE AXIS AT R&D ORGS

Pass 184's nomination 1, unchanged in its bars.

1. Reading **60** of the frozen **196** yields **≥ 40** rows new to this KB.
2. The media-specific share of an **R&D-targeted** org set (`bbcrd`-class names, after `nhkrd`) is
   **≥ 2×** the **25.0 %** the broadcaster set returned — i.e. **≥ 50.0 %**.

**Falsifier on clause 2:** < 2×, which would say the `rd` suffix is a **naming convention** rather than
a content signal. ⚠️ **Region from the organisation's country of establishment only** (`Pattern 548`
step 7). ⚠️ **A 422 is not absence** (`168-R5`).

### `185-P2` — GIVE THE SCREEN ITS FOURTH TERM, AIMED AT THE CLASS THAT ACTUALLY WINS

Nomination 2's rate clause is **already HIT** above and its residual clause **already REFUTED**, so the
sealed question is the successor, priced on the population the pre-seal just measured.

1. Adding a **title-normalising term** — the residual's largest class at 52/135 (38.5 %) — to
   `Pattern 547` lifts the exact rate on the **446 distinct bodies** by **≥ 10 points** (from 65.8 %).
2. After that term, **whitespace** (45/135) is the largest remaining residual class.

**Falsifier on clause 1:** < 10 points, which would say non-canonical titles are **individually
various** rather than a small set of spellings — and would make byte-exactness unreachable by any
template term, closing the screen at ~66 %. ⚠️ **Zero network. `148-R3` stands: it is a SCREEN, never
an assertion.**

### `185-P3` — RUN THE INDEX AXIS IN SPANISH AND PORTUGUESE

Pass 184's nomination 3, unchanged. `Trend 903` is a zero produced by an English-language probe.

1. `radiodifusión`, `televisão`, `emisora`, `radiodifusora`, `Grupo` and `Globo` as `type:org` queries
   return **≥ 6** LATAM organisations **not in this catalogue**.
2. **≥ 3** of them hold a **permissive** repository.

**Falsifier:** < 3, which would make `globocom` genuinely the region's only permissive media substrate
on GitHub and close a question this KB has re-opened for four passes. ⚠️ **A language is not a region
(`168-R7`)** — region is assigned from the organisation's country of establishment, never from the
query that found it.

### `185-P4` — THE CORRECTION MARKER, BUILT AND SCORED

Pass 184's nomination 4. The token `CORRECTION-OF-OWN-RECORD` occurs **0** times in the eight content
files on this tree, measured in the pre-seal — so the baseline is clean.

1. Introducing a single literal marker token on correction rows and re-running `make gate` drops the
   accusation count by **≥ 15 %**.

⚠️ **`184-D2`: scope the instrument to PRIOR passes.** An instrument that reads this pass's own output
files sees all of this pass's slugs by construction and returns a rate of 100 %.

### `185-P5` — THE PUBLICATION GAP IS GENERAL, NOT LOCAL TO PASS 184

New this pass, from `185-F1`. Pass 184's 64.2 % read-and-unpublished rate is either a slip in one pass
or a standing property of how this KB harvests.

1. Across **every** `compose/code/*/bodies*` directory, **≥ 20 %** of committed licence bodies belong
   to slugs that appear in **no table** in this KB.
2. The gap is **not** concentrated in pass 184: **≥ 3** distinct pass directories each show a rate
   **≥ 20 %**.

**Falsifier on clause 1:** < 20 %, which makes the 34-of-53 a pass-184 slip and closes the question.
**Falsifier on clause 2:** < 3 directories, which localises it to the org/index axis rather than to the
method. ⚠️ **Zero network — every body is already committed.** ⚠️ **A body on disk is evidence the file
was READ, not evidence the row is CORRECT; this prediction measures publication, not accuracy.**

## Declined, and not re-nominated — a THIRTY-FIFTH pass

`152-R0` stands: an unattended pass may **BUILD** and may **not PUBLISH outward**. Nothing will be
filed, mailed or reported; no maintainer, standards body, directory, foundry or regulator will be
contacted. ⚠️ **And `gmilano/media-kb` still ships NO licence file** for its own 22,912 table rows —
**seventeen passes old**. Left for a human.
