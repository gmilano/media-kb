---
industry: media
region: Global
updated: 2026-12-27
---

# Scored predictions — pass 178 (the INHERITED-DENOMINATOR plane)

Sealed in `compose/predictions_pass178.md`, committed **before the first web search** (commit
`dee74fa`). Scoring rule: **HIT only if every clause holds**; a clause that cannot be tested is scored
**NOT RUN / unpaid**, never HIT and never vacuous-pass.

**5 HIT — 2 REFUTED (`P4`, and `P1` clause 2) — 2 SPLIT (`P1`, `P9`).**

| id | verdict | evidence |
|---|---|---|
| `178-P1` | ⚠️ **SPLIT** | **Clause 1 HIT**: 287 → **272 rows / 271 slugs**, inside the sealed 260–280 band, and `287` has no committed derivation (one `grep` hit, in prose). **Clause 2 SPLIT**: prohibitions **10** (bar ≥ 5) ✅, two-grant class **9** (bar ≥ 15) 🔴. **272 of 272 read**; 0 byte disagreements against `multi_hits.tsv`. 🥇 The refutation produced the pass's better finding: the first classifier said **221** and was matching `IMPLIED`/`DISCLAIM` (`178-D3`) |
| `178-P2` | ✅ **HIT — all three clauses** | **c1**: **48** remaining cells (bar ≥ 46; nomination said 42). **c2**: **4 grants** from 28,032 probes (bar ≥ 3), controls printed, `429`×0. **c3**: `openownership/bodsdata` is published here as *"MIT — recovered from `setup.py`"* **and** as *"No LICENSE at main or master"* — the non-file source was right and the file existed at an unprobed cell |
| `178-P3` | ✅ **HIT** | Accusations **1 → 0**, agreements **196 → 197**, **0 introduced**. Fixed at **both** call sites. Class bounded: **4** of 780 records have a `COPYRIGHT` first hit, **2** have it as their only hit, **1** agrees anyway → exactly **1** exploitable instance |
| `178-P4` | 🔴 **REFUTED** | Clause 1 fails: **29** marking-vocabulary rows against a sealed ≥ 60. Clause 2 holds (**9** ≤ 10). 🥇 And the premise falls with it: **40.3 %** of the 181 lines carry no duty language, **15.5 %** are table-row metadata (last-push dates), one is a pass heading `## Pass 70 (2026-12-02)`. The "101" is also **105** |
| `178-P5` | ✅ **HIT** | **12 of 14** candidates verified by reading the licence file (bar ≥ 5). Every slug novelty-checked at **0** prior occurrences before it was written. **0 padding rows** — the 2 with no grant file at 85 cells are published as ungranted |
| `178-P6` | ✅ **HIT, at the limit** | **100 % already-held across all eight mandated probes** — 0 novel named projects, 0 novel regional facts (9 facts checked word-bounded and read in context) — against **14 novel slugs** from `search/repositories` re-pointed, in the same hour |
| `178-P7` | ✅ **HIT** | LATAM **first** on enacted instruments (3rd consecutive) and on institutional method, **last on none** — an 18th pass, per axis, probed denominators printed. 🥇 And the novelty axis has **no winner**: all four regions returned 0 |
| `178-P8` | ✅ **HIT** | `eur-lex.europa.eu` → **`000`**; proxy line printed verbatim; `api.github.com` → **200** and `raw.githubusercontent.com/.../LICENCE.txt` → **200** printed as positive controls. 43rd pass |
| `178-P9` | ⚠️ **SPLIT — it broke three times** | `178-D1` (text-mode byte count: +1 was really +23), `178-D2` (`172-R2`: a `"main"` default read 143 of 272), `178-D3` (the substring captor). Plus `178-D4` (a hang lost the summary JSON) and `178-R5` (the gate refused this pass's own row). **18th consecutive pass.** Clause 2 of `177-P6` was deliberately not re-sealed and is not claimed |
