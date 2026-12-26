---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 164 — predictions scored

> Scored against `compose/predictions_pass164.md`, sealed in commit `8dca3ad` **before the first
> search** and pushed to `origin/main` before the first network call of the research phase.
> **Scorecard: 7 HIT · 3 REFUTED · 4 PARTIAL/SPLIT.**
> 📌 **For the sixth consecutive pass of this KB the REFUTED line produced the headline.**

| id | claim | verdict |
|---|---|---|
| `164-P1` | full claim census finds **> 10** contradicted repos | 🔴 **REFUTED** — **4** |
| `164-P2` | naive run: FP **>** TP | ✅ **HIT** — 153 FP vs 4 TP |
| `164-P3` | **> 8** licence-header spellings **and** **> 20 %** headerless | ⚠️ **SPLIT** — **149** spellings (18.6×), but **4.0 %** headerless |
| `164-P4` | pass 163's four still correct in the live files | 🔴 **REFUTED** — two still carried live unqualified `MIT` |
| `164-P5` | ISBN/`H10` mirror carries **sector** values, I&C > 17 % | ⚠️ **SPLIT** — channel HIT (2/2 on target), content **REFUTED** (no sector table) |
| `164-P6` | `H10` alone > 90 % irrelevant | ✅ **HIT** — **31,850,496** hits |
| `164-P7` | BTOS **NAICS 51** reachable over `raw`, disagrees by > 1 pt | ⚠️ **SPLIT** — sector file **unreachable**; national file reached and 28.8 pts away on a different denominator |
| `164-P8` | LATAM not thinnest; ≥ 1 primary-grade figure | ✅ **HIT** — four in-force instruments, a treaty signature, a court ruling |
| `164-P9` | APAC most regulation / EMEA best level / NA most code | ✅ **HIT 3/3 limbs** |
| `164-P10` | `curl -sI` host-split (200/404 raw, 403 github.com) | ⚠️ **SPLIT** — split real, **readout refuted**: `-sI` prints `200 Connection Established` for an invented URL |
| `164-P11` | `repos/{o}/{r}` refused while `search/*` + `raw` serve | ✅ **HIT** — thirteenth |
| `164-P12` | link rot < 1 % with a control arm | ✅ **HIT** — 0 of 19, control pair ran in-batch |
| `164-P13` | a roundup misstates stars > 20 % or a licence | ✅ **HIT** — Hermes −26 %; **Dolibarr GPL-3.0 sold as Apache-2.0** |
| `164-P14` | nothing reported outward | ✅ **HELD** — thirteenth pass |

## The three refutations, and why two of them were worth more than a hit

**`164-P1` — REFUTED, 4 not > 10.** Pass 163's four was a **tail, not a class**, and the nomination
that asked for this sweep was wrong about its own denominator as well (`158-P0`, third reproduction:
"8,882 catalogue rows" measured **17,434** total and **8,508** repo-bearing, and the correct population
was the **2,421** slugs named more than once). **But the funnel is the finding**: 157 → 72 → 14 → 4,
and **all ten false positives are multi-repo rows** — 1.2 % of the population carrying 71 % of the
false-positive mass. `164-R4`.

**`164-P4` — REFUTED, and this is the pass's second headline.** The *licences* pass 163 published for
its four were all correct by bytes. What was not correct was the **repair**: `AiSOC` still read a bare
`MIT` at `agents/trending.md:8786` and `meilisearch` at `repos/trending.md:9074`. 📌 **The prediction
assumed the repair unit was the repo. Pass 163's was the row. In an append-only KB a row-scoped repair
cannot converge.** `164-R2`.

**The refutation nobody predicted, because it refutes a PREVIOUS pass:** `163-P3` cancelled the
licence-TIME field on a zero from a sweep that stops at the first licence file — a defect pass 163
confessed to in the same document. `ahujasid/mcp-for-blender` (**41,491★**) carries `LICENSE` =
GPL-3.0 **35,149 B** and `LICENSE-MIT` = **1,410 B** beginning *"…**was** released under the MIT
License…"*, with `pyproject.toml` declaring **`GPL-3.0-or-later`**. **Nine rows of this KB called it
MIT, four in `agents/top.md`, one of those in Tier 1.** `164-R1`.

## Measured before sealing, and confirmed after

* Series opened exactly where the files said: **Pattern 480–483**, **P75**, **Trend 718–729**, noise
  **`#565`–`#576`**, contiguous from the measured maxima. The `#525` hole was again **not** repaired.
* `sqlite3` still **MISSING** — seventh consecutive pass.
* Conventions held: six files appended at EOF, both `trending.md` prepended (**165 dated sections
  each**, oldest 2026-11-21), `intel/market.md` carries **four `###` regions and no `### Global`**.

## My own instrument broke three times — a NINTH consecutive pass, and once it accused the KB

1. 🔴 **`$(curl -s …)` strips the trailing newline**, so every byte count was **exactly 1 B short**
   (AiSOC 34,522/**34,523**, kprompter 34,673/**34,674**, meilisearch 467/**468**). **All three of this
   KB's figures were right and my instrument accused them.** `wc -c`. `164-R6`.
2. 🔴 A path missing `series/` returned the 14-byte `raw` 404 body, one step from being published as a
   `search/code`-vs-`raw` channel disagreement. **The path was mine.**
3. 🔴 Census v1 read licence tokens from **prose** cells; 22.7 % of licence tokens in this KB sit in
   prose, not in a licence cell.

**None of the three was caught by a gate. All three were caught by reading output.**

## Corrections this pass makes to earlier passes of this KB

| earlier claim | corrected to |
|---|---|
| `163-P3`: no time-scoped MIT grants exist; licence-time field cancelled | **The class exists.** `mcp-for-blender`, 41,491★. Field reinstated. `164-R1` |
| `163`: `NousResearch/Hermes-Agent` "absent from the search index" | **Indexed as `NousResearch/hermes-agent`** (lower-case), 276,347★. A **case artefact** |
| `163-R2`: NACE section J's software bundling is an EU classification artefact | **Both systems do it.** The US Information supersector is "publishing including software, media, telecommunications…". `164-R8` |
| Trend 715: the accidental AGPL detector is how three defects were found | **It is also how a wrong licence got in.** GPL-3.0 contains "Affero" **×3**; `kprompter` is GPL-3.0, not AGPL-3.0. `164-R3` |
| `agents/top.md:13792`: `kprompter` = `AGPL-3.0` 34,674 B | **`GPL-3.0`** 34,674 B — the row's own **badge cell was right** |

## Honest limits of this pass

* **`164-G1`** — the BTOS **sector** file (NAICS 51) is **not mirrored anywhere found**. The 48.7 % this
  KB publishes for North America stays **unverified**, with neither a cycle number nor a wording
  vintage, and the series it would belong to **began at 17.3 %**.
* **`164-G2`** — `163-G2` **advanced, not closed**: the ISBN reaches a mirror (2/2 on target) but the
  mirror is a monograph's reading note, not the sector table. **LATAM's sector reading stays
  qualitative and is labelled so.**
* **`164-G3`** — no media-specific ERP/CRM exists under MIT or Apache-2.0. Stated as a gap.
* **`164-G4`** — **eur-lex unreachable, a 41st consecutive pass.** No Art. 50 implementation timeline
  and no AVMSD revision status read from a primary; both **located and not read**.
* **`G66-7`** — 🔴 **execution debt, a 34th consecutive pass: nothing deployed, nothing tested against
  a running system.** Everything in this KB is catalogued by licence, existence and last-push.
* **`152-R0` held a thirteenth pass:** eleven repaired rows naming four real projects, a wrong
  AGPL/GPL identification this KB published itself, and an aggregator selling a GPL-3.0 ERP as
  Apache-2.0 — **nothing reported outward. Left for a human.**
