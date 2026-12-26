---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 169 — predictions scored

> Scored against `compose/predictions_pass169.md`, sealed in commit `01893ef` **before the first
> search** and **pushed to `origin/main`, verified by `git ls-remote`, before the research phase
> began**. 🥇 **The order that made pass 168's push work was reproduced deliberately and worked
> again:** `add_repo access:"push"` → `make hooks` → seal commit → push → first search.
> **Scorecard: 7 HIT · 2 REFUTED · 2 SPLIT · 1 HELD.**
> 📌 **For the ELEVENTH consecutive pass the REFUTED line produced the headline.**

| id | claim | verdict |
|---|---|---|
| `169-P1` | nomination 2 is already answered by pass 168's published table, by arithmetic | ✅ **HIT** — `cross_type_placement` determines both shares; measurement reproduces them at 72.9 % / 71.6 %. **Fourth consecutive reproduction of `168-R2`** |
| `169-P2` | placed vs unplaced differ by **< 10 points** on `type:org` share | ✅ **HIT** — **1.2 points** (72.9 % vs 71.6 %), confirming `168-R9` from a second direction |
| `169-P3` | *(mine)* placed owners hold a **higher median footprint** in this KB | 🔴 **REFUTED** — medians **identical at 1.0**; means 1.68 vs 1.51; the 4.8-point gap on "> 1 row" gives **χ² = 2.217 against a 3.841 critical value** and is **not significant**. 🥇 **The refutation is the stronger result: `168-R9` is TOTAL on both readable axes, which converts a four-pass gap into a coverage statement** |
| `169-P4` | nomination 3: wiring the Apache rule changes **ZERO** published rows | ✅ **HIT, and the stated reason is REFUTED** — 0 defects across three variants (span as-is / widened / deleted), with **81 rows of movement in the examined count**. The nomination credited the title rule; the truth is `169-R1`: **`Apache-2.0 ∈ PERM_FAMS` and the predicate requires `t & COPYLEFT`, so no Apache verdict can ever reach the output** |
| `169-P5` | nomination 4: the installer makes the hook fire on the **FIRST** commit | ✅ **HIT** — **first time in 169 passes.** The seal commit printed both gates: 4,130 repos, 5,325 rows, **DEFECTS: 0** |
| `169-P6` | nomination 1 is unexecutable; the honest reading is **PENDING, not LAPSED** | ✅ **HIT** — **34 days** remain to the earliest expiry of 2027-01-29. A probe today proves nothing, and saying so is the finding |
| `169-P7` | a stem probe still returns **no reglamento mirror** | ⚠️ **SPLIT** — the exact title phrase returns **0** with a positive control returning 1 in the same minute; the stem probes return **66** and **3** and were **not examined**. "No mirror" is therefore asserted **only for the exact title**, not for the stem |
| `169-P8` | my instrument breaks ≥ once and the KB is right wherever it accuses it | ✅ **HIT — three breaks.** (1) `[^\n]` in a shell ERE matched "not the letters n or backslash" and truncated a copyright holder at the `n` of "Open"; (2) `break 3` exited three loop levels on the previous repo's success and **manufactured a licence absence** for `VideoLingo`, which has a canonical 11,357 B Apache-2.0; (3) the oracle path resolved relative to the script, making the oracle "absent" and exposing `169-R4`. **KB correct in all three** |
| `169-P9` | LATAM is not the thinnest region, a **ninth** consecutive pass | ✅ **HIT** — the only region in this plane binding **corporate form** (Decree 12,975/2026) and **minors' safeguards** (12,880/2026), neither of which any labelling pipeline satisfies |
| `169-P10` | a roundup is wrong about licence or last-push again | ⚠️ **SPLIT — licence 4/4 CORRECT a second consecutive pass**; wrong instead on **`last push` (656 days, `SkyReels-V1`)** and on **the word "open source" itself**, which is a characterisation and not a checkable field |
| `169-P11` | link rot **< 1 %**, with real/invented controls, never `curl -sI` | ✅ **HIT** — **20 of 20 cited repositories ALIVE**, **0.0 % rot**, controls correct on `ls-remote` (invented slug DEAD) and on `raw` (invented path 404) |
| `169-P12` | nothing reported outward — an **eighteenth** pass under `152-R0` | ✅ **HELD** — nothing filed, mailed or reported |

## What this pass learned that it did not predict

**`169-R1` is the finding of the pass, and it cost three runs of an existing script.** Pass 168
nominated work on the gate's Apache rule and predicted it would change zero rows. It does change
zero rows — **and so does deleting the branch entirely, and so does widening it to swallow all 55
fallback-reachable repositories.** The accusation predicate requires the *files* to say copyleft, so
every Apache verdict is structurally unable to reach the output. 🥇 **`166-R2` acquires a converse: a
rule can be in the call path and still be dead. "Is it wired?" is the wrong question; "can the output
move?" is the right one.** Pass 168's nomination 3, and the structural test it mandated, were a
family of unfalsifiable work.

**`169-R3` is the finding with the longest reach, and it arrived from a live repository rather than
from the gate.** `SkyworkAI/SkyReels-V1` satisfies the byte span **and** the nine-sections-plus-
`APPENDIX` structural test, and grants neither, because its preamble subordinates the Apache grant to
the Tencent Hunyuan Community License Agreement. **A preamble sits in front of the form, so no test
of the form can see it.** The abstention rule this produced withholds **285 of 2,977 repos (9.6 %)**
that were being classified from form behind exactly that signal.

🔴 **And nomination 3's example was false in its particulars, which is the fourth reproduction of
`168-R2` in two passes.** The nomination said the gate "cannot see `hyperframes` at 10,763 B". It
sees it fine: `hyperframes`'s licence title **is** `Apache License`, so the title rule fires and the
byte fallback never runs. **The mandated grep — published above — confirmed the structural rule was
genuinely absent, so the nomination was right about the class and wrong about the case.**

⚠️ **One limit on Trend 777, stated because it bounds the claim being sold.** The two nulls are real,
and they are **two** axes. `stars.tsv` holds **22 rows**, not 746, so stars and repository age — the
axes most likely to carry genuine bias — were never tested. **Two nulls are not proof of no bias;
they are proof of no bias on the two axes measured.** Nomination 2 for pass 170 exists to close
exactly this, and it needs a real sweep rather than a re-read of a file already on disk.
