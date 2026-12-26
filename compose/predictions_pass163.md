---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 163 — sealed predictions

> **Written BEFORE the first search of this pass.** Nothing below was written with knowledge of a
> single search result or a single byte of network output from this pass: the only commands run
> before sealing were `command -v` tooling probes, `grep`/`sort` over files already in the clone, and
> the two local extractors named in §5. Scored in `predictions_pass163_scored.md` at close. Pass
> number measured from the repository (`compose/predictions_pass162.md` is the newest and has a
> `_scored` twin, so 162 is CLOSED), **not** from `rotation.json` — whose `last_status` describes
> **healthcare pass c52** in Spanish with `pase cNN` / `## PNNN` / five regions, and which states in
> its own words that those conventions are not this KB's.

## Measured BEFORE sealing, and therefore NOT predictions

1. **Tooling.** `python3` (**3.13.18**, unchanged passes 157–163), `pdftotext`, `pandoc` (3.1.3),
   `xmllint` (libxml 20914), `jq` (1.7), `unzip`, `gh` (2.89.0), `git` (2.43.0), `curl` (8.5.0) are
   **PRESENT**. **`sqlite3` is MISSING — a sixth consecutive pass**; `in2csv` and `csvstat` likewise
   absent. All table arithmetic is Python's `csv`/`json`/`hashlib`.
2. **Local series maxima**, read from the FILES with numeric sort, never from `rotation.json`:
   `## Pattern 476`, `## P73`, `## Trend 708`, noise `#555`. This pass therefore opens at
   **Pattern 477**, **P74**, **Trend 709**, noise **`#556`**. The rotation field still says
   `media: 198` — now **357 ids behind the files** — and `noise_series_next` says 497, **58 behind**.
   The gaming rule applies a **sixth consecutive pass**: publish from
   `max(noise_series_next, local maximum READ IN THE FILES) + 1` = `max(497, 555) + 1` = **556**.
3. **The `#525` hole persists** and is again NOT repaired; renumbering would break every citation
   above it.
4. **Conventions, measured in code, not inherited:** English. The six non-trending content files
   (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
   `intel/market.md`, `compose/patterns.md`) **append at EOF**. `agents/trending.md` and
   `repos/trending.md` **prepend** a `## YYYY-MM-DD (pass NNN)` section after the intro block (163
   dated sections standing in each, oldest 2026-11-21). `intel/market.md` carries **four `###`
   regions** (North America, EMEA, APAC, LATAM — **no `### Global`**) under a per-pass
   `## Opportunities by region — pass NNN` anchor, plus a `## Pass NNN — cross-region reading`.
   Instruments live in `compose/code/pNNN-slug/`.
5. **Both populations are re-measured before any network call, because a nomination's claim about
   what is on disk is an unusable token (`158-P0`) — and it was wrong again.** Nomination 2 asserts
   **483** `UNKNOWN` rows; the extractor committed last pass, re-run unchanged over the catalogue as
   pass 162 left it, reports **488**. Nomination 3 asserts **1,230** MIT-badged rows; the forward
   extractor reports **1,384** distinct repos published as MIT. Both nominations were written against
   the catalogue *before* pass 162 appended to it.

   | population (re-measured, this pass) | distinct repos |
   |---|---|
   | published **MIT** (forward, `extract_pop2.py`) | **1,384** (18 flagged dual-licensed) |
   | published **non-permissive** total | **1,275** |
   | — of which **RESTRICTIVE** | 787 |
   | — of which **UNKNOWN** (`NOASSERTION` / `?` / none) | **488** |
   | MIXED, excluded | 32 |
   | rows scanned | 8,882 |

6. **Nomination choice, declared before searching. This pass TAKES all three**, because 1 is the
   🥇🥇🥇 and 2 and 3 are the *same network channel* — one `raw` sweep over licence files answers both.
   Nomination 4 (report outward) is **DECLINED a TWELFTH time** under `152-R0`: an unattended pass may
   BUILD and may not PUBLISH outward.

## The predictions

### Nomination 1 — the §J series as a committed artefact (PRIMARY)

* **`163-P1`** — At least one of the three replacement dataset codes (`isoc_e_aits`, `isoc_e_aitn`,
  `isoc_e_aips`) is reachable over `raw.githubusercontent.com` in a **SECOND, independent
  repository** — not `datasets/europe-business-ai-use` and not a fork of it — **and the EMEA §J 2026
  value reproduces at 70.7 %**.
  **Falsifier:** only one mirror exists, or the second mirror's §J value differs. Then the EMEA
  headline is **single-sourced** and must be labelled so everywhere it is quoted in `intel/market.md`.
* **`163-P1a`** — The **sha256 digests** published in the mirror's own provenance file **verify
  byte-for-byte** against what `raw` serves today. **Falsifier:** any mismatch. A mismatch is not a
  smaller finding than a match — it would mean the digest covers a *pre-transform* payload and the
  curated CSV is not the file that was hashed.
* **`163-P1b`** — If a second mirror is found it is **not** a curated data package but an **ad-hoc
  analysis repository**, and it **carries no licence file**. Falsifier: it is curated, or licensed.

### Nominations 2 and 3 — the licence sweep

* **`163-P2`** — Re-probing all **488** `UNKNOWN` rows at **20 spellings** finds licence files for
  **MORE than 10** of them, i.e. the 0.621 % that pass 162 published for the `UNKNOWN` stratum is a
  **floor set by the probe's reach**, not a rate. **Falsifier:** ≤ 10.
* **`163-P2a`** — The additional finds are dominated by **filename-stem variants** (`license.md`,
  `COPYING`, `LICENCE`) rather than by **case** variants of `LICENSE`. Falsifier: case variants
  dominate.
* **`163-P3`** — A sweep for version-scoped or date-scoped grant language (`up to and including
  version`, `from version`, `as of`, `prior to`, `until version`, `starting with`) across the licence
  files of the **1,384** MIT-published rows finds **at least 3 more** repos whose MIT grant is
  **historical** — i.e. `162-R5` is a class, not a curiosity. **Falsifier:** fewer than 3.
* **`163-P3a`** — At least one of those has **> 1,000 stars**, because pass 161 measured defects
  **9× concentrated** in the high-star stratum (nobody relicenses a project nobody uses). Falsifier:
  all are below 1,000.

### The research arms

* **`163-P4`** — The four per-region probes each return **at least one in-force instrument or primary
  measurement absent from every file in this KB**, and **LATAM is the thinnest** of the four.
  Falsifier: any region returns nothing new, or LATAM is not thinnest.
* **`163-P5`** — **`162-G4` CLOSES.** LATAM *does* publish a media- or information-sector AI adoption
  figure, reachable through the **Portuguese** channel (Cetic.br / TIC Empresas sector tables) rather
  than the Spanish one. This follows this KB's own twice-measured lesson that **nobody re-tests a gap,
  because a gap reads like a finding** (`160-P5`). **Falsifier:** no sector breakdown exists for
  LATAM, in which case `162-G4` is a fact about the world and not about the query — which would be the
  first time in three passes.
* **`163-P6`** — A secondary roundup misstates a star count or a licence **an EIGHTEENTH consecutive
  time**. Falsifier: every roundup figure checked this pass agrees with the measured one.
* **`163-P7`** — The prescribed instrument from the previous pass **breaks in the hand a SEVENTH
  consecutive time** — i.e. some gate, matcher or extractor this pass inherits or writes produces at
  least one false positive that only reading the output catches. Falsifier: every instrument run this
  pass is clean on first execution.

## What would make this pass a failure

Finding a second mirror and **not** verifying the digests; or publishing the 20-spelling result
without a **control arm** (a repo known to have no licence file, and one known to have one), since
healthcare `c52` measured that without a control a malformed qualifier and a genuine zero look
identical; or appending a single row to any catalogue file whose licence cell was not read **from the
cell**.
