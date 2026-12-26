# p162 — THE MIRROR HUNT AND THE INVERSE CENSUS

Two instruments, one pass:

1. **The mirror hunt** (nomination 1, 🥇🥇🥇) — close `161-G1` by finding Eurostat's primary data as a
   mirror inside an open source repository, since `ec.europa.eu` is blocked at this session's proxy.
2. **The inverse census** (nominations 2 + 3) — audit the rows this KB publishes as **non-permissive**,
   and run the licence **badge** across the whole catalogue, in one network channel.

## Run order

```
# from the repo root
python3 -I compose/code/p162-mirror-and-inverse/extract_nonperm.py population_nonperm.json
python3 -I compose/code/p161-condition-count/extract_pop2.py   population_mit.json
python3 -I badge_census.py population_nonperm.json badges_nonperm.json
python3 -I badge_census.py population_mit.json     badges_mit.json
python3 -I adjudicate.py   badges_nonperm.json reverse leads_reverse.json
python3 -I adjudicate.py   badges_mit.json     forward leads_forward.json
```

## Channel notes

* `gh api -X GET search/code` **is served** and is the only way a blocked `.gov` dataset was reached.
  **Classify by PATH, never by hit count** (healthcare `3052-R2`): of 503 `isoc_eb_ai` hits, 34 are
  `.csv` and those are the only ones that hold values.
* `total_count` is **not stable**: the first call reported **550**, a later call in the same session
  reported **503**. Recorded, not smoothed.
* Batching: multiple `repo:` qualifiers OR together. Measured at **12 per query** before use; at
  2.1 s between batches this stays inside the 30/min search budget (~28/min).
* `raw.githubusercontent.com` serves at **HTTP 200** and is **case-sensitive** (healthcare `48-L3`).

## Results

| census | population | badges | absent | leads | genuine defects | false-lead rate |
|---|---|---|---|---|---|---|
| **reverse** (published non-permissive) | 1,270 | 1,244 | 26 | 10 | **3** (0.241 %) | 70 % |
| **forward** (published MIT, badge arm) | 1,379 | 1,356 | 23 | 27 | **7** | **74 %** |
| pass 161 forward (byte-read) | 1,374 | — | — | — | **11** (0.801 %) | — |

**Both sealed predictions refuted.** `162-P2` said the reverse rate would exceed 0.80 %; it is
**0.241 %**, because **636 of 1,270 non-permissive rows (50.1 %) assert nothing** and an unfalsifiable
label cannot be wrong. `162-P3` said the badge arm would beat the byte census; it found **7 against
11** with a **74 % false-lead rate**, because its dominant error is **dual licensing**, which one SPDX
field cannot express.

## Defects in this instrument, every one found by READING its output

| id | defect | what it cost |
|---|---|---|
| **D1** | the licence-cell finder picks the **first** cell containing a licence token — including the **title** cell | `kennethleungty/English-Premier-League-VAR-Analysis` scored RESTRICTIVE because **"English Premier League" contains "EPL"** (Eclipse Public License). **The KB publishes it correctly as MIT, 1,070 B.** 🔴 `161-R5`/D4 **reproduced in a successor written specifically to avoid it** |
| **D2** | `Artistic-2.0` placed in `RESTRICTIVE_SPDX` | `ganelson/inform` (★1,680) raised as a lead; the KB's cell already explains Artistic-2.0 is permissive-but-unusual. A taxonomy error, not a data error |
| **D3** | a cell quoting *another publisher's* claim read as this KB's own claim | `OpenMontageInc/OpenMontage` cell is pass 161's **correction** — *"published elsewhere as **MIT, 26.5k★**"* — and was scored as a KB mislabel |
| **D4** | the 16-spelling probe has **no package-metadata arm** | `datasets/europe-business-ai-use` declares **CC-BY-4.0 in `datapackage.json`** and reports "no licence" at every filename. `162-R1`. **Fixed**: `datapackage.json` and `package.json` added |
| **D5** | **staleness and defect are not distinguished** | `akmalkhaniub/trafficsentinel-suite` and `raydeoliveira/luxdmx` were catalogued with no licence and have one now. **Reported as "licence added after cataloguing", NOT as KB defects.** `Ovkubiky/ua-court-pseudonymizer` cannot be discriminated and **is not counted in the 3** |
| **D6** | the condition count **cannot see a version boundary** | `ahujasid/blender-mcp`'s `LICENSE-MIT` is canonical MIT with **exactly one condition** and is **superseded from v2.4.0**. `162-R5` — gate shipped as `P73` |

**D1 is the one worth carrying, again.** Pass 161's D4 was *"the licence claim was read from the whole
LINE"*, and this instrument was written to read the **cell** instead — and then took the **wrong
cell**. 📌 **Narrowing the window is not the same as choosing the right window**, and the error
direction is identical: it manufactures accusations against rows that were correct.

## What was NOT done

* **Nothing was reported outward.** `152-R0`: an unattended pass may BUILD and may not PUBLISH. Seven
  named projects are mislabelled here, including two ★41,470 rows, and **no maintainer was
  contacted**; the Eurostat citation correction went to **no one**.
* **No primary host was touched.** `ec.europa.eu`, `www.acma.gov.au` and `www.abs.gov.au` are blocked
  or unprobed. Every figure is a mirror of a named primary dataset, with its code and date attached.
* **The sha256 digests in the provenance file were NOT verified.** Nomination 1 for pass 163 asks for
  exactly that: **this KB has never once checked a published digest it was handed.**
