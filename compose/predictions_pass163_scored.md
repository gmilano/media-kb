---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 163 — predictions, scored

> Scored against `compose/predictions_pass163.md`, which was sealed and **pushed in its own commit
> (`046a4b9`) before the first search of this pass**.

## Scorecard

**6 HIT (`P1`, `P1a`, `P1b`, `P2`, `P6`, `P7`) — 2 REFUTED (`P2a`, `P3`) — 2 PARTIAL (`P4`, `P5`) — 1 VOID (`P3a`).**

| line | claim, compressed | outcome |
|---|---|---|
| `163-P1` | a SECOND independent repo mirrors one of the three codes and §J 2026 reproduces at 70.7 % | 🥇🥇🥇 **HIT** — `Keimeno/world-economy-model`, identical SDMX key, 70.7 % to the decimal with identical flags |
| `163-P1a` | the published sha256 digests verify byte-for-byte | 🥇🥇🥇 **HIT, 3 of 3** — the first digest this KB has ever checked |
| `163-P1b` | the second mirror is ad-hoc, not curated, and carries no licence | 🥇 **HIT** — ★0, no licence file at 20 spellings |
| `163-P2` | re-probing the `UNKNOWN` rows at 20 spellings finds licence files for **more than 10** | 🥇🥇 **HIT by 17×** on its letter (**171 of 488**) — **and its letter and its intent diverge**; see below |
| `163-P2a` | the extra finds are dominated by filename-*stem* variants | 🔴 **REFUTED** — 159 of 171 came from the first three spellings; of the 11 beyond index 6, the split is **6 stem / 5 case** |
| `163-P3` | a time-scope sweep over the MIT rows finds **≥ 3 more** historical grants | 🔴 **REFUTED on its own falsifier — ZERO** more. `162-R5` is a curiosity, not a class |
| `163-P3a` | at least one of those has > 1,000 stars | ⚪ **VOID** — `P3` returned an empty population; scoring it either way would be inventing a result |
| `163-P4` | each region returns ≥ 1 in-force instrument absent from this KB, **and LATAM is thinnest** | 🟡 **PARTIAL** — first limb HIT in all four regions; **second limb REFUTED**: LATAM was the *richest* |
| `163-P5` | `162-G4` CLOSES via the Portuguese channel | 🟡 **PARTIAL** — narrowed, not closed: the instrument is named with an ISBN and the sector breakdown is confirmed to exist, but **no sector value was read** |
| `163-P6` | a secondary roundup misstates stars or licence, an 18th time | 🥇 **HIT** — four errors including a **fabricated 205k-star project** and a licence column reading *"MIT (likely)"* |
| `163-P7` | the pass's own instrument breaks in the hand, a 7th time | 🥇 **HIT** — **three** defects, and the **first fix was insufficient** |

## What the refuted lines bought

**`163-P3`'s refutation is the most valuable line in this pass, because it cancels work.** It predicted
a class and found a curiosity: **27,680 probes over 1,384 repos at 20 spellings, 144.9 seconds, zero
network errors, and zero further version-scoped MIT grants.** The nomination asked this KB to model
*licence time* — a new field on every row. **It does not need one.** 📌 **A refutation that stops an
engineering project is worth more than a hit that starts one.**

**`163-P2a`'s refutation corrected the diagnosis, not just the number.** The prediction assumed the
`UNKNOWN` stratum was a *spelling-reach* problem. It is not: **159 of 171 files sat at `LICENSE`,
`LICENSE.md` or `LICENSE.txt`** — spellings every earlier probe already used. The two absences this
pass could **prove** were manufactured belong to **frozen repositories** (`LAION-AI/CLIP-based-NSFW-Detector`,
last push **2023-05-30**; `opengdpr/OpenDSR`, last push **2020-07-30**), and `opengdpr`'s file is at
**`LICENSE.md` — the second spelling anyone tries**. 📌 **The binding constraint was never the spelling
list. It was the retrieval channel** (`157-R3`, now a twelfth pass).

## The single most consequential finding, and it was not predicted

🥇🥇🥇 **A correction published as a new row is not a correction.** Four repositories carried a **live,
unqualified permissive licence cell** that a *later row of this same KB* already marked wrong:
`beenuar/AiSOC`, `inovector/mixpost`, `gfargo/lights-pi`, `meilisearch/meilisearch`. All four were
re-verified by bytes on 2026-12-26 and **repaired in place**.

The mechanism is structural and now named: the correction rows have the shape
`| repo | published claim | badge | licence READ | ★ | verdict |`, and **every licence instrument this KB
has written since `161-R5` reads the first licence-naming cell** — which is **the published claim**.
**So the audits re-read the value the row exists to correct**, which is why AiSOC and mixpost have been
"found" by passes **161, 162 and 163**. `P74`, `Pattern 479`, `163-R6`.

**And this pass committed the same defect before catching it**: its first draft of the repair summary
used a `| repo | before | after |` layout, putting a bare `MIT` in a licence-shaped column. It was
restructured so the **verified** licence holds the licence column and the repair is described in
**negated prose** (*wrongly stated*).

## Why `163-P2` is a HIT whose letter and intent disagree

The line predicted ">10 licence files" and got **171**. But adjudicated by what each cell actually
*claims*, the KB was **mostly right**:

| cell class | n | file found | reading |
|---|---|---|---|
| **asserts ABSENCE** | 288 | **8** | 280 confirmed; **8 genuine defects (2.78 %)** |
| bare `NOASSERTION` / `?` | 69 | 58 | a badge that abstains is not a claim of absence |
| **resolves the licence in the same cell** | 56 | 56 | not defects — *"**BSD-3-Clause** (reported `NOASSERTION`)"* |
| other | 75 | 49 | mixed |

📌 **The `UNKNOWN` population is not "rows published as unlicensed"**; it is "rows whose cell contains an
unknown-marker token", and **56 of them resolve the licence in the same breath**. On the defect reading
the figure is **8, which is below the prediction's own threshold.** Both numbers are published here
because reporting only the 171 would be the more flattering lie. `163-R7`.

## Honest limits of this pass

* **🔴 No primary host was reached, a second consecutive pass.** `ec.europa.eu` is blocked at the proxy
  and **`cetic.br` does not resolve in this session at all**. Every figure here is a **mirror of a named
  primary**, carrying its dataset code, publication date and — now — a **verified digest** for the EMEA
  limb. `163-G1`.
* **🔴 LATAM's figures came from two mirrors OF THE PUBLICATION, not from the publication.** A thesis
  *fichamento* and a research-notes file. **Primary-grade content in a secondary container**
  (healthcare `3052-R7`), marked as such everywhere it is cited. The **sector** table (`H10`) — the one
  thing `162-G4` actually asks for — **was not read**. `163-G2`.
* **🔴 The time-scope sweep is English-only, licence-file-only, 20 spellings.** A grant scoped in a
  `README`, a `NOTICE`, a `pyproject.toml` or another language would not appear, so `163-P3`'s zero is a
  zero *for that instrument*, not for the world. `163-G3`.
* **🔴 Six of the eight manufactured-absence candidates are UNDECIDABLE** and are reported as such
  rather than counted: their repositories were pushed or created recently enough that the licence file
  may genuinely be new.
* **🔴 `163-P4`'s second limb was wrong in an instructive direction.** It assumed LATAM would be
  thinnest. LATAM turned out to hold the most concrete regulation in the file (Brazil's Law 15,211/2025
  **and** Decree 12,880/2026) and **the only figure in this KB denominated in engagements** — 60 % of
  Brazilian AI-using firms hired an external supplier. 📌 **Two consecutive passes have now predicted
  LATAM would be the gap and found it was the probe.**
* **🔴 APAC was not advanced.** `162-G3` stands untouched; `www.abs.gov.au` was not probed, and the ABS
  figure remains third-party. No new APAC *primary* was read.
* **🔴 `163-G4`: there is still no permissive MAM.** `dolag233/Serpent` is a permissive **DAM** —
  it manages assets, not **rights windows, avails or entitlements**. The gap `162-G5` named is
  narrowed by one tier and not closed.
* **🔴 Nothing was reported outward, a TWELFTH pass.** `152-R0`. Four corrected licence rows naming real
  projects, a mis-dated EU legislative citation this KB published itself, and two provably manufactured
  absences. **No maintainer, no regulator, no issue. Left for a human.**

## The orphan-row check

Re-run over **every** markdown table in the repository **after** this pass's additions and **before**
these numbers were written, with the committed instrument `scripts/table_hygiene.py` — which is
`161-R6`'s whole lesson, and which this pass's own Trend 714 shows is still the only thing that catches
an instrument defect.

```
files           : 155
data rows       : 16929   (+65 this pass)
headers         : 2697    (+16)
separators      : 2697    (+16)
transposed      : 235     (reported, NOT a defect -- FIX 3)
empty rows      : 0
header-as-data  : 0
```

**The brief this KB runs under warns that a row reading `| Nombre | Repo | Licencia |` has been
compiled into an entity literally named "nombre".** Headers and separators balance exactly at 2,697
each, and **header-as-data is 0**.
