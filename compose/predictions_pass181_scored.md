---
industry: media
region: Global
updated: 2026-12-27
---

# Scorecard — pass 181 (the TITLELESS-GRANT plane)

| | Sealed | Measured | Verdict |
|---|---|---|---|
| `181-P1` | ≥ 6 accusations over a bounded population of ≥ 200 slugs | **6 raised over 304 — 1 survives being read** | 🔴 **REFUTED** |
| `181-P2` | ≥ 6 directory-citing rows **and** ≥ 2 disagree with the file | **7 rows, 1 disagrees** | 🔴 **REFUTED** (clause 1 HIT) |
| `181-P3` | ≥ 18/19 **and** ≥ 90 % of the committed MIT bodies | **53.0 %** under the best repaired form | 🔴 **REFUTED by 37 points** |
| `181-P4` | 0–2 pre-180 catalogue slugs in the circumvention class | **0** — the single hit is the rule id `48-L3` | ✅ **HIT** |
| `181-P5` | ≥ 100 UNKNOWN over the 563 committed bodies | **48** two-stage; **235** title-stage-alone | 🟡 **SPLIT** |
| `181-P6` | ≥ 85 % already-held **and** ≤ 2 novelties are repositories | **100.0 %** already-held; **3 of 5** novelties are repositories | 🔴 **REFUTED** (clause 2) |
| `181-P7` | LATAM first on ≥ 1 axis, last on ≤ 1 | **first on 0, last on 4** | 🔴 **REFUTED — 20-pass streak BREAKS** |
| `181-P8` | ≥ 3 defects in this pass's own new code | **5**, each published against the draft | ✅ **HIT** |

**2 HIT — 5 REFUTED — 1 SPLIT.** 🥇🥇🥇 **The weakest prediction scorecard this KB has recorded, and all
three of the pass's best findings are produced by refutations.**

## What the pass actually turned on

🥇🥇🥇 **A rule's validation population is part of the rule.** `Pattern 529` shipped at pass 180 as
*"39 of 39 bodies, 0 UNKNOWN"* and contains an `Unlicense` pattern spelling the licence `unrestricted`
where it says **`unencumbered`**. The pattern **cannot match any Unlicense file**, and the 43 bodies that
validated it contained none. Re-run over the **563** bodies this KB has committed it leaves **48**
UNKNOWN, and its **title stage alone leaves 235 (41.7 %)** against a published 0.

🥇🥇🥇 **`Pattern 517` is refuted by a corpus that was already on disk.** 23.4 % as published, 53.0 %
repaired, against a 90 % bar — because **28.9 % of the bodies are aggregate notices and the screen
assumes the file is the grant.** `148-R3` is strengthened rather than restated.

🥇🥇 **Six accusations decompose to one.** The oracle gap is **wide and nearly harmless**: 914 of 4,418
slugs (20.7 %) are invisible to a 14-pass-old oracle, and reading 151 licence files over 304 of them
produced **one** real disagreement — `flectra-hq/flectra`, a cell reading *"listed as GPL v3 only"* over
an **LGPL** file, which pass 180 corrected in prose and left standing in the table. **`172-R3`'s
seventeenth reproduction, the fourth consecutive pair in the catalogue's favour.**

🔴 **`177-R1` reproduces an EIGHTH time, and inside the gate built to stop it.** Pass 180's nomination 1
priced work against *"875 absent of 4,379, 104 at 100 %"*; the working tree returns **914 of 4,418, 134
at 100 %**, because pass 180 measured its corpus and then appended **+895 lines** to it — `Pattern 521`,
reproducing in the pass that shipped `coverage180` to end exactly this.

🥇🥇 **The row-hygiene figure this KB publishes does not reproduce.** Every recent pass closes with
*"N rows analysed at 0 header-as-data, **0 empty** and 0 placeholder rows"*. The gate that figure comes
from (`p174/rowaudit.py`, **19,590** rows) **has no empty-row rule**; the older committed gate
(`p142/orphan_rows_v3.py`, **19,600** rows) has one and reports **11**. Pass 180's denominator, 22,299,
matches neither. **All 11 sit in sections of passes 170–180 and 0 in pass 181's** — reported, not
repaired, because these files are append-only. `Trend 878`.

🔴 **Four claims were corrected before commit and the corrections published rather than the drafts**
(`M4`, `AP-6`): a body count stated as 54/46 that the directory puts at **158**; `langgenius/dify`
drafted as an accusation when the row **debunks** the directory it cites; and the noise-series id taken
from the **local maximum read in the files** (`#718` → `#719`) rather than from `rotation.json`, whose
`media` field reads **198** and would have re-emitted **520 ids already in use**.

## Debts carried into pass 182

- 🔴 **`165-R9` is now PRICED rather than paid.** The census and the bucket window are derived on every
  run; the oracle is **14 passes old** and **914 of 4,418 slugs (20.7 %) are invisible to it**. This pass
  measured the cost of closing it: **1 real accusation per 304 slugs, 4,560 probes, 151 bodies.**
  Nomination 4 prices the remaining 443.
- 🔴 **`152-R0`, thirty-first pass: nothing was reported outward.** A platform row naming the wrong
  licence family for 33 passes, a family rule that cannot match the licence it names, a steward shipping
  its predecessor's copyright notice, and a grant bound to a version boundary. **Left for a human.**
- 🔴 **`gmilano/media-kb` still ships no licence file** — thirteen passes older, and it read **158** more
  licence files this pass.
- **`G66-7` execution debt, thirty-fourth pass:** nothing in `Pattern 536` was deployed or run against a
  real MXF asset. The stack is assembled from **files read**, not from a pipeline exercised.
- 🟡 **`181-P5` is SPLIT and deliberately not upgraded.** The title-stage finding is confirmed at 41.7 %,
  but it is not what was sealed, and a prediction rewritten after the result is not a prediction.
