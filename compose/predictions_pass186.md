---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 186 (the PUBLICATION-DEBT plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176`–`185` scorecards): a prediction is **HIT only if
> every clause holds**; a clause that cannot be tested is scored **NOT RUN / unpaid**, never HIT and
> never vacuous-pass (`172-P2`, `177-P3`).

## Facts measured BEFORE the seal (zero network, ONE tree)

`177-R1` / `Pattern 527` are standing law: **a nomination's denominator is not a measurement.**
`Trend 883`: both halves of a figure must come from the **same tree**. All five of pass 185's
nominations were re-derived first, frozen in
`compose/code/p186-publication-debt/{preseal.py,preseal.json}` inside this seal commit, so no
population can be re-chosen once a result is known.

- 🥇🥇🥇 **EIGHT OF NINE CATALOGUE FIGURES REPRODUCE EXACTLY — THE SECOND CONSECUTIVE PASS IN WHICH
  THE FROZEN DENOMINATORS HOLD.** Pass 185 froze seven figures in
  `p185-corpus-screen/postgrowth.json` **after its own growth**, which is the remedy `Pattern 521`
  prescribes. Re-derived here on one tree, with the definitions printed in `preseal.py`:

  | figure | nomination 1 said | re-derived, this tree | drift |
  | --- | --- | --- | --- |
  | distinct catalogued slugs | 4,532 | **4,532** | **0** |
  | slugs with URL **and** licence token | 3,838 | **3,838** | **0** |
  | table rows | 23,042 | **23,042** | **0** |
  | committed licence bodies | 1,281 | **1,281** | **0** |
  | remainder still unread | 136 | **136** | **0** |
  | `Pattern` max | 554 | **554** | **0** |
  | `Trend` max | 913 | **913** | **0** |
  | noise max | `#760` | **`#760`** | **0** |
  | **unpublished candidate bodies** | **33** | **34** | **+1** |

  ⚠️ **The one that drifts is the one the pass is named after.** `unpublished_frozen.json` holds
  **34** records, not 33, and **all 34 are still absent from every table in this KB.** The figure
  understates its own frozen file by one row — **the fourteenth reproduction of `Trend 851`**, and it
  survives in a pass where every *corpus* figure reproduces. **A frozen artefact is not a frozen
  count: the file was right and the sentence describing it was wrong.**
- 🥇🥇🥇 **THE RATE NOMINATION 1 PRICES ITS BAR AGAINST IS WRONG BY 9.2 POINTS, AND IN THE DIRECTION
  THAT MAKES THE BAR EASIER.** The nomination asks that publication rise *"from 36.5 % to ≥ 95 %"*.
  Re-derived over the **92** repositories pass 185 actually read (`harvest_read.json`): **42 are
  already catalogued = 45.7 %**, not 36.5 %. The bar is kept at **≥ 95 %** and the *baseline* is
  corrected, because moving the bar after seeing the number is the error `Pattern 527` exists to stop.
- 🥇🥇 **THE PUBLICATION DEBT IS FOUR TIMES LARGER THAN THE 34, AND THAT IS THE REAL FIGURE.**
  Across the whole committed body corpus: **401 of 1,193** distinct slugs with a licence body on disk
  appear in **no table** — **33.6 %**. The 34 are the subset that is *also* byte-measured,
  family-resolved and region-placed. **Publishing 34 pays 8.5 % of the debt, and this pass says so
  rather than reporting the 34 as if it were the whole.**
- 🥇🥇 **THE DEBT IS REGION-BIASED, AND ONLY IN THE TWO REGIONS THIS KB CLAIMS TO COVER BEST.** All
  34 frozen records are placed **EMEA 26 / APAC 8**, and **North America 0 / LATAM 0**. Families, read
  from the file and never from a badge: **MIT 26, Apache 4, BSD 1, ISC 1, UNKNOWN 2.**
- 🔴 **`186-D1` — MY OWN INSTRUMENT READ THE `Pattern` SERIES AS ZERO, AND PRINTING IT IS THE ONLY
  REASON IT IS NOT IN THE PUBLISHED FILES.** The first version of `maxseries()` omitted
  `re.MULTILINE`, so the anchored `^## Pattern (\d+)` matched **nothing** and the series maximum came
  back **0** against a nomination that said **554**. **A maximum read as zero is not a drift, it is a
  broken instrument** — and acting on it would have restarted the `Pattern` series 554 headings below
  its own floor, re-emitting ids already published. **Same class as the gaming noise-series reset
  recorded in `rotation.json`.** Fixed, re-run, and the corrected read reproduces at 554.
- **Gate baseline, printed not asserted (`168-R1`):** `make gate` on the pre-seal tree reports
  **DEFECTS: 0**, **ACCUSATIONS: 0**, oracle input 2,888 repos, 285 withheld NEEDS-TEXT (`169-R3`),
  78 CC-ABSTAIN (`170-R6`), 3 WAIVED. **This is the number `186-P1` clause 3 is scored against.**

## The sealed predictions

### `186-P1` — the publication debt is an OMISSION, not a judgement (nomination 1)

Publishing the **34** frozen bodies costs **zero network calls**; it raises the pass-185 candidate-set
publication rate from the corrected **45.7 %** to **≥ 95 %**; and `make gate` **still reports 0
accusations and 0 defects** afterwards.

**Falsifier on clause 3: any accusation.** That would mean the 34 were unpublished **for a reason**
rather than by omission — **and that would be the better finding.**

### `186-P2` — the contaminated MIT population moved published figures (nomination 2)

Of the MIT exact-rate figures published in `repos/trending.md` since pass 180, **≥ 4 move by ≥ 1.0
point** when re-scored under `Pattern 552` on the population cleaned of the **19** Apache bodies the
flattened grant verb admits (`Trend 907`); **and** the whitespace residual class (`Trend 909`, 70.8 %)
decomposes into **≤ 3 distinct literal causes** on reading.

**Falsifier on clause 2: ≥ 4 causes**, which would say reflowed MIT bodies are individually various and
byte-exactness is unreachable past ~70 %. ⚠️ **Zero network. `148-R3`: it is a SCREEN, not an oracle.**

⚠️ **Pre-seal note that does NOT relax this bar:** the grant-verb population is now **546 bodies / 521
distinct (repo, content)**, of which **502 distinct carry no `apache license` string**. Pass 185's
nomination quotes **468 / 446**. The population grew by pass 185's own harvest; the bar is unchanged.

### `186-P3` — LATAM: one more organisation, or an absence worth publishing (nomination 3)

`type:org` queries on `clarin`, `televisa`, `caracol`, `rcn`, `grupoabril`, `folha`, `uol`, `terra`,
`cisneros` and `medcom` return **≥ 3 LATAM media organisations holding a permissive repository**, each
placed **by its own grant file** (`Pattern 551`), **none of them Globo**.

**Falsifier: < 3**, which would make the Globo-only result a measured property of **what LATAM media
publishes**, not of this KB's probes — **and that absence, measured a second time, is itself the
finding.** ⚠️ **Place by the grant file, never by the query that found it** (`168-R7`).

### `186-P4` — the index answers to the vocabulary organisations use about themselves (nomination 4)

`newsroom lab`, `digital products`, `audience`, `product and technology` and `innovation lab` as
`type:org` terms return **≥ 8 organisations new to this catalogue**, of which **≥ 4 hold a permissive
repository** and **≥ 50 % are placeable by `Pattern 551`** (the grant file names the legal entity).

**Falsifier on the last clause: < 50 %**, which would bound the grant-file region channel to **public
broadcasters**, whose legal names sit in their licence files because they are statutory bodies.

### `186-P5` — the regional instrument layer has stopped being symmetric

The mandated per-region sweep returns, for **2026**, **at least one named instrument** bearing on
synthetic-media provenance, labelling or likeness in **each of North America, EMEA and APAC**, and
**LATAM's newest named instrument is still Brazil's PL 2338/2023** — i.e. **no LATAM instrument newer
than the one this KB already carries.**

**Falsifier: any LATAM instrument named in 2026 that this KB does not already carry** — which would
retire the "LATAM lags on instruments" reading four passes of this KB have leaned on. †  Every
regional claim is marked † where it rests on secondary press rather than the instrument's own text
(`Trend 757`).

## What this pass may NOT do

`152-R0` stands, a **thirty-sixth** pass: an unattended pass may **BUILD** and may **not PUBLISH
outward**. Nothing will be filed, mailed or reported; no maintainer, standards body, directory,
foundry or regulator will be contacted. ⚠️ **And `gmilano/media-kb` still ships NO licence file** for
its own **23,042** table rows — **eighteen passes old**.
