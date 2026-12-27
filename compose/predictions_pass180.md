---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 180 (the FROZEN-BUCKET plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176`–`179` scorecards): a prediction is **HIT only if
> every clause holds**; a clause that cannot be tested is scored **NOT RUN / unpaid**, never HIT and
> never vacuous-pass (`172-P2`, `177-P3`).

## Facts measured BEFORE the seal (zero network — local artefacts only)

`177-R1` / `Pattern 518` / `Pattern 527` are standing law here: **a nomination's denominator is not a
measurement, and must be rebuilt before a pass is spent against its bar.** Rebuilt, **all four** of
pass 179's nominations price work against figures that do not reproduce — a **seventh** consecutive
reproduction. Frozen in `compose/code/p180-frozen-oracle/{rebuild,preseal_n2,preseal_n3,preseal_n4}.json`
inside this seal commit, so no population can be re-chosen once a result is known.

- 🥇🥇🥇 **Nomination 1 is REFUTED on two of its three clauses before the seal, and the third is
  confirmed for a reason the nomination does not name.** Rebuilding the census from the working tree:
  **4,289 → 4,379 slugs (+90**, against a bar of ≥ 150 — **REFUTED)**; absent-from-oracle
  **18.3 % → 20.0 % (+1.68 pp**, against ≥ 2.00 pp — **REFUTED)**; recent/old ratio **3.78x → 5.75x
  (+1.97x**, against ≥ 0.4x — **CONFIRMED)**. ⚠️ **But the ratio movement is not the census.** Holding
  the census frozen and moving only the bucket window gives **5.76x**; holding the window frozen and
  rebuilding the census gives **4.07x**. Decomposed, the census rebuild is worth **−0.01x** and the
  bucket window **+1.98x**. **`gapdist.py` hardcodes `pass 165-174 (the last 10)` in its own source.
  At pass 180 "the last 10" is 170–179, and the stale artefact that actually produces the published
  number is a THIRD one the nomination never named** — not `multi_hits.tsv` (167), not
  `census_slugs.txt` (173), but the gate's own bucket boundary. Containment control: oracle-slugs-not-in-census
  **0** against both the frozen and the rebuilt census.
- 🔴 **Nomination 2's population is SIX, and its bar is eight.** *"Every catalogued slug that resolved
  to a `LICENSE-MIT`, `LICENSE-APACHE` or `LICENSE-CODE` cell"* re-derives, across **every** committed
  artefact that records a resolved cell, as **1 slug in `refingerprint.json` + 5 elsewhere = 6**. The
  sealed bar — *"≥ 8 repositories with two or more distinct grant files"* — **exceeds the population it
  is drawn from**, so the prediction is unreachable from committed artefacts by construction. The
  slugs already recorded with ≥ 2 grant files number **3**, and **2 of the 3** (`jgm/pandoc`,
  `quarto-dev/quarto-cli`) are `COPYRIGHT` + `COPYING.md` pairs — the `Trend 856` class, **not** the
  Rust dual-grant class the nomination is about. The class is therefore tested on **new** rows
  (`180-P3`) rather than against a six-member population.
- 🔴 **Nomination 3's premise holds and its denominator does not.** **14 of its 15 named candidate
  stems are absent** from the 135 cells — and **nine are named in this KB's own published prose**:
  `LICENSE-BSD` (3 occurrences), `LICENSE-APACHE-2.0` (2), `LICENCE-MIT`, `LICENSE_1_0`,
  `LICENSE.APACHE`, `license-apache`, `LICENSE-GPL`, `LICENSE.Apache-2.0`, plus `copying` (23).
  **A path this KB has published is evidence the cell exists, and it is local evidence** — `179-R1`
  one axis to the left, found without a single probe. But the *"780-slug population"* is the **record
  count** of `refingerprint.json`; the slugs with **no grant file at any probed cell number 624**.
  ⚠️ `NOTICE` (128) and `LICENSES` (82) are high and are **not** grant cells (`165-R12`) — they are
  excluded rather than counted.
- 🔴 **Nomination 4 clears its bar of ≥ 20 only on a term that is a LICENCE-FAMILY LABEL.** Grepping
  the eight content files for the seven nominated carve-out terms, with `Pattern 524`'s own section
  excluded from its corpus (`176-R2`), returns **38 distinct slugs — and 30 of the 38 carry only the
  word `BESPOKE`**, which in this KB labels a licence *family* (228 occurrences), not a carve-out.
  **Keyed by artefact class as `Pattern 520` requires, the figure is 8** — `SigmaHQ/sigma`,
  `duckduckgo/tracker-radar`, `guardian/frontend`, `idaholab/Malcolm`, `videojs/video.js`,
  `opendataservices/cove`, `openownership/cove-bods`, `openownership/lib-cove-bods` — **below the bar
  of 20, and REFUTED.** 🥇 **The nomination written to honour `Pattern 520` keys on a licence name in
  its own term list.**
- 🔴 **`168-R1`'s must-miss control is contaminated by this KB publishing it.**
  `grep -F zzz-must-miss-zzz` returns **1**, not 0 — pass 179 printed its own control token into
  `intel/market.md`. A corpus that records its own instruments eventually contains its own negative
  control (`176-R2`, `172-R3`). This pass uses a **fresh, unpublished** control token and will burn it
  the moment it publishes it.
- 🔴 **Sub-layer saturation, measured before choosing the plane.** `SMPTE 2110` returns **0** while
  `ST 2110` returns **75** — a **spelling** artefact, not an absence, and exactly `179-D1`'s class one
  layer up. Genuinely at 0 across all eight files: **`CPIX` (0)**, `Ad-ID` (0), `podroll` (0),
  `IAB Podcast` (0), with `multi-DRM` at 5, `Widevine` 16, `PlayReady` 15, `shaka` 125. **The
  content-protection KEY-EXCHANGE sub-layer is this pass's one-level-down probe** (`175-R4`).

## Predictions

| id | claim |
|---|---|
| `180-P1` | The mandated regional protocol **saturates at ≥ 80 % already-held** factual tokens, scored with `grep -F` (`179-D1`) and with controls printed (`168-R1`). `Trend 850`, fourth consecutive form. |
| `180-P2` | `search/repositories`, re-pointed one level down onto the key-exchange / content-protection sub-layer, returns **≥ 40 novel slugs in the same hour** the mandated searches saturate. |
| `180-P3` | Nomination 2's class, tested on **new** rows instead of its six-member population: **≥ 1 newly verified repository carries two or more distinct grant files**, both returning 200, and the published badge names only one of them. |
| `180-P4` | Probing the **absent stem cells** over a bounded population recovers **≥ 1 grant at a stem absent from the 135 cells**. Falsifier: 0, which closes the stem axis. |
| `180-P5` | **LATAM is not thinnest on every axis** — a **twentieth** consecutive pass. |
| `180-P6` | **My instrument breaks ≥ 1 way and the break is published** — a **twentieth** consecutive pass. Scored against the drafts, not the corrected output. |
| `180-P7` | `eur-lex.europa.eu` still answers **`000`/403** with the proxy message printed verbatim, attributed to the **host** and never read as a 404 (`165-R14`, `171-R1`) — a **45th** consecutive pass. |
| `180-P8` | **≥ 1 accusation a sweep raises against a published cell resolves in the CATALOGUE's favour** (`172-R3`, fifteenth reproduction, third consecutive positive one). |
| `180-P9` | The oracle gap is **structural, not a backlog**: after this pass appends its own rows, the absent-from-oracle count **rises again by ≥ 15** even though the census was rebuilt this pass. |
| `180-P10` | **≥ 1 of the web channel's "novel" names is a vendor, listing or product rather than a repository** (`168-R5`) — `Trend 850`'s fourth form. |

## What this pass may not do

`152-R0` stands, a **thirtieth** pass: an unattended pass may **BUILD** and may **not PUBLISH
outward**. Nothing is filed, mailed, posted or reported to any maintainer, foundry, broadcaster,
regulator, standards body or directory. ⚠️ And the fact about this KB is unchanged and now **twelve**
passes older: **`gmilano/media-kb` ships no licence file** and grants nothing for its own 20,000-plus rows.
