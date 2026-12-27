---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 179 (the UNFETCHED-BODY plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176`/`177`/`178` scorecards): a prediction is **HIT only
> if every clause holds**; a clause that cannot be tested is scored **NOT RUN / unpaid**, never HIT
> and never vacuous-pass (`172-P2`, `177-P3`).

## Facts measured BEFORE the seal (zero network — local artefacts only)

Recorded here so that nothing below can be read as having been predicted after the fact.
`177-R1` / `Pattern 518` are now standing law in this KB: **a nomination's denominator is not a
measurement, and must be rebuilt before a pass is spent against its bar.** Rebuilt, all four of
pass 178's nominations price work against figures that do not reproduce — a **sixth** consecutive
reproduction, and the first in which the unreproducible figure is an *inventory of files on disk*
rather than a count of rows.

- 🔴 **Nomination 1's "≥ 1,000 already-fetched bodies" does not exist, on BOTH words.** The bodies
  committed in this repository number **179** (`p175-path-bound-grant/bodies` 125 +
  `p174-absent-exemplar/bodies` 54). Pass 178 read 272 licence files and pass 176 fingerprinted 780
  slugs, but **neither committed a body** — only summary JSON (`read272.json` keeps one `first`
  line per file; `refingerprint.json` keeps a title line). The addressable population, counted as
  *(slug, path) pairs whose grant path is already known*, is **431 pairs over 427 slugs**; unioned
  with the on-disk bodies the **ceiling is 593 slugs**. **Not 1,000, and 179 are "already fetched".**
  Frozen at seal time in `compose/code/p179-carve-out/pop_sealed.json`.
- 🔴 **The two populations the nomination treats as one are DISJOINT.** The 271 slugs of
  `read272.json` and the 156 hit-carrying slugs of `refingerprint.json` share **0** members
  (`271 − 271 = 0` in the index). The nomination's single number is the sum of two separate censuses,
  one of which (the 272) is bounded *by construction* at bytes < 1,500 — so the carve-out predicates
  it names (`are the property of`, `excluding the`) are being sought in the band where a grant file
  is too short to carve anything out.
- 🔴 **Nomination 2 is already confirmed before the seal, by its own three counters.**
  `make datescope` reads **195** occurrences of `2026-12-02` against the **181** pass 178 published
  hours earlier (**+14**), and `make coverage` reads **785** uncovered rows against the published
  **780** (**+5**). Pass 178 appended **+940 lines** after measuring. `Trend 852` / `Pattern 521`
  did not need this pass to be true — they needed the counter re-run.
- 🔴 **Nomination 3 undercounts its own target and misses the live defect.** There are **six**
  independent hand-typed spelling lists in the call path, not four — `p163/sweep.py` (20),
  `p176/small_sweep.py` (26), `p176/refingerprint.py` (31, `SPELL_A`+`SPELL_B`),
  `p177/verify_new.py` (85), `p178/crossprobe2.py` (85), `p178/verify_new.py` (85) — resolving to
  **four distinct SETS**. The three 85-cell lists are **set-identical**, so a shared module changes
  nothing for them. ⚠️ **But 3 of the 6 still violate `176-D2`**, and one of them is
  **`p178/crossprobe2.py`, written by the pass that published "`COPYRIGHT` sorted last at BOTH call
  sites" as `178-P3` HIT**: its `IRREGULAR` block — `COPYING.LESSER`, `LICENSE-MIT`,
  `LICENSE-APACHE`, `LICENSE-CODE`, `LICENSE.APACHE2` — is appended **after** `COPYRIGHT.*`
  (first `COPYRIGHT` at index 56, last `COPYING*` at index 83). Its sibling `p178/verify_new.py`,
  same directory, same pass, sorts `COPYRIGHT` last correctly. **`173-R5` reproducing inside a
  single pass's own new code, on the rule that pass claimed to have honoured.**
- 🔴 **`make asof` baseline, pre-append:** 52 as-of claims, 650 rows attributed, **1** postdating its
  own nearest claim (0.2 %), **AS-OF ACCUSATIONS: 0**.

## Predictions

| id | claim |
|---|---|
| `179-P1` | **Nomination 1 (THE ASSET-CARVE-OUT CENSUS), RE-PRICED.** Clause 1: the stated **1,000 does not reproduce** and the honest ceiling is **550–650 slugs** (sealed above at 593). Clause 2: fetching the 431 known-path pairs and sweeping them **word-bounded** (`178-D3`) for a carve-out PREDICATE finds **≥ 7** further repositories whose permissive grant excludes a named asset class — the nomination's 12-over-1,000 bar carried to the honest denominator, rounded down. Clause 3: **≥ 2** of them are rows this KB publishes as cleanly permissive. Clause 4: **every** hit is hand-read before it is a row (`176-R2`), and the published cell is checked before any accusation (`172-R3`, fifteenth). Falsifier for clause 2: < 7, which bounds the class to newsroom front ends. |
| `179-P2` | **Nomination 2 (COUNT AFTER YOU WRITE).** Re-running `make datescope`, `make asof` and `make coverage` **after** this pass's appends moves **≥ 2 of the 3**, and `datescope`'s occurrence count moves by **≥ 5** from this seal's 195. ⚠️ Pre-seal the premise is already carried (+14 / +5 since pass 178's publication); the prediction is about **this** pass's appends. Falsifier: all three stable, which would make the effect specific to the date audit. |
| `179-P3` | **Nomination 3 (RESOLVE THE 85-CELL SPACE ONCE).** Clause 1: a single committed `spellings.py` imported at the call sites removes **≥ 4** independent hand-typed lists. Clause 2: re-running the gate against it changes **0 published cells**. Clause 3: **the `COPYRIGHT`-before-`COPYING.LESSER` ordering measured above changes ≥ 0 and < 3 resolved cells** — i.e. the defect is real in the code and near-empty in the data. Falsifier for clause 2: any cell changes, which would mean one of the four lists was load-bearing. |
| `179-P4` | **Nomination 4 (THE BADGE WITHOUT A FILE).** Probing **≥ 40** catalogued rows whose badge and file layer are both known finds **≥ 3** further badge-without-file cases, and **≥ 1** is a repository this KB publishes a positive licence family for. ⚠️ `178-R4` is armed: `LICENSE` in a README can be `LICENSE_KEY`. Falsifier: 0, which makes `stukenov/broadcast-playout-engine` a singleton and the badge reliable in that direction. |
| `179-P5` | **≥ 5 new agents/repos verified by READING the licence file**, every slug novelty-checked at **0 prior occurrences** across all eight content files **before** it is written, **0 padding rows**. A row that returns nothing at the 85 cells is published as **ungranted**, never filled. |
| `179-P6` | **`Trend 850`'s third independent test.** The mandated roundup probes return **≥ 80 % already-held** named projects while `search/repositories`, re-pointed one level down, returns **≥ 5 novel slugs** in the same pass. Saturation is a property of the **channel**, not the industry. Falsifier: the mandated probes return ≥ 3 novel named projects. |
| `179-P7` | **LATAM is not thinnest on every axis — a 19th pass**, stated per axis, with the probed denominator printed (`172-D2`). |
| `179-P8` | **`eur-lex.europa.eu` unreachable — a 44th pass**, refusal attributed to the **host** with the proxy's own message printed verbatim, two positive controls printed, never read as a 404 (`165-R14`, `171-R1`). |
| `179-P9` | **The instrument breaks ≥ 1 further time — a 19th consecutive pass** — and it is printed either way, including when the break changes a conclusion. |

## Nomination-1 population, frozen at seal time

`compose/code/p179-carve-out/pop_sealed.json` — **431 (slug, path) pairs over 427 slugs**, plus the
**179** body files already committed, **ceiling 593**. Written before the first search and committed
in this seal, so the population this pass is scored against cannot be re-chosen once the result is
known (`177-R1` / `Pattern 518`).

## Declined, a TWENTY-EIGHTH pass

`152-R0` stands: an unattended pass may **BUILD** and may **not PUBLISH outward**. Nothing will be
filed, mailed or reported to any maintainer, foundry, regulator, standards body or directory.
