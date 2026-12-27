---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 178 (the INHERITED-DENOMINATOR plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176`/`177` scorecards): a prediction is **HIT only if
> every clause holds**; a clause that cannot be tested is scored **NOT RUN / unpaid**, never HIT and
> never vacuous-pass (`172-P2`, `177-P3`).

## Facts measured BEFORE the seal (zero network — local artefacts only)

Recorded here so that nothing below can be read as having been predicted after the fact.

- 🔴 **Pass 177's corrected population of `287` has NO committed derivation.** `grep -rn 287` over
  `compose/code/p177-unreproducible-denominator/` returns **one hit, in `README.md` prose**. No
  script, no JSON, no TSV in that directory produces it. Re-derived from the artefact the nomination
  names — `p167-ownership/multi_hits.tsv`, 3,614 rows — as *bytes < 1,500 AND the title line names no
  licence family*: **1,730 sub-1,500 B rows, of which 272 name no family, over 271 distinct slugs.**
  **Not 287.** → `177-R1` reproducing **on the correction to `177-R1`**.
- 🔴 **`Pattern 516`'s prose contradicts its own code block.** The prose says the space is an
  **81-cell** cross product; the `STEMS × EXTS + IRREGULAR` listing printed directly beneath it
  yields **10 × 8 + 5 = 85**. Nomination 2's "50 cells were missing and 42 remain unprobed" is
  `81 − 31 = 50`, then `50 − 8 = 42` — arithmetic on the **prose** number.
- 🔴 **And the subtrahend is wrong too.** Two of pass 176's 31 hand-typed spellings —
  **`LICENSE.MIT` and `LICENSE.other`** — are **not cells of the product at all**, so
  `|SPELL ∩ p176| = 29`. Measured: **56 cells were missing at pass 176** (published: 50) and
  **48 remain unprobed** (nomination 2's bar: 42). Pass 177's own 8 are all genuine cells.
- 🔴 **`176-D2` is still live in the call path.** `p176-uncovered-row/refingerprint.py:30` places
  `COPYRIGHT` at index 9 of `SPELL_B`, **ahead of `COPYING.md` at index 12** — the exact ordering
  `Pattern 516` says must not exist. Unfixed for a third pass.

## Predictions

| id | claim |
|---|---|
| `178-P1` | **Nomination 1 (READ THE 287).** Clause 1: the stated **287 does not reproduce**, and the honest population is **260–280**. Clause 2: reading **every** row of it finds **≥ 5 explicit prohibitions** and **≥ 15** of the two-grant specification class (`Pattern 512`). Falsifier: < 5 prohibitions, which bounds the SMPTE finding to SMPTE. |
| `178-P2` | **Nomination 2 (RE-SWEEP AT THE FULL CROSS PRODUCT).** Clause 1: the remaining-cell count is **≥ 46**, not 42. Clause 2: re-probing the no-grant population at **every** remaining cell recovers **≥ 3 further grants**. Clause 3: **≥ 1** of them is a repository for which this KB already publishes a positive licence family from a **non-file** source (README, `composer.json`, `datapackage.json`). Falsifier for clause 2: 0 further grants, which would bound the hole to `LICENCE.txt`/`License.txt`. |
| `178-P3` | **Nomination 3 (FIX `176-D2`).** Sorting `COPYRIGHT` after every `COPYING*` and `LICEN[CS]E*` spelling **removes the only standing accusation** (`jgm/pandoc`) **and introduces none**. Falsifier: a new accusation appears — which would mean the order was load-bearing somewhere. |
| `178-P4` | **Nomination 4 (THE 101 BARE CITATIONS).** **≥ 60** of the 101 sit in rows whose surrounding claim is about marking or watermarking (genuinely Art. 50(2)) and **≤ 10** are about a disclosure duty (50(1)/(4)). ⚠️ The sub-article map is written **before** the regex this time (`177-D2`). Falsifier: ≥ 25 about disclosure, making the looseness substantive. |
| `178-P5` | **≥ 5 new agents/repos verified by READING the licence file**, every slug novelty-checked at 0 prior occurrences across all eight content files **before** it is written, 0 padding rows. |
| `178-P6` | **`Trend 850`'s second independent test.** The mandated roundup probes return **≥ 80 % already-held** named projects, while `search/repositories` re-pointed one level down returns **≥ 5 novel slugs** in the same pass. Saturation is a property of the **channel**, not the industry. Falsifier: the mandated probes return ≥ 3 novel named projects. |
| `178-P7` | **LATAM is not thinnest on every axis — an 18th pass**, stated per axis, with the probed denominator printed (`172-D2`). |
| `178-P8` | **`eur-lex.europa.eu` unreachable — a 43rd pass**, refusal attributed to the **host** with the proxy's own message printed, two positive controls printed, never read as a 404 (`165-R14`, `171-R1`). |
| `178-P9` | **The instrument breaks ≥ 1 further time.** ⚠️ Clause 2 of `177-P6` is **deliberately not re-sealed**: pass 177 broke a twenty-pass "the KB is right wherever it accuses" streak on `tsukumijima/jikkyo-api` and the break is recorded, not rounded. This pass predicts **≥ 1 further published cell is wrong in the KB's favour-or-against**, and commits to printing it either way. |

## Nomination-1 population, frozen at seal time

`compose/code/p178-unread-population/pop287.json` — **272 rows / 271 slugs**, written before the
first search and committed in this seal, so that the population this pass is scored against cannot
be re-chosen after the result is known (`177-R1` / `Pattern 518`).

## Declined, a TWENTY-SEVENTH pass

`152-R0` stands: an unattended pass may **BUILD** and may **not PUBLISH outward**. Nothing will be
filed, mailed or reported to any maintainer, regulator, standards body or directory.
