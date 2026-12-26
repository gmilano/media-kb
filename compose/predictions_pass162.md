---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 162 — sealed predictions

> **Written BEFORE the first search of this pass.** Nothing below was written with knowledge of a
> single search result or a single byte of network output from this pass. Scored in
> `predictions_pass162_scored.md` at close. Pass number measured from the repository
> (`compose/predictions_pass161.md` is the newest and has a `_scored` twin, so 161 is CLOSED), not
> from `rotation.json` — whose `last_status` describes **healthcare pass c52** in Spanish with
> `pase cNN` / `## PNNN` / five regions, and which states in its own words that those conventions
> are not this KB's.

## Measured BEFORE sealing, and therefore NOT predictions

1. **Tooling.** `python3` (**3.13.18**, unchanged passes 157–162), `pdftotext`, `pandoc` (3.1.3),
   `xmllint` (libxml 20914), `jq` (1.7), `unzip`, `gh` (2.89.0), `git` (2.43.0) are **PRESENT**.
   **`sqlite3` is MISSING — a fifth consecutive pass**, so any table arithmetic is Python's
   `csv`/`json`. `in2csv` likewise absent.
2. **Local series maxima**, read from the FILES with numeric sort, never from `rotation.json`:
   `## Pattern 474`, `## P72`, `## Trend 701`, noise `#548`. This pass therefore opens at
   **Pattern 475**, **P73**, **Trend 702**, noise **`#549`**. The rotation field still says
   `media: 198` — now **350 ids behind the files** — and `noise_series_next` says 497, **51
   behind**. The gaming rule applies a **fifth consecutive pass**: publish from
   `max(noise_series_next, local maximum READ IN THE FILES) + 1` = `max(497, 548) + 1` = **549**.
3. **The `#525` hole persists** and is again NOT repaired; renumbering would break every citation
   above it.
4. **Conventions, measured in code, not inherited:** English. The six non-trending content files
   (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
   `intel/market.md`, `compose/patterns.md`) **append at EOF**. `agents/trending.md` and
   `repos/trending.md` **prepend** a `## YYYY-MM-DD (pass NNN)` section after the intro block.
   `intel/market.md` carries **four `###` regions** (North America, EMEA, APAC, LATAM — **no
   `### Global`**) under a per-pass `## Opportunities by region — pass NNN` anchor, plus a
   `## Pass NNN — cross-region reading`. Instruments live in `compose/code/pNNN-slug/`.
5. **The inverse population for nomination 2 is measured before any network call**, by
   `compose/code/p162-mirror-and-inverse/extract_nonperm.py`, which inherits every p161 defect fix
   (licence read from the **cell**, not the line; negations honoured; fences and separators
   skipped) and adds one: a cell naming **both** a permissive and a restrictive licence is
   `MIXED` and **excluded**, because *"GPL-2.0 (core) / MIT (SDK)"* is not a restrictive claim
   about the repo. Over **8,841 table rows** in the three catalogue files:

   | class | distinct repos |
   |---|---|
   | **RESTRICTIVE** (GPL/AGPL/LGPL/MPL/EPL/SSPL/BSL/Commons Clause/proprietary/source-available) | **787** |
   | **UNKNOWN** (`NOASSERTION`, `?`, no licence) | **483** |
   | **total non-permissive population** | **1,270** |
   | MIXED, excluded by the new rule | 32 |
   | no licence cell at all | 351 |

   **1,270 against pass 161's 1,374 — the two directions are nearly the same size**, which means
   the reverse-direction error has had the same opportunity to accumulate and none of the scrutiny.

6. **Nomination choice, declared before searching.** Pass 161 **declined** its 🥇🥇🥇 and said so in
   its own honest-limits section; `160-G5`/`160-G6` carried into this pass unrepaired as a result.
   **This pass TAKES nomination 1 (🥇🥇🥇, the mirror hunt) as primary**, and takes nominations
   **2 and 3 together** because they are the *same network call*: one badge census over both
   populations answers the reverse-direction rate and the badge-vs-cell disagreement count at once.
   Nomination 4 is **DECLINED for an ELEVENTH pass** under `152-R0` — an unattended pass may BUILD
   and may not PUBLISH outward; no maintainer, no regulator, no issue filed.

## The predictions

| id | claim | falsifier |
|---|---|---|
| `162-P1` | 🥇🥇🥇 **`isoc_eb_ai` appears in at least one public repository reachable over `raw.githubusercontent.com`** — nomination 1's sealed line verbatim. `161-G1` is a *channel* limit, and healthcare `c52` established a blocked `.gov` host can still yield primary text as a mirror in open source. | `search/code` for the dataset code returns nothing, or every hit is unreachable over `raw` |
| `162-P1a` | **the NACE breakdown can be READ from that mirror** — specifically a figure for *information and communication* (NACE J) — **without touching `ec.europa.eu`** | a mirror exists but carries only the dataset *name*, no values, or no J-sector row |
| `162-P1b` | the mirrored values, where found, will **disagree with the 62.52 % / 19.95 % pair** this KB published from secondary reporting in pass 161 — by reference year, by aggregation, or by both | the figures reconcile exactly |
| `162-P2` | 🥇🥇 **the reverse-direction defect rate EXCEEDS 0.80 %** over the 1,270-row non-permissive population — a wrong restrictive label attracts no scrutiny while a wrong permissive one eventually fails a client's counsel | rate ≤ 0.80 % |
| `162-P2a` | **the `UNKNOWN` stratum (483) carries a higher defect rate than the `RESTRICTIVE` stratum (787)**, because `NOASSERTION` is a *host metadata* artefact rather than a reading of a file | `RESTRICTIVE` ≥ `UNKNOWN` |
| `162-P3` | 🥇 **a badge-vs-cell comparison finds MORE defective rows than pass 161's byte-reading census did (>11)**, for a fraction of the work — which would demote byte-reading to a second pass run only where the badge says `NOASSERTION` | ≤ 11 |
| `162-P4` | at least **one of the four regions returns nothing relevant** for this plane and is written down as an **explicit gap**, not left silent | all four regions yield a placed finding |
| `162-P5` | `curl -sI` unusable as a verifier — a controlled real/invented pair returns **identical** headers (**18th**) | the pair discriminates |
| `162-P6` | eur-lex unreachable (**54th**) | it answers |
| `162-P7` | `gh api repos/.../contents` refuses a repo plain `git`/`raw` serves (**11th**) | it serves |
| `162-P8` | ≥ 1 defect in **this pass's own instrument**, caught by READING its output rather than by a control arm failing (**20th**) | the instrument runs clean |
| `162-P9` | a secondary roundup mis-states a licence or star count, **erring permissive** (**17th**) | all roundup claims check out |
| `162-P10` | the `search/repositories` **422 ambiguity** (`158-R1`) recurs for ≥ 1 repo in the badge census, and **no row is written from it** | no 422 in the batch |
| `162-P11` | **ACMA's April 2026 sector report is NOT mirrored** in any public repository reachable over `raw`, even if `isoc_eb_ai` is — a regulator's PDF narrative does not get mirrored the way a statistical dataset code does | an ACMA mirror is found |

## Why `162-P2` is the commercially load-bearing line

Pass 161's census answered *"is what we call MIT actually MIT?"* — the question a client's counsel
eventually asks, which is why the error rate there is low: it gets tested in the real world.
`162-P2` asks the question **nobody ever tests**: *"is what we call GPL actually GPL?"* A row
wrongly marked AGPL is never challenged, because the consequence is a studio quietly not using a
repo it could have used. **If the rate is higher, this KB has been destroying its own inventory**,
and the fix is free — the badge is one API call away.

## Pre-registered limits

* **`161-G1` may survive this pass.** If `162-P1` is refuted, the 62.5 % figure becomes permanently
  unusable at the J58–J60 granularity media actually needs, and that is to be **written down as a
  closed gap with a reason**, not re-nominated a third time.
* **The badge is not the file.** `161-R3` and `148-R3` stand: a badge is a *first-pass classifier*.
  Every disagreement this pass reports must be adjudicated by **reading the licence file over
  `raw`** before any row is called defective. A badge-vs-cell disagreement is a **lead**, not a
  finding.
* **No row will be silently corrected.** These files are append-only; defects are named with badge,
  bytes and verdict beside them.
