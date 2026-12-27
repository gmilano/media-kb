---
industry: media
region: Global
updated: 2026-12-27
---

# Scorecard — pass 186 (the PUBLICATION-DEBT plane)

> Scoring rule, unchanged since pass 176: **HIT only if every clause holds.** A clause that cannot be
> tested is **NOT RUN / unpaid** — never HIT, never vacuous-pass (`172-P2`, `177-P3`).

| id | verdict | why |
| --- | --- | --- |
| `186-P1` | 🟡 **PARTIAL — and the refuted clause is the headline** | Clause 1 **HIT**: publishing the 34 cost **0** network calls. Clause 3 **HIT**: `make gate` reports **DEFECTS 0 / ACCUSATIONS 0** after, and table hygiene **0 header-as-data / 0 empty rows**. 🔴 Clause 2 **REFUTED BY CONSTRUCTION**: the 34 are now **34/34 = 100 % published**, and the pass-185 candidate-set rate stayed at **45.7 %**, because the two populations have **zero slugs in common** (`Trend 919`). |
| `186-P2` | 🟡 **PARTIAL** | Clause 2 **HIT**: the whitespace residual decomposes into **exactly 3** literal causes (double space, trailing space, CRLF) against a bar of ≤ 3. Clause 1 **NOT RUN**: four historical populations (pass 182's 120-body corpus, pass 183's "older half", pass 185's 468) were not reconstructed. The population-level claim is confirmed at **+2.5 points** (69.2 % → 71.7 %). |
| `186-P3` | 🔴 **REFUTED, and the single find is still a first** | Bar was **≥ 3** non-Globo LATAM media organisations holding a permissive repository, placed by their own grant file. **Found: 1** — `FolhaSP`, whose MIT body names `Grupo Folha`. `grupoabril` returned 0; `televisa-univision` holds 2 repositories with no grant on 15 spellings each; `uol` and `deltafolha` publish only GPL-3.0. |
| `186-P4` | ✅ **HIT — all three clauses** | **9** organisations new to this catalogue from the five `type:org` vocabulary terms (bar ≥ 8); **10** hold a permissive repository **verified by reading the file** (bar ≥ 4); **8 of 9 = 88.9 %** placeable by `Pattern 551` (bar ≥ 50 %). The one unplaced is `Verso-Lab` — `Verso Lab LLC` is a legal form only, and `Trend 879` forbids reading a region from it. |
| `186-P5` | 🟡 **PARTIAL — the clause and its own falsifier asked different questions** | The **falsifier** is not triggered: the sweep found **no 2026 LATAM instrument this KB does not already carry**. The **clause text** — *"LATAM's newest named instrument is still Brazil's PL 2338/2023"* — was **false when it was sealed**: Peru's Law 31814 regulation (January 2026) and Mexico's 2026-05-14 LFDA/LFT reform were already in these files at 17 and 36 occurrences (`186-D2`). |

**SCORECARD: 1 HIT (`P4`) — 1 REFUTED (`P3`) — 3 PARTIAL (`P1`, `P2`, `P5`).**

## The reading that matters more than the score

🥇🥇🥇 **Three of five clauses were defective in the same way, and all three were checkable for free
before the seal.** `186-P1`'s action and metric are disjoint populations held in two JSON files in the
same directory. `186-P5`'s clause contradicted the KB's own files. `186-P2`'s clause required four
populations nobody had kept. 🔴 **The pre-seal block of this pass re-derived nine denominators and
eight reproduced exactly — the discipline was applied to the NUMBERS and not to the CLAUSES.**
`Pattern 527` says a nomination's denominator is not a measurement. **The half this pass adds: a
prediction's population RELATIONSHIP is not a measurement either.**

## What this pass established, independent of its own predictions

1. 🥇🥇🥇 **`Trend 914` — `Pattern 551`, the region channel adopted one pass ago, is licence-family
   dependent:** it names an organisation in **40 of 69** permissive grant files (58.0 %) and **0 of 12**
   copyleft ones (0.0 %), because the GPL and AGPL print their own FSF copyright line. **Measured on
   81 files in 15 organisations.**
2. 🥇🥇 **`Trend 915` — the unfilled-template class is not Apache-specific.** Three MIT bodies grant
   rights to a holder they never name, in two literal forms: `Copyright (c) [year] [fullname]`, and
   `Copyright (c) 2024` with nothing after the year. **The second is well-formed and 2 B from
   canonical, so no byte test can see it.**
3. 🥇🥇🥇 **`Trend 916` — Deutsche Welle licenses its products and not its research: 0 of 9**
   editorial-AI repositories carry a grant file, while the SPOT geolocation stack (AGPL-3.0) and the
   KID2 tools (MIT) do.
4. 🥇🥇 **`Trend 917` — LATAM's media substrate exists and is copyleft or unlicensed**, which is the
   opposite of the EMEA pattern rather than a smaller version of it.
5. 🔴 **`Trend 918` — three versions of one nine-line holder-reader produced three different plausible
   wrong answers in one hour**, and `168-R1` (print the intermediate output) caught all four of this
   pass's instrument defects. **None was caught by reasoning.**
6. 🥇 **Two region corrections no query could have produced:** `OwnZones` → **EMEA** (`Edgeware AB`),
   `HBOCodeLabs` → the licensor **`WarnerMedia Direct, LLC`** rather than the brand in the login.

## Instrument defects, printed (`168-R1`)

| id | defect | what it would have shipped |
| --- | --- | --- |
| `186-D1` | `maxseries()` omitted `re.MULTILINE` | `Pattern` series read as **0** against a nomination saying 554 — would have restarted the series 554 headings below its floor |
| `186-D2` | a sealed clause written from memory of the corpus | a LATAM claim contradicting this KB's own 17 + 36 occurrences |
| `186-D3` | classifier knew 2 boilerplate classes and passed every other read | **88.4 %** placeability where the measured figure is **58.0 %** |
| `186-D4` | `\s` inside the year run matches a newline | the first line of the MIT grant returned as the copyright HOLDER |
| `186-D5` | first `Copyright` in an Apache body is §2's heading | `License. Subject to the terms and conditions of` as the holder of all 6 Apache bodies |

## Ledger

**Published this pass:** 89 new catalogued slugs (4,532 → **4,621**), 161 table rows (23,042 →
**23,203**), 81 licence bodies read and committed (1,281 → **1,362**), `Pattern` 554 → **557**,
`Trend` 913 → **919**, noise `#760` → **`#766`**. **1,280 HTTP requests over
`raw.githubusercontent.com`; `157-R3` not used, thirty-fifth pass.**

🔴 **`152-R0` stands, a thirty-sixth pass: nothing was filed, mailed or reported.** ⚠️ **And
`gmilano/media-kb` still ships NO licence file for its own 23,203 table rows — nineteen passes old.**
