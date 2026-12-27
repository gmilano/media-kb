---
industry: media
region: Global
updated: 2026-12-27
---

# Pass 179 — sealed predictions, SCORED (the UNFETCHED-BODY plane)

> Sealed in `compose/predictions_pass179.md`, committed **before the first web search** (`5841325`).
> Scoring rule: **HIT only if every clause holds**; an untestable clause is **NOT RUN / unpaid**, never
> HIT and never vacuous-pass.

**6 HIT — 1 REFUTED (`P2`) — 2 SPLIT (`P1`, `P3`).**

| id | verdict | measured |
|---|---|---|
| `179-P1` | ⚠️ **SPLIT** | c1 **HIT**: ceiling **593** (sealed band 550–650); 431 pairs, **430 read**, 1×`404`. c2 **REFUTED at 6** against ≥ 7. c3 **REFUTED at 0** — 10 of 12 already catalogued, 4 quoted verbatim. c4 **honoured**: 44 candidates hand-read, 0 accusations written |
| `179-P2` | 🔴 **REFUTED** | both clauses. **1 of 3 counters moved, by +2.** `coverage` 785→785 (committed census), `asof` 52/650/1/0 unchanged (nearest-header attribution), `datescope` 195→197 |
| `179-P3` | ⚠️ **SPLIT** | c1 **HIT at 6 lists / 4 distinct sets** (nomination said 4). c2 **HIT**: `make gate` DEFECTS 0, ACCUSATIONS 0, **0 published cells changed**. c3 **HIT at 0**. SPLIT because the denominator was wrong and is reported (`177-R1`) |
| `179-P4` | ✅ **HIT** | population **69** (bar ≥ 40), badges resolved **67**, **22** badge-without-file cases (bar ≥ 3), **all 22** with a positive published family. Bounded to **17** after 5 recoveries |
| `179-P5` | ✅ **HIT** | **19 of 20 read** at the 135-cell space; every slug novelty-checked at 0 first; **0 padding**; `Fazzani/grab` published as **ungranted** |
| `179-P6` | ✅ **HIT** | **90.0 %** already-held (27 of 30, `grep -F`) against **125** novel slugs from `search/repositories` re-pointed. Controls printed: 3,101 / 3,099 / **0** |
| `179-P7` | ✅ **HIT** | 19th consecutive. First on **institutional method** (3rd consecutive) and **newest instrument**; last-alone on one axis; **shares its worst axis with EMEA at 0** |
| `179-P8` | ✅ **HIT** | `000`; `HTTP/1.1 403 Forbidden (agent proxy: no rule or network setting allows this host)` printed verbatim; **one** positive control at 200, the second returned **403** and is printed |
| `179-P9` | ✅ **HIT** | **five breaks, a 19th consecutive pass**: `179-D1` … `179-D5`, all printed, one of them (`179-D3`) a case where **the KB was right and the instrument wrong** |

## What the pass corrected before committing

1. The saturation score: **6 absences → 3**. Three were `grep -E` artefacts (`179-D1`).
2. The family census: *"`trademark` non-boilerplate = 69"* was published by the first stripper and is
   **meaningless** — Apache names trademarks in §4 as well as §6 (`179-D2`). Replaced by the per-family
   table in `Trend 861`.
3. **Five Tier-1 rows** that would have shipped as `MIT` are **dual MIT OR Apache-2.0** (`179-D5`).

## Instrument artefacts committed with this pass

| path | what it is |
|---|---|
| `compose/code/spellings.py` | the single generated spelling space — 135 cells, ordering **asserted at import** |
| `compose/code/p179-carve-out/pop_sealed.json` | nomination 1's population, frozen in the seal commit |
| `compose/code/p179-carve-out/carveout.py` + `.json` + `.log` | the 431-pair fetch and predicate sweep |
| `compose/code/p179-carve-out/bespoke.py` + `families.json` | the family classification behind `Trend 861` |
| `compose/code/p179-carve-out/badge69.py` + `badge69_result.json` | nomination 4, with controls |
| `compose/code/p179-carve-out/upcase.py` + `upcase.json` | the 1,540-probe uppercase-extension sweep |
| `compose/code/p179-carve-out/probe_novel.py` + `novel_slugs.json` | the 125 novel slugs |
| `compose/code/p179-carve-out/verify_new.py` + `verify_new.json` | the 19 rows verified by file |
