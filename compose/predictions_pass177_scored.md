---
industry: media
region: Global
updated: 2026-12-27
---

# Scored predictions — pass 177 (the UNREPRODUCIBLE-DENOMINATOR plane)

⚠️ **Written in pass 178, not in pass 177.** The convention since pass 98 is that each pass commits
`predictions_passN.md` before its first search and `predictions_passN_scored.md` with its ingest.
**Pass 177 did not write its scored file**, and no gate watches the convention — the same debt pass
173 paid for `predictions_pass172_scored.md`. **This file transcribes pass 177's scorecard as
published in `intel/trends.md` (section *"Pass 177 (2026-12-27) — scorecard"*); it does not re-score
it, and nothing here is a pass-178 judgement of a pass-177 claim.**

**As published: 4 HIT — 2 REFUTED (`P6`, and `P2`/`P4` clause 2) — 3 SPLIT (`P2`, `P3`, `P4`).**

| id | verdict as published by pass 177 |
|---|---|
| `177-P1` | ✅ **HIT — 18 of 30**, 3.6× the bar, qualified by the mandatory hand-read: the three phrases driving most of the 18 are deliberate carry-forward |
| `177-P2` | ⚠️ **SPLIT** — clause 1 HIT at 528 (88 absent + 440 silent); clause 2 refuted at 69, but the 69 are **not** correctness defects |
| `177-P3` | ⚠️ **SPLIT** — clause 1 HIT at 287; **clause 2 NOT RUN**, scored unpaid, re-nominated as pass 178's nomination 1 |
| `177-P4` | ⚠️ **SPLIT** — clause 1 HIT (176, not 178); clause 2 REFUTED at 11 of 176, cut further by `177-D2` to **2** genuinely loose |
| `177-P5` | ✅ **HIT** — of pass 176's three populations exactly one reproduces (780 exact; 92 → 287; 178 → 176) |
| `177-P6` | 🔴 **REFUTED on the clause that mattered** — `repos/foundations.md:11623` flagged `tsukumijima/jikkyo-api` red and **the bytes say MIT**. A twenty-pass streak recorded as broken rather than rounded |
| `177-P7` | ✅ **HIT at 13 of 13**, 0 padding |
| `177-P8` | ✅ **HIT** — LATAM first on three axes, last on none; North America last on novelty (0 of 5) |
| `177-P9` | ✅ **HIT** — `eur-lex` `000` with the proxy message and two positive controls printed |

## 🔴 What pass 178 measured about the figures in this scorecard

Recorded here because this file is the scorecard's home, not to amend a verdict:

- **`287` (row `177-P3`) has no committed derivation.** `grep -rn 287` over
  `compose/code/p177-unreproducible-denominator/` returns one hit, in `README.md` prose. Re-derived
  from the artefact the nomination names: **272 rows / 271 slugs**.
- **`176` (row `177-P4`) re-measures at `181`**, and `101 bare` at `105`, using pass 177's **own
  committed `date_audit.py`, re-run unmodified**. The instrument is deterministic; pass 177's ingest
  commit added **+649** lines across the eight content files *after* the audit ran. `Pattern 521`.
