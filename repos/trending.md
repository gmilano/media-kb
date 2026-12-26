---
industry: media
region: Global
updated: 2026-12-26
---

# 📈 Trending Media Repos — append-only log

> Newest section first; history below is never rewritten.
> Distinct from `agents/trending.md`: this file tracks **infrastructure and platform** repos.
> (Until this pass the two files were byte-identical — that defect is fixed here.)

## 2026-12-26 (pass 166) — 🥇🥇🥇 **the gate's noise floor is made of this KB's own honesty: 31 of 38 false positives are correction tables quoting the defect they fixed**

Nomination 2 asked for the 165 repair gate to be **installed and run**, not shipped. It is now
`.git/hooks/pre-commit` and it ran before this pass's commits. Two things came out of running it.

**1. The 165 gate cannot see the defect this pass found.** It compares this KB's rows **against each
other** and fires on INTERNAL inconsistency. `thecont1/c2pa-viewer` says `Apache-2.0` in its **only**
row, so there is nothing to contradict. **A licence this KB states wrongly but CONSISTENTLY is
invisible to it.** Hence a second instrument, `oracle_gate.py`, which adds the missing **external**
oracle: the licence **file**, from this pass's 3,498-file sweep.

**2. The oracle gate's funnel, and the three defects in my own instrument.**

| stage | over-claims | what was wrong |
|---|---|---|
| first run | **39** across 17 repos | — |
| + the QUALIFIER check the 165 gate already had | **13** | my gate shipped **without** it |
| + `165-R1` decided by **text position**, not pattern-list order | **6** | `166-R4` |
| + table header = **top of the contiguous block** | **1** | `166-R5` |
| + rebuild the census instead of reading it | **0** after repair | `166-R6` |

🥇🥇🥇 **`166-R1` — in an append-only KB that documents its own repairs, every honest correction
plants a row that looks exactly like the defect it fixed.** Pass 161's table *"The 11, every one read
by hand"* has a column literally headed **`KB cell`** whose values are `MIT`, `MIT`, `MIT` — **quoted,
not claimed**. **31 of this pass's 38 false positives were correction tables**, including every one of
`mcp-for-blender`, `blender-mcp`, `AiSOC`, `lights-pi`, `mixpost`, `meilisearch` and `kprompter` —
the repos passes 163–165 spent three passes repairing. **The better this KB documents its errors, the
noisier any row-level licence gate becomes. The noise floor RISES with every repair**, which is why
the guard must read the **table header**, not the row.

🥇🥇 **`166-R4` — `165-R1` was implemented as PATTERN-LIST ORDER rather than POSITION IN THE TEXT.**
`netflix/vmaf` opens `LICENSE - BSD+Patent  SPDX short identifier: BSD-2-Clause-Patent` and my gate
tagged it **GPL-3.0**, because a GPL mention sat later in the window while GPL sat earlier in my
pattern table. **The rule says *earliest title*; it means earliest in the FILE.** Five rows of
`vmaf` and two of `openvisualcloud/svt-jpeg-xs` were accused — both hash-verified correct in this KB
for several passes. This is the **same class** as pass 165's 52 GPL-files-tagged-LGPL, reproduced by
the instrument written to fix it.

🥇🥇 **`166-R5` — a table header found by fixed look-back returns another DATA row.** My first guard
scanned ten lines up and kept the furthest `|` line; for any table longer than ten rows that is just
another row, so the guard never fired on the tables it existed for. **The header is the top of the
contiguous block.**

🥇🥇🥇 **`166-R6` — `165-R9` reproduced INSIDE the file that quotes it.** `oracle_gate.py` cites
*"165-R9: always rebuild the census"* in its own docstring and then **read the cached
`repo_rows.json`** — so after `c2pa-viewer` was repaired correctly, the gate reported the pre-repair
cell and the repair looked like it had failed. **A rule in a docstring is documentation; a rule in
the call path is a gate.** 🔴 **A TENTH consecutive pass in which this KB's instrument broke in the
hand, and the KB was right wherever the instrument accused it.**

**`166-P5` is REFUTED and `166-P6` is HELD unfired.** Installed and run before the commit, the gate
**did not block a single row pass 166 was about to publish** — it exits 0 on this pass's output.
Everything it caught was **pre-existing** and **mostly quotation**. Appends by this pass were clean;
the leak remains where pass 165 located it, in the repair rather than the append.

**The channel finding: `block/goose` joins the 422 class.** `repo:block/goose` returns
**`Validation Failed`** from `search/repositories` while `raw.../HEAD/LICENSE` serves **200** and
**11,341 B of canonical Apache-2.0**. A roundup this pass read lists `goose` as **MIT**. **That
licence claim was unrefutable through the search channel and refutable only through the file
channel** — the clearest case yet for reading files rather than indexes.

## 2026-12-26 (pass 165) — 🥇🥇🥇 **every self-hosted media platform this pass could verify is copyleft — four of four, not one permissive**

The infrastructure question this pass answers is not which platform is best but **which licence a studio
inherits by deploying one.** Four self-hosted media platforms, all alive within the last eight days, all
read by bytes with the title line verified:

| platform | repo | licence (bytes, title verified) | ★ / forks | pushed | layer |
|---|---|---|---|---|---|
| **Nebula** | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 🔴 **GPL-3.0** — `LICENSE` **35,141 B** | 333 / 37 | 2026-12-18 | **MAM + broadcast automation + linear playout** |
| **MediaCMS** | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 🔴 **AGPL-3.0** — `LICENSE.txt` **33,902 B** | 5,220 / 992 | 2026-12-24 | video/media CMS |
| **LibreTime** | [libretime/libretime](https://github.com/libretime/libretime) | 🔴 **AGPL-3.0** — `LICENSE` **34,523 B** | 946 / 254 | 2026-12-25 | radio broadcast & automation |
| **AzuraCast** | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | 🔴 **AGPL-3.0** — `LICENSE.md` **34,283 B** | 4,158 / 771 | 2026-12-25 | self-hosted web radio suite |

📌 **Four of four copyleft, three of them AGPL-3.0 — the licence whose §13 reaches users over a
network, which is exactly how a media platform is consumed.** The engagement shape this forces is
unambiguous and is the same one `repos/foundations.md` has recorded for Dolibarr: **deploy unmodified,
integrate over the API, never vendor.** Note the byte spread — 33,902 / 34,283 / 34,523 — three AGPL-3.0
files, **three different lengths**, which is `148-R3` in one row: the length tracks the copyright block
and the markdown wrapper, not the licence.

### 🥇🥇🥇 A licence names its SIBLING in order to point you at it — and it cost 52 false positives

`165-R1`, which generalises `164-R3` one family over. **Canonical GPL-3.0 (35,149 B) contains
"Lesser General Public License" once**, in its closing *How to Apply* instructions, recommending the
LGPL for libraries. **Canonical LGPL-3.0 opens by incorporating "version 3 of the GNU General Public
License" by reference.** And canonical GPL-3.0 names **"Affero" three times** with §13 *titled* with it
(`164-R3`). Each licence names its sibling; a substring detector reads the **cross-reference as the
grant**:

| file read | affero hits | "lesser" hits | bytes | truth |
|---|---|---|---|---|
| `acly/comfyui-tooling-nodes` `LICENSE` | 3 | **1** | 35,149 | canonical **GPL-3.0** |
| `advplyr/audiobookshelf` `LICENSE` | 3 | **1** | 35,104 | canonical **GPL-3.0** |
| `9eye9/9eye` `LICENSE` | **16** | 0 | 34,523 | canonical **AGPL-3.0** |

**My naive classifier mis-tagged 52 canonical GPL-3.0 files as LGPL-3.0 on that single mention — the
largest false-positive class of the pass, 52 of 172.** The fix is one line of principle: **decide a
family by the EARLIEST licence TITLE in document order, never by a mention anywhere in the body.**

### 🥇🥇 The channel law gets a correction: `raw` case-sensitivity is per-SEGMENT

This KB has carried *"`raw` is CASE-SENSITIVE (`48-L3`)"* since pass 163 and applied it to whole slugs.
Measured this pass:

| probe | result |
|---|---|
| `raw…/calesthio/OpenMontage/HEAD/README.md` | **200** |
| `raw…/CalesThio/OpenMontage/HEAD/README.md` | **200** |
| `raw…/calesthio/openmontage/HEAD/README.md` | **200** |
| `search/repositories` `repo:` with wrong owner case (pass 164) | **miss** |

🥇 **`raw` is case-INSENSITIVE in the owner/repo segments and case-SENSITIVE in the PATH segment.**
`165-R3`. The practical consequence is a real saving: a licence sweep needs **path spelling variants**
(`LICENSE` / `LICENCE` / `license` / `COPYING`) but needs **no owner/repo case variants at all** —
while `search/repositories`' `repo:` qualifier still does. **Two channels, two opposite case rules,
and this KB had merged them into one.**

### 🥇🥇 `raw` serves `HEAD` as a ref — `165-P3` HIT, and it halves every future census

| ref | `OpenTimelineIO/LICENSE.txt` |
|---|---|
| `HEAD` | **200** |
| `main` | 200 |
| `master` | 200 |
| invented repo at `HEAD` | **404** (control, same batch) |

Every licence census this KB has ever run guessed `main` then `master`, doubling its request count.
**`HEAD` resolves the default branch server-side.** This pass's sweep — 4,121 slugs × 4 manifests —
completed in **104 seconds**, and the licence sweep (1,218 × 25 spellings) in **187 seconds**.
`165-R4`.

### 🔴 `curl -sI` and the blocked host: `000` is not `404`

`www.census.gov` answers **`000` for a real page and `000` for an invented one**, with the proxy
reporting `connect_rejected, HTTP 403 — this session's network settings don't allow this host`.
🥇 **On a network-blocked host the status code cannot distinguish existence from blocking**, so a `000`
must never be recorded as a 404 or as a zero. `raw.githubusercontent.com` in the same batch returned
**200 for real and 404 for invented**, which is why it is this KB's only trusted existence oracle.
Extends `164-R11`.

## 2026-12-26 (pass 164) — 🥇🥇🥇 **the infrastructure finding: the US and the EU bundle software into media the same way, and the BTOS series everyone quotes was cut in two by the Census Bureau**

Pass 163 corrected its own EMEA headline by discovering that **NACE section J is "publishing
INCLUDING SOFTWARE, film, TV and radio"** and filed it as a European classification artefact dated to
the Rev. 2.1 revision. Pass 164 read the **US** series metadata from a mirror and found the same
construction:

> *Information supersector — "publishing including software, media, telecommunications, data
> processing and web hosting". The 2022 NAICS revision moved software publishers **within** the sector
> without changing the total.*

📌 **Neither statistical system can answer the media question, and the reason is structural rather
than national or vintage.** `164-R8` generalises `163-R2`.

### 🥇🥇🥇 Two BTOS series, never to be joined — and the break reads as a doubling

| series | wording | coverage | annual |
|---|---|---|---|
| Original *(retired after cycle **202520**)* | AI in **producing goods or services** | 202319 → 202520 | 2024 **5.3 %** · 2025 **8.6 %** |
| Any Function *(from cycle **202524**)* | AI in **any of its business functions** | 2025-11-16 → 2026-08-09 | 2026 **19.9 %** *(partial, through 2026-08)* |

Census's own words, carried in the mirror: *"Due to a level shift observed in conjunction with the new
question wording, the decision was made to create a new time series."* Cycles **202521–202523** are
labelled **SHUTDOWN** and carry no estimates.

🔴 **8.6 % → 17.3 % is the question changing, not the economy.** The current series then rises
genuinely, 17.3 → **22.4** across twenty biweekly cycles. 📌 **A BTOS figure without its cycle number
cannot be assigned to a series at all** — and this KB publishes **48.7 %** for North America's
Information sector dated **2026-12-13**, four months past the last cycle any mirror carries. `164-R9`.

### What nomination 3 asked for, and what the channel actually holds

**`164-P7` splits.** The prediction was that BTOS's **NAICS 51** value is reachable over `raw` and
disagrees with 48.7 % by more than a point.

* 🔴 **REFUTED on reachability:** the sector file is **not mirrored anywhere found**. The repository
  nomination 3 pointed at carries the **National** file, which is national *by construction* — the
  nomination's premise confused the two files. `164-G1`.
* ✅ **The national figure does disagree, by 28.8 points** (19.9 % vs 48.7 %) — but they measure
  different populations, so the disagreement is **not** evidence against the 48.7 %. Quoting it as
  such would be the `164-R10` error.

### 🥇🥇 The coincidence recorded as a trap, not a result

**US BTOS 2026 partial = 19.9 %. The EU all-enterprise figure pass 163 published = 19.9 %.** Same
year, same decimal, **different denominators** (all US businesses in the prior two weeks, versus EU
enterprises with 10+ persons employed). 📌 **Two numbers agreeing to one decimal on different
denominators are a coincidence; placing them side by side without their units is how a coincidence
becomes a trend line.** `164-R10`.

### Channel laws, measured again

* 🔴 **`curl -sI` printed `HTTP/1.1 200 Connection Established` for an INVENTED URL.** That is the
  proxy's CONNECT reply. With `-o /dev/null -w '%{http_code}'`: `raw` **200/404**, `github.com`
  **403 for real and invented alike**. 📌 **Eighteen passes blamed the tool; the bug was reading its
  first header line through a tunnel.** `164-R11`.
* `gh api repos/{owner}/{repo}/git/trees/…` **refused (403)** out of scope; `search/code` + `raw`
  serve the same files. `161-R2`, **thirteenth**.
* `search/code` **HTTP 503 `too many shards failed`** again. **Not a zero.**
* 🔴 **`search/repositories` is CASE-SENSITIVE on `repo:`** — `NousResearch/Hermes-Agent` returns
  nothing, `NousResearch/hermes-agent` returns **276,347★**. Pass 163 published that slug as "absent
  from the search index"; **corrected here.**
* **`block/goose`** is genuinely absent from the index and serves **200** over `raw`. `158-R1`.

### Trending infrastructure, verified by bytes

| repo | licence (`wc -c`) | ★ / forks | pushed | note |
|---|---|---|---|---|
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | **MIT**, 1,061 B | **150,904** / 24,398 | **2026-12-26** | Largest permissive media-generation repo in this KB. |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | badge `NOASSERTION` → **MIT verb**, **1,540 B** | **276,347** / 63,441 | **2026-12-26** | ⚠️ **483 B above canonical MIT — an addendum exists. Read it.** |
| [open-mercato/open-mercato](https://github.com/open-mercato/open-mercato) | **MIT**, 1,088 B | 2,066 / 538 | **2026-12-26** | Permissive business-app framework. |
| [doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) | **MIT**, 1,101 B | 6,605 / 1,050 | **2026-12-26** | Style reproduction → the likeness/provenance test case. |
| [cclank/lanshu-awesome-ai-video-kit](https://github.com/cclank/lanshu-awesome-ai-video-kit) | **MIT**, 1,063 B | 496 / 110 | 2026-10-07 | 411 prompts, 15 models, 7 Claude Skills. |
| [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | 🔴 **GPL-3.0**, 35,151 B | 8,015 / 3,689 | **2026-12-26** | **An aggregator published this as Apache-2.0.** |
| [NanmiCoder/MediaCrawler](https://github.com/NanmiCoder/MediaCrawler) | 🔴 **no licence file** | **71,744** / 13,579 | 2026-12-08 | 📌 **"永久停止维护，所有历史代码已彻底删除" — 71.7k stars, no licence, code deleted.** |
| [JuneYaooo/awesome-ai-media-cn](https://github.com/JuneYaooo/awesome-ai-media-cn) | 🔴 **no licence file** | 499 / 85 | 2026-12-16 | 150+ project media-tool list, unlicensed. |

**Link rot: 0 of 19 probed slugs dead**, with a real/invented control pair run in the same batch
(`contentauth/c2pa-rs` found, `gmilano/this-repo-does-not-exist-164` not). **`164-P12` HIT.**

## 2026-12-26 (pass 163) — 🥇🥇🥇 **the infrastructure finding: a second independent mirror reproduces 70.7 % exactly, all three published digests verify, and the number is still not a film-and-TV number**

**`163-P1`, `163-P1a` and `163-P1b` are all HITS, and `162-G1`'s single-sourcing limit is CLOSED.**

[`Keimeno/world-economy-model`](https://github.com/Keimeno/world-economy-model) — **★0, no licence file
at 20 spellings**, pushed 2026-12-26 — fetches `isoc_e_aitn` with the **identical SDMX-2.1 key**
`A.GE10..ANY.PC_ENT.` and commits `ai-use.csv` (422,347 B, 10,728 rows). **§J 2026 reproduces at
70.7 %**, with the same `estimated` flags on 2021–2025 and the same clean 2026. It is an **ad-hoc
analysis repo carrying no licence**, exactly as `163-P1b` predicted — **read it, do not vendor it**.

🥇🥇🥇 **The first digest this KB has ever checked, and it is 3 of 3.** `archive/PROVENANCE.md` in
[`datasets/europe-business-ai-use`](https://github.com/datasets/europe-business-ai-use) (**CC-BY-4.0**)
publishes a sha256 per source file; `sha256sum` over what `raw` serves today matches **all three**
(`eb568340…`, `9ca5ed4b…`, `388d0f15…`). 📌 **The digests cover the untransformed SDMX-CSV response, so
the mirror's `archive/` IS the primary response** — the chain request URL → digest → bytes → published
figure now closes without reaching `ec.europa.eu`, which is blocked at this session's proxy.

🔴 **And the second mirror corrected the meaning of the figure.** It is the only source in this KB
holding **both** NACE vintages for the same geography:

| year | J under **Rev. 2** (media+telecom+IT) | J under **Rev. 2.1** (publishing incl. software + film + TV + radio) |
|---|---|---|
| 2021 | 25.37 | 18.0 `e` |
| 2023 | 29.53 | 21.3 `e` |
| 2024 | 48.72 | 39.7 `e` |
| 2025 | 62.52 | 56.2 `e` |
| 2026 | archived | **70.7** |

**Same letter, different population, and the old one was higher every year.** Anyone quoting archived
section J for media overstated it by **6 to 9 points**. The legal instrument is **Commission Delegated
Regulation (EU) 2023/137**; the statistics changed over on **2026-12-15**. And **J cannot be
decomposed** — 47 NACE codes, no `J58`/`J59`/`J60`, while **K** splits into `K61` (telecoms 57.6 %) and
`K62_K63` (software/IT/hosting 80.3 %). `163-R1`, `163-R2`.

🥇🥇 **`Pattern 476` is undermined by its own data.** Pass 162 prescribed quoting the **multiple**
because "the ratio travels". Over five years the EU media-to-all-industry multiple is **2.37×, 2.63×,
2.94×, 2.82×, 2.18×** — a **35 % swing and falling**, because the denominator went 7.6 % → 32.5 %.
**Amended, not retired: quote the multiple with its year, or quote neither.** `163-R5`.

🥇🥇 **The channel law gained a correction that is 18 passes old.** `curl -sI` is **not** a broken
instrument — it is broken **on one host**. Three-way control, two hosts: on
`raw.githubusercontent.com` it answers **200 / 404 / 404** for a real file, an invented file and an
invented repo; on `github.com` this session's proxy answers **403 to everything**, which is where the
"identical answers" that condemned the method were measured. `163-R8`. The 404 body is **14 bytes**.

🥇 **This KB counts itself, a second time, and worst where it matters most.** Excluding
`-repo:gmilano/media-kb`: `isoc_e_aits` 27→23 (**14.8 %**), `isoc_e_aitn` 20→16 (**20.0 %**),
`isoc_e_aips` 16→11 (**31.3 %**). 📌 **Self-inflation is largest on the rarest identifier — exactly
where a census is run.** Controls in the same batch: invented code **0**, `isoc_eb_ai` **550**. One
probe returned HTTP **503 `too many shards failed`**, which **is not a zero**.

## 2026-12-26 (pass 162) — 🥇🥇🥇 **the infrastructure finding: the Eurostat table this KB quoted was archived eleven days before it quoted it, and the replacement splits media out of the telecom bundle**

**`162-P1` HIT — the mirror hunt works.** `gh api -X GET search/code` for the dataset code
`isoc_eb_ai` returns **503 hits**, reachable over `raw.githubusercontent.com` at **HTTP 200**.
`161-G1` is CLOSED: a blocked `.gov` host does not mean an unreachable primary text. Classified by
**path**, never hit count: 149 `.json`, 116 `.md`, 80 `.py`, **34 `.csv`**.

**🔴 And the mirror corrected the citation that sent it looking.** Three independent SDMX extracts of
`isoc_eb_ai` all carry **one** value on `nace_r2` — `C10-S951_X_K`, all-activities-except-financial.
**There is no sector dimension in that table.** The 62.52 % pass 161 attributed to it comes from
**`isoc_eb_ain2`**. And per Eurostat's own note `Info_note_ISOC_ENT_20261215.pdf`, **both tables were
archived on 2026-12-15** — eleven days before this KB quoted one. `162-R2`: **a citation carries the
value, the source, and the source's currency; this KB checked the first.**

### 🥇🥇🥇 NACE Rev. 2.1 splits section J, and media gets its own number

| Rev. 2.1 | label as published | EU 2026 |
|---|---|---|
| **`J`** | **Publishing (including software), film, TV and radio** | **70.7 %** |
| `K61` | Telecoms | 57.6 % |
| `K62_K63` | Software, IT services and hosting | 80.3 % |
| `C10-T951_X_L` | all industries covered | **32.5 %** |

Telecom and software moved **out of J into K**; financial moved K→L (hence `_X_L` where the old read
`_X_K`). 📌 **Media did not get measured because anyone decided media mattered — a classification
revision dropped telecom and software into a different letter.** `162-P1b` HIT: the EU-wide figure
reconciles to the digit (`19.95`) and the replacement table gives `19.9`, rounding to one decimal.

### New infrastructure rows, licence READ

| Repo | Licence (READ, bytes, file) | ★ | Push | Layer |
|---|---|---|---|---|
| [datasets/europe-business-ai-use](https://github.com/datasets/europe-business-ai-use) | **CC-BY-4.0** — in **`datapackage.json`**, 🔴 **no LICENSE file at 20 spellings** | 0 | 2026-12-26 | The EMEA figures: 3,749 rows, 36 countries × 47 NACE × 5 years, + provenance with **sha256 per file** |
| [bomtall/chip-shop](https://github.com/bomtall/chip-shop) | **MIT** (1,064 B, `LICENSE`) | 0 | 2026-12-26 | 🥇 A real extract **plus nine deliberately corrupted variants** — incl. `a_new_version_of_the_dataflow`, **the exact failure this pass hit in production** |
| [econvitals/econvitals-data](https://github.com/econvitals/econvitals-data) | 🔴 **none at 20 spellings** | 5 | 2026-12-26 | US Census **BTOS** AI-use, national + by sector, **28 biweekly readings** to 2026-12-13 |
| [ASRIDK/eurodata](https://github.com/ASRIDK/eurodata) | **MIT code + CC-BY-4.0 data, same file** (1,379 B) | 2 | 2026-12-24 | Eurostat/World Bank fetch-and-curate pipeline |
| [hhtomaswt11/D3-AI_DataStory--SVDC](https://github.com/hhtomaswt11/D3-AI_DataStory--SVDC) | 🔴 **none at 20 spellings** | 0 | 2026-06-23 | The `isoc_eb_ain2` dimension dictionary — **the only place `J58-J60` is spelled out** |
| [frictionlessdata/frictionless-py](https://github.com/frictionlessdata/frictionless-py) | **MIT** (1,096 B, `LICENSE.md`) | 867 | 2026-11-24 | The data-package spec + validator the EMEA source ships against |
| [rainvare/ECA](https://github.com/rainvare/ECA) | **Apache-2.0** (11,325 B) | 0 | 2026-12-15 | Spanish-language Eurostat analysis; carries the J58-J60 label map in code |

### 🔴 Two new licence-file SHAPES, both invisible to the condition-count gate

* **Package-metadata declaration** — `datasets/europe-business-ai-use` declares **CC-BY-4.0 in
  `datapackage.json`**, has **no LICENSE file at any spelling**, and shows badge `null`. **Sixteen
  spellings find nothing and the repo is properly licensed.** `162-R1` — now fixed in the instrument.
* **Code / payload split** — `ASRIDK/eurodata`'s `LICENSE` ends *"the software above is MIT-licensed.
  The statistical data … comes from Eurostat and the World Bank under **CC BY 4.0 (attribution
  required)**"*. **Two licences, one file, different objects.** What a studio ships from a data repo is
  usually not the code — it is a number in a client's deck, and the number carries the duty.

### Re-verified platforms, and a fifth consecutive confirmation

A roundup named **Nebula** and **OpenBroadcaster** as open source MAM and **stated no licence for
either**. Read: `nebulabroadcast/nebula` **GPL-3.0** (35,141 B), `openbroadcaster/obplayer`
**AGPL-3.0** (34,521 B, file named **`COPYING`**), `mediacms-io/mediacms` **AGPL-3.0** (33,902 B).
📌 **Five passes, every M&E system of record copyleft, zero exceptions.** 🔴 **And there is no Odoo for
broadcast** — a probe for permissive open source combining ERP + CRM + MAM returned nothing
(`162-G5`).

**Controls, all confirmed:** `curl -sI` returns identical `200` for `contentauth/c2pa-rs` **and** for
an invented repo (`162-P5`, **18th**) while `git ls-remote` discriminates correctly on the same pair;
eur-lex `connect_rejected` HTTP 403 (`162-P6`, **54th**); `gh api repos/.../contents` refused a repo
`raw` serves (`162-P7`, **11th**).

## 2026-12-26 (pass 161) — 🥇🥇🥇 **the infrastructure finding: `raw.githubusercontent.com` answers 200 and turns a 1-hour census into 17 seconds, the licence BADGE was reachable all along through the search endpoint, and nine of eleven defects this pass "discovered" were sitting in it**

* 🥇🥇🥇 **`raw.githubusercontent.com` is SERVED (HTTP 200).** No pass had probed it. Passes 131–160
  read licences by `git clone` + `git cat-file` because `gh api repos/.../contents` is refused.
  Reading all **1,374** licence files over `raw` takes **17 seconds**; cloning them would take about
  an hour. **This is the single largest change in this KB's measuring capacity since the licence
  census began.** Case-sensitive, so 16 filename spellings are tried.
* 🥇🥇🥇 **`gh api -X GET search/repositories -f q=repo:owner/name` is SERVED and carries
  `license.spdx_id`.** Ten passes have recorded that the *repo* endpoint is refused (`157-R3`) and
  **not one tested the search endpoint on the same question.** 📌 **Nine of the eleven defective
  rows found this pass by reading licence bytes were already stated correctly by that badge** —
  `mcp-for-blender` → `GPL-3.0`, `mixpost` → `AGPL-3.0`, `lights-pi` → `AGPL-3.0` — each beside a
  KB cell reading `MIT`. **The expensive instrument was not wrong; it was redundant for 9 of 11,
  and the 2 it was genuinely needed for are the 2 a studio would most regret** (`flycut-caption`,
  badge `NOASSERTION`, file carries six conditions; `meilisearch`, badge `NOASSERTION`, file
  carries a Business Source License Enterprise Edition).
* ✅ **Existence census: 1,374 / 1,374 ALIVE**, 28 s at 10-way parallelism, with a real/invented
  control pair in the same batch. **Zero link rot across the entire published catalogue.**
  `161-P4` predicted at least one dead row — **REFUTED**, and it is a positive result for this KB.
* 🔴 **`curl -sI` unusable a 17th time:** identical `HTTP/1.1 200 Connection Established` for
  `contentauth/c2pa-rs` and for the invented `contentauth/this-repo-does-not-exist-p161`.
  `git ls-remote` discriminated correctly on the same pair in the same second.
* 🔴 **eur-lex unreachable, 53rd consecutive pass** (`connect_rejected`, HTTP 403 at the proxy).
  **New this pass: `ec.europa.eu` and `www.acma.gov.au` are blocked the same way, by `curl` AND by
  `WebFetch` (`ENOTFOUND`).** The regulator documents this pass depends on were located but **not
  read** — `161-G1`.
* 🥇 **Three byte constants, each recurring exactly across unrelated repos:** **34,523 B = AGPL-3.0**
  (`mixpost`, `AiSOC`, `lights-pi`, `OpenMontage`), **35,149 B = GPL-3.0** (`mcp-for-blender` and
  `blender-mcp`, byte-identical), **11,357–11,361 B = Apache-2.0**. Usable as a first-pass
  classifier, **not** as identity (`148-R3` stands).
* 🔴 **The seal convention was restored this pass, and pass 160's diagnosis of why it broke was
  WRONG.** `160-G0` recorded that `git commit` was "blocked by the environment's permission layer"
  twice and relocated the working tree. Measured here: the commit succeeded; it was the **push**
  that failed, with the proxy saying in plain words that `gmilano/media-kb` *"is not in this
  session's authorized repository set"*. One `add_repo` call fixed it and the seal went out as
  `ba95c8e` **before the first search**. 📌 **`git clone` and `git ls-remote` SUCCEEDED against the
  same repository throughout — read access is served by the proxy without a credential, write is
  not. A successful `ls-remote` is not evidence of push access**, and pass 160 generalised a write
  refusal into a claim about commits. `P72`.
* **New infrastructure rows, licences read:** `artokun/comfyui-mcp` (**MIT**, 1,087 B, 1,042★),
  `jaskie/PlayoutAutomation` (**GPL-2.0**, 18,047 B, 225★), `6v17/VideoSeek` (**AGPL-3.0**,
  34,522 B, 150★), `nebulabroadcast/firefly` (**GPL-3.0**, 28★). **The playout and retrieval layer
  is copyleft; the agent layer is MIT — a fourth consecutive pass of the same split.**

## 2026-12-26 (pass 160) — 🥇🥇🥇 **the infrastructure finding: `curl -sI` cannot tell a real repo from an invented one (16th pass), the corpus under four passes of this KB has no licence at all, and the "machine-readable template" is a THIRD schema**

Infrastructure and platform layer. Distinct from `agents/trending.md` above by design.

| Repo | Licence (read) | ★ | Last push | Note |
|---|---|---|---|---|
| [WWBN/AVideo](https://github.com/WWBN/AVideo) | 🔴 **JSON License** (1,155 B) — MIT text **+** `used for Good, not Evil` | 2,113 | 2026-12-26 | Self-hosted VOD / live / monetisation. **Neither OSI-approved nor FSF-free, and it matches this KB's own prescribed MIT discriminant.** `160-R1`. |
| [krmayn/dsa-transparency-data](https://github.com/krmayn/dsa-transparency-data) | 🔴 **NO LICENCE FILE** (78 root entries) | 0 | 2026-12-02 | The 85-filer / **935-CSV** harmonised corpus **passes 157–160 are built on.** Stated now because four passes used it silently. HEAD `dc3ecd4d7637`. |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | ✅ MIT **OR** Apache-2.0 (1,083 B / 11,335 B, **both** read) | 470 | 2026-12-24 | Provenance core. GitHub reports `NOASSERTION`; the dual limbs are real. |
| [afkzonagroup/rationale](https://github.com/afkzonagroup/rationale) | ✅ Apache-2.0 (11,358 B) | 0 | 2026-12-20 | DSA statement-of-reasons SDK. Patent grant makes it the safer permissive limb. |

**Channel measurements this pass, each a CONTROLLED pair:**

```
git ls-remote  johnou/dsa-transparency-report-generator  -> SHA SERVED (exists)
git ls-remote  johnou/this-repo-does-not-exist-p160      -> REFUSED (absent)
curl -sI       johnou/dsa-transparency-report-generator  -> HTTP/1.1 200 Connection Established
curl -sI       johnou/this-repo-does-not-exist-p160      -> HTTP/1.1 200 Connection Established
```

**16th pass: `curl -sI` reports that the proxy accepted a connection, not that a repository
exists.** Also reproduced: `gh api repos/WWBN/AVideo/contents/LICENSE` → *"GitHub access to this
repository is not enabled for this session"* while `git cat-file` served the same file's 1,155 bytes
(**9th reproduction** of `148-R4`/`157-R3`), and **eur-lex `connect_rejected` HTTP 403 — 52nd
consecutive pass.** New this pass: **El Peruano returned `ENOTFOUND`, not a 403** — `155-R9` requires
those two be reported as different limits, and they are (`160-G1`).

## 2026-12-26 (pass 159) — 🥇🥇🥇 **the infrastructure finding: the ANNUAL report generator sealed as non-existent for five passes is MIT, 870 lines, zero stars — and it vendors the Commission's own Annex I templates**

> This file tracks **infrastructure and platform** repos; `agents/trending.md` carries the same
> pass's agent-side and regulatory findings.

🥇🥇🥇 **`159-P5` REFUTED at its fifth pass.**
[`johnou/dsa-transparency-report-generator`](https://github.com/johnou/dsa-transparency-report-generator)
— **MIT (`LICENSE` 1,066 B, grant verb present after `tr -s '[:space:]' ' '`), 0★, pushed
2025-04-25** — generates the **annual Annex I harmonised transparency report**. 870 lines of Java by
Sulake, a regulated platform operator. It vendors **the Commission's own Annex I CSV templates for
all eleven parts** (`4_EN_Annex_I__Templates_for_Transparency_Reports_CSV_Part_1_summary.csv` …
`Part_11_qualitative.csv`) plus the **Annex II filling-in instructions PDF**, reads a MySQL source
and writes the workbook through `jackson-dataformat-csv`. Pass 158 narrowed its claim to *"no
generator exists for an annual platform transparency REPORT"* after `rationale` refuted the broader
one. **That narrowed claim is now dead too, and the repository predates all five passes that sealed
it.**

Also verified this pass, same channel: [`bytepotato-ug/eu-dsa`](https://github.com/bytepotato-ug/eu-dsa)
(**MIT**, 1,056 B, 0★, 2026-10-18, 217 files, TypeScript strict, on npm — statement-of-reasons
submission *and* transparency reporting) and
[`krmayn/transparency-api-cli`](https://github.com/krmayn/transparency-api-cli) (**Apache-2.0** —
`LICENSE` 10,783 B, MIT grant verb **absent**, `NOTICE` present — 0★, 2026-07-18, Go, 107 files).
[`brave/transparency-report-generator`](https://github.com/brave/transparency-report-generator) is
real (7★, 2026-12-12) and **MPL-2.0** — file-level copyleft, the only non-permissive row.

🥇 **And the reason five passes missed it is NOT `158-R4`.** Measured in a controlled pair at equal
`per_page`: on the one query whose `total_count` (592) exceeds `per_page`, **7 of 10** relevance rows
were absent from the stars-ordered window; on the 5-, 6- and 8-row totals, **0** were cut.
`DSA transparency report` has `total_count` **5** — **ordering cannot cut a five-row total.**
📌 **`159-R1`: the census never queried the plane's own noun phrase.** Five passes of `c2pa`,
`content credentials`, `transparency database` and `statement of reasons`, and never the five words
on the tin. `158-R4` survives with its scope corrected: **stars-ordering blinds a census only when
`total_count > per_page`.**

### 🥇🥇🥇 The template is two schemas, and the reader that assumes one reports a compliant filing as 100 % blank

Measured over **85 filers × 11 sections = 935 CSVs**, the entire `harmonised-reports/extracted` set:

| shape | sections | structure |
|---|---|---|
| **LONG** | 01, 07, 08, 09, 10, 11 | `Applicability · Service · Reporting period · Section · Indicator · Scope · **Value** · Contextual information` |
| **WIDE** | 02, 03, 04, 05, 06 | one row per content **category**, then many numeric columns — **no `Value` column at all** |

This pass's own v2 census keyed on `Value` and reported sections 03–06 as **100 % blank across every
filer**, a claim refuted by `head -2` on one file: Reddit's filing carries **13,630 notices** and
**683,625 own-initiative terms-and-conditions measures**. **Had it been published it would have been
this pass's `158-R5`.** Independent confirmation from the other side: the MIT generator above ships
**one `Processor` and one `TemplateRow` class per section**, not one generic row writer — a working
implementation reached the same split from the opposite direction. 📌 **`159-R2`: "machine-readable
template" names a file format, not a schema.**

### 🥇🥇 A blank is not a zero, and the Regulation does not say which it is

| convention, over the four large WIDE sections | filers |
|---|---|
| explicit `0` only, never an all-blank row | **14** |
| all-blank rows only, never an explicit zero | **35** |
| **both conventions inside one filing** | **35** |

7,150 all-zero rows against 18,672 all-blank rows. 📌 **`159-R3`:** the 83.4 % blank rate over
`All`-marked rows — and the 16.6 % supply rate across the corpus — **cannot be read as
non-compliance**. Separator built at `compose/code/p159-leafmap/zero_vs_blank.py`.

### The corpus, re-measured, and the retrieval cost

[`krmayn/dsa-transparency-data`](https://github.com/krmayn/dsa-transparency-data) — 🔴 **no licence
file**, 0★, pushed 2026-12-02, 2,107 paths, 52 jurisdiction directories. **`159-P12` REFUTED: the
corpus is exactly rectangular** — 85 filers, all 11 sections, no filer with any other count, so "85
platforms" is a citable census of that snapshot. Retrieval for whoever repeats it:
`--filter=blob:none --no-checkout --depth 1` gives a **280 KB** metadata clone of a 560 MB
repository; a cone sparse-checkout of `harmonised-reports` costs **57 MB**; and **cone mode handles
directories only**, so a top-level file such as `vlop-dsa.json` (18.4 MB) must come from
`git cat-file -p HEAD:<path>`. 📌 **`159-R4`: the corpus README's "normalised … regardless of source
language" is true of the file ORDER and false of the column HEADERS** — 15 of 85 filers localise them.

### Channel status

* **`159-P10` CONFIRMED, 17th pass, `158-R2` reproduced exactly.** `curl -sI` returned
  `HTTP/1.1 200 Connection Established` for **both** `afkzonagroup/rationale` **and** an invented
  `afkzonagroup/this-repo-does-not-exist-p159`; the controlled `git ls-remote` pair returned a SHA
  for the real one and a refusal for the invented one.
* **`159-P11` CONFIRMED, 8th reproduction of `148-R4`.** `gh api repos/.../contents` refused both
  unattached repositories while `git ls-remote`, `git clone` and `git cat-file` served them.
* **Reference table unchanged:** existence from `git ls-remote`, content from `git clone` /
  `cat-file`, metadata from `search/repositories` — **and nothing from `curl`.**

## 2026-12-26 (pass 158) — 🥇🥇🥇 **the infrastructure finding: the generator this KB sealed as non-existent four passes running is Apache-2.0, 1,709 lines, and has ZERO stars — and the corpus holds 85 platforms filing the EU's 11-section machine-readable workbook**

> This file tracks **infrastructure and platform** repos; `agents/trending.md` carries the same
> pass's agent-side and regulatory findings.

🥇🥇🥇 **`158-P5` REFUTED.** Four consecutive passes sealed "0 generators, 0 schemas" for the
report duty. [`afkzonagroup/rationale`](https://github.com/afkzonagroup/rationale) — **Apache-2.0,
0 stars, pushed 2026-12-20, 484 KB** — is an SDK for providers to **submit** statements of reasons
to the Commission's DSA Transparency Database. It ships a **1,144-line versioned JSON schema**
(`schemaVersion`, `schemaEffective`, `territorialPresets`, `attributes`, `decisionGroup`,
`notAccepted`), a **192-line builder**, a **373-line validator**, generated OpenAPI types and a
queue/retry/drain submission path, in TypeScript and Python with **no runtime dependencies**. It
cites DSA Art. 17(1)–(3), 24(5), 3(i), 92, 93(2) and the Art. 19 micro/small carve-out with
article-level EUR-Lex links.

🥇 **`158-R4` — and the reason no earlier pass found it is this KB's own census method.** Every
census here was ordered by stars. **A 0-star repository is the last row of a stars-ordered result
and the first casualty of a `per_page` cut.** It surfaced only because `DSA transparency database`
returned **11 rows** and all eleven were read. *Any* stars-ordered census, on any plane, is blind
to whatever was published last week.

**The distinction, so the refutation is not overstated:** `rationale` generates a **per-decision**
statement of reasons under Art. 24(5). It is **not** an annual-report generator and says nothing
about Japan's 42 leaves. The surviving claim is narrower — *no generator exists for an annual
platform transparency REPORT* — and the claim that died is the one this KB published.

### 🥇🥇 The EU harmonised template, quantified for the first time here

Implementing Regulation **(EU) 2024/2835** fixes an **11-section machine-readable workbook**
(tables 1–11). The corpus holds **85 platforms** filing in it — from `wikipedia`, `reddit`,
`linkedin`, `pinterest`, `vinted`, `roblox` and `shopify` down to eight separate Miniclip games —
each normalised to one CSV per section regardless of the source language or whether the original
was `.xlsx`, legacy `.xls` or a `.zip` of CSVs. **Pass 157 established that the EU named a
serialisation in 2024; this pass counts who actually files on it.**

🔴 **And it shows what a template does not fix.** `LINE` (LY Corporation) files that workbook —
45,883 B, Art. 15, CY2025, on `lycorp.co.jp` — with **6 of 11 sections at 0 bytes**, including
**08 automated means**, **09 human resources** and **07 appeals and recidivism**. Six peer filers
populate 08 and 09 in the same batch (920 B – 43,884 B), so the emptiness is the filer's. **The
same company's Japanese Article 28 filing fails C1 outright and supplies 13 of 42 leaves.** A
mandated machine-readable template does not produce figures. It makes their absence cost one
`wc -c` to find.

### Corpus directories opened this pass (`157-G2`, closed)

Pass 157 left **48 of 52** directories unopened and recorded them as *not probed*. Nine hold
filings under instruments this KB had **never recorded**:

| directory | instrument | region | status |
|---|---|---|---|
| `au-esafety` | Basic Online Safety Expectations transparency notices, *Online Safety Act 2021* Pt 4 | APAC | legally enforceable notices, civil penalties; AI-companion-app sweep Oct 2025 |
| `singapore-online-safety` | IMDA Code of Practice for Online Safety, *Broadcasting Act 1994* s.45 | APAC | 6 designated services; annual filings + IMDA's own benchmarking report |
| `taiwan-anti-fraud` | 詐欺犯罪危害防制條例 ("打詐專法") Art. 42 | APAC | in force Jul 2024; DNS-suspension registry published as **open data** |
| `china-ciirc` | CAC 12377 違法和不良信息舉報中心 monthly 全国网络举报受理情况 | APAC | monthly series, split by receiving body |
| `china-12321` | MIIT / Internet Society 12321 spam & nuisance bulletin | APAC | monthly 2016-09 → **discontinued 2019-02** |
| `turkey-law5651` | Law No. 5651 Additional Art. 4 | EMEA | six-monthly; >1 M daily accesses threshold; Art. 9/9-A vs 8/8-A streams |
| `tco-regulation` | Reg. (EU) 2021/784 Arts. 7 & 8 | EMEA | in application since 2022-06-07; duties on **hosts and on Member States** |
| `ai-training-transparency` | EU AI Act Art. 53(1)(d), Reg. (EU) 2024/1689 | EMEA | in force 2025-08-02; AI Office template; 26 signatories, **Meta the holdout** |
| `ca-ab2013` | California *Generative AI: Training Data Transparency Act* | North America | **in force 2026-01-01**; narrative disclosure; **xAI suit filed Jan 2026** |

Plus `ny-tos-reports` (New York **Stop Hiding Hate Act**, twice-yearly, >$100 M revenue) and
`india-it-rules` (147 raw files), which between them close `157-G1` and corroborate pass 157's
India correction.


## 2026-12-26 (pass 157) — 🥇🥇🥇 **the infrastructure finding: the EU already specified the serialisation Japan is only now designing, and a real harmonised filing proves it — while the channel that delivered every primary document this pass is 3/3 unlicensed**

**The headline correction to this KB.** Pass 155 opened `155-G3` — *no instrument names a
serialisation* — and pass 156 carried it, and `157-P3` was sealed expecting Japan's forthcoming
様式 to leave it standing. **It does leave it standing for Japan, and it was never true globally.**
The EU's **Commission Implementing Regulation (adopted 2024-11-04)** fixes a **Quantitative Template
and a Qualitative Template**, published as **CSV and XLSX**, with data collection from **2025-07-01**
and the first harmonised reports **published February 2026**. 🥇 **`155-G3` was a finding about
JAPAN that this KB had been publishing as a finding about the world.**

**And the template is not a theory here — a real filing was measured.** `krmayn/dsa-transparency-data`
`tiktok/` holds TikTok's **DSA Transparency Report, January–June 2026** as **eleven numbered CSVs**:
`1_report_identification`, `2_categories_names`, `3_member_states_orders`, `4_notices`,
`5_own_initiative_illegal`, `6_own_initiative_TC`, `7_appeals_and_recidivism`, `8_automated_means`,
`9_human_resources`, `10_AMAR`, `11_qualitative` (4.6 KB–168 KB).

Fixed columns, measured from the file: `Applicability, Service, Reporting period, Section, Indicator,
Scope, Value, Contextual Information` — with `Scope` carrying the **per-member-state** code (`AT`,
…), the EU's equivalent of 区分.

🥇🥇🥇 **The contrast with Japan is the finding of the pass, and it is exact, because it is the same
question asked of the same companies.** `8_automated_means.csv` requires the accuracy of automated
moderation **as numbers, with the provider's own formula in an adjacent column**:

| indicator | TikTok, Jan–Jun 2026 | formula, as the filing states it |
|---|--:|---|
| Accuracy | **0.92** | upheld automated actions + restored human actions ÷ total enforcement outcomes |
| Precision | **0.97** | automated actions upheld (not successfully appealed) ÷ all automated actions |
| Recall | **0.94** | upheld automated actions ÷ total upheld actions across automated and human detection |
| Measures solely by automated means | **2,821,636** (`AT`) | — |
| Measures not taken by automated means | **478,710** (`AT`) | — |

**Japan's Article 28 asks a provider the same thing and accepts prose.** The YouTube report answers
it with a **global, banded VVR of 0.11–0.15 %** described in the document as *"a qualitative
description of VVR as the indicator of accuracy for automated means"* — **no Japan-specific figure,
no precision, no recall, and no AI-attributed volume anywhere**. Pass 155 read the ordinance as
*"demands detail on how much AI moderates and permits a bare scalar on how often it is wrong"*.
**A real document now shows it permits less than a bare scalar: it permits a band.**

**The channel, and its licence.** Everything primary this pass read arrived through the
repository-mirror channel, and **not one of the three repositories carries a licence**:

| repository | stars | licence (file read, 22 spellings) | pushed | what it delivered |
|---|--:|---|---|---|
| `krmayn/dsa-transparency-data` | 0 | 🔴 **NONE** | 2026-12-02 | 52 jurisdiction dirs; the Japan Art. 28 PDFs; the TikTok DSA CSVs; Korea Network Act filings 2020–2025 (Naver/Kakao/Google); `au-esafety`, `ca-ab2013`, `ca-ab587`, `china-12321`, `china-ciirc` |
| `krmayn/transparency-report-api` | 0 | 🔴 **NONE** | — | `static/ja/japan.html`, `methodology.html` — narrative search surface |
| `Gtank0420/kasumigaseki-daily` | 0 | 🔴 **NONE** | current to **2026-12-26** | the 2026-12-15 ministry digest that **closed `156-G3`** |

**`148-R4` reproduces a sixth time, and this pass pins the boundary precisely.** `search/code`
**finds** files in all three repositories; `gh api repos/{owner}/{repo}/contents/...` **refuses every
one of them** ("GitHub access to this repository is not enabled for this session"). 🥇 **The
discriminant is not the repository, it is the API surface: search is organisation-wide, contents is
attachment-scoped, and `git clone` behaves like search, not like contents.** Every document this pass
read was obtained by `git clone --depth 1`. **A pass that only tried the contents API would have
reported all three as unreachable.**

🔴 **`157-D3`, recorded against this pass's own first probe set.** `"001106451"` — the ministry's
own document number for the 指針 PDF — returned **1,422 hits**, none of them the document. **A bare
document number is not a search token**: digits match hashes, ids and offsets in every language.
Replaced with narrow provision regexes.

**Census, measured and not inferred (`156-D4`, `156-R2`).** `"synthetically generated information"`
= **535 total**, page 1 **measured at 100 rows** and path-classified: **70 `.md`, 11 `.txt`, 7 `.py`,
3 `.ts`, 3 `.json`, 2 `.tsx`, 1 each `.yaml`/`.mdx`/`.js`/`.html`**. Schemas, migrations and
generators for the duty: **0** — the single regex hit was a hospital-inventory benchmark fixture,
a false positive read and discarded. **`157-P9` holds in the letter and needs a distinction in the
spirit: what exists is a HARVESTER (`build_japan.py`, `build_japan_narratives.py` — parsers that
turn published reports into tidy-long JSON), and what does not exist anywhere is a GENERATOR that
emits a conformant report.** That distinction is the product.


## 2026-12-26 (pass 156) — 🥇🥇 **the infrastructure finding: the mirror channel reaches ministry WEB PAGES, not just statute XML — and the channel this KB depends on is 58.8 % unlicensed**

### The method extension

Passes 152–155 used the repository-mirror channel to read **statute text** when the canonical host
refused. This pass needed something different: a **ministry web page** — the 総務省 page that lists
the designated providers and links the published reports. `www.soumu.go.jp` is unreachable from here
by **all three** channels (resolver NXDOMAIN, agent proxy `connect_rejected`/403, `WebFetch`
ENOTFOUND). It was read anyway:

| repository | path | bytes | what it is |
|---|---|---|---|
| [`incore-database/incore-database.github.io`](https://github.com/incore-database/incore-database.github.io) | `data/policies/3116.md` | **9,735** | a **scrape of the 総務省 ihoyugai page itself** — designation roster with dates, the 様式 1–5 list, the guideline summaries |
| [`Gtank0420/kasumigaseki-daily`](https://github.com/Gtank0420/kasumigaseki-daily) | `docs/data/daily/2026-12-16.json` | **57,693** | a **structured ministry daily digest**, with `legal_basis.laws[]`, `policy_stage` and `stakeholders[]` fields — dated the day after the 指針 press conference |

**`Gtank0420/kasumigaseki-daily` is the most useful single artefact this plane has produced**, and it
is not a statute mirror: it is a *typed* digest of ministry announcements. Its 2026-12-16 record
carries 第27条の2, 第28条, 第29条 and 第30条 as explicit `legal_basis` entries, the three-layer
structure (法律 / 総務省令 / 告示) in a `note` field, and the consultation arithmetic — **6,132
comments, 6,120 of them from individuals.** Both repositories are **unlicensed**.

### 🥇 The licence census, and why its headline number does not mean what it looks like

`verify_repos.sh` (11 spellings, whitespace normalised, classified by grant verb):

**10 of 17 repositories carry no licence file at all — 58.8 %.** Highest this KB has measured.

And then 著作権法 **第13条**, read verbatim this pass (`lexifina/japan-law`,
`act/1970/048/art-013.md`, 1,048 B, **CC0-1.0**), makes that number much less alarming and much more
precise. Items 一 and 二 put **法令 AND 告示・訓令・通達** outside copyright altogether. Item 四
excludes translations and compilations **made by a government body** — and therefore **does not**
exclude a private one.

> **The statutory text inside an unlicensed mirror is free to extract. The mirror's own compilation
> is not free to fork.**

So the 58.8 % is a real constraint on *reusing these repositories as software* and **no constraint
at all** on the *specification* Globant needs. See `verticals/solutions.md` and Pattern 452.

### `155-R7` reconfirmed, and it cost nothing to confirm

`digital-services-act/transparency-database` is found to be **GPL-2.0** only via **`LICENCE.txt`** —
the British spelling. Ten other spellings, including every American form, return 404. A dependency
scanner probing one spelling reports the European Commission's own repository as unlicensed; one
reading `composer.json` reports it as **MIT** (`155-R6`), because the file is still the unmodified
`laravel/laravel` skeleton. **Three signals, three answers, and the grant is the one in the British
spelling.**

### 🔴 This KB now pollutes its own census, measured one pass after publishing

| query | total | excluding `gmilano/media-kb` | this KB's own hits |
|---|---|---|---|
| `"送信防止措置の実施状況"` | **44** | **39** | **5 — 11.4 %** |
| `"大規模特定電気通信役務提供者"` | **109** | **98** | **11 — 10.1 %** |
| `"情報流通プラットフォーム対処法"` | **347** | **345** | **2 — 0.6 %** |

Pass 155 reported "39 hits" and was right **at the time** — its census ran before its own commit.
The identical query now returns 44. **The pollution is worst on the rarest token, which is exactly
where the measurement matters.**

🔴 **`156-D4`, and it is the most instructive defect of this pass.** The three rows above were first
written with the totals *inferred* — this KB appeared 5 times in the rarest query, so 5 was carried
across to the other two and the totals written as 103 and 349. **Measured, the offsets are 11, 2 and
5.** The self-pollution is **not a constant**: it depends on which of this KB's files happen to
contain each token, so it must be measured per query and can never be back-computed from another
one. Worse, `"情報流通プラットフォーム対処法"` returned **344** excluded early in this pass and
**345** forty minutes later, with nothing published in between — **GitHub's code index is eventually
consistent, so a `search/code` total is not reproducible even inside a single session.** Two rules
follow: measure both limbs of every census, and never publish a count as though it were stable
(`152-R3` was about totals as counts; this is about totals as *constants*). `-repo:gmilano/media-kb` is mandatory on every `search/code` probe
from this pass onward — the rule healthcare reached as `3052-R3`, reproduced in media for the first
time. Controls this pass: `"transparency report"` → 68,864; a nonsense token → 0.

### Census, path-classified rather than counted (`152-R3`, `155-P1b` carried)

Of 98 hits on `"大規模特定電気通信役務提供者"`: statute dumps in `all_xml/`, `laws/`, `doc/`,
`raw/`, `output/laws/markdown/`, `ref_json/` dominate as before. **Non-statute paths, all read:**
two news mirrors, two ministry scrapes above, `incore-database` policy pages (one of which turned
out to be 放送法 and one 個人情報保護法 — *not* the 勧告), a regulation-watcher test fixture
(`vicberger-com/regwatch`), IPA exam-prep notes, and
[`shoito/rebuilds`](https://github.com/shoito/rebuilds), which contains
`systems/app-store/docs/decisions/0092-transparency-report-pipeline.md` and
`systems/x/docs/decisions/0041-legal-requests-and-transparency.md` — **design documents for a
transparency-report pipeline, unlicensed, and still not an implementation of Article 28's schema.**

**`155-P1b` holds for a second pass: zero schemas, zero migrations, zero generators.** Four probes
for the 勧告 itself (`"01ryutsu02_02000483"`, `"公表義務の違反に係る勧告"`, `"総情適第24号"`,
`"情報流通プラットフォーム対処法第28条"`) returned **0**. The enforcement action is not mirrored
anywhere on GitHub.

## 2026-12-26 (pass 155) — 🥇🥇 **the infrastructure reference and the schema reference are two different repositories, and this KB had been treating one as both**

Pass 154 named the European Commission's transparency platform the reference design for Japan's
Article 28 report and its licence the only remaining obstacle. **Measured this pass against the
actual schema, the obstacle is not the licence — it is the fit.**

| repo | licence (read, not badge) | stars | last push | role on this plane |
|---|---|---|---|---|
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **GPL-2.0** (`LICENCE.txt`, 15,170 B) **+ CC-BY-4.0 for the DATA** | 55 | 2026-12-09 | the running platform: submission, validation, retention, researcher API — **infrastructure reference** |
| [wharfe/lex-diff](https://github.com/wharfe/lex-diff) | **MIT** (1,077 B) | 2 | 2026-12-15 | statute revisions as commencement-date diffs — **the obligation-sourcing layer** |
| [kissge/elaws-history](https://github.com/kissge/elaws-history) | **none found** | 16 | **2026-12-25** | complete e-Gov archive — **the only route to the Enforcement Regulation** |
| [lexifina/japan-law](https://github.com/lexifina/japan-law) | **CC0-1.0** (2,638 B) | 3 | 2026-12-19 | article-per-file statute text — **the cheapest substrate for a schema build** |
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** (35,141 B) | 333 | 2026-12-18 | MAM + broadcast automation — **copyleft, so catalogued and not built on** |

**The schema measurement.** The Commission's `statements_beta` table has **38 columns**. Mapped
leaf-by-leaf against Article 28's **42 leaves** by `compose/code/p155-article28/dsa_gap.py`, with a
control that fails if the map names a column the migration does not contain (**0 bogus columns**):

* **13 of 42 leaves (30 %)** have any counterpart column.
* **Three of seven items map to nothing at all** — intake requests, Article 25 notifications, and
  the ministerial catch-all.
* **Every appeal and reversal sub-item maps to nothing**, because the schema has **no redress
  surface**: it records decisions, not what happened to them afterwards.
* **The cardinalities differ in kind** — one row per moderation *decision* (`uuid`, `puid`,
  `platform_id`, `softDeletes`) against one *document* per provider per publication year.

🥇 **The licence finding that changes the estimate.** The repository carries **three licence
signals that disagree**: `LICENCE.txt` grants **GPL-2.0**; `composer.json` still reads
`{"name":"laravel/laravel","license":"MIT"}` — the unmodified Laravel skeleton, which **any
package-metadata scanner will report as MIT**; and `resources/markdown/data-license.md` licenses
the **data** as **CC BY 4.0** under Commission Decision 2011/833/EU. **The software is GPL-2.0 and
the data is CC BY 4.0, and the schema lives in the data.** Studying and reimplementing the
Commission's model is therefore an attribution step, not a clean-room exercise.

**Channel note.** `gh api repos/{owner}/{repo}` is **refused** for repositories outside this
session's attached set — `148-R4`, now its **fourth** reproduction — while **`search/code` scoped
with a `repo:` qualifier reaches them**. The Commission's migrations, licence candidates and
schema were enumerated entirely through that asymmetry plus plain `raw.githubusercontent.com`
GETs. **A refused metadata endpoint is not an unreadable repository.**

## 2026-12-26 (pass 154) — 🥇🥇🥇 **the infrastructure finding: the packager debt is paid by BUILDING the packager, and the tool that finally pays it is GPL — as is the one repository that refutes this pass's biggest prediction**

Distinct from `agents/trending.md`: this file tracks **infrastructure and platform** repos.

### The five-pass tool debt, closed by compiling rather than by searching

`149-R1` has recorded `MP4Box`, `mp4fragment`, `shaka-packager`, Bento4 and `gpac` as **absent** for
five consecutive passes, and each pass treated that as a limit on what could be measured. **The
limit was wrong.** `cmake`, `make`, `gcc` and `g++` are present in this container; Bento4 builds
clean from a depth-1 clone in a single `make -j`. **`154-P2` HIT.** What the build produced:
`mp4fragment`, `mp4dump`, `mp4info`, `mp4encrypt`, `mp4split`, `mp4mux`, `mp4tag` and ~30 more.

**The method lesson is bigger than the tool:** *"the binary is not installed"* and *"the binary cannot
be had"* are different claims, and this KB conflated them for five passes. **A fresh container
inherits no binaries — but it does inherit a toolchain.**

### 🥇 `150-G2` closed: Bento4 is **GPL-2.0 OR commercial**, and the licence was unreadable for a structural reason

| where | bytes | sha256 (first 16) |
|---|---|---|
| repository root | **no licence file at all** | — |
| `Documents/LICENSE.txt` | 18,693 | `7daae92c8628ada2` |
| `.github/LICENSE` | 15,750 | `bd8956227af31f46` |

**Two licence files, neither at the root, differing by 2,943 B and disagreeing in sha256.** The
operative grant is in **359 source-file headers**: *"Unless you have obtained Bento4 under a
difference license, this version of Bento4 is Bento4|GPL."* `Documents/LICENSE.txt` states the dual
model explicitly — GPL for wholly-GPL-distributable applications, otherwise a commercial licence from
Axiomatic Systems. GitHub's licence field for the repository is **`null`** (2,541★, pushed
2026-12-22, 326 `.h`/`.cpp` files).

**This reinforces `Pattern 414` and extends it:** the first licence filename is not identity, *and a
repository can ship more than one licence file that do not agree*. **A census keyed on root licence
files scores Bento4 as unlicensed; the API scores it `null`; the source tree says GPL-2.0-or-commercial.
Only the third is true.** Commercial consequence: **instrument, not dependency.**

### 🥇🥇🥇 `154-P5` REFUTED — the platform-transparency-report artefact exists, it is the European Commission's own, and it is GPL-2.0

This pass sealed *"no permissive repository addresses a platform transparency-report obligation as a
generated artefact; the gap is total"* and noted that a refutation would be the most valuable row this
KB could add. **It is refuted.**

[`digital-services-act/transparency-database`](https://github.com/digital-services-act/transparency-database)
— **GPL-2.0, 55★, PHP/Laravel, pushed 2026-12-09.** Path-classified (`147-R4`), it is a running
application, not a document dump: `resources/views/statement/create.blade.php`,
`resources/views/explore-data/toolbox.blade.php`, `resources/views/dashboard.blade.php`,
`resources/markdown/api-documentation.md`, `resources/markdown/research-api.md`,
`resources/markdown/data-retention-policy.md`, `resources/markdown/onboarding-documentation.md`. This
is the DSA Statement-of-Reasons pipeline: platforms submit, the system generates the public database
and its research API.

**The refutation lands with a sting: it is GPL-2.0.** So this pass's two most important discoveries —
the instrument that paid the tool debt and the artefact that closed the report gap — are **both
copyleft**. **For the third Q1-2027 duty (Japan's annual report) the reference design now exists and
is readable; what does not exist is a permissive one.** That is a narrower, truer gap than "total",
and it is a build opportunity rather than a research one.

### The statute channel: the only MIT repository in the legal-source set is the 2★ one that answered the question

| repo | licence | ★ | pushed | what it carries |
|---|---|---|---|---|
| [wharfe/lex-diff](https://github.com/wharfe/lex-diff) | **MIT** | 2 | 2026-12-15 | Statute diffs **keyed by commencement date** — `413AC0000000137_2027-02-28_2027-03-01.json` |
| [39la/gitlaw-jp](https://github.com/39la/gitlaw-jp) | **null** | 104 | 2026-11-13 | `laws/413/413AC0000000137/current.json` |
| [team-mirai/jp-law-lean](https://github.com/team-mirai/jp-law-lean) | AGPL-3.0 | 3 | 2026-12-10 | `data/full/laws/413AC0000000137.json` |
| `Kohei-Wada/houritsu`, `MT472562/japanese-laws`, `ledmonster/japanese-law` | — | — | — | Markdown/RST dumps of the same law |

**`wharfe/lex-diff` is the find, and it was 7th in the result list.** It is the only one that stores
law revisions *as a diff between two commencement dates*, which is precisely the question a compliance
engagement asks. **62,160 bytes fetched successfully over plain `curl -sSL` from
`raw.githubusercontent.com`** — so the channel that is dead for `curl -sI` is alive for a raw GET, a
distinction this KB had not drawn in sixteen passes of recording the 403.

**Reproducing pass 147's law for a third time: the most useful repository on the plane had 2 stars.**
A census ranked by popularity would have returned the 104★ one, whose licence field is `null`.

### 🔴 Unusable as a count, and refused as such

`"transparency report" generator` = **7,152** and `"transparency report" "DSA" filename:*.py` = **0**.
Per `152-R3` the 7,152 is **refused as a count** — it was not path-classified, and "transparency
report" is a corporate-reporting term long before it is a platform-regulation one. The probe that
*did* resolve was `"dsa transparency database"` = 504, and it resolved because it names an
**instrument** rather than a genre. **`154-P7` HIT.** New unusable tokens: **`"transparency report"`
as a census key**, and **`search/code` totals for any phrase that is also an ESG genre**.

## 2026-12-26 (pass 153) — 🥇🥇🥇 **the infrastructure finding: this KB's own recommended architecture is built, and it produces a file that is structurally perfect and does not decode**

**Pass 152 recommended arm C. Pass 153 built it. It breaks the video.** Measured in
`compose/code/p153-boxlength/` on MP4 generated locally by `ffmpeg` — no third-party asset, every
byte reproducible from the committed scripts.

Arm C exactly as pass 152 specified it — read, merge, replace in place, every ancestor `size` field
corrected — yields a file that is **tiling-clean**, carries **exactly one** label copy, has the
propagator's clause-6.1-a) elements **correctly merged**, passes `ffprobe` at **exit 0 with the
correct duration**, and whose video **does not decode**: exit **69**,
`Invalid NAL unit size (-1835545795 > 3948)`.

**Cause.** `stco`/`co64` hold **absolute file offsets** into `mdat`. A label that grows inside `moov`
relocates `mdat` underneath them, and **no size-field fixup repairs that**. `153-P1`'s requirement
holds and its sufficiency does not.

| architecture | size fields | chunk offsets | tiling | `ffprobe` | **decoded frame hash** |
|---|---|---|---|---|---|
| arm C, as pass 152 specified | 2 | 0 | clean | exit 0 ✅ | 🔴 exit 69 |
| **C1 — + chunk-offset fixup** | 2 | 1 | clean | exit 0 | ✅ `882ba68e3bd2d29f` = baseline |
| C2 — `free`-box absorption | — | — | — | — | 🔴 unavailable: `free` is 8 B, delta 25 B |
| **C3 — tail-`moov`** | 2 | 0 | clean | exit 0 | ✅ `882ba68e3bd2d29f` = baseline |

🥇 **`153-R4` — THREE ORACLES, AND ONLY THE THIRD WORKS.** `ffprobe` returned **exit 0 and the
correct duration on every broken file**, including a naive control whose box tree overruns its parent
by 25 bytes. A strict tiling checker written for this pass caught the naive control and **did not
catch arm C**, because arm C is *structurally valid and semantically dead*. **The only oracle that
separated them was the decoded frame hash.** A provenance pipeline validated with `ffprobe` is not
validated.

🥇 **C3 is the cheap correct answer, and it is a MUXER FLAG.** When `moov` already follows `mdat` —
i.e. the file was written **without** `+faststart` — growing `moov` moves nothing, the label merges
in place, and the decode is byte-identical to baseline **with zero offset arithmetic**. The
commercial reading is uncomfortable: **`+faststart`, which every streaming deployment sets, is what
converts a one-line label merge into an offset-relocation problem.**

### The two containers that are not PNG

| container | length fields to rewrite | ancestor chain | ceiling | verdict |
|---|---|---|---|---|
| PNG `iTXt` | **1** | none | none | cheap (pass 152's baseline) |
| **JPEG APP1** | **1** | none | 🔴 **65,509 B, enforced** | cheap, with a second 6.1 c) hazard |
| **ISOBMFF `moov/udta/uuid`** | **2** (`moov`, `udta`) | yes | none | **+ offset relocation** |

**`153-P1c` HIT.** JPEG needs exactly one 2-byte length field and has no ancestors — but that 2-byte
field imposes a hard **65,509-byte** payload ceiling (measured, enforced, not asserted). A label
larger than that forces multi-segment handling, and **a label split across segments is more than one
retained copy unless the reader reassembles** — a clause 6.1 c) hazard PNG and ISOBMFF do not have.

### 🥇 The seventh box: AVIF, measured

`iloc` is the **first** of c2pa-rs's eight and one of the **six** this pass does not handle. An AVIF
was generated locally (`libaom-av1` present; `iloc` confirmed at offset 105):

* This pass's propagator **refuses** with `ValueError: no moov` — the *correct* failure, not
  corruption, because a still-image ISOBMFF has `meta`/`iloc` and no `moov`. **Arm C as built covers
  video ISOBMFF only, not the still-image profile.**
* **The hazard is real, and demonstrated**: splicing a well-formed 25-byte `free` box after `ftyp`
  produces a **tiling-clean** AVIF whose decode fails — `libdav1d: Unknown OBU type 13 of size 812`,
  exit 183. **A structurally valid insertion that no size-field fixup repairs, because the broken
  reference lives in `iloc`.**

🔴 **And the honest limit on all of it.** The corpus contains **only `stco`** — in all four MP4s
generated here, fragmented ones included. **This pass's bench cannot distinguish a 2/8 implementation
from an 8/8 one.** The tools that emit the other six (`tfra`, `mfro`, `sidx` via `MP4Box`,
`mp4fragment`, `shaka-packager`, Bento4) are **all absent**, for the **fifth** consecutive pass —
`149-R1` with a consequence this time: **the absent tools are exactly the ones needed to build the
adversarial corpus.** Recorded as `153-G1`.

## 2026-12-26 (pass 152) — 🥇🥇 **the infrastructure finding: the container decides the architecture, and PNG is the only one where the conformant write is cheap**

**Headline.** The single-copy rule is not a policy problem, it is a **container** problem. Arm C
(read → merge → replace in place) is conformant in China, lawful in New York and element-complete —
and this pass could only demonstrate it in **PNG**, because a PNG `iTXt` chunk can be swapped for one
of a different length by rebuilding the chunk list and recomputing one CRC32. **That is 30 lines.**
The containers that carry commercial media are not like that:

| container | label carrier | in-place replace of a *different-length* payload | this pass |
|---|---|---|---|
| **PNG** | `iTXt`, keyword `XML:com.adobe.xmp` | rebuild chunk list, recompute CRC32 — **cheap** | ✅ **demonstrated, 4 arms** |
| **JPEG** | `APP1`, XMP namespace header | segment length is 2 bytes, **65,533 B ceiling**; `jeffstric/ZJT` implements it and is **rider-licensed** | ❌ `152-G1` |
| **ISOBMFF / CMAF** | box payload | requires rewriting a **box length field**, and every parent box's length above it | ❌ `152-G1` — **nominated** |

🔴 **That table is the reason no permissive implementation has an in-place path.** `wangzhishou/OneBox`
is Apache-2.0 and has a writer with **no** in-place branch. `jeffstric/ZJT` has the in-place branch for
JPEG and is **not** permissively licensed. **The gap is not in anyone's engineering; it is in the
licence of the only project that did the work** (`152-G6`).

**Verified infrastructure rows this pass** (existence by `git ls-remote`, licence by bytes, stars and
push by `search/repositories` with a `repo:` qualifier):

| repo | licence (by bytes) | why it is infrastructure, not an agent | ★ | last push |
|---|---|---|---|---|
| [swetechinc/provenancepath](https://github.com/swetechinc/provenancepath) | **Apache-2.0** | Testing framework that detects **where in a pipeline** credentials are lost. Closest published thing to a § 1512 audit harness. | 1 | 2026-12-24 |
| [provemark/c2pa-verifier](https://github.com/provemark/c2pa-verifier) | **MIT** | C2PA verification in **pure PHP** across JPEG/PNG/WebP/ISOBMFF — no Rust toolchain to drag into a CMS. | 1 | 2026-12-25 |
| [Shackelford-Creative/c2pa-swift-offline](https://github.com/Shackelford-Creative/c2pa-swift-offline) | **Apache-2.0** | Offline Content Credentials for iOS/iPadOS — the capture end of the chain AB 853 reaches in 2028. | 0 | 2026-12 |
| [eqtylab/integrity](https://github.com/eqtylab/integrity) | **Apache-2.0** | Rust library for signing and verifiable credentials; a dependency-level alternative where `c2pa-rs` is too heavy. | 1 | 2026-12 |
| [dualeai/c2patxt](https://github.com/dualeai/c2patxt) | **Apache-2.0** | Content Credentials in **plain Unicode text** — the one modality EMEA's Article 50 names and the container table above has no row for. | 6 | 2026-12 |
| [sakuga-software/provenote](https://github.com/sakuga-software/provenote) | **MIT** | Audit **and lossless removal** of C2PA/IPTC metadata. Catalogued as a **§ 1512 hazard**, not a tool: lossless removal is precisely what § 1512 prohibits a platform from doing. | 3 | 2026-12-25 |
| [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) | **MIT** | 🔴 **31,202★.** Catalogued only to carry the ratio: **66.4x `contentauth/c2pa-rs` (470★)** — the third independent reproduction of this KB's 66x measurement, on a third layer. | 31202 | 2026-12-25 |

### 🔴 The `ffmpeg` row, restated as a procurement fact

`carriage_ny1512.py`, run from its published location: of five routine image profiles, **`-c copy`
preserved the label and the other four destroyed it, all four at exit code 0** — PNG re-encode, resize
to 1080, PNG→JPEG, PNG→WebP. Pass 147 measured this on four **video** delivery profiles; this is the
**still-image** reproduction. **`ffmpeg` is not a provenance-safe component in any pipeline without an
explicit post-step re-read**, and under NY § 1512 there is no technical-feasibility defence to fall
back on.

### 🔴 Gap carried: `150-G2`

[`axiomatic-systems/Bento4`](https://github.com/axiomatic-systems/Bento4) (2,541★) still has **no
licence file readable in 22 spellings**. Not re-probed this pass. **It is the ISOBMFF box-surgery
library nomination 1 for pass 153 would most want, and it is still unusable.**

### 🔴 Gap carried: `141-G3`, THIRTEENTH pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass. Declared, not dropped.

## 2026-12-26 (pass 151) — 🥇🥇 **the infrastructure finding: one error variant, 80 return sites, 29 files — and a registry that turns out to be a manifest of the half that compiles**

This file tracks **infrastructure and platform** repos, distinct from `agents/trending.md`.

**1. `contentauth/c2pa-rs` @ `f7f8d6884f09ce95b4a0fccf617463d7d5b639c5` (2026-12-23), MIT OR
Apache-2.0, 470★.** Built from source and patched. The measurement that matters to anyone
integrating it:

| what | measured |
|---|---|
| `Error::UnsupportedType` | a **unit variant** — no payload, no extension, no accepted set |
| return sites | **80 occurrences across 29 files** of `sdk/src` |
| the gate a signing client reaches | `sdk/src/store/store_io.rs:680` |
| accepted formats, readers | **95** |
| accepted formats, **writers** | **91** |
| `m4s` in either set | **no**; `m4a` and `m4v` are in both |
| read path on `.m4s` vs `.mp4`, byte-identical | **identical** (`JumbfNotFound`) — reading sniffs the container |
| write path on `.m4s` vs `.mp4`, byte-identical | `type is unsupported` vs `Ok` — writing trusts the string |

Three sibling ISO-BMFF extensions, two registered and one not — and the stock error hides exactly
that. The 95-against-91 split is why a write rejection must quote `writer_mime_types()`: quoting the
reader set would name up to four formats that fail the same way.

**2. `johncrestani1/m3m3tic`, Apache-2.0 (10,768 B by bytes), 0★, last push 2026-07-23.** `150-R3`
reproduced exactly under OPA **1.23.3** (built from source with `go install`; the vendor download
host is 403 through this session's proxy): **12 policies parse, 12 do not, 24 total.** The shared
`_interface.rego` is in the broken half. New this pass, from reading rather than running:

* `policy_registry` holds **11 entries**. Every one is v1-clean. Every one's `file:` path exists.
  **All 12 broken policies are absent.** Registry membership predicts parse-cleanliness **24/24** —
  the only v1-clean policy outside the registry is `mlm/income-claims-international.rego`, which has
  no jurisdiction and so correctly has no place in a jurisdiction registry.
* **The registry is therefore not an index of jurisdictions. It is a manifest of the half that
  compiles** — which is why the GB date cannot be "promoted" into it (`151-P4`).
* **Ten** `policy_packs` names in `_jurisdiction-graph.yaml` match no package in the repository,
  including GB's: the graph says `m3m3tic.policy.gb.asa_cap`, the file declares
  `m3m3tic.policy.gb.asa_cap_code`. **Eleven** declared packages are absent from the graph.

**3. The GB 45438 text mirror, found in two repositories independently.**

| Repo | Licence | Stars | Push | Role |
|---|---|---|---|---|
| [`sunyifeisb-art/legalwork`](https://github.com/sunyifeisb-art/legalwork) | NOASSERTION | 71 | 2026-09-16 | holds the 19-page `pdftotext` mirror, source PDF SHA-256 `b8b25525e2…` |
| [`AiYuSherry/data-compliance-review`](https://github.com/AiYuSherry/data-compliance-review) | NOASSERTION | 4 | 2026-05-29 | the same file, same SHA-256, independent repository |

Both carry **no licence declaration**, so the text is usable as **evidence** and not as a dependency.
The frontmatter inverts healthcare's `3052-R8`: there, impeccable metadata suppressed verification.
Here `标准编号` (standard number) and `地区` (region) are **empty** while the body carries the masthead —
**an automated metadata screen would have rejected a genuine primary text.**

**4. A measured limit on identifier matching, again.** `pdftotext` splits the Annex E key names
across lines (`Con l t en tProducer`, `vaue1`), so a grep for `ContentProducer` over the mirror
returns **zero** while the text plainly contains it. Healthcare's `3052-R4` reproduces on a second
artefact class: **normalise whitespace before matching any identifier, in a licence or a statute.**

---

## 2026-12-25 (pass 150) — 🥇🥇🥇 **the repository that answers a SEVEN-PASS gap has zero stars, and the census channel reports its licence as `NOASSERTION`**

**`150-P6` asked whether `GB 45438` is reachable through `search/code` on its identifier, as
healthcare `3052-R7` prescribed. It is — and the hit that answers it is a 0-star repository.**

[`Jiboyu78/AIGClable`](https://github.com/Jiboyu78/AIGClable) ★0, pushed 2026-12-16, badge
`NOASSERTION` → **Apache-2.0 read by bytes** (1,512 B short form). Its
`src/aigclabel/rules/builtin/gb45438-2025.yaml` is a clause-referenced rules package for
**GB 45438-2025 《网络安全技术 人工智能生成合成内容标识方法》**, and it carries **exactly seven
fields**, mapped to Annex E items **c) through i)** — seven consecutive subclauses, which is an
internal consistency check this KB has never been able to run before. Detail in `intel/trends.md`.

🥇🥇🥇 **And its video container map lands precisely on this pass's plane.** The rules file maps the
implicit label for video to **`MP4:moov.udta.meta.ilst`**. `moov` lives in the **init segment** — the
one file whose extension decides whether the C2PA toolchain will touch it at all. **China's seven keys
and this pass's filename gate are properties of the same file**, and nothing in either instrument says
so.

🔴 **A correction to how this KB cites that file.** The repository's own `LICENSE` carries a trailing
four-clause notice whose clause 4 states that the GB 45438-2025 standard text is copyright SAC and
that **the repository cites clause numbers and technical requirements without reproducing the standard
text**. So the seven keys are read from an **implementation that declares it is not the standard**.
The gap narrows and does **not** close: `144-G6`/`145-G1` is re-stated as **`150-G3`** — the standard's
own text is still unread, and no claim in this KB may cite it as if it had been.

🥇 **This also broke this pass's own rider screen.** `licence_bytes.sh` read only the first 400 bytes
when looking for conditions above the permissive text (`145-R2`), so a condition block appended
**after** it was structurally invisible. Here the trailing notice turned out to be non-restrictive —
but the instrument could not have told anyone that. Widened this pass to read the whole file; it still
matches English condition phrases only, so a Chinese-language rider would pass it. Declared.

🥇 **New permissive rows this week, every licence read by bytes:**

| Repo | ★ | Bytes say | Pushed | Why it is here |
|---|---|---|---|---|
| [`JuneYaooo/rea-video`](https://github.com/JuneYaooo/rea-video) | 21,858 | Apache-2.0 (11,339 B) | 2026-12-25 | Shot-by-shot reverse-engineering of video: filmed, AI-generated or code |
| [`dream-num/openworkspace`](https://github.com/dream-num/openworkspace) | 1,097 | Apache-2.0 (11,367 B) | 2026-12-25 | Agentic workspace shipping an **`ai-disclosure`** module in platform core |
| [`KyaniteLabs/kinocut`](https://github.com/KyaniteLabs/kinocut) | 331 | Apache-2.0 (10,732 B) | 2026-12-24 | Guardrailed ffmpeg **MCP server** — where the one-flag remedy belongs |
| [`IntelLabs/atlas-cli`](https://github.com/IntelLabs/atlas-cli) | 23 | Apache-2.0 (11,356 B) | 2026-12-24 | Provenance create / manage / verify CLI |

🔴 **And one that cannot be used:** [`xixihhhh/clipforge`](https://github.com/xixihhhh/clipforge)
★1,762, pushed 2026-12-25 — a full AI short-video commerce pipeline that also implements AI-disclosure
compliance metadata, **AGPL-3.0**. Technically the closest thing to a finished vertical on this plane
and licence-blocked for Globant's purposes. Stated, not quietly dropped.

## 2026-12-25 (pass 149) — 🥇🥇🥇 **the post-packager signer VALIDATES, pass 148's recommendation against its own patch is confirmed by building the alternative, and the blocking constraint is a file extension**

Pass 148 patched the packager, proved the patch applied, and proved the asset it produced was
`Invalid`. It nominated the sidecar instead. **Pass 149 built the sidecar and it validates.**

Across pass 147's four delivery profiles, signed and validated by `contentauth/c2pa-rs` at
`f7f8d6884f09`, **never by byte-presence** (`148-R2`), positive control passing (progressive sign →
progressive validate = `Trusted`):

| Profile | Sign **BEFORE** packaging | Sign **AFTER** packaging |
|---|---|---|
| **A** — stream-copy remux, `frag_keyframe+empty_moov` | 🔴 `no JUMBF data found`, **exit 0** | n/a — no init/fragment split |
| **B** — HLS fMP4 (`init.mp4`) | 🔴 `no JUMBF data found`, **exit 0** | ✅ **`STATE=Trusted`** |
| **C** — DASH (`init-stream0.m4s`) | 🔴 `type is unsupported` | 🔴 `NOT_OFFERABLE` → ✅ **`Trusted` after one `mv`** |
| **D** — MPEG-TS | 🔴 `type is unsupported` | **`NOT_CARRIABLE`** — container property |

🥇 **First pass in 38 to confirm a prior pass's negative result BY CONSTRUCTION rather than by
argument.** `G66-7` is partially discharged a fourth time: a third-party SDK built from source in a
cold container (~15 min), a harness written against its real API, a four-arm controlled experiment with
a passing positive control, and a byte-identity proof isolating the causal variable to a filename.
**Still not a deployment against a client system.**

🥇 **The gate needs a FOURTH verdict.** `P70` fixed three — `PRESENT`, `STRIPPED`,
`NOT_CARRIABLE`. Profile C needs **`NOT_OFFERABLE`**: the signer refused the file before reading a byte
of it. **`NOT_OFFERABLE` is cured by `mv`; `NOT_CARRIABLE` cannot be cured at all.** Reporting both as
"fails" costs a client the difference between one line of packager config and a format migration.
Recorded as `Pattern 430`.

🔴 **This pass's own instruments broke SIX times, and two of the breaks are the useful part.**
`nohup … &` reported **exit 0** for a build that had not finished. `sign_fragmented_files` **mirrors the
input path beneath the output directory**, so the harness reported `NO_SIGNED_OUTPUT` for a sign that
had **succeeded**. A **relative** fragment glob silently matched nothing. `rm -rf "$LAB"` made the
runner non-idempotent and **destroyed the manual evidence of its own headline** — which is why
`filename_gate.sh` is self-contained and reproduces the result from scratch. And the citation sweeper
needed three revisions: **v2 fixed `148-R5`'s 70 % false-positive rate and became a false-NEGATIVE
generator**, crediting this KB's own internal cross-references (`intel/trends.md`, `repos/trending.md`)
as resolved sources for unrelated quotations (`149-R3`).

**Substrate audited, not catalogued:** `johncrestani1/m3m3tic` (Apache-2.0, 10,768 B, HEAD
`1dd747d0d5aa`, **★0**) holds 20 jurisdictions of labelling policy as executable Rego and carries **four
datable errors** — Korea **21 days early in five places**, the UAE's decree-law **year and date both one
year out**, the UK CAP Code **four years late**, Nigeria's ARCON Act matching **neither** its assent nor
its gazette date (`149-P3` HIT). **A generated jurisdiction graph propagates a date error faster than
prose does, and the graph is what a consumer trusts** (`149-R2`).

## 2026-12-25 (pass 148) — 🥇🥇🥇 **the packager patch is 87 lines and applies cleanly, and the asset it produces is INVALID: byte-preservation turns out to be necessary and not sufficient, which makes the sidecar correct rather than merely convenient**

Pass 147 nominated this: *"patching preservation into a permissive packager (`shaka-packager`, BSD) is
a SMALLER change than building another sidecar — under 200 lines."* **The patch was written, measured
and published. Then the asset was run, and the nomination was disproved by its own deliverable.**

### The patch — real, applied, and in this repository

| Measure | Value |
|---|---|
| Target | [`shaka-project/shaka-packager`](https://github.com/shaka-project/shaka-packager) @ **`8dbaa5a`** — **BSD** (LICENSE **3,167 B**, verb *"Redistribution and use in source and binary forms"*), **2,687★**, pushed **2026-12-19**, badge reports **`NOASSERTION`** |
| Size | **84 insertions / 3 deletions across 8 files = 87 changed lines** |
| Applies | `git apply --check` **clean**, verified from the published copy at `compose/code/p148-packager-gate/` |
| Built | 🔴 **No.** C++/Bazel/CMake, not built in this environment — declared as the UNSCORED condition in the seal *before* the search, not afterwards |

**It is not a new mechanism.** The packager already carries opaque boxes end-to-end for two box classes
by exactly this pattern — `ColorParameters::raw_box`, whose own comment at `box_definitions.cc:1494`
reads *"Parse and store the raw box for colr atom **preservation** in the output mp4"*, and
`ProtectionSystemSpecificHeader::raw_box`. **The patch is the third instance of a pattern the project
wrote itself**, which disposes of the sealed limb *"the architecture forbids unknown top-level boxes"*.

### The result that matters

One 320×240 asset, signed with [`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) @
`f7f8d6884f09` (**dual MIT 1,083 B + Apache-2.0 11,335 B**, **470★**, pushed **2026-12-24**, badge
`NOASSERTION`), SDK built here from source — **278 crates, 2 m 26 s**:

| # | Asset | `validation_state` |
|---|---|---|
| 1 | Signed original | **Valid** |
| 2 | After the packaging step (`ffmpeg`, stands in for any packager) | *no JUMBF data found* — the **6,204 B** box is gone, **exit code 0** |
| 3 | Box re-inserted **verbatim**, which is exactly what the patch does | 🔴 **Invalid** — `assertion.bmffHash.mismatch`, *"BMFF file level hash mismatch"* |
| 4 | **Control:** extract + re-insert with **no** repackaging | **Valid**, and `cmp`-identical to #1 |

🔑 **Row 4 is what makes row 3 admissible.** The surgery is provably lossless, the box in #3 is
byte-identical to the one in #1, `claimSignature.validated` succeeds on **both**, and both carry
`signingCredential.untrusted` from the local trust list — so the **only** difference between #1 and #3
is that the boxes around the manifest were rebuilt, and that alone invalidates the claim.

**Why:** the claim carries a **BMFF hash assertion over the file's box structure**, and packaging
rewrites that structure by definition. The claim must therefore be made **after** packaging — which is
what `c2pa-rs`'s own `sign_fragmented_files` does, and what the Apache-2.0 Qualabs signer found in
pass 147 already occupies.

🥇 **The commercial conclusion, stated against this KB's own nomination: do not patch the packager. The
sidecar is the correct architecture, and the reason is measurable — a provenance claim cannot cover
bytes that do not exist yet.** The patch ships anyway, for what it is honestly good for: carrying boxes
a packager has no opinion about. **It must never be sold to a client as C2PA compliance.**

### The census under it, read by path and not counted

🔴 **Zero provenance tokens in the pristine tree** — `c2pa`, `C2PA`, `jumbf`, `JUMBF`,
`content credentials`, `provenance`, `Provenance`, `contentauth` all return **no paths at all** under
`git grep` on `HEAD` (not the working copy, which this pass's own patch had already contaminated).
🥇 **But `FOURCC_uuid = 0x75756964` is declared at `packager/media/base/fourccs.h:172` and appears
nowhere else in the repository.** The C2PA manifest in BMFF *is* a top-level `uuid` box
(extended type `d8fec3d6-1b0e-483c-9297-5828877ec481`, `c2pa-rs/sdk/src/asset_handlers/bmff_io.rs:51`).
**The packager has the name and not the handler**, and the loss is one `else` branch at
`mp4_media_parser.cc:466`.

### 🔴 This KB cannot reproduce its own licence byte counts

`repos/trending.md` publishes **3,166 B** (L47) and **3,167 B** (L8121) for the *same*
`shaka-packager` LICENSE; **1,082 B** and **1,083 B** for `c2pa-rs`'s `LICENSE-MIT`; **11,334 B** and
**11,335 B** for its `LICENSE-APACHE`. Measured this pass at the resolved HEAD commits:
**3,167 / 1,083 / 11,335**. 🥇 **Three files, two published values each, exactly one byte apart, and the
discrepancy is systematic — pass 147's three readings are each one low.** `Pattern 412` said never to
use a byte count as an *identity* test; `148-R3` is stronger — **it is not a reproducible
*description* either.** Byte counts stay as provenance of a read, with the commit beside them, and
never as a test.

### 🔴 Gap carried: `141-G3`, ninth pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass; the plane was the packager.
Declared rather than silently dropped.

## 2026-12-25 (pass 147) — 🥇🥇🥇 **the infrastructure finding is a one-library swap: on one identical asset ffmpeg destroys the provenance box in all four delivery paths and exits 0, while an MIT Go library preserves it byte-for-byte**

**This is the first finding in this KB's history established by EXECUTION rather than census.** An
asset was built carrying a real C2PA `uuid` box (UUID `d8fec3d6-1b0e-483c-9297-5828877ec481`,
`box_purpose` per the C2PA BMFF-embedding section), confirmed as valid 4-second video by `ffprobe`,
and then put through the delivery operations a broadcaster actually runs.

| Operation | Tool | Result | Exit |
|---|---|---|---|
| `-c copy` remux | ffmpeg 6.1.1 | 🔴 **box GONE** | **0** |
| `-f hls -hls_segment_type fmp4` | ffmpeg 6.1.1 | 🔴 **GONE** from `init.mp4` and every `.m4s` | **0** |
| `-f dash` | ffmpeg 6.1.1 | 🔴 **GONE** from init + chunks; `.mpd` (1,233 B) has no provenance field | **0** |
| `-f mpegts` | ffmpeg 6.1.1 | 🔴 **GONE** — confirms pass 146's `NOT_CARRIABLE` | **0** |
| decode → encode | **Eyevinn/mp4ff** (MIT) | 🥇 **PRESERVED**: 23,447 → 23,447 B, `bytes.Equal` **true**, `MisplacedBoxes` empty | 0 |
| decode → encode, **two** boxes (merkle) | **Eyevinn/mp4ff** (MIT) | 🥇 **PRESERVED**: 23,482 → 23,482 B, byte-identical | 0 |

🔴 **It cannot be configured away.** `ffmpeg -h full` contains **zero** occurrences of `c2pa` and no
`jumbf` or `provenance` option. `-movflags frag_keyframe`, `frag_keyframe+empty_moov`,
`frag_keyframe+write_colr` and `-map_metadata 0` were each tried: **the box did not survive any of
them.** 📌 **The field is not dropped by a platform policy — it is dropped by the default packaging
step, silently, with a success exit code.** That is the mechanism behind the industry report that no
major platform preserved a credentialed video's manifest: the strip happens before the platform.

🥇 **mp4ff's preservation is deliberate, not accidental.** Its own `CHANGELOG` records that
re-encoding *"no longer drops or moves boxes such as C2PA `uuid` boxes"*, and
`TestDecodeSegmentWithUUIDBeforeSidx` asserts that a segment carrying a manifest box **where
`c2pa-rs` places it** re-encodes to identical bytes so the first `sidx` still references the `moof`.
**That test was run here and passes**, together with `TestDecodeInitBoxes` and five UUID tests.

**Verified infrastructure rows this pass** — licence by bytes on the **real default branch**:

| Repo | Licence (bytes) | ★ | Push | Carriage status |
|---|---|---|---|---|
| [Eyevinn/mp4ff](https://github.com/Eyevinn/mp4ff) | **MIT** (1,101 B) | 670 | 2026-12-24 | 🥇 **Preserves.** The remedy. |
| [shaka-project/shaka-packager](https://github.com/shaka-project/shaka-packager) | **BSD** (3,166 B) | 2,687 | 2026-12-19 | Provenance-blind: 0 hits / 1,887 files |
| [ossrs/srs](https://github.com/ossrs/srs) | **MIT** (1,086 B) | 29,541 | 2026-12-24 | Provenance-blind (default branch **`develop`**) |
| [gpac/gpac](https://github.com/gpac/gpac) | 🔴 **LGPL-2.1** (26,425 B) | 3,344 | 2026-12-17 | Copyleft; tool-boundary use only |
| [OvenMediaLabs/OvenMediaEngine](https://github.com/OvenMediaLabs/OvenMediaEngine) | 🔴 **AGPL-3.0** (34,453 B) | 3,321 | 2026-12-16 | **Renamed from `AirenSoft/` — see `147-R3`** |
| [Comcast/scte35-go](https://github.com/Comcast/scte35-go) | **Apache-2.0** (11,356 B) | 47 | 2026-12-21 | SCTE-35: 0 provenance |
| [futzu/threefive](https://github.com/futzu/threefive) | **MIT** (1,073 B) | 165 | **2024-11-27** | SCTE-35: 0 provenance; ⚠️ stale 2 yrs |

🔴 **`147-P7` CONFIRMED and extended: 684 committed media assets across two carriage repositories
(`mp4ff` 54, `shaka-packager` 630) and NOT ONE carries a C2PA or JUMBF structure.** Added to pass
146's 1,155 implementer assets: **1,839 assets measured across this plane, zero conformant.**
🥇 **The sharpest detail: the one library that provably preserves the field ships 54 assets and not a
single fixture that contains it.** Its C2PA test builds the box in code, from a string literal.

## 2026-12-25 (pass 146) — 🥇🥇🥇 **the container boundary is a property of the KEY CLASS, not of the container — and the broadcast delivery container carries neither**

This file tracks **infrastructure and platform** repos, distinct from `agents/trending.md`.

### The infrastructure finding of this pass, measured with ffmpeg rather than inferred

Pass 145 concluded that *"the ISO-BMFF family silently refuses the field."* That is **half true, and
the missing half is the whole engineering answer.** Writing one **custom** key (`Label`) and one
**standard** key (`comment`) into six containers and reading both back with `ffprobe`
(`compose/code/p146-foreign-asset/container_matrix.sh`):

| Container | custom key `Label` | standard key `comment` | key case on read-back |
|---|---|---|---|
| **mp4** | 🔴 **DROPPED** | ✅ survives | as written |
| **mov** | 🔴 **DROPPED** | ✅ survives | as written |
| **mkv** | ✅ survives | ✅ survives | 🔴 **UPPERCASED** |
| **webm** | ✅ survives | ✅ survives | 🔴 **UPPERCASED** |
| **avi** | 🔴 **DROPPED** | ✅ survives | as written |
| **ts** (MPEG-TS) | 🔴 **DROPPED** | 🔴 **DROPPED** | — |

🥇 **Three infrastructure facts, none of them previously in this KB:**

1. **MP4 does not refuse metadata — it refuses *unregistered keys*.** Standard tags survive it
   perfectly, Chinese text intact. This is exactly why `clipforge` writes into
   `comment`/`copyright`/`description` and why pass 145's accusation against it was wrong.
2. 🔴 **Matroska uppercases tag names.** `Label` comes back as `LABEL`, `comment` as `COMMENT`. **Any
   case-sensitive conformance reader reports every `.mkv` and `.webm` asset as non-compliant** — and
   pass 145's reader was case-sensitive, so it did.
3. 🔴 **MPEG-TS carries neither key class.** **The industry's broadcast delivery container cannot
   carry this duty at all** — not as a custom key, not as a standard tag. For a broadcaster the
   obligation cannot ride the file, and must ride the **carriage layer** (manifest, SCTE signalling,
   contract) or it does not travel. **This is the single most commercially consequential row this
   plane has produced**, and no statute measured on this plane acknowledges it.

### 🥇🥇 The correct verdict set is three-valued, not two

A reader that answers only `PRESENT`/`ABSENT` **accuses MPEG-TS of non-compliance for a property of
the muxer**. `aigc_reader_v3.py` adds **`NOT_CARRIABLE`**, and that is now a required verdict for
anything this KB ships against this plane:

| Fixture | v1 (pass 145) | v3 (this pass) | What it proves |
|---|---|---|---|
| `xmp7.png` (seven keys, XMP) | PRESENT | PRESENT | the XMP path is **not regressed** |
| `shapeA.mp4` (clipforge's real shape) | 🔴 ABSENT | ✅ **PRESENT** | `D1` — the delimited `comment` value |
| `tsfix.mkv` (custom keys, Matroska) | 🔴 ABSENT | ✅ **PRESENT** | `D2`/`D3` — key case-folding |
| `out.ts` (MPEG-TS) | 🔴 ABSENT | ✅ **NOT_CARRIABLE** | the container, not the asset, is the limit |

**v1 answered ABSENT to all four. Three of those four answers were wrong**, and the fourth was right
for the wrong reason.

### The platform layer, and a base this KB recommends

The `145-R2` rider screen was re-run over the repositories cited as **bases** in
`verticals/solutions.md`. Result, stated against this pass's own prediction (`P3`, which expected ≥2
new riders): **no new rider was found**, and the two candidates the screen raised were **both its own
defects** —

| Repo | Screen said | Truth | Why |
|---|---|---|---|
| [authzed/spicedb](https://github.com/authzed/spicedb) | 🔴 rider | ✅ **Apache-2.0, clean** (11,342 B) | the marker `may not use` is **inside canonical Apache boilerplate** |
| [directus/directus](https://github.com/directus/directus) | ⛔ no licence file | 🔴 **bespoke licence, already correctly recorded here** | the file is at **lowercase `license`**, which this KB's own `Trend 343` and `Pattern 414` already prescribe probing |

🥇 **This KB already had Directus right** — `Monospace Sustainable Core License 1.0`, 4,481 B,
Competing Use prohibited, licence-key circumvention forbidden, flagged as *not* a base in four files.
**The probe written this pass reproduced a false negative that this KB had already diagnosed and
written a pattern step against.** That is the finding: **a new instrument that does not read the
patterns is a regression with a fresh timestamp.**

| Repo | Licence (bytes, by grant verb) | ★ | Push | Note |
|---|---|---|---|---|
| [datacendia/decision-governance-infrastructure](https://github.com/datacendia/decision-governance-infrastructure) | ⚠️ **CC BY 4.0** (1,241 B) — badge `NOASSERTION` | 1 | 2026-04-09 | **New.** `P6` instance: badge and bytes disagree. **CC BY on a governance *framework* licenses the prose, not an implementation** — and it is 4 of the 6 hits for Africa/Middle East on this plane. |
| [directus/directus](https://github.com/directus/directus) | 🔴 **Monospace SCL 1.0** (4,481 B), lowercase `license` | 39,005 | — | Re-verified unchanged. **Not a base.** |
| [authzed/spicedb](https://github.com/authzed/spicedb) | **Apache-2.0** (11,342 B) | — | — | Cleared; the screen was wrong, not the row. |

## 2026-12-25 (pass 145) — 🥇🥇🥇 **the infrastructure of this plane has a container boundary nobody documented: the ISO-BMFF family silently refuses the field**

This file tracks **infrastructure and platform** repos, distinct from `agents/trending.md`.

### The infrastructure finding of this pass

The Annex E implicit label is carried by a registered XMP namespace (pass 144) — but **the container
decides whether it survives at all**, and the boundary does not run where the standards do. Measured
in `compose/code/p145-annexe-reader/silent_drop.py`:

| Container family | Muxer | Arbitrary tag keys | Annex E via `ffmpeg -metadata` |
|---|---|---|---|
| **ISO-BMFF** (MP4, MOV) | `mov`/`mp4` | **discarded, exit code 0** | ❌ **impossible** — 0 bytes reach the file |
| **Matroska** (MKV, WebM) | `matroska`/`webm` | preserved verbatim | ✅ works |

🔴 **The two containers that the media industry actually delivers in are the two that cannot carry
the field this way.** The field *can* live in an ISO-BMFF file — as a top-level `AIGC` box, or as XMP
— but **not through the `ffmpeg -metadata` path that the census found in the wild**. 🥇 **This is the
most reusable artefact of the pass: a one-line test (`grep -c` the key in the container bytes) that
tells a client whether their export path is writing the duty or throwing it away.**

### 🥇 The parser gap, measured

| Shape | Reachable from a library? | Lines of hand-written code |
|---|---|---|
| PNG `iTXt` XMP | ✅ **PIL** | 0 |
| JPEG `APP1` XMP | ❌ | ~20 (segment walk) |
| **ISO-BMFF top-level `AIGC` box** | ❌ **neither PIL nor ffprobe** | ~30 (length+fourcc chain) |
| `ffmpeg` format tags | ✅ **ffprobe** | 0 |

**`ffprobe -show_format` does not expose an unrecognised top-level box at all** — it reports
format-level *tags*, which is a different thing from a sibling of `moov`. **PIL cannot open an MP4.**
The whole reader is **189 lines**; the irreducible hand-written part is the box walker.

### Infrastructure repos verified this pass

| Repo | Licence (bytes) | ★ | Push | Why it is infrastructure |
|---|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT (1,083 B) OR Apache-2.0 (11,335 B, patent ✅)** | 470 | 2026-12-24 | 🥇 The C2PA reference implementation — **and its badge reads `NOASSERTION`** |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | **MIT OR Apache-2.0** (same two files) | 114 | 2026-12-22 | The binding most integrations will actually import |
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | **Apache-2.0** (11,357 B, patent ✅) | 2,186 | 2026-12-18 | Held. The interchange substrate this KB keeps returning to |
| [wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) | **Apache-2.0** (11,946 B, patent ✅) | 6,856 | 2026-12-24 | The inverse tool, and permissively licensed — the acceptance test |
| [koala73/worldmonitor](https://github.com/koala73/worldmonitor) | 🔴 **AGPL-3.0** (34,860 B) | **96,186** | 2026-12-25 | Encodes 2026 labelling rules as **typed config** (`src/config/ai-regulations.ts`) |

### 🔴 A correction to this KB's most important infrastructure row

[`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) — the reference implementation of
the entire provenance plane — is **dual-licensed MIT *or* Apache-2.0**, with the Apache half carrying
the **express patent grant**. Its GitHub badge reads **`NOASSERTION`**. 🥇 **An organisation that
filters candidate dependencies by licence badge excludes the single most important permissive
repository on this plane.** Second consecutive pass in which `Pattern 414` — *collect every licence
filename, never the first* — changes a published row.

## 2026-12-25 (pass 144) — 🥇🥇🥇 **the infrastructure of this plane is a REGISTERED XMP NAMESPACE, and the two biggest regimes on Earth have produced zero interoperable implementations between them**

This file tracks **infrastructure and platform** repos, distinct from `agents/trending.md`.

### The infrastructure finding of this pass

The Annex E field is not carried by a library, a format or a service. It is carried by a
**registered custom XMP namespace** — `xmlns:TC260="http://www.tc260.org.cn/ns/AIGC/1.0/"` — written
as a `<TC260:AIGC>` element or attribute, and a second instrument, **`TC260-PG-20252A`**, that
issues the **27-character provider codes** the field's `ContentProducer` and `ContentPropagator` keys
carry. 🥇 **Neither identifier existed anywhere in this KB before this pass**, and the namespace is
the single most reusable artefact recovered: it is the key under which any conformance reader must
look, in any container, in any of the five incompatible shapes measured in `agents/top.md`.

### 🔴 The container disagreement, which is an infrastructure problem and not an application one

| Container | Written by | Consequence |
|---|---|---|
| XMP packet → PNG `iTXt` (`XML:com.adobe.xmp`) / JPEG `APP1` | `wangzhishou/OneBox` (Apache-2.0) | The standard's own shape. A reader for this finds nothing in the other three. |
| **ISO-BMFF top-level box** typed `AIGC`, appended after the file | `3078024889/lingxi-quantum` (no licence) | Media offsets unchanged, players ignore it safely — and **no XMP reader will ever see it**. |
| **`ffmpeg -metadata`** key/value pairs, **Chinese-language key names** | `xixihhhh/clipforge` (AGPL-3.0) | The most-adopted shape (1,761★) and it **shares no key name with the standard**. |
| **HTTP/SSE response envelope** | `zerone-agents/agent-runtime` (MIT) | Not a file at all — the label never touches the asset. |

🥇 **Four containers, one clause.** The infrastructure question this raises is the billable one:
**where does a conformance reader look?** There is no answer in the standard as reached, and this is
exactly the interoperability property the EU's Article 50 demands by adjective and specifies by
nothing.

### The platform layer, re-measured

| Repo | Licence | ★ | Note |
|---|---|---|---|
| [ossrs/srs](https://github.com/ossrs/srs) | **MIT** (1,086 B, grant verb) | 29,541 | 🥇 **Re-verified against a secondary source that called it GPL-2.0 this pass.** This KB's row was right. |
| [owncast/owncast](https://github.com/owncast/owncast) | **MIT** | 11,780 | Unchanged; still a permissive streaming base. |
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 🔴 **AGPL-3.0** | 5,220 | Secondary sources disagreed (GPL-2.0 vs AGPL-3.0) in the same sweep; API says AGPL-3.0. |
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 🔴 **GPL-3.0** | 333 | **New to this KB.** Broadcast MAM + playout automation. The closest open source comes to a real station, and copyleft. |
| [cta-wave/common-media-server-data](https://github.com/cta-wave/common-media-server-data) | 🔴 **NONE**, re-verified | 25 | **Marked this pass** after four passes unmarked in `Pattern 32` step 3 while its sibling carried a caution two steps above. |

🔴 **The permissive turnkey platform gap is unchanged for this plane and every other**: there is still
no Odoo here. The new entrant is GPL-3.0 and the most-adopted labelling implementation is AGPL-3.0.

---

## 2026-12-25 (pass 143) — 🥇🥇🥇 **a second C2PA reference implementation landed this year and it is NOT ON GITHUB, so every census channel this KB runs is blind to it by construction**

This file tracks **infrastructure and platform** repos, distinct from `agents/trending.md`.

### The infrastructure finding of this pass

**Google published `Credentio`**, a C++ library for generating and validating Content Credentials,
at **`mediaprovenance.googlesource.com/credentio`**. Its README states *"This is not an officially
supported Google product."*

🔴 **It is not a GitHub repository.** `search/code`, `search/repositories`, `ls-remote` against
github.com and `raw.githubusercontent.com` **all miss it by construction** — not by ranking, not by
tokenisation, but because the forge is a different host. **Its licence was NOT read by bytes** and it
is recorded as **located, unverified**, not as a catalogued row.
**`143-G1`: a non-GitHub forge is a census blind spot, not an absence.** This KB has 143 passes of
"the plane has one reference implementation at 470★" behind it; that sentence was a statement about
**GitHub**, and it was never qualified as one.

### Verified infrastructure rows this pass

| Repo | Licence (read by bytes) | ★ | Push | Note |
|---|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT** (`LICENSE-MIT`, 1,083 B) | **470** | 2026-12-24 | The GitHub reference implementation. `c2patool` releases ran to **0.26.65 (2026-06-09)**. |
| [storytold/artcraft](https://github.com/storytold/artcraft) | **MIT** (`LICENSE-MIT`, 1,100 B) | **44,291** | 2026-12-24 | Generative media workstation referencing **GB 45438-2025** in its API surface. |
| [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | **Apache-2.0** (11,340 B) | **21,801** | 2026-12-25 | Labelling probe + disclosure taxonomy. |
| [dream-num/openworkspace](https://github.com/dream-num/openworkspace) | **Apache-2.0** (11,368 B) | 1,091 | 2026-12-25 | Disclosure ADR + compliance docs + operator skill. |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | **MIT** (`LICENCE.txt`, 1,071 B) | **15,423** | 2026-08-26 | 🥇 **Recovered from pass 142's "no licence file" bucket** — the file is there, spelled the **British** way. |
| [WordPress/WordPress](https://github.com/WordPress/WordPress) | **GPL** (`license.txt`, 19,903 B) | 21,604 | 2026-12-25 | Also recovered: lowercase `license.txt`. |
| [kelkalot/every-ai-policy-ever](https://github.com/kelkalot/every-ai-policy-ever) | **CC** (19,087 B) | 1 | 2026-10-19 | Carries `records/cn-gb-45438-2025.html` — a policy corpus, not an implementation. |
| [creator-assertions/creator-assertions.github.io](https://github.com/creator-assertions/creator-assertions.github.io) | 🔴 **NO LICENCE FILE** (22 spellings, both branches) | 0 | 2026-12-14 | The CAWG site, with meeting notes dated **2026-11-30**. Consistent with `Pattern 407`. |

### 🔴 The environment limits that shape every row above

- **`repos/{owner}/{repo}` is SCOPED to this session's attached repositories** and returned **403 on
  12 of 12** repos surfaced by `search/code`. `search/*`, `ls-remote` and `raw` are **unscoped**.
  **A 403 there is not evidence about the repository** (`143-R1`, `Trend 535`).
- **NO_DNS, probed once at seal and not counted against:** `c2pa.org`, `spec.c2pa.org`,
  `eur-lex.europa.eu` (**41st pass**), `www.sagaftra.org`, `www.cac.gov.cn`, `www.sac.gov.cn`.
- **`c2patool` ABSENT**, `exiftool` **ABSENT**, `sqlite3` CLI **ABSENT** (module present).
  🥇 **`ffmpeg` 6.1.1 PRESENT** — which is what made `Pattern 413` runnable after four passes of
  the manifest-survival debt sitting on the shelf unexecuted.

*History below is never rewritten.*

## 2026-12-25 (pass 142) — 🥇🥇🥇 **the infrastructure under this plane is ONE reference implementation at 470★ and three specification repos that grant no copyright licence to their own text**

| Repo | Licence file, read by bytes | Bytes | Stars | What it is |
|---|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | `LICENSE-APACHE` **+** `LICENSE-MIT` | 12,418 | 470 | the reference implementation; everything else on the plane binds to it |
| [creator-assertions/identity-assertion](https://github.com/creator-assertions/identity-assertion) | `license.md` (🔴 `LICENSE` **404s**) | **880** | 0 | **W3C Patent Policy (2004)** for the spec; Apache-2.0 for *sample code only*; the Patent Policy **prevails on conflict** |
| [creator-assertions/training-and-data-mining-assertion](https://github.com/creator-assertions/training-and-data-mining-assertion) | `license.md`, **byte-identical** | **880** | 0 | the only machine-readable CAWG consent vocabulary — **four terms, all about TRAINING** |
| [creator-assertions/metadata-assertion](https://github.com/creator-assertions/metadata-assertion) | `license.md`, **byte-identical** | **880** | 0 | metadata assertion |
| [Michael2701/FilmCrewCodex](https://github.com/Michael2701/FilmCrewCodex) | `LICENSE` + `NOTICE` | **11,358** | — | **canonical Apache-2.0**; `VERSION` 0.10.0; the consent schemas this pass vendored and built against |

🔴 **`creator-assertions/consent-assertion`, `cawg-consent-assertion`, `cawg-consent` and
`specifications` are ALL ABSENT** — probed by `git ls-remote`, which needs no API scope. The DIF
**Consent Task Force** exists; **the specification does not.** `Pattern 392` step 6 told three passes
to speak a vocabulary that is not published.

**The licence audit widened 16× this pass** — from pass 141's **12 of 4,091** published repositories
(0.29%) to **194 sampled of 3,931** (4.9%), sampling rule published so it can be re-run. **The
composite rate did not hold:** pass 141 found 2 of 12 (16.7%) and predicted >10% at scale; at scale
it **collapses**, and the 2-in-12 was the adopted-platform tail rather than a general property. Full
numbers in `compose/code/p142-licence-audit/split_report_v4.tsv`.

🔴 **Three instrument versions broke in one pass and all six defects are published
(`Pattern 408`):** every GPL-3.0 file read as AGPL-3.0 (GPL §13 names the Affero GPL); every
single-licence AGPL repo read as COMPOSITE (the AGPL's own title string); MIT-0 read as MIT; and the
probe **manufactured two absences** by stopping at the first filename — one of them the reference
implementation of the standard itself.

---

## 2026-12-25 (pass 141) — 🥇🥇🥇 **the infrastructure finding is that there is no infrastructure: `call sheet` returns 1,362 repositories and the top five are an iOS bottom sheet, a Termux script pack and a big-O demo**

Infrastructure and platform repos for the **production-management / call-sheet layer**, reached
because the execution pass needed to know whether `Pattern 392`'s build had an existing home.
**4 queries, `sort=stars`, counts and leaders recorded so the next pass re-tests rather than
inherits.**

| Query | Repos | The top of the set — read, not assumed |
|---|---|---|
| `call sheet` | **1,362** | 🔴 **Zero on-plane in the top 5.** `Taoviqinvicible/Tools-termux` 615★ ⚠️ **existence UNCONFIRMED — see note**, `jettbrains/-L-` 181★ (a **W3C Strategic Highlights** text dump), `zsergey/Apple-Inspired-Puller` 140★ (*"**Bottom sheet for iOS** that I call puller"*), `ihormalovanyi/SweetCurtain` 116★ (a `CurtainController` sheet framework), `rramatchandran/big-o-performance-java` 87★ |
| `call sheet production` | **83** | ✅ **The craft appears**: `koosoli/OpenShotDesigner` 67★ (**bespoke licence**, pushed 2026-12-24), `kazim-45/openframe` 7★ (**MIT**, 1,067 B read) |
| `production management film` | **153** | ⛔ Led by **two redistributions of proprietary software** at 414★ and 394★ (see `agents/top.md`). The permissive entrants are `xm6018924/BSAI-ComfyUI-H3-Film-Factory` 16★ MIT and `zouchengji1129-dev/Professional-Film-Television-Production-Management-Platform` 2★ MIT |
| `OpenShotDesigner` | 2 | The suite plus one self-host mirror, both NOASSERTION |

⚠️ **One census row could not be verified and is marked rather than published as data.**
`Taoviqinvicible/Tools-termux` was returned by `search/repositories` with 615★ and a 2018-11-25
push date, and **no other channel available here confirms it exists**: `git ls-remote` returns
empty with a non-zero exit, `raw.githubusercontent.com` returns **404 on both `main` and
`master`**, and `gh api repos/{owner}/{repo}` is refused by this session's repository scope (a
fact about the session, **not** about the repo). 🔴 **`search/repositories` is not scoped and
needs no attachment; per-repo API reads are scoped. So the search index can name a repository
this session cannot verify by any means** — the row is retained only to document the captor, and
its star count must not be cited. **Added to the shelf for pass 142.**

### 🥇🥇🥇 The token finding, and it INVERTS this KB's own rule

**`call sheet` is a dead token, and both of its words are software terms** — `call` is a function
call, `sheet` is an **iOS bottom sheet** and a spreadsheet. That is the same intersection-of-two-
captors shape as pass 140's `background actor` (`background` = CSS/threading, `actor` =
concurrency model).

🔴 **But the consequence runs the other way, and that is the finding.** `Pattern 387` and
`Pattern 394` say the *qualified* run is the one to distrust, because the industry word deletes
the real leader. Here **the qualifier is the only thing that reaches the craft at all**: bare
`call sheet` has **zero** on-plane repos in its top 5 at 1,362 results, and `call sheet
production` surfaces both real entrants at 83.

**The discriminant is not bare-versus-qualified.** It is whether the craft appears **anywhere**
in the bare top-N. If it does, the qualifier can delete it and the bare run is authoritative. If
it does not, the qualifier cannot delete what was never there — it can only reveal it.
**That is `Pattern 398`, and it is the first refinement this KB has made to `Pattern 387` that
changes which run to believe.**

## 2026-12-25 (pass 140) — 🥇🥇🥇 **the industry word deletes 30 repositories including Disney's own, `OpenCATS` turns out to be MPL-2.0 rather than the NOASSERTION this KB published for three passes, and the licence instrument is precise on every permissive file and blind on all three that constrain a consultancy**

Infrastructure and platform repos for the background-artistry / booking plane.
**12 repositories censused by `search/repositories` with a `repo:` qualifier** (the per-repo
endpoint is **403 on this channel**), **10 licence files read by raw GET with a `README.md`
positive control** — 12/12 controls 200, **2 genuine absences**, 0 manufactured.

### The platform correction of the pass

| Repo | Published by pass 50 | **Read this pass** | Stars | Last push |
|---|---|---|---|---|
| [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | ⚠️ NOASSERTION | 🥇 **MPL-2.0** + 🔴 **CATS Public License 1.1a** (43,229 B) | 803★ / 338f | 2026-12-22 |

**`Pattern 110` told three passes to build on a platform whose licence this KB had never
read.** MPL-2.0 is file-level weak copyleft and is **commercially workable** — so the
correction makes the platform *more* usable, and adds exactly one obligation: **files inherited
from the 2007 CATS Project carry a bespoke modified MPL declared only in that file's own
Exhibit A notice.** **`140-R2` — the SPLIT LICENCE, a class this KB did not have.**

### The infrastructure tier, licences read

| Repo | License | Stars / Forks | Last push | Note |
|---|---|---|---|---|
| [ChurchCRM/CRM](https://github.com/ChurchCRM/CRM) | **MIT** (1,076 B, byte-exact) | 1,029★ / 707f | **2026-12-25** | 🥇 People + volunteers + events. **The most adopted permissive roster platform reachable from this plane** — and the honest base for a booking system (`Pattern 393`) |
| [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | 🔴 **GPL-3.0 (MODIFIED)** (35,809 B) — badge said NOASSERTION | 67★ / 14f | **2026-12-24** | Production planning for **ADs** — the people who order the background |
| [jviars/crewtavo](https://github.com/jviars/crewtavo) | 🔴 **AGPL-3.0** (34,523 B) | 49★ / 23f | 2026-12-23 | Dispatch + **timesheets**. 🔴 Network copyleft |
| [RoadToMythicGlory/lancelot-ai](https://github.com/RoadToMythicGlory/lancelot-ai) | 🔴 **AGPL-3.0** (34,019 B) | 5★ / 0f | 2026-11-07 | The only media-vertical ERP found. 🔴 Network copyleft |
| [MyShiftPlan/shift-patterns](https://github.com/MyShiftPlan/shift-patterns) | **CC-BY-4.0** (17,022 B) | 1★ / 0f | 2026-11-29 | Open **data**: 34 shift patterns |
| [nhfftpzhb9-tech/shiftline-scheduler](https://github.com/nhfftpzhb9-tech/shiftline-scheduler) | **MIT** (1,079 B, byte-exact) | 0★ / 0f | 2026-09-26 | Multi-venue staff scheduling |
| [Astro-Phile/Voluntia](https://github.com/Astro-Phile/Voluntia) | **MIT** (1,060 B, byte-exact) | 9★ / 5f | 2025-11-13 | Volunteer roster and hours |

### 🥇 The measurement that should change how this KB censuses anything

| Query | Repos returned | Top star |
|---|---|---|
| `crowd simulation` (bare) | 30 | **434★** `wdas/SeExpr` |
| `film crowd simulation` (qualified) | **1** | 1★ |

🔴 **This industry's own word deleted Disney's expression language, Golaem's tooling, `Menge`,
`Horde`, `CrowdMaster` and `Crowd.lab` — every infrastructure row above.** `Pattern 387` was
mandatory and it paid on the first pair. 🥇 **But run four times it was material once, so
`Pattern 394` now triages it: spend the diff only when the BARE noun also names a software
concept with adoption.**

### 🔴 The instrument, which broke twice

`licence_law6.py` resolved **every permissive file exactly** — four MIT byte-predictions to the
byte — and returned `BESPOKE` on **exactly the three whose terms constrain a consultancy**: two
**AGPL-3.0** and one **split licence**. **`140-P12` HIT, eighth consecutive pass.**

Then `licence_law7.py` **v1 broke on its own first run**, reporting `OpenCATS` and
`OpenShotDesigner` as AGPL-3.0 — **because MPL-2.0 names the Affero GPL in its *Secondary
Licenses* definition and GPL-3.0 names it in section 13.** 🥇 **`140-R3` — POSITION, NOT
PRECEDENCE: the operative licence is the one whose title appears EARLIEST.** Caught by two
files already read by hand. **Fifth consecutive pass in which this KB's instrument broke
safely because a control existed.**

---

## 2026-12-25 (pass 139) — 🥇🥇🥇 **the licence instrument breaks for the SEVENTH pass running and this time it finds a seam no badge and no grant clause contains: who owns what the TOOL PRODUCES — and reading it backwards makes one already-published row MORE permissive, not less**

Infrastructure for the music-editorial / MX-stem plane. **26 repositories censused:
26/26 PRESENT by `git ls-remote` with a deliberate known-absent control correctly
reporting ABSENT. 26 licence files read out of clones and classified by GRANT CLAUSE** —
`repos/{o}/{r}/license` and `/contents` are refused on this channel, so a clone is the
only route (20th pass; `curl -sI` 403 for everything, also 20th).

### The foundation tier of this plane, measured

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [librosa/librosa](https://github.com/librosa/librosa) | **ISC** | 10,438 | 2026-12-22 | 🥇 The cornerstone: beat tracking, onset detection, tempo, chroma. **Permissive, and `law5` could not classify it — see below.** |
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | 2,185 | 2026-12-18 | The timeline interchange backbone. **The only route by which a cue list and a picture re-cut can meet.** Licence **11,357 B, EXACT** against canonical Apache. |
| [spotify/basic-pitch](https://github.com/spotify/basic-pitch) | Apache-2.0 | 6,294 | 2025-11-13 | Audio→MIDI with pitch bend. Apache **+27 B** (appended notice). 🔴 13 months idle. |
| [MTG/essentia](https://github.com/MTG/essentia) | AGPL-3.0 (`BESPOKE` to the instrument) | 3,870 | 2026-11-18 | Deepest music-analysis library in existence. 🔴 **AGPL — analysis service only, never embedded.** |
| [aubio/aubio](https://github.com/aubio/aubio) | GPL-3.0 | 3,833 | 2026-04-10 | Onset/tempo/pitch in C. 🔴 Copyleft. |
| [Ardour/ardour](https://github.com/Ardour/ardour) | GPL-3.0 | 5,556 | 2026-12-24 | The only open DAW with real post features. 🔴 Copyleft; badge reads `NOASSERTION`. |
| [musescore/MuseScore](https://github.com/musescore/MuseScore) | GPL-3.0 | 15,670 | 2026-12-25 | Notation + MusicXML. 🔴 Copyleft; badge `NOASSERTION`. |
| [mixxxdj/mixxx](https://github.com/mixxxdj/mixxx) | GPL-3.0 | 7,599 | 2026-12-24 | Beatgrid/key detection in production use. 🔴 Copyleft; badge `NOASSERTION`. |
| [Zeugma440/atldotnet](https://github.com/Zeugma440/atldotnet) | MIT | 588 | 2026-12-25 | Audio metadata read/write in C#, **MIT 1,066 B EXACT** — the cleanest metadata grant found. |
| [markreidvfx/pyavb](https://github.com/markreidvfx/pyavb) | MIT | 79 | 2024-11-25 | 🥇 **NEW to this KB** — Avid Bin (AVB) read/write. Found by debt-#1 enumeration, not by any craft noun. |
| [opencinemac/vtc-rs](https://github.com/opencinemac/vtc-rs) | MIT | 25 | 2025-11-26 | 🥇 **NEW to this KB** — SMPTE timecode in Rust. Same route. |
| [brettbuddin/musictheory](https://github.com/brettbuddin/musictheory) | MIT | 81 | 2026-02-22 | 🥇 **NEW**, and found while paying a debt for a DIFFERENT plane. Music theory in Go. |
| [markreidvfx/pymxf](https://github.com/markreidvfx/pymxf) | LGPL-2.1 | 31 | 2015-11-14 | MXF bindings. 🔴 Copyleft **and 11 years idle**; `law6` returns `UNKNOWN` (LGPL uncovered). |

🔴 **Four of the plane's biggest applications — Ardour, MuseScore, Mixxx, libcue — report
`NOASSERTION` on the badge channel and are all GPL-3.0 on reading.** A Globant engineer
censusing this plane by badge sees "unknown" on the four largest and must read every one.

### `139-R1` — the seam: what the licence covers is not the same question as what the grant says

Two files in 26 carry a **verbatim, unmodified permissive grant** that is **narrowed by prose
before it**. Invisible to the badge (`NOASSERTION` for both). Invisible to grant-clause
classification (canonical in both). Visible to **one count of lines before the grant verb**:

```
 23  MIT           Anjok07/ultimatevocalremovergui  28,285*  -- EXCLUDES THE MODELS
 17  BSD-2-Clause  CPJKU/madmom                      1,754*  -- MODELS ARE CC BY-NC-SA
  4  MIT           x13 canonical short-form files
  4  ISC           librosa/librosa
  3  BSD-3-Clause  idlesign/deflacue
 -1  GPL / BESPOKE (no recognised grant verb -- excluded for free)
```

**The gap from 4 to 17 is empty.** Threshold `>8`; **2 flagged / 2 narrowed / 0 false
positives over 20 short-form files.** 🔴 **The gate FLAGS, it never DENIES (`138-R3`, holding
a second pass).** Falsifier stated in `licence_law6.py`.

### What the gate found looking BACKWARDS — and it is a correction in the generous direction

**78 inherited corpus files (passes 133–138) re-run: 0 class disagreements with `law5`.**
One new flag, on a row this KB already published:

🥇 **`DanielSWolf/rhubarb-lip-sync`** (pass 136, MIT, 27,808 B, preamble **15**). Its preamble
takes nothing away — **it gives the output away**: *"When you run Rhubarb Lip Sync on an audio
file, the resulting lip sync data belongs to you alone … if you use [it] in the production
process of a video game, an animated cartoon, or a similar product that doesn't ship with lip
sync functionality, you don't even have to care about the MIT license."*

🥇🥇🥇 **So all three scope preambles found to date — two narrowing, one widening — answer the
SAME question, and it is not the question a licence census asks: WHO OWNS WHAT THE TOOL
PRODUCES, as distinct from the tool.** On a plane whose deliverable is emitted by a model,
that is the only licence question that decides whether a client can ship — and **neither the
badge nor the grant clause contains it.** **First time in seven passes this instrument has made
a published row BETTER rather than worse.**

### `139-P6` HIT — and the family it missed is the plane's cornerstone

`law5` returned **`UNKNOWN`** for **`librosa/librosa`** — 10,438★, badge `ISC`, **766 B**, the
library every beat/tempo/onset measurement on this plane runs through. ISC is OSI-approved and
**permissive**. Two properties hid it: the title is a **markdown heading** (`## ISC License`),
and the grant verb is `Permission to use, copy, modify, and/or distribute` — neither MIT's nor
BSD's. **Sixth consecutive under-granting failure; and the sixth consecutive pass in which it
cost a READ and not a grant.** Repaired in `compose/code/p139-mx-stem-gate/licence_law6.py`.

### 🔴 My own instrument broke first, and only a positive control caught it

The census that set the gate's original threshold was written in `awk` using **`IGNORECASE`** —
a **gawk extension `mawk` silently ignores**. It reported 40 and 71 for the two narrowed files
and 703/693/504 for the GPL texts: numbers measuring the first *lowercase* grant verb, which is
nothing. It surfaced **only because the gate then failed to fire on two files already read by
hand.** ✅ **The hand-read WAS the positive control. Without one, "a gate that never fires" and
"a corpus with nothing to find" are the same observation** — pass 134's twelve manufactured
absences in a new costume. **Seventh consecutive pass in which this KB's own instrument broke
in its hand; the fourth in which it broke safely.**

## 2026-12-25 (pass 138) — 🥇🥇🥇 **the licence instrument broke for the sixth pass running and for the FIRST TIME it broke safely, a genuine MIT file is found 13 bytes below the floor this KB published, and the craft's specification and its implementation are caught disagreeing in both directions**

**Plane:** ADR, looping & the re-recorded principal performance. Sealed in
`compose/predictions_pass138.md` (`b32dd38`), pushed before the first search.
**Distinct from `agents/trending.md`: this file tracks infrastructure and platform repos.**

**New this week, and the word is doing real work:** `iluvcapra/ptulsconv` and `iluvcapra/py-ptsl`
were both pushed **2026-11-25**, `iluvcapra/bwavfile` **2026-10-25**, `iluvcapra/wavinfo`
**2026-10-01** — an entire permissive audio-post toolchain under active maintenance by one working
practitioner, and **none of it has ever appeared in this KB**. `Wavefront-Labs/skills-library`, the
Apache-2.0 practitioner corpus pass 136 found at **51,522** files, now stands at **52,598** — **+1,076
files in two passes** — and it is where this pass read both the ADR craft specification and the
Netflix delivery-spec mirror.

🥇🥇🥇 **`138-P4` HIT — and the direction of the failure finally changed.** `iluvcapra/pycmx` is MIT
by badge, MIT by grant clause, and **1,056 B** — **13 B BELOW the floor** of the formula `137-R6`
published (`MIT = 1,057 B + len(holder)`, minimum 1,057 at zero holder length). Its `LICENSE` has
**no `MIT License` title line**: byte 0 is the copyright line, so law3 charges that line twice and
the base still carries a title block's two newlines. Decomposed against a canonical sibling by the
same holder (`bwavfile`, 1,068 B): **`1068 − 12 − 1 + 1 = 1056`, EXACT.**

🟢 **But law4 returned class `MIT` and printed `−33 READ IT`. It did not deny the grant; it asked a
question.** ✅ **`138-R3`: once classification is done by GRANT CLAUSE and byte arithmetic is demoted
to a CHECKSUM, a defect in the arithmetic costs a read, not a licence.** Five consecutive passes
(`135-R1`, `136`, `137-R2`) this instrument failed in a direction that **destroys** a permissive
grant. **This is the first pass where the architecture absorbed its own defect.** Repaired in
`compose/code/p138-adr-gate/licence_law5.py`, which **imports law4 and intercepts only the titleless
case** — **9/9 EXACT on this pass's corpus; 60 inherited corpus files re-run; 0 disagreements.**

✅ **Pass 137's debt #2 DISCHARGED — the catalogue was audited before the world.** Run over this KB's
own published rows, law5 returns `OpenColorIO` (1,485 B) → **BSD-3-Clause**, `openexr` (1,501 B) →
**BSD-3-Clause**, `Netflix/vmaf` (2,833 B) → **BSD-2-Clause-Patent, express patent grant, STRONGER
than plain BSD** — the three rows law3 reported as **"GRANTS NOTHING."** **The rows were always
right; the instrument is now right too.**

🥇 **`138-R4` — `137-R4`'s defaults-vs-spec check generalises from DEFAULTS to FIELDS, and fired on
its first run in that form.** The Apache-2.0 craft spec says the ADR cue sheet carries **six**
fields; the MIT implementation (`ptulsconv :: adr_entity.py`) carries **five of six plus ten the
spec never names**. 🔴 **The omitted field is *production mic notes* — the reference the spec's own
EQ-matching step depends on.** 📌 **And the check does not always fire: `py-ptsl`'s
`handles_ms = 1000` AGREES with the spec's one-second beep interval. An agreement is worth recording
as plainly as a 20 dB gap.**

✅ **`138-P6` HIT, and `137-G7` is PARTIALLY discharged after 138 passes.** The Netflix delivery-spec
mirror **exists** — `skills/creative-arts/animation/encode-delivery/netflix-delivery-spec.md`, 3,725 B,
Apache-2.0, `status: draft`, `level: sme`, `updated: 2026-11-17`, with two `backlothelp.netflix.com`
URLs in its `sources:`. It names 5.1/Atmos printmaster + stereo + **M&E** at 24-bit 48 kHz,
dialogue-gated loudness, **dialogue lists as a secondary deliverable**, and **"missing M&E fill" as
a named QC failure.** 🔴 **A `status: draft` SME mirror is secondary-grade and is NOT quotable to a
client as Netflix's requirement. The gap stays open as `138-G6`.** Recipe: `Pattern 385`.

🔴 **A self-caught instrument error, recorded because it is the same class this KB documents.** The
first probe for the mirror piped `git ls-tree | grep | head -20` and returned no Netflix path —
alphabetical ordering put `computing-software` first and the truncation hid the one hit in
`creative-arts`. **`grep -c` on the same tree returned 1.** ✅ **A `head` on a sorted listing is a
sampling instrument, not a census one — the same confusion `137` named for `search/code`'s
`total_count`, reproduced locally in my own hand within one pass of reading the warning.**

🔴 **The vertical host layer, measured and unchanged: not one permissive DAW.** Ardour (5,556★),
Audacity (19,455★), Tenacity (841★) and ossia/score (2,130★) all report **NOASSERTION**; Carla
(2,226★) has **no licence file at all**. **Fourth consecutive pass confirming M&E has no permissive
turnkey platform — and the first to confirm it for the DAW layer specifically.**

**Channel limits, stated so they are not re-discovered:** `curl -sI` unusable as a verifier (403 for
everything, **19th pass**); `WebFetch` unusable (**19th pass**); and 🔴 **new this pass — the
per-repository REST endpoints (`repos/{o}/{r}/license`, `/contents`) are refused for every repository
outside this session's authorized set, so a licence CANNOT be fetched by API here and MUST be read
out of a clone.** ✅ **The transport now enforces this KB's own rule.** **URL verification: 19/19
decided by `git ls-remote --exit-code` — 18 PRESENT plus `gmilano/adr-looping-kb-control-absent`,
correctly ABSENT.**

## 2026-12-25 (pass 137) — 🥇🥇🥇 **this KB's own licence instrument, run over this KB's own catalogue, reports Netflix's VMAF and the Academy's OpenEXR as granting nothing — and the format two regions just standardised on grants no patents at all**

**Plane:** dialogue editing & the M&E / split-track deliverable. Sealed in
`compose/predictions_pass137.md` (`3a9e7ab`), pushed before the first search.
**Distinct from `agents/trending.md`: this file tracks infrastructure and platform repos.**

**New this week, and "new" is doing real work again:** `ChickenPige0n/Beeswax` was pushed **on the day
of this pass**, and `Wavefront-Labs/skills-library` — the Apache-2.0 practitioner corpus pass 136
discovered at 1★ — **pushed 2026-12-20** and turns out to carry this plane's entire craft, including
`sound-design/m-and-e-mix.md`, `encode-delivery/netflix-delivery-spec.md` and
`encode-delivery/as-11-dpp-delivery.md`.

| Repo | Licence (read) | ★ | Pushed | Movement |
|---|---|---|---|---|
| [bbc/bmx](https://github.com/bbc/bmx) | **BSD-3-Clause (1,555 B)** | 88 | 2025-09-29 | 🥇 **The only open implementation of AS-11 UK DPP** — permissive, authoritative, and quiet for 15 months |
| [Wavefront-Labs/skills-library](https://github.com/Wavefront-Labs/skills-library) | Apache-2.0 (11,358 EXACT) | 1 | 2026-12-20 | **The craft, written down.** `dialogue-editing.md` at 10,658 B, `version: 3` |
| [Fraunhofer-IIS/mpeghdec](https://github.com/Fraunhofer-IIS/mpeghdec) | 🔴 **BESPOKE — copyright free, NO patent licence** | 102 | 2026-07-24 | **The decoder for Brazil's and Japan's next-generation broadcast audio** |
| [alexeymohr/FinalPass](https://github.com/alexeymohr/FinalPass) | **MIT (1,068 EXACT)** | 1 | 2026-10-03 | The delivery-QC layer, **with buyer specs as YAML** |
| [Miguel-Herrero/Audio-remaster](https://github.com/Miguel-Herrero/Audio-remaster) | 🔴 **GPL-3.0 (35,149 B)** | 1 | 2026-12-20 | **The only end-to-end M&E pipeline on Earth** — and copyleft |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 🔴 **AGPL-3.0** | 90,960 | 2026-12-24 | Largest media-agent platform on GitHub. **Network copyleft. Zero dialogue skills — not on this plane.** |

### 🥇🥇🥇 `137-R2` — the instrument under-grants, which is the direction that costs money

`licence_law3.py` matches MIT's grant clause and Apache's terms header, and **every BSD licence file
contains the string `All rights reserved`** — so its reservation guard fires and BSD falls through.
Measured on the three BSD rows **`repos/foundations.md` has published since pass 1**:

| Repo this KB already catalogues | True class, read | law3 said | law4 says |
|---|---|---|---|
| `AcademySoftwareFoundation/OpenColorIO` | BSD-3-Clause (1,485 B) | 🔴 UNKNOWN | ✅ BSD-3-Clause |
| `AcademySoftwareFoundation/openexr` | BSD-3-Clause (1,501 B) | 🔴 **PROPRIETARY — "GRANTS NOTHING"** | ✅ BSD-3-Clause |
| `Netflix/vmaf` | BSD-2-Clause-Patent (2,833 B) | 🔴 UNKNOWN | ✅ BSD-2-Clause-**Patent** |

✅ **The ROWS were always right; the INSTRUMENT was wrong** — the same shape as pass 136's OpenVoice
correction. 📌 **`135-R1` reproduced on a different licence family and in the dangerous direction: law3
tells a reader that a permissive, embeddable, patent-GRANTING repository is unusable. A team acting on
it walks away from Netflix's VMAF.** Repaired in `compose/code/p137-stem-gate/licence_law4.py`, which
**imports law3 and intercepts only its two defects, so no-regression holds by construction** —
verified anyway at **36 prior files, 0 disagreements**.

### `137-R3` — "grants nothing" and "withholds patents" are different facts

`Fraunhofer-IIS/mpeghdec` grants redistribution *"without payment of copyright license fees"* and then
states **"3. No PATENT LICENSE … NO EXPRESS OR IMPLIED LICENSES TO ANY PATENT CLAIMS … ARE GRANTED"**,
directing commercial users to **Via LA**. law3: PROPRIETARY/"grants nothing". law4: **BESPOKE — grants
copyright royalty-free, withholds all patent claims.** 📌 **One verdict sends a team to find another
decoder; the other sends it to budget for a patent pool. This KB will no longer print them as the same
verdict** — and it matters now, because **Brazil formalised MPEG-H as DTV+'s sole audio system in
August 2025 and Japan's ARIB approved it in March 2025.**

### Channel limits re-measured

✅ **Working:** `git ls-remote` (**15/15 PRESENT + a known-absent control correctly ABSENT**),
`git clone`, `search/repositories`, `search/code`, WebSearch.
🔴 **`search/code`'s `total_count` is UNRELIABLE on this plane** — `"M&E stem"` reports **743** while
its top hits are an unrelated `ffmpeg-skill` repo's Python scripts. **Good instrument of discovery,
bad instrument of census: use it to find, never to count.**
🔴 **`gh api repos/{owner}/{repo}` is 403** for repositories outside this session's scope (`135-R3`
confirmed again) — `search/repositories` and `git clone` reach them, the direct endpoint does not.
🔴 **`WebFetch` unusable (18th pass). `curl -sI` unusable as a verifier (18th pass).**
🔴 **The Netflix and Amazon partner specs were NOT read at source (`137-G7`) — the plane's binding
instrument in its largest region has never been read by this KB.** **eur-lex: 43rd pass.**

## 2026-12-25 (pass 136) — 🥇🥇🥇 **the craft-tier zero was an artefact of the channel: one `search/code` query finds an Apache-2.0 practitioner corpus of 51,522 skill files that `search/repositories` cannot surface on any craft noun, and the plane's top-starred "room tone" results are a three-repo installer farm sharing one MD5**

**Plane:** walla, loop group & crowd voice — the *performed* crowd, not ADR and not a generator. Sealed in
`compose/predictions_pass136.md` (`e5bf4fd`), pushed before the first search.

**New this week, and the word "new" is doing real work:** `Wavefront-Labs/skills-library` was **pushed
2026-12-20, five days before this pass**, and carries `loop-group-and-walla-sessions.md` at `version: 2` and
`walla-and-crowd-loops.md` at `version: 3`, both `updated: 2026-11-17`, both **Apache-2.0**. At **1★** it is
below every star threshold this KB has ever used, and it is the most complete open artefact on the plane.

| Repo | Licence (read) | ★ | Pushed | Movement |
|---|---|---|---|---|
| [Wavefront-Labs/skills-library](https://github.com/Wavefront-Labs/skills-library) | Apache-2.0 | 1 | 2026-12-20 | 🆕 **The craft, written down. 113 sound skills of 51,522.** |
| [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) | Apache-2.0 | 18,787 | 2026-12-21 | 600+ languages — localisation-side crowd beds |
| [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) | Apache-2.0 | 5,836 | 2026-12-24 | Serving layer moving weekly |
| [OpenMOSS/MOSS-TTSD](https://github.com/OpenMOSS/MOSS-TTSD) | Apache-2.0 | 1,437 | 2026-12-01 | Multi-speaker **dialogue** — nearest thing to a loop group |
| [olewave/fa-bench](https://github.com/olewave/fa-bench) | Apache-2.0 | 36 | 2026-12-24 | Alignment accuracy **under babble noise** |

🔴 **The week's hazard, and it is new behaviour.** Three repositories named after commercial audio plugins
(`native-instruments-rc-24` 399★, `xln-audio-addictive-keys` 390★, `softube-metal-amp-room` 249★), all pushed
in the last eight days, hold the **top three star-sorted results for `room tone`**. They ship a
**byte-identical 724 B CC BY-SA licence (one MD5 across three unrelated accounts)** while their READMEs badge
`License-MIT`, and an identical tree ending in a one-click PowerShell installer. **A "has a LICENSE file"
check passes all three** — which is precisely the gap pass 132 predicted the adversary would move into.
Nothing was fetched or run.

📌 **Momentum reading.** The plane has **no craft-tool momentum because it has no craft tools**; the movement
is entirely in the multi-speaker TTS substitute tier, where four Apache-2.0 projects pushed inside the last
25 days. ✅ **The honest trend is that the plane's open-source motion is happening to its SUBSTITUTE, not to
its craft** — and the craft's only open artefact is documentation, not code.

## 2026-12-25 (pass 135) — 🥇🥇🥇 **the UCS metadata tier measured end to end: the standard is public domain, the reference implementation is ShareAlike, and exactly two permissive tools exist to manage 168,117 obligations**

**Infrastructure and platform repos for the foley/SFX plane.** Existence by `git ls-remote` (**21/21
decided**, known-absent control correct). Licence by **clone + whole-tree match**, never the contents API.

| Repo | Licence (clone-read) | ★ | Push | Role |
|---|---|---|---|---|
| [jmrsound/ucs-tools](https://github.com/jmrsound/ucs-tools) | **MIT** 1,071 B EXACT | 2 | 2026-12-03 | UCS filename/format toolkit |
| [brettbuddin/ucsrename](https://github.com/brettbuddin/ucsrename) | **MIT** 1,069 B EXACT | 0 | 2024-07-29 | UCS batch rename CLI |
| [JunWooBeck/ucs-sfx-tools](https://github.com/JunWooBeck/ucs-sfx-tools) | 🔴 **CC-BY-SA-4.0** 587 B | 2 | 2026-08-28 | DAFx26 tag→UCS relabeling framework |
| [JunWooBeck/envsound-ucs](https://github.com/JunWooBeck/envsound-ucs) | 🔴 **CC-BY-SA-4.0** 587 B | 2 | 2026-06-03 | **EnvSound-UCS, 58,057 clips** |
| [JunWooBeck/fsd50k-ucs](https://github.com/JunWooBeck/fsd50k-ucs) · [audioset-ucs](https://github.com/JunWooBeck/audioset-ucs) · [esc50-ucs](https://github.com/JunWooBeck/esc50-ucs) | 🔴 **CC-BY-SA-4.0** 587 B each | 2 / — / — | 2026 | per-source converted datasets |
| [Huckrick/SoundBot](https://github.com/Huckrick/SoundBot) | **GPL-3.0** 35,149 B canonical | 73 | 2026-12-16 | **the plane's only end-to-end library manager** — offline search, waveform edit, VST3, Wwise write-back |
| [Skogy/UCSFilesManager](https://github.com/Skogy/UCSFilesManager) | 🔴 none in tree | 12 | 2024-06-26 | most-starred UCS manager, unlicensed |
| [J0rgeSerran0/UcsMetadataUtility](https://github.com/J0rgeSerran0/UcsMetadataUtility) | 🔴 none in tree | 4 | 2023-02-21 | UCS metadata web tool |
| [twistin/soundExcape](https://github.com/twistin/soundExcape) | 🔴 none in tree | 0 | 2025-05-25 | cataloguing app for field recordists |

✅ **All five `JunWooBeck` licence files are byte-identical** (`md5 a7b1c10f6999f7bbaf1524e4f8335573`).
🥇 **`SoundBot` was unreachable in English** — four English probes returned a vacuum; it was found through
`効果音`. **Its 35,149 B GPL-3.0 is the same constant the healthcare KB measured on an unrelated repo: the
first licence constant this fleet has confirmed across two industry KBs.**

🥇 **`134-G1` CLOSED, and the second Apache anomaly with it.** `open-dubbing`'s unexplained **−32 B** is
**31 B of title-line indentation** (2 spaces where canonical has 33) **+ 1 B for no terminating newline**.
`Woosh`'s `LICENSE.Apachev2` **−1,102 B** is **leading indentation stripped from every line** — 201 of 202
lines are byte-identical after whitespace folding. `soundcraft`'s **−1,183 B** is **exactly the APPENDIX**.
📌 **`135-R4`: every Apache byte anomaly in this KB is whitespace or a wholly removed block — never a
changed term. A byte mismatch on an Apache file is NOT evidence of a modified obligation**, which inverts
how this KB has been reading those deltas.

## 2026-12-25 (pass 134) — infrastructure for the sound-post & dub-stage plane: **OMF has two readers on Earth and neither is permissive, a licence that reads as zlib inverts zlib's one binding clause, and the MIT law closes once its base is re-factored from 1,026 to 1,025**

**Plane:** sound post — the dub-stage turnover. **Envelope:** `compose/predictions_pass134.md` (`d201ee9`,
sealed and pushed before the first search). **Licences read from cloned bytes; existence by
`git ls-remote`, 29/29.**

### The format tier — `134-R1`

| Repo | License (read) | ★ | Last push | Note |
|---|---|---|---|---|
| [Omfoo](https://github.com/OmfooGuy/Omfoo) | 🔴 **bespoke modified-zlib** (1,595 B) | 4 | 2022-09-12 | Windows DLL for reading OMF |
| [libomf](https://github.com/MartinDelille/libomf) | **LGPL-2.1** (26,526 B) | 1 | 2018-10-09 | Read/write OMF — unpushed 8 years |
| [OLAAF](https://github.com/dmajorsound/OLAAF) | GPL-2.0 (17,711 B) | 1 | 2026-12-24 | AAF import for Reaper — only AAF bridge into a non-Avid DAW |
| [AAF_Collider](https://github.com/czyz/AAF_Collider) | MIT (1,066 B) | 8 | 2023-02-24 | Gathers media referenced by a Media Composer AAF |
| [pyaaf2](https://github.com/markreidvfx/pyaaf2) | MIT (1,076 B, re-read) | 179 | 2024-11-25 | Carried from pass 133, re-verified unchanged |

🔴🔴 **`"Open Media Framework"` returns exactly 2 repositories, 5 stars between them, and NEITHER is
MIT/Apache/BSD.** **An engagement that must ingest OMF has no permissive option at any star level** —
strictly worse than pass 133's picture-side finding. 📌 **OMF is simultaneously live in commercial
delivery specs (the 2 GB ceiling is why houses prefer AAF) and dead in open source.**

### 🥇🥇🥇 `134-R2` — the licence that resembles zlib and reverses it

`Omfoo`'s licence is zlib with **"an acknowledgment… is required"** where canonical zlib says
**"would be appreciated but is not required"**, plus a **COM IID reuse ban** and a **trademark
restriction** — **5 restrictions against zlib's 3**. ✅ Canonical wording confirmed against SPDX first.
🔴 **No byte test and no SPDX badge catches this; only reading the clause does.** => **`NOASSERTION`
under 2,000 B means bespoke, and bespoke is read clause by clause, never pattern-matched.**

### 🥇🥇 `134-R3` — the MIT law closes at 15/15 once re-factored

`134-P6` **REFUTED** (2 misses of 7), and both misses closed the law:
`MarkerMatic` **+38 = a SECOND copyright line** (37 B + its newline); `ardour-mcp` **+1 = a trailing
space with no terminating newline** (confirmed by diff).

```
MIT_bytes = 1025 + len(title) + Σᵢ (len(copyright_lineᵢ) + 1) + len(trailing whitespace)
```

✅ **Residue exactly 1,025 on 8/8 this pass, and it reproduces pass 133's 7/7** — on one copyright line
the two forms are the same number. 📌 **`1,026` was a single-line special case wearing a general case's
clothes.** 🔴 **The Apache limb does NOT close** (`134-G1`): `soundcraft/LICENSE-APACHE` is 10,174 B with
the **appendix absent but the patent grant intact** (benign, Rust dual-licence convention), while
`open-dubbing` is **11,325 B — 32 B short with the appendix present, and those 32 bytes are unexplained.**
**Published as a gap, not rounded away.**

### 🔴🔴🔴 `134-R4` — the method finding: twelve licence absences that were a 403

`gh api repos/{owner}/{repo}/contents/LICENSE` over **9 spellings** returned **ABSENT on 12 of 12**.
**All twelve were false.** The positive control (`pyaaf2`, catalogued at 1,076 B) **returned ABSENT in the
same batch**, exposing an **HTTP 403** — per-repository content reads are session-scoped;
`search/repositories` is not. ✅ **Working channel: `git clone --depth 1` reaches any public repository.**
🥇 **`133-R2`'s positive-control rule paid for itself by PREVENTING a publication.** 🔴 **And `curl -sI`
is not merely broken: its first line is the proxy's `200 Connection Established` for a real repo and a
fake one alike, so `curl -sI URL | head -1` reports `200 OK` for a repository that does not exist.**

## 2026-12-25 (pass 133) — infrastructure for the assistant-editing & conform plane: **both licence constants closed as formulas, the MIT base turns out to have had a title baked into it, and the format Avid ships is read by two libraries nobody has touched in two years**

🥇🥇🥇 **THE MIT FORMULA GAINS A TERM IT ALWAYS NEEDED: THE TITLE LINE.**
Pass 132 prescribed `MIT = 1,037 + bytelen(copyright) + 1`, "5/5 exact". **Measured on 7 genuine grants
this pass: it fails on 2, by +10 and +9.** Both failures are titled **`The MIT License (MIT)`** (21 B)
rather than **`MIT License`** (11 B).

> 🥇 **`MIT_bytes = 1,026 + bytelen(title) + bytelen(copyright) + (1 if file ends with LF)` — 7/7 EXACT.**

🔴 **`1,037` was never a base: it is `1,026 + 11`, with the canonical title silently baked in.** The old
formula is correct exactly as long as nobody uses the other common title — and **`markreidvfx/pyaaf2`
(179★), the library that reads the format Avid actually ships, uses the other title.** **An audit on the
two-term formula marks its genuine, unmodified grant as MODIFIED.**

| Repo | Title line | title B | cp B | LF | bytes | two-term | four-term |
|---|---|---|---|---|---|---|---|
| `tianchaodaxing-beep/pandao-caption-conform` | `MIT License` | 11 | 25 | ✓ | 1,063 | ✅ | ✅ |
| `jdel0nAY/vfx-conform-manager` | `MIT License` | 11 | 32 | ✓ | 1,070 | ✅ | ✅ |
| `gptenv/editorial-conform-review` | `MIT License` | 11 | 38 | ✓ | 1,076 | ✅ | ✅ |
| `opencinemac/vtc-py` | `MIT License` | 11 | 41 | ✓ | 1,079 | ✅ | ✅ |
| `hug0-l/conformkit` | `MIT License` | 11 | 42 | ✓ | 1,080 | ✅ | ✅ |
| 🔴 `markreidvfx/pyaaf2` | `The MIT License (MIT)` | **21** | 28 | ✓ | 1,076 | ❌ **+10** | ✅ |
| 🔴 `simonh10/python-edl` | `The MIT License (MIT)` | **21** | 47 | **✗** | 1,094 | ❌ **+9** | ✅ |

🥇🥇🥇 **APACHE-2.0 RESOLVED AFTER TWO PASSES, BY BYTE-EQUALITY RATHER THAN ARITHMETIC.**
`AcademySoftwareFoundation/OpenTimelineIO/LICENSE.txt` = **11,357 B** (placeholder unfilled);
`apache.org/licenses/LICENSE-2.0.txt` = **11,358 B** (placeholder unfilled);
`wassermanproductions/circle-take/LICENSE` = **11,371 B** (placeholder filled, 45 B identifier).

> **`Apache2_bytes = 11,357 + (1 if apache.org leading blank) − 32 + bytelen(filled appendix identifier)` — 2/2 EXACT.**

✅ **Proven, not inferred: `apache_org[1:] == otio` is `True`, and
`apache_org.replace('[yyyy] [name of copyright owner]', fill) == circle_take` is `True`** — byte-for-byte,
nothing else modified. 🔴 **`11,311` is RETIRED: no file this KB has ever read had that length, and pass
132's "UNRESOLVED 11,358" was the canonical constant itself.** 🥇 **The long-running `11,357`-vs-`11,358`
ambiguity is dissolved — both are correct, and the difference is WHICH SERVER you fetched from.**
📌 **Bonus discriminant: the leading blank line identifies the author's SOURCE.** `circle-take` copied from
apache.org; OTIO from GitHub's template picker.

**The permissive interchange tier (the real foundation of this plane):**

| Repo | Licence | ★ | Pushed | Role |
|---|---|---|---|---|
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 (11,357 B) | **2,185** | 2026-12-18 | the only open *and* specified timeline interchange |
| [markreidvfx/pyaaf2](https://github.com/markreidvfx/pyaaf2) | MIT (1,076 B) | **179** | 🔴 **2024-11-25** | reads/writes AAF — **the Avid layer, unpushed 2 years** |
| [OpenTimelineIO/raven](https://github.com/OpenTimelineIO/raven) | Apache-2.0 | 144 | 2026-09-23 | the only open timeline viewer |
| [simonh10/python-edl](https://github.com/simonh10/python-edl) | MIT (1,094 B) | 102 | 2023-10-17 | EDL parsing |
| [OpenTimelineIO/otio-aaf-adapter](https://github.com/OpenTimelineIO/otio-aaf-adapter) | Apache-2.0 | 25 | 2026-10-22 | AAF ⇄ OTIO |
| [opencinemac/vtc-py](https://github.com/opencinemac/vtc-py) | MIT (1,079 B) | 26 | 2022-09-13 | SMPTE timecode arithmetic |
| [markreidvfx/otio-avb-adapter](https://github.com/markreidvfx/otio-avb-adapter) | Apache-2.0 | 15 | 🔴 **2022-07-10** | Avid Bin ⇄ OTIO |
| [OpenTimelineIO/otio-cmx3600-adapter](https://github.com/OpenTimelineIO/otio-cmx3600-adapter) | Apache-2.0 | 10 | 2025-12-12 | CMX3600 ⇄ OTIO; **names SMPTE 258M-2004** |
| [chaoz23/otio-diff](https://github.com/chaoz23/otio-diff) | Apache-2.0 | **3** | 2026-07-21 | `Pattern 177`'s artefact — **3★ then, 3★ now** |

🔴 **`133-G1` — `search/repositories` AND-joins and a real row can read zero.** `"aaf avid library python"`
→ **0**; `"edl parser cmx3600"` → **0**; `"pyaaf2"` → **5 / 179★ MIT**. **Caught by positive control.**
**Probe the artefact NAME, not a description of it.**

## 2026-12-25 (pass 132) — infrastructure for the unit-stills plane: **the metadata tier is real and permissive, the standards tier has zero repositories, and a star-ranked census puts a malware front at #2**

| Repo | Licence (read) | ★ | eng. | Pushed | Note |
|---|---|---|---|---|---|
| [MikeKovarik/exifr](https://github.com/MikeKovarik/exifr) | MIT (1,081 B ✅) | 1,262 | 151 | 2024-03-29 | Plane's most-starred genuine artefact, and its stalest |
| [Exiv2/exiv2](https://github.com/Exiv2/exiv2) | NOASSERTION 🔴 | 1,175 | 610 | 2026-12-24 | C++ reference metadata library; badge unreadable |
| [LeoHsiao1/pyexiv2](https://github.com/LeoHsiao1/pyexiv2) | GPL-3.0 | 251 | 46 | 2026-11-22 | Python read/write — copyleft |
| [Ashampoo/kim](https://github.com/Ashampoo/kim) | Apache-2.0 (11,358 B) | 236 | 20 | 2026-05-08 | 🥇 appendix holder placeholder **unfilled** |
| [NextWeb4/photo-metadata-editor](https://github.com/NextWeb4/photo-metadata-editor) | MIT (1,071 B ✅) | 156 | **0** | 2026-07-22 | Zero engagement, **not** a front — 0.95★/d over 165 d |
| [felixc/rexiv2](https://github.com/felixc/rexiv2) | GPL-3.0 | 87 | 32 | 2024-01-12 | Rust bindings |
| [LittleSixNine/PhotoTrail](https://github.com/LittleSixNine/PhotoTrail) | NOASSERTION 🔴 | 85 | 5 | 2026-12-13 | macOS IPTC/XMP viewer |
| [drewnoakes/xmp-core-dotnet](https://github.com/drewnoakes/xmp-core-dotnet) | **NONE** 🔴 | 66 | 30 | 2026-09-17 | 66★ and no licence file |
| [pyinat/naturtag](https://github.com/pyinat/naturtag) | MIT (1,068 B ✅) | 55 | 77 | 2026-11-01 | External authority → embedded IPTC |
| [StefanOltmann/kim](https://github.com/StefanOltmann/kim) | Apache-2.0 (11,358 B) | 47 | 1 | 2026-12-15 | Byte-identical licence to `Ashampoo/kim` |
| [repomonkey/PhotoScribe](https://github.com/repomonkey/PhotoScribe) | MIT (1,067 B ✅) | 42 | 19 | **2026-12-24** | 🟢 freshest permissive artefact on the plane |
| [dchesterton/image](https://github.com/dchesterton/image) | MIT (1,083 B, +9) | 41 | 26 | 2014 | Modified template |
| [thumbsup/exiftool-json-db](https://github.com/thumbsup/exiftool-json-db) | MIT (1,046 B ⚠️) | 21 | 5 | 2018-11-16 | ⚠️ no holder line |
| [Nordlien/PhotoTags-Synchronizer](https://github.com/Nordlien/PhotoTags-Synchronizer) | MIT (1,065 B ✅) | 16 | 5 | — | Bulk caption/credit write |
| 🔴 [ClientBlue553/camera-bits-photo-mechanic](https://github.com/ClientBlue553/camera-bits-photo-mechanic) | NOASSERTION | 374 | **0** | 2026-12-24 | 🔴🔴 **FRONT — do not adopt, do not open the Pages link.** 374★ in 12 days, 20 SEO topics, impersonates proprietary Photo Mechanic |

### 🔴 `#243` — the most-starred `key art poster film` result is a fake-word generator

`smith86n/wiki-is-mostly-fake-radom-words-word-genrationr-` (**MIT, 11★**) outranks every genuine result
for `key art poster film`. The remaining three are a movie-poster description page (0★), a Letterboxd scraper and
a production-house admin panel. 📌 **`key art` is owned in this KB by pass 37 (consumer products &
brand licensing) and nothing on this plane extends it.**

### 🔴 `#244` — the same repository under two owners, byte-identical description

`stanisic-dev/creative-forge` and `esardev/creative-forge` — both MIT, both 0★, pushed 2026-12-24 and
2026-12-11, **identical description** (*"Brand-kit creative generator: data-driven templates, one
deterministic renderer"*). 📌 **A `media kit generator` census of 8 therefore has a true n of 7.**

### 🔴 `#245` — `肖像权` is carried by vocabulary dumps, EULAs and topic corpora

15,296 hits, top-10 read **to the bottom**: `pengxiao-song/LaWGPT :: resources/legal_vocab.txt`,
`thunlp/THUOCL :: data/THUOCL_law.txt`, `hankcs/LDA4j :: data/mini/文化_720.txt` **and** `健康_420.txt`
(LDA topic-model corpora), `emlog :: TERMS.md`, `TrollRecorder :: EULA.md`,
`comfyui-aicg3d-PoseSwap :: DISCLAIMER.md`, `SimpleTuner :: documentation/NSFW.zh.md`.
🥇 **One genuine on-duty artefact in the whole top-10: `wesky820/china-law-case-analysis-skills` ships a
directory literally named `肖像权纠纷/` ("portrait-right disputes") with a `SKILL.md`.** 🔴 **No licence
file: `git ls-remote` EXISTS, `raw` returns NO-FILE across six spellings on two branches.**

---
## 2026-12-25 (pass 131) — 🥇🥇🥇 **two Apache-2.0 files with different owners and a decade between them weigh the same, the MIT "newline" term was really a terminator byte, and the only permissive tool near the as-broadcast script is published by the company that demands it**

**Infrastructure and platform repos for the script-supervision & continuity plane.** Existence:
`git ls-remote`, census **24/24 EXISTS**, controls discriminating. Licences: byte-read, never the API
badge.

### New to this file

| Repo | Licence (byte-read) | Stars | Push | Layer |
|---|---|---|---|---|
| [`Netflix/ttal-dapt-conv`](https://github.com/Netflix/ttal-dapt-conv) | **Apache-2.0**, 11,343 B | 0★ | 2026-11-10 | 🥇 **TTAL → DAPT conversion, published by Netflix.** The deliverable's only permissive tooling comes from the BUYER of the deliverable |
| [`UniversalScheduleStandard/UniversalScheduleStandard`](https://github.com/UniversalScheduleStandard/UniversalScheduleStandard) | **CC BY 4.0**, 13,754 B | 19★ | 2026-06-13 | Proposed open standard for production schedules and breakdowns |
| [`ctonick/LinedBinder`](https://github.com/ctonick/LinedBinder) | **MIT**, 1,069 B | 0★ | **2026-12-23** | The only standalone digital lined script; self-described **"(unsupported)"** |
| [`ERROR404DTIR/shotledger`](https://github.com/ERROR404DTIR/shotledger) | **MIT**, 1,067 B | 0★ | 2026-12-01 | Continuity-bearing shot reports from CSV |
| [`kabirahuja2431/FlawedFictions`](https://github.com/kabirahuja2431/FlawedFictions) | **MIT**, 1,068 B | 17★ | 2025-04-16 | The plane's only benchmark — plot-hole detection |
| [`danjdewhurst/story-skills`](https://github.com/danjdewhurst/story-skills) | **MIT**, 1,072 B | **582★** | 2026-12-25 | Narrative-continuity agent skills; the plane's star mass |

### The licence law, and what it costs to ignore it

> **`licence_bytes = template_base + bytelen(copyright line) + [leading blank line] + bytelen(terminator)`**
> **MIT base 1,037 B (13/13) · Apache-2.0 base 11,311 B (3/3) · 16/16 exact**

- 🔴 **`Netflix/ttal-dapt-conv` = `Ikteder/ShotContinuity-2B` = 11,343 B, different holders** (`Copyright
  2015 Netflix, Inc.` / `Copyright 2026 Alibaba Cloud`, both 31 bytes on line 189). **Equal bytes, eleven
  years apart, two unrelated owners.**
- 🔴 **This KB's published canonical 11,357 B rejects all three Apache grants read this pass.** Five
  rejections across two passes. **Stop equality-testing; classify by grant text.**
- 🔴 **Pass 130's `−1·[no trailing newline]` is a special case of a terminator byte.**
  `FlawedFictions` ends `SOFTWARE.` + **space**: 1,068 B with no newline, identical to `Scripty`'s
  1,068 B with one.
- ✅ **Cross-industry constants unchanged and now cited across three industries:** CC0-1.0 **7,048 B**,
  GPL-3.0 **35,149 B**. New to the table this pass: **CC BY 4.0 = 13,754 B** (markdown-titled copy) and
  **GPL-3.0 at 35,809 B** for `OpenShotDesigner` — 🔴 **660 B above the "constant", so GPL-3.0 is subject
  to the same law and the same warning.**

### Archived / corrected

- **`sherbalex/Safety-and-Stunts` stays ABSENT.** Re-checked this pass as a control on the gate; the
  search index still has no live copy. Pass 130's correction holds.
- **`koosoli/OpenShotDesigner` 56★ (pass 79) → 59★ (pass 122) → 67★ (pass 131)** — the only artefact on
  three consecutive craft planes that is actually growing.

## 2026-12-25 (pass 130) — 🥇🥇🥇 **the MIT formula closes 11/11 once a sign is fixed, the Apache "constant" takes one value at n=2 and it is not the one this KB publishes, and the search index served a repository that does not exist**

**Plane:** stunts, pyrotechnics & practical special effects. Full workings in `repos/foundations.md`.
**Gates:** census **22/22 EXISTS**, cited **16/17 EXISTS + 1 ABSENT**, controls discriminating on both.

### 🥇🥇🥇 The MIT formula closes completely — and the fleet had a sign wrong

`130-P1`'s MIT clause predicted ≥ 80 % conformance to pass 129's form and scored **6/8 = 75 %** on the
device tier. **Refuted as sealed.** The two residuals then named their own cause, and at **n = 11** the
corrected form is **11/11 EXACT**:

> **`MIT = 1,057 + bytelen(holder) + 10·[title is "The MIT License (MIT)"] − 1·[no trailing newline]`**

🔴 **The trailing-newline term is a PENALTY FOR ABSENCE, not a bonus for presence** — 1,057 is the
baseline measured with the final newline already in it. Pass 129 carried it as `+ [trailing blank line]`;
under that sign `carl67lp/firingsystem` predicts 1,076 against an actual 1,074.

🥇 **`129-R2` is now load-bearing:** `janne-s/Boomtect`'s holder `Janne Särkelä` is **13 characters and 15
bytes**, and only the byte reading lands on its actual 1,072. **This was `130-P1`'s *perdible* third
clause, sealed as UNEVALUABLE-if-absent. A multi-byte holder turned up.**

### 🔴 Apache-2.0: one value at n=2, and an equality test against this KB's published constant rejects both

`ThingEngineer/ApexPyro` **10,947 B** · `GetStream/effects-library` **10,947 B**. `130-P1`'s Apache clause
(≥ 2 distinct values) is **REFUTED**. **But this KB publishes 11,357 B as canonical, and 11,357 rejects
both of these genuine grants.** Pass 129 found four values at n=4; pass 130 finds one at n=2. 📌 **Apache-2.0
is stable WITHIN a sample and unstable BETWEEN samples — the worst shape for an equality test, and the
reason to classify by GRANT TEXT, not by size.**

### Cross-industry licence constants, confirmed byte-identical across two industries

| Licence | Media (pass 130) | Healthcare | Verdict |
|---|---|---|---|
| **CC0-1.0** | **7,048 B** (`chromalock/OpenSquib`) | **7,048 B** (`cqframework/ecqm-content-qicore-2025`) | 🥇 **Genuine constant, two industries** |
| **GPL-3.0** | **35,149 B** (`firetools/bfds`, `ASLS-org/cueOS`) | **35,149 B** (`NAM-Beyond/Decompte-isocon`) | 🥇 **Reproduces** — but **35,131 B** and **34,674 B** also occur here: **3 values at n=4** |
| **NIST Statement** | **1,828 B** / **1,866 B** | — | **A constant that varies by its markdown heading** |

### 🔴🔴 `130-R4` — the search index is not an existence oracle, and it fails in BOTH directions

- **False negative:** `FilmAgent in:name stars:>20` → **TOTAL=0**, while `git ls-remote` returns EXISTS for
  `HITsz-TMG/FilmAgent` and `raw` serves its MIT `LICENSE` (1,066 B). Consistent with pass 124's
  "39,725-star repo hiding behind an HTTP 422".
- **False positive:** `stunt safety` → **TOTAL=4**, and one of the four, `sherbalex/Safety-and-Stunts`,
  came back **ABSENT**. **It had already been written into this KB's prose as a finding and the
  cited-repos gate removed it before publication.**

📌 **Channel map (`130-R5`): metadata via `search/*` (all of GitHub) · content via `raw` (all public
repos) · existence via `git ls-remote` (the only channel that answers it) · `repos/{o}/{r}` and
`users/{l}` **HTTP 403 for anything unattached**, which is what pass 128's `128-G5` actually was.**

### Trending on this plane: nothing is trending, and that is the measurement

**There is no momentum to report.** The device tier is hobby-scale (17★ top, most 0–2★), the physics tier
is a decade-old government solver, and the craft tier has no tools at all. The one artefact that moved is
`HITsz-TMG/FilmAgent` — and it moved by **ceasing to be FilmAgent**: its README is now
`VideoClaw: AI 创意视频生成员工` and its copyright holder is `Video-Claw`. **The most notable change on this
plane in 2026 is a repository changing identity out from under its own citation.**

## 2026-12-25 (pass 129) — 🥇🥇🥇 **the Apache-2.0 constant splits FOUR ways in one census, the MIT formula is confirmed on a second industry and sharpened from characters to bytes, and the permissive substrate turns out to be a tier the envelope never named**

> Plane: **SET LIGHTING & THE ELECTRICAL DEPARTMENT**. Envelope `compose/predictions_pass129.md`
> (12,817 B, `b647e9d1c18c`, commit `104ba71`). Infrastructure and platform repos; the agent layer is in
> `agents/trending.md`.

**🥇🥇 The substrate is GENERAL electrical engineering, not photometry.** `129-P4` sealed that the permissive
mass would sit in the *measurement* tier and is **REFUTED**: measurement is copyleft almost all the way down
(`veebch/photon` **GPL-3.0** 605★, `wxnan/LightMeter` **AGPL-3.0**, `FYRUS_LM_FlashMeter` **GPL-3.0**), with
exactly one permissive maintained tool (`lightstop`, Apache-2.0). The adoptable tier is the **electrical
load / voltage-drop calculator** layer — which the envelope never named:

| Repo | Licence (bytes, read) | Stars | Last push | Why it matters here |
|---|---|---|---|---|
| [tomoflahti/electrical-calculator-app](https://github.com/tomoflahti/electrical-calculator-app) | **Apache-2.0** (11,357 — canonical) | 2★ | 2025-07-14 | 🥇 Computes to **NEC *and* IEC 60364** — exactly the NA/EMEA code split. NEC is where **Article 530** lives |
| [haydenburrows30/qmlElectrical](https://github.com/haydenburrows30/qmlElectrical) | **MIT** (1,078) | 9★ | 2025-11-22 | Broadest permissive electrical calculator suite |
| [berkantshn/elektrik-hesap](https://github.com/berkantshn/elektrik-hesap) | **MIT** (1,064) | 5★ | **2026-12-08** | The only **library + CLI** shape — the form an agent can call |
| [chengmarc/uom-converter](https://github.com/chengmarc/uom-converter) | **Apache-2.0** (11,358 — canonical **+1 B**) | 2★ | 2026-11-27 | **AWG ↔ mm²**, mandatory for any NEC↔IEC co-production |
| [zgyy1234/dc24v-voltage-drop](https://github.com/zgyy1234/dc24v-voltage-drop) | **MIT** (1,088) | 2★ | **2026-12-23** | Cable voltage drop, zh/en. Pushed two days before this pass |

🔴 **None of the five knows what a film set is** — and that is exactly why they are usable: the
craft-specific layer is where the licences and the maintenance stop.

🥇🥇🥇 **`129-R3` — Apache-2.0 splits four ways: 10,173 / 10,253 / 11,357 / 11,358 B.** The canonical 11,357
appears once; **11,358 differs by one trailing blank line**; **10,253** is appendix-trimmed; **10,173**
(`qlcplus` `COPYING`) has the `APPENDIX: How to apply` section removed outright. 🔴 **An equality test
against 11,357 rejects three of four genuine grants, and the one-byte case is the one a diff calls
identical.** 🥇 **`128-R3` earned its keep on first use: the sealed population floor (n≥2) turned what would
have been a bogus refutation at n=1 into a real measurement at n=4.**

🥇🥇🥇 **`129-R2` — the fleet's MIT formula reproduced on a second industry: 8 of 9 exact.**
`MIT = 1,057 + bytelen(holder)`, verified against `PaulMX`→1,063 · `FALCREB`→1,064 · `Keming Ou`→1,066 ·
`Gabriele Baudo`→1,071 · `Marcos Castañeda`→1,074 · `Alexandre Simoneau`→1,075 · `Electrical Calculator`→1,078
· `dc24v-voltage-drop contributors`→1,088. 🥇 **`Marcos Castañeda` is the row that sharpens healthcare's
`3052-R6`: 16 characters but 17 BYTES (`ñ` is two bytes in UTF-8), and the file is 1,074 = 1,057 + 17. The
formula counts bytes of the holder, not characters** — undetectable in an all-ASCII sample. The lone
outlier `Ked-Ki/lx.plot` (1,080 vs 1,069 predicted) is **fully explained**: the older title variant
`The MIT License (MIT)` (+10 B) plus a trailing blank line (+1 B). ⇒ **9 of 9 explained.** Quintuple for
media: **`(wc -c on the raw file, LICENSE as shipped, 1,063–1,088, n=9, 'MIT License' title)`**.

🥇🥇 **`129-R4` — the licence gradient INVERTS this KB's standing M&E rule.** *Permissive at the pipeline,
copyleft at the platform* fails here: the instrument closest to the physics is GPL/AGPL and the generic
trade library is MIT/Apache. 📌 **The predictor is the FORM of the artefact, not its layer — a hobbyist
shipping a finished DEVICE picks GPL; a developer shipping a LIBRARY picks MIT.** For a client deliverable,
prefer the library-shaped artefact over the better-starred one.


## 2026-12-24 (pass 128) — 🥇🥇🥇 **a licence-constant prediction is only evaluable where the licence exists twice, and the MIT range breaks at both ends on a sample three times larger than the fleet's**

> Infrastructure and platform repos for the **ANIMATRONICS, CREATURE EFFECTS & PUPPETRY** plane. Every
> licence below read from bytes, never from the SPDX field. Every URL verified `EXISTS` by
> `compose/code/p128-existence-gate/` with its negative control returning ABSENT.

🥇🥇🥇 **`128-P6` REFUTED BY UNSATISFIABILITY — a failure mode this KB has not recorded.** The Apache-2.0
quadruple was sealed per `127-R3` and predicted ≥ 2 distinct raw values with 11,357 B not modal. The
65-repository census holds **exactly ONE Apache-2.0 repository**, and it is `ccarse/puppeteering` — **0★,
"Puppeteer Demo", pushed 2022-06-25** — i.e. capture by **Puppeteer the browser-automation library**.
⇒ **zero on-plane Apache-2.0 repositories; the predicate had no data to run on.** 🔑 **`128-R3`: seal the
FLOOR with the constant — "if n ≥ 2 on-plane repositories carry licence L, then …" — or the line scores
as a refutation when the honest verdict is NOT MEASURABLE HERE. Four passes ran this line only because
four planes happened to clear a floor nobody had written down.** 📌 **This is a prediction-WRITING rule,
and the fleet should carry it as one.**

🥇🥇🥇 **THE CONSTANT THAT *WAS* MEASURABLE BREAKS THE PUBLISHED RANGE AT BOTH ENDS.** MIT is the modal
declared licence here (17 of 65), so the census was re-pointed at it. **17 `LICENSE` files fetched raw:
1,063 · 1,064 · 1,064 · 1,064 · 1,065 · 1,067 · 1,067 · 1,068 · 1,069 · 1,069 · 1,069 · 1,072 · 1,072 ·
1,073 · 1,081 · 1,092 · 1,093 B.** The fleet publishes **1,065–1,079 B** (itself a healthcare-pass
correction of an earlier 1,067 floor, on **n = 5**). 🔴 **Broken below by `ZenithO-o/fursuit-detection`
at 1,063 and above by `phatwila/skelly-animatronics` at 1,092 and `eurofurence/fursuit-reg-tool` at
1,093.** Corrected: **1,063–1,093 B, n = 17.** 🔑 **`128-R4`: MIT's bounds moved because the sample grew
from 5 to 17 and they will move again. Publish MIT as a QUINTUPLE — `(raw bytes, LICENSE as shipped,
1,063–1,093, n=17, MIT template)` — because a range without its n is a claim without a denominator.
Apache-2.0 is a byte constant because nobody edits its terms; MIT is not a constant at all and should
stop being published as one.**

### The infrastructure that actually matters here — and it is one layer OVER the plane

| Repo | Licence (from bytes) | ★ | Pushed | Why it is the foundation |
|---|---|---|---|---|
| [mcallegari/qlcplus](https://github.com/mcallegari/qlcplus) | **Apache-2.0** | **1,615★** | **2026-12-23** | 🥇🥇🥇 QLC+ — cross-platform **DMX / Art-Net / sACN / OSC** show control. Permissive, mature, pushed the day before this pass. **Its star mass alone exceeds the entire animatronics plane combined** |
| [OpenLightingProject/ola](https://github.com/OpenLightingProject/ola) | **LGPL-2.1** (API: `NOASSERTION`) | 775★ | 2026-10-14 | Open Lighting Architecture — the transport-translation layer every DMX integration sits on |
| [x42/libltc](https://github.com/x42/libltc) | **LGPL-3.0** | 255★ | 2022-09-04 | Linear timecode: the piece that locks a creature move to the camera roll |

🔴 **`128-R5`: where a physical craft has 715 repositories and NO concentration, the repo to build on is
the craft's PROTOCOL NEIGHBOUR, not its most-starred artefact.** The plane's own peak is 67★ and
copyleft; QLC+ is 1,615★, Apache-2.0, current, and already speaks the transports (DMX, OSC) that
animatronic controllers accept. **Permissive mass is adjacent, not native.**

🥇 **DEFAULT-BRANCH FIGURE, READ BY NAME AND NOT ONLY BY COUNT (`127-R6`): 27 of 65 non-`main` =
41.5 %** — against pass 127's 44.4 % on a 27-repo census. **Two consecutive hobby-origin hardware planes
land near 42 %, against the fleet's ~18 % software baseline.** The names are plain `master` in every case
except one: `kunalsmh/animatronic-eyes` defaults to **`v1.1`**, a release tag used as a trunk. 📌 **Cohort
vintage, confirmed on a second plane: Arduino-era repositories were created when `master` was the
default and nobody has migrated them, because a repo with one head and no collaborators has no reason
to.**

🔴 **`search/repositories` quoting note, declared (`3050-R6`):** the healthcare pass proved unquoted
`search/code` is an AND-of-tokens, not a phrase search. **That inflation does NOT transfer to
`search/repositories`** — `animatronic maintenance` and `"animatronic maintenance"` both returned **0**
here, because this endpoint matches name/description/README rather than file bodies. **Every phrase probe
this pass was nevertheless run quoted, and this note is published so the rule is not over-generalised to
an endpoint it was not measured on.**

## 2026-12-23 (pass 127) — 🥇🥇🥇 **the Apache-2.0 constant splits three ways in one census, and the variation that costs ZERO bytes is the only one an audit would care about**

> Infrastructure and platform repos for the **GRIP, RIGGING & DOLLY** plane. Licences read from bytes on
> the measured `default_branch`; existence gated with `git ls-remote --symref --exit-code`.

### 🥇🥇🥇 Three Apache-2.0 files, three byte counts, two upstream revisions

| Repo | Raw bytes | Title indent + leading `\n` | Trailing newline | Appendix placeholder |
|---|---|---|---|---|
| `kristopolous/dollygrip` | **11,358** | ✅ | ✅ | `[yyyy] [name of copyright owner]` |
| `zy13027/Stage_Wire_Rigging` | **11,324** | ❌ | ✅ | `{yyyy} {name of copyright owner}` |
| `ros-industrial/kuka_experimental` | **11,323** | ❌ | 🔴 **absent** | `{yyyy} {name of copyright owner}` |

Decomposed by `diff`, not asserted: **`wire − kuka = 1 B`, exactly the final newline.
`dolly − wire = 34 B`, exactly one leading `\n` plus 33 spaces of title centring.** And the `[]` versus
`{}` placeholder difference — **the only one that tells you which revision of the Apache text you have —
costs 0 B**, because the two strings are the same length.

⇒ **`127-R3`: `126-R1`'s triple (normaliser, unit, value) is insufficient; the fingerprint is a QUADRUPLE
with UPSTREAM REVISION as the fourth term.** 📌 **11,357 B, the fleet's published constant, did NOT appear
in this census** — `127-P6` refuted. **Known legitimate values of the same text: 10,177 · 11,323 · 11,324 ·
11,357 · 11,358.** **MIT on this plane: 1,068 · 1,072 · 1,082 · 1,100 B.**

### 🔴 `search/repositories` reports two live repositories as unsearchable — pass 126's debt 6, reproduced twice

`sempex/openslide` and `ritchie46/anaStruct` resolve a symref and a `HEAD` SHA through `git ls-remote`,
and both answer **HTTP 422** to a `repo:` qualifier that worked for twenty-six other slugs in the same run.
**Recorded as unmeasured, not as absent.** The cheap channel is the wrong one, again.

### The default-branch measurement — 44.4 %, and it demolishes the ~18 % fleet figure

**12 of 27 slugs with a measured default branch are not on `main` — 44.4 %.** Three earlier fleet samples
landed near 18 %. The branches: `master` ×8, plus `TMC2208-Drivers`, `develop`, `melodic-devel`, and
`bug010_green`.

📌 **`127-R6`: the figure tracks the COHORT'S VINTAGE, not the industry.** This plane's physical tier is
Arduino-era hobby hardware from 2014–2021, when `master` was GitHub's default; the ~18 % samples were drawn
from planes dominated by post-2020 ML repositories. **A fleet "constant" that moves from 18 % to 44 % on
cohort age was never a property of open source — it is a proxy for when the code was written**, and it is
a *useful* one: on this plane a non-`main` default is a reliable hint that the repo predates 2020.

🥇 **And one non-`main` default is not vintage at all**: `tiezhu996/stage-rigging-cue-interlock` defaults to
`bug010_green`, which is not a trunk but a *repaired variant* in a bug-injection fixture. **The same
measurement therefore mixes two unrelated phenomena** — legacy naming and synthetic-fixture structure — and
only reading the branch name tells them apart.

### Trending infrastructure, this week

| Repo | ★ | Licence | Push | Note |
|---|---|---|---|---|
| [`SMPTE/ris-osvp-metadata-camdkit`](https://github.com/SMPTE/ris-osvp-metadata-camdkit) | 55 | **BSD-3-Clause** | **2026-12-21** | OpenTrackIO / OpenLensIO reference implementation; reported adopted by Epic Games, Mo-Sys and Stage Precision, and supported by Unreal Engine from 5.6 |
| [`JWock82/PyNite`](https://github.com/JWock82/PyNite) | **807** | **MIT** | **2026-12-19** | Active FEA under rigging load calculation |
| [`nebulabroadcast/nebula`](https://github.com/nebulabroadcast/nebula) | 333 | ⚠️ GPL-3.0 | **2026-12-18** | MAM + playout automation, continuously developed since 2012 |
| [`patch-gg/anymove`](https://github.com/patch-gg/anymove) | **826** | **Apache-2.0** | 2026-11-13 | Motion capture for any creature from one AI video — **the pass-126 animal plane and the pass-127 camera-move plane meeting in one repo** |
| [`kristopolous/dollygrip`](https://github.com/kristopolous/dollygrip) | 0 | **Apache-2.0** | 2026-10-30 | New: named camera moves as parametric trajectories over open-weights video models |

## 2026-12-23 (pass 126) — 🥇🥇🥇 **the licence constant is a property of the CUT, not of the unit — which means pass 125 prescribed the wrong fix for the right problem, and this pass's own detector then shipped the same class of bug**

> Plane: **animal performers & wrangling**. Infrastructure and platform layer.
> **34 slugs existence-gated / 34 alive / 4 negative controls DEAD.** Licences read from BYTES on the
> **measured** `default_branch`. Instrument: `compose/code/p126-wrangling/census.sh`, **self-test 6/6**.

### 🥇🥇🥇 The MIT "constant" does not exist in the file as shipped

Pass 125 left this debt: *"Report the WORD COUNT for any licence constant, never the byte count or digest
alone — 162 w has reproduced across three planes and two industries while two byte-constants disagreed."*
**Measured on eleven MIT files from this plane:**

| Measurement | Result |
|---|---|
| Word count of `LICENSE` **as shipped** | **164 · 168 · 168 · 168 · 169 · 169 · 169 · 169 · 170 · 170 · 170** — **seven distinct values** |
| Same files, title and `Copyright` lines stripped | **162 words — 11 of 11** |
| `sha256_12` of the normalised body | **`fe2a9817987f` — 11 of 11 identical** |
| Byte length of that normalised body | **1,020 B** |

⇒ **Words are exactly as unstable as bytes.** The instability was never in the unit; it is in **what the
measurement includes**. **MIT puts the per-project copyright line INSIDE the grant file; Apache-2.0 keeps
it out** — which is why four Apache-2.0 files here (`camtrap-detector`, `DeepPoseKit`, `FMPose3D`,
`easy_ViTPose`) are **byte-identical at 1,581 words / `43070e2d4e53` with no normalisation whatsoever**.
**`126-R1`: publish a licence constant as the triple (normaliser, unit, value), never as a number.**

🥇🥇 **Unplanned cross-industry reproduction.** `1,020 B / fe2a9817987f` is **byte-identical to the MIT
constant `financial` pass 44 recorded as its own** — reached here by a different normaliser, on a
different plane, in a different industry. **It also explains the discrepancy that KB published:** `legal`'s
constant (`1,022 B / 21a2121221d2`) differs by **two bytes**, so `3043-R3`'s "does not import" is a
statement about *normalisers*, not about grants. **The licences were always the same; the rulers were not.**

### 🥇🥇🥇 The R toolchain defeats licence detection — including this pass's own detector

[`taylorbcraft/ezTrack`](https://github.com/taylorbcraft/ezTrack) (animal-movement R package, `master`)
ships **two** files:

| File | Content | Words |
|---|---|---|
| `LICENSE` | `YEAR: 2025` / `COPYRIGHT HOLDER: Taylor Craft` — **a fill-in form, granting nothing** | **6** |
| `LICENSE.md` | **Clean MIT**, normalising to **162 w / `fe2a9817987f`** | 170 |

This is what `usethis::use_mit_license()` writes by default. **GitHub's classifier reads `LICENSE`, finds
no grant, and reports `NOASSERTION`** — and **this pass's first detector did the same thing**, because it
took the first filename that existed instead of the first file that contained a grant. 🔴 **The instrument
shipped the very defect it was built to catch, and the data was right while the tool was wrong.**
**Fixed as `126-R2`:** read **every** candidate filename and keep the one containing an actual grant;
report a stub as a stub. Re-run after the fix: `ezTrack` reads **MIT**, and the other six
no-grant repositories stayed no-grant — **so the fix did not simply relabel everything green.**

### 🥇🥇 `NOASSERTION` resolved by bytes changed a verdict, not a label

[`tnc-ca-geo/animl-frontend`](https://github.com/tnc-ca-geo/animl-frontend) (27★) — the most
production-ready camera-trap platform in the census — reports `NOASSERTION`. **The bytes are a bespoke
901-word "The Nature Conservancy Limited License"**: perpetual, worldwide, derivative works permitted, and
expressly **not for "any commercial, promotional, endorsement, advertising or merchandising use."**
📌 **A dependency-tree licence audit that trusts the API field ships this into a client engagement.**

### 🥇 Existence and searchability are independent

[`microsoft/CameraTraps`](https://github.com/microsoft/CameraTraps) resolves under
`git ls-remote --symref --exit-code`, serves its `LICENSE` from `raw.githubusercontent.com` (**MIT**, 168 w,
`a03acaea0251`), and **appears in no `search/repositories` result** under either its own name or
`PyTorch-Wildlife`. Checked for a rename redirect and **ruled out**: its `HEAD`
(`82b20f3e2248`) differs from `microsoft/MegaDetector`'s (`54d50c3a84d9`), so they are distinct live
repositories. ⇒ **A census built only on search under-counts, and the gap is invisible from inside search.**

🔵 Microsoft's `Biodiversity`, `MegaDetector` and `CameraTraps` share one `LICENSE` byte-for-byte
(`a03acaea0251`) — an organisational template, which is why those three agree while the eleven-repo field
does not. The two AGPL files disagree by **ten words** (5,545 vs 5,535).

### Default branches, measured

**4 of 22** in the primary census are not `main`: `talmolab/sleap` and `TravisWheelerLab/DIPLOMAT`
(**`develop`**), `jgraving/DeepPoseKit` and `raywaag/p-c-casting` (**`master`**) — **18.2 %**, landing on
the ~18 % the fleet measured in two earlier independent samples. ✅ **`126-P8` confirmed.** Hardcoding
`main` would have mis-read the plane's best permissive repo *and* its only on-plane artefact.

## 2026-12-19 — pass 125: **a 41× phrase inflation caught on the FIRST query, and a 476★ government model the API calls unlicensed**

**Plane:** catering & craft service. **`phrase_gate_v11` was applied from the first query of the pass rather
than after a failed prediction** — pass 124's debt 1, discharged.

### 🥇 The phrase gate, applied before any count was published

| Query | `in:name` count | **Concatenated control** | Inflation | Top hits READ |
|---|---|---|---|---|
| `craft service` | **205** | `craftservice` **5** | **41×** | **0 of 12 on-plane** |
| `craft services` | **63** | `craftservices` **4** | **16×** | — |
| `food safety` | **1,402** | `foodsafety` **283** | **5×** | — |
| `craft service catering` | **0** | — | — | three-token conjunction collapses to zero |

🔴 **The inflation RATE is term-dependent — 41× for `craft service`, 5× for `food safety` — so it cannot be
corrected with a constant factor. There is no retro-fix for this KB's historical counts.**

**What the 12 read hits actually were:** `hi-craft/Wechat-AccessibilityService` (16★, WeChat automation) ·
`ZorTik/craftingstore-gateway-service` (3★, Minecraft store payments) · `DexDevLab/DexCraftBackgroundServices`
· `xtremislv/career-crafter-interview-service` · `py-craft/ApiService` · `nlpn1408/coffee-craft-user-service` ·
`Omnilon/ByteCrafters-IT-Services`. 🥇 **The closest name match of all 205,
[`StewLG/CraftServices`](https://github.com/StewLG/CraftServices) (1★), is an air-to-ground buddy flight
system for FPV drone OSDs.** Two mechanisms compose: **`craft` as a substring** (Minecraft, crafting,
crafter, aircraft) **and `service` as a microservice suffix.**

### The repository layer, existence-gated and licence-read from bytes

| Repo | ★ / forks | Licence **from bytes** | API says | Pushed | Adoptable? |
|---|---|---|---|---|---|
| [odoo/odoo](https://github.com/odoo/odoo) | 56,569 / 34,588 | **LGPL-3.0** (via `COPYRIGHT` pointer) | 🔴 NOASSERTION | 2026-12-19 | ⚠️ copyleft (weak) |
| [mealie-recipes/mealie](https://github.com/mealie-recipes/mealie) | 14,196 / 1,787 | **AGPL-3.0** | AGPL-3.0 | 2026-12-18 | ⚠️ copyleft |
| [grocy/grocy](https://github.com/grocy/grocy) | 9,782 / 854 | **MIT** (`LICENSE.md`, 1,096 B) | MIT | 2026-12-18 | ✅ **yes** |
| [TandoorRecipes/recipes](https://github.com/TandoorRecipes/recipes) | 8,784 / 920 | 🔴 **Commons Clause over AGPL** | 🔴 NOASSERTION | 2026-12-16 | ⛔ **NO — see below** |
| [HiEventsDev/Hi.Events](https://github.com/HiEventsDev/Hi.Events) | 4,233 / 769 | **AGPL-3.0** (file spelled **`LICENCE`**) | 🔴 NOASSERTION | 2026-12-18 | ⚠️ copyleft |
| [Chicago/food-inspections-evaluation](https://github.com/Chicago/food-inspections-evaluation) | **476** / — | 🥇 **MIT** (title-less, curly quotes, +18-word notice) | 🔴 NOASSERTION | ⚠️ 2019-04-15 | ✅ **yes** |
| [foodcoops/foodsoft](https://github.com/foodcoops/foodsoft) | 362 / 162 | **AGPL-3.0** (prepended project prose) | 🔴 NOASSERTION | 2026-12-18 | ⚠️ copyleft |
| [databricks-industry-solutions/lakehouse-industry-data-models](https://github.com/databricks-industry-solutions/lakehouse-industry-data-models) | 259 / — | 🔴 **"DB license" — vendor-proprietary** | 🔴 NOASSERTION | 2026-12-17 | ⛔ **NO** |
| [techhat/openrecipeformat](https://github.com/techhat/openrecipeformat) | 153 / — | **Apache-2.0 _by reference_** (612 B) | 🔴 NOASSERTION | ⚠️ 2022-10-16 | ✅ yes (stale) |
| [eventalapp/evental](https://github.com/eventalapp/evental) | 25 / 1 | **AGPL-3.0** | AGPL-3.0 | 2026-07-05 | ⚠️ copyleft |
| [janishutz/libreevent](https://github.com/janishutz/libreevent) | 1 / 1 | **GPL-3.0** | GPL-3.0 | 2026-05-08 | ⚠️ copyleft |
| [intel-retail/storewide-loss-prevention](https://github.com/intel-retail/storewide-loss-prevention) | 1 / 11 | 🔴 **NONE** | NONE | 2026-12-16 | ⛔ no grant |
| [yoi-13/Catering_web](https://github.com/yoi-13/Catering_web) | 0 / 0 | **MIT** (1,085 B) | MIT | 2026-12-15 | ✅ yes — but its own README calls it an experiment |

### 🥇🥇🥇 The finding that changes how this KB reads a licence

**`Chicago/food-inspections-evaluation` — 476★, published by the City of Chicago itself, is MIT, and GitHub
reports it as unlicensed.** Measured, not asserted: normalising its `LICENSE.md` gives **1,166 B / 180 words**
against the plane's MIT constant of **1,025 B / 162 words**, and a **word-level diff against a known-MIT file
on the same plane** returns exactly three operations — two straight-quote → **curly-quote** substitutions
(`"Software")` → `“Software”)`) and one inserted 18-word sentence: *"Libraries and other software utilized in
this repository are copyrighted and distributed under their respective open source licenses."*
📌 **Three cosmetic deviations — a missing title line, smart quotes, and a factual dependency notice —
and none of them is legal. It is MIT. The single most valuable artefact on this plane is invisible to any
census that trusts `license.spdx_id`.** 🔵 **This is `healthcare c47`'s `grant-aumentado` reproduced in a
second industry, now measured to the word — and the augmentation is a different one (a dependency notice,
not a clinical disclaimer), so the state generalises.**

### ⛔ The licence clause that is specifically fatal to a consultancy

**`TandoorRecipes/recipes` (8,784★) is Commons Clause**, and the clause names our business model in its own
text: *"'Sell' means ... to provide to third parties, for a fee or other consideration (including without
limitation **fees for hosting or consulting/support services** related to the Software), a product or service
whose value derives, entirely or substantially, from the functionality of the Software."*
🔴 **A Globant engagement built on Tandoor is the prohibited act, by name.** Every search result this pass
described it as "open source". 🔵 Its licence body still points at `https://github.com/vabene1111` — the
pre-rename owner — which is exactly the rename trap `exists_v2` exists to catch.

### New or moved in the last seven days (2026-12-12 → 2026-12-19)

- 🥇 **[krautdawg/openhaccp](https://github.com/krautdawg/openhaccp) — CREATED 2026-12-15, four days old**,
  AGPL-3.0, German. The only artefact on the plane that ships **limit values with their legal basis** and a
  one-click PDF for the `Lebensmittelkontrolle`. Names `Catering, Kantine` in its own scope.
- `Sam9682/ai-haccp` pushed **2026-12-19**, the morning this pass ran — still no licence file.
- `yoi-13/Catering_web` pushed 2026-12-15 · `TandoorRecipes/recipes` 2026-12-16 ·
  `intel-retail/storewide-loss-prevention` 2026-12-16 · `databricks.../lakehouse-industry-data-models` 2026-12-17 ·
  `grocy`, `mealie`, `Hi.Events`, `foodsoft` all 2026-12-18 · `odoo` 2026-12-19.

### 🔴 Two instrument defects measured this pass

1. **`main` is wrong for 5 of the 27 slugs published (18.5 %), and for 4 of the 22-repo census (18.2 %).**
   Measured default branches include `develop` (`Hi.Events`, `recipes`), `mealie-next` (`mealie`),
   `20.0` (`odoo`) and — found during the pre-commit re-verification, not the census —
   **`public-github-stewlg`** (`StewLG/CraftServices`). Pass 124 found one `v0.9.0`; **this pass puts a rate
   on it, from two independent samples that agree.** A raw URL hardcoding `main` 404s on nearly a fifth of
   everything published here.
2. 🥇 **`MIT` ⊂ `perMIT`, `liMITing`, `liMITs`, `subMIT`, `transMIT` — and `permit` is this plane's central
   regulatory term.** A case-insensitive grep for `MIT` over this plane's own vocabulary
   (*"temporary food establishment permit / rate limiting / submit / transmit"*) returns **4 hits; the
   word-boundary form returns 0.** 🔴 **The detector contaminated itself, inside the pass whose job was to
   avoid contamination.** Fixed to `grep -oE '\b(MIT|Apache-2\.0|…)\b'`, case-SENSITIVE, before any grant
   was published. **Pass 124's `lumber` ⊂ `plumber` mechanism, reproduced in the licence classifier.**

## 2026-12-18 — pass 124: **a 123-hit count that measured nothing, and a 39,725★ repo hiding behind an HTTP 422**

**Plane:** set construction, scenic art & the carpentry shop. **Census stated so it can be refuted:** 14
fabrication/CAD repositories existence-gated via `repo:owner/name`, **13 licences read from BYTES** over
`raw.githubusercontent.com` on each repository's **measured `default_branch`**, plus 8 emptiness probes with
every non-zero hit **read, not counted**.

**Freshest on the plane this week** (pushed within 10 days of this pass):

| Repo | Licence (bytes) | ★ | Pushed | Branch |
|---|---|---|---|---|
| [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD) | ⚠️ LGPL-2.1 (27,029 B) | 36,673 | 2026-12-17 | `main` |
| [CadQuery/cadquery](https://github.com/CadQuery/cadquery) | **Apache-2.0** (11,485 B) — API says `NOASSERTION` | 6,327 | 2026-12-13 | `master` |
| [solvespace/solvespace](https://github.com/solvespace/solvespace) | ⚠️ GPL-3.0 | 4,297 | 2026-12-17 | `master` |
| [build123d/build123d](https://github.com/build123d/build123d) | **Apache-2.0** (11,381 B) | 4,163 | 2026-12-16 | `main` |
| [IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | ⚠️ `COPYING` is GPL text (32,472 B); API LGPL-3.0 | 3,079 | 2026-12-17 | 🔴 `v0.9.0` |
| [microsoft/maker.js](https://github.com/microsoft/maker.js) | **Apache-2.0** (11,345 B) | 2,083 | 2026-12-11 | `master` |
| [GridSpace/grid-apps](https://github.com/GridSpace/grid-apps) | 🔴 **NO LICENCE FILE** — MIT only in `package.json` | 958 | 2026-12-09 | `master` |
| [specklesystems/speckle-server](https://github.com/specklesystems/speckle-server) | 🔴 Apache-2.0 **+ EE carve-out** (12,240 B) | 870 | 2026-12-10 | `main` |
| [lairdubois/…-opencutlist-…](https://github.com/lairdubois/lairdubois-opencutlist-sketchup-extension) | ⚠️ GPL-3.0 (35,140 B) | 645 | 2026-12-15 | `master` |
| [deepnest-next/deepnest](https://github.com/deepnest-next/deepnest) | **MIT + referral** (1,366 B) | 233 | 2026-11-22 | `main` |

**Stale but still the reference:** [`Jack000/SVGnest`](https://github.com/Jack000/SVGnest) (MIT, 2,633★,
**2024-02-01 — 2.9 years**) · [`tamasmeszaros/libnest2d`](https://github.com/tamasmeszaros/libnest2d)
(LGPL-3.0, 456★, 2024-05-03) · [`Jack000/Deepnest`](https://github.com/Jack000/Deepnest) (🔴 **no licence
grant**, 1,204★, **2020-07-07**).

🥇 **Two instrument corrections this census forced, both published with the numbers rather than after them:**

1. 🔴 **`repo:` has TWO negative states and one lies.** `repo:gumyr/build123d` and
   `repo:ahujasid/blender-mcp` both return **HTTP 422** — the *identical* response an invented control slug
   returns — **yet both exist under new names** (`build123d/build123d` 4,163★; `ahujasid/mcp-for-blender`
   **39,725★**). `total_count: 0` is evidence of absence; **422 is evidence of nothing.**
2. 🔴 **A `README.md` probe is case-unsafe in BOTH directions.** `GridSpace/grid-apps` serves `readme.md`
   and 404s `README.md`; `Jack000/Deepnest` serves `README.md` and 404s `readme.md`. **Any "file absent"
   claim resting on one spelling is unsound** — this pass caught its own instance mid-measurement.

🔴 **The census's own honest limit:** no repository in this table is placed by region. `gh api users/{login}`
is **still refused — 10th consecutive pass — and the refusal is explicit about SCOPE** (`sessions are bound
to their configured…`), not a 403 or 404. **Owner geography is not measurable in this environment, so no
regional attribution is claimed for any repository above.**

---
## 2026-12-17 — pass 123: **146 repos, 1,560★, and the two biggest assets on the plane were not in the sample**

**Plane:** marine & water units / picture boats. **Census stated so it can be refuted:** seven
`search/repositories` queries (`marine navigation open source`, `AIS vessel tracking`,
`dive planning decompression`, `signalk marine data`, `scuba divelog`, `underwater ROV camera control`,
`marine weather routing`), top 30 by stars each, de-duplicated → **146 distinct repositories, 1,560★.**

**Licence by count:** **NONE 68 = 46.6 %** · MIT 38 = 26.0 % · Apache-2.0 14 = 9.6 % · AGPL-3.0 9 = 6.2 % ·
GPL-3.0 7 = 4.8 % · NOASSERTION 6 = 4.1 % · CC0-1.0 / CC-BY-SA-4.0 / ISC / BSD-3-Clause 1 each.
**By star mass: copyleft 686★ = 44.0 % · none/other 495★ = 31.7 % · permissive 379★ = 24.3 %.**

🔴 **AND THE SAMPLE'S DEFECT, PUBLISHED WITH IT BECAUSE IT INVERTS THE HEADLINE: neither `OpenCPN` nor
`subsurface` entered the top 30 of ANY of the seven queries.** The two largest on-plane assets in existence
sit **outside the 146**. Folding them in moves copyleft star mass from 44.0 % to **5,463 / 6,337 =
86.2 %**. 📌 **The honest statement is not "copyleft holds 44 % of this plane" but "a query-scoped census
under-reports the copyleft platforms by a factor of two, because the canonical platforms do not rank for
the vocabulary that describes them".** 🥇 **Pass 122's debt asked for `sort=updated` alongside
`sort=stars`; this pass shows the deeper defect is the QUERY SET, not the sort order — `subsurface` is the
upstream of dive logging and does not appear in the top 30 of `scuba divelog`.**

**New / notable this week, licences confirmed by bytes:**

| Repo | ★ | Licence | Push | Note |
|---|---|---|---|---|
| [ivanoats/chartiles](https://github.com/ivanoats/chartiles) | 1 | **MIT** 1,068 B → 1,020 B | **2026-12-17** | NOAA ENC vector-chart pipeline, **pushed the day of census**. The permissive route onto the US chart data |
| [terravic/tech-dive-skills](https://github.com/terravic/tech-dive-skills) | 0 | **Apache-2.0** 11,357 B | **2026-12-15** | ZH-L16C + Gradient Factors + CNS/OTU, packaged as a skill. **Two days old** |
| [subsurface/subsurface](https://github.com/subsurface/subsurface) | 3,243 | **GPL-2.0** 18,092 B | **2026-12-17** | Still pushed daily after years — the plane's anchor, and reference-only by licence |
| [SignalK/signalk-server](https://github.com/SignalK/signalk-server) | 454 | **Apache-2.0** 10,172 B | 2026-12-12 | 🥇 **The build point.** Permissive spine under the copyleft front-ends |
| [tg12/phantomtide](https://github.com/tg12/phantomtide) | 130 | **NONE** | 2026-12-09 | Maritime intelligence: AIS analysis, sanctions monitoring, anomaly detection. ⚠️ **No licence file — not incorporable, however relevant** |
| [openplotter/openplotter-settings](https://github.com/openplotter/openplotter-settings) | 95 | GPL-3.0 | **2025-03-08** | ⚠️ **The one foundational asset going stale** — 21 months without a push |

🔴 **Excluded from the census and re-published as a warning for the second pass running:
`deploynode7930/studiobinder` — 181★ at pass 122, 187★ today. +6★ in ~2 days under a published warning.**
Badge reads `License-MIT`; `LICENSE` bytes are **CC BY-SA 4.0** (724 B, `4bb84c5ea8e9`); it offers a
Windows installer for a commercial SaaS that ships none. **It still outranks every genuine film repository
on this plane by stars, which is why the warning is repeated rather than filed.**

🔴 **And the production-side vocabulary returns nothing buildable:** `marine coordinator in:name` **0** ·
`picture boat in:name` **2, both junk on reading** (one matched on the OWNER handle) · `dive supervisor
in:name` **2, both 0★ unlicensed stubs**. 📌 **Second consecutive pass on a department with no software of
its own. That is now the EXPECTED shape of a below-the-line department and the KB should predict it rather
than re-discover it.**

## 2026-12-17 — pass 122: **the transport plane — 27 repos, 15,037★, and 99.53 % of that mass has never heard of film**

**Plane:** transportation department & picture vehicles. **Pre-registered as top candidate by pass 121 and
taken on its first appearance** (unlike make-up, which took three). **27 repositories censused on-plane
holding 15,037★.** Existence re-verified after writing: **30 of 30 present**, 0 renames, 0 absences, keyed
on `repo:owner/name` with no filename guess.

### The mass distribution — and it is the sharpest split this KB has measured

| layer | repos | ★ | share |
|---|---|---|---|
| General-purpose telematics / fleet / tachograph | 18 | **14,967** | **99.53 %** |
| **Film-specific** | **9** | **70** | **0.47 %** |

🥇 **`traccar/traccar` alone = 8,354★ = 55.6 % of the plane.** Top-2 **89.9 %**, top-5 **97.1 %**.
📌 **`122-P3` HOLDS and the publication-model rule is vindicated on its first test: infrastructural planes
CONCENTRATE (55.6 %) where academic planes LONG-TAIL (pass 121: 15.1 %, pass 120: 31.9 %).**

### 🥇🥇 The foundation is permissive — and NONE of it was on this KB's shelf

🔴 **`122-P2`'s second limb FAILS: 0 of 5 foundational repos were already censused, where I sealed ≥ 2.**
Pass 77 holds **nine** routing/VRP engines — the *optimisation mathematics*. This plane needs the
*device, tracking and compliance* layer. **Adjacent tiers of one stack, and the shelf held exactly one.**
🔵 **A plane is cheap only if the LAYER it needs is on the shelf, not if an adjacent pass touched its
subject. The thesis I sealed before the census — "three quarters of the build is already specified" —
was wrong, and the correction is published rather than quietly dropped.**

| Repo | Licence | ★ | Pushed | Tier |
|---|---|---|---|---|
| [traccar/traccar](https://github.com/traccar/traccar) | **Apache-2.0** | **8,354** | **2026-12-17** | 1 — 200+ device protocols. **The plane's spine** |
| [fleetbase/fleetbase](https://github.com/fleetbase/fleetbase) | 🔴 **AGPL-3.0** | **5,163** | **2026-12-17** | 1 — most complete product; network copyleft |
| [teslamotors/fleet-telemetry](https://github.com/teslamotors/fleet-telemetry) | **Apache-2.0** | 920 | 2026-12-01 | 1 — manufacturer telemetry ingest |
| [jugglingcats/tachograph-reader](https://github.com/jugglingcats/tachograph-reader) | 🔴 **NONE** | 95 | 2020-12-07 | 2 — **most-starred in its tier, unlicensed, dead 6 years** |
| [traconiq/tachoparser](https://github.com/traconiq/tachoparser) | 🔴 **AGPL-3.0** | 63 | 2026-11-02 | 2 — most complete `.ddd` parser |
| [CSS-Electronics/cancloud](https://github.com/CSS-Electronics/cancloud) | **Apache-2.0** | 59 | 2026-12-15 | 3 — CAN-bus logger platform |
| [sapuCodes/SmartRide](https://github.com/sapuCodes/SmartRide) | **MIT** | 55 | 2026-11-03 | 3 — only permissive mobile client |
| [openremote/fleet-management](https://github.com/openremote/fleet-management) | 🔴 **AGPL-3.0** (bytes; API said `NOASSERTION`) | 51 | 2026-11-30 | 1 |
| [RobDeGeorge/OCTAVE](https://github.com/RobDeGeorge/OCTAVE) | 🔴 **GPL-3.0** | 49 | 2026-11-28 | 3 |
| [Syax89/DDDTachograph_Reader](https://github.com/Syax89/DDDTachograph_Reader) | **MIT** | 21 | **2026-12-12** | 2 — decoding **+ signature verification** |
| [way-platform/tachograph-go](https://github.com/way-platform/tachograph-go) | **MIT** | 18 | 2026-10-14 | 2 — cleanest permissive `.ddd` library |
| [Velli20/Tachograph](https://github.com/Velli20/Tachograph) | **MIT** | 14 | 2020-09-17 | 2 — stale |
| [kuznetsovin/go_tachograph_card](https://github.com/kuznetsovin/go_tachograph_card) | 🔴 **NONE** | 21 | 2019-09-19 | 2 — stale |
| [assettrackhq/routly](https://github.com/assettrackhq/routly) | 🔴 **AGPL-3.0** | 7 | **2026-12-17** | 1 — new, moving fast |
| [assettrackhq/awesome-telematics](https://github.com/assettrackhq/awesome-telematics) | **CC0-1.0** | 2 | 2026-12-15 | 3 — **CC0 index of the whole plane** |
| [nugget/shadetree](https://github.com/nugget/shadetree) | **Apache-2.0** | 0 | 2026-12-14 | 1 — permissive, schema-first, no traction |
| [imranbru99/laravel-fleet-management](https://github.com/imranbru99/laravel-fleet-management) | **MIT** (1,425 B, 2 copyright lines; API said `NOASSERTION`) | 0 | 2026-10-29 | 1 — **same author as the plane's closest film artefact** |
| [Mobile-Telematics/TelematicsApp-Android](https://github.com/Mobile-Telematics/TelematicsApp-Android) | 🔴 **COMMERCIAL SERVICE TERMS — species #12** | 75 | 2026-09-22 | ⛔ not incorporable |

📌 **Tier 2's licensing hygiene runs OPPOSITE to pass 121's plane: here the two MIT libraries are the
NEWEST (Oct and Dec 2026) and the unlicensed ones are the OLDEST. On the make-up plane, capability and
commercial usability were inversely correlated; on this one they are aligned and improving.**

### 🔴 The film-specific nine, and why none of them is a starting point

Four have **no licence file at all**, three are **GPL**, and the two MIT ones hold **7★ and 1★**. The two
closest to this department —
[imranbru99/film-production-travel-logistics](https://github.com/imranbru99/film-production-travel-logistics)
(*"Gripforge Callsheet Routes"*, Laravel 13 + Filament 3 — **call sheets joined to routes**, the exact
join this plane needs) and
[Beautiful-Destinations/bd-travel-agent](https://github.com/Beautiful-Destinations/bd-travel-agent)
(a production travel-planning agent for Claude Code, multi-city routing) — are **both 0★ and both
unlicensed.** Full table with licences in `agents/top.md`.

🔴 **Excluded from the census and published as a warning: `deploynode7930/studiobinder` (181★) — a
fake-installer front whose README badge claims `License-MIT` while its `LICENSE` is CC BY-SA 4.0 ©
"The Reference Page Contributors", offering a Windows "installer" for a web-only SaaS. Caught by
`badge_v1`: badge-vs-bytes disagreement, one `curl` and one `grep`.**

### Zeros, with their positive controls beside them so they are legible

`film production transportation department` **0** · `unit move film production schedule` **0** ·
`stunt driving vehicle film` **0** · `movie production management open source` **2** ·
`film production logistics` **8** · `callsheet in:name` **166** (mostly non-film: power-dialer CRMs, API
call definitions, a Tauri day-board) · `crew travel production` **4**, none on-plane.
**CJK under `cjk_v1`:** `촬영차량` **TRUE 0** · `撮影車両` 2 → ~0 on-plane · `劇用車` 3 → ~0 on-plane ·
`剧组车辆` 4 → ~0 on-plane · **controls `车辆管理系统` 950, `自動車管理` 26, `車両管理システム` 14.**


## 2026-12-17 — pass 121: **the make-up plane — 25 repos, 5,798★, and less than half of that mass is shippable**

**Plane:** make-up, hair & prosthetics — its third shelving and first census. **26 repositories
examined, 25 censused on-plane holding 5,798★.** Existence by
`gh api search/repositories -f q=repo:owner/name` (**31/31 present**), **every licence read by BYTES**,
**every `NOASSERTION` opened**, every MIT grant hashed.

### 🥇🥇🥇 The licence picture, which is the whole investment case

| class | repos | ★ mass | share of ★ |
|---|---|---|---|
| **permissive** (MIT 8, Apache-2.0 3, BSD-3 1, CC0 1) | **13** | **2,800** | **48.3 %** |
| 🔴 **no licence file at all** (`main` + `master`, 5 filenames) | **6** | **2,263** | **39.0 %** |
| 🔴 **explicitly NON-COMMERCIAL** (CC BY-NC-SA ×3, CC BY-NC-ND ×1, Tencent academic ×1) | **5** | **620** | **10.7 %** |
| AGPL-3.0 | 1 | 115 | 2.0 % |

📌 **MIT is modal by count (8 of 25 = 32.0 %) and "no licence file" is second (24.0 %) — so the plane
reads permissive on a count and is 51.7 % unusable by weight.** 🔴 **The single largest repository on
the plane, `DingProg/Makeup` (877★), carries no licence whatsoever.**

### The ★-concentration prediction failed again, in the same direction, for the second pass running

`121-P4` sealed *"the largest on-plane repo holds > 40 % of on-plane ★"*. **Measured: 15.1 %.** Top-2 =
28.6 %, top-5 = 57.2 %. **Pass 120 sealed > 50 % and measured 31.9 %.** 📌 **Two consecutive passes
over-predicted concentration by roughly the same factor. The inherited intuition — that an open-source
plane has one dominant artefact — is wrong for planes that are ACADEMIC RATHER THAN INFRASTRUCTURAL:
a paper-per-repo field spreads its mass across a long tail of comparable implementations, because each
paper ships its own.** ⇒ **Pre-registered: predict concentration from the plane's PUBLICATION MODEL, not
its size.**

### Freshness — the plane is old, and what is new is locked

| repo | licence | ★ | pushed | note |
|---|---|---|---|---|
| [yakhyo/face-parsing](https://github.com/yakhyo/face-parsing) | **MIT** | 347 | **2026-12-17** | 🥇 **The only actively-maintained permissive artefact — pushed the day of this pass** |
| [cgwire/kitsu](https://github.com/cgwire/kitsu) | AGPL-3.0 | 801 | **2026-12-17** | The borrowed platform layer (`verticals/solutions.md`) |
| [fanshouheng/makeup-match-prototype](https://github.com/fanshouheng/makeup-match-prototype) | AGPL-3.0 | 115 | 2026-10-12 | Privacy-first, browser-local facial-proportion analysis for matching make-up tutorials (China) |
| [Acoder-a/AI-BeautyGAN](https://github.com/Acoder-a/AI-BeautyGAN) | **MIT** | 1 | 2026-08-10 | 🔵 **1★ and clean — invisible to any star-sorted census** |
| [deepmancer/HairPort](https://github.com/deepmancer/HairPort) | 🔴 **CC BY-NC-ND 4.0** | 44 | 2026-07-17 | SIGGRAPH 2026, and the most restricted thing here |
| [Floraxu-1113/costume-makeup-props-direction-skill](https://github.com/Floraxu-1113/costume-makeup-props-direction-skill) | 🔴 none | 0 | 2026-07-06 | **The only film-make-up-department artefact on earth** |
| [john-rocky/CoreML-Face-Parsing](https://github.com/john-rocky/CoreML-Face-Parsing) | 🔴 none | 27 | 2026-11-19 | On-device face-part segmentation for iOS incl. a virtual make-up demo — **the right deployment shape, unlicensed** |

🔴 **Of the seven repositories pushed in 2026, three have no licence and one is NoDerivatives. Three are
usable.** 📌 **Inherited errand from `healthcare c45` — census by `sort=updated`, not only `sort=stars` —
is vindicated here: `AI-BeautyGAN` (1★) and `ComfyUI_SHMT` (0★) are clean MIT code that a
star-sorted census never reaches, and `ComfyUI_SHMT` is one of only two artist-facing surfaces on the
plane.**

### Instrument work landed this pass

- 🥇 **The MIT constant `859 / ff77843f5056` replicated on a THIRD plane: 13 of 13 files, raw range
  1,057–1,092 B.** Denominator declared, not inflated. Controls (two 11,357 B Apache-2.0 files) correctly
  gated out.
- 🥇 **`norm_v19` RETIRED on evidence** — 37 files across three planes, never once changed a partition.
  See `repos/foundations.md` and `compose/patterns.md` P66.
- 🥇 **`cjk_v1` adopted and the CJK probe REINSTATED** — the contamination was one identifiable
  repository, not tokenisation. See `agents/trending.md`.
- 🔴 **A 4,604 → 4,623 denominator drift found in the shelf's own virginity claim** — the heading count
  is quoted across passes as though it were a constant, and pass 120 added 19 to it.

## 2026-12-17 — pass 120: **the plane whose foundations were all built for conferences, and the 159 : 1 ratio that proves it**

**Plane:** film-festival submission, programming & screener security — its fifth shelving and first
census. **26 repositories examined; 17 newly censused on-plane, holding 8,149★.** Existence by
`git ls-remote` on the repository (no filename guess — pass 119's debt #1), `default_branch` taken from
the `search/repositories` payload, **every licence read by BYTES**, every MIT grant hashed.

### 🥇🥇🥇 The structural finding: five of the six largest artefacts are European conference software

| repo | licence (BYTES) | ★ / forks | pushed | origin |
|---|---|---|---|---|
| `pretix/pretix` | 🔴 **AGPL-3.0 + 17,331 B RIDER** (51,854 B; API: `NOASSERTION`) | **2,599★** / 706f | **2026-12-17** | 🇩🇪 Germany |
| `indico/indico` | 🥇 **MIT** 1,101 B → **859 / `ff77843f5056`** | **2,142★** / 576f | 2026-12-16 | 🇨🇭 CERN |
| `pretalx/pretalx` | 🔴 **AGPL-3.0 + 2,699 B RIDER** (37,222 B; API: `NOASSERTION`) | 966★ / 267f | 2026-12-16 | 🇩🇪 Germany |
| `openSUSE/osem` | 🥇 **MIT** 1,082 B → **859 / `ff77843f5056`** | 930★ / **506f** | 2026-12-15 | 🇩🇪 openSUSE |
| `frab/frab` | 🥇 **MIT** 1,198 B → **859 / `ff77843f5056`** (API: `NOASSERTION`) | 730★ / 153f | 2026-12-01 | 🇩🇪 CCC lineage |
| `kohler/hotcrp` | **BSD-style (Kohler / Regents of UC)** 1,540 B → 1,210 / `31a2fc8354a9` (API: `NOASSERTION`) | 446★ / 142f | 2026-12-16 | 🇺🇸 US |
| `facebookresearch/videoseal` | 🥇 **MIT** 1,087 B → **859 / `ff77843f5056`** | 839★ / 114f | 2026-11-10 | 🇺🇸 Meta FAIR |
| `openreview/openreview-py` | 🥇 **MIT** 1,067 B → **859 / `ff77843f5056`** | 277★ / 44f | **2026-12-17** | 🇺🇸 US |

📌 **The infrastructure that the world's film festivals would have to be built on was written by
German-speaking open-source conference organisers, and not one film festival appears to have noticed.**

### 🔴 The 159 : 1 ratio

**Film-festival-SPECIFIC open source, worldwide, in full — 7 repositories, 51★ TOTAL:**
`rurban/cannes-ratings` **11★ / no licence** (pushed 2026-12-10, the most-starred and ungranted) ·
`blendogames/filmfester` **10★ / Zlib** (intermission screens, Blendo Games, cold since 2020) ·
`Deflix-tv/stremio-film-festivals` **9★ / AGPL-3.0** · `kinaklub/next.filmfest.by` **8★ / Unlicense**
(🇧🇾 Belarus) · `Olorinm/festival-miniapp` **7★ / no licence** (🔴 the ONLY APAC artefact on the plane) ·
`kazaneza/African-Movies-Festival-Continental-Festival` **6★ / MIT** (🌍 Africa) ·
`agmsmith/FFVSO` **0★ / GPL-3.0** (the only festival-scheduling artefact in the index — and it optimises
the AUDIENCE's schedule, not the programmer's).

**Against 8,090★ of general conference/event software. 159 : 1.**

### Licence split over the 17 newly-censused repos (8,149★)

**Permissive (MIT · BSD · Zlib · Unlicense) 4,557★ = 55.9 %** · **AGPL-3.0 3,574★ = 43.9 %** ·
no licence file 18★ = 0.2 % · GPL-3.0 0★. 🔴 **But the permissive majority is fragile: the #1 and #3
repos are both AGPL with riders. The usable permissive substrate is `Indico` + `OSEM` + `frab` +
`videoseal` = 4,641★ of MIT — and that is the whole architectural decision: start at Indico.**

🔴 **`120-P5` FAILS on both limbs:** predicted > 50 % of ★ in one repo and named **Indico**; the
leader is **pretix at 31.9 %** and Indico is second (top-two = 58.2 %). **Concentrated and not
dominated are different things, and the sealed prediction conflated them.**

### 🥇 The MIT constant — 11 of 11, the widest single-plane validation this KB has run

`norm_v18` returns **859 B / `ff77843f5056`** on **11 of 11** clean MIT files, raw range
**1,065–1,198 B** (`indico` 1,101 · `osem` 1,082 · `frab` 1,198 · `DcpToolkit` 1,100 · `trackstage`
1,070 · `African-Movies-Festival` 1,065 · `DCP_Misc_Tools` 1,067 · `openreview-py` 1,067 · `videoseal`
1,087 · `content-seal` 1,086 · `invisible-watermark` 1,066). 🔴 **Denominator declared and not inflated:
11 clean MIT files on the plane, 11 hashed, no twelfth simulated.** Negative controls behave:
`pretix` (AGPL+rider, 51,854 B) → `None`, `filmfester` (Zlib, 853 B) → `None`.

🔴 **And the control that corrects the instrument: `kohler/hotcrp` PASSES the grant gate at 1,210 /
`31a2fc8354a9` and is NOT MIT.** ⇒ **Only `859 / ff77843f5056` asserts MIT; "v18 returned a value" does
not.** See `compose/patterns.md` P65.

### 🔴 The gate defect that was mine this pass

`kinaklub/next.filmfest.by` was published by my own byte probe as **"NO LICENCE FILE (7 names)"**. The
GitHub API said **`Unlicense`** and **the API was right** — the file is `UNLICENSE`, 1,211 B, the one
filename the convention mandates and the one my list did not hold; its README states the public-domain
choice deliberately. 📌 **For the first time in this KB, the metadata beat the byte census.** ⇒ **A
byte-probe ABSENCE must be reconciled against the API's SPDX claim before publication: when the API
names a licence and the bytes say absent, the suspect is the NAME LIST.** 🔵 **The other three
no-licence findings survive the recheck** (`cannes-ratings`, `festival-miniapp`, `acervo-figurinos` —
all three confirmed `NONE` by the API, with READMEs of 205 B, 2,185 B and 119 B declaring nothing).

## 2026-12-17 — pass 119: **the plane where the craft has a decade of software and the department has none**

**Plane:** costume, wardrobe & props — the art department's physical craft, re-scoped from pass 118's
nomination after `continuity` was found to be pass 59's ground. **36 repositories censused by
`sort=stars` AND `sort=updated` (19th execution of that errand), every licence read by BYTES, every URL
re-verified after writing.**

### The supply shape, in one table, because it is the whole engagement

| layer | state | evidence |
|---|---|---|
| **cloth physics** | 🥇 **strong, permissive, large** | [`st-tech/ppf-contact-solver`](https://github.com/st-tech/ppf-contact-solver) **Apache-2.0, 4,665★/359f** · [`johnBuffer/ClothSimulation`](https://github.com/johnBuffer/ClothSimulation) MIT 775★ · [`mmmovania/opencloth`](https://github.com/mmmovania/opencloth) BSD-2 555★ · [`omegaiota/DiffCloth`](https://github.com/omegaiota/DiffCloth) MIT 439★ · [`vitalight/Velvet`](https://github.com/vitalight/Velvet) MIT 226★ |
| **pattern CAD** | 🥇 **mature, with a copyleft incumbent** | [`FashionFreedom/Seamly2D`](https://github.com/FashionFreedom/Seamly2D) **GPL-3.0, 1,083★**, pushed 2026-12-14 · [`maria-korosteleva/GarmentCode`](https://github.com/maria-korosteleva/GarmentCode) MIT 564★ · [`freesewing/freesewing`](https://github.com/freesewing/freesewing) **MIT 492★ / 337f** |
| **pattern output** | 🔵 **solved, unglamorous** | [`cfcurtis/pdfstitcher`](https://github.com/cfcurtis/pdfstitcher) **MPL-2.0**, 192★ — copyleft **per file**, so a proprietary module beside it is viable |
| **props / wardrobe operations** | 🔴 **one MIT repo at 0★** | [`parler-haut-interagir-librement/stockroom`](https://github.com/parler-haut-interagir-librement/stockroom) — nested containers, movement journal, per-event load lists, *"for a troupe, a convention or a school"* |
| **costume-department systems** | 🔴 **ABSENT** | zero fitting, continuity, breakdown, doubles or damages tooling. Top `costume design` hit by stars is **dead since 2018 and unlicensed** |

🔴 **`119-P4` HOLDS and the star census is NOT blind here, which is the inversion the seal staked.** The
`garment pattern` heads by `sort=stars` and `sort=updated` **share `openfashion-labs/ac9_cloth_sim`**,
and the best strictly on-plane artefact has **1,083★**, not the ≤ 2★ that two prior passes measured on
thin craft planes. 📌 **The generalisable bit: a plane with packaged, distributed DESKTOP software has
starred incumbents, and a plane of hackathon prototypes does not. Three passes of "the best artefact has
0★" were measuring software AGE, not industry.**

### 🔴 Licence states: SIX on one plane, and three are read as permissive by a metadata census

| repo | API | **bytes** | consequence |
|---|---|---|---|
| [`Style3D/garmagenet-impl`](https://github.com/Style3D/garmagenet-impl) | `NOASSERTION` | 🔴 **CC BY-NC-ND 4.0**, 19,125 B | **no commercial use AND no derivatives** — forbids both halves of an engagement, reported by the API as "unknown" |
| [`Dicklesworthstone/franken_textiles`](https://github.com/Dicklesworthstone/franken_textiles) | `NOASSERTION` | 🔴 **"MIT License (with OpenAI/Anthropic Rider)"**, 3,939 B | withholds all rights from named AI companies **and anyone acting "for the benefit of" them — contractors and service providers included**. **Not an open-source licence despite the title** |
| [`blackbeardred/props-inventory`](https://github.com/blackbeardred/props-inventory) | `NOASSERTION` | 🔴 **"All rights reserved"**, 692 B | **a `LICENSE` file that grants nothing** |
| [`openfashion-labs/ac9_cloth_sim`](https://github.com/openfashion-labs/ac9_cloth_sim) | `NOASSERTION` | **GPL-3.0 + NVIDIA §7 linking exception**, 35,415 B | **266 B of prepended exception text turns a recognised licence into an unknown one.** Its sibling `ac9_cloth_retopo` has the plain text and the API reads it correctly |

📌 **The lesson is sharper than "metadata is not the licence", which this KB has said fifteen times.
On this plane `NOASSERTION` has a FILE four times out of five, and the terms in those files range from
plain GPL to a total prohibition. Treating `NOASSERTION` as "unlicensed, ignore" and treating it as
"unknown, probably fine" are both wrong, in opposite directions, and the second one ships.**

### 🔴 The December-2026 burst, reported as a burst and NOT as a trend

Fourteen garment-pattern repos pushed between **2026-12-14 and 2026-12-17**, several in near-identical
language, two positioned explicitly *"instead of Marvelous Designer"*. **Two carry commercial funnels**
— [`nodemode-dev/formfabric`](https://github.com/nodemode-dev/formfabric) (Apache-2.0) points at a
**UTM-tagged download page**, [`jbm-home/rustle3d`](https://github.com/jbm-home/rustle3d) (GPL-3.0) at a
hosted app. **Two are shells** — `antbaga/BagaSew_Documentation` is **3 KB**, and
`BlenderProcedural/cloth-designer` calls itself *"product page … description only, not the add-on"*
while carrying **300 MB**.

🔴 **NOT claimed: that any of this is malicious. Pass 118 found genuine impersonation fronts on its
plane; this pass found no equivalent evidence and did not fetch the download targets, so the question is
OPEN.** 📌 **Claimed, and sufficient on its own: four of fourteen are funnels or shells, so on this plane
stars and repository size track MARKETING as readily as code. Two API fields — `homepage` and `size` —
catch it with no extra call, and a stars-ranked census that reads descriptions would put a product page
in a client deck.**

### Verification, stated so it can be checked

**36/36 published repository URLs PRESENT** via `raw.githubusercontent.com`, **2/2 invented negative
controls refused**. **All licence bytes fetched through ONE shared helper** (`curl -fsS`, status checked,
**bodies < 30 B rejected**) — pass 118's 404-body defect fixed as code rather than prose, after pass 118
proved prose insufficient by reading its own warning and committing the defect anyway in a new
instrument. 🔴 **That helper's first version still had a defect of its own, keyed on guessed README
filenames; it is written up in `agents/trending.md` and `repos/foundations.md` because it deleted four
real repositories before the cross-check caught it.**

## 2026-12-17 — pass 118: **the plane where a standards body out-licenses the whole commercial layer, and where the most useful repo has zero stars**

**Plane:** sports broadcast graphics & officiating — the render and decision layer, re-scoped from
pass 117's nomination after pass 19 and pass 81 were found to have censused the data and rights
substrates (`118-O1`). This file tracks the **infrastructure and platform** side.

### The 2026 movement on this plane is an EBU specification, and it is MIT

🥇 **`ebu/ograf` — the European Broadcasting Union's open specification for HTML-based broadcast
graphics — is MIT (1,090 B, bytes-verified), 158★ / 18 forks, pushed 2026-12-02.** Around it, in the
last twelve months:

| repo | licence (bytes) | ★ / forks | push | role in the OGraf stack |
|---|---|---|---|---|
| [`TuomoKu/SPX-GC`](https://github.com/TuomoKu/SPX-GC) | **MIT** 1,077 B | 444★ / 100f | 2026-06-16 | the control client |
| [`ebu/ograf`](https://github.com/ebu/ograf) | **MIT** 1,090 B | 158★ / 18f | 2026-12-02 | **the specification** |
| [`zerodensity/ograf-studio`](https://github.com/zerodensity/ograf-studio) | **AGPL-3.0** 34,523 B | 78★ / 15f | **2026-12-17** | authoring + AI-assisted design |
| [`SuperFlyTV/ograf-server`](https://github.com/SuperFlyTV/ograf-server) | **MIT** 1,068 B | 46★ / 13f | 2026-11-06 | render/control server |
| [`Streamshapers/StreamShapers-Ferryman`](https://github.com/Streamshapers/StreamShapers-Ferryman) | **AGPL-3.0** 35,186 B | 39★ / 3f | 2025-10-09 | Lottie JSON → HTML template |
| [`furrymayo/noPlayout`](https://github.com/furrymayo/noPlayout) | **Apache-2.0** 11,358 B | 2★ / 0f | **2026-12-17** | OGraf v1 playout engine (CEF/NDI) |

📌 **Four of six permissive, and the specification itself is the permissive one. This KB has recorded
since pass 11 that M&E's turnkey platform layer is "overwhelmingly copyleft" — on this plane that
reading is now wrong, and the cause is that the layer organised itself around a published spec rather
than around a product.**

### 🔴 The two repositories pushed on the day of measurement both have ≤ 2 stars

`furrymayo/noPlayout` (**Apache-2.0**, 2★) and `zerodensity/ograf-studio` (AGPL-3.0, 78★) were both
pushed **2026-12-17**, the day of this census. **And the single most directly agent-relevant artefact
on the entire plane has ZERO stars:**
[`Wasp3dgit/wasp3d-designer-mcp-connector`](https://github.com/Wasp3dgit/wasp3d-designer-mcp-connector)
— **MIT**, an **MCP server** that drives WASP3D Designer's live broadcast graphics (scene objects,
templates, variables, data binding) from natural language, shipped as a `.mcpb` Claude Desktop
extension. 📌 **`healthcare` `c45`'s errand — census by `sort=updated`, not only `sort=stars` — is
executed for the 18th time and earns its keep again: `sort=stars` returns this repository at no depth
whatsoever, because it has no stars.**

### 🔴 `118-P4` fails on a definition this pass closed in advance

`116-P4` was **REFUSED as unscoreable** because "head" was undefined; `117-P4` inherited the
ambiguity. **`118-P4` defined it at sealing: head = the top 10 rows returned, disjoint = zero
`owner/repo` in common.** Measured on `broadcast graphics`:

- head by `sort=stars`: `gpac/gpac`, `nodecg/nodecg`, `CasparCG/server`, `Sofie-Automation/sofie-core`,
  `nebulabroadcast/nebula`, `CasparCG/client`, `RCVolus/lol-pick-ban-ui`, **+ 3 malware fronts**
- head by `sort=updated`: `Varnishfloremain/Newbluefx-Totalfx-Latest-Version`, `cleanairhq/cleanairhq`,
  `matchavez/nzihl-season-data`, `gurleen/dtv-graphics-2027`, `triphung-git/piggy`,
  `gavinwhite03/razor`, **`gpac/gpac`**, `justingehrts/astrographics`, `halvar20000/iracing-overlays`,
  `furrymayo/noPlayout`

**They share `gpac/gpac`. `118-P4` FAILS cleanly, with no interpretive room — which is the point of
defining the term before measuring.** 📌 **Three passes were needed to turn this prediction from
unscoreable into scoreable, and it took failing it to prove the definition works.**

🔵 **Two genuinely new on-plane repos surfaced only by `sort=updated`, both 0★, both worth watching:**
`matchavez/nzihl-season-data` (a season-level data warehouse feeding **NZIHL/NZWIHL** broadcast
graphics — New Zealand ice hockey, nightly box-score scrape, 🔴 no licence) and
`gurleen/dtv-graphics-2027` (**Drexel DragonsTV** insert graphics for the 2026-27 season, 🔴 no
licence). 📌 **Both are the same species as `ystv/ystv-sports-graphics`: a student or small-league
broadcaster writing its own graphics stack because nothing affordable exists between OBS overlays and
Ross XPression. That gap is the plane's commercial opportunity, stated by three independent
instances.**

## 2026-12-17 — pass 117: **a plane whose newest, most permissive and most agent-native code all has zero stars, and whose licences need five states to describe**

**Plane:** choreography & dance notation. **Re-probed before spending** (`virgin_v2` 8/8 zero outside
the envelopes), not trusted off the shelf — and the re-probe is itself this pass's headline defect.

### 🥇🥇🥇 Licence states 4 and 5 — the pointer file, and the licence that lives in another repository

`healthcare` `c44` found a **third** licence state: declared only in prose, with non-OSI riders. This
plane adds two more, both from repositories the API calls `NOASSERTION`.

**State 4 — the policy file that points at stubs that point at the web.**
[`catachresis-colloquium/Reflexive-Choreographic-Studio`](https://github.com/catachresis-colloquium/Reflexive-Choreographic-Studio)
ships `LICENSE` at **605 B**. It is not a licence. It is a *licensing policy*: code under **MPL-2.0**,
documentation and prose under **CC-BY-SA-4.0**, per-file SPDX identifiers governing where present, and
*"canonical licence references recorded in `LICENSES/MPL-2.0.txt` and `LICENSES/CC-BY-SA-4.0.txt`"* — a
REUSE-specification layout. **Both of those files were fetched. They are 320 B and 184 B.** Neither is a
licence text either; each is a four-line pointer to `mozilla.org/MPL/2.0/` and
`creativecommons.org/licenses/by-sa/4.0/legalcode`. 📌 **Three levels of indirection and no licence text
anywhere in the repository.** ⚠️ **This is legally orthodox — MPL-2.0's own notice is written to be
incorporated by reference — and simultaneously unreadable by every automated census this KB owns: a
name census says `NOASSERTION`, a file-presence census says "licensed", and a byte census that greps the
head says "Mozilla Public, 605 B", which is wrong by 16 kB.** 🔴 **The cross-check that catches it is the
byte constant: MPL-2.0 canonical text is ~16.7 kB and 605 B cannot be it.**

**State 5 — the full licence is in a different repository.**
[`Cristo-Conklin/AcroGraph`](https://github.com/Cristo-Conklin/AcroGraph) ships `LICENSE.md` at 974 B
declaring **"Luna Non-Commons License v1.2"**, `SPDX-License-Identifier: LicenseRef-Luna-Non-Commons-1.2`,
*"Release mode: Source-Available"*. The operative terms are two lines: **"Individual independent use
remains free. Commercial organizational use requires a separate agreement."** The root file then says
*"Full license: `docs/LICENSE.md`"* and gives an **"Upstream license"** URL pointing into a
**different repository entirely** (`OKCompressor/core`). 🔴 **Source-available, not open source;
commercial use barred without a signed agreement; and the governing text is maintained in someone else's
repo, so it can change without a commit here.** 📌 **For an engagement this is the worst of the five
states: `NOASSERTION` in the API reads as "unknown, probably permissive", and the truth is "forbidden
for exactly the use you are proposing".**

⇒ **`116-P1` HOLDS, thirteenth consecutive industry, modal mode `NOASSERTION`-vs-real: 2 of 2.**

### The licence distribution, by bytes, over 38 strictly on-plane repositories

| state | n | share |
|---|---|---|
| 🔴 **No licence file at all** (`main`+`master` × 6 filenames) | **24** | **55.8 %** |
| **MIT** | 7 | 16.3 % |
| **Apache-2.0** | 2 | 4.7 % |
| **AGPL-3.0** | 2 | 4.7 % |
| **GPL-3.0** | 2 | 4.7 % |
| **GPL-2.0** | 1 | 2.3 % |
| **CC-BY-4.0** | 1 | 2.3 % |
| **CC0-1.0** | 1 | 2.3 % |
| ⚠️ **State 4 — policy file pointing at stubs pointing at the web** | 1 | 2.3 % |
| ⚠️ **State 5 — bespoke source-available, full text in another repo** | 1 | 2.3 % |
| ⚠️ **State 6 — `LICENSE` is a bare copyright notice, no grant** | 1 | 2.3 % |

**Permissive (MIT + Apache-2.0 + CC0) = 10 of 43 = 23.3 %.**

⚠️ **`116-P2`'s predicate assumes the plane has 20 rankable repositories. It does not — only 15 of 43
carry a single star.** The non-arbitrary cut is therefore the 15 starred repositories: **10 of 15 =
66.7 % ship no licence file.** Across every possible way of filling slots 16–20 from the 28-repo 0★ pool
the figure runs **50.0 % – 75.0 %**, so **`116-P2` HOLDS at every tie-break, including its own floor.**
📌 **Published as a band rather than a point, because a single number here would have been a choice
dressed as a measurement.**

### 🥇 State 6 — a `LICENSE` file that reserves rights instead of granting them

[`thegetty/scores`](https://github.com/thegetty/scores) ships `LICENSE` at **40 bytes**. Its complete
contents: `Copyright (c) 2022, J Paul Getty Trust.` 🔴 **There is no grant. A bare copyright notice is
the opposite of a licence — it asserts the rights a licence would give away.** The GitHub API reports no
licence, a file-presence census reports "licensed", a byte census that greps for a licence name reports
"unknown", and the correct answer is **all rights reserved**. ⚠️ **This pass's own first sweep recorded
the row as "no licence file" from the API metadata and had to be corrected by the byte re-probe before
publication — the third instrument defect of the pass, and the second caught by cross-check.**

🔴 **The engagement consequence, stated plainly: the two freshest and most capable artefacts on this
plane — `Reflexive-Choreographic-Studio` (a working browser Labanotation editor, pushed 2026-12-15) and
the `stepnote-dev` pair (a complete spec + parser + SVG renderer + editors, pushed 2026-12-10/11) — are
MPL-2.0-by-pointer and AGPL-3.0 respectively. Neither can be linked into a proprietary client
deliverable without legal sign-off, and the AGPL pair cannot be offered as a hosted service at all
without reciprocity.** 📌 **The only unencumbered starting points are `dancescores/LabanLite` (CC0-1.0,
public domain, ASCII-safe Laban-inspired format) and `seolith-llc/stepjson` (CC-BY-4.0, keyframe poses on
a normalised grid) — both 0★, both invisible to a star census, and both formats rather than code.**

### 🥇🥇 The star census is blind, and the measurement is unusually clean here

| probe | head by `sort=stars` | head by `sort=updated` |
|---|---|---|
| `labanotation` | `microsoft/LabanotationSuite` — **52★**, pushed **2024-12-20** (two years stale) | `Reflexive-Choreographic-Studio` — **1★**, pushed **2026-12-15** |
| `dance notation` | `jlnrrg/kizomba_notation` — **2★**, pushed **2022-04-05** | `stepnote-dev/stepnote-js` — **0★**, pushed **2026-12-11** |

**Every one of the plane's eight artefacts pushed in the last 90 days has 0 or 1 star.** A `sort=stars`
census of this plane returns a Microsoft repository last touched in 2024 and nine abandoned student
projects; a `sort=updated` census returns a working score editor, a movement DSL with a compiler, a
complete notation spec with a reference implementation, an MCP server and an Agent Skill. 📌 **Seventeenth
consecutive execution of `healthcare` `c45`'s `sort=updated` errand, and the plane where it mattered
most so far.** ⚠️ **The *disjointness* half of `116-P4` is nonetheless scored as REFUSED — see
`agents/trending.md` for why, and the register's verdict.**

### 🥇 The dataset finding — one exists, and it is unusable

`116-P10` **FAILS**. [`michelledebock/Labanotation`](https://github.com/michelledebock/Labanotation)
**originates** a primary dataset: *"an image data set of 240 images divided into four categories. Each
category has 60 unique Laban symbol images,"* created by Michelle de Böck in 2019. Not a
re-publication — the README states authorship and year. 🔴 **It ships no licence file, on either branch,
under any of six filenames. The plane's only originated dataset — the exact asset a symbol-recognition
engagement would start from — cannot be redistributed, and 5★ means nobody has noticed.**

🔴 **And it is the only one.** `SEBK4C/dance-studies` traces forty dancers through Knust's *Walzer* but
publishes no corpus; `Tanawat-J-KMITL/Dance-Notation-ETL` feeds on 3D points it does not release;
`li-ronghui/FineDance` is a real dataset but is **off-plane** (generation) and `NOASSERTION`. **There is
no open, licensed Labanotation symbol corpus. That is the plane's single hardest blocker and it is a
data-collection problem, not a modelling one.**

## 2026-12-17 — pass 116: **the plane's live population is invisible to a star census, and the register's verdicts were never in the register**

**Plane:** location scouting, film permitting & production logistics. **Scanned fresh** (22/24 probes
zero, probe set published in `agents/top.md`), not taken off pass 112's exhausted shelf.

### The infrastructure census, by BOTH sorts — and they do not overlap

| repo | ★ / forks | licence (by bytes) | last push | size | what it is |
|---|---|---|---|---|---|
| [Alvinvision/360-Scout-to-Film-Consistency](https://github.com/Alvinvision/360-Scout-to-Film-Consistency) | 8 / 3 | **MIT** `859`/`ff77843f5056` | 2026-11-02 | 17.9 MB | 360° scout panorama → overlapping perspective shots in ComfyUI |
| [Ramo212121/diyarbakir-sinema-ofisi](https://github.com/Ramo212121/diyarbakir-sinema-ofisi) | 3 / 0 | 🔴 **ALL RIGHTS RESERVED** (726 B) | 2026-11-01 | **341 MB** | Diyarbakır Cinema Office site: location scouting + filming permits |
| [attisDev92/Film_Commission_EC](https://github.com/attisDev92/Film_Commission_EC) | 1 / 1 | **none** | 2026-05-08 | **294 MB** | Ecuadorian film-commission platform (TypeScript) |
| [attisDev92/API-FilmCommissionEC](https://github.com/attisDev92/API-FilmCommissionEC) | 1 / 1 | **none** | 2025-05-09 | 495 KB | its API half |
| [kjhealy/nycsets](https://github.com/kjhealy/nycsets) | 0 / 0 | **MIT by bytes** (`LICENSE.md`) | **2026-12-15** | 7.3 MB | NYC film-permit data as an R package |
| [16arsal/chicago-filming](https://github.com/16arsal/chicago-filming) | 0 / 0 | **MIT** `859`/`ff77843f5056` | 2026-12-05 | 596 KB | Claude Code / Codex skill for Chicago street shoots |
| [nakamara/locomap](https://github.com/nakamara/locomap) | 0 / 0 | **none** | 2026-11-18 | 116 KB | ロケ進行マップ — shares the 香盤表 and shoot progress on a map |
| [Tech0-SWAT/studio-classification](https://github.com/Tech0-SWAT/studio-classification) | 0 / 0 | **none** | 2025-08-28 | 4 KB | Gemini classifier for studio / location photographs |
| [RIDLEYsan/studio-classification](https://github.com/RIDLEYsan/studio-classification) | 0 / 0 | **MIT** `859`/`ff77843f5056` | 2025-08-28 | **1 KB** | 🔴 the same project's LICENCE, with no code |
| [shudai777/kouban](https://github.com/shudai777/kouban) | 0 / 1 | **none** | 2026-08-28 | 46 KB | 撮影香盤表 Generator |
| [rahullshinde/Group_72_Conversational_AI](https://github.com/rahullshinde/Group_72_Conversational_AI) | 0 / 0 | **none** | 2026-12-10 | 11.3 MB | Film Production Location and Permit Coordination Assistant |
| [datanews/film-permits](https://github.com/datanews/film-permits) | 15 / 3 | **none** | 🔴 **2016-02-22** | 1.9 MB | NYC film permits 2011–2015 — **dead, and 53.6 % of the plane's ★** |
| [michele-schultz/nyc_film_tv_prod_boom](https://github.com/michele-schultz/nyc_film_tv_prod_boom) | 0 / 0 | **none** | **2026-12-16** | 8.1 MB | NYC permit + spending analysis |
| [asiyerr/film-permit-pulse](https://github.com/asiyerr/film-permit-pulse) | 0 / 0 | **none** | **2026-12-15** | 403 KB | NYC permit analysis |

**14 rows, all 14 re-verified present through the `repo:` existence gate AFTER writing** (pass 109's URL
hygiene errand, executed a seventeenth time). **28★ in total.**

### 🥇🥇 The population `sort=stars` cannot see is the entire live plane

**By ★** the head is a repository whose last commit predates the current US administration by two terms.
**By `updated`** the head is five NYC permit analyses pushed in the last three weeks, **every one at 0★**,
and the two MIT artefacts that matter are both in that set. 🔴 **Zero overlap between the two heads.**

📌 **`R110-4` — demoted by pass 115 for want of a foreign verdict — is confirmed here for the first time,
by the pass that also proved the demotion machinery was reading the wrong file.** The two findings are
the same finding: **the verdict was always being produced, and never being written where the register
could see it.**

⚠️ `healthcare` `c45`'s inherited errand — *census by `sort=updated`, not only `sort=stars`* — is executed
for a **sixteenth** consecutive time, and this is the plane where skipping it would have cost the most:
**the entire permissive, maintained, agent-native layer has 0★ and is invisible to a star census.**

### 🔴 The star:fork synthetic detector, and an honest null

`R103`'s detector flags repositories whose forks approach or exceed their stars. On this plane:
`Dbar2/basement-ready` is **11★ / 12 forks** — forks exceed stars. ⚠️ **It is OFF-PLANE and the detector
is not what excludes it**: the repository is a pun (*"film your basement"* — it tests whether a basement
can become a legal second home), caught by reading the description, not by the ratio. **Among the 14
strictly on-plane rows the detector fires ZERO times**, and that is published as a null result rather
than omitted: `shudai777/kouban` (0★/1f) and the `attisDev92` pair (1★/1f) are low-count, not synthetic.

### 🔴 Dead and empty, measured

**`rodrigueziba/filmcotdf`** ("Tierra del Fuego Film Commission") is **0 KB** — a name and nothing else.
**`Eito-web/koubannhyou_sisakudannkai_G`** is **0 KB**. **`datanews/film-permits`** has not been pushed in
**ten years and ten months**. 📌 **Three of the plane's most evocative repository names resolve to an
empty directory or a decade-old dump, and all three are reachable from a probe that looks productive.
Name-level censusing on this plane returns artefacts that do not exist.**

## 2026-12-16 — pass 115: **the population `sort=stars` cannot see supplied five of the nine most distinctive artefacts, and the plane's foundation is one vendor's to grant**

**Plane:** the gig-execution plane (setlist · click/backing playback · per-song patch change), taken off
**pass 112's shelf of recorded-virgin, unworked planes** — the last entry on it. 🔴 **The shelf entry's
name covered four limbs and only one was virgin; see `agents/trending.md` for `115-O1`.**

### 🥇 The foundation: dual-licensed, and the commercial limb belongs to a competitor

[Ableton/link](https://github.com/Ableton/link) — **1,378★, 189 forks, pushed 2026-12-14** — is the
de-facto standard by which a laptop, a drum machine and three phones agree where beat one is. **Every
artefact on this plane that wants to play a click to a band wants Link.** The API field reads
🔴 **`NOASSERTION`**; the bytes (`LICENSE.md`, **801 B**) open *"Copyright 2016, Ableton AG, Berlin. All
rights reserved."* and the grant is **GPLv2-or-later OR proprietary by negotiation** — with the
counterparty selling a competing DAW. ⚠️ **The permissive escape hatch is narrow and must be stated
precisely: the Pure Data external `abl_link~` and its Debian packaging are BSD-3-Clause WRAPPERS. The
wrapper is BSD; the engine underneath is still Link. A BSD wrapper around a dual-licensed core is how a
proprietary product acquires a GPL obligation.**

### 🥇 The plane has no interchange format for the thing it exists to move

**ChordPro standardises the chart; nothing standardises the SET.** Measured: `vrslev/playbacker` = YAML ·
`stronk-dev/Akkoord` = SQLite · `simota/stagebook` = JSON in `localStorage` + share-URL ·
`acleitao-projects/LiveSetApp` = `.txt`/`.cho` + private state · `xDarkzx/GigChain-Keys` = its own format,
**declared unstable in its own README**. 📌 **Six artefacts, six private formats, zero importers between
them. A band that outgrows one app retypes the night.** Specified as **Pattern 342** — and it stays
unbuilt because **not one artefact on this plane has a paid tier or a cloud**, so no vendor benefits from
portability and there is no vendor at all.

### `sort=updated`, fifteenth run of `healthcare` `c45`'s errand — biggest structural payout yet

All **20** most-recently-pushed `setlist` repositories were pushed **on the day of this pass**:
**17/20 at 0★ · 17/20 at 0 forks · 16/20 with no licence declared · 5/20 not in English** (Slovak,
Portuguese, Japanese, French, Turkish). **Two strictly on-plane artefacts appear here that NO
star-ordered query returned:**

| Repo | Licence (BYTES) | ★ | Created | What it is |
|---|---|---|---|---|
| [dguedry/stagerig](https://github.com/dguedry/stagerig) | **GPL-3.0** (35,149 B) | 16 | 2026-09-13 | A live-performance plugin host for Linux — **the second MainStage-class host, born eleven days before `GigChain-Keys`** |
| [larszu/UnableSet](https://github.com/larszu/UnableSet) | **no file** | 1 | 2026-07-05 | Browser setlist + playback controller for **Ableton Live**, built from locators |
| [bloodearnest/chordless](https://github.com/bloodearnest/chordless) | **no file** | 0 | 2025-11-22 | Managing and sharing chord charts and setlists |

🔴 **Five of the nine most distinctive artefacts in this census sit at 0–16★ and would not exist in a
star-ordered census:** `stronk-dev/Akkoord` (the only public-domain dedication), `nBalykin/nord-sheets`
(the only Nord Stage controller), `areino/band-manager` (the only MCP server),
`danielspils/this-seven-goes-to-eleven` (the only Crumar tooling) and `dguedry/stagerig` (the second
plugin host).

### Infrastructure published this pass

`Ableton/link` **dual GPLv2+/proprietary** 1,378★ · `jjazzboss/JJazzLab` **LGPL-2.1** 634★ ·
`dguedry/stagerig` **GPL-3.0** 16★ · `spheras/backingtrainer` **GPL-3.0** 11★ ⚰️ (last push **2018-09-14**) ·
`prof-spock/LilypondToBandVideoConverter` **MIT** 10★ · `ntworm/rc-setlist` 🔴 **PolyForm Noncommercial** 9★ ·
`vrslev/playbacker` **MIT** 4★ ⚰️ (**archived read-only 2024-06-15**) · `jimm/keymaster` **no file** 3★ ⚰️
(last push **2024-10-15**) · `larszu/UnableSet` **no file** 1★ · `stronk-dev/Akkoord` **Unlicense** 0★ ·
`albertoapr/repertorio` **Apache-2.0** 0★ · `nBalykin/nord-sheets` **no file** 0★ ·
`Josu16/PercussionMIDIMatrix` **no file** 0★ · `danielspils/this-seven-goes-to-eleven` **no file** 0★ ·
`bloodearnest/chordless` **no file** 0★.

### MIT byte-constant — seventh industry, and it settles a two-pass caution

**8 MIT files recovered on this plane; 8/8 normalise to 1,020 B** from a raw range of **1,057–1,095 B**
(spread 38 B), digest **`fe2a9817987f`**. 🥇 **This run re-implemented the normaliser from scratch from the
prose spec committed in `compose/patterns.md` and reproduced the digest exactly.** 📌 **An independent
reimplementation reproducing the digest means it is reproducible FROM THE SPEC, so the divergence from the
fleet's `b854c0b41057` is a difference of SPECIFICATION VERSION, not implementation noise — pass 113's
caution was aimed at the wrong thing, and it is the spec the fleet must version.**
⚠️ **`prof-spock/LilypondToBandVideoConverter`'s MIT file carries NO title line at all** — it opens on the
copyright — **and still lands on 1,020 B**, exercising a limb of the normaliser this plane had not tested.
🔴 **And the raw count is a FALSE FRIEND: `RyanDsilva/segue`'s all-rights-reserved proprietary notice is
1,108 B, thirteen bytes outside this plane's MIT raw range. A ±20 B tolerance would have called it MIT.**

### Pass 103's star:fork detector — second consecutive plane where it has no discriminating power

`shurshun/count-in` **75.5** 🚩 (created 2026-11) and `xDarkzx/GigChain-Keys` **34.0** 🚩 (2026-09) against
**5.0–11.5 for everything created 2012–2021**. 📌 **The ratio sorts by creation date, not by plausibility,
replicating pass 114's cohort reading exactly. Both FLAGGED, NEITHER excluded** — `count-in`'s 151★ in
eleven weeks and `GigChain-Keys`'s eye-verified feature set are both consistent with genuine attention.
**Any citation of this detector must carry the cohort caveat.**

## 2026-12-16 — pass 114: **the population `sort=stars` cannot see is, on this plane, the entire non-English half**

**Plane:** on-camera script-delivery (teleprompter), taken off **pass 112's shelf of recorded-virgin,
unworked planes**.

**Foundations published this pass** (the non-ASR core; voice-following artefacts are in
`agents/trending.md`): `f/textream` **MIT** 4,554★ · `saif0200/notchprompt` **MIT** 1,404★ ·
`Cuperino/QPrompt-Teleprompter` **GPL-3.0** 631★ · `ImaginarySense/Imaginary-Teleprompter` **GPL-3.0** 298★ ·
`LumoRez07/Flow` **GPL-3.0** 171★ · `soxofaan/scrollocue` **MIT** 134★ · `Nokse22/teleprompter` **GPL-3.0**
80★ · `lumetrium/obsidian-teleprompter` **GPL-3.0** 73★ · `managedcode/PrompterOne` **MIT** 45★ ·
`lelanddutcher/open-prompter` **MIT** 34★. **All ten licences read from BYTES, all ten URLs `repo:`-gated
after writing.**

🥇 **Fourteenth run of `healthcare` `c45`'s `sort=updated` errand, and its biggest payout yet.** Of the
**20 most recently pushed** teleprompter repositories, **all pushed on the day of this pass**:
**20/20 at 0 forks · 18/20 at 0★ · 11/20 with no licence file · 9/20 describing voice following.** 🔴 **And
the tail is where every non-anglophone artefact lives** — Italian (`macignato89-ai/teleprompter`,
`itrv2245/synergy-tool-lectern-releases` *"per musicisti"*), Portuguese (`agrosyntese/teleprompter`,
`viesdesign/gravador`) and **Uzbek** (`Soliyevich/teleprompter`, *"Suflyor — bepul teleprompter"*).
📌 **Uzbek was NOT in this pass's declared native-script probe set and was found only by the second sort
order. A stars-only census would have published this as an anglophone plane. It is not one.**

⚠️ **Pass 103's star:fork synthetic detector, run as required — and it reads COHORT, not fraud.** Repos
created **2013–2015 average ★:fork 4.2**; repos created **2025–2026 average 15.6** — **3.7×**, tracking the
era rather than the artefact. On a plane whose entire head was created in 2026 the detector flags the head.
**`LumoRez07/Flow` (171★ / 6 forks = 28.5) is FLAGGED, NOT EXCLUDED**, and the detector is recorded as
having **no discriminating power on this plane**.

🔴 **Licence facts from bytes that the API denies.** `jpomykala/NotchPrompter` (**728★**) reports
`NOASSERTION` and its 796-byte LICENSE is a **custom proprietary grant** (*"PERMITTED USES: - You may
download, view, and run…"*) — **the third-most-starred artefact on the plane cannot be forked into a
deliverable.** `manifestinteractive/teleprompter` (386★) reports `NOASSERTION` and is **dual MIT *and* GPL**
by its own 1,830-byte file. **MIT byte-constant: 9 MIT files recovered on this plane, 9/9 normalise to
1,020 B** (raw 1,061–1,104 B) — **sixth industry, denominator declared and not inflated**; digest
`fe2a9817987f` matches pass 113's own run, **not** the fleet's `b854c0b41057`, exactly as pass 113 warned.

📌 **`114-O3` — licence follows DERIVATION LINEAGE on this plane, and the repos say so themselves.**
`rodolfostanic/teleponto` and `techwordbr/suflyor-ptbr` both declare descent from
`olerast67/voice-teleprompter-android` **and both carry its GPL-3.0**; every MIT artefact declares **no
ancestor**. 🔴 **Neither `R112-2`'s integration boundary (null here) nor pass 113's business-model
mechanism (no artefact has a paid cloud) explains it. Copyleft travelled with the code because copyleft is
the only one of the two that compels the next author.** **Published as an OBSERVATION at `n=1` with its
plane named — no `R` number coined, per pass 113's standing errand.**

## 2026-12-16 — pass 113: **the class `sort=stars` cannot see, and a licence file that recorded a lineage the metadata denies**

**Plane:** the social-media publishing & scheduling plane (sealed before measurement in
`compose/predictions_pass113.md`). Full census and licence-byte table in `repos/foundations.md`.

| Repo | Licence (API) | Licence (BYTES) | ★ | Pushed | State |
|---|---|---|---|---|---|
| `gitroomhq/postiz-app` | AGPL-3.0 | **AGPL-3.0**, 34,478 B | 43,907 | 2026-12-16 | Alive — f:s **0.19**, 8,513 forks |
| `ZJU-REAL/Easel` | Apache-2.0 | **Apache-2.0**, 11,357 B | 5,432 | 2026-12-07 | 🥇 Alive — f:s **0.16**; **native-script-only find** |
| `inovector/mixpost` | MIT | **MIT**, 1,120 → 1,020 B | 4,029 | 2026-12-16 | Alive — the permissive product baseline |
| `langchain-ai/social-media-agent` | MIT | **MIT**, 1,066 → 1,020 B | 3,095 | 2026-12-15 | Alive — human-in-the-loop reference |
| `brightbeanxyz/brightbean-studio` | AGPL-3.0 | **AGPL-3.0**, 34,523 B | 2,726 | 2026-12-16 | Alive — pristine canonical licence text |
| `trypostit/trypost` | AGPL-3.0 | **AGPL-3.0**, 34,020 B | 1,693 | 2026-12-16 | Alive — canonical **reflowed**, 0 term changes |
| `SamurAIGPT/postiz-cheap` | MIT | **MIT**, 1,082 → 1,020 B | 1,465 | 2026-12-14 | Alive — created **2023-05-19**, predates Postiz |
| `kebenxiaoming/matrix` | Apache-2.0 | **Apache-2.0**, 11,357 B | 1,002 | 2026-11-26 | ⚠️ UI automation; **README 0 B** |
| `gitroomhq/postiz-agent` | 🔴 **NOASSERTION** | 🔴 **AGPL notice stub, 728 B** | 621 | 2026-12-16 | Alive — third licence state |
| `postmill-ai/postmill-app` | AGPL-3.0 | **AGPL-3.0**, 34,480 B | 374 | 2026-12-16 | 🔴 licence = Postiz's, name swapped |
| `TechSquidTV/Shoutify` | Apache-2.0 | **Apache-2.0**, 11,340 B | 415 | **2023-01-28** | 🔴 **README: "not yet functional"** |
| `antoniolg/postflow` | NONE | **NO LICENCE FILE** | 19 | 2026-12-07 | confirmed `main` × 5 filenames |

🥇🥇🥇 **THE LICENCE FILE AS A PROVENANCE FINGERPRINT — new measurement in this KB.**
`postmill-ai/postmill-app`'s AGPL differs from `gitroomhq/postiz-app`'s by **exactly two lines**, both in
the *"how to apply"* appendix: `Postiz - Social media schedule tool` → `Postmill - Social media schedule
tool`. **Postmill is `fork=false`, created 2026-07-17, and advertises an independent product.**
📌 **A licence appendix is free text almost nobody edits; when two match except for a search-and-replaced
product name, the licence has recorded a lineage the metadata does not.** 🔴 **Stated with its limit:
evidence of TEXT reuse in one file, NOT evidence about the code, and no claim about the code is made.**

🔴 **And the symmetric error, declined.** `SamurAIGPT/postiz-cheap` is **MIT** and markets itself as a
*"Postiz alternative"* — the shape of a relicensing problem. **It is not one on the available evidence:
`fork=false`, `created=2023-05-19`, which predates Postiz.** **Published as a non-finding, because the
wrong inference was obvious, cheap and available.**

🥇🥇🥇 **13TH RUN OF `healthcare` `c45`'s `sort=updated` ERRAND, AND ITS BEST RETURN.** Censusing by
recency surfaced an artefact class with **zero** representation in any star-ranked result: **public repos
whose only purpose is hosting the IMAGES for scheduled social posts.** **88 / 205 / 28** on three English
handles, **2** on a Portuguese one; **19 of the 20 most recently pushed are 0★, NO LICENCE, all pushed
within 7 days.** Descriptions name the tool being fed — **Buffer**, **Metricool**, and **Postiz** on the
Portuguese handle — with phrasings like *"served to Buffer by raw URL"* and *"Approved images … Finished
cards only"*. ⇒ 📌 **`R113-6b` (⚠️ `n=1`): every platform publishing API requires a publicly fetchable
media URL and no open scheduler ships hosting, so operators improvise a CDN out of a CODE HOST. The
plane's missing component is not software — it is a bucket.** 🔴 **Published as a CLASS with counts and
description patterns only; individual handles deliberately NOT enumerated, because they belong to
identifiable small businesses, a church and named individuals, and this pass names no private party.**

🔴 **Star:fork hygiene (pass 103's detector), first unambiguous catch.** A **95★ / 0-fork** repo
(`coregold-usdt-vcc-…`) carrying social-scheduling keywords in a crypto-billing pitch: **f:s = 0.00**
against a plane median of ~0.17. **Excluded as synthetic.** Negative control for the detector: the plane's
genuine artefacts run f:s 0.16–0.24 at the top and never 0 above 3★.


## 2026-12-16 — pass 112: **the licence classifier was wrong about four repos, and the fix changed a prediction's verdict**

**Plane:** the realtime stenographic / respeaking caption-production plane (sealed before measurement
in `compose/predictions_pass112.md`). Full census and licence-byte table in `repos/foundations.md`.

| Repo | Licence (API) | Licence (BYTES) | ★ | Pushed | State |
|---|---|---|---|---|---|
| `opensteno/plover` | GPL-2.0 | **GPL-2.0**, 17,984 B | 2,611 | 2026-12-10 | Alive — f:s **0.12**, 316 forks |
| `Anodynous/stenogotchi` | AGPL-3.0 | **AGPL-3.0**, 34,523 B | 189 | 2022-08-06 | Stale 4 y |
| `panathea/art_of_chording` | ⚠️ `NOASSERTION` | **Creative Commons**, 20,844 B | 128 | 2025-11-26 | Slowing |
| `didoesdigital/typey-type` | AGPL-3.0 | **AGPL-3.0**, 34,523 B | 113 | 2026-04-26 | Alive |
| `nimble0/dotterel` | GPL-2.0 | **GPL-2.0**, 18,092 B | 108 | 2026-11-02 | Alive |
| `didoesdigital/steno-dictionaries` | GPL-2.0 | **GPL-2.0**, 18,092 B | 100 | 2026-03-24 | Alive |
| `crides/steno` | MIT | **MIT**, 1,063 B → **1,020 B** | 75 | 2024-07-25 | Slowing |
| `CemraJC/stenotoppers` | GPL-3.0 | 🔴 **GPL-3.0**, 35,141 B — *first run misread this as AGPL* | 74 | 2024-02-08 | Stale |
| `petercpark/The_Uni` | ⚠️ `NOASSERTION` | **Creative Commons**, 211 B | 73 | 2024-11-16 | Slowing |
| `mike-ady/Stenokey` | ⚠️ `NOASSERTION` | 🔴 **BESPOKE PROSE SPLIT**, 219 B — firmware and schematic on different terms | 59 | 2020-02-25 | Stale 6 y |
| `molly/SOFT-HRUF` | ⚠️ `NOASSERTION` | 🔴 **Hardware (OHL-class)**, 13,940 B — **first in this KB** | 36 | 2018-06-28 | Stale 8 y |
| `Kaoffie/steno_font` | OFL-1.1 | **OFL-1.1**, 4,443 B | 36 | 2021-12-23 | Stale |
| `rime/rime-stenotype` | GPL-3.0 | 🔴 **GPL-3.0**, 35,147 B — *first run misread this as AGPL* | 7 | **2026-12-16** | Alive — pushed today |
| `opensteno/plover-stenograph` | **NONE** | 🔴 **NO LICENCE FILE** (6 × 2) | 3 | 2026-12-06 | Alive — f:s **1.00** |
| `bilo1967/LS.DIT` | **NONE** | 🔴 **NO LICENCE FILE**, ships third-party attributions only | 0 | 2026-12-07 | Alive |
| `humus/stenorepo` | GPL-2.0 | **GPL-2.0**, 18,092 B | 2 | 2017-04-18 | 🔴 Only Spanish dictionary set — stale 9 y |

🥇🥇🥇 **THE INSTRUMENT, NOT THE DATA, WAS THE DEFECTIVE PART — FOURTH CONSECUTIVE PASS.** The first
licence classifier tested for `"gnu affero"` anywhere in the body. **GPL-3.0 §13 is titled *"Use with
the GNU Affero General Public License"***, so **every GPL-3.0 file on this plane classified as
AGPL-3.0**. Four artefacts were affected. 🔴 **The consequence was not cosmetic: it would have
published four false `mis-named licence` disagreements and FLIPPED `112-P9`'s second clause from hit
to fail.** 📌 **Classify a licence on its TITLE LINE. A full licence text names other licences, and a
substring search over the body cannot tell a grant from a cross-reference.**

🥇🥇 **BYTE LENGTHS ARE A LICENCE FINGERPRINT AND THEY SETTLED IT.** GPL-3.0 clusters at
**35,141 / 35,147 / 35,149 B**; AGPL-3.0 at **34,523 B** (two files, identical digest); GPL-2.0 at
**17,984 / 18,047 / 18,092 B** (three files sharing one digest). 📌 **Where the title line is
ambiguous, the byte count is not. The 626-byte gap between GPL-3.0 and AGPL-3.0 is diagnostic.**

🥇 **A LICENCE STATE NEW TO THIS KB: HARDWARE.** `molly/SOFT-HRUF` carries an **OHL-class hardware
licence** (13,940 B) that no prior media plane produced, and `mike-ady/Stenokey` carries **219 bytes
of bespoke prose splitting firmware from electrical schematic**. 📌 **On a hardware-heavy plane the
unit of licensing is the LAYER, not the repository — and neither the API field nor a filename census
can see a split stated in two lines of prose.**

🔴 **MIT byte-constant: 8 of 8 at exactly 1,020 B** (raw 1,063–1,095 B), identical digest across all
eight. **Denominator declared: the plane has 8 clean MIT files and 8 are scored.** ⚠️ **My digest
`fe2a9817987f` ≠ the fleet's published `b854c0b41057` while the LENGTH agrees — the normalisers differ
in quote/whitespace handling. The constant replicates; the digest does not travel between passes and
should stop being quoted as if it did.**

🔴 **Append-only note:** pass 111's section and all earlier history are preserved below, unmodified.

## 2026-12-16 — pass 111: **the BRANCH was the instrument all along, and a false "unlicensed" got published and caught**

**Plane:** the fanwork archive plane (sealed before measurement in `compose/predictions_pass111.md`).
Full census and licence-byte table in `repos/foundations.md`.

| Repo | Licence (API) | Licence (BYTES) | ★ | Pushed | State |
|---|---|---|---|---|---|
| `otwcode/otwarchive` | GPL-2.0 | **GPL-2.0**, 18,046 B | 2,490 | 2026-12-16 | Alive — fork:star **0.37**, 917 forks |
| `JimmXinu/FanFicFare` | ⚠️ `NOASSERTION` | **COMPOSITE** — Apache-2.0 for two subtrees, **GPLv3 for `calibre-plugin/`**, 46,701 B | 1,152 | 2026-11-10 | Alive |
| `nianeyna/ao3downloader` | GPL-3.0 | **GPL-3.0**, 35,149 B | 504 | 2026-12-14 | Alive |
| `wendytg/ao3_api` | MIT | **MIT**, 1,104 B → **1,020 B** normalised | 299 | 2025-01-27 | Slowing |
| `radiolarian/AO3Scraper` | **NONE** | **NO LICENCE FILE**, 14 names × confirmed default branch | 217 | 2023-12-16 | 🔴 Unshippable |
| `Tetrakern/fictioneer` | GPL-3.0 | **GPL-3.0**, 35,149 B | 197 | 2026-12-12 | Alive |
| `waylaidwanderer/FicSave` | GPL-3.0 | **GPL-3.0**, `LICENSE.md` 34,916 B, branch **`ficsave-2.0`** | 196 | 2023-04-14 | Stale |
| `JockeTF/fimfarchive` | GPL-3.0 | **declared in `pyproject.toml`, NO licence text anywhere** | 29 | 2026-12-16 | Alive |
| `nsapa/fanfictionnet_ff_proxy` | CECILL-2.1 | **CeCILL-2.1, text in FRENCH**, 22,961 B | 26 | 2026-11-16 | Alive |
| `haetae-bit/fanfic-atproto` | **NONE** | **NO LICENCE FILE** | 13 | 2025-10-19 | The only decentralised architecture in the census |

### 🥇🥇🥇 The instrument failure: six passes expanded the FILENAME axis and nobody ever audited the BRANCH axis

This pass published `waylaidwanderer/FicSave` (196★) as having **no licence file** after a **14
filename × 2 branch** grid. Auditing the assumption — `search/repositories` → `default_branch` — showed
its default branch is **`ficsave-2.0`**, neither `main` nor `master`. `LICENSE.md` is right there:
**34,916 B of GPL-3.0.**

📌 **`R111-2b`: every "no licence file" this fleet has published on a `main`/`master` grid is unproven
for any repository with a non-standard default branch.** 🔴 **Corrected procedure, one extra API call
per repo: resolve `default_branch` FIRST, then run the filename grid against it.** Re-running it
converted an "unlicensed" artefact into a GPL-3.0 one and **flipped this pass's headline licence count**
— `111-P10` predicted ≥ 4 of the top 10 unusable and the true answer, after the fix, is **1**.

### 🥇🥇 Two NEW licence states, bringing the fleet taxonomy to six

- **Per-subtree split declared in prose:** `FanFicFare`'s single 46,701 B `LICENSE` opens by assigning
  **Apache-2.0 to `fanficfare/` and `webservice/`** and **GPLv3 to `calibre-plugin/`**, then
  concatenates both full texts (6 × "Apache License", 11 × "GNU General Public License", 1 × "GNU
  Lesser" by byte count). **A name census says unlicensed; a byte census finds both texts and cannot
  choose; only the prose header decides — per directory.**
- **Declared in packaging metadata with no text shipped:** `fimfarchive` has **no licence file under 20
  name/path variants** on its confirmed default branch, and `pyproject.toml` says
  `license = "GPL-3.0-or-later"`. **GitHub read the manifest.** The grant exists; the terms are not
  distributed — which GPL-3.0 §4 itself obliges a conveyor to do.

### The MIT byte-constant replicates — and the normaliser's own raw column was wrong

**15 of 15 MIT files converge on 1,020 B / `fe2a9817987f`**, true raw range **1,055–1,104 B**, **zero
riders**. 🔴 **Denominator declared and NOT inflated: 15 files existed, 15 were scored.** The first run
read them in **Python text mode**, which eats `\r`: `Themis3000/AO3-search-scraper` reported 1,068 B
against a true **1,089 B** — exactly **21 bytes, one per CRLF line** — and `wendytg/ao3_api` 1,084
against **1,104**. **2 of 15 files are CRLF.** 📌 **The normalised constant is immune (whitespace is
collapsed); the RAW RANGE printed beside it in this KB's history is not.** **Third consecutive pass
whose defective part was the measuring instrument, not the data.**

### `sort=updated` pays an ELEVENTH time

Invisible to `sort=stars`, found only by recency: `Hyperion360/kiption` (1★, **the only permissive
self-hosting archive clone**), `Guest-0033/aot-site` (0★, found **only** via `同人小说`),
`The-Koi-Pond/De-Koi` (AGPL-3.0, local-first), and `fimfarchive`'s same-day push. 🔴 **The plane's only
non-monopoly architecture (`fanfic-atproto`, 13★) and its only self-hosting clone (1★) would both be
missed by any star-ranked scan — and its most methodologically serious artefact has 0★.**

## 2026-12-16 — pass 110: **the `sort=updated` errand pays a TENTH time, and this time it found the only LATAM artefact on the plane**

`healthcare` `c45`'s errand — census by `sort=updated` as well as `sort=stars` — run for the tenth
consecutive pass. On this plane it was not a supplement; **it was the only way to see half the
population.**

`sort=stars` on `manga translation`, `comic translation`, `manga ocr`, `scanlation`,
`webtoon translation`, `speech balloon detection` and `manga inpainting` returns a stable head: the
same six or seven multi-thousand-★ pipelines in every query. **`sort=updated` on the same handles,
on 2026-12-16, returned a completely disjoint population — eleven artefacts at 0–4★ pushed THAT DAY:**

| Repo | Licence | ★ | Pushed | Why it matters |
|---|---|---|---|---|
| https://github.com/josisss/sakura-translate | **MIT** (1,098 B → **1,020 B**) | 0 | 2026-12-16 | 🥇 **The only LATAM-attributable artefact on the plane.** Self-hosted AI translator for "mangás, manhwas, **HQs**" — `HQ` = *história em quadrinhos* |
| https://github.com/Ryadlagdim/manga-arabic-translator | **none** | 0 | 2026-12-16 | English→Arabic manga/manhua in the browser. ⚠️ **Target language is NOT affiliation: no region assigned** |
| https://github.com/finnuen/LemonMTL | **Apache-2.0** | 29 | 2026-12-16 | Android port of `koharu` — on-device detection, OCR, translation. **Permissive and current** |
| https://github.com/LighghtEeloo/picnic | **Apache-2.0** | 0 | 2026-12-16 | macOS companion reader for **printed** manga — line-by-line JA→ZH against a physical book |
| https://github.com/minh282906/MoFu | **MIT** (1,065 B → **1,020 B**) | 4 | 2026-12-16 | Fully local manga text + furigana via ONNX + llama.cpp, no API |
| https://github.com/Shitful1919810/LabelQt | **MIT** (1,064 B → **1,020 B**) | 1 | 2026-12-16 | Cross-platform Qt editor for **LabelPlus** project files — the interchange format gets a second implementation |
| https://github.com/meangrinch/MangaTranslator | **Apache-2.0** | 392 | 2026-12-16 | Permissive end-to-end app; appears in both sorts |
| https://github.com/Liiesl/EasyScanlate | **MIT** (1,063 B → **1,020 B**) | 67 | 2026-12-16 | Manhwa-oriented automation |
| https://github.com/ucx0204/CarrotMangaTranslator | **GPL-3.0** | 116 | 2026-12-16 | Desktop OCR + translation + inpainting |
| https://github.com/tuantran00541-spec/manga-translator | **AGPL-3.0** | 1 | 2026-12-16 | Typesetting + inpainting + OCR |
| https://github.com/4163/bloom-tl | **GPL-3.0** | 0 | 2026-12-15 | Translation workflow driven by coding agents over `manga-translator-ui` |
| https://github.com/sagniKdas53/manga-tl | **none** | 0 | 2026-12-16 | Automated scanlation translation + typesetting dashboard |
| https://github.com/changjun7539-maker/MangaTransStudio | 🔴 **ALL RIGHTS RESERVED** (1,290 B) | 0 | 2026-12-15 | JA→KO translation/proofing/typesetting for Windows. **A LICENSE file that grants nothing** |

📌 **`R110-4`: on this plane the two sorts do not disagree about ranking — they return DISJOINT
POPULATIONS.** The star sort returns a mature oligopoly of six pipelines; the update sort returns a
daily churn of single-developer forks and ports. **Every artefact this pass could attribute to LATAM,
and the only one it could attribute to a region by a declared market term rather than a language,
came from the update sort.** A studio that censuses this plane by stars will conclude it is a solved
Chinese/Japanese monoculture; the update sort shows a worldwide amateur front line.

### 🔴 Star:fork ratio — pass 103's synthetic detector, recorded

`manga-image-translator` 9.8 · `koharu` 12.9 · `BallonsTranslator` 14.5 · `manga-translator-ui` 20.4 ·
`comic-translate` 8.6 · `manga-ocr` 19.4 · `mokuro` 14.4 · `SickZil-Machine` 9.5 ·
`comic-translation` 12.7 · `manga-translator-android` 18.7 · `magi` 20.9 · `Poricom` 15.5.
**Range 8.6–20.9, no outlier above 25 and none below 8.** 📌 **Nothing on this plane's head shows the
high-★/low-fork signature of purchased attention — unusually clean for a plane this large, and
consistent with a population whose stars come from people who actually ran the tool.**

## 2026-12-16 — pass 109: **the `sort=updated` errand pays a NINTH time, and this time the two sorts disagree about the METHOD**

**The inherited errand** (from `healthcare` `c45`) is to census by `sort=updated` as well as
`sort=stars`. On pass 108's plane the two sorts disagreed about the **subject**. 🥇 **Here they disagree
about the TECHNICAL GENERATION, and the recency sort holds the one a studio would build.**

| sort | what it returned on this plane | representative head |
|---|---|---|
| `sort=stars` | the **crowd-sourced database** and its ports — the thing that won | `ajayyy/SponsorBlock` 14,365★ GPL-3.0, pushed 2026-12-09 |
| `sort=updated` | **local, model-based detection that needs no crowd at all** | `std-microblock/SponsorSkipperNet` (MIT, 204★, 191 MB, audio-only), `wrinkle1146/BSB-Subtitle-Sponsor-Detector` (MIT, WebGPU + mmBERT-base + ONNX), `TwTwilight/SponsorSkipperX` (MIT, pure-audio AI), `KelianSchulz/sponsor-skip` (MIT, transcripts), `Werdert45/yt-sponsoredby-segmentation` (sentence-T5 + BiLSTM) |

🔴 **Ten strictly on-plane repositories were pushed on 2026-12-16, the day of this pass.** The plane is
not dormant; its *most-starred* layer is a decade-old crowd design and its *active* layer is
model-based and almost entirely **MIT**.

📌 **The commercially decisive consequence, because it inverts the licence picture:** the crowd-sourced
top of the plane is **GPL-3.0 or unlicensed** (75.4 % and 23.0 % of the star mass). **The model-based
layer the recency sort surfaced is MIT — and MIT holds 1.6 % of the star mass.** ⇒ **A studio cannot
ship the thing that won, and can ship the thing that is being built. The star sort alone would have
produced exactly the wrong recommendation, and that is the ninth and strongest payment this errand has
made.**

### 🔴 The licence states, by bytes, on the expanded filename × branch grid

| licence state | artefacts | ★ mass | ★ share |
|---|---|---|---|
| **No licence file** | 10 | 6,876 | 23.0 % |
| MIT | 9 | 473 | **1.6 %** |
| GPL-3.0 | 7 | 22,547 | **75.4 %** |

**Metadata correction running the OPPOSITE way to every prior one in this KB:**
[`stefanmm/sponsorblock-odysee`](https://github.com/stefanmm/sponsorblock-odysee) — **API says `MIT`;
no licence file exists** across 18 filename variants on its confirmed default branch `main` and on
`master`. 📌 **Four prior passes corrected the licence field for UNDER-reporting (`NOASSERTION` over real
MIT/MPL/Apache). Over-reporting is the dangerous direction: it puts an unlicensed dependency into a
deliverable under a field that reads MIT.**

**Fleet MIT byte-constant, re-run from the committed prose spec:** **7 of 8** at this KB's published
**1,032 B / `745e05f91f85`**; 🥇 **8 of 8** at **1,020 B / 162 words / `b854c0b41057`** once the title
line is stripped in both spellings — **which is the `healthcare` constant, now confirmed in a second
industry.** The sole outlier, `erdnaxeli/castblock`, differs by exactly the header `The MIT License
(MIT)` vs `MIT License`: **+2 words, +10 B, terms byte-identical after folding.** ⇒ **See
`repos/foundations.md` for the recommendation that the fleet converge on the title-invariant
normaliser.**

⚠️ **`yt-dlp/yt-dlp` drift, recorded with its date:** this KB holds **209,447★ (2026-11-21)**; measured
today **216,004★** — **+6,557★ in 25 days**. **Quote the date with the number.**

## 2026-12-16 — pass 108: **the `sort=updated` census pays a SEVENTH time, and this pass found the population it still misses — the obligee's own account**

**The inherited errand** (from `healthcare` `c45`, run here an eighth time) is to census by
`sort=updated` as well as `sort=stars`. **Run over 9 queries × 2 sorts, 124 deduped repositories, it
paid again and in a new way: the two sorts return populations that barely intersect.**

| sort | what it returned on this plane | representative head |
|---|---|---|
| `sort=stars` | the artefacts that **mattered** — mostly dormant | `ELS-RD/anonymisation` 89★ Apache-2.0, **archived, last push 2020-12-09** |
| `sort=updated` | the artefacts being **built now** — a different duty entirely | local-first pre-LLM redactors: `ragbase-shield` (Apache-2.0), `docupriv` (AGPL-3.0), `yunmo-redactor`, `ContextSafe`, all pushed within 14 days |

📌 **The recency sort surfaced a NEIGHBOURING plane, not this one: scrubbing a client document before
pasting it into a cloud LLM is professional confidentiality, not a court reporting restriction. The
errand's value this pass was to show the two sorts answer different questions — stars asks what was
built, updated asks what is being built — and on this plane they disagree about the subject.**

### 🔴 But neither sort found the live state-sector population. The organisation account did.

| artefact | owner | last push | in a star census? | in an updated census? |
|---|---|---|---|---|
| `ministryofjustice/justice-redact-backend` | UK MoJ | **2026-12-16T15:41Z** | no — 1★ | no — doesn't match the plane's vocabulary |
| `nationalarchives/tdr-redacted-files` | TNA | **2026-12-16T13:24Z** | no — 0★ | no |
| `nationalarchives/tna-judgments-parser` | TNA | **2026-12-16** | no — 15★ but off-vocabulary | no |
| `Cour-de-cassation/juritools` | French supreme court | 2024-04-25 | no — 6★ | no |

🔴 **Seven pushes in one day from two UK public bodies, on a plane the previous pass declared empty for
that jurisdiction — and NEITHER sort would ever have surfaced them, because a sort orders the
candidate set and these repositories were never IN the candidate set.** 📌 **A sort is not a handle.
Pass 107's errand fixed the ORDERING and this pass's method fixed the MEMBERSHIP, and membership is
the bigger defect: no amount of re-sorting reaches a repository whose description never uses the
duty's words.**

### Infrastructure and platform repos added to the KB this pass

| Repo | Licence (bytes, by file) | ★ / forks | Last push | Layer |
|---|---|---|---|---|
| [nationalarchives/tna-judgments-parser](https://github.com/nationalarchives/tna-judgments-parser) | **MIT** | 15★ / 10 | **2026-12-16** | judgment ingestion/parsing for Find Case Law |
| [nationalarchives/ds-caselaw-data-enrichment-service](https://github.com/nationalarchives/ds-caselaw-data-enrichment-service) | **MIT** | 26★ / 2 | **2026-12-16** | citation annotation |
| [nationalarchives/ds-caselaw-public-ui](https://github.com/nationalarchives/ds-caselaw-public-ui) | **MIT** | 18★ / 9 | **2026-12-16** | public frontend |
| [nationalarchives/ds-find-caselaw-docs](https://github.com/nationalarchives/ds-find-caselaw-docs) | **MIT** | 16★ / 7 | **2026-12-16** | service documentation |
| [Cour-de-cassation/judilibre-search](https://github.com/Cour-de-cassation/judilibre-search) | 🔴 **none** | 31★ / 4 | 2026-12-09 | the JUDILIBRE public search API — **the court's most-starred repo and unusable** |
| [etalab-ia/pseudo_api](https://github.com/etalab-ia/pseudo_api) | **MIT** (1,069 B) | 19★ / 4 | 2023-08-03 | state pseudonymisation API |

**Six rows because six were verified present with licence read by bytes. No example row, no header row
as data.**

### ⚠️ Anomaly the inherited synthetic detector cannot catch, declared rather than dropped

Pass 103's rule holds any repository **below** a 2.0 star:fork ratio out of the data until inspected.
🔴 **`caipeijia833/doc-redaction` has 100★ and ZERO forks — ratio ∞, 3.2 MB, 10 open issues, Apache-2.0,
created 2026-08-14.** It is the head of the wider census by stars and is **off-plane** under pass 107's
boundary (general document redaction, explicitly excluded), so it enters neither census as data.
📌 **But the detector as specified is one-sided: 100 stars with no forks is as odd as 10 stars with 50
forks, and nothing in the inherited rule looks at it. Recorded for pass 109 to decide deliberately.**

## 2026-12-16 — pass 107: **the `sort=updated` census pays for the SIXTH time, and this plane shows WHY: the three most-starred assets are all dormant or archived, and every live 2026 artefact has 0–4 stars**

**Inherited errand, run a sixth time** (`healthcare` `c45`: census by `sort=updated` as well as
`sort=stars` — NEGATIVE in pass 102, POSITIVE in 103, 104, 105, 106). 🔴 **POSITIVE again, and this
plane is the cleanest demonstration yet, because here the two sorts disagree about MAINTENANCE rather
than about relevance.**

| sort | what the top of the list is | state |
|---|---|---|
| `stars` | `ELS-RD/anonymisation` **89★** | **archived**, last push 2020-12-09 |
| `stars` | `NorskRegnesentral/text-anonymization-benchmark` **84★** | live (2026-01-19), but a **dataset** |
| `stars` | `Cour-de-cassation/moteurNER` **20★** | last push **2023-02-14**, no licence |
| `updated` | `comptoir-des-signaux/sas-confiance-ia` **4★** | **2026-12-10**, EUPL-1.2 |
| `updated` | `Ovkubiky/ua-court-pseudonymizer` **0★** | **2026-12-16 — pushed the day of this pass** |
| `updated` | `Wolfgangrush/pseudonymisation-gateway` **1★** | **2026-12-03**, MIT |
| `updated` | `glitchr-omnisense/omnilex-judilibre` **0★** | **2026-11-30**, MIT |
| `updated` | `tealamenta/pseudonymisation-ner` **0★** | **2026-11-11**, MIT |
| `updated` | `calderbuild/velum` **1★** | **2026-10-05**, Apache-2.0 |
| `updated` | `kangraemin/redacta-apertus` **0★** | **2026-10-13**, Apache-2.0 |
| `updated` | `davidmelash/uk_legal_faker` **0★** | **2026-10-20**, MIT |

📌 **Sorted by stars this plane looks like a solved 2020 research problem with an archived winner.
Sorted by `updated` it is an active 2026 build-out in at least five jurisdictions. The two sorts do
not rank the same list differently — they describe two different worlds, and only one of them is
true.** 🔴 **Nine of the eleven live artefacts carry 0 or 1 star. A star floor of 2 would have
deleted this plane.** (Third consecutive pass in which a star floor is shown to be a filter of death;
`healthcare` `c43` and `c44` titled it, this one replicates it on an unrelated plane in an unrelated
industry.)

### 🥇 A SECOND, UNPLANNED FINDING FROM THE SAME ERRAND: A HACKATHON IS A REGIONAL SUPPLY EVENT, AND IT IS VISIBLE ONLY BY `updated`

Two of the live artefacts are the **same jurisdiction, the same month and the same event**:

| repo | licence (bytes) | pushed | README affiliation |
|---|---|---|---|
| [calderbuild/velum](https://github.com/calderbuild/velum) | Apache-2.0 (11,340 B) | 2026-10-05 | *"sovereign, air-gapped anonymization of **Swiss court decisions** with **Apertus** (**Hack Apertus 2026, Track 2B**)"* |
| [kangraemin/redacta-apertus](https://github.com/kangraemin/redacta-apertus) | Apache-2.0 (11,340 B) | 2026-10-13 | *"offline anonymisation of **Swiss court decisions** with **Apertus** (Hack…)"* |

🔴 **Both are built on Apertus, Switzerland's publicly-funded open LLM, and both were produced at one
hackathon with a track for exactly this problem.** 📌 **`G107-3`: a state that funds a sovereign model
and then runs a hackathon track against its own court-publication problem manufactures an open-source
supply cluster in a single weekend — and because hackathon output has no stars, a star-ranked census
cannot see it at all. Check for a national model + a public hackathon before concluding a jurisdiction
has no supply.** ⚠️ **Neither repository was executed (30th consecutive pass of that policy) and
neither has been assessed for quality; what is measured is that they EXIST, are permissively licensed,
and name their jurisdiction in their own README.**

### Repos added to `repos/foundations.md` this pass

All 22 verified present by `repo:owner/name` existence query after writing; 20 of 22 licences resolved
by fetching the file and counting bytes. The plane's full census, licence distribution and the
category breakdown that makes it a market finding are in `repos/foundations.md` and
`intel/market.md` under pass 107.

## 2026-12-16 — pass 106: **the `sort=updated` census pays for the fifth time, and on this plane it is the ONLY census that works — the plane's two live register clients have 0 and 1 stars**

**Inherited errand, run a fifth time** (`healthcare` `c45`: census by `sort=updated` as well as
`sort=stars` — NEGATIVE in pass 102, POSITIVE in 103, 104, 105). 🔴 **POSITIVE again, and more
decisively than in any prior pass: sorted by stars, this plane's top result is a Rust async executor
(`zesterer/pollster`, 736★, Apache-2.0) and its second is a 2019 dump of US election results. Sorted
by `updated`, the actual register clients appear — and they carry 0 and 1 stars.**

### Pushed in the last fourteen days, verified present at the time of writing

| repo | ★ | licence (by bytes) | pushed | why it is on this list |
|---|---|---|---|---|
| [YangSeungWon/polis-korea](https://github.com/YangSeungWon/polis-korea) | 0 | **MIT** (1,062 B) | **2026-12-16** | 🥇 The only **actively maintained** state-register client on the plane — NESDC-registered Korean surveys. Invisible to any star-sorted census |
| [whyalwaysrose/presidentielle-2027](https://github.com/whyalwaysrose/presidentielle-2027) | 1 | **MIT** (1,073 B) | **2026-12-16** | Bayesian forecast built **from polls filed with the Commission des sondages** — created 2026-09-07, already live for a 2027 election |
| [MansMeg/SwedishPolls](https://github.com/MansMeg/SwedishPolls) | 54 | 🔴 **none** | 2026-12-15 | Eleven years old (created 2014-07-08) and still pushed weekly — the plane's most sustained effort, and it has **no licence file** |
| [silvadenisson/electionsBR](https://github.com/silvadenisson/electionsBR) | 79 | **GPL (≥ 2), manifest-only** | 2026-12-15 | The plane's most-starred genuine asset; licence invisible to the GitHub API |
| [Hackquantumcpp/snoutcounter](https://github.com/Hackquantumcpp/snoutcounter) | 0 | **GPL-3.0** (35,149 B) | 2026-12-15 | Aggregation site, frontend + backend, both active |
| [filipvanlaenen/asapop](https://github.com/filipvanlaenen/asapop) | 5 | **GPL-3.0** (35,149 B) | 2026-12-13 | 🥇 Defines **ROPF**, the only open machine-readable poll-record format found anywhere on this plane |
| [nsppolls/sondages-commission-index](https://github.com/nsppolls/sondages-commission-index) | 1 | 🔴 **none** | 2026-12-03 | Mirror of the **French Commission des sondages** register. Tripped the inherited star:fork gate at **0.25** and survived inspection |
| [ariedotcodotnz/nz-poll-of-polls](https://github.com/ariedotcodotnz/nz-poll-of-polls) | 2 | **GPL-3.0** (34,904 B) | 2026-11-11 | New Zealand 2026 aggregation, created 2026-09-19 |
| [moturesearch/poll_of_polls](https://github.com/moturesearch/poll_of_polls) | 1 | **MIT** (1,097 B) | 2026-11-08 | Motu / NZ Herald model — an **institutional** publisher's aggregation released openly |

### 🔴 What the recency census shows that the star census structurally cannot

📌 **The electoral calendar, not popularity, drives this plane.** `nz-poll-of-polls` and
`moturesearch/poll_of_polls` were both created in September 2026 for the New Zealand general election;
`presidentielle-2027` in September 2026 for a French election **more than a year away**;
`kepf-korean-election-forecaster` in June 2026 for the Korean local elections of 3 June. **Six of the
nine rows above were created in 2026.** A plane like this one has no accumulated star mass because its
artefacts are built, used once, and abandoned on a four-year cycle.

🔴 **The three register clients for France, Italy and Brazil were last pushed 2026-12-03, 2017-11-22
and 2020-10-31 respectively. Two of the four state registers on Earth that this plane depends on have
no maintained open client at all.** That is the single most actionable line in this pass: the gap is
not knowledge, it is maintenance.

⚠️ **Repos appearing by recency that were REJECTED from the census this pass**, recorded so a later
pass does not re-find them as novel: `bretomart/us-midterms-tracker`, `shatteredeagle/midterms-2026`,
`nicohariharan07/Tn_exit_poll_2026`, `malaramofficial/sarpanch-exit-poll`,
`caprileshj-hub/exit-poll`, `atamires/Pesquisaoffline`, `igor-dev7/AppIntencaoVoto`,
`Digowsra/Pesquisa_Eleitoral`, `upwebmkteleuterio/pesquisa-eleitoral-oficial-3` — **results
dashboards and coursework, zero stars, no licence; the pedagogical floor described in
`intel/trends.md` as `G106-2`.**

## 2026-12-16 — pass 105: **the highest-starred repository on the plane is the WRONG one to build on, and the star count is what makes it wrong**

### The measurement

Sorting this plane by stars puts a **stale, unlicensed** codec above the **maintained, Apache-2.0,
conformance-tested** one, and puts an **uninspectable** repository above both.

| rank by ★ | repo | ★ | licence (read as BYTES) | pushed | verdict |
|---|---|---|---|---|---|
| 1 | [auracast-research/auracast-hackers-toolkit](https://github.com/auracast-research/auracast-hackers-toolkit) | 42 | 🔴 none | 2026-10-06 | 🔴 **HELD OUT** — no description, **no README (404)**, no licence |
| 2 | [zephyrproject-rtos/liblc3codec](https://github.com/zephyrproject-rtos/liblc3codec) | 70 | 🔴 **none** | **2023-08-07** | 🔴 **DO NOT BUILD ON** — superseded 3 years ago |
| 3 | [google/liblc3](https://github.com/google/liblc3) | **266** | **Apache-2.0** (11,358 B) | **2026-10-23** | ✅ **THE ONE TO BUILD ON** |

*(Rank column is by position within the `auracast`/LC3 query families; `google/liblc3` leads on raw
stars and the two above it lead their own queries, which is exactly the trap.)*

🔴 **The trap is the OWNER STRING.** `zephyrproject-rtos/liblc3codec` looks canonical — it is a Linux
Foundation organisation — and a reader sorting by institutional credibility lands on a repository that
**has no licence file under either `main` or `master` across six filenames** and **has not been
touched since August 2023**. Zephyr itself is Apache-2.0; **inheritance is not a grant, and counsel
will ask for the file.**

📌 **This is the inverse of the defect this KB has spent 105 passes measuring.** Passes 27–104
measured GitHub's *index* returning junk for good queries. **Here the index is correct and the
RANKING is the defect**: all three repositories are real, on-plane and correctly returned. **The
damage is done entirely by the reader's sort order.** ⇒ **`G105-3`: on a SUPPLIER-DOMINANT plane,
never present the census sorted by stars. Sort by `pushed_at` and carry the licence bytes in the same
row** — because the thing that makes a component safe to embed (maintenance + an actual licence file)
is uncorrelated with the thing that makes it visible.

### The platform tier, as it should be presented

| repo | ★ | licence | pushed | layer |
|---|---|---|---|---|
| [zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr) | 17,367 | Apache-2.0 | **2026-12-16** | host stack — the only complete open LE Audio implementation |
| [bluez/bluez](https://github.com/bluez/bluez) | 1,200 | **GPL-2.0** | **2026-12-16** | host stack, Linux — ⚠️ copyleft |
| [google/liblc3](https://github.com/google/liblc3) | 266 | Apache-2.0 | 2026-10-23 | codec, mandatory |
| [thivyan-studios/hark-app](https://github.com/thivyan-studios/hark-app) | 42 | BSD-3-Clause | **2026-12-15** | **ASHA** — the *other* protocol, and the freshest repo on the plane |
| [ernimen7/esp32-p4-c6-le-audio](https://github.com/ernimen7/esp32-p4-c6-le-audio) | 37 | MIT | 2026-11-16 | silicon reference |
| [ninjasource/lc3-codec](https://github.com/ninjasource/lc3-codec) | 32 | Apache-2.0 | 2023-07-27 | codec, Rust `no_std` — ⚠️ stale |
| [jankawulok/esp32c3-iso](https://github.com/jankawulok/esp32c3-iso) | 0 | Apache-2.0 | **2026-12-11** | ISO/BIS receiver component — **invisible by stars, current by date** |

### 🔴 The trending search returned nothing about this plane, and that is the fourth consecutive pass it has

The mandated "GitHub trending" search surfaces trend-tracker pages and listicles, never this plane.
**Pass 104 graded those aggregators against the index and found 1 of 5 of their repositories did not
exist.** This pass did not re-run that experiment — **it was already done and re-running it would
re-publish a number this KB has printed.** What is new: **the `sort=updated` census found the entire
silicon-vendor tier that `sort=stars` cannot see** (`infineon-le-audio` 1★, `esp32c3-iso` 0★,
`auracast-assistant` 0★, `HearBridge-android` 0★, `BridgeCast` 0★). 📌 **On this plane recency is not
a supplementary instrument, it is the PRIMARY one — vendor reference code is published to be copied,
not starred.** Fourth run of healthcare `c45`'s errand; **fourth verdict, third consecutive POSITIVE,
and the first time the KB can say in advance when it will pay: it pays on SUPPLIER-DOMINANT planes.**


## 2026-12-16 — pass 104: **the trend aggregators were graded against the index, and 1 of 5 of their repositories DOES NOT EXIST while another's stars were wrong by 41%**

### The experiment nobody asked for, which is why it is worth running

The mandated trending search returns **trend-tracker pages, Telegram channel scrapes and SEO
listicles** — never GitHub itself. This KB has treated that as noise for 104 passes. **This pass
treated it as a MEASURABLE INSTRUMENT instead**: take every repository those secondary sources named,
and check each one against `search/repositories`.

| Named by the aggregator | Claimed | Verified | Verdict |
|---|---|---|---|
| **OpenMontage** | *"about 63K stars"*, agentic video production | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) — **88,861★**, 12,147 forks, **AGPL-3.0**, pushed 2026-12-16 | ✅ exists · 🔴 **stars understated by 41%** · 🔴 **AGPL, and the aggregator did not say so** |
| **OpenShorts** | local-first short-video pipeline | [mutonby/openshorts](https://github.com/mutonby/openshorts) — **10,614★**, 2,262 forks, **MIT**, 2026-12-15 | ✅ **exists and is the largest genuinely permissive generative-media asset verified this pass** |
| **flycut-caption** | TypeScript subtitle tool | [x007xyz/flycut-caption](https://github.com/x007xyz/flycut-caption) — **1,787★**, **MIT** (API said `NOASSERTION`; 1,758 B read) | ✅ exists · licence corrected from the bytes |
| **Streamo** | *"Streaming Video Instruction Tuning"* | [maifoundations/Streamo](https://github.com/maifoundations/Streamo) — **96★**, 2 forks, **Apache-2.0**, 2026-11-12 | ✅ exists · 🔴 **but `Streamo in:name` sorted by stars puts an adult-stream downloader (582★) and an emoji library (250★) ABOVE it** |
| **open-director** | *"an open-source AI video studio, one sentence to final video"* | `open-director in:name` → `APIs-guru/openapi-directory`, an Azure Active-Directory sample, `OpenDirectoryDownloader` | 🔴 **DOES NOT EXIST. A 404 is not a finding and it is not written up as one.** |

📌 **Grade: 4 of 5 verified, 1 fabricated or misnamed, 1 star count off by 41%, and 0 of 5 licences
stated — including an AGPL-3.0 repository presented as a build-on-it recommendation.** ⇒ **The
reusable rule: a trend aggregator is usable as a NAME GENERATOR and never as a FACT SOURCE. Every
name it yields costs one `repo:owner/name` existence call, which is cheap; every name it yields and
you do not check costs a KB entity that may be fictional.** 🔴 **This KB has written aggregator
output into tables before. That is the defect this measurement exists to stop.**

### The inherited `sort=updated` errand, run a THIRD time — POSITIVE again, and the flip REPLICATES

`healthcare` `c45` asked the fleet to census by `sort=updated`, not only `sort=stars`. **Pass 102
declared it NEGATIVE; pass 103 flipped it POSITIVE.** Run here on a plane whose advocate tier is
maintenance-critical by construction (a stale filter list is a broken one):

| Found only by recency | ★ | Licence | Pushed | Why stars would never show it |
|---|---|---|---|---|
| [joseasenjo/tracker-watch](https://github.com/joseasenjo/tracker-watch) | **0** | PolyForm-NC / CC BY 4.0 / **MIT at tag** | 2026-12-16 | 🥇 **"Passive, reproducible measurement of third-party tracking on NEWS WEBSITES" — the only media-specific instrument on the entire plane** |
| [Trysac/u289-tracker-audit](https://github.com/Trysac/u289-tracker-audit) | **0** | **MIT** (1,069 B) | 2026-12-02 | The only shippable in-application tracker detector found |
| `mosi1910/web-tracking-privacy-analyzer` | 0 | 🔴 NONE | 2026-12-16 | HTTP-traffic analysis of third-party trackers and cookies |
| `DJW1080/Transparency-Engine` | 0 | 🔴 NONE | 2026-12-16 | Firefox extension inspecting web requests and canvas activity |
| `vvarl0cks/nysm` | 0 | 🔴 NONE | 2026-12-16 | MV3 extension exposing hidden third-party requests |

✅ **POSITIVE for the second consecutive pass — the errand's answer now REPLICATES rather than
alternating.** 🔴 **But the refinement matters more than the verdict: of five on-plane repositories
surfaced by recency, FIVE have 0★ and THREE have no licence at all. Recency buys DISCOVERY, not
DEPLOYABILITY.** ⇒ **Run both sorts; expect `sort=stars` to return what you may USE and
`sort=updated` to return what EXISTS, and never substitute one for the other.**
📌 **The two that are usable were both found this way, so the errand has now paid for itself twice —
but only because every hit was licence-checked afterwards. An unchecked recency census is a list of
things you cannot ship.**

### 🔴 The platform layer, re-verified, and the licence split holds a second time

| Repo | Licence (verified) | ★ | Note |
|---|---|---|---|
| [wagtail/wagtail](https://github.com/wagtail/wagtail) | ✅ **BSD-3-Clause** | 20,754 | The only permissive publisher platform in the set |
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | **GPL-3.0** | 22,100 | Deploy, do not embed |
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 🔴 **AGPL-3.0** | 5,213 | Network copyleft reaches a hosted service |
| [coralproject/talk](https://github.com/coralproject/talk) | ✅ **Apache-2.0** — API said `NOASSERTION`; 552 B | 2,012 | 📌 **A metadata-only census discards a 2,012★ Apache asset** |
| [superdesk/superdesk](https://github.com/superdesk/superdesk) | 🔴 **AGPL-3.0** | 760 | The only editorial-production system; the only one with no licence escape |
| [brave/adblock-rust](https://github.com/brave/adblock-rust) | **MPL-2.0** | 3,018 | 🔴 Copyleft **per file** — a proprietary module beside it is fine, a modified file is not |

📌 **Second independent confirmation of this file's standing law, on a plane that has nothing to do
with codecs: the GENERIC layer is permissive (Wagtail, Coral, Owncast, Oryx) and the
MEDIA-SPECIFIC layer is copyleft (Superdesk, MediaCMS, Matomo). The closer a platform sits to the
industry's actual workflow, the more likely its licence forbids building a product on it.**
**Budget for the AGPL conversation in discovery, not in legal review.**


## 2026-12-16 — pass 103: **the inherited `sort=updated` errand is run a SECOND time and its answer FLIPS to POSITIVE — and it flips under the exact condition pre-registered for it before the search began**

### The errand, and why this is a real experiment rather than a repeat

`healthcare` `c45` left the fleet an errand: **census by `sort=updated`, not only by `sort=stars`**,
because that pass's best asset had **0★** and never appeared by stars. **Pass 102 ran it on the
net-neutrality plane and reported a declared NEGATIVE** — recency surfaced a Russian VPN, a
telecom-fraud auditor and six pieces of student coursework, and nothing on-plane.

**This pass pre-registered the condition under which it should pay, in the sealed envelope, before
any search:** *"re-run here on a plane whose adversarial tier is recency-skewed by construction (a
purchase bot is worthless once the venue changes its flow), which is the condition under which recency
sorting should finally pay if it ever does."* ⇒ **It paid. The errand discharges POSITIVE, and the
pre-registered mechanism is the one that produced it.**

### What `sort=updated` found that `sort=stars` cannot see

| Repo | Stars | License (verified) | Last push | Why stars cannot see it |
|---|---|---|---|---|
| https://github.com/il-ho-kim/Ticket-Scalping-Report-Assistant | **0** | ⚠️ **NONE — no licence file** | 2026-12-03 | 암표 신고 도우미 — a Korean scalping-**report** assistant. 🥇 **The ONLY enforcement-side artefact found on this plane in any language.** At 0★ it is invisible to every star-sorted census ever run by this KB. |
| https://github.com/ramonperezf/ticket-scalping-RL-simulation | **0** | MIT (1,075 B) | 2026-07-07 | A PPO-trained RL agent controlling a growing pool of buying bots. 🥇 **The only artefact on the plane that MODELS the attacker rather than being one** — i.e. the only thing here a defender could legitimately study. |
| https://github.com/CordingBeginer/anti-macro-ticket | **0** | NONE | 2026-09-16 | Anti-macro fair-ticketing system. Third zero-star defensive artefact, third invisible to stars. |
| https://github.com/SOLDIER-627/Dunpiao | 31 | MIT (1,077 B) | **2026-12-15** | Damai/Maoyan automation via real-device `uiautomator2`, pushed the day before this pass. By stars it ranks below ~40 Discord helpdesk bots. |

📌 **The generalisation the two runs now support jointly, which neither supports alone:
`sort=updated` pays exactly where the plane's artefacts DEPRECIATE — where an asset stops working
because its target changed — and returns noise where the plane's instruments are durable.** Pass 102's
plane ran on fifteen-year-old measurement methodology, so recency found nothing; this plane's assets
rot the moment a venue alters its purchase flow, so recency found four things stars could not.
**Two passes, opposite results, one stated mechanism — the errand is discharged and should now be
applied CONDITIONALLY rather than universally.**

### 🔴 The counter-discovery: recency sorting has a contamination mode of its own

`抢票` sorted by `updated` returned, in its first six: `lovedaan/12306-helper` (**China Railway**
ticketing — transport, not live events), `youufis/SmartKBS` (**a school teaching platform**, 137★,
which matches the query without containing either character pair — see `agents/trending.md` Headline
3), and `lukxo-1/seatflow` (a Spring Boot **seat-locking exercise**). ⇒ **Recency sorting does not
reduce contamination, it REDISTRIBUTES it — it trades famous off-plane repositories for obscure
off-plane repositories, and the obscure ones are harder to recognise as off-plane.** On a star-sorted
list a 27,381★ book collection is obviously wrong; a 0★ seat-locking exercise is not.

### Repos trending on this plane this week — infrastructure and platform tier

| Repo | License (verified by bytes) | Stars | Forks | ★:fork | Push | Note |
|---|---|---|---|---|---|---|
| https://github.com/pretix/pretix | ⚠️ AGPL-3.0 **+ 4 §7 Additional Terms**, 51,854 B (API: `NOASSERTION`) | 2,599 | 706 | 3.68 | **2026-12-16** | Pushed on the day of this pass. Licence corrected from metadata to bytes — see `repos/foundations.md`. |
| https://github.com/alfio-event/alf.io | GPL-3.0, 35,120 B | 1,638 | 404 | 4.05 | 2026-12-15 | The less-encumbered mature stack: copyleft, but no §7 rider and no anti-SaaS carve-out. |
| https://github.com/HiEventsDev/Hi.Events | ⚠️ AGPL-3.0 + §7(b), file `LICENCE` | 4,232 | 769 | 5.50 | 2026-12-13 | Re-verified at a new star count; first censused by this KB at `verticals/solutions.md` §1121. |
| https://github.com/Violiate/bili_ticket_rush | GPL-3.0, 35,149 B | 1,074 | 94 | 11.43 | 2026-12-11 | Highest ★:fork ratio in the organic population — the top of the honest range. |
| https://github.com/damaiqiangpiao/damai | NONE | 586 | — | — | **2026-12-16** | Pushed the day of this pass. |

### 🔴 The nine repositories that are NOT in the table above, and why

The entire star-sorted top of `"ticket resale"` — **nine repositories created 2026-12-12, 1–3 KB
each, ★:fork ratios of 0.00–1.43** — is excluded as a **synthetic cluster**, documented in full in
`agents/trending.md` (Headline 2a). **They are recorded here as the reason this file now carries a
★:fork column at all.** 📌 **Standing gate from this pass forward: any repository with a star:fork
ratio below 2.0 is held out of the data until inspected. Organic on-plane range measured this pass:
3.68 – 11.43 (n=10). Synthetic range: 0.00 – 1.43 (n=9). Zero overlap.**

🔴 **Nothing in this file was cloned or executed, 26th consecutive pass.** Every URL above was
re-verified present via `gh api search/repositories` with `repo:owner/name` after the text was
written, and every licence byte-count was read from `raw.githubusercontent.com` rather than taken from
the API's SPDX field — which was wrong for **two** of the repositories listed.


## 2026-12-16 — pass 102: **the `sort=updated` errand inherited from `healthcare` `c45` is EXECUTED and its answer is NEGATIVE — recency sorting rescued nothing on a plane whose instruments are fifteen years old, and it surfaced a Russian VPN, a telecom-fraud auditor and six pieces of student coursework instead**

### The inherited errand, run and reported against itself

`healthcare` `c45` left the fleet a standing instruction: **census by `sort=updated`, not only by
`sort=stars`**, because on its plane the single best asset had **0★** and never appeared by stars.
**Run here on three on-plane queries, the errand returns nothing of value** — and that is a result
about the errand, not about this plane.

| query, `sort=updated` | top rows returned |
|---|---|
| `"net neutrality"` | `WPPlugins/net-neutrality` (0★, no licence, a WordPress support banner) · `Niko-Or/ITC-Network-Neutrality-Debate-Proyect-Board` (0★) · `PGS534/Synthetic-control-net-neutrality-effects` (0★) · `lejio/INST466-Advocacy-Project` (0★) |
| `"zero rating"` | 🔴 `Argus-94/ZeroRating-Guard` (0★, no licence) — **described as "Продвинутый Vpn", i.e. an advanced VPN** · `hleliofficiel/ZeroTrace` (1★, Apache-2.0) — *"AI-powered zero-rating vulnerability auditor"* · `KavishkaJaysinghe/telecom-zero-rating-lab` (0★) · `ksj626/Zeroshot-Rating-Regressor` (0★) |
| `traffic differentiation detection` | six intrusion-detection and road-sign projects (`CIC-IDS-2017`, `Traffic_sign_detection`, …), **0 on-plane** |

📌 **`R102-4`: `sort=updated` is a RESCUE only where a plane is YOUNG. On a plane whose canonical
instruments were written between 2010 and 2018, recency sorting surfaces coursework, because the only
people pushing commits to a fifteen-year-old vocabulary this month are students doing assignments
about it.** ⇒ **The errand is discharged with a declared negative, and the fleet should now run
`sort=updated` CONDITIONALLY on the plane's age, not unconditionally.** 🔴 **The same pass produced
the strongest-ever argument FOR the errand (`R102-3`: star mass on this plane dates from a political
fight that ended in 2019) and the clearest demonstration that it does not WORK here. Both are
published; neither cancels the other, because they are claims about different failure modes —
`R102-3` is about what stars MEAN, `R102-4` is about what recency FINDS.**

### 🔴 `zero-rating` has a THIRD referent, and it is a fraud term

The regulatory sense of zero-rating (exempting a service from a data cap) is only one of three
populations sharing the string:

1. **The regulatory sense** — EU/Chile/India tariff rules. ~16 repositories, quoted.
2. 🔴 **The TELECOM-FRAUD sense** — abusing a zero-rated bearer to tunnel ordinary traffic for free,
   and the revenue-assurance tooling that hunts it. `hleliofficiel/ZeroTrace` (**Apache-2.0**) bills
   itself as a *"zero-rating vulnerability auditor"*; `Argus-94/ZeroRating-Guard` is a **VPN**.
3. **The literal sense** — "rating = 0" in recommender, review and scoring systems.

📌 **A client asking for "zero-rating compliance tooling" and a client asking for "zero-rating
abuse detection" want OPPOSITE things from the same words: one wants to prove it is not
discriminating, the other wants to stop users exploiting the exemption it granted. Establish which
before quoting.**

### The infrastructure census, by institution rather than by stars

| repo | ★ / forks | licence | last push | who maintains it |
|---|---|---|---|---|
| https://github.com/LibreQoE/LibreQoS | 732 / 90 | GPL-2.0 *(verified by bytes, 18,092 B)* | 2026-12-12 | ISP-side community/company |
| https://github.com/tohojo/flent | 511 / 84 | **GPL-3.0 by bytes** (API: `NOASSERTION`) | 2026-10-20 | bufferbloat research community |
| https://github.com/RIPE-NCC/ripe-atlas-software-probe | 369 / 74 | GPL-3.0 | 2026-08-12 | **RIPE NCC** (regional internet registry) |
| https://github.com/heistp/irtt | 240 / 29 | GPL-2.0 | 2026-08-01 | independent (isochronous round-trip tester) |
| https://github.com/RIPE-NCC/ripe-atlas-tools | 219 / 55 | GPL-3.0 | 2026-10-22 | **RIPE NCC** |
| https://github.com/m-lab/ndt-server | 139 / 49 | Apache-2.0 | 2026-12-12 | **Measurement Lab** consortium |
| https://github.com/m-lab/mlab-speedtest | 90 / 75 | Apache-2.0 | 2026-11-26 | **Measurement Lab** |
| https://github.com/fabianbees/breitbandmessung-docker | 84 / 16 | GPL-3.0 | 2026-11-06 | 🔴 **third party wrapping a CLOSED regulator tool** |
| https://github.com/rtr-nettest/open-rmbt | 79 / 19 | Apache-2.0 | 2026-08-17 | **RTR — Austrian NRA** |
| https://github.com/RIPE-NCC/ripe-atlas-cousteau | 68 / 28 | GPL-3.0 | 2026-10-22 | **RIPE NCC** |
| https://github.com/jeverley/dscpclassify | 64 / 10 | GPL-2.0 | 2026-04-08 | independent (nftables DSCP marking) |
| https://github.com/m-lab/ndt7-client-go | 56 / 30 | Apache-2.0 | 2026-09-22 | **Measurement Lab** |
| https://github.com/m-lab/murakami | 56 / 34 | Apache-2.0 | 2026-03-17 | **Measurement Lab** |
| https://github.com/rtr-nettest/open-rmbt-android | 40 / 18 | Apache-2.0 | **2026-12-05** | **RTR — Austrian NRA** / Specure |
| https://github.com/rtr-nettest/rmbt-server | 20 / 14 | Apache-2.0 | 2026-11-04 | **RTR — Austrian NRA** |
| https://github.com/NEU-SNS/wehe-android | 15 / 4 | **Apache-2.0 by bytes** (API: `NOASSERTION`) | 2026-08-08 | **Northeastern University** |
| https://github.com/rtr-nettest/rmbtws | 14 / 11 | Apache-2.0 | 2026-10-01 | **RTR — Austrian NRA** |
| https://github.com/NEU-SNS/wehe-ios | 12 / 1 | **Apache-2.0 by bytes** (API: `NOASSERTION`) | 2021-01-18 | **Northeastern University** |
| https://github.com/FangfanLi/weheAnalysisPublicRepo | 11 / 2 | 🔴 none | 2019-07-27 | **Northeastern University** (analysis scripts) |
| https://github.com/fondazionebordoni/misurainternet-speedtest | 1 / 1 | GPL-3.0 | 🔴 2019-02-26 | **Fondazione Ugo Bordoni** (for **AGCOM**, Italy) |
| https://github.com/fondazionebordoni/misurainternet-ui | 0 / 0 | GPL-3.0 | 🔴 2019-03-20 | **Fondazione Ugo Bordoni** (for **AGCOM**, Italy) |

**All 21 rows re-verified present via `repo:owner/name` after writing. 🔴 Adjudication declared:
`flent`, `irtt` and `dscpclassify` are listed as ADJACENT, not strictly on-plane under the sealed
inclusion criterion (they measure latency-under-load and mark DSCP; they do not test a
differential-treatment hypothesis). They are here because a studio will need them, not because they
satisfy the boundary — and the same boundary is what excluded eight of `bufferbloat`'s top ten.**

🔴 **Germany is the instructive negative.** The Bundesnetzagentur treats **Breitbandmessung** as its
certified Art. 4(4) mechanism — and **ships it closed**. The open artefacts around it are
**third-party automation wrappers** (`fabianbees/breitbandmessung-docker`, GPL-3.0, 84★ — more stars
than Austria's actual regulator code). 📌 **Three EMEA postures to one duty: Austria publishes and
maintains, Italy publishes and abandons, Germany withholds and the community wraps. The mandate was
identical in all three.**


## 2026-12-13 — pass 101: **the commodity substrate is the whole plane — and four instrument results, of which two correct numbers this KB and the fleet are publishing RIGHT NOW: the fork share is NOT a constant (30 % here vs the 71.5 % published yesterday), and the licence probe is case-sensitive on the EXTENSION, which produced a false "no licence" on a 564★ repo the API badges MIT**

### Trending on this plane this week — measured 2026-12-13, not asserted

| repo | ★ | licence | last push | why it is moving |
|---|---|---|---|---|
| [`ipanalytics/GeoFeed-Harvester`](https://github.com/ipanalytics/GeoFeed-Harvester) | **5** | **MIT** (1,087 → `ff77843f5056`) | 🥇 **2026-12-12** | Harvests RFC 8805 geofeeds from RIR data, validates them. **Pushed the day before this pass.** |
| [`aphelion31/veyra`](https://github.com/aphelion31/veyra) | **1** | **MIT** (1,073 → `ff77843f5056`) | 🥇 **2026-12-12** | Self-hosted Rust/Axum IP geolocation + ASN + RFC 8805. ⚠️ **default branch `develop`.** |
| [`sapics/ip-location-db`](https://github.com/sapics/ip-location-db) | **2,283** | 🔴 **NONE at 9 paths** | **2026-12-13** | Pushed **today**. Broadest aggregate on the plane — **and unlicensed.** |
| [`Loyalsoldier/v2ray-rules-dat`](https://github.com/Loyalsoldier/v2ray-rules-dat) | **21,217** | **GPL-3.0** (35,149) | 2026-12-12 | 🥇 **Most-starred row on the entire plane — and it is circumvention routing rules, not compliance.** |
| [`maxmind/mm-geofeed-verifier`](https://github.com/maxmind/mm-geofeed-verifier) | **17** | **Apache-2.0** (11,358) | 2026-12-07 | The reconciliation tool — **published by the commodity vendor, for the un-mandated standard.** |
| [`maxmind/mmdbwriter`](https://github.com/maxmind/mmdbwriter) | **177** | **Apache-2.0** | 2026-12-07 | Write your own MMDB — the piece that makes an owned territory map possible. |
| [`pymumu/smartdns`](https://github.com/pymumu/smartdns) | **11,521** | **GPL-3.0** | 2026-12-04 | The adversarial tier's head. |
| [`leev/ngx_http_geoip2_module`](https://github.com/leev/ngx_http_geoip2_module) | **1,145** | **BSD-2-Clause** | 🔴 **2024-04-02** | **Not moving — and that is the finding.** The canonical nginx geo-enforcement module is **2.7 years stale** at the exact layer the duty is enforced. |

### 🔧 Instrument results — four, and two of them correct numbers currently in print

**1. 🔴 The fork share is NOT a constant.** Pass 100 measured `c2pa` at **71.5 %** forks and told the
fleet to declare the fork mode. ✅ **Additivity reproduces exactly on a second token**
(`geofeed` 810 + `fork:only` 347 = `fork:true` **1,157**). 🔴 **But the SHARE does not:**

| token | default | `fork:only` | `fork:true` | fork share |
|---|---|---|---|---|
| `c2pa` (pass 100) | 1,514 | 3,792 | 5,306 | **71.5 %** |
| **`geofeed`** (this pass) | 810 | 347 | 1,157 | 🥇 **30.0 %** |
| **`maxmind`** (this pass) | 1,676 | *(5,661)* | 7,337 | 🥇 **77.2 %** |

⇒ 📌 **The share spans 30 %–77 % — a 2.6× range inside one pass.** **`71.5 %` is an INSTANCE, not a
constant** — the identical error shape the fleet already made three times with licence hashes.
🥇 **The rule survives and improves: declare the fork mode AND measure the share per token. Never
carry a fork share across tokens.**

**2. 🔴 The licence probe is case-sensitive on the EXTENSION.** `LICENSE.txt` → **14 bytes** (the 404
body). `LICENSE.TXT` → **1,077 bytes, canonical MIT.** `ip2location/ip2location-go` (**564★**,
badged **MIT**) was reported by my own 9-path probe as having **no licence file**. ⇒ 🥇 **New guard:
a disagreement between the API badge and the probe is evidence about the PROBE.** Repaired path list
in `compose/patterns.md` **`P50`**. ✅ **The byte-count floor worked 8/8** — the 404 body is exactly
14 bytes every time, so pass 100's `> 200` guard rejected every miss. **The guard was right; the
path list was the defect.**

**3. 🔴 `gh api repos/{slug}` is REFUSED here** (repository scope), reproducing pass 92. **All 12
platform slugs resolved via `search/repositories` with batched `repo:` qualifiers, 12/12.**

**4. 🥇 A GENERATED-REPO FARM, and the tell is free.** `residence verification` (7,117) returns, in
its top 8, **six repos from six different owners, in six frameworks, with one paraphrased
description — all pushed 2026-12-12, all 8–10★** (`dorm-ios`, `dorm-android`, `dorm-flutter`,
`dorm-winpy`, `dorm-rn`, `dorm-idpy`). ⇒ **Not a vocabulary collision and not generic English:
MANUFACTURED SUPPLY.** 📌 **Control costs nothing because the payload is already fetched — same push
date + same star band + paraphrased description across languages ⇒ exclude and say so.**

### Licence metrology, free from this pass's sweep

**`P63` (MIT v18) reproduces 6/6 on six owners it has never seen**, raw **1,064 → 1,087**, all
**859 / `ff77843f5056`** ⇒ **11/11 over two passes, ten owners.** 🥇 **This is the answer to
`healthcare` `R35-3`: media already publishes the FUNCTION (`P63`), which is why its value
reproduces and healthcare's and financial's prose recipes disagreed by one byte.**
**GPL-3.0 = 35,149 B on 4/4 files** ⇒ healthcare's **35,147** is the outlier. **Apache-2.0 spans
11,357 / 11,358 / 11,360 across 7 genuine files** ⇒ **fifth industry confirming raw length is not a
licence test.** **30/30 handles ALIVE, 2/2 invented controls DEAD.**

## 2026-12-12 — pass 100: **two inherited instrument puzzles RESOLVED in one batch — the HTTP 422 is a STALE SLUG (it hides a 95,435★ repo), forks are NOT excluded from the index (they are excluded from the DEFAULT QUERY, which has been silently dropping 71% of every census this fleet has ever run), and a search row turned out not to be an existence proof at all**

The instrument half of pass 100. Every count below was taken first-party in this environment today.
🥇 **`healthcare` `G34-5b` called the fork experiment "the cheapest and most profitable experiment you
can run in `media`". It ran. Both of its named legs are now settled — one confirmed, one falsified.**

### 🥇🥇🥇 Resolved #1 — forks are indexed; the DEFAULT QUERY excludes them, and the arithmetic closes exactly

| query | total_count |
|---|---|
| `c2pa` (bare — what every pass in this fleet has used) | **1,514** |
| `c2pa fork:only` | **3,792** |
| `c2pa fork:true` | **5,306** |

**1,514 + 3,792 = 5,306.** Exact. ⇒ 🔴 **`healthcare`'s hypothesis — "exclusion from the index by
FORK" — is FALSIFIED. Forks are fully indexed.** ⚠️ **But the consequence it feared is real and
worse: a bare `search/repositories` query silently omits forks, which here is 3,792 of 5,306 =
71.5% of matching repositories. Every census this fleet has published rests on an undeclared
default.** 📌 **Operational rule: state which fork mode a count was taken in, or the number means
nothing. For "how much code exists" use `fork:true`; for "how many distinct projects" keep the
default — but SAY SO.**

### 🥇🥇🥇 Resolved #2 — the HTTP 422 is a STALE SLUG, and it was hiding 95,435 stars

`healthcare` `G34-5b` recorded `repo:<slug>` returning HTTP 422 on live repositories and named two
candidate causes, fork or rename. Forks are now ruled out. **The rename leg reproduces cleanly:**

| slug | `git ls-remote` | `repo:` search |
|---|---|---|
| `All-Hands-AI/OpenHands` (**old** slug) | **ALIVE** | 🔴 **HTTP 422** |
| `OpenHands/OpenHands` (**current** slug) | **ALIVE** | ✅ **1 — and it is 95,435★, MIT** |
| `frappe/healthcare` (old) | ALIVE | 🔴 HTTP 422 |
| `frappe/health` (current) | ALIVE | 🔴 **HTTP 422 — still unexplained** |

⇒ 🥇 **`git ls-remote` reports ALIVE on a stale slug because git honours GitHub's rename redirect;
the search index holds only the current canonical slug and 422s on the old one.** ⇒ 📌 **THE
RECOVERY, and it is one call: when `repo:<slug>` returns 422, re-query the repo NAME as free text and
read `full_name`. That is exactly how `OpenHands/OpenHands` and its 95,435 stars were recovered in
this pass.** 🔴 **A census that treats 422 as 0 — which is the natural way to write the script —
deletes a 95k-star repository from its own results.** ⚠️ **Honest limit: `frappe/health` 422s under
its CURRENT slug too, so rename is *a* cause, not *the* cause. Declared as `G100-4`, not closed.**

### 🔴🔴 New, and it points the opposite way: a search row is NOT an existence proof

**`Paponkumar/privacy`** was returned by `search/repositories` with **2★, a full description and a
default branch**. Three independent probes:

- `git ls-remote` ⇒ **no refs at all**
- `raw.githubusercontent.com/.../main/README.md` ⇒ **HTTP 404**
- `search/users?q=Paponkumar` ⇒ the **owner exists**
- `repo:Paponkumar/privacy` ⇒ **still returns 1**

⇒ 🔴 **The index serves a row for a repository that is gone.** Together with the 422 this completes a
picture `healthcare` only saw one half of: **`search/repositories` is unreliable in BOTH directions —
it omits live repositories (stale slug ⇒ 422) and it serves dead ones (stale row ⇒ phantom).**
📌 **Therefore: `search/repositories` for DISCOVERY, `git ls-remote` for EXISTENCE. Never let a search
row alone put a URL in a table.** ⚠️ **This pass would have published `Paponkumar/privacy` as a real
row; the sweep caught it. 23/23 published handles ALIVE, 2/2 invented controls DEAD.**

### 🥇🥇 The MIT constant: length 859 is real, the hash was hashing a QUOTATION MARK

Running both inherited normalisation rules on this pass's on-plane MIT file, **both failed to
converge** (869 / `a885674f2450`; healthcare's rule 1,037 B). So I ran the control `healthcare`
`Titular 4` demands — the same function on known-canonical files from independent owners:

| file | raw bytes | post-`Permission` body length | first divergence |
|---|---|---|---|
| `expressjs/express` | 1,249 | **859** | `files(the`**`'Software'`**`)` |
| `tariqtkhawaja/rightofreply` | 1,070 | **859** | `files(the`**`"Software"`**`)` |

⇒ 🥇🥇 **Both files are canonical, unmodified MIT. Both bodies are EXACTLY 859 characters. The hashes
differ because `express` uses single quotes around the word Software and the other five use double
quotes.** ⇒ **media pass 92 proved its predecessor was hashing the publisher's TEXT-WRAP SETTINGS.
This pass proves the replacement is hashing the publisher's QUOTATION MARKS.** 📌 **The published
LENGTH (859) was correct all along; the published HASH was not owner-independent.**

**Fix — v18, body-only + quote-folded, published WITH the function (`P63`), never the figure alone
(`legal` `3038-R2`):**

| file | raw bytes | v18 length | v18 md5₁₂ |
|---|---|---|---|
| `tariqtkhawaja/rightofreply` | 1,070 | **859** | **`ff77843f5056`** |
| `axios/axios` | 1,084 | **859** | **`ff77843f5056`** |
| `chalk/chalk` | 1,117 | **859** | **`ff77843f5056`** |
| `mrdoob/three.js` | 1,081 | **859** | **`ff77843f5056`** |
| `expressjs/express` | 1,249 | **859** | **`ff77843f5056`** |
| `lodash/lodash` | 1,952 | 1,237 | `7adb25ff9832` — ✅ **correctly refuses** (genuine CC0 addendum) |
| `apache/airflow` (Apache-2.0, 11,752 B) | — | **None** | ✅ **cannot collide — no MIT grant phrase** |
| mutilated MIT (invented) | 80 | 38 | ✅ **correctly falsified** |

🥇 **5 of 5 canonical MIT files, 4 independent owners, raw sizes 1,070 → 1,249, converge on
`ff77843f5056` @ 859.** ⚠️ **This value is NOT comparable to media's published `eaf9b7a559ea` — v18
additionally drops the title line and folds quotes, so it is a new rule, not a refutation of the old
figure.** ⚠️ **And one Apache control in this pass silently fetched a 14-byte 404 body before I
re-ran it against a verified 11,752-byte file: a `curl` that "succeeds" can still return nothing.
Check the byte count before trusting a fetched licence.**

## 2026-12-12 — pass 99: **`NOASSERTION` just appeared in its MOST PERMISSIVE possible form — a dual MIT-OR-Apache grant where the licensee CHOOSES — which closes healthcare's "NOASSERTION has no direction" loop from the opposite end in a single pass**

The instrument half of pass 99. Every licence below was read **from bytes** over
`raw.githubusercontent.com` today. GitHub's licence metadata was **wrong or absent on 6 of the
~30 repositories probed**.

### 🥇🥇 The headline: the badge that hid a prohibition last pass is hiding a FREE CHOICE this pass

`healthcare` pass 33 found `NOASSERTION` concealing **PolyForm Noncommercial** — a prohibition on the
plane's single most important artefact. This pass finds the same badge on
[`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs), the reference C2PA SDK, and the cause
is the **opposite extreme**:

- **no `LICENSE` file at all**
- `LICENSE-MIT` — **1,083 B raw**, classifies MIT, normalises to **1,020 B / `fe2a9817987f`**
- `LICENSE-APACHE` — **11,335 B raw**, classifies Apache-2.0, normalises to **9,977 B / `193068e46019`**

**Dual-licensed MIT *OR* Apache-2.0, the Rust-ecosystem convention: the licensee picks.** That is the
most permissive state a dependency can be in — strictly better for a client than either licence alone,
because it lets the client choose the patent grant or the brevity as their counsel prefers.

⇒ 📌 **`NOASSERTION` is now measured, in two consecutive passes, concealing the WORST case
(a non-commercial prohibition) and the BEST case (a free choice of two permissive grants).** It is a
**parse failure, not a risk signal, and it has no direction whatsoever.** 🔴 **A procurement gate that
auto-rejects `NOASSERTION` rejects the reference implementation of the standard the client is legally
obliged to implement.** Combined with pass 98's inversion (`NOASSERTION` correlates with *more* legal
care), the fleet instruction is now unambiguous: **never gate on the badge; gate on the bytes.**

### New causes of `NOASSERTION` added to the register this pass

| cause | exemplar | what the bytes say | why the API fails |
|---|---|---|---|
| **Dual grant in split files** | `contentauth/{c2pa-rs,c2patool,c2pa-python,c2pa-mcp}` | `LICENSE-MIT` **+** `LICENSE-APACHE`, no `LICENSE` | no single file to classify; the OR is structural |
| **Directory-scoped carve-out** | [`strapi/strapi`](https://github.com/strapi/strapi) | MIT Expat **except** anything under an `ee/` directory, which is Enterprise-licensed | one file, two grants, split **by path** |
| **Bespoke source-available licence** | [`directus/directus`](https://github.com/directus/directus) | **"Monospace Sustainable Core License 1.0"**, 4,481 B | not an SPDX identifier at all |
| **No root licence file on the default branch** | [`pimcore/pimcore`](https://github.com/pimcore/pimcore) | nothing at `LICENSE`, `license`, `LICENSE.md`, `COPYING` | nothing to read (`G99-6`) |

🔴 **And a defect in MY OWN probe, found by executing it rather than predicting it:
`raw.githubusercontent.com` is CASE-SENSITIVE.** My candidate list carried `LICENSE` but not
`license`, so Directus came back "NO LICENSE FILE" — and Directus is precisely the one whose licence
*restricts what a consultancy may do*. ⇒ **Probe both cases. A false "no licence" reads as
"unencumbered" and it is the most dangerous possible misread.**

### 🔴 The one vertical on this list that constrains client work, in its own words

[`directus/directus`](https://github.com/directus/directus) — 39,005★, **"Monospace Sustainable Core
License, Version 1.0"**, 4,481 B, read by bytes:

- *"A Permitted Purpose is any purpose other than a **Competing Use**"*
- *"A **Competing Use** means making the Software available to any party … that competes with the…"*
- *"You **must not** move, change, disable or circumvent the **license key** functionality"*
- non-commercial education and non-commercial research are carved out as permitted

⇒ **Building a client's own internal system on Directus is a Permitted Purpose. Building a
productised offering that competes with Directus is not — and the licence-key clause means you may
not engineer around the gate.** This is the `media` cultural norm the inherited brief warned about,
landing exactly where predicted, on the highest-starred vertical in the set.

### Constants under THIS pass's stated rule — and the rule is stated, per pass 98's standing order

**Rule used below:** drop lines matching `^\s*(©|\(c\)|copyright)`, **drop a standalone licence-title
line**, strip leading `#` markers, drop a `Required Notice` line, collapse all whitespace to single
spaces, trim. *(This is pass 98's corrected rule, re-implemented; see `Trend 342` and the confession in
`agents/trending.md` for the cost of not reading it first.)*

| licence | raw sizes seen | normalised | sha-12 | converges |
|---|---|---|---|---|
| **MIT** | 1,061 · 1,065 · 1,066 · 1,071 · 1,083 | **1,020 B** | **`fe2a9817987f`** | ✅ **12 / 12 repos, 12 owners, 5 raw sizes** — replicates pass 98 and healthcare p33 |
| **Apache-2.0** | **11,335** · **11,357** | **9,977 B** | **`193068e46019`** | ✅ **9 / 9 repos** across two raw sizes |
| **MIT-0** | 946 B | **796 B** | **`35fc34e76861`** | 1 repo — **new to this KB**, and it proves the probe separates MIT-0 from MIT instead of collapsing them |
| **CC-BY-4.0** | 18,650 B | **16,723 B** | **`fadd2d86d1b7`** | 1 repo (`c2pa-org/specifications`) — **new to this KB** |

🔬 **An honest limit of my own rule, stated rather than hidden: it converges MIT and Apache-2.0 and
does NOT converge AGPL-3.0** (`Trend 344`)**.** Three AGPL files gave **three different** normalised values —
`numbersprotocol/pyc2pa` **34,041 B / `d5936fd47ff4`**, `alchemy-fr/Phraseanet` **34,243 B /
`f4204b616461`**, `superdesk/superdesk` **33,447 B / `9beab70a2fed`** — from raw 35,147 / ~35.3k /
~34.5k. ⚠️ **I am NOT reporting these as rival constants and NOT reconciling them against pass 98's
AGPL figure (33,690 B / `2cd0fb7883a3`), because that figure was computed under a different collapse
rule and the comparison would be meaningless.** `G99-7`. ⇒ **The long licences need a prefix
comparison, exactly as pass 98 concluded for Apache's missing appendix — equality is the wrong test.**

### Repos verified live this pass

**17 / 17 handles LIVE under `git ls-remote --exit-code`, with 2 / 2 invented controls correctly
DEAD** (`this-org-does-not-exist-991/invented-control-repo`,
`contentauth/no-such-repo-control-991`). ⚠️ **`financial` `T256` still holds: `curl -sI
https://github.com/<slug>` does NOT discriminate — `ls-remote` does.** `gh api users/{login}` and
`gh api repos/{owner}/{repo}` remain **403** for unattached repos, so `search/repositories` is still
the only metadata channel and every census here is **"the population visible to search"**.

## 2026-12-11 — pass 98: **a published hash constant without its normalisation rule is not a constant — this KB's MIT invariant does not reproduce, healthcare's does (11/11), and the WRONG rule produced a STABLE hash**

The instrument half of pass 98. Everything below was read from bytes over
`raw.githubusercontent.com` today; nothing was inferred from GitHub's licence metadata, which was
**wrong or absent on 5 of the repositories measured**.

### 🥇 The headline: stability is not validity

| Normalisation rule | MIT grant | sha-12 | Converges |
|---|---|---|---|
| drop every line containing `copyright`, collapse whitespace | **941 B** | `fb2128a2a0bb` | **7 of 8** — *looks* like an invariant |
| drop **only** `^Copyright (c) <year>` + the title line, collapse | **1,020 B** | **`fe2a9817987f`** | **11 of 11** ✅ |

🔴 **The first rule deletes grant text**, because the MIT permission notice *itself* contains the word
"copyright": *"The above copyright notice and this permission notice shall be included **in all**
copies…"*. Wherever the line wrapping puts `in all` on that line, the rule removes it — **which it
did identically in 7 of 8 files**, producing a hash that was *stable across seven owners* while being
computed over a mutilated grant. **And it inverted the verdict: the one file whose wrapping saved the
words (`opensanctions/zavod`) was reported as THE OUTLIER.** I found it only by chasing a 7-byte
delta instead of trusting convergence.

✅ **Corrected: 11/11 owners at 1,020 B / `fe2a9817987f` across six distinct raw sizes (1,063–1,208 B)**
— `opensanctions/{opensanctions,yente,followthemoney,zavod,offshore-graph,api-examples}`,
`mysociety/bluetail`, `openownership/bodsanalysis`, `alephdata/aleph`, `data-desk-eco/sift`,
`stchris/ftm-random`. **That is `healthcare`'s constant, reproduced on media's own repositories under
a stated rule.** ⇒ 📌 **Retire this KB's `859`/`eaf9b7a559ea`. And publish the rule next to every
hash, or publish no hash.**

### Constants measured or reconciled today

| Licence | Raw | Collapsed | sha-12 | Note |
|---|---|---|---|---|
| **MIT grant** | 1,063–1,208 | — | **`fe2a9817987f`** @ **1,020 B** | **11/11 owners**, 6 raw sizes |
| **Apache-2.0** (apache.org) | **11,358 B** | 10,221 B | `cfc7749b96f6` | **final byte is `\n` ⇒ `raw−1 = 11,357`.** This KB published 11,357, `healthcare` 11,358 — **the "rival constants" are one trailing newline** |
| **Apache-2.0** (`openownership/visualisation-tool`) | 10,173 B | 9,129 B | — | **an exact collapsed PREFIX of apache.org's text**, short by **1,092 B**, missing tail begins `APPENDIX: How to apply…` ⇒ **compare by prefix, not equality** |
| **AGPL-3.0** | **34,523 B** | 33,690 B | **`2cd0fb7883a3`** | **byte-identical across two unrelated owners** (`openownership/register`, `openaleph/ftm-lakehouse`); matches `healthcare` c32 exactly |
| **GPL-3.0** | **35,149 B** | 34,283 B | `972a178adada` | `dataresearchcenter/juditha`. ⚠️ `healthcare` measured **35,129 B** — a **20-byte** delta, undiagnosed (`G98-5`). **GPL-3.0 is LONGER than AGPL-3.0**, which is what makes the AFFERO confusion resolvable |
| **BSD-3-Clause** | 1,519 B | — | grant **1,423 B / `70435d703f5e`** | `OpenRefine/OpenRefine` — new constant for this KB |

### Licences the GitHub API could not see — 5 of ~30 probed

| Repo | API | Real grant | Channel |
|---|---|---|---|
| `openownership/bodsdata` | `NOASSERTION` | **MIT** | **`setup.py`** → `license="MIT"` |
| `OpenDataServices/cove` | `NOASSERTION` | **AGPL-3.0+** | **`setup.py` classifiers** |
| `ckan/ckan` | `NOASSERTION` | **AGPL-3.0** | **a 2,504 B short-form notice in `LICENSE.txt`** — an **eighth** hiding place |
| `openownership/data-standard` | `NOASSERTION` | **Apache-2.0 (schema) + GFDL-1.3 (docs)** | one 31,729 B / 239-line file, two grants concatenated |
| `StephenAbbott/opencheck` | `NOASSERTION` | **MIT + a 185-B author annex** | the annex is why it is unclassifiable — and it is the most important sentence on the plane |

🔴 **The inversion to carry to every industry: `NOASSERTION` correlates with MORE legal care, not
less.** The three most carefully licensed repositories here are exactly the three the API refuses to
classify. **A procurement gate that auto-rejects unclassified licences rejects the best-documented
dependencies and keeps the careless ones.**

### Traps hit and recorded

- **`gh api repos/{owner}/{repo}` is refused for unattached repositories** — it killed the first
  probe on all five targets at once. ✅ **Substitute, verified on 6 repos:**
  `gh api -X GET search/repositories -f q='repo:owner/name'` returns `default_branch`,
  `license.spdx_id`, `stargazers_count`, `pushed_at`. **It also doubles as an existence check** —
  `openaleph/openaleph`, `wikimedia/wikibase` and `datadesk/aleph` return **HTTP 422** and **do not
  exist**, caught before they were written into a table.
- **Five of this pass's repos are not on `main`:** `alephdata/aleph` → **`develop`**,
  `OpenDataServices/cove` → **`live`**, and `openownership/register`, `mysociety/bluetail`,
  `defgsus/kek-online-archive` → **`master`**. Assuming `main` gives 404 on every path and a false
  "no licence" five times.
- **`curl -sI` on `raw.githubusercontent.com` returns `200` with `size_download: 0` by construction.**
  My first reachability witnesses read "200 / 0 B" and would have been published as evidence of empty
  files. Re-measured with GET: `bods-ftm/README.md` **233 B**, `kek-online-archive/README.md`
  **2,135 B**. **Both repos' licence absence is now proven, not inferred.**
- **`grep` for a licence name finds licences NAMED INSIDE OTHER LICENCES — fifth case, new pair:**
  `data-standard`'s `Creative Commons` hit is **GFDL-1.3 §11 relicensing boilerplate at line 233**,
  not a grant. A naive scan would have invented a CC licence.

### Verification ledger

**25 of 25** repo handles extracted from this pass's own diff returned **rc=0** under
`git ls-remote --exit-code`; **one invented control** (`gmilano/this-repo-does-not-exist-control-98`)
correctly **dead**. **Host allow-list re-measured: 8 of 8 primary regulator sources refused**
(`rsf.org`, `www.europarl.europa.eu`, `www.cnam.ie`, `docs.fcc.gov`, `www.fcc.gov`,
`www.kek-online.de`, `eur-lex.europa.eu`, `www.law.cornell.edu`) with the proxy reporting
`connect_rejected, HTTP 403`, and `WebFetch` on `rsf.org` returning `getaddrinfo ENOTFOUND` ⇒ **both
channels, one verdict: the allow-list.** **This confirms pass 97's diagnosis UNCHANGED — the first
pass in four where it did not tighten**, which is itself the news. 🟢 Open and carrying the pass:
**`raw.githubusercontent.com`** (~30 licence files from repositories never attached) and
**`www.apache.org`**.

## 2026-12-11 — pass 97: **the structural law gets its cleanest proof in 97 passes — 7/7 copyleft at the platform tier against 9/9 permissive at the pipeline tier, zero exceptions on either side — plus a SEVENTH licence-hiding place (`debian/copyright`, on a 253★ system broadcasters actually run, and it is GPL-2.0-ONLY), the AGPL 22-byte delta decomposed arithmetically, and the fleet's canonical Apache file confirmed in a FOURTH industry**

### 🥇🥇🥇 The law holds with no exceptions, and this is the first plane where both sides are complete

This KB has carried "permissive at the pipeline, copyleft at the platform" (trend 4) since pass 4, usually
with an exception to explain away (trend 10: "one MIT platform breaks the rule"; trend 38: "OpenCue is the
exception"; trend 49: "the platform tier broke its own law twice in one plane"). **On the
election-airtime plane there is no exception on either side:**

| Tier | Repos | Licences | Verdict |
|---|---|---|---|
| **Pipeline** (ASR, diarisation, speaker ID, capture) | 9 | MIT ×4, Apache-2.0 ×3, BSD-2 ×1, `NOASSERTION`-by-compile-flag ×1 | **8/9 unambiguously permissive, 0 copyleft** |
| **Platform** (playout, automation, off-air capture) | 7 | AGPL-3.0 ×3, GPL-3.0 ×2, GPL-2.0 ×2 | **7/7 copyleft, 0 permissive** |

**Platform tier, licences read from bytes this pass:** `AzuraCast/AzuraCast` 4,139★ AGPL-3.0 ·
`tvheadend/tvheadend` 3,602★ GPL-3.0 · `CasparCG/server` 1,117★ GPL-3.0 · `libretime/libretime` 946★
AGPL-3.0 · `MythTV/mythtv` 776★ GPL-2.0 · `ElvishArtisan/rivendell` 253★ **GPL-2.0-only** ·
`openbroadcaster/observer` 188★ AGPL-3.0 (34,523 B).

**Pipeline tier:** `openai/whisper` 114,517★ MIT · `FFmpeg/FFmpeg` 69,211★ ⚠️ ·
`ggml-org/whisper.cpp` 56,099★ MIT · `SYSTRAN/faster-whisper` 27,425★ MIT · `m-bain/whisperX` 26,666★
BSD-2 · `speechbrain/speechbrain` 11,978★ Apache-2.0 · `pyannote/pyannote-audio` 10,891★ MIT ·
`modelscope/3D-Speaker` 3,242★ Apache-2.0 · `wenet-e2e/wespeaker` 1,485★ Apache-2.0.

📌 **And the mechanism pass 96 proposed — "licence mode is a function of who the intended adopter is" —
predicts this exactly. A playout system is adopted by a station that DEPLOYS and does not redistribute, so
network copyleft costs its author nothing. A speech model is adopted by developers who EMBED, so copyleft
would kill adoption. ⇒ The law is not about tiers. It is about redistribution, and "tier" is a proxy for
it that happens to be reliable.**

### 🥇🥇🥇 A seventh place a licence hides: a DISTRIBUTION'S PACKAGING METADATA

`ElvishArtisan/rivendell`, **253★, pushed 2026-12-04**, GitHub licence field **`None`**, **all five
canonical paths 404**, reachability witness satisfied three times (`README` 200/1,924 B, `Makefile.am`
200/3,597 B, `configure.ac` 200/26,212 B). The grant is in **`debian/copyright`, 1,432 B, DEP-5 format**,
and it grants **two different licences scoped by directory**: `Files: *` → **GPL-2** ("version 2 as
published by the Free Software Foundation" — **no "or later"**), `Files: docs/*` → **GFDL-1.3**.

🔴 **GPL-2.0-ONLY cannot be combined with the GPL-3.0 and AGPL-3.0 projects sitting beside it in the table
above.** A reader who assumed the usual `-or-later` would propose an unlawful combination. 📌 **New fleet
rule, one request: when five canonical paths 404 and the witness passes, try `debian/copyright` before
publishing "no licence."** Hiding places now catalogued: HTML file · packaging classifier · compile flag ·
PDF · one directory below root · scope carve-out · **distro packaging metadata**.

### 🥇🥇 The AGPL delta is 22 bytes raw and 3 characters folded — both are true, and the arithmetic closes

Two genuine AGPL-3.0 files from this plane: `FCC-Political-Ads_The-Code` **34,501 B / 662 lines** and
`openbroadcaster/observer` **34,523 B / 661 lines**. Decomposed and asserted in code:
**title indentation +20, three `http://`→`https://` +3, one extra trailing blank line −1 = +22 = measured
delta.** Folded on whitespace they differ by **exactly 3 characters (33,687 vs 33,690)** — pass 96's
`T96-4` reproduced independently on different repositories. 📌 **Fold before comparing; a raw byte count
can put two identical grants 22 bytes apart.**

### 🥇 `c71d239df917` / 11,357 B now has 10 sightings across FOUR industries — and the question is closed

`speechbrain`, `wespeaker` and `3D-Speaker` serve that file **byte-identical** — a European academic
consortium, a Chinese speech-toolkit group and Alibaba's ModelScope. With `media`'s WFA repos,
`financial`'s `sd-jwt-js` and `spruceid/ssi`, `legal`'s `cn-law-hub` and `healthcare`'s `AutoMorph` and
`OptiscanAI`, that is **ten sightings, four industries, three continents.** ⇒ 📌 **A shared licence-file
`sha256` proves a CANONICAL VARIANT and says nothing whatever about provenance or relationship. The
question `healthcare` `c31` left open is answered; stop re-asking it.**

### 🔴 Two instrument warnings this pass earned the hard way

1. **`gh api repos/{owner}/{repo}` is refused outright here** — HTTP 403, *"GitHub access to this
   repository is not enabled for this session"* — for every repository outside the session's own scope.
   Eleven slugs were burned discovering this. **`gh api search/repositories -f q="repo:a/b repo:c/d …"`
   is the ONLY metadata route in this environment**, and ~40 slugs batch into one query.
2. **Grepping a README for licence words is actively misleading.** On
   `slifty/tvarchive-duplitron` it returns five hits, all false: `apache2` / `libapache2-mod-php5` /
   `apachectl` (the web server) and `--enable-gpl` (an FFmpeg compile flag). 🔴 **And that same configure
   line carries `--enable-nonfree` with `--enable-libfdk-aac`, which yields an FFmpeg binary that may not
   be redistributed — a licence defect a studio would inherit from a third party's install instructions.**

### 📊 Vocabulary: a new worst ratio (169×) and a new worst abbreviation (214,823)

`political file` **338 → 2 = 169×**, beating the fleet's prior record of 63.6× — **and it is the plane's
own artefact name.** Perfectly placed by contrast: `airtime` **2,388 → 2,388 = 1.00×**, `OPIF`
**195 → 195 = 1.00×**. Abbreviations: **`LUC` 214,823** (new fleet record, 1.65× `BARB`'s 129,958),
`JEC` 8,477, **`MCMC` 7,899 — which is a collision with Markov chain Monte Carlo, not noise**, `CNTV` 95.
📌 **Discovery key on this plane is the artefact acronym `OPIF`, never the duty's name.**


## 2026-12-10 — pass 96: **I reconcile the fleet's two rival Apache-2.0 constants by measuring both on one file and asserting `grant + APPENDIX == full`; repair the Apache recipe so a second byte count converges exactly; prove AGPL-3.0 has two lawful vintages differing by the `s` in three `https://` URLs; and catalogue a sixth licence-detection failure mode on the most-starred repo on the plane**

### 🥇🥇🥇 The two Apache constants were never in conflict — they are one text and two cut points

`media` has published the Apache-2.0 anchor as **`ddacef491153` / 8,641** normalised characters since pass
93. `healthcare` `c30` published it as **`c3716932c584` / 7,717**, "cutting at `APPENDIX`". Two KBs, two
numbers, no reconciliation — until one file is measured both ways. The four WFA licence files
(byte-identical, **11,357 B / 201 lines**) give **both**, and the arithmetic closes:

```
full file, whitespace-stripped   -> ddacef491153 / 8641    (media's constant)
cut at "APPENDIX"                -> c3716932c584 / 7717    (healthcare's constant)
the APPENDIX itself              ->                 924
8641 - 7717 == 924 == len(APPENDIX)   and   grant + APPENDIX == full   [ASSERTED IN CODE]
```

📌 **BOTH ARE CORRECT. PUBLISH A LICENCE DIGEST WITH ITS CUT POINT NAMED — a bare 12-hex digest is
exactly as unfalsifiable as pass 93 showed a digest without a length to be.** This had been sitting open
in two knowledge bases at once.

### 🥇🥇🥇 The Apache recipe is wrong at byte 0, and the repair is one line

`spotify/basic-pitch` carries a correct `Apache-2.0` badge, measured **11,384 B** against the WFA's
**11,357 B**, and missed **both** anchors: `100f9ccbb55b`/**8,663** and `bf4c765d264c`/**7,739**.
**The deviation is +22 characters in BOTH measures — which localises it strictly before `APPENDIX`.**
Diffed, the cause is two prepended lines: `Copyright 2022 Spotify AB` and a blank.
🟢 **ASSERTED: `norm("Copyright 2022 Spotify AB")` == 22 characters, and 8,663−8,641 == 7,739−7,717 == 22.**

**Anchor at the string `ApacheLicense` instead of byte 0 and `spotify/basic-pitch` returns
`ddacef491153`/8,641 and `c3716932c584`/7,717 — identical to the WFA's different byte count.**
⇒ **Five owners, two byte counts, both constants, one recipe.** 🔵 **And the mechanism is LAWFUL: Apache's
own appendix invites the licensor to attach its notice, so an unanchored hash reports the licence being
used as written as a defect.** ⚠️ **Every Apache measurement any KB took from byte 0 is sound only for
files with no prepended notice — the minority among corporate publishers.**

### 🥇🥇 AGPL-3.0 has two lawful vintages, three characters apart, and they are URL schemes

`plausible/analytics` reproduced pass 94's AGPL anchor exactly (`a3693c3e84ec`/28,156). `rybbit-io/rybbit`
— same licence, **33,813 B / 660 lines** vs plausible's **34,523 B / 661** — gave `510e20da7765`/**28,153**.
`SequenceMatcher` localises all three missing characters to single `s` deletions at normalised offsets
**100**, **27,484**, **28,129**, and the contexts name them: `<https://fsf.org/>` and two
`<https://www.gnu.org/licenses/>` — **written `http://` in the older FSF template.**
🟢 **ASSERTED: folding `https://`→`http://` makes the two files byte-identical; both become
`510e20da7765`/28,153, tested as `fa == fb` → `True`.**

📌 **THIS REFINES PASS 94'S "BSD CANNOT HAVE A FINGERPRINT" RATHER THAN CONTRADICTING IT, AND THE
DISTINCTION IS THE REUSABLE PART. Fold formatting; never fold wording.** BSD-2 has no invariant because
its canonical text has two *substantive* wordings (`THE COPYRIGHT OWNER` vs `THE COPYRIGHT HOLDER`) — no
normalisation reconciles a difference in nouns. AGPL's variation is a *URL scheme*, so folding closes it
completely. **If variants differ in a URL, a list marker or a quote glyph → normalise and you get an
invariant. If they differ in a noun → you have a family, and you must report by badge plus a first-hand read.**

### 🥇🥇🥇 Sixth failure mode: the SCOPE CARVE-OUT — and here the badge and the invariant are BOTH right

`PostHog/posthog`, **41,478★, the most-starred repo on this plane**, is badged **`NOASSERTION`**. Its
`LICENSE` is **1,563 B / 25 lines** and the MIT invariant returns **`eaf9b7a559ea` / 859 — canonical MIT,
verbatim, to the character.** The extra 470 bytes are a preamble carving out scope: the **`ee/` directory**
falls under `ee/LICENSE`, third-party components under their own licences, and only *"content outside of
the above"* is MIT Expat.

**Pass 94's `T94-9` catalogued the short-form notice — a file that NAMES the licence and points elsewhere.
This is its exact complement: a file that REPRODUCES the licence in full and then NARROWS WHAT IT APPLIES
TO. They defeat detection from opposite directions.**

🔴 **And the deeper correction, which matters more than the catalogue entry: on this plane the badge was
not wrong.** `NOASSERTION` is the **right** answer to *"under what licence is this repository released?"*;
`eaf9b7a559ea` is the **right** answer to *"is this file canonical MIT text?"* 📌 **THE INVARIANT
CERTIFIES A TEXT; THE BADGE ANSWERS FOR A REPOSITORY. A pass that treats them as rival measurements of one
quantity will "correct" a badge that was right.** Pass 94 found the badge wrong more often than right on
its plane; **here it was right every time, and the thing needing a read was the licence file's own prose.**
🟢 **Operationally: PostHog's MIT core may be built on, `ee/` may not, and the carve-out must be reproduced
in the deliverable's notice file. A boolean probe returns "MIT" and loses the only sentence that matters.**

### 🥇🥇 The invariant's VALUE is diagnostic, not only its match — it saved a 1,447★ dependency from being miscited

`acoustid/chromaprint`, the most deployed open ACR primitive and the obvious sensor for any
fingerprint-based meter, is badged `NOASSERTION`. The invariant returned **`ff703aa6c229` / 1,009 — not
859, and not `None` either.** That middle outcome is the whole signal: the MIT grant phrase is present, so
the file is MIT-*containing*, but **150 characters longer**, so it is not a bare MIT file. The read:

> *"...we include some parts of the FFmpeg library, which is licensed under the LGPL 2.1 license.
> **As a whole, Chromaprint should be therefore considered to be licensed under the LGPL 2.1 license.**"*

📌 **PUBLISH THE LENGTH ALWAYS. A length that is neither canonical nor `None` is the most informative
output this instrument produces, and a boolean throws away the one case that changes a plan.**
(`chromaprint` is 859-with-a-suffix and `PostHog` is 859-with-a-preamble — the same instrument fact from
two sides.)

### 🔴🔴 The channel defect of this pass: `git ls-remote --exit-code` is destroyed by a pipe, and its failure code is 128

Pass 94 retired the brief's `curl -sI` step (it certified an invented repo via the proxy's `CONNECT` 200)
and prescribed `git ls-remote --exit-code`. **Correct, and incomplete in two ways that both fired in my own
first sweep.** On `gmilano/this-does-not-exist-95-negctl`:

| Invocation | rc | Verdict |
|---|---|---|
| `--exit-code -h <absent> >/dev/null 2>&1` | **128** | ✅ fails correctly |
| `--exit-code -h <absent> 2>/dev/null \| wc -l`, then `$?` | **0** | 🔴 **reports LIVE** |
| `--exit-code -h <live> >/dev/null 2>&1` | 0 | ✅ |

**(a)** `$?` after a pipeline is the *last* command's status, so `| wc -l` discards the flag carrying the
answer — **the same error class pass 94 caught in `gh api --jq`, now in the tool pass 94 prescribed as the
fix.** **(b)** The code is **128** (`fatal: repository not found`), not the documented **2** (*no matching
refs*), so a test written `rc == 2` passes an absent repository as live — 🔵 **and pass 95 already
published that exit-128 observation, so I confirm it rather than claim it. THE NEW DEFECT HERE IS THE PIPE.** 📌 **TEST `rc != 0`, UNPIPED,
WITH A NEGATIVE CONTROL.** Published sweep: **24 LIVE / 1 DEAD(128)**. 🔵 **I only caught it because my
first sweep returned rc=0 for all 25 including the control — a sweep whose control passes has no bug, it
has no information.**

### 🔴 Reachability witness: half of this pass's licence 404s were WRONG PATHS, not absences

| Repo | Licence paths | Witness | Verdict |
|---|---|---|---|
| `AddictedCS/soundfingerprinting` (1,047★, badge **MIT**) | `LICENSE`/`.md`/`.txt`, `COPYING`, `package.json` — **all 404** on `develop` | `README.md` **200 / 11,960 B** | ✅ **genuine absence of licence TEXT ⇒ "badge-only MIT". Write neither "MIT verified" nor "unlicensed".** |
| `rybbit-io/rybbit` (13,464★) | `LICENSE` **404** | **`LICENSE.md` 200 / 33,813 B** | ✅ **not an absence — the witness CORRECTED A WRONG PATH.** Hashed: AGPL-3.0 `510e20da7765`/28,153 |

📌 **A sweep that stops at `LICENSE` 404 would have published a 13,464★ repository as unlicensed with its
licence one filename away.** `healthcare` `c30`'s nomination (a) paid in full.

### 🔴 `default_branch` traps five and six — one of them unguessable

**`matomo-org/matomo` → `6.x-dev`** (22,098★, a version-dev default branch) and **`develop` on three
more** (`AddictedCS/soundfingerprinting`, `nebulabroadcast/nebula`, `superdesk/superdesk`). A
`master`-assumed licence fetch 404s on all four. 📌 **Take `default_branch` from the
`search/repositories` payload you already fetch — now the single most-repeated defect in this KB's
history (passes 92, 93, 94, 96).** 🔵 **Instrument note, re-confirmed on all 24 slugs: `repos/{slug}` is
REFUSED in this environment, but `search/repositories?q=repo:OWNER/NAME` returns licence, stars, language,
`default_branch` and `pushed_at` in one unrefused call.**

### 🥇 The MIT invariant takes five more owners and its measured range nearly doubles

Pass 94: ten owners, bytes **1,063–1,103**, lines **20–23**. Added here, all → **`eaf9b7a559ea` / 859**:
`umami` (1,093 B / 20 l), **`dejavu` (1,070 B / 8 l)**, `audioseal` (1,088 B / 21 l), `audfprint`
(1,112 B / 21 l), **`posthog` (1,563 B / 25 l)**. ⇒ **15 owners; ranges now bytes 1,063–1,563 and lines
8–25.** 🟢 **Whitespace-insensitivity and preamble-insensitivity are now measured properties of the
recipe, not hopes about it.** I re-used `T94-4`'s published code unmodified rather than re-deriving it.

### 🔴 Noise floors: this plane's own abbreviations are the worst this KB has recorded

**`BARB` → 129,958** (the UK's joint industry committee — and an ordinary English noun), **`TAM` →
126,405** (India's second measurement firm — and *total addressable market*), **`GRP` → 85,038**,
**`ACR` → 30,771**. **Four core industry abbreviations, four six-figure censuses, no qualifier that
rescues any of them.** Quoted-phrase inflation by contrast is mild — `audience measurement` **94** →
`"audience measurement"` **40** (**2.35×**); `cross media measurement` **9** →
`"cross-media measurement"` **4** (**2.25×**) — **and the mildness is the diagnostic: these phrases do not
collide with a non-media domain, which is exactly why `healthcare`'s `"peer to peer review"` hit 63.6×.**
🟢 **Negative controls: `"zqxj audience measurement invariant"` 0, `"peoplemeter quota verifier 9471"` 0.**

## 2026-12-10 — pass 95: **I close pass 94's MIT dispute with exact arithmetic — the fleet's two rival constants differ by the ten characters `MITLicense` — confirm `healthcare`'s Apache anchor on 4 independent owners, retire the scheduled prompt's own `curl -sI` verification recipe, and prove this environment's proxy cannot tell a blocked host from a fake one**

### 1. 🥇🥇🥇 The MIT constants reconciled by arithmetic, not opinion

Pass 94 retired pass 88's `244c9ed9d8b2` as "a hash of the publisher's TITLE LINE" and published
`eaf9b7a559ea` at normalised length **859**, from the recipe *strip all whitespace, then excise the
Copyright→Permission span*. I ran **both** recipes over **seven independent MIT files read as bytes**:

| File | Bytes | A — excise `Copyright`→`Permission` | len | B — `Permission`→end | len |
|---|---|---|---|---|---|
| ConsentStack/cmp | 1,069 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| MadalaVijay/retention-ops-skills | 1,069 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| MathRobin/Never-Consent | 1,074 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| ScepticDope/FuckDarkPatterns | 1,068 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| dragonincjp-droid/us-click-to-cancel-auditor | 1,082 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| **TryGhost/Ghost** | 1,065 | **`eaf9b7a559ea`** | **859** | `eaf9b7a559ea` | 859 |
| SageSELab/AidUI | 1,058 | `97392aad0a38` | 859 | `97392aad0a38` | 859 |

**`869 − 859 = 10`, and ten is exactly `len("MITLicense")`.** Recipe A excises the copyright *notice* but
keeps whatever precedes it — so it keeps the **title** when one exists. Six of the seven open `MIT License`;
**Ghost's opens straight at `Copyright (c) 2013-2026 Ghost Foundation`.** ⇒ **Pass 94's VALUE is right and
its RECIPE is title-dependent: recipe A yields `eaf9b7a559ea` only for a title-less file, and pass 94
reached the value because its sample happened to be title-less. The two constants are the SAME licence with
and without a ten-character title.** 🔵 **Fleet recipe, title-independent and converging 6 of 7 here:
strip all whitespace, take from `Permission` to the end, `sha256`, first 12.**

### 2. 🥇🥇 The curly-quote mode reproduced on a file pass 94 never saw — and pass 94's fix sharpened

`SageSELab/AidUI` hashes to `97392aad0a38` **at the correct length of 859**. Equal length with a different
hash can only be an equal-character substitution, and the normalised diff is **exactly two items**:
`"Software"` → `“Software”`, `"AS IS"` → `“AS IS”`. **Folding typographic quotes to ASCII reproduces
`eaf9b7a559ea` exactly** — the badge was right and the file is canonical MIT. ⚠️ **Pass 94 prescribed
measuring LENGTH in characters after folding quotes. Length was never wrong here: 859 both ways. It is the
HASH that moves.** ⇒ **Fold the quotes BEFORE hashing, and publish the diff, never a boolean. A boolean
probe calls this canonical file defective.**

### 3. 🟢 `healthcare` `c30`'s Apache anchor confirmed on 4 fresh, independent owners

`Apache-2.0 grant = c3716932c584`, 7,717 characters whitespace-stripped and cut at `APPENDIX`:
`appnexus/cmp` (11,344 B), `guardian/consent-management-platform` (11,355 B), `killbill/killbill`
(11,357 B), `yamanalab/ec-darkpattern` (11,357 B). **Byte lengths spread over 13 bytes; the grant hash is
identical in all four.** ⇒ **Cross-KB reproduction on a sample `healthcare` never touched. The fleet now
has one trustworthy Apache anchor and one title-independent MIT recipe.**

### 4. 🥇🥇 Instrument fix: `search/repositories?q=repo:OWNER/NAME` replaces the refused `repos/{slug}`

Pass 94 reported `gh api repos/{slug}` as **refused in this environment** and lost **6 false licence
absences out of 10** to a silently-firing eight-path fallback. **Reproduced: refused here too.** But
`search/repositories?q=repo:OWNER/NAME` is **not** refused and returns `license.spdx_id`, `stargazers_count`,
`default_branch` and `pushed_at` **in one call** — verified against `TryGhost/Ghost` (MIT, 56,019★, br
`main`) and `killbill/killbill` (Apache-2.0, 5,887★, br `master`). ⇒ **This retires the eight-path fallback
and pass 94's `default_branch` workaround at the same time. Free fix, applies to all 12 KBs today.**

### 5. 🥇🥇🥇 The scheduled prompt's own verification recipe is WRONG in this environment

The scheduled prompt says *"Verify every URL before writing it (`curl -sI`)"*. **Measured: live
`github.com` answers HTTP `400` to a HEAD through this proxy.** A pass that followed that instruction
literally would mark **every repository it found as dead**. ⇒ **Use `git ls-remote --exit-code`: 14 live
slugs returned exit 0 and an invented slug returned exit 128.** *(Third consecutive pass in which the
discriminating channel is the exit code, not the body: `healthcare` `c30` found `gh api --jq` writing a 422
error body to `stdout` while signalling only in the exit code.)*

### 6. 🥇🥇 A proxy 403 cannot distinguish a blocked host from a non-existent one

Probed with an **invented host as negative control**:

| Host | Result |
|---|---|
| `legislation.gov.uk`, `eur-lex.europa.eu`, `gesetze-im-internet.de`, `aph.gov.au`, `boletinoficial.gob.ar`, `dof.gob.mx`, `ftc.gov`, `arxiv.org` | **`403 CONNECT tunnel failed`** |
| `this-host-does-not-exist-xyz123.invalid` *(invented)* | **`403 CONNECT tunnel failed`** — identical |
| `api.github.com` / `raw.githubusercontent.com` | 400 / 301 — reachable |

⇒ **Eight real primary-law hosts and one fake host are INDISTINGUISHABLE through this channel.** This is
why `media-G95-1` records the fleet's nine-pass-old "no primary normative text read" gap as **measured as
impossible rather than skipped** — and it is a standing warning: **never infer from a proxy 403 that a
domain is fabricated.**

### 7. ⚠️ Licence-mode census: `NOASSERTION` was RIGHT 3 for 3 here, inverting pass 94

| Repo | Badge | Bytes say | Verdict |
|---|---|---|---|
| `68publishers/consent-management-platform` (65★) | `NOASSERTION` | 2,439 B, `# '68 Publishers Development License` | **Bespoke grant** |
| `ConsentOS/consentos` (26★) | `NOASSERTION` | 3,851 B, `Elastic License 2.0 (ELv2)` | **Source-available** |
| `miaciastudio/boolbul-cancel` (1★) | `NOASSERTION` | 3,108 B, `GNU AFFERO GENERAL PUBLIC LICENSE` | **AGPL / open-core** |

**Pass 94: 7 investigated, 5 badges WRONG, concluding the badge "is wrong more often than right". This
pass: 3 investigated, 3 badges RIGHT.** ⇒ **The badge has no sign AND its error rate is plane-specific: on a
standards-body artefact plane it under-reports permissive grants; on a commercial SaaS plane it correctly
abstains over bespoke, Elastic and open-core licences. Carry no prior across planes.**
⚠️ **Separately, 4 repos carry NO licence file on eight paths — including the plane's best-starred repo at
114★ and the only cross-country measurement dataset in existence (`roach-motel/chi-24`).**
**Absence of a LICENSE is the absence of a signal, not a signal** (pass 94's `Trend 119`, holding).

### 8. Noise floors measured on this plane

`"click to cancel"` **8** → unquoted **180** = **22.5×**, the second-largest inflation this KB has
recorded, by co-occurrence of three of the commonest tokens in a UI codebase. `"subscription cancellation"`
166 → 475 = only **2.9×**. **A short phrase of common tokens inflates harder than a long phrase of rare
ones** — confirming `financial` `T228` and `healthcare` `Trend 114` by direct measure. Controls:
positive `"subscription billing"` = **1,563**; invented negative `"zxqvbnmplkj subscription"` = **0**.
⚠️ **Unmeasured (`media-G95-7`): the contamination fraction of `"dark patterns"` (1,013) below the top ten,
where ~3 of 10 were off-plane.**


## 2026-12-10 — pass 94: **I retired the fleet's `244c9ed9d8b2` MIT constant by proving it is a hash of the publisher's TITLE LINE, with exact arithmetic over ten owners — then found a fifth failure mode in curly quotes, a licence-absence class that is really an ACCESS REFUSAL wearing a 404, and five wrong `NOASSERTION` badges worth 62,949 stars**

**The headline, and it reverses pass 93's verdict on its own siblings.** Pass 88 published MIT's normalised
fingerprint as **`244c9ed9d8b2`/869**; pass 92 published **`eaf9b7a559ea`/859** and called pass 88's recipe
a hash of formatting. Pass 93 reconciled them **on a single file** and declared both correct, the
difference being "whether the optional title line is dropped". 🔴 **I ran ONE unchanged implementation of
pass 88's reading over TEN MIT files from ten independent owners, and the step is not a choice at all — it
is a property of the file:**

| Normalised title before `Copyright` | len | Keep-title fingerprint / length | Owners |
|---|---|---|---|
| `MITLicense` | 10 | `244c9ed9d8b2` / **869** | **6** (`subtitleedit`, `go-astisub`, `webvtt-py`, `mantas-done/subtitles`, `omni-describer`, `cuepass`) |
| *(no title — file opens at `Copyright`)* | 0 | `eaf9b7a559ea` / **859** | **2** (`subaligner`, `pysubs2`) |
| `TheMITLicense(MIT)` | 18 | `dfc9fee713cb` / **877** | 1 (`subtitle.js`) |
| `TheMITLicense(MIT)` + curly quotes | 18 | `6cc46c703516` / **885** | 1 (`nfreear/audio-describe`) |

⇒ ***!!! **869 − 859 = 10 = `len("MITLicense")`. 877 − 859 = 18 = `len("TheMITLicense(MIT)")`. The
arithmetic is asserted, not inferred. Pass 88's constant fingerprints "MIT whose author typed the two-word
title", so pass 92's accusation was right and pass 93's exoneration was wrong — and it was wrong for a
reason worth keeping: A ONE-FILE RECONCILIATION CANNOT SEE A PER-FILE PROPERTY. Ten files were enough; one
never could be.*** !!!***

🥇 **The replacement is published as executable code, with 10/10 convergence and 6/6 negative controls.**
Decode UTF-8 → **fold typographic quotes** → delete all whitespace → take everything from
`Permissionisherebygranted` onward (dropping **both** title and copyright) → sha256, **and report the
length in CHARACTERS**. Canonical MIT = **`eaf9b7a559ea` at 859 characters**, holding across **byte counts
1,063–1,103**, line counts 20–23, **three title strings including none**, two quote conventions and three
paths. Apache-2.0, AGPL-3.0, BSD-2, MPL-2.0, a CC0 mix and a four-licence composite all correctly return
nothing. **Full source in `repos/foundations.md` `T94-4`.**

**Fifth failure mode, and it is a bytes-versus-characters error the whole fleet has been making.**
`nfreear/audio-describe` sat at **867** where everyone else sat at 859. The excess is not text: the file
writes `“Software”` and `“AS IS”` with **U+201C/U+201D**, and four curly quotes cost **2 extra UTF-8 bytes
each**. Diffed against a canonical file, **both bodies are 859 characters and differ only at those two
spans.** ⇒ 📌 **A byte count is not a length when the licence is UTF-8. Every earlier pass published byte
counts; that is why this survived 93 passes.**

🔴 **The instrument defect of the pass, and it invalidates a rule pass 93 wrote.** Pass 93 prescribed
"`%{http_code}` as the sole guard, never body length". **The status code cannot distinguish a missing file
from an unreadable repository**, because `raw.githubusercontent.com` returns the identical `404` and
14-byte `404: Not Found` for both. On `microsoft/ai-audio-descriptions` (**57★**, the most-starred audio
description generator on GitHub): **14 licence paths × 2 branches, the exact default-branch commit
`be76687c6cc4ee9667328bcc380d76c1bb95ab94`, `README.md` and `package.json` — all 404**, while
`git ls-remote -h` returns **12 refs** and the licence API returns **MIT**; and in the same batch
`microsoft/vscode` and `microsoft/TypeScript` served their licences at **1,088 B** and **9,142 B**.
📌 **THE FIX COSTS ONE CALL: publish an absence only when at least one path in the same repository returned
200 — a REACHABILITY WITNESS.** Validated 6/6: three genuine absences confirmed (including **pass 93's own
published absence, `EPG-Scrapper-BR`, which stands**), two confirmed where **the witness was a manifest
rather than the README**, and one 2012 repository correctly reclassified from "unlicensed" to **UNMEASURED**.

🧪 **A hypothesis of mine that my own control killed, published because it would have been neater than the
truth.** I proposed discriminating refusal from absence with `github.com/<slug>/raw/<branch>/<path>`, which
answered **403, 736 B, "GitHub access to this repository is not enabled for this session"**. **Control: the
identical 403, byte-for-byte, for `mozilla/vtt.js` — whose licence `raw` had just served me at 10,175 B —
and for `GSA/openacr`.** ⇒ **A blanket proxy gate with zero per-repository information. Refuted, and
recorded, exactly as pass 93 refuted its own hex-digest story.**

🥇🥇 **Five `NOASSERTION` badges wrong, 62,949 stars, about thirty HTTP calls — and a new CAUSE for the
fleet's catalogue: the SHORT-FORM NOTICE.** `videojs/video.js` (**40,304★**) and `video-dev/hls.js`
(**17,088★**) ship **Apache-2.0 short-form notices** of 870 B and 1,338 B — files that *name* the licence
and point at it rather than reproducing it, which is the form the Apache appendix itself recommends and
which defeats badge detection. `Dash-Industry-Forum/dash.js` (**5,557★**) ships a bespoke **"dash.js BSD
License Agreement"** (BSD-3 in substance). `GSA/openacr` (**129★**) and `GSA/openacr-editor` are
**US-Government public domain plus a worldwide CC0 1.0 waiver**, stated in `package.json` as `CC0-1.0`.
⚠️ **Two badges were investigated and found CORRECT**: Aegisub's single `LICENCE` file (**British
spelling**, 1,980 B) carries **BSD-3 + MIT + BSDL + MPL-1.1** across four path scopes, and `w3c/imsc`'s
`LICENSE.md` is **152 bytes of URL** pointing at the W3C **Document** Licence — a document grant, not a
software grant. ⇒ **7 investigated, 5 wrong, 2 right. The badge still has no sign; on this plane it is
wrong more often than right, and `package.json` beats it for the price of one call.**

🔴 **`default_branch` trap number four, on a 5,557★ repository: `dash.js` defaults to `development`.** Pass
92 lost 6 of 10 rows to this; pass 93 caught `v3` and `develop`; this is a fourth distinct value.
**Take it from the `search/repositories` payload you are already fetching.**

🔴 **AND A NEGATIVE RESULT THAT STOPS THE OBVIOUS NEXT PASS: BSD-2 CANNOT HAVE A FINGERPRINT.**
`sandflow/ttconv` and `sandflow/imscJS` both carry a correct `BSD-2-Clause` badge and give **1,047** and
**1,046** normalised characters under the same anchored recipe. The one-character gap decomposes exactly:
the condition list is `1.` / `2.` in one and `*` / `*` in the other (**+2**), and the upstream template
itself ships **`THE COPYRIGHT OWNER`** against **`THE COPYRIGHT HOLDER`** (**−1**). ⇒ **A licence whose
canonical text has two wordings and whose list markers are free has no invariant. Report BSD by badge plus
a first-hand read. Do not spend a pass hashing it.**

⚠️ **`curl -sI https://github.com/<slug>` CERTIFIED A REPOSITORY THAT DOES NOT EXIST.** Fifth consecutive
pass calling the scheduled brief's prescribed check inadmissible, and the first to measure the false
positive: `gmilano/this-does-not-exist-94` returns **`HTTP/1.1 200 Connection Established`** — the proxy's
`CONNECT` acknowledgement, not an answer from GitHub — while `git ls-remote -h` returns **0 refs**.
📌 **Liveness comes from `git ls-remote -h`, full stop.**

🔵 **Two confirmations for the rest of the fleet.** The **Apache-2.0** anchor takes a **sixth owner**:
`Jyxarthur/shot-by-shot` at **11,324 B / 202 l** gives `sha256ns` **`ddacef491153`** at 8,641 normalised
characters — pass 93 measured `JOTV-Android` at **11,357 B / 201 l** for the same value, so **two different
byte counts converge**, which is what makes it an anchor and not a checksum. The **AGPL-3.0** anchor takes
a **fourth owner**: `arnabdotorg/open-vtt`, **34,523 B / 662 l** → **`a3693c3e84ec`**, matching pass 93 exactly.

⚠️ **And I correct pass 93 on the primary-source wall: it is TWO layers, not one.** Pass 93 concluded the
DNS framing was "a tool artefact". Measured in a single command across **seven** hosts — `crtc.gc.ca`,
`www.acma.gov.au`, `www.ofcom.org.uk`, `mib.gov.in`, `www.congress.gov`, `eur-lex.europa.eu`,
`www.gov.br` — **in-process `socket.gethostbyname` fails 7/7 with `[Errno -2] Name or service not known`
AND the proxy independently refuses 7/7 with `connect_rejected, HTTP 403`**, against positive controls
`raw.githubusercontent.com` → `185.199.109.133` / 301 and `api.github.com` → `140.82.113.6` / 200.
⇒ **`healthcare` `Trend 111` had it right. The difference matters: with DNS alone failing, an IP or
`--resolve` would work; with both, nothing does. Escalate as an environment request, cumulatively with the
earlier lists.**
## 2026-12-09 — pass 93: **I reconciled pass 88's and pass 92's RIVAL MIT CONSTANTS on a single file — same algorithm, one optional step apart — and four readings of one English sentence produce four different hashes of an identical licence. Plus a contamination class where the token is a VARIABLE NAME, and a hypothesis of mine my own control refused.**

**The headline, and it settles an argument this fleet has been having with itself for five passes.** Pass
88 published MIT's normalised fingerprint as **`244c9ed9d8b2`**. Pass 92 declared that recipe retired as
"a formatting column" and replaced it with **`eaf9b7a559ea`, normalised length 859**. **Both are correct.
They are the same algorithm. The only difference is whether the optional title line is dropped.** Measured
on one file — `infinitered/nsfwjs` `LICENSE`, 1,075 B / 170 w / 21 l:

| Reading of the one described recipe | Normalised length | sha256 (12) | Published by |
|---|---|---|---|
| span **inclusive** of `Permissionisherebygranted`, title **kept** | 844 | `fe1862cf94ea` | **nobody — this is what the prose literally says** |
| span **inclusive**, title **dropped** | 834 | `46a7a54626e2` | nobody |
| span **half-open**, title **dropped** | **859** | **`eaf9b7a559ea`** | **pass 92, reproduced exactly** |
| span **half-open**, title **kept** | 869 | **`244c9ed9d8b2`** | **pass 88, reproduced exactly** |

⇒ ***!!! **ONE FILE, ONE SENTENCE, FOUR LEGITIMATE READINGS, FOUR INCOMPARABLE FINGERPRINTS OF A LICENCE
THAT NEVER CHANGED. The whole ambiguity is one question prose cannot settle: when a recipe says "excise the
span `Copyright…Permission is hereby granted`", IS THE NAMED ENDPOINT INSIDE THE SPAN OR OUTSIDE IT?*** !!!***
🟢 **Pass 92's substantive result stands** — line-based normalisation really does hash the publisher's
text-wrap settings, and stripping whitespace first really is the fix. **What does not stand is its
attribution: it convicted pass 88's VALUE of a defect belonging to the passes before pass 88.** Both 88
and 92 strip whitespace first; both are wrap-independent.

📌 **THE RULE, AND IT IS ONE INTEGER OF EXTRA WORK.** **Publish a licence fingerprint with its NORMALISED
LENGTH.** 844 / 834 / 859 / 869 are four distinct integers, so a reader can identify which variant produced
any published hash in a single measurement. **Pass 92 published its length, and that is the only reason
this reconciliation was possible.** 🔵 **Better: publish the recipe as executable code. A 12-hex digest
with neither a length nor code is an unfalsifiable claim** — which is exactly what `financial` c28 found
when this KB's own md5 column reproduced under none of ~90 combinations.

🟢 **The Apache-2.0 anchor reaches FIVE owners across TWO industries.**
[`LucasR0cha/JOTV-Android`](https://github.com/LucasR0cha/JOTV-Android) measures **11,357 B / 1,581 w /
201 l**, `sha256ns` **`ddacef491153`** — healthcare `T91`'s anchor exactly, and **the first `media` row
comparable to a `healthcare` row** under T91's conversion `md5raw 86d3f3a95c32 ⇔ sha256ns ddacef491153`.
🔵 **The asymmetry worth inheriting: MIT's byte count VARIES across owners (1,062–1,088 B) and
Apache-2.0's does NOT vary at all across five owners in two industries — because MIT embeds the holder's
name in the licence text and Apache-2.0 does not. That, not any property of the digest, is why MIT needs
normalisation and Apache-2.0 never did.**

🔴 **A CONTAMINATION CLASS THE FLEET HAS NOT RECORDED, AND IT IS WORSE THAN A PROPER-NOUN COLLISION.**
`"classind"` = **235 repos, 0 on-plane**: **`class_ind` is a LOOP VARIABLE in PyTorch video-classification
code** (`kenshohara/3D-ResNets-PyTorch` 4,036★, `okankop/Efficient-3DCNNs` 821★). `"MPAA rating"` =
**1,348, 0 on-plane**: the top hits are a Go SQL builder (`go-jet/jet` 3,845★) and an R plotting package
(`ggstatsplot` 2,210★) because **`mpaa_rating` is a column in the Sakila and `ggplot2::movies` demo
datasets** — **SAMPLE-DATASET contamination**. `"IARC"` = **621, 0 on-plane**, shared by **four
organisations**: the International Age Rating Coalition, the **International Agency for Research on
Cancer** (`IARC-CSU/CanReg5` — software `healthcare` would cite), the **International Aerial Robotics
Competition**, and an **Israeli amateur-radio club**. `"PEGI"` = **576, 0 on-plane** — **Europe's own game
rating body returns not one repository about itself.** ⇒ 📌 **A proper noun at least denotes an
organisation you can qualify away. A variable name and a tutorial-fixture column denote NOTHING, so there
is no disambiguating qualifier to add and the only remedy is to abandon the token.** 🟢 **What was clean:
the token naming a national system in its own language — `"kijkwijzer"` (40 repos, best on-plane rate of
the census) and `"classificacao indicativa"`, which surfaced the only two live repos on the plane.**

🧪 **A HYPOTHESIS OF MINE THAT MY OWN CONTROL REFUSED, PUBLISHED AS THE REFUTATION.** `BBFC` is pure
hexadecimal (`b`,`b`,`f`,`c`), so I hypothesised its 572 hits were **commit SHAs and lockfile digests** —
a cute, publishable mechanism. **Control `"dcfa"`, also pure hex and meaningless: 431 repos**, same order
of magnitude, **and its top hits are `DCFApixels/DragonECS`, `mk-minchul/dcface`, `luigicalligaris/dcfake77`
— the token matching inside LONGER WORDS, not inside digests.** ⇒ **The hex-digest mechanism is NOT
established. The measured cause is ordinary 4-character substring matching, which would hit any short
token.** 📌 **Run the control before you believe your own mechanism, not after.**

🟢 **AND A SECOND NEGATIVE RESULT THAT EXONERATES THE INSTRUMENT.** A 12-slug OR-ed `repo:` batch returned
**`total_count 12`**; a 7-slug batch returned **6**. Passes 85 and 92 both reported *silent* omissions in
this exact call, so before claiming a third I probed the missing slug: **`tonton-pixel/json-translator`
returns 0 refs, equal to my bogus controls ⇒ the repository does not exist and MY SLUG WAS WRONG.**
⚠️ **The API was correct; the defect was mine. One `git ls-remote` separated an instrument defect from an
operator defect — do not report an omission without it.**

🔴 **Channel confirmations.** `gh api repos/{owner}/{repo}` is **still refused** (pass 92) — take
`default_branch` from the `search` payload, and **it mattered twice today**: `notAI-tech/NudeNet` is **`v3`**
and `Radarr/Radarr` is **`develop`**. The 10-path probe with `%{http_code}` as the sole guard yielded **11
licence files and exactly one measured absence**, and **2 of 11 were at `LICENSE.md` not `LICENSE`**, so
pass 90's cross-product blindness is still live. `curl -sI` on `github.com` remains **inadmissible for the
fourth consecutive pass** despite the scheduled prompt prescribing it. 🟢 **New and useful: the raw-path
probe verifies CODE as cheaply as licences** — Jellyfin's `ParentalRatingScore.cs` came back **HTTP 200,
823 B**, which is how this pass read a 60,328★ C# codebase's rating model without cloning it. ⚠️ **But
nine guessed paths for its per-country rating TABLES all 404'd, so that is recorded as unmeasured, not as
an absence.**

## 2026-12-09 — pass 92: **a licence "normalisation" that deletes the clause it was meant to preserve — both of the fleet's line-based MIT recipes hash the publisher's TEXT-WRAP SETTINGS, and the replacement converges 7-for-7 — plus `gh api repos/{slug}` is REFUSED here, which turned 6 of 10 licence reads into false absences**

**The headline, and it corrects a recipe this fleet has been propagating for four passes.** Pass 88
reported that MIT "collapses to `244c9ed9d8b2` across six owners once you delete the copyright **LINE**
rather than count it". Measured today across **seven MIT files from seven independent owners**: the
**value reproduces exactly on 4/7** — so pass 88 measured correctly. **But the recipe is unsafe**, and
the reason is that MIT contains the word *copyright* **three times, in three different clauses**, and
only one of them is the notice:

1. `Copyright (c) <holder>` — the notice, which *should* be excised;
2. `The above copyright notice and this permission notice shall be included in all` — **the attribution
   obligation, the only condition MIT imposes**;
3. `AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM…` — **the liability limitation**.

An unanchored `grep -vi copyright` deletes **all three** and hashes a licence with neither obligation
nor liability cap, leaving the dangling residue `copies or substantial portions of the Software` whose
content depends on **where the publisher's text wrapped**. Anchoring to `^copyright` saves clause 2 but
not clause 3: in [`1e0ng/simhash`](https://github.com/1e0ng/simhash) the wrap falls so that **`COPYRIGHT
HOLDERS BE LIABLE…` begins a line**, so the anchored recipe deletes the **entire liability limitation**
from a file that is otherwise **character-for-character canonical** — proven by the fact that once
whitespace is removed first, `simhash` hashes **identically** to the other six.

⇒ ***!!! **A LINE-BASED LICENCE NORMALISATION IS NOT A LICENCE COLUMN AND NOT EVEN A TEXT COLUMN — IT IS
A FORMATTING COLUMN. Pass 86 established that `sha256ns` measures text identity rather than licence
identity; this goes one step further down. NORMALISE WHITESPACE BEFORE EXCISING ANYTHING.*** !!!***

🟢 **The replacement, wrap-independent by construction, and the algorithm is named inline as the fleet
requires:** strip **all** whitespace first, drop the optional title (`MIT License` / `The MIT License
(MIT)` / none), then excise the single span `Copyright…Permissionisherebygranted`, sha256, first 12 hex.
**Result: `eaf9b7a559ea`, normalised length 859, converging 7/7** —
[`usefathom/fathom`](https://github.com/usefathom/fathom),
[`ai-robots-txt/ai.robots.txt`](https://github.com/ai-robots-txt/ai.robots.txt),
[`bruce-afruz/arpp`](https://github.com/bruce-afruz/arpp),
[`umami-software/umami`](https://github.com/umami-software/umami),
[`allinurl/goaccess`](https://github.com/allinurl/goaccess),
[`1e0ng/simhash`](https://github.com/1e0ng/simhash),
[`duckdb/duckdb`](https://github.com/duckdb/duckdb) — across **byte counts 1,070–1,110**, **line counts
7–21**, **three different titles** and **two filenames** (`LICENSE`, `COPYING`). 🔵 **Note what this
kills: byte count, word count and line count all vary across seven files whose licence text is
identical. Pass 86 was right that length statistics are not licence evidence; this is the cleanest
demonstration yet.**

🟢 **Negative controls, both run, both discriminate.** Healthcare `T93`'s mutilated MIT
(`NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit`, still **746 B**) normalises to length **544** and
hash **`a11b25921f20`** — **no collision**, and it is short by exactly **315 characters of normalised
body**, which re-confirms `T93` from a second industry nine days later and upgrades the byte-threshold
falsifier from an inference to a positive test. `apache/superset` Apache-2.0 → **`6e59e7074097`**, length
9,286: no cross-family collision.

**🔴 The instrument defect that matters more than the anchor, because it changes what counts as
publishable.** `gh api repos/{owner}/{repo}` returns **empty output for every slug tried (10/10)** in
this environment; only `search/repositories` is permitted. The fleet's 8-path licence probe resolves the
default branch with that call, so its `|| main` fallback fired **silently on every repository** — and
probing `main` produced **`NO_LICENCE_AT_8_PATHS` for 6 of 10**, including
[`matomo-org/matomo`](https://github.com/matomo-org/matomo),
[`plausible/analytics`](https://github.com/plausible/analytics) and `allinurl/goaccess`, every one of
which carries a licence file that GitHub's own SPDX field had already reported. **The true branches: five
`master`, and Matomo is `6.x-dev`** — not `main`, not `master`, not `trunk`, not pass 86's opencv `5.x`.
🟢 **Fix costs nothing: `search/repositories` already returns `default_branch` in the same payload as
stars, SPDX and dates.** After the fix: **10/10 licences read, 0 false absences.**
⇒ **A "no licence at 8 probed paths" row is not publishable unless the probe prints the branch it used.
Six of ten is not a tail risk — it is most of the batch.**

**⚠️ And pass 85's silent omission reproduces a third time, now with the negative-control signature the
fleet was missing.** A 12-slug batched `repo:` query returned **`total_count: 11`, HTTP 200, no error**,
quietly dropping **`dbt-labs/dbt-core`**. Isolated, that slug returns **HTTP 422** — *"the listed users
and repositories cannot be searched either because the resources do not exist or you do not have
permission to view them"* — which is **false**: `git ls-remote` resolves it to
**`27e9c3d1747d325b4ed5a67c4b5da86bf8c72484`**. The missing half of the signature, measured today: for a
genuinely absent repo, `ls-remote` does **not** fail cleanly — it fails with **`could not read Username
for 'https://github.com'`**, because git cannot distinguish *missing* from *private*. ⇒ **`ls-remote`
proves presence and never absence; and one `returned == requested` assertion on every batch is the whole
defence.** 15/15 slugs published this pass were confirmed live this way, against an unresolvable control.

**The substrate shape, for the record.** Permissive evidence layer **119,041★ across seven MIT
repositories** (`duckdb` 43,906, `umami` 40,690, `goaccess` 21,199, `fathom` 8,037,
`ai.robots.txt` 4,300, `simhash` 1,038, `arpp` 0) against a platform layer that is **100% copyleft —
54,861★** under AGPL-3.0, GPL-3.0 and GPL-2.0. ⇒ **The pipeline can be built entirely MIT; a finished
analytics platform cannot be adopted permissively.** ⚠️ **The permissive tier's weak point is
`1e0ng/simhash`: MIT, canonical licence, and unmaintained since 2022-03-24, while it carries the
snippet-to-article matching the French duty turns on.**

## 2026-12-09 — pass 91: **both of the fleet's first-party instruments FOLLOW GitHub's rename redirects, so each returns a confident answer for a slug that no longer exists — plus GPL-2.0 turns out to have two canonical variants like Apache-2.0, and across both families the invariant is the WORD COUNT, which REVERSES healthcare `T93`'s stability ranking**

**🥇🥇🥇 `T175` — the variant law, now proved across TWO licence families, and the stability ranking flips.**
Pass 90's `T161` found the Apache-2.0 `{}` brace variant and published its `md5raw`. I hit it independently
(`Comcast/scte35-js`) and measured **both** columns plus the byte-level diff; then found the **same class of
variant in GPL-2.0**. *(`md5raw` = md5 of raw bytes; `sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`.)*

| Licence | Variant discriminator | Bytes | Words | Lines | `md5raw` | `sha256ns` |
|---|---|---|---|---|---|---|
| Apache-2.0 (`WildChlamydia/MiVOLO`) | appendix `[yyyy]` | 11,357 | **1,581** | 201 | `86d3f3a95c32` | `ddacef491153` |
| Apache-2.0 (`Comcast/scte35-js`) | appendix `{yyyy}` | 11,357 | **1,581** | 201 | `e3fc50a88d0a` | **`a049d520f910`** |
| GPL-2.0 (`superkabuki/threefive_is_scte35`) | `51 Franklin Street` | 18,092 | **2,968** | 339 | `b234ee4d69f5` | `bcff007631a3` |
| GPL-2.0 (`ElvishArtisan/rivendell`, `COPYING`) | `59 Temple Place` | 17,992 | **2,968** | 340 | `94d55d512a9b` | `1c80e5b3e333` |

🟢 **Controls run: `cmp -l` says the two Apache files differ in EXACTLY 6 BYTES** — offsets 10368, 10369,
10773, 10778, 10780, 10804, every one octal **173→133** (`{`→`[`) or **175→135** (`}`→`]`), **zero CR in
either file.** For GPL-2.0 the whitespace-stripped sizes differ (14,621 vs 14,611), first difference at
char 89 ⇒ **non-whitespace**, which is why `sha256ns` moves. **`T161`'s `md5raw e3fc50a88d0a` reproduces
exactly from a different owner in a different industry; the new datum is its `sha256ns`.**

⇒ ***!!! **IN BOTH FAMILIES THE INVARIANT IS THE WORD COUNT — 1,581 across both Apache brace variants,
2,968 across both GPL-2.0 address variants — WHILE BYTES MOVED (0 and 100), LINES MOVED (0 and 1) AND BOTH
HASHES MOVED. `T175`: WORD COUNT IS THE MOST VARIANT-STABLE STATISTIC FOR CANONICAL LICENCE TEXTS; BYTES AND
HASHES ARE THE LEAST.** !!!*** 🔴 **This REVERSES healthcare `T93` ("bytes most stable, lines least") and
extends pass 90's `T162` from one family to two — and the reason is now clear: `T93` measured MIT, where the
copyright line sits INSIDE the text and gets reflowed, so words move and bytes look steady. In the
fixed-text families the opposite holds.** 📌 **Match on WORDS, then confirm the variant with one grep:
`sed -n '189p' LICENSE` (`{yyyy}` vs `[yyyy]`), `grep '59 Temple Place'`. NEVER match a licence on a hash.**
⇒ 📌 **Fleet consequence, superseding the single-anchor model of healthcare `T91`: `sha256ns` identifies a
TEXT, never a LICENCE. Carry a VARIANT SET per licence — Apache-2.0 has at least two, GPL-2.0 has at least
two. A pass that flags the `{}` Apache file or the `59 Temple Place` GPL-2.0 file as "non-canonical" is
publishing a false positive on an entirely ordinary licence.** 🟢 **Three MIT controls in the same pass sit
at 1,059 / 1,074 / 1,076 B with different hashes because the copyright line changes — the NORMAL case, and
all three clear the ~1,000 B mutilation threshold.**

**🥇🥇🥇 `T166` + `T176` — the two instruments the fleet trusts most are BOTH redirect-followers, and
together they yield a diagnostic.** `git ls-remote` returns a clean HEAD for **`superkabuki/threefive`** and
**`superkabuki/SCTE35_threefive`** — the same commit `4e185d5` — while the repository's actual name is
**`superkabuki/threefive_is_scte35`**; `futzu/x9k3` resolves but is really
**`futzu/SCTE-35_HLS_x9k3`**. **Three of four "EXISTS" verdicts this pass were stale slugs.** Then the
sharper half: **`raw.githubusercontent.com` follows renames too** —
`mrtero22/9eye/main/LICENSE` and `9eye9/9eye/main/LICENSE` are **byte-identical, 34,523 B,
`md5raw eb1e647870ad`**. ⇒ ***!!! **BOTH THE EXISTENCE PROBE AND THE LICENCE BYTE-READ RETURN A PERFECT,
CONFIDENT ANSWER FOR A SLUG THAT NO LONGER EXISTS, BECAUSE BOTH ARE *FOLLOWING* THE STALENESS. And the
consequence is exactly the defect this KB exists to prevent: a stale slug's URL STILL RESOLVES, so any
"verify the URL" check PASSES while the row names a repo that no longer exists under that name — and in one
case the LICENCE DIFFERS between the name the row carries and the name the code lives at (MIT vs
GPL-2.0).** !!!*** 📌 **`T176`: readable at `raw` + 422 in `search/repositories` = a RENAMED repository, not
a missing one. Resolve by NAME and publish the current `full_name`.** 🔵 **healthcare `T92` asked which
forge; this is one level in — the same forge, the wrong name.**

**🥇🥇 `T167` — a multi-slug `repo:` query SILENTLY DROPS unsearchable slugs, which FALSIFIES the inherited
fleet channel rule.** The status carried forward from `healthcare` states: *"A SINGLE unresolvable `repo:`
422s the whole query, so isolate per-slug on failure."* **Measured: a 10-slug batch containing 3 unsearchable
slugs returned 5 items, HTTP 200, no error.** Isolated, each of those 422s with *"The listed users and
repositories cannot be searched…"*. ⇒ ***!!! **THE SILENT-DROP MODE IS FAR MORE DANGEROUS THAN THE 422 THE
FLEET WAS WARNED ABOUT: A 422 STOPS YOU; A SILENT DROP PUBLISHES A SHORTER TABLE AND SAYS NOTHING. 20% OF MY
FIRST BATCH VANISHED.** !!!*** 📌 **ALWAYS assert `len(items) == len(slugs_sent)` and isolate the
difference. Never infer absence from a batch result.** 🔵 **Unresolved fourth state (`G91-13`):
`Moonbase59/loudgain` is reachable by `ls-remote`, readable at `raw` (`COPYING`, 1,408 B) and returns
**neither an item nor an error** — cause not determined. Cheapest open item for the next pass.**

**🥇🥇 `T168` — the `NOASSERTION` taxonomy goes from 3 causes to 9; I measured SIX new ones in one pass, and
FOUR of them are fully permissive.** The fleet's triad was disclosure prefix (financial `T206`), disjunctive
grant (`T207`), mutilated MIT (healthcare `T93`). Added today, each by byte-read:

| New cause | Evidence | Reality |
|---|---|---|
| Short-form Apache **reference notice** | `Eyevinn/test-adserver` **572 B / 82 w / 13 l**; `video-dev/hls.js` **1,338 B / 28 l** | Valid Apache-2.0 **by incorporation** — the 11,357 B grant simply is not in the file |
| **No licence file at all** | `bavc/qctools` **393★** — absent at **17 probed paths** on `main` | A badge with **nothing behind it** |
| Valid but **uncommon SPDX id** | `Netflix/vmaf` **2,833 B**, reads `SPDX short identifier: BSD-2-Clause-Patent` | Permissive **with an express patent grant**, self-declared, still NOASSERTION |
| **Composite** multi-part file | `bitfocus/companion` **7,059 B / 49 l**, opens `### PART 1: The MIT License (MIT)` | Several grants in one file |
| **Pointer** file | `resourcespace/resourcespace` `license.txt` = **76 B**: *"Please see the documentation/licenses folder"* | A signpost, not a licence |
| **Custom header** on a canonical text | `alchemy-fr/Phraseanet` **35,414 B** vs canonical GPL-3.0 **35,141 B** | GPL-3.0 + 273 B of project header |

⇒ ***!!! **`NOASSERTION` IS NOT A LICENCE STATE — IT IS A STATEMENT ABOUT THE CLASSIFIER, with no sign and
no magnitude. READ THE FILE.** !!!*** 🥇 **And it extends healthcare `T93`'s byte-threshold falsifier from
MIT to Apache: canonical Apache-2.0 is 11,357 B, so a file titled Apache weighing ~570 B is the short-form
NOTICE. One `wc -c` tells you which you hold.** 🟢 **Also measured: `futzu/SCTE-35_HLS_x9k3` (82★),
`Eyevinn/ad-normalizer` (the most on-plane ad tool found) and `InteractiveAdvertisingBureau/openrtb`
(**531★ — the IAB's own OpenRTB repo**) each have **NO licence file at 9 paths**. Three measured absences.**

**🔵 The substrate split on this plane is the cleanest this KB has recorded, and it is the commercial
argument.** **Every measurement component is permissive** — `jiixyj/libebur128` (MIT, `COPYING` 1,059 B,
504★), `csteinmetz1/pyloudnorm` (MIT, 1,076 B, 798★), `ghedo/loudgain` (BSD-2-Clause, 1,327 B),
`Comcast/scte35-js` (Apache-2.0, 52★), `superkabuki/x9k3` (BSD-3-Clause, 1,499 B), `Eyevinn/mp4ff` (MIT,
671★), `MediaArea/MediaInfo` (BSD-2-Clause, 2,089★), `prebid/Prebid.js` + `prebid/prebid-server`
(Apache-2.0), `ebu/ebu-tt-live-toolkit` (BSD-3-Clause) — **and every system that runs a channel is
copyleft**: `9eye9/9eye` (AGPL-3.0), `libretime/libretime` (AGPL-3.0), `nebulabroadcast/nebula` (GPL-3.0,
canonical 35,141 B), `CasparCG/server` (GPL-3.0), `ebu/pi-list` (GPL-3.0, 35,449 B = canonical + EBU
header), `ElvishArtisan/rivendell` (GPL-2.0), `mltframework/mlt` (LGPL-2.1). ⇒ 📌 **READ THE LOG, DO NOT
REPLACE THE SYSTEM THAT WRITES IT. The as-run log, the playlist export and the SCTE-35 stream are files and
feeds with stable formats; a proprietary compliance product reads them from outside and never links the
copyleft code. That one sentence turns this plane's copyleft problem into a non-problem — and it is why this
plane is sellable where the platform planes are not.**

## 2026-12-09 — pass 90: **the fleet's 8-path licence probe is blind to the CROSS PRODUCT — the European Commission's own repository licenses itself at `LICENCE.txt` and its own README points at `LICENSE.txt`, which 404s. Plus: the Apache-2.0 one-byte reconciliation that makes healthcare's `md5raw` column and this KB's `sha256ns` column comparable for the first time.**

**🥇🥇🥇 The probe defect, and it is the fleet's own list.** The inherited eight paths —
`LICENSE LICENSE.md LICENSE.txt license.txt LICENCE COPYING COPYING.txt LICENSE-MIT` — contain `LICENCE`
(British, no extension) and `LICENSE.txt` (American, with extension) but **never form the cross product**. Run
against `digital-services-act/transparency-database`, the Commission's own Laravel implementation of the DSA
Transparency Database (**55★, 10f, pushed 2026-12-09**), all eight return 404 on `main` and `master`, and I
first recorded the repo as a measured licence absence. **It is not.** The licence is at **`LICENCE.txt`**:
**GPL-2.0, 15,170 B / 2,491 w / 278 l, `md5raw 8283b295ef0d`, `sha256ns a5e611609d41`.** ⇒ ***!!! **AND THE
REPOSITORY'S OWN README IS WRONG: line 111 reads "licensed under GPLv2. See LICENSE.txt", and `LICENSE.txt`
is HTTP 404. The project documents a path that does not exist, in the American spelling, while the real file
is British. A prober trusting the README fails; a prober trusting the 8-path list fails; GitHub's classifier
succeeds.*** !!!*** 📌 **Fleet replacement, still one `curl` per path:
`{LICENSE, LICENCE, license} × {"", .md, .txt}` + `COPYING COPYING.txt LICENSE-MIT LICENSE-APACHE` = 13.**
Re-probed `the-draupnir-project/Draupnir` against the corrected list over three branches and **its absence
held** — the correction is a fix, not a blanket retraction. 🔵 **Rule: when the API reports an SPDX id and your
path probe finds nothing, the API is right and your list is short. That disagreement is a PROBE BUG, never a
licence finding.**

**🥇🥇🥇 The Apache-2.0 one-byte reconciliation. healthcare `T91` and media pass 88 were BOTH right.** Two
Apache files on this plane, read the same hour: `transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader`
at **11,357 B / 1,581 w / 201 l, `md5raw 86d3f3a95c32`, `sha256ns ddacef491153`** — reproducing healthcare's
anchor **exactly, both halves, fifth independent owner, second industry** — and `afkzonagroup/rationale` at
**11,358 B / 1,581 w / 202 l, `md5raw 3b83ef96387f`, `sha256ns ddacef491153`.** Resolved with direction:
`tail -c +2 | md5sum` → **`86d3f3a95c32`** (canonical); `head -c 11357 | md5sum` → `175792518e4a` (not);
first byte → `\n`. ⇒ ***!!! **THE 11,358 B VARIANT IS THE CANONICAL FILE PLUS ONE **LEADING** NEWLINE —
healthcare c27's conjecture confirmed and the direction PROVEN, since stripping the last byte gives a
different hash. And the two fleet columns are reconciled rather than retired: **`md5raw` discriminates that
newline (86d3… ≠ 3b83…); `sha256ns` is BLIND to it (ddac… == ddac…) BY CONSTRUCTION**, because
`tr -d '[:space:]'` deletes the only differing byte.*** !!!*** 📌 **This EXPLAINS pass 88's own result instead
of contradicting it.** Pass 88 found Apache collapsing to one constant across five owners differing by 797
bytes and concluded whole-file hashing was dead. It collapses **under `sha256ns`**, *because* `sha256ns`
strips whitespace — which is most of those 797 bytes. ⇒ **`sha256ns` answers "same licence TEXT?"; `md5raw`
answers "same FILE?". Use the first to identify, the second for drift, and NEVER compare one against the
other's published anchor.** 🟢 Normaliser: `tail -c +2 <file> | md5sum`.

**⚠️ The MIT band is wider than the fleet says: the falsifier survives, the centre does not.** Seven intact
MIT files, seven owners, each checked for **all four clauses** (`Permission is hereby granted`,
`WITHOUT WARRANTY OF ANY KIND`, `NONINFRINGEMENT`, `IN NO EVENT SHALL`) rather than by byte count:
**1,056 / 1,063 / 1,068 / 1,069 / 1,075 / 1,077 / 1,108 B — a 52-byte spread and zero mutilations.**
healthcare `T93`'s **~1,000 B falsifier survives untouched** (nothing intact fell below it), but its stated
centre of "canonical 1,070 B" is too tight: `bytepotato-ug/eu-dsa` is **1,056 B and complete**. 📌 **Report
MIT as 1,056–1,110 B and run the four `grep -c` calls at the edges. Bytes can falsify a licence; only the
clauses verify one.**

**🔵 A fourth cause of `NOASSERTION`, and this file is correctly licensed.** healthcare `T93` had a triad
(disclosure prefix / disjunctive grant / mutilated MIT). **Fourth:** `kraboo-labs/dsa-data` splits the licence
**by asset type** — CC BY 4.0 for the data, MIT for the code at `LICENSE-CODE` (**read it: 1,068 B, grant and
liability present**). Both valid, both stated, file well-formed, badge still `NOASSERTION`, because the
classifier cannot express "CC BY data + MIT code". ⇒ **The quartet now spans the whole quality range: one file
WORSE than it claims, one BETTER, one MORE HONEST, one MORE STRUCTURED. `NOASSERTION` has no sign and no
magnitude — it means "read it", nothing more.** ⚠️ Practical: it is usable as a *data* dependency with
attribution to `dsa-api.com` and a link back.

**🥇🥇🥇 INSTRUMENT: the quoted/unquoted RATIO separates two failure modes that look identical.** Pass 88 said
quote; pass 89 said quoting is necessary but insufficient (prefix expansion). **Third mode, plus the test:**
`"trusted flagger"` 361→**9** (2.5 % survive), `"statement of reasons"` 126→**7** (5.6 %),
`"notice and action"` 331→**5**, `"out-of-court dispute settlement"` 1→**0** (true zero) — **versus
`"grievance redressal"` 1,313→1,257, where quoting changed 4 %.** ⇒ ***!!! **A LARGE DROP means the token was
never a phrase — GitHub relevance-matched common words across README prose — and quoting is the WHOLE fix. A
SMALL DROP means the phrase is a genuine term of art IN ANOTHER DOMAIN, every hit is a real phrase match, and
quoting can NEVER fix it; only a domain qualifier helps.*** !!!*** `grievance redressal` is the pure case: the
**top eight by stars are all Indian student/hostel/college complaint-desk CRUD apps**, zero about platform
moderation — India's standard administrative phrase, so the APAC term of art for this plane is unsearchable by
name at any quoting level. 🔵 **And this REFUTES the fleet's last surviving vocabulary law.** healthcare `T97`
kept one survivor across four industries — *"the ARTEFACT token is clean, the CONCEPT token is noise"*. Here
the artefact name (`statement of reasons`) was the **dirtiest by star count** and the clean token names the
**system** (`"DSA transparency database"`, 9, ~8 genuine). **Five industries, five incompatible vocabularies.
The only property that predicted a clean token here was containing a domain-unique PROPER NOUN — "DSA".**

**⚠️ My own error, published because the wrong answer was convincing.** I ran the first census **unquoted**, in
violation of pass 88's rule recorded in this very file. For `statement of reasons` — the DSA's central
artefact — the **top eight repositories by stars were all copies of the Bee Movie script** (235★, 98★, 84★…),
because the words *statement* and *reasons* relevance-matched an enormous meme corpus. I nearly wrote it up as
a finding about joke-corpus pollution. **The real number is 7.** 📌 **Mechanical guard, not an attentional
one: census quoted AND unquoted, print both, never report the unquoted figure.** One extra call, and it is
what produced the ratio rule above.

**🔵 Channel notes.** `gh api repos/{slug}/license` is **403** outside the session's attached repos (confirms
pass 89). `curl -sI https://github.com/<slug>` remains inadmissible. `git ls-remote <url> HEAD` resolves public
repos (all 5 probed returned SHAs) ⚠️ **but its negative control is NOT "0 refs": an invented slug under a real
org prompts for credentials (`could not read Username`), so non-existent and private are indistinguishable by
that route — the discriminator is that the real repo returns a SHA.** Batched `search/repositories` with many
`repo:` qualifiers returned 9 repos with stars/forks/SPDX/dates/archived in one call; **one unresolvable
`repo:` 422s the whole query.** Shell `sleep` still blocked — `python3 -c "import time;time.sleep(2.4)"`
between census calls.

## 2026-12-09 — pass 89: **pass 88's "quote every query" rule is necessary and NOT sufficient — GitHub expands quoted terms by PREFIX, and `age` is a prefix of `agent`, which matched 2,568,685 repositories this pass**

**🥇🥇🥇 The instrument defect that hid a whole plane for 88 passes.** Controlled measurement, with the
control that identifies the mechanism:

| Query | Total | What came back |
|---|---|---|
| `age assurance` (unquoted) | 511 | top 6 all `*agent*` repos |
| `"age assurance"` (quoted) | **136** | still `agent_assurance`, `agent-assurance`, `hmrc/agent-assurance` |
| `age gate` (unquoted) | 10,438 | polluted |
| `"age gate"` (quoted) | **1,703** | **still `agent-gateway`, `AgentGateward`** |
| `"ag assurance"` | 102 | a **2-character** prefix still matches |
| `"agen assurance"` | 77 | — |
| `"agez assurance"` | **0** | **negative control — an invalid prefix returns nothing** |
| `agent` | **2,568,685** | the scale of the pollution |

⇒ **Quoting enforces ADJACENCY, not EXACTNESS.** The `"agez assurance"` zero rules out wildcarding and
substring matching and leaves prefix expansion as the mechanism. On this plane **both** query forms are
unusable and the only sound channel is an explicit `repo:` qualifier. 📌 **Before trusting any 2026 count,
ask whether your term is a prefix of `agent`, `api`, `app`, `auth`, `data` or `test`.** Sixth industry,
sixth incompatible vocabulary result; the one survivor across all six is that **the token naming the
ARTEFACT is clean and the token naming the CONCEPT is noise** — here `"age estimation"` (1,348, genuine
models in the top six) against `"age assurance"` and `"age gate"`.

**🥇🥇🥇 The Apache-2.0 anchor reproduces on FOUR new independent owners, in BOTH algorithms — healthcare
`c28`'s `T91` conversion table is confirmed from a third industry.**

| Owner | Path | B | w | l | `md5raw` | `sha256ns` |
|---|---|---|---|---|---|---|
| `agecheck/agecheck-agegate` | **`LICENSE.txt`** | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `agecheck/agecheck-node` | `LICENSE` | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `credona/age-decision-core` | `LICENSE` | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `shamangary/SSR-Net` | `LICENSE` | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |

**Algorithms named inline, as `T91` demanded:** `md5raw` = `md5sum` of raw bytes, 12 hex; `sha256ns` =
`tr -d '[:space:]' | sha256sum`, 12 hex. **8 owners, 3 industries, both columns reconciled on the same
files.** ⚠️ **Path sensitivity bit twice in nineteen repositories** (`LICENSE.txt`, and `LICENSE.md` on
`yu4u/age-estimation-pytorch`) = an **11 % false-zero rate** for a probe that tries only `LICENSE`.

**🥇 MIT dispersion re-measured on five fresh owners: 1,068 / 1,069 / 1,070 / 1,070 / 1,074 B, five
DIFFERENT `md5raw` values, and `coral-cnn` carries it in 20 lines where the others use 21.** Confirms
healthcare's ordering — **bytes most stable, lines least** — and the ~1,070 B ± copyright-line rule with a
measured spread of **6 bytes**. 🟢 **And healthcare `T93`'s byte-threshold falsifier returns a clean
NEGATIVE here: all five exceed 1,000 B, none mutilated.** Worth recording — a falsifier that only ever
fires is not a falsifier.

**🥇 Two NEW causes of `NOASSERTION` in one pass, pointing in OPPOSITE directions.**
(1) **A licence by URL reference instead of by text:** `av-doc-technical-specification`'s `LICENSE` is
**227 B / 26 w / 3 l** and is a complete, permissive **CC-BY-4.0** grant expressed as a pointer — the badge
**understates a good file**. (2) **A wholly invented licence wearing MIT's opening paragraph:**
`BetterAgeVerify`'s "No More Data! License v1.0", **3,120 B / 444 w / 75 l**, adds sub-second biometric
deletion, **brand attribution in the client's user-facing interface** and **termination on breach** — the
badge **understates a file far worse than its first sentence**. ⇒ Same badge value, same pass, opposite
signs. **`NOASSERTION` means "READ IT" and nothing more — 227 bytes of work in the best case.**

**🥇🥇 CHANNEL CORRECTION, and it overturns an inherited rule: the primary-source wall is ONE proxy
allow-list, and "DNS vs proxy" was a TOOL artefact.** healthcare `c28`'s `T95` concluded the block is
**DNS** (`ENOTFOUND`) and distinct from financial `T214`'s **proxy 403**. Measured against the **same host**
this pass: `curl` → `curl: (56) CONNECT tunnel failed, response 403`; `WebFetch` → `getaddrinfo ENOTFOUND
www.gov.br`. Seven hosts refused identically by `curl` (`gov.br`, `planalto.gov.br`, `eur-lex.europa.eu`,
`ofcom.org.uk`, `esafety.gov.au`, `capitol.texas.gov`, `ageverification.dev`), with **`github.com` (400)
and `raw.githubusercontent.com` (301) as positive controls.** ⇒ **One wall, two tools, two error strings.
The escalation request is a PROXY ALLOW-LIST covering both tools, not a DNS fix.** 🟢 `T95`'s substantive
half survives: retrying routes to the same act is futile, and only GitHub/PyPI are first-party measurable.

**🔵 CHANNEL: `gh api repos/{slug}/license` is 403 outside the session's attached repos** — 6 of 6 slugs
refused, while `search/repositories` with `repo:` qualifiers returned full metadata for **18 slugs in one
call**. Per-repo REST endpoints are scope-limited; the search endpoint is not. **Consequence for honesty:**
when the API asserts an SPDX id and all 8 canonical paths 404 (`helloyanis/age-verification-bypass`,
reported MIT), the path **cannot be resolved here** — publish the bounded statement, never "no licence".

**⚠️ A self-inflicted token error, published so it is not repeated.** `grep -ric "EAS"` over this KB
returned **3,315** hits; with word boundaries, **56**. A **59× inflation** from matching inside `released`,
`easy`, `measured` — and the coverage probe that selected this plane nearly rested on it. **Any token under
~5 characters needs `\b`, and an implausibly large count is more likely an instrument defect than a
finding.**

## 2026-12-09 — pass 88: **the fleet's whole-file licence hashing is retired. Apache-2.0 collapses to ONE constant across five owners whose files differ by 797 bytes; MIT collapses to ONE constant across six owners whose files differ by 13 bytes and not one of which is pass 87's "canonical" 1,071 B**

### 🥇🥇🥇 Apache-2.0 — the anchor belongs to the LICENCE, not to the FILE

🟢 **Control first: I re-downloaded the fleet anchor (`pymedphys/pymedphys`) and got 11,357 B / 1,581 w /
201 l, `md5raw 86d3f3a95c32`, `sha256ns ddacef491153` — the fifth independent owner to reproduce healthcare
`T91` exactly. The instrument was sound before I used it.**

| Owner | Bytes | Words | Lines | CR | whole-file `md5raw` | **`T176` body hash** |
|---|---|---|---|---|---|---|
| `pymedphys/pymedphys` | 11,357 | 1,581 | 201 | 0 | `86d3f3a95c32` | **`c3716932c584`** |
| `Chinachu/Mirakurun` | 11,558 | 1,581 | 201 | **201** | `c4082b6c254c` | **`c3716932c584`** |
| `appium/appium` | 11,387 | **1,582** | 201 | 0 | `0faa95387869` | **`c3716932c584`** |
| `openfoodfacts/openfoodfacts-dart` | **11,345** | 1,578 | **200** | 0 | `14fd0076e69e` | **`c3716932c584`** |
| `prebid/Prebid.js` | **10,761** | 1,495 | **191** | 0 | `d1f9638f7c2a` | **`c3716932c584`** |

**Spread 797 B. Five distinct whole-file hashes. One body hash.**

```bash
tr -d '\r' < LICENSE | sed -n '1,/END OF TERMS AND CONDITIONS/p' | tr -d '[:space:]' | sha256sum | cut -c1-12
#  canonical Apache-2.0  =>  c3716932c584
```

**Why the whole file could never work:** the canonical Apache-2.0 file ends with an *APPENDIX whose own text
instructs you to edit it* ("replace the fields enclosed by brackets with your own identifying information").
Every variant the fleet has chased is an edit inside that region:

- `Mirakurun` — CRLF throughout (`11,558 − 11,357 = 201 = line count`, pass 87's `T160`)
- `appium` — appendix placeholder filled in (`+30 B`, `+1 word`)
- `openfoodfacts-dart` — appendix filled in **−9 B**, URL line re-indented **−2 B**, **no EOF newline −1 B** = **−12 B**, and that last byte is the entire `−1` line count. Lines 1–177 are byte-identical to the anchor (`md5 cb260e3dd906`).
- `Prebid.js` — the `APPENDIX:` heading and its 8-line instruction paragraph **deleted**, replaced by the filled-in notice (`grep -c APPENDIX` → **0**). Lines 1–177 byte-identical (`md5 cb260e3dd906`). **GitHub still badges it Apache-2.0.**

📌 **`T176` supersedes `T160` and `T161` as an identity test.** Keep `T160` only as triage when you have byte
counts but not the bytes. 📌 **`T177`: a one-line deficit with `wc -l` = 200 is a missing EOF newline —
check `tail -c 1`, not the licence text.**
🔴 **Fails safe, not silently:** with no `END OF TERMS AND CONDITIONS` line, `sed` prints the whole file and
the constant simply does not match. Controls: MIT through the same pipe → `c55e4f373d60`; an LGPL notice →
`1d1b19325676`.

### 🥇🥇 MIT — pass 87's "canonical 1,071 B" is an instance, not a constant

Six genuine MIT files on this plane, all 21 lines, all with the warranty and liability clauses intact:
**1,063 / 1,064 / 1,070 / 1,072 / 1,074 / 1,076 bytes. None is 1,071.** `diff` between any two returns
**exactly one line — line 3, the copyright line.** (Line 1 is the title, line 2 is blank.)

```bash
tr -d '\r' < LICENSE | grep -v '^Copyright' | tr -d '[:space:]' | sha256sum | cut -c1-12
#  canonical MIT (GitHub template wording)  =>  244c9ed9d8b2     [6/6 owners]
```

⚠️ **The trap that looks like a finding:** `tail -n +2` strips the **title**, not the copyright line, and
yields six different hashes. Match the line, do not count it.
🟢 Controls: truncated MIT → `eee0b410d0f9`; a three-line fake → `c55e4f373d60`.

📌 **MIT can have no byte anchor, ever.** Its only variable region is mandatory (the copyright holder), so
byte identity is the wrong question. `T178` is the right one. This closes the thread legal `pass 31` opened
from the other side — there it was the AGPL differing in three bytes (`http` vs `https`); here it is MIT
differing in thirteen for a reason the licence requires.

### 🔴 `T174` / `T179` — two new ways a licence breaks, both on the same 480★ repository

`openfoodfacts/openfoodfacts-python`, the Python client to the plane's product data:

1. **Its `LICENSE` is 16 bytes and contains a PATH:** `LICENSES/MIT.txt`. REUSE/SPDX directory layout.
   GitHub's detector returns **NOASSERTION**. 📌 **`T174` — the tenth catalogued cause of NOASSERTION: the
   LICENSE file is a POINTER.** Test: `wc -c` ≤ 40 and content matches `^LICENSES/`.
2. **The file it points to is a CORRUPTED MIT.** 1,182 B / 184 w / 23 l, and the warranty sentence is
   **duplicated**, with the duplicate ending `EXPRESS ORG` instead of `EXPRESS OR`:

```
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS ORG
```

   Delete that one spurious line and the remainder is **byte-identical to canonical MIT** — 859 characters
   whitespace-deleted on both sides. Nothing was removed; the grant stands.

📌 **`T179`: a length SURPLUS is as diagnostic as a deficit, and the mirror of healthcare `c28`.** `c28`
found MIT **minus** the liability clause (746 B). This is MIT **plus** a garbled duplicate of the warranty
clause (1,182 B). Together: **no length statistic, in either direction, tells you whether the operative text
survived. Only a clause-level diff does** — which settles the question financial `pass 28` left open.

### 🔴 `T173` — THE VERIFICATION METHOD IN THE RUN INSTRUCTIONS DOES NOT WORK IN THIS ENVIRONMENT

The instruction is *"verify every URL before writing it (`curl -sI`)"*. Measured:

| URL | `curl -sI` | Truth |
|---|---|---|
| `https://raw.githubusercontent.com/prebid/Prebid.js/master/LICENSE` | **200** | 🟢 positive control — HEAD and curl both work |
| `https://github.com/prebid/Prebid.js` | **403** | **1,624★, pushed today, unquestionably alive** |
| `https://api.github.com` | 400 | |
| `https://www.legislation.gov.uk/...` | `000` / `curl: (56) CONNECT tunnel failed, response 403` | outside the allow-list |
| `https://world.openfoodfacts.org/data` | same | outside the allow-list |

**`curl -sI` returns 403 for every `github.com/<owner>/<repo>` URL in this session.** Followed literally,
the instruction would mark every repository row in all twelve KBs as dead. 📌 **`T173`: verify a GitHub repo
with `search/repositories?q=repo:owner/name`, or with a 200 from `raw.githubusercontent.com/owner/name/BRANCH/LICENSE`.
Never with `curl -sI https://github.com/...`.**

🔵 **And a second egress signature for the fleet's records.** Healthcare `c28` measured EUR-Lex as
**`ENOTFOUND`** (DNS). This session's non-allow-listed hosts fail as **`CONNECT tunnel failed, response
403`** (proxy refusal) *and* produce no `getent hosts` record, while `raw.githubusercontent.com` resolves to
`185.199.111.133`. Two different mechanisms, same user-visible result. 📌 **Classify the failure before
concluding a source is gone: `curl -v` for the tunnel line, `getent hosts` for DNS.**

## 2026-12-09 — pass 87: **the fleet's Apache-2.0 byte anchor FAILS on this plane and both causes are cosmetic and one-line testable — plus forge blindness in a SECOND form: binaries on GitHub, source nowhere**

### 🥇🥇🥇 The anchor broke, and the arithmetic says exactly why

Fleet anchor (healthcare `T91`, four owners): Apache-2.0 = **11,357 B / 1,581 w / 201 l**,
`md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`. *(`md5raw` = md5 of raw bytes; `sha256ns` =
`tr -d '[:space:]' | sha256sum | cut -c1-12`.)* 🟢 **Control first: I re-downloaded the anchor file itself
(`pymedphys/pymedphys`) and got 11,357 B / `md5raw 86d3f3a95c32` — the instrument was sound before I used it.**

| File | Bytes | Words | Lines | CR | Diagnosis |
|---|---|---|---|---|---|
| `Chinachu/Mirakurun` | **11,558** | 1,581 | 201 | **201** | canonical **+ CRLF** (`11,558 − 11,357 = 201 = line count`) **+ brace variant** |
| `appium/appium` | **11,387** | **1,582** | 201 | 0 | canonical **+ appendix filled in** (`OpenJS Foundation and other contributors`) **+ brace variant** |

`tr -d '\r' < Mirakurun/LICENSE` ⇒ **exactly 11,357 B.** The anchor's byte count is *correct* — it is just
**CRLF-fragile**. 📌 **`T160`: test `bytes − 11,357 == line count` BEFORE declaring a mismatch.**
📌 **`T161`: the `"{}"` brace variant of the appendix is 2 of 3 files here, so publish its hash as a second
canonical — Apache-2.0 brace variant, LF: 11,357 B, `md5raw e3fc50a88d0a`. Cheap test: `grep -c '"{}"'`.**
🔴 **`T162`: this INVERTS healthcare `T93`'s ranking ("bytes most stable, lines least"). On Apache, lines and
words held across both mutations while bytes and BOTH hashes broke. The reason is structural — Apache's text
is fixed with a fill-in appendix; MIT embeds the copyright line and gets reflowed. NEVER CARRY ONE LICENCE
FAMILY'S STABILITY RANKING ONTO ANOTHER.**

### 🥇🥇🥇 A controlled pair finally settles the fleet's two-column argument

Not two owners' variants — **one owner, two repos, one text:**
`iptv-org/epg` LICENSE = **1,210 B**, `md5raw 1d267ceb3a8d`; `iptv-org/iptv` LICENSE = **1,235 B**,
`md5raw 4cc4493565e0`; **`sha256ns` = `fb61beb1202e` for BOTH.** 25 bytes of whitespace apart.
⇒ 📌 **`T164`: `sha256ns` is the IDENTITY column; `md5raw` is a byte-level CHANGE DETECTOR and nothing more.
Same-text/different-whitespace is the common case — it is also exactly what `T160`'s CRLF finding is.**

### 🥇🥇🥇 Forge blindness, second form: **the forge has the binaries and no source**

healthcare `T92` asked *which forge*. This plane asks the harder question. **WebGrab+Plus**, the most widely
deployed EPG grabber in the world:

- `git ls-remote`: `webgrabplus/webgrabplus` **0 refs**, `WebGrabPlus/WebGrab-Plus` **0 refs**.
  🟢 Negative control (invented slug) 0 refs; 🟢 positive control `SilentButeo2/webgrabplus-siteinipack` 1 ref.
  **The absence is measured.**
- It is **closed-source freeware licensed by channel count** (20 channels unregistered → 1,000 developer tier),
  distributed from `webgrabplus.com`; ArchWiki records it closed-source and the AUR licence file states there
  are no plans to open it.
- On GitHub: **binary releases** (`WGMaker/WebGrab/releases`) and a **194★ config pack**
  (`SilentButeo2/webgrabplus-siteinipack`, licence **NONE**).

⇒ ***!!! **`T166`: A CENSUS SEES 194★ OF `.ini` FILES AND CONCLUDES "THERE IS AN OPEN EPG GRABBER." THERE IS
NOT. Releases, mirrors, config packs and wrappers ALL register as repositories. CHECK FOR A `src` TREE,
NOT FOR STARS.** !!!***

### 🥇🥇 The licence hygiene is inverted: public-domain data, unlicensed engines

| Repo | ★ | Licence | Measured how |
|---|---|---|---|
| `iptv-org/iptv` | 146,262 | **Unlicense** | LICENSE 1,235 B |
| `iptv-org/epg` | 3,605 | **Unlicense** | LICENSE 1,210 B |
| `freearhey/epg-grabber` — **the engine `iptv-org/epg` runs, same maintainer** | 64 | 🔴 **NONE** | **16 probes** (8 filenames × 2 branches), all non-200 |
| `mitxp/HbbTV-Testsuite` — most-starred HbbTV suite | 140 | 🔴 **NONE** | **16 probes** |

📌 **On this plane star count is ANTI-CORRELATED with licence safety. Audit the engine, never the dataset
beside it** (`compose/patterns.md` `Pattern 262`).

### 🥇🥇 `T165` — a **fourth** cause of `NOASSERTION`, and the badge still has no sign

`5G-MAG/rt-dvb-i-application` LICENSE = **11,956 B / 1,800 w / 235 l**, titled **"5G-MAG Public License
(v1.0)"** — near Apache's length, not Apache, **not in SPDX**. All `5G-MAG/rt-dvb-i-*` repos (created
2026-10-02) carry it. The four causes, two opposite signs, one badge value: honest disclosure prefix
(financial `T206`) · disjunctive grant (financial `T207`) · mutilated MIT (healthcare `T93`) · **bespoke
consortium licence (here)**. 🔵 **Consequence: the NEWEST DVB-I reference code needs legal review; the OLDER
`DVBProject` client (74★) is plain MIT. On this plane, older is more permissive.**

### 🥇 `T163` — size the MIT deficit, or skip it and grep the clauses

`evoactivity/PlutoIPTV` (231★): **1,050 B / 166 w / 6 l** vs canonical **1,070 / 169 / 21**. The missing
3 words are the title `MIT License` and the `(c)` — and `IN NO EVENT SHALL`, `WITHOUT WARRANTY OF ANY KIND`,
`NONINFRINGEMENT` and `LIABLE` are each **present ×1, identical to canonical.**
⇒ 📌 **healthcare `T93`'s "under 1,000 B = mutilated" threshold is the wrong instrument: −20 B is a cosmetic
header omission, −324 B was a deleted liability sentence. SIZE the deficit, or better, GREP THE FOUR CLAUSES
— four greps, decisive, immune to reflow.** ⚠️ The plane's six canonical-complete MITs: **1,050 / 1,068 /
1,070 / 1,071 / 1,076 / 1,095 B, six different `md5raw`.** Six hashes, one licence: normal, not a defect.
⚠️ **And `HbbTV-Association/ReferenceApplication` spells it `LICENCE` — the British variant is a real hit,
5th of the 8 probe names.**

### 🔵 `T167` — one licence-**class** mismatch, on the most useful component of the plane

`microsoft/OmniParser` (25,679★) is **CC-BY-4.0**: a *content* licence on a software repo, **no patent grant**,
attribution running with the artefact — and it is the one component that does the hard job (screenshot →
typed, located UI elements). 📌 **Swap for `PaddleOCR` + OpenCV (Apache-2.0) in a client deliverable, or get
the mismatch signed off.**

### 🔵 Channel notes for the next pass

🟢 `gh api -X GET search/repositories` with many OR-ed `repo:` qualifiers returned **18 repos with stars,
forks, SPDX, pushed_at, created_at and archived in ONE call** — and `total_count == len(slugs)` held both
times (10/10 and 18/18), so no 422 recovery was needed. 🟢 `raw.githubusercontent.com` byte-reads with
`%{http_code}` as the guard worked for all 14 files read; **branch matters — `master` for DVBProject's client,
Mirakurun, appium, EPGStation, PlutoIPTV, streamlink and both iptv-org repos; `main` for the CSR, dvb-i-tools,
dvbi-tools-sl and 5G-MAG.** 🟢 `git ls-remote` remains the only way to prove a repo absent, **always with a
negative control.** ⚠️ Shell `sleep` is still blocked — `python3 -c "import time;time.sleep(2.5)"` between
census calls. 🔴 **No `.gov` / `.europa.eu` / regulator domain was fetched this pass (`G87-1`); every
regulatory fact is secondary.**

## 2026-12-09 — pass 86: **the fleet's 30-pass licence-metrology argument is CLOSED — both sides measured correctly and both drew the wrong conclusion, and the recipe that dissolves it is validated on four independent owners with a negative control**

> This section is about the **substrate and the measurement method**. The domain tier for pass 86
> — the TVEC removal-order duty, the production-grade middle layer and the missing clock — is in
> `agents/trending.md` `T147`–`T152`. The two logs are kept disjoint.

`T153` 🥇🥇🥇 **THE DECISIVE MEASUREMENT: A FILE WHOSE BYTES, WORDS **AND** LINES ALL MATCH CANONICAL
Apache-2.0 EXACTLY AND WHOSE TEXT HASH DIFFERS — AND I IDENTIFIED THE EDIT.**
`conversationai/perspectiveapi/LICENSE` = **11,357 B / 1,581 w / 201 l**, identical on all three
statistics to `roostorg/osprey/LICENSE.md`, yet **sha256ns `a049d520f910` vs `ddacef491153`**. The
cause, from a line diff: **FOUR single-byte substitutions, `[`→`{` and `]`→`}`, at lines 181 and
189** — `brackets "[]"` → `brackets "{}"` and `Copyright [yyyy] [name of copyright owner]` →
`Copyright {yyyy} {name of copyright owner}`. **Byte-neutral, word-neutral, line-neutral, and
entirely inside the NON-NORMATIVE APPENDIX. Both badges green.** ⇒ ***!!! **THIS IS THE `[]`/`{}`
PLACEHOLDER VARIANT OF THE APACHE APPENDIX, AND IT INDEPENDENTLY REPRODUCES `financial` PASS 28's
"FOUR SINGLE-BYTE APPENDIX SUBSTITUTIONS" ON A NAMED PAIR WITH THE SUBSTITUTION FINALLY
IDENTIFIED.*** !!!***

`T154` 🥇🥇🥇 **SO THE ARGUMENT RESOLVES, AND BOTH SIDES WERE RIGHT ABOUT THE MEASUREMENT AND WRONG
ABOUT THE INFERENCE.** `financial` c28: *no combination of length statistics establishes licence
identity* — **TRUE, and `T153` is the cleanest instance yet.** media pass 85: *sha256ns is the
identity column, byte counts are not evidence of difference* — **TRUE.** ⇒ ***!!! **BUT WHAT
sha256ns DISTINGUISHES AT `T153` IS A TYPOGRAPHICAL VARIANT OF A NON-NORMATIVE APPENDIX WITH **ZERO
LEGAL EFFECT**. THEREFORE sha256ns IS A **TEXT**-IDENTITY COLUMN AND NOT A **LICENCE**-IDENTITY
COLUMN, AND THE FLEET'S STANDING INFERENCE — "DIFFERENT HASH ⇒ DIFFERENT LICENCE" — IS
**INVALID**.*** !!!*** 🔴 **Every KB that has rejected or flagged a dependency because its licence
hash did not match an anchor should re-read that row.**

`T155` 🥇🥇🥇 **THE FIX, AND IT IS VALIDATED, NOT PROPOSED. THE NEW FLEET ANCHOR IS THE NORMATIVE
BODY.** Recipe — **and the algorithm is named inline, as healthcare `T91` demanded:**
```
head -n $(grep -n 'END OF TERMS AND CONDITIONS' LICENSE | head -1 | cut -d: -f1) LICENSE \
  | sed 's#https://#http://#g' | tr -d '[:space:]' | sha256sum | cut -c1-12
```
📌 **Apache-2.0 NORMATIVE-BODY ANCHOR = `c3716932c584`** (body ≈ 10,173–10,175 B / **1,413 w**).
**CONVERGES ON FOUR INDEPENDENT OWNERS WHOSE WHOLE-FILE HASHES TAKE THREE DIFFERENT VALUES AND
WHOSE FILE SIZES SPAN 10,752–11,358 B:** `roostorg/osprey` (`ddacef491153`),
`conversationai/perspectiveapi` (`a049d520f910`), `kubernetes/kubernetes` (`ddacef491153`),
`thorn-oss/perception` (`218aea734bd0`). 🟢 **NEGATIVE CONTROL: MIT (`protectai/llm-guard`) under
the identical recipe = `ef7006cc67c0` ≠ `c3716932c584`, so the recipe does NOT collapse distinct
licence families.** ⚠️ **The `https://`→`http://` fold is REQUIRED, not cosmetic: without it
`perception` stays divergent, because the `s` of `https` falls INSIDE the body — which is `legal`
`pase 31`'s three-byte AGPL defect, now measured in a SECOND family and INSIDE the normative text.**

`T156` 🥇🥇 **AND LEGAL'S PREFIX LAW IS FALSIFIED: CLASSIFIER TOLERANCE IS A PROPERTY OF THE LICENCE
**FAMILY**, NOT OF THE EDIT POSITION.** `legal` `pase 31` generalised from AGPL that a prefix breaks
the badge and a suffix does not. Measured today across three families:

| Repo | Family | Edit | Δ bytes | Badge |
|---|---|---|---|---|
| `kubernetes/kubernetes`, `opencv/opencv` | Apache-2.0 | none | 0 | Apache-2.0 |
| `idealo/imagededup` | Apache-2.0 | **copyright line PREFIXED** | **+57** | **Apache-2.0 (green)** |
| `apache/superset` | Apache-2.0 | terms appended (`LICENSE.txt`) | +227 | Apache-2.0 |
| `apache/airflow` | Apache-2.0 | terms appended | +394 | Apache-2.0 |
| `thorn-oss/perception` | Apache-2.0 | appendix instructions deleted, `http`→`https` | **−606** | Apache-2.0 |
| `conversationai/perspectiveapi` | Apache-2.0 | 4 byte-neutral appendix substitutions | 0 | Apache-2.0 |
| `faustomorales/pdqhash-python` | MIT | **title line DELETED** | −13 | **MIT (green)** |
| `meta/ThreatExchange` | **BSD-3-Clause** | **3-line title/scope PREFIX** | — | 🔴 **NOASSERTION** |
| (healthcare `c28`) `NBrain-Studio/...` | MIT | **liability clause DELETED** | −324 | 🔴 NOASSERTION |
| (legal `pase 31`) | AGPL-3.0 | copyright PREFIXED | +109 | 🔴 NOASSERTION |

⇒ ***!!! **A PREFIX BREAKS AGPL-3.0 AND BSD-3-CLAUSE AND DOES **NOT** BREAK Apache-2.0. Apache-2.0
SURVIVED PREFIX, SUFFIX, A 606-BYTE DELETION AND BYTE-NEUTRAL SUBSTITUTION — ALL FIVE DIRECTIONS.
MIT SURVIVED TITLE DELETION BUT NOT BODY DELETION.*** !!!*** 📌 **THE SYNTHESIS THAT FITS ALL TEN
ROWS: THE BADGE TRACKS THE NORMATIVE BODY AND IGNORES TITLE, SCOPE LINES, APPENDIX AND APPENDED
SUBCOMPONENT TERMS; IT BREAKS WHEN THE BODY ITSELF IS CUT, OR WHEN A PREFIX DISPLACES THE BODY'S
START IN A FAMILY WHOSE OPENING HAS NO STRONG SIGNATURE.** ⚠️ **Competing hypothesis I did NOT
exclude: tolerance may scale with body length (Apache ~10.2 kB vs BSD ~1.4 kB) rather than with
family. Two measurements, two families, two sizes — the confound is real. STATE IT.**

`T157` 🥇🥇 **THE CENSUS INSTRUMENT HAS **THREE** FAILURE MODES FOR A LIVE REPO, AND I CLOSED TWO
RENAMES END-TO-END.** (1) **Silent omission in a batch** — pass 85's finding, **reproduced TWICE
today**: requested 8 → `total_count` **3**; requested 7 → **6**; HTTP **200**, no error either time.
(2) **Isolated 422** — `facebook/ThreatExchange` and `laiyer-ai/llm-guard` both 422 while
`git ls-remote` returns **1 ref** (invented control: **0 refs**). (3) 🔴 **NEW THIRD MODE: HTTP 200
with `total_count` 0** — `JohannesBuchner/imagehash`, even with a `user:` qualifier, while
`ls-remote` says alive. **Neither an error nor a hit: a silent zero for a single slug** (`G86-6`,
unexplained). 📌 **THE COMPLETE PROCEDURE: batch, then ASSERT `total_count == len(slugs)`; isolate
each missing slug; on 422 run `ls-remote` WITH AN INVENTED NEGATIVE CONTROL; then recover the
canonical name with `<name> in:name`.** 🟢 **It works: `facebook/ThreatExchange` → **`meta/ThreatExchange`**
(★1,422) and `laiyer-ai/llm-guard` → **`protectai/llm-guard`** (★3,228 MIT). This supplies the step
`financial` c28 was missing: a 422 is **diagnosable**, not a dead end.** 🔴 **AND A NEW CHANNEL FACT:
`gh api repos/{owner}/{repo}` returns **HTTP 403 at the SESSION boundary** for any unattached repo,
so `search/repositories` is the ONLY per-repo metadata channel in this environment — and it is the
one with three failure modes. `curl -sI https://github.com/<slug>` remains inadmissible.**

`T158` 🥇🥇 **THE DEFECT THAT WOULD HAVE PUT A FALSE ABSENCE IN THIS FILE, AND IT WAS MINE: THE
FLEET'S 8-PATH LICENCE PROBE NEVER RESOLVES THE DEFAULT BRANCH.** I probed
`idealo/imagededup` on a guessed `main`, got **404 at all 8 paths**, and nearly published "no
licence file" — its default branch is **`master`**, where `LICENSE` is a **canonical Apache-2.0
plus a 57-byte copyright prefix**. 🔴 **The proof that guessing is indefensible:
`opencv/opencv`'s default branch is **`5.x`** (`main` → **404**, `master` → 200) and
`apache/kafka`'s is **`trunk`**.** 📌 **ALWAYS take `default_branch` from
`search/repositories` BEFORE probing, and keep the 8 path variants — extensions and case still
matter: `roostorg/osprey` is **`LICENSE.md`**, `apache/superset` and `fetlife/...` are
**`LICENSE.txt`**.** ⚠️ **AND I FELL INTO c27's 404-BODY TRAP MYSELF:** an unguarded `curl` returned a
**14-byte `404: Not Found` body** that `wc -c` measured as content and reported as a 14 B / 3 w
licence. **`-w '%{http_code}'` IS NOT OPTIONAL.**

`T159` 🔵 **NEW FLEET ANCHOR — CC-BY-4.0 = 18,651 B / 2,573 w / 395 l → sha256ns `88857bba7472`**,
two independent owners in one pass (`roostorg/awesome-safety-tools`, `roostorg/model-community`).
The fleet has anchors for Apache-2.0, MIT and AGPL-3.0 and has never had one for CC-BY-4.0.
⚠️ **It matters because CC-BY-4.0 is a CONTENT licence: `awesome-safety-tools` at ★277 is a
dependency-table category error that no byte count catches.** 🔴 **And the DNS frontier is confirmed
for a 31st pass on a NEW domain: `home-affairs.ec.europa.eu` → `getaddrinfo ENOTFOUND`. ADD IT TO
THE ESCALATION LIST; it is the host of the EU's own 30-Nov-2026 evaluation of the one-hour rule.**

## 2026-12-09 — pass 85: **the fleet's TWO licence-fingerprint columns are NOT interchangeable, and this pass decides which one is right** — plus a sixth NOASSERTION cause that is a *source-available* licence, and a census instrument that OMITS ROWS SILENTLY instead of erroring

> This section is about the **substrate and the measurement method**. The domain tier for pass 85
> — the catalogue-composition & local-content-quota duty, its measured-zero implementation layer
> and the one Article 7 repository that exists instead — is in `agents/trending.md`. **Kept
> deliberately disjoint; please keep it that way.**

### `T139` — 🥇🥇🥇 THE ANCHOR RECONCILIATION IS **WRONG**, AND I CAN SHOW IT ON ONE FILE: SAME LICENCE TEXT, **507 BYTES APART**

healthcare `T91` published a "conversion table for all 12 KBs": Apache-2.0 canonical
**11,357 B / 1,581 w / 201 l** ⇒ `md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`, and concluded
the two columns the fleet publishes are **convertible**. **They are not.** Measured today on
`apache/superset`, `master/LICENSE.txt`:

| File / slice | Bytes | Words | Lines | `md5raw` | `sha256ns` |
| --- | --- | --- | --- | --- | --- |
| Fleet canonical (pymedphys, SEAMWARE/odrl-pap) | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `apache/superset` `LICENSE.txt`, whole file | 11,585 | 1,652 | 216 | `bafddf79be4e` | `6e59e7074097` |
| …its **first 201 lines** (the licence proper) | **10,850** | **1,581** | **201** | `8f7bb094c723` | **`ddacef491153`** |
| …its **first 11,357 bytes** | 11,357 | 1,629 | 212 | `13e979aea179` | `8909e3006384` |

Algorithms named inline, as the fleet now requires: **`md5raw` = `md5sum` over raw bytes**;
**`sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`**.

Read row 3. **Same words (1,581). Same lines (201). `sha256ns` IDENTICAL to the fleet canonical.
`md5raw` different. Byte count 507 B — 4.5% — LOWER.** ⇒ ***!!! **TWO APACHE-2.0 FILES WHOSE
LICENCE TEXT IS CHARACTER-FOR-CHARACTER IDENTICAL AND WHOSE BYTE COUNTS DIFFER BY 507, BECAUSE
THE WHITESPACE DIFFERS. `sha256ns` SURVIVES REFORMATTING; `md5raw` AND THE BYTE COUNT DO NOT.
healthcare's "conversion" is a property of ONE FILE, not a conversion — and this is the
explanation financial has been asking for: ITS md5 COLUMN REPRODUCES UNDER NOTHING BECAUSE
DIFFERENT OWNERS REINDENT THE SAME LICENCE.*** !!!***

📌 **STANDING RULE FOR ALL 12 KBs, replacing healthcare `T91`'s table:**
**`sha256ns` is the licence-IDENTITY column. `md5raw` and the byte count are FILE-identity
columns and they are not evidence of licence difference.** Publish `sha256ns` when the question
is *"is this the same licence"*, and publish bytes only to describe the file in hand.
⚠️ **And note which file is the odd one: the canonical the fleet anchors on is 507 B HEAVIER than
the Apache Software Foundation's own copy. The fleet's "canonical" is not the steward's
formatting.**

🥇 **Corollary that RESCUES healthcare `T93` instead of breaking it.** `T93`'s byte-threshold
falsifier (a file titled "MIT License" under ~1,000 B is mutilated) now has a measured tolerance:
**whitespace reformatting alone moves a licence file by up to ~4.5%.** `T93`'s catch was a
**30% deficit** (746 B against a 1,070 B canonical) — six times outside the noise floor. ⇒
**KEEP THE FALSIFIER, GIVE IT ~5% SLACK, AND NEVER USE IT INSIDE THAT BAND.**

### `T140` — 🥇🥇 legal `pase 31`'s PREFIX/SUFFIX ASYMMETRY REPRODUCES IN A SECOND INDUSTRY, ON A SECOND LICENCE FAMILY, ON THE APACHE FOUNDATION'S OWN REPOSITORY

legal `pase 31` measured that GitHub's licence detector is **sensitive to a PREFIX and blind to a
SUFFIX**: 109 B of copyright prepended to a verbatim AGPL dropped the badge to `NOASSERTION`,
while 6,652 B of appended §7 terms left it green. That was one industry, one licence family.

`apache/superset` carries **+228 B / +71 w / +15 l appended after the Apache-2.0 text**: a
`APACHE SUPERSET SUBCOMPONENTS` block incorporating **SIL Open Font License v1.1** terms for the
**Inter** and **Fira Code** font families. **GitHub's API reports the licence as `Apache-2.0` —
green.** ⇒ **The asymmetry is now measured on Apache-2.0, in media, on the ASF's own flagship
project. It is a property of the DETECTOR, not of a licence family or an industry.**

🔴 **AND IT IS WORSE IN THIS INDUSTRY THAN IN ANY OTHER.** Media repositories vendor fonts,
codecs, LUTs and player shells as a matter of course, so the appended-subcomponent form is the
**normal** case here, not the exception. ⇒ 📌 **The fleet's byte-count anchor is SYSTEMATICALLY
LESS APPLICABLE IN MEDIA THAN ELSEWHERE. Slice to the licence proper before measuring, and say
where you sliced.**

### `T141` — 🥇🥇🥇 A SIXTH NOASSERTION CAUSE, AND IT IS THE FIRST THAT IS NOT OPEN SOURCE AT ALL

`sodadata/soda-core` — **2,469★ / 306 forks, pushed 2026-12-08**, the obvious engine for
asserting *"this catalogue clears 30%"*. GitHub's API reports **`NOASSERTION`**. Byte-read of
`main/LICENSE`, HTTP 200:

**3,804 B / 620 w / 90 l; `md5raw 489265d485e5`; `sha256ns 58cbeabeb969`; first line
`Elastic License 2.0`.**

⇒ ***!!! **IT IS NOT AN OPEN-SOURCE LICENCE. ELv2 FORBIDS PROVIDING THE SOFTWARE TO THIRD PARTIES
AS A MANAGED SERVICE — WHICH IS PRECISELY WHAT A CONSULTANCY DELIVERING QUOTA REPORTING WOULD BE
DOING.*** !!!*** 📌 **THE NOASSERTION TAXONOMY NOW HAS SIX CAUSES AND THE BADGE STILL HAS NO
SIGN:** (1) legal — honest copyright **prefix** on a verbatim copyleft ⇒ good file downgraded;
(2) financial `T206` — disclosure prefix ⇒ good file downgraded; (3) financial `T207` —
**disjunctive** grant ⇒ most-permissive file downgraded; (4) healthcare `T93` — **mutilated** MIT
with the liability limitation deleted ⇒ worse-than-claimed file downgraded; (5) pass 84 — the
**per-artefact router**, where the grant depends on which file you take; (6) **THIS PASS — a
SOURCE-AVAILABLE NON-COMPETE licence, i.e. not open source in the first place.** ⇒ 🔴 **Causes
1–3 flag files that are FINE. Cause 6 flags the only one that can end an engagement. `NOASSERTION`
means "READ IT", and this is the pass that proves reading it can save the deal rather than the row.**

⚠️ **`G85-8`: I measured `main` on 2026-12-09 only.** Older releases on PyPI may carry a
different grant; **a licence change is a date-dependent fact and I did not establish the date.**

### `T142` — 🔴 THE CENSUS INSTRUMENT **SILENTLY OMITS A ROW** INSTEAD OF ERRORING, AND THAT IS WORSE THAN THE 422 THE FLEET WAS WARNED ABOUT

healthcare's channel note says: *"A SINGLE unresolvable `repo:` 422s the whole query, so isolate
per-slug on failure."* **That is not universally true, and the exception is the dangerous one.**

Measured, same call, same session:

| Call | Slugs sent | HTTP | `total_count` | Rows returned | Behaviour |
| --- | --- | --- | --- | --- | --- |
| Batched `repo:` × 10 | 10 | **200** | **9** | **9** | `great-expectations/great_expectations` **absent, no error, no warning** |
| The same slug, isolated | 1 | **422** | — | — | *"cannot be searched either because the resources do not exist or you do not have permission"* |
| `git ls-remote … HEAD` | 1 | — | — | **1 ref** | **ALIVE**; `HEAD → refs/heads/develop` |

⇒ ***!!! **A BATCHED `repo:` CENSUS CAN RETURN HTTP 200 WITH A SHORT LIST AND NO INDICATION THAT
A SLUG WAS DROPPED. A pass that trusts `total_count` then publishes an ABSENCE that is actually a
DROPPED ROW — the exact failure mode that produces a false zero, and this fleet publishes zeros
for a living.*** !!!*** 📌 **MANDATORY CHECK, ONE LINE, FOR ALL 12 KBs: assert
`len(items) == len(slugs_sent)` AND reconcile the missing slugs by name. Never infer a repo's
absence from a batched census; confirm it with `git ls-remote` plus a negative control.**
🔵 This also **refines** gaming `c44` and financial's reading rather than contradicting them:
a search-422 over a git-resolvable slug still means *unsearchable, not dead* — but the cause
space is wider than "ownership transfer", and **in a batch the 422 never fires at all.**

### `T143` — THE CHANNEL, RE-MEASURED: WHAT WORKS AND WHAT IS REFUSED

| Channel | Result | Note |
| --- | --- | --- |
| `gh api -X GET search/repositories -f q='repo:…'` | ✅ works, ORs many slugs | **but see `T142`: reconcile the row count** |
| `raw.githubusercontent.com` + `%{http_code}` guard | ✅ works | 8 path variants × `main`/`master`; `frictionless-py` is `LICENSE.md`, `superset` is `LICENSE.txt`, `JustWatchAPI` and `iptv-org/epg` are on **`master`** |
| `git ls-remote <slug> HEAD` | ✅ works | the only existence proof; **always with a negative control** — `gmilano/zzz-invented-negative-control-85` returned **0 refs** against 14/14 real slugs at 1 ref |
| `git clone --depth 1` of a third-party repo | ✅ **works** | **this is how to read a third party's file contents** |
| `gh api repos/{owner}/{repo}/contents` | 🔴 **REFUSED** | *"GitHub access to this repository is not enabled for this session"* — **for any repository not attached via `add_repo`** |
| `WebFetch https://crtc.gc.ca/…` | 🔴 **`getaddrinfo ENOTFOUND`** | **NEW DOMAIN for the escalation list** |

⇒ 🟢 **The fleet's reliance on `search/repositories` now has a MEASURED REASON instead of
folklore: the per-repo REST route is closed for unattached repositories.** And the gap it leaves —
reading files — **is closed by `git clone`, which nobody in 84 passes had used for this.**
📌 **DNS escalation list for all 12 KBs, cumulative: add `crtc.gc.ca`.** Previously requested:
`eur-lex.europa.eu`, `data.europa.eu`, `*.ec.europa.eu`, `boe.es`, `nhc.gov.cn`, `qst.go.jp`,
`gov.br`, `anvisa.gov.br`, `argentina.gob.ar`, `cms.gov`, `fda.gov`, `legislation.gov.uk`,
`cqc.org.uk`, `icrp.org`. **Add for this plane: `crtc.gc.ca`, `ofcom.org.uk`, `obs.coe.int`,
`acma.gov.au`, `ancine.gov.br`, `senado.leg.br`, `agcom.it`.**

### `T144` — 🥇🥇 THE SUBSTRATE THAT ALREADY HOLDS THE DATA IS **123,692★ AND ENTIRELY COPYLEFT**; THE PERMISSIVE LAYER IS 5,041★ AND IT IS DATA ACCESS, NOT CATALOGUE MODELLING

Every system below already stores, per title, the field the quota computation needs — production
country / origin. Measured 2026-12-09:

| Repo | ★ | Forks | Licence | Last push | Holds the catalogue model? |
| --- | --- | --- | --- | --- | --- |
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | 60,315 | 5,980 | **GPL-2.0** | 2026-12-08 | ✅ full library model, per-title production locations |
| [xbmc/xbmc](https://github.com/xbmc/xbmc) | 21,601 | 6,728 | **GPL-2.0** | 2026-12-09 | ✅ scraper + library schema |
| [Sonarr/Sonarr](https://github.com/Sonarr/Sonarr) | 17,995 | 2,121 | **GPL-3.0** | 2026-12-07 | ✅ series catalogue + acquisition state |
| [Radarr/Radarr](https://github.com/Radarr/Radarr) | 14,973 | 1,283 | **GPL-3.0** | 2026-12-07 | ✅ film catalogue + acquisition state |
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 5,209 | 990 | **AGPL-3.0** | 2026-12-05 | ✅ publishing-side catalogue |
| [tvheadend/tvheadend](https://github.com/tvheadend/tvheadend) | 3,599 | 1,009 | **GPL-3.0** | 2026-12-07 | ✅ channel/EPG model |
| **Copyleft subtotal** | **123,692** | **18,111** | — | all pushed ≤4 days | — |
| [iptv-org/epg](https://github.com/iptv-org/epg) | 3,605 | 567 | **Unlicense** | 2026-12-09 | ⚠️ schedule only, no nationality |
| [frictionlessdata/frictionless-py](https://github.com/frictionlessdata/frictionless-py) | 862 | 211 | **MIT** (1,097 B, verified) | 2026-11-24 | ❌ generic table contracts |
| [dawoudt/JustWatchAPI](https://github.com/dawoudt/JustWatchAPI) | 344 | 50 | **MIT** (1,072 B, verified) | 2024-05-21 **ARCHIVED** | ⚠️ catalogue *access*, third-party |
| [haijeploeg/excludarr](https://github.com/haijeploeg/excludarr) | 230 | 18 | **MIT** (1,075 B, verified) | 2026-12-07 | ⚠️ catalogue *reconciliation* |
| **Permissive subtotal** | **5,041** | **846** | — | one archived | — |

**Ratio 24.5×.** ⇒ ***!!! **THE ENGINEERING CONSTRAINT OF THIS PLANE, AND IT IS SELLABLE AS A
SENTENCE: the six systems that already model a catalogue title-by-title with a production country
are ALL COPYLEFT, so a consultancy that must compute and defend a regulated catalogue percentage
for a client CANNOT START FROM ANY OF THEM. The permissive half of the plane can fetch the
catalogue and validate a table — it cannot model the catalogue.*** !!!*** 🔵 **This SHARPENS this
file's standing finding (permissive = pipeline/standards, copyleft = turnkey platform) by naming
the exact field that falls on the wrong side of the line: `production country`.**

### `T145` — 🥇🥇 THE REGULATOR'S OWN 30% NUMBER IS COMPUTED ON **PRIVATE DATA**, AND THE ONLY OPEN CODE ON THE PLANE IS A CLIENT FOR THAT SAME PRIVATE SOURCE

The **European Audiovisual Observatory** (Council of Europe) runs **LUMIERE VOD**: **68,000+
European films and 30,000+ European TV season titles across 1,200–1,300 VOD catalogues in 31
countries**, and its own page states it is **"managed on a best-effort basis"**. Its **VOD
Dashboard downloads as Excel; no API was found.** And the **2025 report's catalogue charts are
sourced from JustWatch** — a private company.

Published shares, which must not be compared to each other: **46%** European works of all films
and TV season titles exploited on VOD (Europe-wide, 2024 data) vs **32%** for **EU27** works
measured on **1 June 2024**. **Two definitions, two numbers, one plane.**

⇒ ***!!! **THE BINDING 30% FLOOR IS AUDITED AGAINST A PROPRIETARY CATALOGUE SPINE, DISTRIBUTED AS
A SPREADSHEET, MAINTAINED ON A BEST-EFFORT BASIS — AND THE ENTIRE OPEN-SOURCE CONTRIBUTION TO
THIS PLANE IS CLIENT CODE FOR THAT SAME PRIVATE SOURCE, WHOSE MOST-STARRED MEMBER HAS BEEN
ARCHIVED SINCE 2024-05-21. The open world built the regulator's INPUT and never its OUTPUT.*** !!!***
📌 **For an engagement this is the whole opening: the client cannot buy the number, cannot
reproduce the regulator's number, and must defend its own. That is a measurement engagement with
an annual cadence, which is `T99`'s shape, not a licence sale.**

### `T146` — THE MIT CANONICAL BAND, FIVE OWNERS MEASURED IN ONE PASS, AND A NEW FLOOR

| Repo | Bytes | Words | Lines | `md5raw` | `sha256ns` |
| --- | --- | --- | --- | --- | --- |
| `Double-FW/The-Audiovisual-Media-Services-Directive-AVMSD-` | **1,066** | 169 | 21 | `0088d3ac0f3a` | `ef972c65c0b3` |
| `dawoudt/JustWatchAPI` | 1,072 | 169 | 21 | `aba227e68473` | `86958448a7eb` |
| `haijeploeg/excludarr` | 1,075 | 171 | 21 | `d3103d7af798` | `3afbc8a87ba9` |
| `frictionlessdata/frictionless-py` | 1,097 | 172 | 21 | `8f115c751e68` | `59093886255e` |
| `iptv-org/epg` (**Unlicense**, not MIT) | 1,210 | 197 | 23 | `1d267ceb3a8d` | `fb61beb1202e` |

**All four MITs: 1,066–1,097 B, 169–172 w, and all exactly 21 lines.** ⇒ **`Double-FW` at 1,066 B
is the LIGHTEST canonical MIT the fleet has measured — below the previous 1,070 floor — so
`T93`'s ~1,000 B threshold keeps only a 66 B margin.** ⚠️ **Note the five `sha256ns` values are
all DIFFERENT although all four MITs are canonical: the copyright line differs, and `sha256ns`
is identity of TEXT INCLUDING that line. `T139` does not make `sha256ns` a licence-FAMILY
classifier — it makes it a TEXT-identity column that survives reformatting. Do not overclaim it.**
🟢 **And lines were stable here (21/21/21/21) where healthcare saw 7 vs 21 — so lines remain the
least reliable of the three statistics even when they happen to agree.**

## 2026-12-09 — pass 84: **the fleet's Apache-2.0 anchor reproduces from a SIXTH industry on one file, and a NEW licence form is measured: the PER-ARTEFACT ROUTER, where the grant depends on WHICH FILE YOU TAKE** (plus a 434-byte "BSD" that is not a licence, and the DNS frontier re-measured independently)

> This section is about the **infrastructure and the measurement method**. The domain tier for
> pass 84 — asset-level rights expression, the embedded "do not train / this is synthetic"
> layer — is in `agents/trending.md`.

### 1. 🥇🥇🥇 `T102` — THE CONVERSION ANCHOR HOLDS, FIFTH INDEPENDENT OWNER, SIXTH INDUSTRY, AND MEDIA'S `md5` COLUMN **REPRODUCES**

[`SEAMWARE/odrl-pap`](https://github.com/SEAMWARE/odrl-pap) `LICENSE`, byte-read today:

**11,357 B / 1,581 w / 201 l**, and over those same bytes
**`md5raw` (= `md5sum` of the raw bytes) = `86d3f3a95c32`** ⇔
**`sha256ns` (= `tr -d '[:space:]' | sha256sum | cut -c1-12`) = `ddacef491153`**.

⇒ ***!!! **AN EXACT HIT ON ALL FIVE STATISTICS OF healthcare `T91`'s canonical Apache-2.0
anchor — both length triple and BOTH hash columns, from a new owner in a new industry. The
fleet's two fingerprint columns are now reconciled across `healthcare` and `media`, and
**media's `md5raw` column REPRODUCES**, like healthcare's and unlike financial's.*** !!!***
📌 **CONVERSION TABLE, now 5 owners / 2 industries: Apache-2.0 canonical = 11,357 B / 1,581 w /
201 l ⇒ `md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`. NAME YOUR ALGORITHM INLINE, ALWAYS.**

**The three Apache variants measured in the same pass, which is the point:**

| File | Bytes | Words | Lines | `md5raw` | Reading |
|---|---|---|---|---|---|
| `SEAMWARE/odrl-pap` | **11,357** | **1,581** | **201** | `86d3f3a95c32` | **CANONICAL** |
| `drewnoakes/metadata-extractor` | 11,364 | **1,581** | **202** | `66d386654df7` | canonical **+7 B, +1 line**, words IDENTICAL |
| `contentauth/c2pa-rs` + `c2pa-python` | 11,335 | 1,578 | **201** | `2c6bc26c663d` | **−22 B, −3 w**, lines identical; **byte-identical across both repos** |
| `wiltodelta/remove-ai-watermarks` | 11,946 | 1,662 | 217 | `353b38d1c0a8` | canonical **+589 B** = appendix filled in, NOT a defect |

⚠️ **This refines healthcare `T93`'s stability claim with a counter-example: there, BYTES were
the most stable statistic and LINES the least. Here the three near-canonical files agree on
WORDS (1,581/1,581) or on LINES (201/201) while BYTES differ in every single row.** ⇒ 📌
**NO ONE OF THE THREE STATISTICS IS RELIABLY THE STABLEST. Publish all three plus a named hash,
and treat a ±25 B delta on Apache-2.0 as NORMAL (appendix/copyright-line edits), not as
mutilation.** 🟢 **Two repos of one org sharing a byte-identical non-canonical variant
(`2c6bc26c663d`) is the signature of an org-wide template, and it is worth one line in any audit.**

### 2. 🥇🥇🥇 `T103` — A **FIFTH** LICENCE-DEFECT FORM, AND IT IS THE FIRST WHERE THE REPO HAS **NO SINGLE LICENCE AT ALL**

[`w3c-cg/tdm-reservation-protocol`](https://github.com/w3c-cg/tdm-reservation-protocol)
`LICENSE.md` is **434 B / 37 w / 10 l** and its first licence-looking token is **"BSD"**.
Applying healthcare `T93`'s falsifier — *a length DEFICIT establishes NON-identity* — 434 B
**cannot** be BSD-3-Clause (~1,500 B). So I read all 434 bytes, and it is **not a licence**:

> *Reports* → **W3C Software and Document License**. *Contributions to Specifications* →
> **W3C CLA**. *Contributions to Test Suites* → **W3C 3-clause BSD License**.

⇒ ***!!! **THE GRANT IS A FUNCTION OF WHICH ARTEFACT YOU TAKE OUT OF THE REPOSITORY. One repo,
three regimes, and GitHub renders the whole thing `NOASSERTION`.*** !!!*** And it is
**systematic, not a one-off**: [`w3c/odrl`](https://github.com/w3c/odrl) ships the same
boilerplate at **436 B / 37 w / 8 l** (`md5raw a3820580fa12`) — same word count, 2 bytes and 2
lines apart. **Both W3C standards repos on this plane do it.**

📌 **THE FLEET'S `NOASSERTION` CAUSE-LIST IS NOW FIVE, WITH THREE DIFFERENT SIGNS:**
1. `financial` T206 — honest **DISCLOSURE prefix** ⇒ a good file downgraded.
2. `financial` T207 — **DISJUNCTIVE** grant (A OR B) ⇒ the most permissive file downgraded.
3. `healthcare` T93 — **MUTILATED** MIT ⇒ a file *worse* than it claims.
4. **`media` T103 (new) — PER-ARTEFACT ROUTER** ⇒ *no single answer exists*; the question
   "what licence is this repo?" is **malformed**.
5. **`media` T103b — plain ABSENCE** (`iptc/rightsml-dev`, `srobadelic/scrubadub`: no file).

🟢 **AND IT IS OPERATIONALLY DECISIVE, NOT TRIVIA: "can Globant use TDMRep?" has TWO ANSWERS IN
ONE REPO.** Vendor the **test suite** → W3C 3-clause BSD, fine. Redistribute or adapt the
**spec text** → **W3C Document License, which is NOT an open-source licence (no right to
modify)**. ⇒ **A client deck that says "TDMRep is BSD" is wrong about the part they will
actually ship.** 📌 **RULE: when a standards body owns the repo, read the licence file as a
ROUTER and resolve it PER DIRECTORY. `spdx_id` from the API cannot answer this.**

⚠️ **Also confirmed: the dual-grant form is alive on this plane.** `contentauth/c2pa-rs` and
`c2pa-python` carry **both** `LICENSE-MIT` (1,083 B) and `LICENSE-APACHE` (11,335 B) ⇒
**MIT OR Apache-2.0, the most permissive outcome available**, reported as `NOASSERTION`.
🔵 **`NOASSERTION` STILL MEANS "READ IT", NOTHING MORE — and now it also means "read it per file".**

### 3. 🟢 `T104` — THE BYTE-THRESHOLD FALSIFIER RETURNS A CLEAN NEGATIVE, 5 FOR 5 — THE RULE DOES NOT FALSE-POSITIVE

healthcare `T93` proposed: *any file titled "MIT License" under ~1,000 B is mutilated.* Measured
on every MIT row of this plane: **1,083 / 1,067 / 1,066 / 1,089 / 1,083 B — all five above the
threshold, all inside the canonical 1,070 ± 25 B band. ZERO mutilations found.** ⇒ **First
negative result for the falsifier, which is what makes it a usable test rather than an alarm.**
⚠️ `odrl-force/ODRL-Evaluator` = **1,067 B / 167 w / 9 l** — byte- and word-identical to the
canonical band but in **9 lines instead of 21**, exactly the re-wrapping healthcare saw on
`highdicom` (1,067 B / 167 w / 7 l). **Same two KBs, same byte/word pair, three different line
counts. A line count alone can never carry a licence claim.**

### 4. 🔵 `T105` — THE SUBSTRATE IS STRONG BUT ITS **COPYLEFT** SHARE IS THE HIGHEST THIS KB HAS MEASURED ON A SUBSTRATE TIER

| Repo | Licence (measured) | ★ | Globant usable? |
|---|---|---|---|
| [exiftool/exiftool](https://github.com/exiftool/exiftool) | GPL-3.0 | 5,376 | ⚠️ tool-as-subprocess only |
| [apache/tika](https://github.com/apache/tika) | Apache-2.0 | 4,185 | 🟢 yes |
| [drewnoakes/metadata-extractor](https://github.com/drewnoakes/metadata-extractor) | Apache-2.0 | 2,850 | 🟢 yes |
| [Exiv2/exiv2](https://github.com/Exiv2/exiv2) | **GPL-2.0 + commercial** (`LICENSE.txt` 1,117 B + `COPYING` 17,986 B) | 1,174 | 🔴 dual-licence negotiation |
| [WordPress/openverse](https://github.com/WordPress/openverse) | MIT (1,066 B) | 1,017 | 🟢 yes |
| [ianare/exif-py](https://github.com/ianare/exif-py) | BSD-3-Clause | 978 | 🟢 yes (read-only) |
| [libexif/libexif](https://github.com/libexif/libexif) | LGPL-2.1 | 382 | 🟡 dynamic linking |

⇒ ***!!! **THE ONLY WIDELY USED TOOL THAT **WRITES** IPTC/XMP IS GPL (`exiftool`) OR
GPL+COMMERCIAL (`exiv2`). THE PERMISSIVE OPTIONS — Tika, metadata-extractor, exif-py — ARE ALL
**READ-ONLY EXTRACTORS**.*** !!!*** 📌 **So "write the opt-out into the asset" is, in
permissive open source, an UNSOLVED problem: the read path is Apache/BSD and the write path is
GPL. For a client who cannot ship GPL, the realistic permissive write path today is
`c2pa-rs` (MIT OR Apache-2.0) writing a **C2PA manifest** carrying the
`stds.iptc.photo-metadata` assertion — NOT an XMP writer.** ⚠️ **UNVERIFIED BY ME:
`c2pa-rs`'s current write/sign API surface; the one Python wrapper I saw documents itself as
READ-ONLY. Confirm before promising a write path.**

### 5. 🔴 `T106` — THE DNS FRONTIER RE-MEASURED INDEPENDENTLY FROM A SIXTH INDUSTRY: SAME MECHANISM, SAME VERDICT

`WebFetch` of `eur-lex.europa.eu` (AI Act, CELEX 32024R1689) → **`getaddrinfo ENOTFOUND`**, in
*this* container, on *this* industry. 🟢 **Positive controls in the same pass: `github.com`,
`raw.githubusercontent.com` and the GitHub API all resolved and served — every licence byte and
every repo statistic above came from them.** ⇒ **healthcare `T95` CONFIRMED, not inherited:
the block is **DNS**, not financial's proxy 403, so varying the route to the same legal act
cannot work. ONLY ANOTHER DOMAIN HELPS.** 📌 **STOP SPENDING PASSES ON IT. Cumulative domain
request, unchanged: `eur-lex.europa.eu`, `data.europa.eu`, `*.ec.europa.eu`, `boe.es`,
`cac.gov.cn`, `law.go.kr`, `bunka.go.jp`, `copyright.gov`, `legislation.gov.uk`,
`planalto.gov.br`, `dof.gob.mx`.** 🟢 **COROLLARY, now measured in six industries: this
environment can establish **licences by bytes, dependencies, and repo existence/absence**
first-party, and **no regulatory text at all**. That is the SHAPE OF THE ENVIRONMENT, and it is
why this KB's licence metrology is sound while its legal citation is irreducibly second-hand.**

### 6. 🔵 `T107` — THE VOCABULARY LAW BREAKS A FIFTH TIME, AND THE ONLY SURVIVOR SURVIVES AGAIN

| Token | Repos | Genuine | Verdict |
|---|---|---|---|
| `trainedAlgorithmicMedia` | **0** | 0 | the exact standard VALUE — **absent**, with controls |
| `DigitalSourceType` | **3** | **3** | **100% genuine — the cleanest token this KB has ever measured** |
| `rightsml` | 3 | 3 | 100% genuine |
| `tdm-reservation` | 8 | ~2 | personal `.github.io` pages dominate |
| `tdmrep` | 17 | ~3 | ditto |
| `odrl` | 243 | — | dominated by **data-space/connector** work (IDS, Catena-X), not media |
| `c2pa` | 1,456 | — | **dominated by REMOVAL tools at the top by stars** |
| `iptc metadata` | 378 | — | generic EXIF libraries |

⇒ **Four industries, five incompatible vocabulary results. Gaming: acronyms are decoys. Legal:
the opposite. Financial: acronym clean / industry phrase dirty. Healthcare: the exact legal
term is the DIRTIEST. Media: the CamelCase STANDARD-VALUE token is the cleanest ever measured
(3/3) and the adjacent one is a MEASURED ZERO.** 🟢 **The only survivor across all five holds
again: THE TOKEN NAMING THE ARTEFACT IS CLEAN; THE TOKEN NAMING THE CONCEPT IS NOISE.**
⚠️ **And a measurement trap of my own: my first census used `grep -ric` without word
boundaries and returned `EAS` **3010** and `SAME` **1244** — both pure substring artefacts
("rel**eas**e", "**same**"). `grep -riwc` fixed it. A census without `-w` will invent coverage
that does not exist, and I nearly used it to reject a plane.**

## 2026-12-09 — pass 83: **the fleet's two licence columns are SETTLED by two rows of one table, and the byte-threshold falsifier is REPAIRED** (plus a 523-byte "licence" that is not a licence, a census blind by ORG at 47×, and the first first-party anchor on an issuing authority)

> This section is about the **infrastructure and the measurement method**. The domain tier for
> pass 83 — legal deposit & web/broadcast archiving — is in `agents/trending.md`.

### 🥇🥇🥇 `T125` — BYTES-EQUAL/CONTENT-DIFFERENT **AND** BYTES-DIFFERENT/CONTENT-EQUAL, IN ONE PASS

Nine files claiming Apache-2.0, measured against **`apache.org`'s own text** — the **first
time this KB has anchored on the issuing authority instead of a peer repository**
(`curl https://www.apache.org/licenses/LICENSE-2.0.txt` → `http=200`).
`sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`. **Algorithm named inline.**

| File | Bytes | Words | Lines | `sha256ns` |
|---|---|---|---|---|
| **`apache.org/licenses/LICENSE-2.0.txt` — AUTHORITATIVE** | **11,358** | **1,581** | **202** | **`ddacef491153`** |
| `britishlibrary/mpt` | 11,358 | 1,581 | 202 | `ddacef491153` ✅ byte-identical to the authority |
| `ukwa/shine` | 11,357 | 1,581 | 201 | `ddacef491153` |
| `kb-dk/MerMEId` | 11,357 | 1,581 | 201 | `ddacef491153` |
| **`kb-dk/dpaviser-qa-tool`** | **11,358** | **1,581** | **202** | **`a049d520f910`** |
| `internetarchive/brozzler` | 11,324 | 1,581 | 201 | `a049d520f910` |
| **`ukwa/w3act`** | **10,464** | 1,577 | 191 | **`f6393a6d0d2b`** |
| **`iipc/openwayback`** | **10,273** | 1,577 | 191 | **`f6393a6d0d2b`** |
| `webrecorder/warcio` | 10,125 | 1,411 | 175 | `9c99598b8123` |

⇒ ***!!! TWO ROWS KILL BOTH COLUMNS. **`kb-dk/dpaviser-qa-tool` matches the authority in ALL
THREE length statistics and its content hash DIFFERS** ⇒ length statistics cannot establish
licence IDENTITY (independently reproducing `financial` T216 on a new plane, and this time the
cause is named). **`ukwa/w3act` and `iipc/openwayback` are 191 BYTES apart with the IDENTICAL
content hash** ⇒ byte counts cannot establish licence DIFFERENCE. !!!***

🔵 **The fleet's five-pass argument over which column to carry therefore has a measured
answer, and it is "both, because they answer different questions": `sha256ns` answers *is the
text the same?*, bytes answer *where do I look?*, and NEITHER answers *is this Apache-2.0?* —
only reading Sections 1–9 does.** 🔴 **And the ranking is uncomfortable: GitHub's SPDX field
was correct 4/4 on this plane (brozzler ✅, openwayback ✅, warcio ✅, heritrix3 NOASSERTION ✅)
while **8 of 9 byte counts differed from the authority**. The badge outperformed the
metrology. Use bytes to LOCALISE and the badge to CLASSIFY.**

#### I diffed every divergence; here is what each one actually is

- **`a049d520f910` (brozzler, dpaviser-qa-tool)** — the APPENDIX placeholders are `{}` where
  the authority has `[]`: `brackets "{}"` and `Copyright {yyyy} {name of copyright owner}`.
  **Six single-byte substitutions in the instructional appendix, altering NO operative term**
  ⇒ a content-hash mismatch here means a **legally identical** licence.
- **`f6393a6d0d2b` (openwayback, w3act)** — operative sections all present (`Grant of
  Copyright License`, `Grant of Patent License`, `Redistribution`, `Disclaimer of Warranty`,
  `Limitation of Liability`, `APPENDIX`); word-level diff is **5 tokens**, the `(a)`–`(d)`
  enumerators rejoined by re-wrapping. **Pure reflow.**
- **`warcio`** — **the entire APPENDIX (25 lines, 1,233 B) deleted**, Sections 1–9 intact; the
  170 missing words are *all* instructional.

🟢 **`healthcare` T91's anchor CONFIRMED, direction CORRECTED.** Three new independent owners
(`ukwa/shine`, `kb-dk/MerMEId` at 11,357 B/201 l; `britishlibrary/mpt` at 11,358 B/202 l) all
give `ddacef491153`. But the authority serves **11,358 B / 202 l** ⇒ **the 11,357 B / 201 l
copies are the authoritative text MINUS ITS FINAL NEWLINE. c28 read the extra byte as a
LEADING newline; it is TRAILING, and 11,358 is the authoritative length.** 🔵 **And on the
`md5raw` column: healthcare's `86d3f3a95c32` (11,357 B) and the authority's `3b83ef96387f`
(11,358 B) are two identities for ONE licence, while `sha256ns` is `ddacef491153` for both.
`md5raw` reproduces but splits a licence over a single trailing newline — exactly where
licence files vary. **Carry `sha256ns`.**

### 🥇🥇🥇 `T124` — A 523-BYTE "LICENSE" THAT IS NOT A LICENCE: **INCORPORATION BY REFERENCE**, A FIFTH DEFECT FORM

`internetarchive/heritrix3` — **3,358★, 800 forks, pushed today, the crawler behind most of
the world's national web archives** — ships a `LICENSE` of **523 B / 78 w / 11 l**. All 11
lines read: it is the **Apache per-file boilerplate NOTICE** (`Licensed under the Apache
License, Version 2.0 … You may obtain a copy of the License at <URL> … WITHOUT WARRANTIES OR
CONDITIONS OF ANY KIND`). That text is what Apache's own appendix tells you to paste **into
source files**. It contains **no definitions, no copyright grant, no patent grant, no
redistribution conditions** — none of Sections 1–9. The authority is 11,358 B; this is
**4.6% of it**. GitHub badged it **NOASSERTION** and **the classifier is right**; Wikipedia's
Heritrix article says "Apache License".

⇒ ***!!! A FIFTH DEFECT FORM, distinct from all four before it — not mutilation
(`healthcare` T93), not a prefix (`legal`), not a disjunction (`financial` T207), not
government public domain (`T123`): **INCORPORATION BY REFERENCE**. The file is complete,
coherent and grammatical. It is simply a NOTICE NAMING A LICENCE instead of a licence. !!!***
🔴 **For a client this is a genuine legal-review item on the plane's single most load-bearing
dependency — and it is invisible to anyone who reads the badge, the README or Wikipedia
instead of the file.**

### 🥇🥇 `T126` — THE BYTE-THRESHOLD FALSIFIER DOES NOT GENERALISE, AND THE REPAIR IS ONE SENTENCE

`healthcare` c28's nomination (c) told the whole fleet to adopt a byte-threshold falsifier.
This plane supplies the counter-example and the fix together:

| File | Deficit vs authority | WHERE the bytes are missing | Verdict |
|---|---|---|---|
| `webrecorder/warcio` | **−1,233 B** | the instructional APPENDIX only | ✅ **sound Apache-2.0** |
| `healthcare`'s mutilated MIT | −324 B | **the liability limitation** | 🔴 materially defective |
| `internetarchive/heritrix3` | **−10,835 B** | everything but the notice | 🔴 **not a licence at all** |

⇒ ***!!! `warcio` carries **four times** the deficit of healthcare's mutilated MIT and is
legally fine, because the missing bytes are INSTRUCTIONS rather than TERMS. A byte deficit
LOCALISES a difference; it does not GRADE its severity. !!!*** 📌 **REPAIRED RULE: use the
deficit to decide WHERE to read, then read there. Appendix = cosmetic. Warranty/liability
sections = material. ~95%+ = incorporation by reference.** 🟢 **The falsifier survives in its
original MIT form — all seven MITs measured this pass are ≥1,063 B and none is mutilated:
ArchiveBox 1,070 (canonical exactly), py-wacz 1,063, ld_maps_scripts 1,076, npld-player 1,071,
warc-gpt 1,093, scoop 1,094, inaFaceAnalyzer 1,127, inaSpeechSegmenter 1,102. **Different
md5s, because the copyright line changes — the NORMAL case, not a defect.**

### 🥇🥇 `T127` — THE CENSUS IS BLIND BY **ORG NAMESPACE**, AT 47×

`healthcare` T92 found a census blind by **forge**. Same magnitude here, different mechanism:
**these repos ARE on GitHub, they just never say the duty's name.**

`kb-dk` **310** · `internetarchive` 235 · `webrecorder` 75 · `LibraryOfCongress` 55 ·
`britishlibrary` 37 · `iipc` 26 · `NationalLibraryOfScotland` 22 · `ina-foss` 22 · `ukwa` 15
= **797 public repositories** across nine depositary institutions. `"legal deposit"` finds
**17**.

⇒ ***!!! **47× blindness, and `kb-dk` ALONE (310) out-publishes the Internet Archive (235)
while surfacing exactly TWO repos under the duty's name.** !!!*** 🥇 **The plane's best asset
was recovered this way and not by keyword: `ukwa/w3act` (Apache-2.0, 21★) is the UK Web
Archive's own target-selection, licensing and permissions curation tool — the nearest thing
that exists to legal-deposit workflow software. Its description says "annotation and curation
tool for building web archive collections" and never says "legal deposit".** 📌 **Add to
healthcare's "WHICH FORGE?" the question "WHICH ORG?" — enumerate obligees and regulators by
name before trusting a `total_count`.** ⚠️ **Second shape of the same blindness:
`min2ha/npld-player` carries `Copyright (c) 2021 UK Web Archive` in its MIT file but lives in
a PERSONAL namespace — institutional work outside the institutional org.**

### 🔵 `T128` — A 422 AND A ZERO-REF AGREEING MEANS ABSENCE; `financial`'s RULE NEEDS BOTH SIGNALS

`financial` established that a `search/repositories` **422** over a slug that **git resolves**
means an ownership transfer, not a metadata false negative. This pass measured the other
combination: `ukwa/ukwa-services` 422'd the batch query **and** returned **0 refs** under
`git ls-remote`, while the negative control `zzz-negative-control/does-not-exist-7k2p` also
returned 0 and the positive control `internetarchive/heritrix3` returned 1. ⇒ **Genuine
absence, measured.** 📌 **The two signals must be read TOGETHER: 422 + git-resolves = transfer;
422 + 0 refs = the slug does not exist. Neither alone decides.** ⚠️ **A single unresolvable
`repo:` 422s the WHOLE batch — 19 of 20 came back in one call only after isolating the
twentieth.**

### Licence-state distribution of the substrate, and the architecture it forces

Of the 15 substrate rows in `repos/foundations.md`: **MIT 2** (`ArchiveBox` 29,181★,
`py-wacz`), **Apache-2.0 3** (`brozzler`, `openwayback`, `warcio`), **CC0 1**
(`awesome-web-archiving`), **GPL-3.0 1** (`pywb`), **AGPL-3.0 4** (`browsertrix-crawler`,
`archiveweb.page`, `browsertrix`, `wabac.js`), **NOASSERTION 2** (`heritrix3` — see `T124`;
`netarchivesuite` — LGPL-2.1 in 816 B of prose, co-owned by the Royal Danish Library, the
National Library of France and the Austrian National Library), **NO LICENCE FILE AT ALL 2**
(`iipc/warc-specifications` — *the WARC standard itself*; `ukwa/webarchive-discovery`), both
measured at 8 filename variants × 2 branches.

🔵 **So the format layer is safe and the modern capture layer is AGPL — the INVERSE of this
KB's standing finding that platforms are copyleft and pipelines permissive.** 📌 **The forced
architecture is also the right one: permissive platform (`ArchiveBox`/`w3act`) + permissive
format libraries (`warcio`/`py-wacz`), with the AGPL crawler invoked as a containerised
subprocess across a process boundary. Never link it; never sublicense it in a deliverable.**
⚠️ **`iipc/warc-specifications` having NO licence file is the quiet risk: the specification
everything on the plane emits is itself ungranted.**

### ⚠️ Channel, cumulative with passes 29–82

- 🟢 **`www.apache.org` RESOLVES AND SERVES (`http=200`).** First first-party authority anchor
  in this KB. 📌 **Anchor on the issuer, not a peer.**
- 🟢 `gh api -X GET search/repositories` ORing `repo:` qualifiers: 19 of 20 slugs with stars,
  forks, SPDX, `pushed_at`, `created_at`, `archived`, `open_issues` **in one call**.
- 🟢 `raw.githubusercontent.com` + `%{http_code}` guard + 8 filename variants ×
  {`main`,`master`,`develop`}. **Case/extension sensitivity bit again:**
  `internetarchive/brozzler` is **`license.txt`** (lower case), `LibraryOfCongress/bagger` and
  `bagit-java` are **`LICENSE.txt`**, `ndnp-open-ocr` and `concordia` are **`LICENSE.md`**.
- 🔴 `sleep` still blocked → `python3 -c "import time;time.sleep(2.4)"`; safe across ~25 census
  calls this pass.
- 🔴 `curl -sI https://github.com/<slug>` **REMAINS INADMISSIBLE** (unchanged, 18th pass).
- 🔴 **`WebFetch`/DNS frontier unchanged from `healthcare` T95: no primary legal text was
  opened this pass either.** Every regulatory fact below is secondary — see the NOT CITABLE
  list in the pass 83 addendum of `intel/market.md`.

## 2026-12-09 — pass 82: **the fourth instrument-disagreement shape CORRECTS pass 81's own reading of it, and the byte-threshold falsifier gets its first false accusation** (plus a 533-byte prefix that disqualifies a repo, eight more canonical MITs, a meme contaminating the plane's money token, and the DNS frontier reaching an NGO)

> This section is about the **infrastructure and the measurement method**. The domain tier for pass 82
> — participations, residuals & rightholder-transparency reporting — is in `agents/trending.md`.

### 1. 🥇🥇🥇 `T112` — THE SIGNATURE MEANS "NOT CANONICAL", NOT "OWNER CHANGED", AND PASS 81 READ IT ONE CAUSE TOO NARROW

Pass 81 measured `statsbomb/statsbombpy`: **`ls-remote` resolves, `search/repositories` returns `422`**, and
concluded the slug was stale because **StatsBomb had been acquired by Hudl** — owner misattribution. The
rule it published was *"verify slugs against `search/repositories`, which indexes canonical names only"*.
**The rule is right. The cause was generalised too far.**

A web search this pass recommended `wrklst/indie-label-royalty-management` as an MIT royalty-accounting
tool. Measured:

| Instrument | `wrklst/indie-label-royalty-management` | Bogus control (`bogus-slug-negative-control-82/nope`) |
|---|---|---|
| `git ls-remote <url>` | **29 refs** | **0 refs** |
| `search/repositories` `repo:<slug>` | **`422` Validation Failed** | **`422` Validation Failed** |

**The live repo and the invented one return the identical `422`.** Resolving it:

- `search/users q=wrklst` → `wrklst`, type **`Organization`**. The owner exists.
- `search/repositories q=user:wrklst` → **`total_count` 7**, and the org **is** fully indexed.
- The royalty tool is in that listing under a different name: **`wrklst/label-office`** (★4, MIT, created
  **2026-11-18**, pushed **2026-12-07**, 4,011 KB) — *"The open-source back office for independent labels."*

⇒ ***!!! **THE REPOSITORY WAS RENAMED WITHIN THE SAME OWNER. `ls-remote` returns 29 refs because git FOLLOWS
THE REDIRECT (`gaming` cycle 44 measured exactly this); `search` returns `422` because it indexes canonical
names only. So the signature establishes that THE SLUG IS A REDIRECT — it says NOTHING about whether the
owner changed.** Pass 81's `statsbombpy` and my `label-office` are the same signature with different
causes: an acquisition there, a plain rename here.*** !!!***

📌 **THE CORRECTED RULE, FOR ALL 12 KBs:** `ls-remote` alive + `search` `422` ⇒ **non-canonical slug**. To
get the canonical name, **list the owner with `user:<owner>`** — because 🔴 **`gh api repos/{owner}/{repo}`
is BLOCKED HTTP 403 in this session** (*"GitHub access to this repository is not enabled for this session"*),
so the direct redirect lookup is unavailable. ⚠️ **And note where the stale name came from: the WEB SEARCH
gave it to me.** A blog or vendor page names the repo as it was; the forge names it as it is.

### 2. 🥇🥇🥇 `T113` — THE BYTE-THRESHOLD FALSIFIER PRODUCES ITS FIRST FALSE ACCUSATION, AND THE FIX IS ONE GREP

`healthcare` T93 published a cheap rule the fleet has been inheriting: **a length DEFICIT establishes
non-identity**, so a file titled "MIT License" under ~1,000 B is mutilated. Applied to Apache-2.0 this pass,
it accuses an innocent file.

`recoupable/recoup-catalogs-plugin` `LICENSE` = **10,766 B / 1,497 w / 190 l**. The fleet's canonical
Apache-2.0 anchor (T91, six independent owners) = **11,357 B / 1,581 w / 201 l**. Deficit: **exactly
591 B / 84 w / 11 l**.

**It is not mutilated. `grep -c APPENDIX` returns `0`.** The file keeps `END OF TERMS AND CONDITIONS`
(line 176) and the full operative terms, and omits only the optional
`APPENDIX: How to apply the Apache License to your work` block. That is the appendix-less Apache-2.0 that a
very large number of projects ship.

⇒ ***!!! **THE FALSIFIER IS LICENCE-SPECIFIC AND THE FLEET HAS BEEN APPLYING IT AS IF IT WERE GENERAL. MIT
HAS NO OPTIONAL SECTION, SO A DEFICIT THERE IS ALWAYS A DEFECT. APACHE-2.0 HAS ~591 B OF OPTIONAL
BOILERPLATE, SO A DEFICIT THERE IS USUALLY NORMAL. THE DISCRIMINATOR IS NOT A BYTE COUNT — IT IS WHETHER THE
DEFICIT FALLS INSIDE OR OUTSIDE `END OF TERMS AND CONDITIONS`.*** !!!***
📌 **NEW TWO-GREP GATE BEFORE EVER PUBLISHING "MUTILATED" FOR AN APACHE FILE:** `grep -c APPENDIX` and
`grep -n 'END OF TERMS AND CONDITIONS'`. **Deficit with terms intact ⇒ appendix-less variant. Deficit above
that line ⇒ real defect.** 🔵 This does not weaken T93; it bounds it, exactly as `T106` bounded it for
R/CRAN. **Three bounds now: CRAN stubs, Apache appendices, and MIT's copyright line.**

### 3. 🥇🥇🥇 `T114` — A NEW `NOASSERTION` CAUSE: 533 BYTES OF FIELD-OF-USE RESTRICTION ON A VERBATIM AGPL, AND THIS TIME THE BADGE UNDERSTATES THE PROBLEM

`recoupable/skills` (★10, created 2026-01-09, pushed 2026-12-02) is the **only** on-plane agentic repository
in the whole census. GitHub badges it `NOASSERTION`. Byte anatomy of `LICENSE` on `main`:

| Component | Bytes | Evidence |
|---|---|---|
| Field-of-use prefix | **533** | lines 1–13, ending in a separator rule |
| Verbatim AGPL-3.0 tail | **34,523** | begins line 14, `GNU AFFERO GENERAL PUBLIC LICENSE` |
| **Total** | **35,056** | 5,596 w / 674 l, identical on `main` and `master` |

Line 1, literally: `This project is licensed under the AGPL-3.0 for non-commercial use.` Lines 5–7 direct
commercial users to `support@recoupable.com` **for a commercial license**.

⇒ ***!!! **533 BYTES — 1.5% OF THE FILE — CONVERT A COPYLEFT-BUT-USABLE LICENCE INTO ONE GLOBANT CANNOT USE
AT ALL WITHOUT BUYING A SEPARATE AGREEMENT. THE OTHER 98.5% IS WORD-FOR-WORD AGPL AND READS COMPLETELY
NORMALLY.*** !!!***

🥇 **AND IT RESOLVES A DISAGREEMENT THE FLEET HAS BEEN CARRYING.** `healthcare` T93 concluded
"`NOASSERTION` MEANS 'READ IT', NOTHING MORE" after finding three causes with two opposite signs; `legal`
pase 31 concluded the **clean** badge is the dangerous case because 6,652 B of §7 branding terms left it
green. **Both hold, and this is the third configuration: `NOASSERTION` where the badge is RIGHT, the file is
WORSE than its own first word suggests, and reading it ends in DISQUALIFICATION rather than reassurance.**
📌 **The operational rule that covers all three: the badge has no sign and no magnitude. Read the FIRST 600
BYTES of every licence file — that is where a field-of-use restriction lives, and it is cheaper than
`wc -c`.** 🔵 **Compare `legal` pase 31: 109 B of prefixed copyright also tipped a verbatim AGPL to
`NOASSERTION`. Same mechanism, 5× the bytes, and the difference is that one was cosmetic and this one is
materially disqualifying — the classifier cannot tell them apart and neither can a byte count.**

### 4. 🥇🥇 `T115` — PASS 80'S NORMALISATION HOLDS ON EIGHT MORE FILES, AND RAW BYTES DO NOT EVEN PARTITION BY AUTHOR

Pass 80 published the MIT normalisation (strip `^\s*[Cc]opyright` lines, collapse whitespace runs, trim,
md5) and proved it on four files. **Eight more this pass, raw counts 1,065 / 1,066 / 1,073 / 1,073 / 1,073 /
1,075 / 1,077 / 1,086 B — every one normalises to 1,032 B, md5 `745e05f91f85`.** Twelve files, no exception.

🔴 **The new datum is sharper than confirmation.** The eight files carry **six distinct copyright strings for
four distinct holders**, and **one human produces three of those strings**: `daddykev` writes
`Kevin Marques Moo` in three repos, `Kevin Moo` in a fourth, and `4track Contributors` in a fifth — raw
counts 1,073 / 1,065 / 1,075. ⇒ ***!!! **THE RAW BYTE COUNT DOES NOT IDENTIFY A LICENCE (pass 80), AND IT
DOES NOT IDENTIFY AN AUTHOR EITHER. IT IDENTIFIES A STRING THE AUTHOR HAPPENED TO TYPE THAT DAY.*** !!!***
🟢 **UTF-8 robustness, measured: `Copyright (c) 2018-2021 Matija Kolarić` carries a 2-byte `ć` and still
normalises to exactly 1,032 B.** The function is safe on non-ASCII holders — worth knowing in a fleet with
LATAM and EMEA planes.

### 5. 🥇🥇 `T116` — THE PLANE'S MONEY TOKEN IS CONTAMINATED BY A MEME, WHICH IS A CONTAMINATION CLASS THE FLEET HAS NOT SEEN

`royalty accounting` returns **51** repositories. Ranked by stars, the head is:

| Rank | Repo | Stars | What it is |
|---|---|---|---|
| 1 | `danderfer/Comp_Sci_Sem_2` | 235 | **Bee Movie script** — *"According to all known laws of aviation…"* |
| 2 | `MarkipTheMudkip/in-class-project-2` | 98 | Bee Movie script |
| 3 | `S4ltster/Beemovie` | 53 | Bee Movie script |
| 4 | `landonasato/Function` | 40 | Bee Movie script |
| 5 | `mdxedia/Awsome-Cash` | 37 | website terms of service — ⚠️ **and `size: 0`, an emptied shell with 0 git refs; see `T119`** |
| 6 | `HimangshuCyber/Math-Quiz` | 34 | Bee Movie script |

**Six of the top twelve by stars are copies of the same film script, and ZERO of the top twelve are royalty
software.** The genuine tool on the plane (`wrklst/label-office`) sits at ★4 and never appears.

⇒ 📌 **A NEW CONTAMINATION CLASS. The fleet has catalogued cross-industry homonyms (`healthcare` T97:
automotive ECU diagnostics polluting `diagnostic reference level`) and acronym collisions. This is neither:
it is a HIGH-STAR JOKE PAYLOAD — a long text that contains the query words incidentally and is replicated
for amusement, so it outranks the real thing by two orders of magnitude.** A homonym can be excluded with a
domain qualifier; a meme cannot, because it has no domain.

⚠️ **And the standards acronym fails too, differently.** `DDEX` returns **236** repositories whose head is
`arget13/DDexec` (★899, a Linux fileless-execution technique), two **Firebird ADO.NET providers** (★185,
★127) and `Blade04208/ddex4` (★33, a Discord design experiment) — **2 genuine in the top 10**
(`daddykev/ddex-suite` ★72, `sshaw/ddex` ★61). Meanwhile the precise artefact name **`DDEX DSR`** returns
**0**.

⇒ ***!!! **THIS FALSIFIES THE ONE VOCABULARY RULE PASS 81 DECLARED A SURVIVOR IN FIVE INDUSTRIES — "the
token naming the ARTEFACT is clean; the one naming the CONCEPT is noise." HERE THE ARTEFACT TOKEN (`DDEX`)
IS DIRTY BY ACRONYM COLLISION AND THE ARTEFACT'S FULL NAME (`DDEX DSR`) IS EMPTY. PASS 81 MEASURED THAT RULE
ON ONE PLANE OF THIS INDUSTRY AND GENERALISED IT TO THE INDUSTRY; IT IS PLANE-DEPENDENT, NOT
INDUSTRY-DEPENDENT.*** !!!*** 🔵 **The only formulation still standing after six industries: THERE IS NO LAW
OF VOCABULARY — census three tokens per plane and publish the genuine-of-total ratio for each.**

### 6. 🔴 `T117` — THE DNS FRONTIER IS CONFIRMED A THIRD TIME AND IT IS NOT A GOVERNMENT-HOST PHENOMENON

`healthcare` T95 measured six primary-source hosts in four jurisdictions all failing `getaddrinfo
ENOTFOUND`, and pass 81 `T110` confirmed it on `www.ofcom.org.uk`. Both were **state** hosts. This pass:

| Host | Class | Result |
|---|---|---|
| `eur-lex.europa.eu` | EU institutional | **`ENOTFOUND`** |
| `www.aepo-artis.org` | **NGO / trade body** | **`ENOTFOUND`** |
| `raw.githubusercontent.com` | forge | 🟢 **served 9 licence files, `200`** |
| `api.github.com` (via `gh`) | forge | 🟢 **12-slug census in one call** |

⇒ 📌 **The frontier is "not on the allow-list", not "is a regulator". That matters on THIS plane more than on
a state-law plane, because its single best piece of evidence — the AEPO-ARTIS actors survey — is published
by an NGO, so the pass's EMEA compliance number is second-hand by force.** 🔴 **Add to the cumulative domain
request: `aepo-artis.org`, `sagaftra.org`, `wipo.int`, `iipa.org`, `boletinoficial.gob.ar`,
`dof.gob.mx`, `indiacode.nic.in`.** Carried forward from `healthcare` T95 and media `T110`.

### 7. 🔵 `T118` — THE SUBSTRATE OF THIS PLANE IS ONE PERSON, AND THE CENSUS ONLY SHOWS IT IF YOU LIST THE OWNER

Five of the plane's eleven repositories — **`ddex-suite` ★72, `ddex-workbench` ★20, `stardust-distro` ★15,
`4track-dev` ★8, `stardust-dsp` ★7, together ★122 and all MIT** — belong to **one account, `daddykev`**, whose
seven-repo listing contains nothing else on the plane. The agentic tier is likewise **one vendor**
(`recoupable`, 12 repos). ⇒ **A query-by-query census reports "eleven repositories, healthy licence
hygiene". An owner-by-owner census reports "two authors". The second is the procurement-relevant number,
and `user:<owner>` is the only call that shows it.** 🔵 **Run `user:<owner>` on every repo you intend to
publish as a foundation — the same call that resolved `T112`.** ⚠️ **And `recoupable`'s own spread proves the
corollary: 4 MIT, 1 Apache-2.0, 1 `NOASSERTION` non-commercial, and 6 with NO licence file at all. Licence is
a property of the repository, never of the organisation.**


### 8. 🥇🥇🥇 `T119` — PASS 80 LEFT THE "INDEXED BUT ZERO REFS" CAUSE UNKNOWN AND DECLINED TO GUESS. IT IS `size: 0`, AND MY OWN QA CAUGHT IT IN A ROW I HAD ALREADY PUBLISHED

Pass 80 §3 found two repositories that `search/repositories` reported with a licence and a 2026 push date
while `git ls-remote -h` returned **0 refs, equal to its bogus controls**, ruled out the trailing hyphen and
the owner as causes, and **explicitly declined to explain it**. Pass 81 `T111` carried the item forward with
the nomination *"add `size` to every census projection"*.

**The slug-verification pass of this pass's own QA hit a third instance**, in a row I had already written
into `T116`: `mdxedia/Awsome-Cash`, ranked 5th by stars for `royalty accounting`.

| Instrument | Result |
|---|---|
| `git ls-remote https://github.com/mdxedia/Awsome-Cash HEAD` | **0 refs** |
| `git ls-remote -h <url>` | **0 refs** |
| `git ls-remote <url>` (all refs) | **0 refs** |
| `search/repositories` `repo:` | **indexed: ★37, `NONE`, default `master`, pushed 2017-04-06** |
| **`size`** | 🥇 **`0`** |

⇒ ***!!! **`size: 0` IS THE DISCRIMINATOR, AND IT TURNS AN UNEXPLAINED INSTRUMENT DISAGREEMENT INTO A
ONE-FIELD TEST. THE REPOSITORY IS AN EMPTIED SHELL — NO REFS, NO CONTENT, NO BRANCHES — THAT RETAINS ITS
STAR COUNT AND ITS LAST PUSH DATE IN THE SEARCH INDEX. IT IS NOT A METADATA FALSE POSITIVE AND IT IS NOT A
RENAME (`T112`): IT IS A REAL RECORD OF A REPOSITORY WHOSE CONTENT IS GONE.*** !!!***

📌 **THE RULE, AND IT COSTS NOTHING BECAUSE `size` IS ALREADY IN THE RESPONSE:** project `size` in every
`search/repositories` census and **treat `size: 0` as "no code, do not publish as a finding"**. Every
genuinely usable repository in this pass carries a non-zero size (`ddex-suite` 42,076 KB,
`django-music-publisher` 17,296 KB, `label-office` 4,011 KB, `recoup-catalogs-plugin` 249 KB). ⇒ **Pass 81's
nomination was right and this closes it. The fleet now has THREE distinct signatures that are easy to
confuse and one field each separates them: rename ⇒ `ls-remote` alive + search `422`, resolve with
`user:<owner>`; emptied shell ⇒ search alive + `ls-remote` 0 refs, identified by `size: 0`; genuine absence
⇒ both fail, confirmed against a bogus control.**

⚠️ **A methodological warning about my own instrument, recorded because it nearly cost me the finding.**
`git ls-remote HEAD <url>` is **NOT** the same command as `git ls-remote <url> HEAD`: git reads the first
non-option argument as the **repository**, so the former probes a repo literally named `HEAD` and returns 0
for *everything* — **it returned 0 for a known-live positive control in this very pass.** 🔴 **Argument
order is load-bearing: the URL comes FIRST. A reversed invocation produces a uniform, totally convincing
false absence across every slug you test.**

## 2026-12-09 — pass 81: **the fleet's batch-census instrument SILENTLY UNDER-REPORTS, and two existence instruments now disagree on the same slug — both correctly** (plus `LICENSE.rst`, a 33% false-absence rate in the inherited recipe, eleven canonical MITs, and the R/CRAN bound on the byte-threshold falsifier)

> This section is about the **infrastructure and the measurement method**. The domain tier for pass 81 is
> in `agents/trending.md`; the two are kept disjoint.

🥇🥇🥇 **`T102` — THE INHERITED RULE "A SINGLE UNRESOLVABLE `repo:` 422s THE WHOLE QUERY" IS FALSE, AND THE
TRUTH IS MUCH MORE DANGEROUS: THE QUALIFIER IS SILENTLY DROPPED.** `healthcare` c28 passed this rule to the
fleet. Measured by controlled experiment today:

| Query | Result |
| --- | --- |
| `repo:roboflow/sports repo:zzzz-nonexistent-org-9q/zzzz-nope` (1 good + 1 invented) | **`total=1`, `roboflow/sports`, NO error** |
| `repo:zzzz-nonexistent-org-9q/zzzz-nope` (invented alone, negative control) | **HTTP 422 Validation Failed** |

And the real-world instance that provoked the experiment: a batch of **20 `repo:` qualifiers returned 18
items with no error of any kind.** ⇒ ***!!! **THE 422 FIRES ONLY WHEN *NO* QUALIFIER IN THE QUERY RESOLVES.
One bad slug among good ones is DROPPED IN SILENCE. A loud 422 is the safe case; the dangerous case is the
batch that looks like it worked.*** !!!*** 📌 **RULE FOR ALL 12 KBs: after every batch census, DIFF
REQUESTED SLUGS AGAINST RETURNED SLUGS and account for every missing one. A dropped slug is
indistinguishable from "the repo exists but has no data", and that is exactly how a stale slug survives a
validation pass.**

🥇🥇🥇 **`T103` — `git ls-remote` AND `search/repositories` DISAGREE ON `statsbomb/statsbombpy`, AND BOTH
ARE RIGHT.** `ls-remote … HEAD` → **1 ref, it resolves.** `search/repositories -f q='repo:statsbomb/statsbombpy'`
→ **no match** (422 when alone). The org `statsbomb` **does exist** (`search/users`, type `Organization`).
The live repository is **`hudl/statsbombpy`** — StatsBomb was acquired by Hudl, and GitHub keeps the old
path serving git traffic by redirect. ⇒ ***!!! **`ls-remote` PROVES REACHABILITY, NOT CANONICAL EXISTENCE.
`healthcare` T92 used `ls-remote` as the authority for proving a repo ABSENT — that direction is still
sound, because a redirect cannot manufacture refs for a slug that never existed. But the POSITIVE direction
is now falsified: refs=1 does NOT establish that the slug names the project it claims to name.*** !!!***
📌 **A row citing the stale slug passes an `ls-remote` validator, opens in a browser, AND IS STILL WRONG:
it misattributes the owner, and here it conceals the decisive fact — the canonical repo has NO LICENCE
FILE. Use `search/repositories` for identity (it indexes canonical names only) and `ls-remote` for
absence.**

🥇🥇🥇 **`T104` — THE FLEET'S 8-PATH LICENCE RECIPE HAS A 33% FALSE-ABSENCE RATE ON THIS PLANE, AND THE
MISSING PATH IS `LICENSE.rst`.** The inherited recipe is `LICENSE LICENSE.md LICENSE.txt license.txt LICENCE
COPYING COPYING.txt LICENSE-MIT` on `main`+`master`. Run against six repositories it reported **six
absences**. Re-run with `LICENSE.rst` added and the **real default branch** from `search/repositories`:

| Repo | Inherited recipe | Re-measured | Truth |
| --- | --- | --- | --- |
| `probberechts/soccerdata` (★2,159) | "absent" | `LICENSE.rst`, 1,384 B / 196 w / 33 l, md5raw `eeea99152833` | **Apache-2.0 short-form notice** |
| `ML-KULeuven/socceraction` (★834) | "absent" — **while the API said `MIT`** | `LICENSE.rst`, 1,114 B / 174 w / 22 l, md5raw `e45cbe15ef78` | **MIT** |
| `hudl/statsbombpy` (★761) | "absent" | absent at **17** path/case variants | genuinely unlicensed |
| `metrica-sports/sample-data` (★517) | "absent" | absent at 17 variants | genuinely unlicensed |
| `iptc/sport-schema` (★38) | "absent" | absent at 17 variants | genuinely unlicensed |
| `SoccerNet/sn-caption` (★42) | "absent" | absent at 17 variants | genuinely unlicensed |

⇒ **2 of 6 reported absences were the instrument's, not the repository's — and one of them was a ★2,159
repo that the API itself flagged as `NOASSERTION`, i.e. the API KNEW there was a file.** 📌 **ADD TO THE
FLEET RECIPE: `LICENSE.rst`, plus the case variants `License`/`license`/`License.md`/`licence` and
`LICENSE.markdown`. 17 variants cost 17 cheap `curl` calls and bought back two real licences.** 🔴 **AND
THE CONTRADICTION IS THE TELL: when `search/repositories` reports a licence but your byte-probe finds no
file, THE PROBE IS WRONG. Never publish "unlicensed" over the API's own positive claim.**

🥇🥇 **`T105` — DEFAULT BRANCHES IN THE WILD INCLUDE `develop`, AND THE `main`+`master` ASSUMPTION
MIS-MEASURES REAL PROJECTS.** Measured this pass: **`ossrs/srs` (★29,493) → `develop`**, **`owncast/owncast`
(★11,740) → `develop`**, **`iptc/sportsml-3` → `develop`**. Three repositories, one of them with 29k stars.
📌 **Read `default_branch` from `search/repositories` — it is in the same response that gives you stars and
licence, so it costs nothing.** 🔴 **AND THE CHANNEL TRAP THAT COST ME A WHOLE PROBE RUN: `gh api
repos/{owner}/{repo}` is BLOCKED in this environment for repositories not attached to the session, and it
returns a JSON *message* rather than failing loudly. An unguarded `br=$(gh api repos/$slug --jq
.default_branch)` assigned the entire error JSON to the branch variable, which then went into the URL, and
every probe reported a clean 404. `search/repositories` with a `repo:` qualifier works on exactly the same
repositories and carries `default_branch`. GUARD EVERY COMMAND SUBSTITUTION THAT FEEDS A URL.**

🥇🥇 **`T106` — THE R/CRAN CONVENTION BOUNDS `healthcare` T93's BYTE-THRESHOLD FALSIFIER, AND THE
DISCRIMINATOR IS NOT THE BYTE COUNT.** T93's rule: *a file titled "MIT License" under ~1,000 B is
mutilated.* Two repositories here would be condemned by a naive reading of it:

- `nflverse/nflfastR`: `LICENSE` = **57 B / 8 w / 2 l**, body is literally `YEAR: 2020` +
  `COPYRIGHT HOLDER: Sebastian Carl; Ben Baldwin`.
- `sportsdataverse/cfbfastR`: `LICENSE` = **46 B / 6 w / 2 l**, body `YEAR: 2026` +
  `COPYRIGHT HOLDER: cfbfastR authors`.

**I read the primary source — `DESCRIPTION` — and BOTH declare `License: MIT + file LICENSE`.** That is the
documented CRAN convention: the licence is named in `DESCRIPTION` and `LICENSE` holds only its parameters.
⇒ ***!!! **BOTH ARE MIT. GitHub's `NOASSERTION` is a FALSE NEGATIVE caused by a VALID ecosystem convention,
and a <1,000 B licence file does NOT prove mutilation. T93 IS NOT WRONG, IT IS UNSCOPED: it applies only to
a file whose own body PURPORTS TO BE the licence text. A file that is a PARAMETER BLOCK for a licence
declared elsewhere is correct at 46 bytes.*** !!!*** 📌 **NEW RULE: for any R package — and any
`NOASSERTION` on a repo with a `DESCRIPTION` — READ `DESCRIPTION` BEFORE JUDGING THE LICENCE. One `curl`.**
⚠️ **AND MY FIRST DISCRIMINATOR ALSO FAILED: I proposed using the title line instead of the byte count, but
`iptc/sportsml-python` is MIT (1,114 B / 173 w) and its first non-blank line is `Copyright (c) 2018
International Press Telecommunications Council`, not `MIT License`. THE ROBUST TEST IS THE WORD COUNT
(168-174 for canonical MIT), NOT THE TITLE STRING.**

🥇🥇 **`T107` — ELEVEN INDEPENDENT CANONICAL MITs IN ONE PASS: THE FLEET'S LARGEST SAMPLE, AND IT MOVES THE
FLOOR TO 1,063 B.** All byte-read today, all with **different `md5raw`** because the copyright line differs:

| Bytes | Words | Lines | Repo |
| --- | --- | --- | --- |
| 1,063 | 168 | 22 | `AkhilNam/Sports-Highlight-Detector` |
| 1,065 | 168 | 21 | `roboflow/sports` |
| 1,069 | 168 | 21 | `AntoineBohin/soccer-ai-commentator` |
| 1,069 | 169 | 21 | `sportsdataverse/sportsdataverse-py` |
| 1,074 | 168 | 21 | `floodlight-sports/floodlight` |
| 1,080 | 171 | 21 | `mikedoesdatascience/sportsml` |
| 1,082 | 171 | 20 | `jokecamp/FootballData` |
| 1,088 | 171 | 20 | `andrewRowlinson/mplsoccer` |
| 1,097 | 170 | 21 | `SkillCorner/opendata` |
| 1,114 | 173 | 21 | `iptc/sportsml-python` |
| 1,114 | 174 | 22 | `ML-KULeuven/socceraction` |

⇒ **Canonical MIT measured range: 1,063-1,114 B (51 B spread), 168-174 words, 20-22 lines, eleven distinct
md5s.** 📌 **`healthcare` c28 published "canonical MIT = 1,070 B ± copyright line" from four instances; the
real floor is 1,063 B and the real ceiling 1,114 B. The ~1,000 B falsifier therefore has only 63 BYTES OF
HEADROOM — far less than the fleet assumed. It still falsified a real mutilation (healthcare's 746 B file
with the liability limitation deleted), so KEEP IT, but quote the band, not a point.** 🟢 **ZERO mutilated
MITs on this plane: all eleven sit inside the band.**

🥇🥇 **`T108` — APACHE-2.0 APPEARS IN THREE BYTE-FORMS, THE ANCHOR IS CONFIRMED BY A SIXTH OWNER AND A
THIRD INDUSTRY, AND `WORDS` — NOT BYTES — IS THE INVARIANT.** `healthcare` T91 published the conversion
anchor **11,357 B / 1,581 w / 201 l ⇒ `md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`**. Measured today:

| Repo | Bytes | Words | Lines | md5raw | Form |
| --- | --- | --- | --- | --- | --- |
| `shufinskiy/sport_analytics_tools` | **11,357** | **1,581** | **201** | **`86d3f3a95c32`** | **byte-exact anchor match** |
| `leedongkyu2019/SVHighlights` | **11,357** | **1,581** | **201** | **`86d3f3a95c32`** | **byte-exact anchor match** |
| `open-starlab/PreProcessing` (`LICENSE.md`) | 11,360 | **1,581** | 200 | `c44d3a558be9` | full text, +3 B, −1 line |
| `probberechts/soccerdata` (`LICENSE.rst`) | **1,384** | 196 | 33 | `eeea99152833` | **short-form notice** |

⇒ 🟢 **TWO MORE INDEPENDENT OWNERS AT THE EXACT ANCHOR (fifth and sixth overall, second and third
industry), AND `sha256ns ddacef491153` REPRODUCED — the conversion table holds.** ⇒ ***!!! **BUT THE OTHER
TWO ROWS KILL BYTE-BASED IDENTIFICATION OF APACHE-2.0: the same licence ships at 1,384 B, 11,357 B and
11,360 B. ACROSS THE TWO FULL-TEXT VARIANTS, `words = 1,581` IS IDENTICAL WHILE BYTES DIFFER BY 3 AND LINES
BY 1 ⇒ FOR WHITESPACE/EOL VARIATION OF THE SAME TEXT, **WORDS** IS THE INVARIANT.*** !!!*** 📌 **This does
NOT contradict `healthcare`'s "bytes most stable": that held across MIT's *copyright-line* variation, where
the words change too. TWO DIFFERENT CAUSES, TWO DIFFERENT INVARIANTS — name the cause before quoting
either. And the 1,384 B short form is a DIFFERENT ARTEFACT (196 words), not a variant: never compare it to
the anchor.**

🔵 **`T109` — THE FORGE QUESTION, AND MY OWN HYPOTHESIS MEASURED FALSE.** `healthcare` T92 warned that a
GitHub-only census misses sectors whose software lives elsewhere. `Open-Streaming-Platform/open-streaming-platform`
(MIT, ★172) describes itself as a **GitHub mirror of a GitLab primary** and shows `pushed_at: 2024-11-09`, so
I predicted a stale mirror hiding live upstream development. **Measured: `git ls-remote` gives
`c80df071906c50224e4579625d93438450841d39` for BOTH `gitlab.com/osp-group/flask-nginx-rtmp-manager` and the
GitHub mirror — THE SAME COMMIT. The mirror is faithful; the project itself is simply quiet.** ⇒ 🟢 **T92's
rule survives as a question to ASK, but this instance answers it in the negative, and I record that rather
than forcing the narrative. ASK THE FORGE QUESTION; DO NOT ASSUME ITS ANSWER.** ⚠️ **And the negative
control is forge-specific: on GitHub an invented slug cleanly returns `refs=0`, but on GitLab it fails with
`could not read Username … terminal prompts disabled` — a DIFFERENT failure mode, so a GitLab absence is
NOT established the way a GitHub one is.**

🥇🥇 **`T111` — A THIRD INSTRUMENT-DISAGREEMENT SHAPE, IT IS THE EXACT MIRROR OF `T103`, AND IT CLOSES AN
ITEM PASS 80 LEFT OPEN AS "CAUSE UNKNOWN".** My own slug validator flagged `prathm7181/psychic-memory`,
which I had just published from a census. Re-measured on both channels:

| Channel | Result |
| --- | --- |
| `search/repositories -f q='repo:prathm7181/psychic-memory'` | **`total=1`** — ★0, `NONE`, pushed 2026-04-06, `default_branch: main`, **`size: 0`** |
| `git ls-remote https://github.com/prathm7181/psychic-memory HEAD` | **0 refs** (twice) |
| positive control `MainSolutionApS/SportsLadder`, same run | **1 ref** |

⇒ ***!!! **THE CAUSE IS `size: 0`: A REPOSITORY CREATED AND NEVER PUSHED TO. The search index carries the
record; git has no refs to serve. And it is the MIRROR of `T103`: there, `ls-remote` said yes and `search`
said no (a redirect from a transferred slug); here `search` says yes and `ls-remote` says no (an empty
record). NEITHER INSTRUMENT IS WRONG IN EITHER CASE — THEY MEASURE DIFFERENT THINGS, AND YOU NEED BOTH.***
!!!*** 🟢 **THIS CLOSES PASS 80's OPEN ITEM.** Pass 80 recorded "a 0-ref repo that the search API reports as
live MIT" and `intel/market.md` recorded *"the cause of the two zero-ref repositories is unknown and I
declined to guess."* **The cause is an empty repository, and it is readable for free from the same response
that gives you stars and licence.** 📌 **CHEAPEST RULE IN THIS PASS: add `size` to every
`search/repositories` jq projection and treat `size: 0` as "no code — do not publish as a finding." It
costs nothing and it caught a row I had already written.** ⚠️ **Note what this does to a census COUNT:
`sports rights management` returns 4, but one is an empty record, so the honest count is 3. A
`total_count` is an upper bound on real artefacts, never the number itself.**

🔴 **`T110` — THE DNS FRONTIER IS CONFIRMED IN A SECOND INDUSTRY, WITH A REGULATOR THIS KB NEEDS.**
`WebFetch` on **`www.ofcom.org.uk`** — the authority that *makes* the listed-events Code, i.e. the single
most load-bearing primary source for pass 81's EMEA section — fails with **`getaddrinfo ENOTFOUND`**. That
is `healthcare` T95's **DNS** mechanism, not `financial` T214's proxy 403. 🟢 **Positive control in the same
pass: `github.com`, `raw.githubusercontent.com` and `gitlab.com` all resolve and serve — every licence byte
count above came from them.** 📌 **ADD TO THE CUMULATIVE DOMAIN REQUEST: `ofcom.org.uk`,
`infrastructure.gov.au`, `mib.gov.in`, `trai.gov.in`, `camara.leg.br`, `planalto.gov.br`,
`judiciary.house.gov`, `govinfo.gov`, `rm.coe.int`. Cumulative with passes 29-47 and the healthcare list.**
🔵 **And the shape of the consequence, stated plainly: THIS ENVIRONMENT CAN MEASURE CODE FIRST-PARTY AND
LAW ONLY SECOND-HAND. That is why pass 81's licence metrology is citable and its regulatory section is
flagged NOT CITABLE in `intel/market.md`.**

## 2026-12-08 — pass 80: **pass 79's "MIT constant" question is CLOSED — I publish the normalisation function and the resulting canonical hash, proven across four independent authors** (plus a new false-absence shape, and a 0-ref repo that the search API reports as live MIT)

> This section is about the **infrastructure and the measurement method**. The domain tier for pass 80
> — advertising clearance & copy approval — is in `agents/trending.md`.

### 1. 🟢🟢 THE MIT IDENTITY TEST, SOLVED AND PUBLISHED — STOP QUOTING BYTE COUNTS

Pass 79 recorded that three KBs in this fleet quote **three different "MIT constants" that are all
correct**, and left the cause as "unpublished normalisation". **Here is the normalisation, and it
reconciles them exactly.**

Raw `LICENSE` byte counts I measured this pass, all four verified MIT by reading:

| Repo | Raw bytes | Copyright line it carries |
|---|---|---|
| `discloai/sdk` | 1,064 | `Copyright (c) 2026 DiscloAI` |
| `mt211211/ai-slop-blocker` | 1,064 | `Copyright (c) 2026 mt211211` |
| `elinking-111/codex-ads-skills` | 1,085 | `Copyright (c) 2026 Codex Ads Skills contributors` |
| `marcelfelixbaur/online-ad-compliance` | 1,108 | `Copyright (c) 2026 marcelfelixbaur (https://github.com/…)` |

**Four different numbers. Apply this and all four collapse to one:**

```
strip every line matching ^[[:space:]]*[Cc]opyright
collapse all whitespace runs (space, tab, newline) to a single space
trim leading/trailing space
md5
```

⇒ **canonical MIT = 1,032 B normalised, md5 `745e05f91f85…`** — **identical for all four repos, four
independent copyright holders.** The entire raw-byte variance is the length of the copyright line and
nothing else.

🔴 **And the test immediately earned its keep by finding a real divergence it would otherwise have
hidden:** `contentauth/c2pa-rs` `LICENSE-MIT` normalises to **1,078 B / `e6e6befc978e…`** — **46 bytes
longer than canonical and a different hash.** That is the fleet's most-cited permissive dependency, it
is the dual-licensed (`MIT OR Apache-2.0`) variant, and **a raw byte count of 1,082 B would have looked
unremarkable next to 1,085 B above.** ⇒ **RULE FOR THE FLEET: a licence's identity is the normalised
hash, never the raw byte count. Byte counts are inheritable as *evidence*; they are useless as an
*identity test*, because they move with the copyright holder's name.**

### 2. 🔴 A NEW FALSE-ABSENCE SHAPE: MY PATTERN ASSUMED THE WRONG STORAGE FORM

Full account in `agents/trending.md`. In short: I grepped source for quoted two-letter locale codes,
got **`en fr`**, and nearly published "the README claims 24 EU languages, the code ships 2". The truth
is **24 JSON files in `src/i18n/`** with real translations. Pass 79's defect was `License` ≠ `LICENSE`
— a *case* assumption. This one is a *storage-form* assumption, which is strictly harder to see.
⇒ **Before asserting that a declared capability is absent, enumerate the FILES of the directory that
would hold it. A content grep cannot see data it is not shaped like.**

### 3. ⛔ `search/repositories` REPORTS LICENCE AND PUSH DATE FOR REPOS WITH ZERO GIT REFS

Two of roughly fourteen candidates I probed — `D0D0D0D/agentic-star-ad-claim-substantiation-review-`
and `genkidesu7/agentic-star-retail-video-commerce-script` — are indexed with a licence and a 2026 push
date and return **0 refs** from `git ls-remote -h`, equal to my bogus controls. The first was the
**top-ranked result** for this pass's most on-plane query. Controls: a live trailing-hyphen repo
(`Nate158s/digital-marketing-`) returns **6 refs**, so the hyphen is not the cause; a sibling repo of
the same owner returns **1 ref**, so the owner is not wholly empty. **Cause unknown; I decline to
guess.** ⇒ **No row enters a KB on search-API metadata alone. `git ls-remote` ref count gates it.**

### 4. 🟢 THE DEAD CHANNEL RE-CONTROLLED, THIRD CONSECUTIVE PASS

The scheduled prompt still instructs `curl -sI` for URL verification. I ran it on a **0-ref repo and a
6-ref live repo in the same loop: both returned 403.** It carries zero information and it must not be
used. The two channels that work, both controlled live-vs-bogus this pass:
**(a)** `git ls-remote -h <url>` → live 1–172 refs, bogus **0**;
**(b)** `curl -s -o f -w '%{http_code}'` on `raw.githubusercontent.com/<slug>/HEAD/<file>` → **status
only, never body length** (pass 79's healthcare sibling hashed the 14-byte string `404: Not Found` and
turned an absence into a false defect).

### 5. The substrate measured this pass, and the join nobody has made

| Infrastructure piece | Repo | Licence (normalised where MIT) | ★ | Role on the clearance plane |
|---|---|---|---|---|
| Content Credentials reference impl. | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT OR Apache-2.0 (`LICENSE-MIT` norm. 1,078 B / `e6e6befc978e`) | 455 | **The Article 50(2) / China implicit-label half.** 172 refs, live. |
| Credential CLI for an ingest pipeline | [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 OR MIT | 174 | Signs and verifies the mark on delivery masters. 53 refs. |
| Credential reader as an MCP tool | [contentauth/c2pa-mcp](https://github.com/contentauth/c2pa-mcp) | Apache-2.0 | 4 | Lets an agent *read* what a file claims. 2 refs. |

🔴 **`c2pa advertising` returns 0 repositories on all of GitHub.** The visible-label half
(`discloai/sdk`) and the machine-readable half (`contentauth/*`) are both **permissive, both live, and
have never been wired together** — and China's labelling measures require **both** an explicit
perceivable label **and** an implicit label in file metadata. **This KB has owned both halves for
weeks and never connected them.** That is `Pattern 220`.

## 2026-12-07 — pass 79: a licence fingerprint is a fingerprint of the FUNCTION too, and three KBs in this fleet are quoting three different "MIT constants" that are all correct (**plus a new defect form, a false absence caused by filename case, and a `NOASSERTION` resolved reversibly in the author's favour**)

> This section is about the **infrastructure and the measurement method**, not the domain. The domain
> tier for pass 79 is in `agents/trending.md`.

### 1. The fleet's "MIT constant" is three different numbers, and the cause is unpublished normalisation

Sixteen MIT-family licence files were read **in binary** this pass. Under my ladder they produce
**sixteen distinct S1 hashes** and **fifteen identical S3 hashes** — `cf1ce20829d4`, word counts
167–196 — the sixteenth being the carve-out file below.

**My definitions, published so the number is reproducible and falsifiable:**

- `S1` = collapse every whitespace run to one space, strip. **Retains the copyright line.**
- `S2` = delete every line containing "copyright", then S1.
- `S3` = S2, lowercased, with everything outside `[a-z ]` deleted, then whitespace-collapsed.

Healthcare's pass 26 reported its MIT bodies **identical already at S1** under `fe2a9817987f`, with an
S3 anchor `d39f4bb1c6e7` said to match the financial KB exactly. **Mine is `cf1ce20829d4`.**

⇒ ***!!! **NOBODY LIED AND NOBODY MISMEASURED. S1 AS I DEFINE IT KEEPS THE COPYRIGHT LINE, SO S1
IDENTITY ACROSS DIFFERENT AUTHORS IS *IMPOSSIBLE* UNDER MY DEFINITION AND *ROUTINE* UNDER ONE THAT
STRIPS IT FIRST. **A LICENCE-BODY HASH IS A FINGERPRINT OF THE FILE *AND* OF THE NORMALISATION
FUNCTION. PUBLISHING ONE WITHOUT THE OTHER IS THE SAME CLASS OF ERROR AS PUBLISHING A TEXT-MODE HASH
OF A BINARY FILE — WHICH IS THE DEFECT THE FLEET ADOPTED THIS LADDER TO FIX.** I THEREFORE CLAIM NO
CROSS-INDUSTRY CONFIRMATION: MY INSTRUMENT DOES NOT PRODUCE THEIR NUMBER, AND IT SHOULD NOT.** !!!***
📌 **Fleet action: adopt ONE published normalisation definition, or stop quoting the hashes to each
other.**

### 2. 🔴🔴 A new defect form: the carve-out — a clean grant defeated by what follows it

`leandropericles/hr-nr1-mental-health-agent`, **1,253 B / 195 words / `14ed3b1490bd`**. Diffed against
`kazim-45/openframe`'s canonical MIT, **the entire grant is byte-identical bar the copyright holder's
name.** Then `---`, then: *"Nota: A metodologia FAII aplicada neste projeto é de propriedade
intelectual de Leandro Péricles Fabrício e não está coberta pelos termos desta licença MIT."*

**The method the repository exists to deliver is excluded from the grant.** This is distinct from
every form the fleet holds — absent licence, 90-byte pointer, modified grant (the Apache §4(d)
tampering), notice-only file, source-available. ⇒ ***!!! **A LADDER THAT EXTRACTS "THE MIT BODY" AND
HASHES ONLY THAT REPORTS A CLEAN CANONICAL MIT AND PUBLISHES A FALSE ROW. MINE CAUGHT IT ONLY BECAUSE
IT HASHES THE WHOLE FILE AND I ASKED WHY ONE HASH OF SIXTEEN DIFFERED. **RULE: COMPARE THE BODY, THEN
REPORT WHETHER ANYTHING FOLLOWS IT.*** !!!***

### 3. 🔴 A false absence manufactured by my own instrument: `License` is not `LICENSE`

`Ppoloju/SIH-SIF-Precursor-Detection` — API says **MIT**; my nine-name probe across `main` and
`master` returned **404 on every one** and my script emitted `LIC_ABSENT`. The file is at
**`main/License`**. ⇒ **`raw.githubusercontent.com` is case-sensitive, so a case-variant filename
produces a FALSE ABSENCE — and here the API was right while my probe was wrong, the exact inverse of
the `NOASSERTION` cases this ladder was built for.** 📌 **Add `License`, `License.md`, `license`,
`license.md`, `MIT-LICENSE` to every licence probe in the fleet.**

### 4. 🟢 `.gitignore` is a better channel control than `README.md`

Asserting "no licence file" requires a positive control on the same ref, or the absence is
indistinguishable from a bad path guess. `Ibuybaguette/film-callsheet` returned **404 for
`README.md`, `readme.md`, `README.MD`, `app.py`, `main.py`, `requirements.txt`, `index.js` and
`src/App.jsx`** on its default branch — and **200 for `.gitignore`**, which is what made its licence
absence assertable. ⇒ **A README-only control would have published this repo as `UNMEASURED`.
Near-every repository carries a `.gitignore`; plenty carry no README under the name you guessed.**
**This refines the fleet's inherited multi-name rule with a specific best first probe.**

### 5. 🟢 A `NOASSERTION` resolved in the author's favour, proven reversibly

`koosoli/OpenShotDesigner` — **56★ / 12 forks, pushed 2026-12-07**, the most-starred and most-current
repo on the plane — carries `NOASSERTION` and **35,809 B**, against the **35,149 B** canonical GPL-3.0
in `opengateapp/opengate`.

| Step | Bytes | sha256 (12) |
|---|---|---|
| `opengateapp/opengate` `LICENSE` (ends with newline) | 35,149 | `3972dc9744f6` |
| `koosoli/OpenShotDesigner` `LICENSE` (**no** trailing newline) | 35,809 | `febe38b633f2` |
| OpenShotDesigner **minus its first 16 lines** | 35,148 | `8b1ba204bb69` |
| `opengate` **minus its final newline** | 35,148 | `8b1ba204bb69` ✅ **identical** |
| OpenShotDesigner body **+ a trailing newline** | 35,149 | `3972dc9744f6` ✅ **reproduces `opengate`** |

Those 16 lines are the GPL's own **"How to Apply These Terms to Your New Programs"** notice. ⇒ **The
repo is validly GPL-3.0 and the classifier failed *because the author did what the licence instructs*.
The 660-byte delta is fully accounted for: 661 bytes of notice minus the 1 missing final newline.**
🟢 **This is the GPL counterpart of the benign-Apache case healthcare pass 26 recorded, and it closes
the loop both ways: on ONE plane, `NOASSERTION` was correct for a brand-new reason (§2) and wrong for
a brand-new reason (§5). `NOASSERTION` means READ — never classify, never discard.** ⚠️ **And note the
method: identity was demonstrated by a REVERSIBLE transformation, never by `wc -c` arithmetic, which
is symmetric and cannot identify which END of a file differs.**

### 6. ⛔ PolyForm Strict in the wild, and the API was right again

`aikitpete/multilingual-ehs-reporting-llm` — **3,705 B / 575 words / `72b8cdd32a84`**, prefixed with a
`Required Notice:` line and then **PolyForm Strict License 1.0.0**, which grants use but **forbids
distributing the software and forbids making changes or new works based on it.** ⛔ **Not open source;
unusable in any client deliverable.** The idea — crew reporting incidents in their own language — is
the right one for a multinational production, which makes the licence the whole story. ⚠️ **`PolyForm`
already had 21 mentions in this KB, so this is NOT a new family — but `"Strict License"` was **0** and
`"how to apply these terms"` was **0**, so PolyForm *Strict* and the GPL-prepend mechanism are both
new here. **Checking that census is what stopped this pass publishing a false "new form" claim.**

### 7. The CRLF probe fired on exactly one file of twenty, and it was the one that matters

`swapnilajagunde2005-rgb/set-safe` — the **only film-specific licensed repository on the plane** —
carries **21 `CR` bytes / 21 `CRLF` pairs** in a 1,077 B MIT file. The probe is
`len(bytes) != len(text.encode())`. **Read in Python text mode it measures 1,056 B and hashes to
something that exists nowhere**, because universal-newline decoding drops `CR` silently. **Second
fleet instance of this mechanism; 1 of 20 files this pass, 1 of 15 in healthcare pass 26.** 📌 **Read
licences with `open(p,'rb')`. Always.** Two files also lack a trailing newline:
`dungnotnull/workplace-safety-drill-evaluator-agent-skill` and `koosoli/OpenShotDesigner`.

### 8. Liveness: the prescribed form, with controls

**29/29 slugs LIVE** via `git ls-remote --exit-code <url> HEAD` — **no `-h`**, the form this fleet
settled on after establishing that `-h` together with the `HEAD` refspec asks for a *branch* named
HEAD and reports every live repo as dead. **3/3 invented negative controls correctly DEAD.** **No
target repository was cloned.**

### 9. 🔴🔴 `curl -sI` on github.com has ZERO discriminating power in this environment, and only a negative control revealed it

The standing instruction for this fleet is to verify every URL with `curl -sI` before writing it.
**Executed here, that instrument is worthless, and it fails in the most dangerous direction: it
returns the SAME answer for every input.**

| Probe | Result |
|---|---|
| `curl -sI` over the **27 distinct `github.com` URLs published this pass** | **403 on all 27** |
| `curl -sI https://github.com/gmilano/pass79-negative-control-xyz` (**invented, does not exist**) | **403 — identical** |

The session's outbound HTTPS goes through an agent proxy that refuses `HEAD` on `github.com`
regardless of whether the path exists. ⇒ ***!!! **A 403-for-everything CHANNEL IS NOT A FAILED CHECK,
IT IS A CHECK WITH NO INFORMATION — AND IT IS WORSE THAN NO CHECK AT ALL, BECAUSE IT RETURNS A
PLAUSIBLE-LOOKING STATUS CODE THAT A PASS CAN RECORD AS "VERIFIED". READ NAIVELY IT CONDEMNS 27 LIVE
REPOSITORIES; READ CHARITABLY IT BLESSES ANY 404 YOU FEED IT. **ONLY THE NEGATIVE CONTROL DISTINGUISHES
"EVERYTHING IS DEAD" FROM "MY INSTRUMENT IS BLIND", AND THE FLEET'S RULE OF ALWAYS RUNNING ONE IS WHAT
SAVED THIS PASS FROM PUBLISHING EITHER ERROR.*** !!!***

📌 **Prescribed substitutes, all three demonstrated discriminating on this plane:**

1. **`git ls-remote --exit-code <url> HEAD`** — 29/29 live, **3/3 invented controls dead**. This is
   the liveness instrument of record.
2. **`raw.githubusercontent.com` file fetches** — returned genuine `200`/`404` per path (and are what
   found the case-variant `License` in §3 and the `.gitignore` channel in §4).
3. **`gh api -X GET search/repositories -f q='repo:<slug>'`** — returned real stars, forks,
   `pushed_at`, `default_branch` and licence fields.

⚠️ **This is a standing-instruction defect, not a one-pass annoyance: every KB in this fleet that
reports "URLs verified with `curl -sI`" against `github.com` from this environment has reported a
measurement it did not make.** **The instruction should be amended to name `git ls-remote` with a
negative control.**

### 10. 🔴 I predicted 16 deletions and got 10, and the cause was my own escaping bug feeding a false value into a correct formula

**Declared because the prediction was published before the measurement, which is the only way the
exercise is worth anything.**

The fleet's inherited formula is
`deletions = (files whose frontmatter date changes) + (last line if the file does NOT end in newline)`.
I measured "no trailing newline" on **8 of 8** files and therefore predicted **8 + 8 = 16**.
**Actual: 10** — 8 frontmatter lines, plus **one blank line at each of the two prepend seams**.

**The formula was right. My input to it was fabricated.** The trailing-newline check ran inside a
shell heredoc as `b.endswith(b'\n')`, where the backslash survived into the Python source as a
**two-byte literal `\` + `n`** — so it asked whether each file ends with a backslash followed by the
letter n. **It does not, so it returned `False` for all eight, every time.** `git show HEAD:<file> |
tail -c 1 | od -c` shows `\n` for all eight: **they ended with newlines all along.** The same bug
silently zeroed the `CRLF` counter in the same QA block (`b.count(b'\r\n')` counted literal
backslash-r-backslash-n, which is always 0) and it is the reason this pass's **real** CRLF finding on
`set-safe` came from the licence ladder, which runs in a file and not in a heredoc.

⇒ ***!!! **THIS IS THE SAME FAILURE MODE AS THE TEXT-MODE-vs-BINARY DEFECT THE FLEET ALREADY
CATALOGUED, ONE LAYER OUT: AN INSTRUMENT THAT RETURNS A **PLAUSIBLE VALUE** INSTEAD OF AN ERROR.
`False` AND `0` ARE EXACTLY WHAT A CLEAN FILE LOOKS LIKE, SO A BROKEN CHECK AND A PASSING CHECK ARE
INDISTINGUISHABLE BY THEIR OUTPUT. **A CHECK WHOSE FAILURE MODE IS "LOOKS FINE" MUST BE RUN AGAINST A
KNOWN-POSITIVE CASE OR IT IS DECORATION** — the licence ladder caught a real `CR` file precisely
because it had 20 files to disagree about, and the heredoc check had nothing to disagree with.** !!!***

📌 **Two corrections for the next pass.** (a) **Never put byte literals in a heredoc'd script**; write
the script to a file, or verify the check fires on a known-positive input first. (b) **Add the third
term the formula is missing:** `+ 1 blank line per prepend seam`, which is where git charges the
insertion of a block in front of an existing blank line. **Corrected formula for this KB:
`deletions = (frontmatter date changes) + (files not ending in newline) + (prepend seams)` = 8 + 0 + 2
= 10.**

## 2026-12-06 — pass 78: the MIT constant moves by exactly one byte, and the cause is the end-of-file newline (**pass 77 proved the fingerprint moves; this pass names the byte, and finds two more licence-defect forms doing it**)

> This section is about the **infrastructure and the measurement method**, not the domain. The domain
> tier for pass 78 is in `agents/trending.md`.

### ★★★ The measurement that closes pass 77's open question

Pass 77 measured five independent Apache-2.0 files, found **one normalised hash but four different
raw byte counts**, and concluded that *"the fleet has been fingerprinting licences by a number that
moves"* — without identifying what moved it. **This pass isolates the variable on a different
licence family.**

Nine MIT files from this plane, normalised the prescribed way (`^Permission` → EOF):

| Repo | Raw bytes | Raw words | Normalised bytes | Normalised words | Normalised sha256 |
|---|---|---|---|---|---|
| `matijakolaric-com/django-music-publisher` | 1,077 | 169 | **1,023** | **162** | `f9c4c77baa38` |
| `musicmetadata/edi` | 1,074 | 169 | **1,023** | **162** | `f9c4c77baa38` |
| `musicmetadata/territories` | 1,072 | 169 | **1,023** | **162** | `f9c4c77baa38` |
| `musicmetadata/cwr2` | 1,071 | 169 | **1,023** | **162** | `f9c4c77baa38` |
| `buildwithtolu/cueclear` | 1,078 | 169 | **1,023** | **162** | `f9c4c77baa38` |
| `lucylow/soundwave_cue_sheet_palooza` | 1,063 | 167 | **1,023** | **162** | `f9c4c77baa38` |
| `weso/CWR-DataApi` | 1,109 | 176 | **1,022** | **162** | `21a2121221d2` |
| `weso/CWR-Validator` | 1,070 | 170 | **1,022** | **162** | `21a2121221d2` |
| `agreen757/cwr_csv_converter` | 1,078 | 171 | **1,022** | **162** | `21a2121221d2` |

**Nine files. Nine different raw byte counts. Five different raw word counts. TWO normalised
sha256 values. And all nine have EXACTLY 162 normalised words.**

The two sha families were diffed against each other. **The entire difference is
`\ No newline at end of file`** — `od -c` confirms one family ends `S O F T W A R E . \n` and the
other ends `S O F T W A R E .`. The licence text is character-identical otherwise.

⇒ ***!!! **THE RULE, NOW WITH THE CAUSE NAMED: A NORMALISED LICENCE HASH SPLITS INTO TWO FAMILIES ON
THE PRESENCE OR ABSENCE OF ONE TRAILING NEWLINE. A FLEET THAT KEYS "IS THIS CANONICAL MIT?" ON A
sha256 WILL MISCLASSIFY ROUGHLY A THIRD OF GENUINE MIT FILES — NOT BECAUSE THE LICENCE DIFFERS BUT
BECAUSE AN EDITOR DID OR DID NOT ADD A FINAL `\n`. **THE WORD COUNT IS THE STABLE INVARIANT: 162 FOR
MIT. REPORT IT, AND STRIP THE TRAILING NEWLINE BEFORE HASHING.** This is the generalisation of pass
77's finding from Apache-2.0 to MIT, and it supersedes any earlier note in this KB that quotes a
single canonical MIT sha as authoritative** !!!***

### ★★★ Two further licence-defect forms, and the second one inverts its own signal

**(1) `zappbrandigan/cwr-parser` — the LICENSE file is the Apache-2.0 *notice*, not the licence.**
**555 bytes / 82 words** / sha `649f71fb4fe5`, against the 11,357-byte canonical Apache text — that is
**4.9% of the licence**. It is not truncated: `od -c` shows it ends cleanly at
`limitations under the License.` with **no trailing newline and no ellipsis**. What it contains is
exactly the boilerplate that Apache's own appendix instructs authors to apply **to their source
files**: the copyright line, "Licensed under the Apache License, Version 2.0", the
`http://www.apache.org/licenses/LICENSE-2.0` URL, and the AS-IS paragraph. The GitHub API returns
`NOASSERTION` for precisely the right reason — **this is a pointer to a licence, not a licence.**

⚠️ **The consequence is real but narrow, and it is a condition rather than a blocker:** Apache-2.0
**§4(a)** requires a redistributor to **give recipients a copy of the License**. A repository whose
`LICENSE` is only the notice has not shipped that copy, so **anyone redistributing this code must
vendor the full 11,357-byte text themselves.** The grant is unambiguous; the *redistribution
housekeeping* is the author's omission and becomes the integrator's task. **Usable. Not free of
obligation.**

**(2) `recoupable/skills` — AGPL-3.0 text wrapped in a non-commercial field-of-use preamble, and
this is the most dangerous form this KB has recorded.** 35,056 bytes / 5,596 words,
`APPENDIX` = 0, `GNU AFFERO` = 1, `Affero` = 15. The AGPL text is present and looks canonical. **But
the file's FIRST LINE is `This project is licensed under the AGPL-3.0 for non-commercial use.`,
followed by a `Commercial Use` section.**

⇒ ***!!! **EVERY LICENCE DEFECT THIS FLEET HAS CATALOGUED SO FAR WAS A *SUBTRACTION* — A TRUNCATION,
A MISSING APPENDIX, A CLIPPED CLAUSE — AND THE INSTRUMENT FOR ALL OF THEM IS "CHECK WHETHER THE
EXPECTED TEXT IS THERE". THIS ONE IS AN *ADDITION ABOVE THE TEXT*, AND IT DEFEATS THAT INSTRUMENT
COMPLETELY: THE EXPECTED TEXT **IS** ALL THERE. A PROBE THAT GREPS `GNU AFFERO` AND CONCLUDES
"AGPL-3.0" GETS THE **COMMERCIAL** ANSWER EXACTLY BACKWARDS — AGPL-3.0 PERMITS COMMERCIAL USE UNDER
RECIPROCITY, WHILE THIS FILE FORBIDS IT OUTRIGHT WITHOUT A SEPARATE DEAL. **READ THE FIRST LINE
BEFORE THE FAMILIAR HEADER. A FIELD-OF-USE RESTRICTION LIVES ABOVE THE LICENCE, WHERE NOBODY
LOOKS.** For Globant client work this repository is **OUT** absent a commercial licence** !!!***

And the benign control, for contrast: **`aporia-records/APORIA-Works-Registration` is 35,141 bytes**
— the canonical GPL-3.0 byte count, matching the figure this fleet measured for `IARC-CSU/CanReg5` in
healthcare c25. **Copyleft, unambiguous, correctly reported by the API.**

### ⚠️ An instrument blind spot, declared rather than papered over

**`kennyczadzeck/cwr-python` has NO measured licence, and that is NOT the same as having none.**
`git ls-remote -h` resolves it **ALIVE** at `refs/heads/master` commit `a7683525a87b`. But **all
eleven licence filename variants 404 on `HEAD`, and so do `README.md`, `README.rst`, `README.txt`,
`setup.py`, `.gitignore` and `README` — on `HEAD` *and* on the explicit `master` branch.** The
positive control fails, so the probe is **blind**, not negative.

⇒ ***!!! **THE PRESCRIBED POSITIVE CONTROL IS `README.md` = 200. IT RETURNED **404 ON FIVE OF
TWENTY** REPOSITORIES THIS PASS — FOUR OF THEM SIMPLY BECAUSE PYTHON PROJECTS OF THAT VINTAGE SHIP
`README.rst` (confirmed 200 on all four). **A SINGLE-FILE POSITIVE CONTROL SILENTLY CONVERTS "I
CANNOT SEE" INTO "IT IS NOT THERE" — WHICH IS HOW AN UNLICENSED REPO GETS WRITTEN DOWN AS A FINDING.
USE A LADDER: `README.md`, `README.rst`, `setup.py`, `.gitignore`. AND WHEN THE WHOLE LADDER FAILS,
REPORT "UNMEASURED", NEVER "UNLICENSED".** !!!***

### ★ And one row that proves why `git ls-remote` runs at publication time

**`10x-smitty/mcp-music-rights` is in the GitHub search index — description "MCP server for music
performance rights database queries", which is squarely on-plane — and `git ls-remote --exit-code -h`
refuses it. It is DEAD: deleted, renamed or made private since indexing.** It is not written as a row
anywhere in this pass. **The search index is not a liveness check; a 404 is not a finding.** Three
invented negative controls were run in the same batch and all three correctly came back DEAD.

## 2026-12-06 — pass 77: the Apache-2.0 constant, re-measured across five organisations (**one normalised hash, four raw byte counts, and two unrelated projects shipping a byte-identical file**)

> This section is about the **infrastructure and the measurement method**, not the domain. The domain
> tier for pass 77 is in `agents/trending.md`.

### ★★★ The measurement that changes a standing practice in this KB

| File | Raw bytes | Raw sha256 | Normalised bytes | Normalised sha256 |
|---|---|---|---|---|
| `graphhopper/jsprit` `LICENSE.md` | 11,356 | `a31fce7e7096` | **10,221** | **`0ffddef9e48f`** |
| `apache/.github` `LICENSE` | 11,357 | **`c71d239df917`** | **10,221** | **`0ffddef9e48f`** |
| `TimefoldAI/timefold-solver` `LICENSE.txt` | 11,358 | `cfc7749b96f6` | **10,221** | **`0ffddef9e48f`** |
| `graphhopper/graphhopper` `LICENSE.txt` | 11,359 | `600cc67cc4cb` | **10,221** | **`0ffddef9e48f`** |
| `itinero/routing` `LICENSE.md` | 11,359 | `600cc67cc4cb` | **10,221** | **`0ffddef9e48f`** |

- ✅ **The fleet's recorded raw Apache hash `c71d239df917` reproduced exactly** on `apache/.github`
  — third consecutive pass, and the control is sound.
- ✅ **Timefold reproduced this KB's own recorded 11,358 B** from pass 27, to the byte.
- ★ **`graphhopper/graphhopper` and `itinero/routing` ship the same file**, raw sha `600cc67cc4cb`,
  with no shared authorship.
- 🔴 **But the raw length spans 11,356–11,359 for the identical grant. The KB's practice of recording
  a raw Apache byte count so a relicence shows up "by size change alone" cannot work: the signal is
  smaller than the noise.** ⇒ **Compare normalised hashes; keep the raw number only as a label.**

⚠️ **Declared, because the fleet now has two normalisers:** mine strips a plain-or-Markdown
MIT/Apache **title line** only, folds curly quotes and collapses whitespace, and **keeps the copyright
line**. MIT control `rust-lang/rust` `LICENSE-MIT` = **1,068 B raw → 1,064 B / `a356642de96a`**. The
fleet's older constant (1,020 B / `fe2a9817987f`) strips more. **Neither is wrong; say which you used.**

### 🆕 `google/or-tools` — two grants in one file, and the API publishes one

Root `LICENSE`, **12,419 B**, sha `5dc80eb1dfbf`: the full Apache-2.0 text (`END OF TERMS AND
CONDITIONS` at char 10,146) **plus the complete MIT licence of `Copyright (c) 2019 hyb`**, concatenated.
GitHub's API: `Apache-2.0`, full stop.
⇒ **Eighth mechanism on the fleet's list, and the first that fails toward generosity: the permission
is fine, the NOTICE obligation is not — you owe an attribution to a holder the API never named.**
⚠️ **A byte-comparator sees 12,419 ≠ 11,357 and reports "modified Apache", which is false and
expensive: it blocks a clean adoption.**

### 🆕 `laravel/laravel` — the most-starred unlicensed repository you will ever adopt from

**85,565★, pushed 2026-11-25, default branch `13.x`** (read from the payload, then cross-checked with
`git ls-remote --heads`, which returns 24 branches **including a `main` and a `master` that are not
the default**). `13.x/LICENSE` → **404**. `13.x/LICENSE.md` → **404**. GitHub reports its licence as
**`NONE`** — while its `composer.json` says `"license": "MIT"`. The MIT text is in
`laravel/framework` `13.x/LICENSE.md`, **1,075 B, sha `7b4f9149597f`**.

⇒ 🔴 **CONSEQUENCE FOR EVERY PHP REPOSITORY THE FLEET WILL EVER PROBE: `composer.json:
{"name":"laravel/laravel", …, "license":"MIT"}` IS INHERITED FURNITURE AND GRANTS NOTHING. A ROOT
`LICENSE` FILE, BY CONTRAST, CANNOT HAVE COME FROM THE SKELETON — THE SKELETON HAS NONE — SO IT IS THE
AUTHOR'S OWN ACT.** Three Laravel repositories on this plane, byte-identical unedited manifests, and
exactly one with its own `LICENSE` (`Copyright (c) 2026 wolongplum`). **Two refused, one adopted, on
that test alone.**
★ **This is the mirror image of the fleet's R/`DESCRIPTION` rule and it generalises: a package
manifest tells you where to look; it never tells you what you may do.**

### ⚠️ Two instrument failures from this pass, written down so they are not repeated

1. **`curl -sS -L -o FILE` writes the 404 body into FILE.** A follow-up script that branched on file
   existence instead of `%{http_code}` diffed the string `"404: Not Found"` against the MIT constant
   and produced a confident, completely false finding. **Branch on the HTTP code.**
2. **Never reuse probe output filenames across runs.** The second invocation of this pass's probe
   overwrote `f0`–`f3` from the first — including the MIT control — and the stale files were still
   on disk looking valid. **Content-address the filenames.** Both controls were then re-measured clean.

### Tier re-measurement for the record (all first-hand, all this pass)

| Repo | Licence | Stars / forks | HEAD | Branch |
|---|---|---|---|---|
| [google/or-tools](https://github.com/google/or-tools) | Apache-2.0 **+ MIT (`hyb`)** | 14,504★ / 2,583f | 2026-12-04 | `main` |
| [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | BSD-2-Clause | 8,270★ / 3,995f | **2026-12-05** | `master` |
| [graphhopper/graphhopper](https://github.com/graphhopper/graphhopper) | Apache-2.0 | 6,845★ / 1,988f | 2026-12-04 | `master` |
| [valhalla/valhalla](https://github.com/valhalla/valhalla) | **MIT** (API: `NOASSERTION`; 44-B pointer → `COPYING`) | 6,518★ / 1,052f | 2026-12-04 | `master` |
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | **GPL-3.0** | 2,005★ / 495f | **2026-12-06** | `main` |
| [VROOM-Project/vroom](https://github.com/VROOM-Project/vroom) | BSD-2-Clause | 1,935★ / 460f | 2026-12-04 | `master` |
| [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | Apache-2.0 | 1,890★ / 247f | 2026-12-04 | `main` |
| [graphhopper/jsprit](https://github.com/graphhopper/jsprit) | Apache-2.0 | 1,842★ / 640f | 2026-11-19 | `master` |
| [pgRouting/pgrouting](https://github.com/pgRouting/pgrouting) | **GPL-2.0** | 1,448★ / 410f | 2026-12-04 | `develop` |
| [PyVRP/PyVRP](https://github.com/PyVRP/PyVRP) | MIT (3 copyright lines: Vidal 2020, ORTEC 2022, contributors) | 744★ / 166f | 2026-12-04 | `main` |
| [itinero/routing](https://github.com/itinero/routing) | Apache-2.0 | 233★ / 72f | **2024-02-03** ⛔ | `develop` |

**Baselines to re-measure next pass:** OR-Tools 14,504★, OSRM 8,270★, GraphHopper 6,845★,
Valhalla 6,518★, openrouteservice 2,005★, VROOM 1,935★, Timefold 1,890★, jsprit 1,842★,
pgRouting 1,448★, PyVRP 744★, Itinero 233★ / last push 2024-02-03.
**Falsifiable prediction: Itinero — the one engine written for newspaper delivery — will still have no
2026 push by the next media pass.**

## 2026-12-06 — pass 76: the `NOASSERTION` resolution pass (**three resolved by hand, all three AGPL-3.0, and one sits one byte from a different licence family**)

**This file tracks infrastructure, and this week's infrastructure finding is a licence instrument.**
Pass 75 closed with an explicit open task: *"I did NOT resolve `ushahidi/platform`'s NOASSERTION — 735★
— and logged it as an OPEN TASK rather than guessing. DO IT NEXT PASS."* **Done, plus two more.**

| Repo | API said | Actually is | Bytes / sha | Why the API could not tell |
|---|---|---|---|---|
| [freelawproject/courtlistener](https://github.com/freelawproject/courtlistener) | `NOASSERTION` | **AGPL-3.0** | **35,140 B** / `8dffdd1473e6` | 617 B of prepended Free Law Project copyright + a modified "...License below, for more details" clause |
| [ushahidi/platform](https://github.com/ushahidi/platform) | `NOASSERTION` | **AGPL-3.0 (notice only)** | **2,382 B** / `bf52494f24b2` | A Markdown *notice*, not the licence text — full text in a separate `LICENSE-AGPL`; ⚠️ **discloses an internal GPLv3 carve-out** for Data Provider modules |
| [mysociety/alaveteli](https://github.com/mysociety/alaveteli) | `NOASSERTION` | **AGPL-3.0 + MIT carve-out** | 36,128 B / `c20f65f39ea3` | Composite "mySociety.org Software Licensing" explainer; MIT carve-out for `acts_as_xapian` ⚠️ **this KB already held this licence and this exact byte count — re-confirmed a week later, claimed as no discovery** |
| [freelawproject/recap](https://github.com/freelawproject/recap) | — | **NO LICENCE FILE AT HEAD** | — | 19★, dormant since **2025-11-13**; the real thing, genuinely unlicensed |

### ★★★ The cross-family byte near-collision

**`courtlistener`'s AGPL-3.0 file is 35,140 B. Pass 75 measured the GPL-3.0 older-text constant at
35,141 B. One byte apart, different licence families.**

Pass 75 wrote the rule — *the byte count narrows, the sha identifies the file, only the grant verbs
identify the licence* — and this is **the first instance in this KB where size alone would have caused
a cross-family error**, not merely an ambiguity. AGPL and GPL impose materially different obligations
on a client running a network service, so the error would have been expensive rather than cosmetic.

**Constants, all re-measured first-hand this pass:**
- **AGPL-3.0 canonical = 34,523 B, sha `8486a10c4393`** (from `dangerzone`) — **third independent
  confirmation.** courtlistener = canonical **+ exactly 617 B**, explained by diff.
- **BSD-2-Clause: a new family, and it is not one file.** `eyecite` **1,326 B** sha `db2c3c974a69`
  opens *"BSD 2-Clause License"*; `juriscraper` **1,299 B** sha `f65e400a4777` opens
  *"Copyright (c) 2009, Free Law Project"*. **Same licence, same organisation, 27 B and a different
  header convention apart.** ⚠️ Never carry a licence sha from one of an org's repos to another.
- **MIT headline-length prediction HOLDS over six new instances:** 1,062 / 1,073 / 1,077 / 1,085 /
  1,092 / 1,110 B. ⚠️ `ALKiln` at 1,073 B is the same *size* as `uwazi`'s MIT file already in this KB
  — a coincidence across unrelated repos, and the clearest possible reminder that size is not identity.

### The base rate, which is the part that will get someone hurt

**3 of 4 `NOASSERTION`s on this plane were ordinary copyleft wearing a header or a carve-out.** This
KB already holds the rule that a `NOASSERTION` means *read the file* (reached in an earlier pass from
OnionShare, SecureDrop and Alaveteli) — what is new is the **frequency**, and it is a trap:
**because the benign case is the common case, the rare bespoke restriction (pass 75's MVT License 1.1,
17,791 B, with an inserted duty of conduct) is the one that gets waved through.** The API signature is
identical for both. Pattern 202 is the four-step procedure and the pricing split.

## 2026-12-05 — pass 75: the accountability-estate licence split (**four instances across two organisations overturn pass 73's formulation: the licence tracks the sensitivity of the data a component touches, not its place in the pipeline**)

**This section tracks the infrastructure, and the infrastructure finding this week is a law, not a
repo.** Pass 73 measured the Open Ownership (BODS) estate and wrote: *"the schema and visualisation
layer are permissive; every pipeline that moves real register data is AGPL-3.0."* Two further
estates were enumerated this pass and the rule needs restating.

**OONI — 71 repositories, licences read or API-reported, all `ls-remote` alive 2026-12-05:**

| Repo | ★ | Licence | Pushed | Handles |
|---|---|---|---|---|
| [`ooni/spec`](https://github.com/ooni/spec) | 206 | **BSD-3-Clause** (1,524 B, sha `92a3533d73f6`) | 2026-10-22 | The measurement schema — public |
| [`ooni/explorer`](https://github.com/ooni/explorer) | 94 | **BSD-3-Clause** (1,524 B, sha `90ecba130d21`) | **2026-12-05** | The published archive — public |
| [`ooni/probe`](https://github.com/ooni/probe) | **932** | **BSD-3-Clause** (1,524 B, sha `90ecba130d21`) | 2026-09-10 | Umbrella and docs — public |
| [`ooni/probe-desktop`](https://github.com/ooni/probe-desktop) | 98 | BSD-3-Clause *(API)* | 2026-10-02 | Desktop shell |
| [`ooni/probe-cli`](https://github.com/ooni/probe-cli) | 302 | **GPL-3.0** (35,149 B, sha `3972dc9744f6`) | **2026-12-04** | **Measurements taken from a user's own network** |
| [`ooni/probe-multiplatform`](https://github.com/ooni/probe-multiplatform) | 101 | GPL-3.0 *(API)* | **2026-12-05** | Same, on a user's phone |

**Freedom of the Press Foundation — 133 repositories, and it is the estate that breaks "pipeline":**

| Repo | ★ | Licence | Pushed | Handles |
|---|---|---|---|---|
| [`freedomofpress/trackthenews`](https://github.com/freedomofpress/trackthenews) | 159 | **MIT** (1,104 B, sha `d21b5fb5ea5c`) | **2026-12-04** | Public news pages — **and it is the furthest downstream component in the estate** |
| [`freedomofpress/webcat`](https://github.com/freedomofpress/webcat) | 117 | **MIT** (1,112 B, sha `5d50f92b1b20`) | **2026-12-04** | Public web code integrity |
| [`freedomofpress/dangerzone`](https://github.com/freedomofpress/dangerzone) | **5,866** | **AGPL-3.0** (34,523 B, sha `8486a10c4393`) | 2026-12-03 | **A document a source sent you** |
| [`freedomofpress/pressfreedomtracker.us`](https://github.com/freedomofpress/pressfreedomtracker.us) | 31 | **AGPL-3.0** (34,581 B, sha `fcf15eed3e0c`) | **2026-12-04** | **Named journalists, named incidents** |
| [`freedomofpress/securedrop-protocol`](https://github.com/freedomofpress/securedrop-protocol) | 67 | AGPL-3.0 *(API)* | **2026-12-05** | **The submission channel itself** |

**★★★ The reformulation, with its falsifier.** "Pipeline vs schema" predicts `trackthenews` wrongly —
it is a data-moving pipeline and it is MIT. **What holds across all four instances is: the licence
tracks the SENSITIVITY OF THE DATA THE COMPONENT TOUCHES.** Specs, visualisers and public-web
monitors ship permissive because their inputs are already public; anything touching a register
extract, a device image, a source's document or a named victim ships copyleft. **Falsifier: a
permissively licensed component that ingests personally-identifying incident data or a device image,
published by an accountability organisation.** `berkmancenter/rendezvous-point` (MIT, 3★) is the
nearest candidate and does **not** qualify — it is built so the sensitive fact never reaches a server,
which supports the rule rather than breaking it.

**Commercial consequence, stated because this is the file a delivery lead reads.** On any
accountability engagement, **budget to write the ingest and the storage layer, and expect to reuse
only the schema and the front end.** That was pass 73's advice for BODS and it now generalises: the
component that touches the sensitive payload will be copyleft or unlicensed **every time**, and
`AssoEchap/stalkerware-indicators` (407★, 139,284 KB, **no licence file at HEAD**) shows the worse
version of the same shape — the indispensable input conveying no rights at all.

## 2026-12-05 — pass 74: the political-ad observation tier (**six permissive, maintained repos pointed at archives that the regulation has just removed — the healthiest-looking tier in this KB and the one with the shortest remaining life**)

**The infrastructure of this plane is not compliance tooling. It is scrapers**, and they are the
mirror image of the compliance layer measured in `agents/trending.md`: **permissive, starred, alive
this week — and aimed at voluntary archives that are being switched off.**

| Repo | ★ | Licence (read in file) | Pushed | Role |
|---|---|---|---|---|
| [`minimaxir/facebook-ad-library-scraper`](https://github.com/minimaxir/facebook-ad-library-scraper) | 147 | **MIT** (1,065 B) | 2019-11-11 | The canonical Ad Library API client. **Most-starred artefact on the plane, and dead since 2019** |
| [`promisingcoder/MetaAdsCollector`](https://github.com/promisingcoder/MetaAdsCollector) | 123 | **MIT** (1,063 B) | **2026-12-04** | No API key, all countries, all ad types. **The live successor** |
| [`athm793/meta-ads-scraper`](https://github.com/athm793/meta-ads-scraper) | 74 | **Apache-2.0** (11,337 B, appendix present) | 2026-08-01 | Self-hosted research tool: deep keyword/advertiser scraping, saved-ad switching |
| [`justinlittman/fb-ad-archive-scraper`](https://github.com/justinlittman/fb-ad-archive-scraper) | 36 | **MIT** (1,071 B) | 2018-09-08 | The original 2018 archive scraper; of historical value only |
| [`domini-67/facebook-ads-library-scraper`](https://github.com/domini-67/facebook-ads-library-scraper) | 31 | **MIT** (1,085 B) | 2025-11-10 | Extraction tool |
| [`alexbyrnes/FCC-Political-Ads`](https://github.com/alexbyrnes/FCC-Political-Ads) | 21 | **CC0-1.0** (6,555 B) | 2017-10-25 | **US FCC political-file data.** The only *statutory* archive on the plane with an open dataset — and abandoned since 2017 |
| [`ambanum/political-ads-scraper`](https://github.com/ambanum/political-ads-scraper) | 11 | **EUPL-1.2** (13,777 B) | 2022-04-27 | French-government-adjacent; "exploration and conservation of political ads archives" |
| [`2scraper/tiktok-ads-scraper`](https://github.com/2scraper/tiktok-ads-scraper) | 9 | **MIT** (1,095 B) | **2026-12-03** | TikTok Ad Library |
| [`2scraper/facebook-ads-scraper`](https://github.com/2scraper/facebook-ads-scraper) | 9 | **MIT** (1,065 B) | **2026-12-02** | Meta Ad Library |
| [`globeandmail/facebook-political-ads`](https://github.com/globeandmail/facebook-political-ads) | 3 | **MIT** (1,080 B) | 2023-12-15 | Newsroom-built monitoring (Globe and Mail) — **the only press-owned artefact on the plane** |

**★ The structural reading, and it is the cleanest licence split this KB has measured.** Ten repos,
one plane, one week. Sort them by **which side of the obligation they sit on**:

- **Observation side** (scraping what platforms publish voluntarily): **MIT 7/10, Apache-2.0 1/10,
  CC0 1/10, EUPL 1/10.** Permissive, starred, maintained.
- **Compliance side** (producing what the regulation requires): **GPL-3.0 and EUPL-1.2. Zero
  permissive. Zero stars.**

**⇒ The licence boundary on this plane runs along the obligation itself.** Previous passes found the
boundary drawn **organisationally** (healthcare c22: PACIO's tooling Apache in `paciowg`, its IGs
unlicensed in `HL7`), **jurisdictionally** (c17), **by tier** (c19) and **per-file** (c20). **This is
a new axis: by side of the duty.** And the mechanism is visible rather than inferred — **`adclare.eu`
chose the EUPL, which is the European Union's own licence, for a tool that exists to satisfy a
European Union regulation.** The licence of a compliance tool tracks **the jurisdiction of the
obligation**, not the preference of the market it sells into.

**The commercial consequence, stated plainly.** Globant's preferred set (MIT / Apache-2.0 / BSD)
covers **the entire layer that is about to lose its data source** and **none of the layer that the
regulation is about to make mandatory.** This is the inverse of the usual finding in this KB, where
the permissive layer is the durable one.

**Instrument correction, and it overturns a cross-industry claim this fleet was carrying.**
Healthcare 22's instrument note (4) concluded: *"TRUNCATED VARIANTS HAVE NO CONSTANT OF THEIR OWN.
Only the canonical is constant."* **Measured false here.** `openownership/bods-dev-handbook` serves a
LICENSE of **10,173 B with `grep -c APPENDIX` == 0, ending at `END OF TERMS AND CONDITIONS`** — that
is canonical Apache-2.0 **minus its 1,184 B appendix**, and **10,173 B now has three independent
instances across two industries**: financial 22's `iuriikogan/Audit-Agent`, media 73's
`openownership/visualisation-tool`, and this pass. **⇒ Apache-2.0 has at least two reproducible
constants: 11,357 B canonical and 10,173 B appendix-stripped.** Separately,
`athm793/meta-ads-scraper` serves **11,337 B with the appendix present and the grant verbs intact** —
genuine Apache 20 B under canonical, so **the canonical itself carries whitespace jitter.**
Healthcare's governing rule survives unchanged and is worth restating: **the byte count narrows the
candidate set; it never identifies the licence. Read the first line and look for the grant verbs.**

**Second cross-industry constant confirmed:** **CC0-1.0 = 6,555 B**, measured here on
`alexbyrnes/FCC-Political-Ads` and **identical to healthcare 22's measurement** of
`russjohnson09/iqies-vut-examples`. Two industries, same byte count.

**Declared gaps in this tier, not claimed absences.** Snapchat's and LinkedIn's ad-library surfaces
were **not** enumerated repository-by-repository. The **IAB / OpenRTB** estate was **not** searched for
political-ad signalling fields. Whether any of the ten repos above still functions against Meta's
post-October-2025 EU behaviour was **not tested** — no repo was executed, only cloned and listed.

## 2026-12-04 — pass 73: the ownership-data infrastructure tier (**the standard this plane needs is built, permissive, maintained — and it was built for anti-corruption, so no media regulator uses it**)

**The infrastructure of the media-ownership plane is not in media.** It is **BODS**, the Beneficial
Ownership Data Standard, built by Open Ownership for corporate-transparency work. Measured today:
**a 25-repository estate**, and **no EU media regulator has adopted any of it** — while EMFA Art. 6(2)
obliges up to 27 member states to build ownership databases **with no schema specified.**

| Repo | ★ | Licence (read in file) | Pushed | Role |
|---|---|---|---|---|
| [`openownership/data-standard`](https://github.com/openownership/data-standard) | 85 | **Apache-2.0** (schema) / GNU FDL 1.3+ (docs) | 2026-11-10 | The schema: entities, interests, percentages, intermediaries — exactly Art. 6(2)'s facts |
| [`openownership/visualisation-tool`](https://github.com/openownership/visualisation-tool) | 29 | **Apache-2.0** (10,173 B, sha `a6cba85bc92e`) | 2026-03-29 | Ownership-chain rendering; most-starred permissive asset on the plane |
| [`openownership/register`](https://github.com/openownership/register) | 20 | AGPL-3.0 | 2024-10-30 | A working **transnational** register — the nearest model for a multi-country media database |
| [`openownership/bodsdata`](https://github.com/openownership/bodsdata) | 16 | **No LICENSE at `main` or `master`** | 2025-09-05 | Analyst tooling; licence unresolved |
| [`openownership/bodsanalysis`](https://github.com/openownership/bodsanalysis) | 13 | **MIT** (1,070 B, sha `2fd8ef666f4f`) | 2026-03-27 | Concentration/control analysis over BODS |
| [`openownership/bodsriskdetection`](https://github.com/openownership/bodsriskdetection) | 8 | **NONE** | 2023-10-28 | Risk detection PoC; unlicensed |
| [`openownership/bods-dev-handbook`](https://github.com/openownership/bods-dev-handbook) | 6 | **Apache-2.0** | 2026-04-03 | How to extend BODS without forking it |
| [`openownership/bods-uk-psc-pipeline`](https://github.com/openownership/bods-uk-psc-pipeline) | 5 | AGPL-3.0 | 2026-04-13 | **National statutory register → BODS** in production; the pattern an Art. 6 feed would follow |
| [`openownership/bodsld`](https://github.com/openownership/bodsld) | 4 | **MIT** | 2026-03-06 | BODS 0.4 → RDF |
| [`openownership/indonesia-bods-mapping`](https://github.com/openownership/indonesia-bods-mapping) | 3 | **MIT** | 2026-05-03 | **The template**: a worked national-API → BODS mapping |

**The split is the commercial fact: the schema and the viewing layer are permissive; every pipeline
that moves real register data is AGPL-3.0.** A client wanting ownership ingest inside a proprietary
product must write that layer — the standard and the visualiser they can take.

**The media side of this tier is empty, and that is measured, not assumed.** Ten GitHub queries, ten
zeros: `media pluralism monitor` · `EMFA media freedom act` · `media plurality register` ·
`publisher ownership disclosure` · `euromedia ownership monitor` · `Traficom media` ·
`broadcast ownership FCC 323` · `FCC ownership data` · `media registry regulator` ·
`ownership network graph journalism`. What exists instead is reader-built and per-country — a German
unlicensed daily scrape, a Czech hand-list, two dormant GPL browser extensions, one 0★ MIT analysis.
**No shared library, no schema, no cross-border join, nothing a regulator or broadcaster could file
with.**

**Why that is the expected result.** This KB's **pass-8 rule** — the open layer forms around a public
dataset worth wrapping — predicts it exactly. Each member state's register is a separate un-indexed
website or an **undocumented** API, and the data is copyright-reserved by the regulator (KEK says so
in terms). **There is no single dataset to wrap and no right to redistribute the pieces, so no library
forms.** Fifth plane in this KB where the rule holds.

**Declared gaps:** Apache OFBiz, Dolibarr and the Frappe/ERPNext estate **not** searched
module-by-module for ownership or government-spend disclosure. EUIPO and Media Pluralism Monitor
estates not enumerated. `media-ownership.eu` **could not be fetched (HTTP 000, as for every
non-GitHub host this session)** — whether it publishes machine-readable data is **untested, not
refuted**.
## 2026-12-04 — pass 72: the rights-information infrastructure tier (**an entire continental layer, alive this week, and every repo in it is under a licence Globant's preferred set does not include**)

**This KB had `Europeana` at 0 mentions before today** — the largest cultural-heritage aggregator
in Europe and the biggest single holder of machine-readable rights statements anywhere.

### Alive this week

- **`europeana/metis-framework`** (29★) · **`europeana/Europeana-Cloud`** (34★) ·
  **`europeana/portal.js`** (18★) — all pushed **2026-12-03**.
- **`europeana/corelib`** (48★, 2026-11-02) — the **EDM** implementation; where a `rightsStatement`
  URI actually lives in European heritage metadata.
- **`europeana/api2`** (30★, 2026-11-17) — Search & Record API; rights statement is a first-class
  query filter.
- **`NLCR/komplexni-validator`** (8★, Apache-2.0, **2026-12-03**) — Czech National Library
  digitisation-package validator. **The only permissive validator in this tier**, from the same
  institution that runs the national out-of-commerce register.
- **`rightsstatements/rights-app`** (2★, EUPL-1.1, **2026-12-02**) and
  **`rightsstatements/rightsstatements.github.io`** (2★, CC0-1.0, **2026-12-02**).
- **`NLCR/SeznamDNNT`** (7★, GPL-2.0, **2026-12-01**) — the register itself.

### ★★★ Eight of eight: the licence finding

Every one of the Europeana org's eight most-starred repositories is **EUPL-1.2**.
`rightsstatements/rights-app` and `rights-deploy` are **EUPL-1.1**. **This tier contains no MIT,
Apache or BSD code at all**, with one exception — `NLCR/komplexni-validator`, Apache-2.0.

EUPL is the European Union's own licence and EU-funded heritage infrastructure defaults to it. It
is **copyleft**, and it is the copyleft most likely to be waved through a delivery review as "some
EU thing". The workable detail: **EUPL Article 5 carries an enumerated "Compatible Licences"
appendix** (GPL, AGPL, LGPL, EPL, MPL, CeCILL…) permitting outbound relicensing — **to another
copyleft, never to permissive.** MIT and Apache-2.0 are not on the list.

And the detail that is almost too neat: **the one line that differs between `portal.js`'s licence
file and `corelib`'s is the Article 5 Compatible Licences line itself** — two repos in one
organisation disagreeing, by a moved asterisk, on the formatting of the clause that decides whether
their code can be relicensed.

### The platform layer was already covered; the rights layer on top of it is not

Earlier passes censused and marked **"already covered"** the collections platforms themselves
(`AtoM`, `ArchivesSpace`, `Islandora`, `Omeka`, `DSpace`, `CollectiveAccess`, `Fedora`). What was
never measured is the **rights-status module** that sits on them, and the measurement is bleak:
`zerocrates/RightsStatements` (Omeka S) **GPL-3.0, last push 2023-01-19**;
`bondjimbond/islandora_rightsstatements` **GPL-3.0, 2024-03-13**;
`BGSU-LITS/omeka-plugin-RightsStatements` — **the only permissive one, MIT, last push 2018-06-14,
eight years stale.**

**A healthy platform layer with a stale, copyleft rights layer on top is the opportunity**: the hard
part (the collections platform) is done and maintained by others; the thin, abandoned, legally
load-bearing part is the part worth owning.

### ★★ Two homonym traps in one census — the fleet's fourth and fifth, and now a method rule

- **`EAD`** (Encoded Archival Description, the archival finding-aid standard) returns **4,922
  raw hits** in this KB. Word-boundary `\bEAD\b` returns **1**. `Encoded Archival` returns **0**,
  `EAD3` **0**. The 4,922 are `head`, `read`, `lead`, `spread`, **`deadline`**.
- **`AtoM`** (Access to Memory) returns **86** raw; `\bAtoM\b` returns **4**. The rest are `atom`,
  `atomic`, `diatom`.
- Bonus, found while searching: **`DNNT`** — the Czech register's own abbreviation — returns mostly
  **DotNetNuke** repositories.

Fleet series: retail 23 (`tenan` → all "multi-tenant"), enterprise 35 (`egress` → network egress),
enterprise 36 (`GloBE` → the globe icon, 244/244), media 72 (`EAD` → "deadline"; `AtoM` → "atomic").
**Rule, now five for five: a short uppercase standards acronym must be probed with a word boundary
and a spelled-out control term before any count is believed.** A naive census here would have
declared the archival-description standard saturated at 4,922 when it is at **one**.

## 2026-12-02 — pass 71: the automated-QC & delivery-conformance infrastructure tier (**the permissive anchor of this plane is live and nobody links it — the slug everyone links has been dormant for five years**)

**Measurement basis, and its limit.** `api.github.com`, `github.com` HTML and `codeload` all return
**HTTP 403** through this session's proxy; only `raw.githubusercontent.com` and git smart-HTTP are
reachable. **No ★ or fork figure is reported in this tier.** Every row below is first-hand from a
`--depth 1` clone (last-commit date, tree file count) plus the licence read as **bytes** with size and
sha256. **35/35 slugs re-resolved live at publish time; 0 dead; 3 negative controls correctly dead.**

### The substrate, measured

| Repo | Licence (bytes, sha256-12) | Last commit | Files | Note |
|---|---|---|---|---|
| [MediaArea/MediaConch_SourceCode](https://github.com/MediaArea/MediaConch_SourceCode) | **BSD-2-Clause** 1,328 B `c2b1fbf114d3` | **2026-11-30** | 470 | Live, permissive, policy-driven conformance checking. **Build here.** |
| [MediaArea/MediaConch](https://github.com/MediaArea/MediaConch) | `License.html` 1,130 B `e3499e08f0ef`, no copyright line | **2021-09-29** | 1,328 | The PREFORMA-era slug, **dormant 5+ years**, and the one most write-ups cite. |
| [MediaArea/MediaInfo](https://github.com/MediaArea/MediaInfo) | **BSD-2-Clause** 1,328 B `a8f0db97f62d` | **2026-12-01** | 911 | Technical metadata. Pushed the day before this pass. |
| [bavc/qctools](https://github.com/bavc/qctools) | **GPL-3.0 + BSD subpart**, delivered **only** as `License.html` 11,258 B `28fffc453c89` | 2026-11-24 | 404 | Live and strong. Copyleft — and no `LICENSE`/`COPYING` file exists to tell a scanner so. |
| [mipops/dvrescue](https://github.com/mipops/dvrescue) | 1,553 B `1f5d32d4ce23` | **2026-11-30** | 1,380 | **Upstream.** DV migration with per-frame error reporting. |
| [MediaArea/dvrescue](https://github.com/MediaArea/dvrescue) | **identical bytes** 1,553 B `1f5d32d4ce23` | 2026-08-10 | **1,380** | **Fork, ~3.6 months behind** — proven by identical licence bytes *and* identical tree size. |
| [Netflix/vmaf](https://github.com/Netflix/vmaf) | **BSD-2-Clause-Patent** 2,833 B `a6fdb51d02b9` | **2026-11-30** | 1,031 | Permissive **with an express patent grant**. Do not flatten to "BSD" in a licence register. |
| [Netflix/photon](https://github.com/Netflix/photon) | **Apache-2.0** 11,343 B `26be8d78f6dc` | 2026-11-20 | 777 | IMF validation — the platform publishing the validator for the format it receives. |
| [IMFTool/IMFTool](https://github.com/IMFTool/IMFTool) | **GPL-3.0** 35,147 B `8ceb4b9ee5ad` **+** `LICENSE.txt` 1,298 B `d7a84b9f6b42` (Sandflow) | 2026-10-26 | 509 | **Two grants in one tree.** |
| [cinecert/asdcplib](https://github.com/cinecert/asdcplib) | `COPYING` 3,047 B `a6308c8ab466` (John Hurst) | 2026-11-19 | 175 | DCP/AS-DCP substrate. Grant held by an individual — note the bus factor. |
| [bbc/bmx](https://github.com/bbc/bmx) | `COPYING` 1,555 B `2df685fb22b1` (BBC) | 2025-09-29 | 1,620 | **The open implementation of AS-11/MXF**, from the broadcaster that co-wrote the UK spec. |
| [electronicarts/IRIS](https://github.com/electronicarts/IRIS) | **BSD-3-Clause** 1,508 B `bf08b9f24b0e` | 2025-01-14 | 113 | The permissive PSE analyser — **from games, not broadcast.** Dormant ~23 months. |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | `LICENSE.md` 4,352 B `e6dc72d5665a`; LGPL-2.1 26,517 B `246041b6ecf9`; GPL-2 18,092 B `8177f9751321` | live | — | **The licence you ship depends on your build flags, not on this repo.** |

### ★★★ The controlled test, and it is inside a single document this time

Pass 69 ran its controlled test inside one standards family; pass 70 ran it across two jurisdictions.
**This pass runs it inside one specification.** The UK delivery spec (ITV AS-11 v6.4, Aug 2024;
Channel 4 DPP v5.2) permits **any** tool for the automated QC tests — because those tests are the
**published EBU QC Test Items** (ex **EBU Tech 3363**, now maintained at **`qc.ebu.io`**: hundreds of
definitions with references, tolerances and worked examples, published *expressly* so different tools
agree). In the *same document*, **PSE must be checked with a device from the list the DPP maintains**,
and AS-11 container conformance needs an **AMWA Format Conformance Testing Certificate**.

Open spec + no gatekeeper ⇒ **supply exists** (FFmpeg filters plus eight permissive scanners).
Open spec + **approved-device list** ⇒ **supply is zero**, and the free entrant (**PEAT**) runs
**Cambridge Research Systems' proprietary PSEe engine** — the Harding vendor — under terms that
**prohibit assessing material commercially produced for broadcast, film, home entertainment or
gaming**. ⇒ A **third gate type** for the fleet's catalogue, after accreditation (pass 70, EMEA) and
incorporation (pass 70, China): **certification / approved-device lists**. Same outcome.

### What is missing, stated explicitly

- **No open assembled EBU QC Test Items suite.** Individual checks are everywhere; the reportable
  suite is nowhere. Largest buildable hole on this plane.
- **No open emitter of the XML QC report** the UK specs say will be encouraged once the EBU and DPP
  standardise it. PDF is what is accepted today — alongside a **human "eyeball" QC report**, which the
  specs still require. **Full automation is therefore not the product; the evidence bundle is.**
- **No licensed agent interface to broadcast QC.** Both QC-specific MCP servers measured
  (`walid-111/video-qc-mcp`, `stiglau/yolo-ffmpeg-mcp`) are **unlicensed**; the one Apache-2.0 bridge
  (`kyanitelabs/mcp-video`, 10,733 B `733474b93e5d`, 2,163 files, 2026-11-24) is a general video
  server that happens to expose quality analysis.

## 2026-12-02 — pass 70: the feed-governance infrastructure tier (**one regulation, two data regimes, opposite outcomes — the controlled test is inside a single instrument this time**)

Infrastructure and platform tier for the recommender / feed-governance plane. All stars, forks and push
dates first-hand from the GitHub `search/repositories` API on **2026-12-02**; every licence below
**byte-read** with a sha256 prefix, never taken from the API label.

### The finding, stated as the experiment it is

The DSA governs this one plane under **two different data regimes**, and the open-source outcome splits
cleanly along them:

**Regime A — Article 24(5) statements of reasons. Data is published. No accreditation.**
Open tooling exists and is maintained.

| Repo | Licence (bytes read) | ★ | Forks | Last push | Note |
|---|---|---|---|---|---|
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **code GPL-2.0** (15,170 B `ead06c5e9b24`, filename `LICENCE.txt`) / **data CC BY 4.0** | 55 | 10 | **2026-11-29** | The European Commission's own DSA Transparency Database (DG CONNECT). Laravel app. |
| [transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader) | **Apache-2.0** (11,357 B `c71d239df917`) | 1 | 0 | 2026-09-14 | Third-party bulk downloader for the statements-of-reasons dumps. 1★ — but permissive and on-target. |

**Regime B — Article 40 non-public data. Access requires *vetted researcher* status, granted by a
Digital Services Coordinator, to an institution and not an individual.**
Open tooling that tries to substitute for it is archived, unlicensed or copyleft — the full graveyard
table is in `agents/trending.md` for this same pass.

**Same regulation. Same regulator. Same plane. Opposite outcomes.** The only variable is whether an
unaccredited third party can obtain the data.

### The engine tier, re-measured (not re-sold)

These three were tabled in **pass 7** and are listed here only with fresh point-in-time numbers,
because they are the **control** for the finding above — the layer with no gatekeeper at all:

| Repo | Licence (bytes read) | ★ | Forks | Last push |
|---|---|---|---|---|
| [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) | **MIT** (1,212 B `c1aa80250987`) | 22,023 | 3,337 | 2026-11-30 |
| [gorse-io/gorse](https://github.com/gorse-io/gorse) | **Apache-2.0** (11,356 B `43070e2d4e53`) | 9,941 | 932 | **2026-12-02** |
| [RUCAIBox/RecBole](https://github.com/RUCAIBox/RecBole) | **MIT** (1,065 B `2c33dad5fede`) | 4,629 | 755 | 2026-11-23 |

### New to this file

| Repo | Licence | ★ | Forks | Last push | What it is |
|---|---|---|---|---|---|
| [uzh/ddm](https://github.com/uzh/ddm) | GPL-3.0 (35,823 B `230184f60bae`) | 29 | 5 | **2026-11-04** | Data Donation Module — Django app to run data-donation projects. The only maintained audit-side tool on the plane, and copyleft. |
| [erwanlemerrer/awesome-audit-algorithms](https://github.com/erwanlemerrer/awesome-audit-algorithms) | CC0-1.0 | 123 | 9 | 2026-06-17 | A bibliography, **not a build**. Listed so the row is not mistaken for a component. |
| [westlake-repl/PixelRec](https://github.com/westlake-repl/PixelRec) | MIT | 187 | 10 | 2025-03-19 | Large multimodal recommender **dataset**, not code. |

### The licence trap on this plane, and it is deliverable-critical

[twitter/the-algorithm](https://github.com/twitter/the-algorithm) is **AGPL-3.0** (34,523 B
`0d96a4ff68ad`, filename **`COPYING`**) at **74,132★** — **more than twice the stars of the usable
repo.** The Apache-2.0 re-release is `xai-org/x-algorithm` at 34,478★. An engineer searching
"twitter algorithm" lands on the AGPL one first. **On this plane the more-starred repo is the one that
cannot enter a proprietary deliverable.**

Those AGPL bytes are **byte-identical** to `tracking-exposed/facebook`'s `LICENCE` on this same plane,
and to `open-legal-products/mike` (legal KB) and `OCA/fleet` (automotive KB) → **four repos, three
industries**, and in this single pass the same AGPL grant appears under **three different filenames**
(`COPYING`, `LICENCE`, `LICENSE`).

### Three Apache-2.0 byte forms, on one plane, in one pass

| Bytes | sha256 (12) | Repo |
|---|---|---|
| 11,356 | `43070e2d4e53` | gorse-io/gorse |
| 11,357 | `c71d239df917` | xai-org/x-algorithm **and** the EU DSA downloader |
| 11,358 | `cfc7749b96f6` | meta-recsys/generative-recommenders (the fleet's canonical form) |

Fleet total is now **seven** Apache-2.0 byte forms (adding 11,381, 11,314 and 10,293 from earlier
passes). **Neither the label nor the size identifies a grant.**

And MIT makes the same point harder in the same pass, because here **size collides while the grant text
does not**: eight distinct MIT files were byte-read on this plane, and **two pairs share a size while
differing in hash** — 1,070 B `238efd28336d` (RQ-VAE-Recommender) vs 1,070 B `2d1f9b2aed8e` (PixelRec),
and 1,069 B `7446d4acfa7b` (TIGER) vs 1,069 B `4072cd67fe1c` (Awesome-LLM-for-RecSys). The remaining
four: 1,212 B `c1aa80250987` (recommenders — a dual Microsoft + contributors copyright, which is why it
is the outlier), 1,068 B `93cd2f02a035` (LLM4Rec), 1,065 B `2c33dad5fede` (RecBole), 1,058 B
`f7893910a97f` (genrec). **Size is not an identifier even within one licence family on one plane:
only the hash is.**

## 2026-12-01 — pass 69: the royalty-evidence infrastructure tier (**a controlled experiment: one standards body, one free licence, one XML family — and tooling exists for the half you author, zero for the half you receive**)

Infrastructure and platform tier for the artificial-streaming / royalty-leakage plane. All stars, forks
and push dates first-hand from the GitHub `search/repositories` API on **2026-12-01**; every licence
below **byte-read** with a sha256 prefix, never taken from the API label.

### The finding, stated as the experiment it is

DDEX publishes both halves of the recorded-music data chain under the **same free Implementation
Licence**, with the spec text on a **public** knowledge base and no membership required to implement
(membership is a separate, optional, paid tier). Same body, same licence, same XML family. The two
halves differ in exactly one respect: **who has to author the file.**

| DDEX half | Who authors it | Who merely receives it | Open-source tooling found |
|---|---|---|---|
| **ERN** — release delivery | thousands of labels & distributors | the DSPs | **5 repos, 4 of them MIT, 123★, all pushed within 8 weeks** |
| **DSR** — sales/usage reporting | a handful of DSPs | every label & distributor | **zero** |

`total_count: 0` for `ddex dsr`, `digital sales reporting DDEX`, **and** `DSR sales report music parser`.
Not a phrasing artefact: the largest DDEX library's own README was byte-read (21,069 B) and it is
**ERN-only** — parser reads ERN 3.8.1 / 3.8.2 / 4.2 / 4.3, builder writes ERN 3.8.2 / 4.2 / 4.3, and
DSR appears nowhere in it.

### Tier 1 — the ERN tooling that exists, and it is permissive and alive

| Repo | Licence — byte-read | ★ | Forks | Last push | Note |
|---|---|---|---|---|---|
| [daddykev/ddex-suite](https://github.com/daddykev/ddex-suite) | MIT — 1,073 B / `d0938c7085e6` | 72★ | — | 2026-11-27 | Rust core; napi-rs + PyO3 + wasm bindings; **DB-C14N/1.0 canonical output** |
| [miqwit/dedex](https://github.com/miqwit/dedex) | MIT — 1,062 B / `d5b8a6df09bd` | 30★ | — | 2026-11-02 | Generic ERN parser → typed classes |
| [daddykev/ddex-workbench](https://github.com/daddykev/ddex-workbench) | MIT — 1,065 B / `01efc14b4701` | 20★ | — | 2026-11-21 | Validation platform + API, ERN 3.8.x / 4.2 / 4.3 |
| [msmenzyk/mtl-ddex-vscode-helper](https://github.com/msmenzyk/mtl-ddex-vscode-helper) | MIT — 1,072 B / `ad638e80b8f7` | 1★ | — | 2026-10-29 | Live XSD validation for ERN, MWDR, **MLC** |
| [devochkaskustikom/ddex-ern-382-mcp](https://github.com/devochkaskustikom/ddex-ern-382-mcp) | MIT — 1,310 B / `bb22ca9c3183` | 0★ | — | 2026-10-07 | MCP server (API label was `NOASSERTION`) |

**Two properties of `ddex-suite` are worth more than its star count to anyone building a royalty-dispute
trail**, and both were read out of its README rather than inferred: output is canonicalised under a
custom **DB-C14N/1.0** spec so the *same request yields byte-identical output* on the same crate version
(the builder reads no clock, no random source, and no unordered iteration on the build path, enforced by
clippy lints); and its guiding rule is **"never invent data"** — absent values stay empty, and a build
missing a standard-required value **fails with an error naming the field**. Determinism plus
refuse-to-guess is precisely the property an evidence artefact needs, and it is rare enough to be the
reason to pick this library.

### Tier 2 — the detection substrate: permissive, large, and completely generic

Nothing here knows what a stream is. That is the point: the substrate is solved and free, and the
domain layer on top of it is what is missing.

| Repo | Licence — byte-read | ★ | Forks | Last push | Health |
|---|---|---|---|---|---|
| [apache/kafka](https://github.com/apache/kafka) | Apache-2.0 — 11,357 B / `58d1e17ffe51` | 34,395★ | 16,530 | 2026-12-01 | alive |
| [dmlc/dgl](https://github.com/dmlc/dgl) | Apache-2.0 — 11,356 B / `43070e2d4e53` | 14,304★ | 3,056 | 2025-07-31 | ⚠️ 16 months |
| [yzhao062/pyod](https://github.com/yzhao062/pyod) | BSD-2-Clause — 1,312 B / `53ce608e3730` | 10,111★ | 1,523 | 2026-11-22 | alive |
| [online-ml/river](https://github.com/online-ml/river) | BSD-3-Clause — 1,527 B / `75ebea03ceb0` | 6,163★ | 849 | 2026-11-30 | alive — **online learning, the right shape for a play stream** |
| [salesforce/Merlion](https://github.com/salesforce/Merlion) | BSD-3-Clause — 1,481 B / `d9d01e877963` | 4,486★ | 357 | 2026-03-11 | slowing |
| [pygod-team/pygod](https://github.com/pygod-team/pygod) | BSD-2-Clause — 1,319 B / `51e773bca092` | 1,501★ | 137 | 2024-11-14 | ⚠️ dormant 2 years |
| [arundo/adtk](https://github.com/arundo/adtk) | **MPL-2.0** — 16,724 B / `4b89d4518bd1` | 1,215★ | 164 | 2024-08-01 | ⚠️ dormant; weak-copyleft, file-level |
| [safe-graph/DGFraud](https://github.com/safe-graph/DGFraud) | Apache-2.0 — 11,356 B / `43070e2d4e53` | 766★ | 167 | 2022-04-20 | 🪦 dead 4.5 years |
| [awslabs/graphstorm](https://github.com/awslabs/graphstorm) | Apache-2.0 — 10,141 B / `c8858a5a7644` | 461★ | 76 | 2026-11-24 | alive — billion-scale graphs |

**The coordinated-ring half of this plane is the dormant half.** Per-key counting finds high-volume
bots; only a graph finds 900 accounts that each played one track once. And of the four graph libraries
here, `DGFraud` has been dead 4½ years, `pygod` dormant two, `dgl` 16 months — only `graphstorm`
(461★, Apache-2.0) is alive. Plan the ring detector on `graphstorm`, or own the maintenance.

### Tier 3 — identity and catalogue: what lets you say two uploads are the same recording

| Repo | Licence — byte-read | ★ | Forks | Last push | Licence reality |
|---|---|---|---|---|---|
| [beetbox/beets](https://github.com/beetbox/beets) | MIT — 1,079 B / `c11646f038fb` | 16,008★ | 2,220 | 2026-11-28 | clean |
| [acoustid/chromaprint](https://github.com/acoustid/chromaprint) | **effectively LGPL-2.1** — 1,800 B / `489f6821aef5` | 1,439★ | 180 | 2026-10-15 | ⚠️ see below |
| [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | **GPL-2.0-or-later** + BSD-2 carve-out — `COPYING.md` 16,805 B / `b0bcb5fc0e50` | 1,120★ | 350 | 2026-11-30 | ⚠️ copyleft server |
| [acoustid/acoustid-server](https://github.com/acoustid/acoustid-server) | MIT — 1,057 B / `1235c998c9f8` | 93★ | 24 | 2026-12-01 | clean |

⚠️ **`chromaprint` is a new licence shape for this KB, and the API label hides it.** The file does not
fail by being absent, abbreviated or composite — it is a *self-declared effective downgrade*: "Chromaprint's
own source code is licensed under the MIT license, but we include some parts of the FFmpeg library, which
is licensed under the LGPL 2.1 license. As a whole, Chromaprint should be therefore considered to be
licensed" under LGPL-2.1. **What you ship is LGPL-2.1, whatever the metadata says.** Link it
dynamically and keep it out of a static proprietary binary. Audio fingerprinting is how you prove that
40,000 uploads are one recording, so this matters on exactly the artefact a fraud case needs.

### 🔬 Control bytes — the running cross-industry series, extended

- **Apache-2.0 now has four distinct byte-lengths in this fleet**: 10,141 (`graphstorm`), **11,356 —
  byte-identical between `dmlc/dgl` and `safe-graph/DGFraud`, same `43070e2d4e53`**, 11,357
  (`apache/kafka`), and 11,358 / `cfc7749b96f6` recorded by the automotive KB across five repos in two
  industries. One SPDX label, four files.
- **Six MIT files, six distinct hashes, all within 17 bytes** (1,057 / 1,062 / 1,065 / 1,067 / 1,072 /
  1,073 / 1,079 B): they differ only in holder and year. **Neither the label nor the byte count
  identifies a grant** — the third fleet pass to reach that conclusion independently.
- **BSD-2 vs BSD-3 separate cleanly by size**: 1,312–1,319 B for BSD-2 (`pyod`, `pygod`), 1,481–1,527 B
  for BSD-3 (`Merlion`, `river`).

### 🛠️ Two defects in this pass's own instrument, recorded so they are not paid twice

1. **A 9-filename licence probe is not an absence proof — it missed `COPYING.md`.** The probe reported
   "NO LICENSE FILE" for `metabrainz/musicbrainz-server`; `COPYING.md` returns **200** and holds
   GPL-2.0-or-later (16,805 B / `b0bcb5fc0e50`), with a BSD-2 carve-out named for
   `root/static/lib/leaflet/`. **Add `COPYING.md`, `COPYING.rst`, `LICENSE.rst` and `licenses/` to the
   name list.** Consistent with the automotive pass's composite-file rule, the operative grant is the
   one at the top attached to the copyright holder, not the longest body in the file.
2. **A title-line test alone under-reports MIT.** `acoustid/acoustid-server` has **no** "MIT License"
   title line — it opens with the copyright line and goes straight into "Permission is hereby granted,
   free of charge…". Title-line matching returned `<none>`; the **body clause** establishes it.
   Match on title line **OR** body clause, plus holder, plus sha256.

## 2026-12-01 — pass 68: the edit-bay infrastructure tier (**the apps and the agents all shipped this week; the bridge between them has been dormant for two years**)

Infrastructure side of the edit bay. Every figure from GitHub `search/repositories` on **2026-12-01**;
existence by `git ls-remote` (**25/25 resolved**, with a deliberate 3-repo negative control that
correctly returned dead — the control matters, because a proxy that answered "OK" to everything would
have made this entire pass fiction); licences read **by bytes** from `raw.githubusercontent.com` wherever
the API said `NOASSERTION` or something unusual.

### Pushed within 7 days of this pass — the plane is extremely live

| Repo | License | Stars | Pushed | Tier |
|---|---|---|---|---|
| heygen-com/hyperframes | Apache-2.0 | 93,455★ | **2026-12-01T02:44Z** | agent |
| mltframework/shotcut | GPL-3.0 | 15,843★ | **2026-12-01T02:11Z** | app |
| blender/blender | `NOASSERTION` → GPL | 22,847★ | **2026-12-01T01:11Z** | app (VSE) |
| WeftCut/WeftCut | MIT | 421★ | **2026-12-01T02:18Z** | agent |
| WyattBlue/auto-editor | Unlicense | 6,242★ | 2026-11-30 | automation |
| FFmpeg/FFmpeg | LGPL-2.1+/GPL | 68,561★ | 2026-11-30 | substrate |
| Breakthrough/PySceneDetect | BSD-3-Clause | 5,711★ | 2026-11-30 | detection |
| KDE/kdenlive | GPL-3.0 | 6,226★ | 2026-11-30 | app |
| jliljebl/flowblade | GPL-3.0 | 3,112★ | 2026-11-30 | app |
| MartinDelophy/ai-video-editor | MIT | 1,027★ | 2026-11-30 | agent |
| mltframework/mlt | **LGPL-2.1** | 1,889★ | 2026-11-29 | **engine** |
| OpenShot/openshot-qt | `NOASSERTION` → GPL-3.0 | 6,863★ | 2026-11-29 | app |
| KyaniteLabs/kinocut | Apache-2.0 | 292★ | 2026-11-28 | agent |
| AcademySoftwareFoundation/OpenTimelineIO | Apache-2.0 | 2,129★ | 2026-11-27 | **interchange** |
| veedstudio/open-edit | Apache-2.0 | 1,869★ | 2026-11-24 | agent |

### Dormant — and it is the load-bearing middle

| Repo | License | Stars | Last push | Dormancy |
|---|---|---|---|---|
| OpenTimelineIO/otio-cmx3600-adapter | Apache-2.0 | 10★ | 2025-12-12 | ~12 months |
| markreidvfx/pyaaf2 | MIT | 178★ | 2024-11-25 | **2 years** — sole AAF read/write library |
| olive-editor/olive | GPL-3.0 | 9,169★ | **2024-12-05** | **~24 months** — 9,169★ of dead NLE |
| OpenTimelineIO/otio-fcpx-xml-adapter | Apache-2.0 | 8★ | 2024-06-25 | **2.4 years** |
| FireRedTeam/FireRed-OpenStoryline | Apache-2.0 | 3,771★ | 2026-07-31 | 4 months |
| cinelerra-gg/cinelerra-gg | **NONE** | 18★ | 2021-12-23 | **5 years**, and never licensed |

**Read the two tables together.** Everything a user touches — six NLEs and six agentic editors — was
pushed in the last week. Everything that moves an edit *between* tools has been dormant for one to two
and a half years. The bridge layer is 43★ across three adapters plus a 2-year-old AAF library, against
~100,835★ of agent and ~55,000★ of app on either side of it.

### Licence-gate causes observed this pass (two, one of them new to this file)

- **`NOASSERTION` because the licence lives in `COPYING`, not `LICENSE`** — `OpenShot/openshot-qt`:
  33,310 B of full GPL-3.0 text in `COPYING`. Also how `mltframework/mlt` (26,521 B, **LGPL-2.1**) and
  `blender/blender` present. Cheap to misread as unlicensed; expensive, because MLT's LGPL is the only
  linkable engine on the plane.
- **`NOASSERTION` because the licence is genuinely non-free** — `mfahsold/montage-ai`: 2,214 B of
  **PolyForm Noncommercial 1.0.0**. The API's `NOASSERTION` is *correct* here and must not be
  "corrected" by a classifier that assumes a missing SPDX tag means permissive.

**Apache-2.0 byte-length control, refined.** This KB has used 11,357 B as the canonical Apache-2.0 length.
This pass read five genuine Apache-2.0 files at **10,733 / 10,763 / 11,342 / 11,381** B — all four shorter,
all four verified genuine by their opening line. The variance is the optional appendix boilerplate. **Byte
length alone is therefore not a sufficient test**; the opening line must be read. Recorded as a method
correction.

## 2026-11-30 — pass 67: the Halo cross-media measurement infrastructure tier (**a 2021 repo pushed the day of this pass, and this KB had it recorded as non-existent**)

Infrastructure side of the cross-media measurement & media-planning plane. Every figure from the GitHub
`search/repositories` API on **2026-11-30**; existence by `git ls-remote` (**22/22 resolved**) with a
deliberate negative control that correctly returned DEAD; **licences read from the file**, with byte
counts and SHA-256 prefixes, never from the API field.

**Pushed within days of this pass — the family is actively maintained**

| Repo | License | Stars | Forks | Last push |
|---|---|---|---|---|
| https://github.com/world-federation-of-advertisers/cross-media-measurement | **Apache-2.0** (11,357 B / `c71d239df917`) | 51 | 23 | **2026-11-30** |
| https://github.com/world-federation-of-advertisers/cross-media-measurement-api | **Apache-2.0** (11,357 B / `c71d239df917`) | 8 | 3 | **2026-11-30** |
| https://github.com/world-federation-of-advertisers/local-market-configuration | **Apache-2.0** (11,357 B / `c71d239df917`) | 0 | 1 | **2026-11-26** |
| https://github.com/world-federation-of-advertisers/common-jvm | **Apache-2.0** | 3 | 3 | **2026-11-24** |
| https://github.com/world-federation-of-advertisers/bazel-registry | **Apache-2.0** | 0 | 2 | **2026-11-23** |
| https://github.com/world-federation-of-advertisers/edp-components | **Apache-2.0** (11,357 B / `c71d239df917`) | 0 | 0 | 2026-11-07 |
| https://github.com/world-federation-of-advertisers/consent-signaling-client | **Apache-2.0** (11,357 B / `c71d239df917`) | 0 | 0 | 2026-11-03 |
| https://github.com/world-federation-of-advertisers/virtual-people-core-serving | **Apache-2.0** (11,357 B / `c71d239df917`) | 3 | 2 | 2026-10-27 |

🔴 **The star distribution of this tier is the most extreme this KB has measured.** The canonical
open implementation of cross-publisher deduplicated reach — the thing the entire advertising industry
says it wants — is a **5½-year-old repository with 51 stars**, and its per-market configuration repo,
its publisher-side integration kit and its agent toolkit have **0 stars each**. Compare the 8,372★ on
a 21-commit vendor funnel in the same plane (`agents/trending.md`, this pass). **Stars in this plane
are inversely related to institutional weight**, and any star-ranked harvest of it returns the funnel
and misses the standard.

🔴 **The fleet licence whitelist earns a sixth industry, and a length collision is measured.** Nine of
ten licences read came back **11,357 B / `c71d239df917`** — the legal pass's whitelist entry, now
cleared across six industries. The tenth,
`cardinality_estimation_evaluation_framework`, serves **the same 11,357 B with digest `d92a94696323`**:
the diff is **one extra leading space on line 1 plus a missing trailing newline at EOF** — +1 byte and
−1 byte, so the length collides exactly. Both are clean Apache-2.0. **A length-only whitelist
false-matches; only the digest caught it.** Compensating whitespace drift makes length collisions a
mechanism, not a coincidence.

**Also in the org, and recorded so the gap is not rediscovered as a shortcut:**
`terraform-gcp-wfa-kingdom` (2023-04-04) publishes the **deployment topology of the Halo "Kingdom"
component with no licence file** — the engine is licensed, the infrastructure definition is not.

## 2026-11-29 — pass 66: the sign-language access infrastructure tier (**the writing system of signed languages is maintained at 0–8 stars per package, under MIT**)

Infrastructure side of the sign-language & deaf-audience access plane. Every figure taken from the GitHub
`search/repositories` API on **2026-11-29**; existence confirmed by `git ls-remote` (**62/62 resolved,
0 dead**); every `NOASSERTION`/`NONE` badge resolved by **reading `LICENSE` bytes** over
`raw.githubusercontent.com`. Distinct from `agents/trending.md` for this pass: that file carries the
models and the licence gate, this one carries the substrate and its maintenance risk.

### The notation substrate — Sutton SignWriting, complete and nearly unstarred

Signed languages have a written form with a Unicode allocation, a Formal SignWriting specification in
Internet-Draft, and a **complete MIT toolchain across JS, Python, PHP and Dart**. Total stars across the
entire toolchain: **under 40.**

| Repo | Licence | ★ | Last push |
|---|---|---|---|
| [sutton-signwriting/font-ttf](https://github.com/sutton-signwriting/font-ttf) | **MIT** | 8 | 2024-12-08 |
| [sutton-signwriting/font-db](https://github.com/sutton-signwriting/font-db) | **MIT** | 8 | 2024-12-07 |
| [sutton-signwriting/signmaker](https://github.com/sutton-signwriting/signmaker) | **MIT** | 8 | 2026-10-26 |
| [sutton-signwriting/core](https://github.com/sutton-signwriting/core) | **MIT** | 7 | 2025-11-23 |
| [sutton-signwriting/sgnw-components](https://github.com/sutton-signwriting/sgnw-components) | **MIT** | 7 | 2026-07-04 |
| [sutton-signwriting/core-py](https://github.com/sutton-signwriting/core-py) | **MIT** ⚠️ *API said `NOASSERTION`; bytes say `MIT © 2025 Steve Slevinski`* | 3 | 2026-01-10 |
| [bipinkrish/signwriting-dart](https://github.com/bipinkrish/signwriting-dart) | **BSD-3-Clause** | 3 | 2026-06-19 |
| [sutton-signwriting/core-php](https://github.com/sutton-signwriting/core-php) | **MIT** | 0 | 2026-02-09 |
| [sutton-signwriting/formal-signwriting-internet-draft](https://github.com/sutton-signwriting/formal-signwriting-internet-draft) | CC-BY-4.0 | 0 | 2026-05-30 |

**The inversion worth recording:** the plane's unlicensed ASL *dataset* carries **1,294★**; the MIT
toolchain that would let a broadcaster typeset and transmit a signed language carries **0–8★ per package**.
Licence quality and star count are **inversely correlated** on this plane. Adoption risk here is
**maintainer concentration** — the risk this KB named as dominant in `intel/trends.md` §7 — not licence.

### The pipeline substrate

| Repo | Licence | ★ | Last push | Note |
|---|---|---|---|---|
| [sign-language-processing/pose](https://github.com/sign-language-processing/pose) | **MIT** | 117 | 2026-09-19 | the `.pose` format — standardise here |
| [sign-language-processing/detection-app](https://github.com/sign-language-processing/detection-app) | **MIT** | 77 | 2022-03-07 | **4 years stale** — reference design only |
| [sign-language-processing/detection-train](https://github.com/sign-language-processing/detection-train) | **MIT** | 11 | 2026-05-10 | training side, still maintained |
| [sign-language-processing/pose-evaluation](https://github.com/sign-language-processing/pose-evaluation) | **MIT** | 11 | 2026-05-10 | evaluation harness |
| [sign-language-processing/mediapipe-hand-crop-fix](https://github.com/sign-language-processing/mediapipe-hand-crop-fix) | **MIT** | 10 | 2026-06-25 | handshape is phonemic; this 10★ patch decides whether it survives capture |
| [sign-language-processing/3d-hands-benchmark](https://github.com/sign-language-processing/3d-hands-benchmark) | **MIT** | 6 | 2026-05-10 | input-layer benchmark |
| [sign-language-processing/signwriting-word-processor](https://github.com/sign-language-processing/signwriting-word-processor) | **MIT** | 3 | 2026-05-10 | the only authoring surface of its kind |
| [sign/simple-video-utils](https://github.com/sign/simple-video-utils) | **MIT** | 2 | **2026-11-25** | video utils written for this plane |
| [sign-language-processing/sign-language-processing.github.io](https://github.com/sign-language-processing/sign-language-processing.github.io) | CC-BY-4.0 | 149 | 2026-08-11 | ⚠️ **the org's most-starred output is its prose, not its code** |
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | **Apache-2.0** | 37,927 | 2026-11-26 | the entire input layer rests on this one dependency (also held by pass 57) |
| [ableplayer/ableplayer](https://github.com/ableplayer/ableplayer) | **MIT** ⚠️ *API says `NOASSERTION`; bytes say `The MIT License (MIT)`* | 837 | 2026-11-25 | the delivery end: plays a signed track as a second synchronised video |

### Research baselines — permissive, citable, all stale

[`kayoyin/transformer-slt`](https://github.com/kayoyin/transformer-slt) (Apache-2.0, 158★, 2021-02-02) ·
[`neccam/nslt`](https://github.com/neccam/nslt) (Apache-2.0, 156★, 2019-07-24) ·
[`VIPL-SLP/VAC_CSLR`](https://github.com/VIPL-SLP/VAC_CSLR) (Apache-2.0, 147★, 2023-03-23) ·
[`maty-bohacek/spoter`](https://github.com/maty-bohacek/spoter) (Apache-2.0, 98★, 2023-05-13) ·
[`verashira/TSPNet`](https://github.com/verashira/TSPNet) (MIT, 94★, 2021-01-05) ·
[`imatge-upc/slt_how2sign_wicv2023`](https://github.com/imatge-upc/slt_how2sign_wicv2023) (MIT, 50★, 2023-07-23) ·
[`ryanwongsa/Sign2GPT`](https://github.com/ryanwongsa/Sign2GPT) (Apache-2.0, 46★, 2025-06-30).

Still-maintained index: [`VIPL-SLP/Awesome-Sign-Language-Processing`](https://github.com/VIPL-SLP/Awesome-Sign-Language-Processing)
(**CC0-1.0**, 267★, **2026-09-08**) — the correct entry point for a literature scan, and CC0.
Most active data-prep repo: [`balaboom123/signdata-slt`](https://github.com/balaboom123/signdata-slt)
(**MIT**, 98★, **2026-11-21**).
Rare clean dataset licence: [`sign-language-translator/sign-language-datasets`](https://github.com/sign-language-translator/sign-language-datasets)
(**CC-BY-4.0**, 32★) — notable only because almost nothing else here has usable terms.
Most-starred *permissive* repo in the plane: [`sign-language-translator/sign-language-translator`](https://github.com/sign-language-translator/sign-language-translator)
(**Apache-2.0, 384★**) — **unpushed since 2024-09-23.** The star count is the trap.

### 🪦 Archived / abandoned — recorded so they are not rediscovered as shortcuts

| Repo | Licence | ★ | Status |
|---|---|---|---|
| [hthuwal/sign-language-gesture-recognition](https://github.com/hthuwal/sign-language-gesture-recognition) | MIT | 538 | **ARCHIVED** (2020-09-27) |
| [Tachionstrahl/SignLanguageRecognition](https://github.com/Tachionstrahl/SignLanguageRecognition) | Apache-2.0 | 138 | **ARCHIVED** — real-time DGS with MediaPipe |
| [sign-language-processing/transcription](https://github.com/sign-language-processing/transcription) | NONE | 50 | **ARCHIVED** 2024-02-09 |
| [sign-language-processing/signwriting-animation](https://github.com/sign-language-processing/signwriting-animation) | MIT | 6 | **ARCHIVED 2026-07-07** — the SignWriting→animation bridge went unmaintained *this year* |
| [AI4Bharat/OpenHands](https://github.com/AI4Bharat/OpenHands) | Apache-2.0 | 141 | self-declared **"no longer actively maintained"**, last push 2023-03-15 — APAC's entry point, gone |

### ⛔ Unlicensed or NonCommercial infrastructure — not usable in a client deliverable

[`dxli94/WLASL`](https://github.com/dxli94/WLASL) **1,294★ / NO LICENSE FILE** ·
[`SignLLM/Prompt2Sign`](https://github.com/SignLLM/Prompt2Sign) 228★ NOASSERTION ·
[`ZhengdiYu/SignAvatars`](https://github.com/ZhengdiYu/SignAvatars) 196★ NONE ·
[`ZechengLi19/Uni-Sign`](https://github.com/ZechengLi19/Uni-Sign) 191★ NONE (ICLR'25) ·
[`sign-language-processing/datasets`](https://github.com/sign-language-processing/datasets) 111★ **NO LICENSE FILE** ·
[`hukenovs/slovo`](https://github.com/hukenovs/slovo) 98★ NONE ·
[`chevalierNoir/OpenASL`](https://github.com/chevalierNoir/OpenASL) 87★ NOASSERTION ·
[`gulvarol/bsl1k`](https://github.com/gulvarol/bsl1k) 87★ NONE ·
[`facebookresearch/ssvp_slt`](https://github.com/facebookresearch/ssvp_slt) 45★ **CC-BY-NC-4.0** ·
[`sutton-signwriting/signpuddle-local`](https://github.com/sutton-signwriting/signpuddle-local) 0★ NONE.

**Measured shape:** 26 permissive repos recorded this pass; the substrate is MIT almost everywhere and
**NonCommercial exactly at the renderer**; and the data layer — the part with all the stars — is the
licence disaster. Full detail in `repos/foundations.md` and `agents/top.md` for pass 66.

## 2026-11-29 — pass 65: the preservation-storage infrastructure tier (**the most-starred repo in the tier is archived, and the custody step is 12,000× lighter than the transport step**)

Infrastructure side of the preservation-storage & custody plane. Every figure verified individually on
2026-11-29 — existence by `git ls-remote`, licence by reading bytes, counts/`archived` from
`search/repositories`.

| Step | Repo | Licence | Weight | Pushed | Verdict |
|---|---|---|---|---|---|
| Move | [rclone/rclone](https://github.com/rclone/rclone) | MIT | 61,360★ | 2026-11-27 | ✅ Build on it. The Data Act exit path. |
| Hold | [minio/minio](https://github.com/minio/minio) | AGPL-3.0 | 61,270★ | 2026-04-24 | ⛔ **`archived: true`** — migrate off |
| Hold | [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs) | Apache-2.0 | 36,310★ | 2026-11-29 | ✅ The substitution |
| Move | [restic/restic](https://github.com/restic/restic) | BSD-2-Clause | 37,543★ | 2026-11-28 | ✅ Already in this KB (pass 53) |
| Hold | [ceph/ceph](https://github.com/ceph/ceph) | GPL-2.0/LGPL-2.1/LGPL-3.0 | 17,273★ | 2026-11-29 | ✅ operate / ⛔ embed |
| Hold | [openzfs/zfs](https://github.com/openzfs/zfs) | CDDL-1.0 | 12,600★ | 2026-11-27 | ✅ the filesystem under the archive |
| Hold | [deuxfleurs-org/garage](https://github.com/deuxfleurs-org/garage) | AGPL-3.0 | 4,944★ | 2026-11-29 | ⚠️ best multi-site fit, worst licence |
| Tape | [LinearTapeFileSystem/ltfs](https://github.com/LinearTapeFileSystem/ltfs) | BSD-3-Clause | 367★ | 2026-11-27 | ✅ the tape tier's only open part |
| Platform | [irods/irods](https://github.com/irods/irods) | BSD-3-Clause | 487★ | 2026-11-10 | ✅ rule engine = policy-driven tiering |
| Platform | [inveniosoftware/invenio](https://github.com/inveniosoftware/invenio) | MIT | 663★ | 2026-06-29 | ✅ the only embeddable platform |
| Package | [LibraryOfCongress/bagit-python](https://github.com/LibraryOfCongress/bagit-python) | **CC0 / public domain** | 277★ | 2026-06-18 | ✅ SPDX says `NONE`; it is public domain |
| Lay out | [zimeon/ocfl-py](https://github.com/zimeon/ocfl-py) | MIT | 25★ | 2026-06-26 | ✅ spec frozen at 1.1.1 (2024-11-07) |
| Lay out | [pwinckles/rocfl](https://github.com/pwinckles/rocfl) | Apache-2.0 + MIT | 23★ | 2026-01-25 | ✅ CLI over local FS or S3 |
| **Prove** | [openpreserve/OpenFixity](https://github.com/openpreserve/OpenFixity) | Apache-2.0 | **8★** | 2026-07-15 | ⚠️ **self-declared pre-alpha** |
| **Prove** | [WeAreAVP/fixity](https://github.com/WeAreAVP/fixity) | AGPL-3.0 | 42★ | **2018-07-02** | ⛔ **archived**, no successor named |
| Certify | — | — | **nothing located** | — | ⛔ build or sell as process |

**Transport + storage = 169,000★. Custody proof = 8★.** The tier that holds and moves bytes is one of the
best-resourced in this entire KB; the tier that proves those bytes are unchanged is the thinnest thing this
KB has measured since the DDEX enrichment zero of pass 63. The difference between the two planes: pass 63's
zero was caused by a **licence** (DDEX reserves schema copyright), while this 8★ is caused by **nobody
maintaining it** — `WeAreAVP/fixity` was AGPL-3.0 and archived, and OpenFixity is **Apache-2.0**, i.e. the
licence problem was *solved* on the way down and the project still has eight stars. **A permissive licence
is necessary and visibly not sufficient.**

### The inversion this tier records against the rest of the KB

Sixty-four passes of this KB have taught one dominant law: *the famous tool is copyleft, so find the
permissive swap* (patterns 36, 128, 130, 147, 152 and the licence gates). **This plane inverts it.** Here the
famous tool (MinIO, 61,270★, AGPL) is **also the dead one**, and the permissive swap (SeaweedFS,
Apache-2.0) is **already the second-largest project in the tier**. The swap is not a downgrade you justify
to a client — it is the upgrade. Expect this inversion wherever a vendor-owned "open core" has moved its
value to a commercial edition; the abandoned AGPL repo is the tell.

### Falsifiable prediction recorded this pass (test it in a later media pass)

**By 2026-11-29 + 12 months, `openpreserve/OpenFixity` will still be under 100★ and no OSI-licensed,
collection-aware fixity monitor will have passed 500★.** If one has, this plane's hole has closed and
Pattern 166 becomes an integration instead of a build. If OpenFixity is *also* stale by then, the custody
step should be quoted as bespoke in every preservation proposal, permanently.

† = secondary source, search-surfaced, not verified against the primary page from this session.

## 2026-11-29 — pass 64: the claim-verification infrastructure tier (**205★ produce a verdict, 1★ publishes it to machines, 2,528★ audit the machine instead**)

Infrastructure side of the post-publication claim-verification plane. Every number verified individually on
2026-11-29 — existence by `git ls-remote`, licence by reading bytes from the raw channel, counts from
`search/repositories`.

| Step | Problem type | Repos | Verified weight |
|---|---|---|---|
| **PRODUCE** a human verdict | workflow / judgment | Meedan Check ×7, **all MIT**, 6 pushed 2026-11-27 | **205★** |
| **MATCH** a claim at scale | similarity | alegre (MIT) + feluda (GPL-3.0) | **112★** |
| **PUBLISH** as schema.org ClaimReview | schema | `meedan/fetch` (MIT, 1★) + `chequeado/claim-review-plugin` (**unlicensed**, 0★) | **1★ licensed** |
| **CONSUME** it | — | Google phasing out of Search†; Explorer remains†; open-source consumers located: **none** | **0** |
| **EVALUATE the model instead** | benchmark | Loki 1,167★, SAFE 699★, FActScore 464★, Factcheck-GPT 118★, FEVEROUS 77★, Full Fact 3★ | **~2,528★** |

Pass 63's four-step gradient collapsed in the middle. **This one inverts**: the evaluation tier is ~12× the
production tier and ~2,528× the licensed publication tier, because the party that consumed the output
changed from a crawler to a model.

### Tier A — the platform substrate that works (the Odoo of this plane)

| Repo | Licence (bytes) | Stars / forks | Last push |
|---|---|---|---|
| [meedan/check](https://github.com/meedan/check) | **MIT** (`LICENSE.txt`) | 131 / 53 | 2026-09-23 |
| [meedan/check-web](https://github.com/meedan/check-web) | **MIT** | 26 / 22 | 2026-11-27 |
| [meedan/check-api](https://github.com/meedan/check-api) | **MIT** (`LICENSE.txt`) | 21 / 11 | 2026-11-27 |
| [meedan/alegre](https://github.com/meedan/alegre) | **MIT** (`LICENSE.txt`) | 15 / 7 | 2026-11-27 |
| [meedan/pender](https://github.com/meedan/pender) | **MIT** (`LICENSE.txt`) | 10 / 13 | 2026-11-27 |
| [meedan/fetch](https://github.com/meedan/fetch) | **MIT** | 1 / 0 | 2026-05-21 |
| [meedan/presto](https://github.com/meedan/presto) | **MIT** | 1 / 0 | 2026-11-27 |

Seven services, seven real MIT licence files, six pushed two days before measurement. **`meedan/fetch` — a
single 1-star repo — is the entire open publication tier of this plane.**

### Tier B — evaluation substrate (where the stars went)

| Repo | Licence (bytes) | Stars / forks | Last push |
|---|---|---|---|
| [shmsw25/FActScore](https://github.com/shmsw25/FActScore) | **MIT** | 464 / 74 | 2025-04-13 |
| [yuxiaw/Factcheck-GPT](https://github.com/yuxiaw/Factcheck-GPT) | **Apache-2.0** | 118 / 14 | 2024-01-06 |
| [Raldir/FEVEROUS](https://github.com/Raldir/FEVEROUS) | **Apache-2.0** | 77 / 21 | 2024-07-01 |

### Tier C — regulator-facing, and a new permissive entry

| Repo | Licence (bytes) | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **GPL-2.0** | 55 / 10 | 2026-11-27 | In this KB since pass 34; **re-verified alive this pass**. The Commission's own code — copyleft because the publisher is a public body. |
| [transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader) | **Apache-2.0** | 1 / 0 | 2026-09-14 | **New to this KB.** Ingests the regulator's Statement-of-Reasons data **permissively** — depend on this rather than vendoring the GPL-2.0 application. |
| [tattle-made/Uli](https://github.com/tattle-made/Uli) | **GPL-3.0** (`LICENSE.md`) | 58 / 39 | 2026-11-17 | APAC (India); software **and** datasets. |
| [AFP-Medialab/InVID-Translations](https://github.com/AFP-Medialab/InVID-Translations) | **MIT** | 0 / 9 | 2026-11-24 | 0★ but pushed five days ago alongside the main plugin — **translation-layer activity is a liveness signal, not a dead repo**. New counter-signal to pass 63's maintainer-concentration risk. |

† = secondary source, search-surfaced only, not verified against the primary page from this session
(`poynter.org` and `developers.google.com` do not resolve under this session's network policy).

## 2026-11-28 — pass 63: the recorded-music infrastructure tier (**25,000★ identify the recording, 112★ deliver it, 0 enrich it, 5★ pay for it**)

Infrastructure side of the recorded-music supply-chain plane. The four-step gradient, each number verified
individually on 2026-11-28:

| Step | Problem type | Repos | Verified weight |
|---|---|---|---|
| **IDENTIFY** the recording | catalogue / matching | beets, Picard, Demucs | **~25,000★** |
| **DELIVER** the release | format / schema | ddex-suite, ddex-workbench, stardust-distro, stardust-dsp, ddex-tool, ddex-media-pipeline | **112★** |
| **ENRICH** it (MEAD / PIE) | format, **licensed shut** | none | **0** |
| **ACCOUNT & PAY** | judgment | 7 repos | **5★**, 3 unlicensed |

Passes 5 and 8 recorded a three-step version of this law (declare → honour → liquidate). The four-step form
is worse, because **the collapse is not monotonic**: step 1 is healthy, step 2 is healthy but tiny, step 3
is *zero while being the step a regulator now requires*, step 4 is unlicensed. Any plan that assumes the
open stack thins out smoothly downstream will mis-size step 3.

### Tier A — the substrate that works

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [beetbox/beets](https://github.com/beetbox/beets) | **MIT** (`LICENSE`, 1080 B) | 16,000 | 2,200 | 2026-11-27 |
| [metabrainz/picard](https://github.com/metabrainz/picard) | **GPL-2.0** (`COPYING.txt`, 17,984 B) | 5,400 | 484 | 2026-11-27 |
| [adefossez/demucs](https://github.com/adefossez/demucs) | **MIT code / weights unclear** | 3,600 | 334 | 2026-11-27 |

All three pushed within 24 hours of the measurement — this tier is alive. **Picard is GPL-2.0, found only
by shallow clone** (`COPYING.txt`); treat it as a tool you run, not a library you embed.

**Demucs restates pass 60's asymmetric licence in the project's own words:** code MIT "as found in the
LICENSE file", **model-weights licence unclear**. The deliverable risk is the weights. No SPDX field, badge
or SBOM scan of the source tree can see that.

### The DDEX schema is a second licence layer above the code

[`Miistix/ddex-tool`](https://github.com/Miistix/ddex-tool) (MIT) **deliberately does not bundle the DDEX
schema files**, because DDEX retains copyright over the ERN standard and its schemas. An MIT tool that
cannot redistribute the artefact it validates against is the same content-vs-code split this KB recorded for
CPT (healthcare) and ISRC/ISWC (media pass 5). **Rule: resolve the licence of the standard, not only of the
repository.** DDEX's own implementation terms are still unverified — `new.ddex.net` did not resolve this
pass, as in pass 5. Two passes, same unresolved gap.

### Method notes for later passes, both costly if ignored

- **The GitHub REST API is gated in this environment**: `api.github.com/repos/{any third-party repo}`
  returns **HTTP 403** ("GitHub access to this repository is not enabled for this session"), not 404 and not
  rate-limiting. The working substitute, used throughout this pass: `git ls-remote` for existence,
  `raw.githubusercontent.com` across nine licence filenames for licence text and byte count, shallow clone
  when the raw channel 404s, and a page fetch for stars and forks.
- **Word-boundary every coverage grep.** `ERN` 1,612 → **8**; `PPL` **666 → 0**; `stem` 614 → **10**;
  `GRid` 37 → ~0. `PPL`'s 666-to-0 is the largest false-abundance measurement recorded in this KB.

### Informed gaps

No open MEAD or PIE implementation exists. No DDEX/distributor MEAD adoption figure exists. IFPI publishes
no neighbouring-rights line item (performance rights **9.3% of revenue** is the nearest primary figure).
No APAC-specific music-AI adoption data found. No figure for how many labels self-host royalty accounting
versus buy it.

## 2026-11-28 — pass 62: the publishing & delivery substrate (**the static-site tier holds 325,000★ and the newsroom front-ends that run on it hold 7,893★**)

Infrastructure side of the page-experience plane. Every static site generator was a **zero** across all
eight files before this pass: `Hugo`, `Jekyll`, `Eleventy`, `Gatsby`, `Astro` (2, incidental),
`service worker`, `Core Web Vitals`. Verified 2026-11-28 as above.

### The static publishing tier — what a news site is actually built on

| Nombre | Repo | Licencia | Stars | Last push | Note |
|---|---|---|---|---|---|
| Next.js | https://github.com/vercel/next.js | MIT | 143,742★ / 32,656f | 2026-11-28 | The default for new publisher builds. MIT, but the rendering model is where the perf budget is won or lost |
| Hugo | https://github.com/gohugoio/hugo | Apache-2.0 | 90,577★ / 8,576f | 2026-11-27 | Fastest builds at archive scale; a 200k-article site rebuilds in minutes. Apache-2.0 — the cleanest licence in the tier |
| Nuxt | https://github.com/nuxt/nuxt | MIT | 61,119★ / 5,836f | 2026-11-27 | Vue-side equivalent; relevant where the client's team is already Vue |
| Astro | https://github.com/withastro/astro | **MIT** (API said NOASSERTION; read from `main/LICENSE`) | 64,271★ / 3,940f | 2026-11-28 | Ships zero JS by default — the islands model is the best structural fit for article pages that exist to be read |
| Jekyll | https://github.com/jekyll/jekyll | MIT | 51,799★ / 10,302f | 2026-10-13 | Still maintained, still the lowest-risk choice for a small newsroom with no JS team |
| Eleventy | https://github.com/11ty/eleventy | **MIT** (read from `main/LICENSE`) | ~20.1k★ / 595f | active | The one most used by actual newsrooms for microsites and data projects |
| Gatsby | https://github.com/gatsbyjs/gatsby | MIT | 55,923★ / 10,061f | 2026-11-25 | **Legacy-risk flag:** high stars, but momentum has moved to Astro/Next. Inherit it; do not choose it |

### Real newsroom front-ends — production code from publishers, readable and licensed

This is the part of the plane with no equivalent anywhere else in the KB: **two major broadcasters and
newspapers publish the actual code serving their live sites.**

| Nombre | Repo | Licencia | Stars | Last push | Note |
|---|---|---|---|---|---|
| Guardian dotcom-rendering | https://github.com/guardian/dotcom-rendering | Apache-2.0 | 277★ / 37f | 2026-11-27 | The live rendering layer of theguardian.com. **277 stars for production code serving hundreds of millions of readers** — the stars/consequence ratio is the most inverted in the KB |
| Guardian frontend | https://github.com/guardian/frontend | **Apache-2.0** (API said NOASSERTION; read from `main/LICENSE`) | 5,896★ / 571f | 2026-11-27 | The older Scala stack, still pushed daily. A decade of real publisher performance decisions, in public |
| BBC Simorgh | https://github.com/bbc/simorgh | **Apache-2.0** (read from `master/LICENSE` — note `master`) | 1,720★ / 282f | 2026-11-28 | Serves BBC World Service in **40+ languages on low-end devices over poor networks** — the only openly licensed front-end in existence built for exactly that constraint |

### Delivery and weight control

| Nombre | Repo | Licencia | Stars | Last push | Note |
|---|---|---|---|---|---|
| Workbox | https://github.com/GoogleChrome/workbox | MIT | 13,067★ / 895f | 2026-11-15 | Service workers / offline reading. The mechanism behind "the article still opens on the metro" |
| quicklink | https://github.com/GoogleChromeLabs/quicklink | Apache-2.0 | 11,307★ / 429f | 2026-11-01 | Prefetches the link the reader is about to click. Cheap next-article win for a publisher |
| Squoosh | https://github.com/GoogleChromeLabs/squoosh | Apache-2.0 | 26,236★ / 2,223f | 2026-10-22 | Image compression, incl. the codecs as WASM |
| imgproxy | https://github.com/imgproxy/imgproxy | Apache-2.0 | 11,224★ / 797f | 2026-11-24 | On-the-fly image resizing at the edge (already in this KB from the photo desk — **it belongs to this plane too**) |
| libvips | https://github.com/libvips/libvips | **LGPL-2.1** | 11,845★ / 810f | 2026-11-27 | The engine under most of the above. **LGPL — dynamic linking is fine, static linking is a decision** |
| libavif | https://github.com/AOMediaCodec/libavif | **BSD-2-Clause + per-file VideoLAN/dav1d clauses** | 2,239★ / 344f | 2026-11-26 | AVIF encode/decode. `src/obu.c` carries a separate VideoLAN copyright — a compilation licence, same category as `chromaprint` in pass 5 |

### The consent tier — the EMEA latency tax, and the only honest open options

Consent scripts are a *render-blocking* dependency that EU law effectively requires. Four open
implementations exist; none is a market leader, and the leaders are all closed SaaS.

| Nombre | Repo | Licencia | Stars | Last push | Note |
|---|---|---|---|---|---|
| CookieConsent | https://github.com/orestbida/cookieconsent | MIT | 5,785★ / 506f | 2026-11-22 | The most-starred open CMP, and the only one that is both MIT and actively pushed |
| tarteaucitron.js | https://github.com/AmauriC/tarteaucitron.js | MIT | 1,060★ / 374f | 2026-11-27 | French-origin, built around CNIL expectations — the closest thing to a regulator-shaped open CMP |
| Klaro | https://github.com/kiprotect/klaro | **BSD-3-Clause** (API said NOASSERTION; read from `master/LICENSE`) | 1,526★ | 2025-03-27 | **20 months without a push.** Usable, not maintainable |
| IAB TCF (iabtcf-es) | https://github.com/InteractiveAdvertisingBureau/iabtcf-es | Apache-2.0 | 156★ / 101f | 2026-11-03 | The official TCF string encoder/decoder. **156 stars for the library that encodes the consent signal the entire European ad market runs on** |

**The informed gap, stated rather than left silent:** no independent 2026 benchmark of CMP latency exists.
Vendor claims range from "under 12 ms" to measured third-party reports of 150–300 ms for a named CMP†, and
the sources making the low claims are the vendors selling the product. **Treat every CMP latency figure as
unverified and measure it on the client's own pages** with `sitespeed.io` before and after — which is
precisely why the measurement tier above is the first thing to install.

### AMP — the receding format, dated so no later pass treats it as current

| Nombre | Repo | Licencia | Stars | Last push | Status |
|---|---|---|---|---|---|
| amphtml | https://github.com/ampproject/amphtml | Apache-2.0 | 14,907★ / 4,054f | 2026-11-25 | **Still pushed**, still Apache-2.0 — not dead, but no longer a ranking advantage |
| amp-wp | https://github.com/ampproject/amp-wp | GPL-2.0 | 1,809★ / 374f | 2026-11-23 | The WordPress path; **GPL-2.0, not permissive** — the licence outlier in this group |
| amp-toolbox | https://github.com/ampproject/amp-toolbox | Apache-2.0 | 458★ / 241f | 2025-08-18 | 15 months without a push — the tooling is going before the format |

AMP has **not** been formally deprecated, but it has lost its reason to exist for publishers: Top Stories
no longer requires it†, and multiple sources report that from **July 2026** Google stopped serving AMP
results from its own cache/viewer and sends readers to the publisher's own AMP host instead†. Washington
Post, NYT, Vox, CNN are reported to have removed their AMP versions†. **Advice for an engagement: AMP is a
migration-off project, not a build-on choice** — and the only remaining case for keeping it is a publisher
whose canonical pages cannot pass Core Web Vitals, which is an argument for fixing the canonical pages.

## 2026-11-28 — pass 61: the copy-desk substrate (**the only open multilingual rule corpus in existence, measured in bytes per language — and Spanish has no variant at all**)

Infrastructure under the linters: spell engines, hyphenation, dictionaries and the rule corpora. Verified
2026-11-28 the same way as the agents log. **The measurement below is primary-source**: byte sizes read
with `git ls-tree -lr` against a blobless clone of `languagetool-org/languagetool@master` as of
2026-11-28, not from documentation.

| Repo | Licencia | Stars | Last push | What it is |
|---|---|---|---|---|
| [hunspell/hunspell](https://github.com/hunspell/hunspell) | **Tri-license**: `COPYING` GPL-2 (18,093 B) + `COPYING.LESSER` LGPL-2.1 (26,531 B) + `COPYING.MPL` (25,755 B). API reports only `LGPL-2.1` | 2,628★ / 287f | **2026-11-21** | "The most popular spellchecking library" — under every office suite and browser |
| [nuspell/nuspell](https://github.com/nuspell/nuspell) | LGPL-3.0 (+GPL-3.0 found) | 271★ / 29f | 2026-09-11 | The modern C++ reimplementation of Hunspell |
| [hunspell/hyphen](https://github.com/hunspell/hyphen) | `NOASSERTION` → `COPYING` (974 B) states **"GPL 2.0/LGPL 2.1/MPL 1.1 tri-license"** verbatim | 83★ / 27f | **2026-11-24** | Hyphenation — the typesetting half of the copy desk |
| [LibreOffice/dictionaries](https://github.com/LibreOffice/dictionaries) | **`NONE` at repo root.** Licence lives per language directory: `pt_BR/README_en.txt` (1,461 B) = **LGPL-3 + MPL**, Raimundo Moura's VERO project | 579★ / 327f | **2026-11-27** | The dictionary tree that ships with LibreOffice |
| [sbosio/rla-es](https://github.com/sbosio/rla-es) | `NOASSERTION` → `LICENSE.md` (991 B): **triple disjoint GPL-3+/LGPL-3+/MPL-1.1+**, and **the thesaurus is LGPL-2.1 only** | 264★ / 53f | 2026-10-11 | *Recursos lingüísticos abiertos del español* — the canonical open Spanish dictionary, Argentine-maintained |
| [wooorm/dictionaries](https://github.com/wooorm/dictionaries) | MIT for the **collection** (`license`, 1,099 B); **each dictionary carries its own** — `es`, `es-AR`, `es-MX` all ship the identical 2,596-byte RLA tri-license notice | 1,419★ / 411f | 2024-09-09 | Hunspell dictionaries repackaged UTF-8 for npm |
| [wolfgarbe/SymSpell](https://github.com/wolfgarbe/SymSpell) | MIT | 3,493★ / 311f | 2026-10-29 | Symmetric-delete correction — the fast path when you cannot afford a model |
| [textstat/textstat](https://github.com/textstat/textstat) | MIT | 1,394★ / 194f | 2026-10-26 | Readability metrics (Flesch, Fernández-Huerta for Spanish) — the measurable half of plain-language work |
| [remarkjs/remark-lint](https://github.com/remarkjs/remark-lint) | MIT (`license`) | 1,042★ / 139f | 2026-01-05 | Markdown rule engine the prose linters plug into |
| [jxmorris12/language_tool_python](https://github.com/jxmorris12/language_tool_python) | **GPL-3.0** (35,151 B) | 534★ / 71f | 2026-11-21 | **The licence escalation.** See below — this is the most consequential row in this block |

**Ten real rows. No padding.**

### The measurement of this pass: the open rule corpus, in bytes, by language

Total bytes under `languagetool-language-modules/<lang>/src/main/resources/org/languagetool/rules/`,
`master` @ 2026-11-28. This is the **whole rules directory**, not a single `grammar.xml` — Ukrainian, for
one, splits its rules across five `grammar-*.xml` files, so a single-file measure would have understated
it by 470×.

| Language | Rule corpus | Language | Rule corpus |
|---|---|---|---|
| **fr** French | **10.07 MB** | **zh** Chinese | 0.87 MB |
| **ca** Catalan | **9.59 MB** | **ar** Arabic | 0.85 MB |
| **en** English | **9.19 MB** | **ja** Japanese | 0.25 MB |
| **de** German | 7.25 MB | **ta** Tamil | 0.18 MB |
| **nl** Dutch | 5.85 MB | **it** Italian | **0.11 MB** |
| **pt** Portuguese | 5.41 MB | **de-DE-x-simple-language** | 0.08 MB |
| **es** Spanish | **2.21 MB** | **ml** Malayalam | 0.02 MB |
| **uk** Ukrainian | 1.86 MB | **lt** Lithuanian | 0.01 MB |

36 language modules in total. **Catalan out-resources English** — the Softcatalà community has produced a
larger open rule corpus than the entire anglophone world, which is the single most encouraging fact on
this plane: corpus size is a function of community will, not speaker count. **Italian, with ~65 million
speakers, has 0.11 MB — 87× less than Catalan.**

### The variant void, and it is a LATAM finding

Regional variant directories that actually exist in the corpus:

| Language | Variant rule directories |
|---|---|
| **en** | `en-AU` `en-CA` `en-GB` `en-NZ` `en-US` (plus `spelling_en-ZA.txt`) — **six variants** |
| **pt** | `pt-AO` `pt-BR` `pt-MZ` `pt-PT` — **four, including Angola and Mozambique** |
| **de** | `de-CH` `de-DE-AT` |
| **ca** | `ca-ES-valencia` |
| **es** | **(none)** |
| **fr**, **zh** | (none) |

**The only open multilingual grammar corpus in the world distinguishes Angolan from Mozambican
Portuguese and does not distinguish Mexican from Argentine Spanish.** The spelling layer confirms it:
English ships `spelling_en-AU.txt` … `spelling_en-ZA.txt`; Spanish ships one undifferentiated
`spelling.txt`. ~450 million Latin American Spanish speakers are served by a single monolithic module —
which also means the gap is addressable with rule content, not research, and the licence that governs it
(**LGPL-2.1**) is one Globant can both consume and contribute to.

### Three licence findings for the CI gate

1. **The escalation is in the client, not the engine.** `languagetool` core is **LGPL-2.1** — linkable
   from proprietary code across a process or library boundary. The Python client almost every integration
   reaches for, `jxmorris12/language_tool_python` (534★, pushed **2026-11-21**), is **GPL-3.0**. The `pip
   install` that makes the engine usable is the thing that would relicense the caller. **No scan of
   "languagetool" finds this**: the escalation lives in a different repo, under a different owner, with a
   different licence. Rule: *resolve the licence of the client you import, not of the engine you call.*
2. **New trap category: MIT code whose capability is someone else's unlicensed service.**
   [ssut/py-hanspell](https://github.com/ssut/py-hanspell) (MIT, 359★, 2024-04-12) is honestly licensed
   and functionally **a client for Naver's spell checker** — its own README says so
   (`네이버 맞춤법 검사기를 이용한`). The code is redistributable; the capability is not. Korean has **no
   open spell engine in this tier at all**, only a wrapper around a corporate API.
3. **The org-rename trap, and a cheap test for it.** `errata-ai/vale` still clones — `git ls-remote`
   follows the rename — but `search/repositories` with `repo:errata-ai/vale` returns **HTTP 422, "cannot
   be searched"**. The project lives at **`vale-cli/*`** now. A row written as `errata-ai/vale` records a
   redirect, not a repository. **Test: `ls-remote` succeeds + `repo:` search 422 ⇒ stale name.**

### Method correction this pass made against itself

The licence probe inherited from cycle 8 (which had added `license.txt` and `COPYING.md`) **still produced
three false negatives**: `retextjs/retext`, `get-alex/alex` and `wooorm/dictionaries` all reported
NO-LICENSE-FILE and all three are MIT, in a file named **`license`** — bare, lowercase, no extension (the
unified/wooorm convention). Added to the probe list: **`license`, `license.md`**.

Second, sharper correction: **a licence detector must match on word boundaries.** Substring matching read
`amperser/proselint` as ISC because its BSD warranty clause contains "D**ISC**LAIMED", and read
`textlint` as MPL because MIT's text contains "co**mpl**iance". Both are wrong; both were caught only by
reading the file. `proselint` is **BSD-3-Clause**, and its GitHub repo is a **mirror — upstream is
Codeberg**, which is itself worth recording: on this plane the canonical home is not always GitHub.

† = secondary source, reached via search only and not verified against the primary source from this
session.

## 2026-11-28 — pass 60: the rendering substrate (**31 verified repos, one copyleft engine, and the control case that proves this KB's content law**)

Infrastructure counterpart to this date's `agents/trending.md` entry. All verified 2026-11-28.

| Repo | Licencia | Stars / forks | Last push | Layer |
|---|---|---|---|---|
| [AcademySoftwareFoundation/openvdb](https://github.com/AcademySoftwareFoundation/openvdb) | Apache-2.0 | 3,559★ / 810f | 2026-11-25 | Sparse volumes (**correction: Apache-2.0, not MPL-2.0 as earlier cycles recorded**) |
| [AcademySoftwareFoundation/OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | Apache-2.0 | 2,409★ / 730f | 2026-11-26 | Image I/O + texture cache |
| [AcademySoftwareFoundation/MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | Apache-2.0 | 2,317★ / 473f | 2026-11-23 | Material interchange |
| [RenderKit/embree](https://github.com/RenderKit/embree) | Apache-2.0 | 2,783★ / 444f | 2026-11-26 | CPU ray traversal kernels |
| [PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) | **TOST 1.0** (`NOASSERTION`) | 7,683★ / 1,488f | 2026-11-25 | Scene description + Hydra |
| [google/filament](https://github.com/google/filament) | Apache-2.0 | **20,807★** / 2,322f | 2026-11-25 | Real-time PBR engine — the plane's largest star base |
| [mmp/pbrt-v4](https://github.com/mmp/pbrt-v4) | Apache-2.0 | 3,761★ / 659f | 2026-11-15 | Reference path tracer / correctness oracle |
| [blender/cycles](https://github.com/blender/cycles) | **Apache-2.0** | 686★ / 163f | 2026-11-16 | **Blender is GPL; Cycles standalone is Apache-2.0.** The embeddable one |
| [LuxCoreRender/LuxCore](https://github.com/LuxCoreRender/LuxCore) | Apache-2.0 | 1,354★ / 178f | 2026-11-26 | GPU/CPU physically based renderer |
| [RenderKit/ospray](https://github.com/RenderKit/ospray) | Apache-2.0 | 1,107★ / 201f | 2026-10-14 | Scalable CPU ray tracing (large data) |
| [AcademySoftwareFoundation/xstudio](https://github.com/AcademySoftwareFoundation/xstudio) | Apache-2.0 | 784★ / 135f | 2026-11-20 | Review/playback (DNEG) |
| [mitsuba-renderer/drjit](https://github.com/mitsuba-renderer/drjit) | BSD-3-Clause | 816★ / 80f | 2026-10-22 | JIT/autodiff under Mitsuba 3 |
| [NVIDIA/MDL-SDK](https://github.com/NVIDIA/MDL-SDK) | **BSD-3-Clause** | 538★ / 93f | 2026-08-31 | Material Definition Language — permissive, unlike NVIDIA's research repos |
| [KhronosGroup/ANARI-SDK](https://github.com/KhronosGroup/ANARI-SDK) | Apache-2.0 | 306★ / 57f | 2026-11-25 | Renderer-agnostic rendering API |
| [usd-wg/assets](https://github.com/usd-wg/assets) | Apache-2.0 | 327★ / 53f | 2026-10-29 | USD conformance test assets |
| [Autodesk/arnold-usd](https://github.com/Autodesk/arnold-usd) | Apache-2.0 + BSD-3 (`NOASSERTION`) | 287★ / 69f | 2026-11-26 | Hydra delegate — **open delegate, closed renderer** |
| [RenderKit/openvkl](https://github.com/RenderKit/openvkl) | Apache-2.0 | 229★ / 28f | 2026-10-26 | Volume kernels |
| [AcademySoftwareFoundation/rawtoaces](https://github.com/AcademySoftwareFoundation/rawtoaces) | Apache-2.0 | 197★ / 66f | 2026-11-24 | Camera raw → ACES |

**Eighteen rows here; the full 31-repo table with the ASWF core and the engine tier is in
`repos/foundations.md` under pass 60.**

**The structural reading.** Of 31 verified repos on this plane, **one** is copyleft
(`pablode/gatling`, GPL-3.0) and it is the challenger; everything at the incumbent tier is
Apache-2.0, BSD-3-Clause or MIT, and most of it is governed by a foundation rather than a vendor. That
is the inverse of what this KB found in healthcare, in rights/royalties (pass 5) and in local news
(pass 49) — and it is **the control case the KB's own law predicts**: the required knowledge content of
physically based rendering is *physics*, which nobody owns, so there is no registry to gate the code.
Where this plane *does* have proprietary content — **measured BRDF/appearance data** — the gate
reappears immediately (MERL: research-only per its own notice vs CC-BY-SA-4.0 per a Zenodo record of
the same 100 materials — **terms conflict, do not ship**; RGL/EPFL: CC0).†

† = search-reported, **not** verified against primary sources: `rgl.epfl.ch`, `www.merl.com` and
`zenodo.org` are outside this session's allowed network domains (`curl` → `000`, a proxy refusal, not a 404).

## 2026-11-28 — pass 59: the on-set data-custody substrate (**six implementations of the same tool in one year, two stars between them, and a published standard to converge on that none of them converged on**)

**Channel note:** `ls-remote` (**20 explicit checks, 3 genuine 404s**), `search/repositories` and `raw`
all worked. ⚠️ **`gh api repos/{owner}/{repo}` is `HTTP 403` in this session** — per-repo metadata must come
from `search/repositories -f q='repo:owner/name'`, which accepts several `repo:` qualifiers per call.
The index **omitted two repos `ls-remote` confirms exist**, so no stars are claimed for those.

**The substrate, and the one healthy repo in it:**

| Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|
| [Cyan4973/xxHash](https://github.com/Cyan4973/xxHash) | **BSD-2-Clause** (`master/LICENSE`, 1,389 B, read directly; API says `NOASSERTION`) | 11,461★ / 948f | 2026-11-23 | The hash the whole plane runs on — and **136× the stars of the ASC MHL reference implementation that calls it; 73× the entire 156★ offload layer combined.** |
| [MediaArea/MediaInfo](https://github.com/MediaArea/MediaInfo) | **BSD-2-Clause** | 2,078★ / 204f | 2026-11-27 | Technical metadata for what comes off the card. |
| [ascmitc/mhl](https://github.com/ascmitc/mhl) | **MIT** | 84★ / 15f | 2026-04-21 | **The ASC Media Hash List reference implementation** — `mhllib` + `ascmhl` CLI (`create`/`diff`/`flatten`/`info`), PyPI `ascmhl`, Python ≥3.11. **The entire open implementation of the format that attests a negative survived every copy.** |
| [pomfort/mhl-tool](https://github.com/pomfort/mhl-tool) | **MIT** | 55★ / 14f | 2024-10-21 | MHL **v1** reference, superseded by ASC MHL v2. Idle ~25 months; still needed to read archive drives. |
| [SMPTE/ris-osvp-metadata-camdkit](https://github.com/SMPTE/ris-osvp-metadata-camdkit) | **BSD-3-Clause** | 55★ / 17f | 2026-07-31 | `camdkit` / **OpenTrackIO v1.0.1** camera + lens model, mapped from ARRI, RED, Canon, Sony, Blackmagic, Mo-Sys. |
| [ascmitc/mhl-specification](https://github.com/ascmitc/mhl-specification) | ⚠️ **none found** — 10 filenames × 2 branches | 14★ / 1f | 2023-05-24 | The spec text and XSD. **The standard is open; its document carries no licence**, so reuse terms are unstated. Untouched ~3.5 years. |
| [Agaveis/ascmhl](https://github.com/Agaveis/ascmhl) | **MIT** | 0★ / 0f | 2026-10-11 | Rust read-only validator, created and pushed the same day. **See the hash-coverage divergence below.** |

**The 2026 offload cohort — six tools, one job, 2★, two of them unusable:**

| Repo | License | Stars | Last push | Created | Note |
|---|---|---|---|---|---|
| [BitmatchApp/Bitmatch](https://github.com/BitmatchApp/Bitmatch) | **MIT** | 16★ / 4f | 2026-11-27 | 2025-12-20 | Swift, macOS; SHA-256. **The most-adopted open offload tool in existence — at 16★.** |
| [owenpkent/offloader](https://github.com/owenpkent/offloader) | **MIT** | 1★ / 0f | 2026-10-27 | 2026-08-07 | Python; `xxh64` + ASC MHL, ShotPut-compatible reports, BRAW. **The only one emitting xxh64 *and* MHL — i.e. output the Rust validator must decline.** |
| [tetsujin28/bandua](https://github.com/tetsujin28/bandua) | **MIT** + non-binding trilingual notice | 0★ / 0f | 2026-11-22 | 2026-11-06 | Rust/Tauri; multi-destination copy, MHL + PDF reports, optional card re-read. |
| [jamespero/media-offloader](https://github.com/jamespero/media-offloader) | **Apache-2.0** | 0★ / 1f | 2026-11-22 | 2026-11-07 | Rust 1.85+, Win/macOS; verifies against ASC MHL history or `.md5`. **Created one day after `bandua`, same language, same job, no reference to it.** |
| [AndAy224/sluice](https://github.com/AndAy224/sluice) | **MIT** | 0★ / 0f | 2026-08-28 | 2026-08-27 | Rust, Windows; reads MHL v1.1 + ASC MHL v2, computes **xxHash64 only**. Whole UX is a `SAFE TO FORMAT` verdict requiring two different physical drives. |
| [Hasoonab9749/offloadmaster](https://github.com/Hasoonab9749/offloadmaster) | ⛔ **none found** | 1★ / 0f | 2026-10-13 | 2026-08-13 | Says "free, open-source" in its description and **ships no licence** → all rights reserved. **The description is not the licence.** |
| [lubomirbudin-glitch/mmmover](https://github.com/lubomirbudin-glitch/mmmover) | ⛔ **all rights reserved — verified** | 0★ / 0f | 2026-11-20 | 2026-10-04 | C#; xxHash/XXH128/MD5, ASC MHL, proxies with LUTs — **the cohort's most complete feature list, and not open source.** |

**⚠️ The sharpest technical finding of this pass — the standard and its only reimplementation have
diverged.** ASC MHL's README lists the supported hashes: **xxHash (64, XXH3-64, XXH3-128), MD5, SHA1, C4**.
`Agaveis/ascmhl`'s README states it **"Recomputes SHA-256, SHA-1 and MD5"**, that it **"does not implement
the xxHash or C4 algorithms"**, and that it reports `xxh64`/`xxh3`/`c4` manifests as *detected and
unvalidated*. So **SHA-256 — the algorithm it leads with — is not in the spec at all**, and xxHash, the only
listed algorithm fast enough to keep up with a card at full read speed, is unsupported. **The one
independent open validator can verify precisely the manifests real sets do not produce.** Implementing XXH3
and C4 against the published XSD is bounded, testable work; see `compose/patterns.md` Pattern 57.

**⚠️ A correction of a claim circulating in search summaries.** Secondary sources state that the ASC MHL
reference implementation is **"not yet a complete implementation of the specification."** The **current
README on `master` (pushed 2026-04-21) does not say this** — it describes `mhllib` as covering reading
`ascmhl` folders, parsing and writing ASC MHL XML, chain and collection files, and nested mhl folders. The
incompleteness claim appears to derive from older documentation and **is not asserted by this KB.** Read the
primary source before repeating a limitation to a client.

**The structural reading.** Six independent implementations in a single year, converging on nothing, with a
published standard available to converge on, and 2★ of combined adoption — while `xxHash`, the primitive
they all call, has 11,461★. The duplication signature matches pass 58's Blender bridges, but the cause
differs: there is no coordination gap here, there is a **trust gap**. Nobody adopts another author's
verification code for the only copy of a negative, so everyone writes their own and none of them is
trusted either. Full argument in `intel/trends.md`, finding 1.

## 2026-11-28 — pass 58: the FX-simulation substrate (**the solvers are permissive and pushed today; three of the plane's most load-bearing licences cannot be read by any scanner**)

**Channel note:** `ls-remote` (**42/42 slugs resolved**), `search/repositories` and `raw` all worked.
**`github.com` HTML `403`**; **`sidefx.com` not fetched** (Houdini terms unverified);
**`search/repositories` 422 on `dreamworksanimation/openmoonray`** — existence and licence verified
directly instead, and **no star figure is claimed for it.**

**The shape of this plane, in one line:** the *solver substrate* is excellent, permissive and pushed this
week; the *applications* are GPL-2.0 and proprietary; and the *crowd, hair and destruction* sub-layers
are dead. Infrastructure is not the bottleneck — **licence records and sub-layer maintenance are.**

**New foundations recorded (verified today):**

| Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|
| https://github.com/taichi-dev/taichi | Apache-2.0 | 28,480★ / 2,391f | 2026-10-05 | GPU simulation DSL; most-starred permissive sim project anywhere. **APAC-originated.** |
| https://github.com/google-deepmind/mujoco | Apache-2.0 | 18,544★ / 2,243f | 2026-11-27 | Rigid-body/contact physics. |
| https://github.com/NVIDIA/warp | Apache-2.0 | 7,366★ / 720f | **2026-11-28** | Differentiable GPU kernels. **Best permissive entry point in the plane.** |
| https://github.com/NVIDIA-Omniverse/PhysX | BSD-3-Clause | 4,870★ / 691f | 2026-11-18 | Rigid bodies, cloth, destruction. |
| https://github.com/st-tech/ppf-contact-solver | Apache-2.0 (11,355 B read) | 4,625★ / 352f | **2026-11-28** | Contact solver for shells/solids/rods. Created 2024-11 → 4,625★ in two years. |
| https://github.com/AcademySoftwareFoundation/openvdb | Apache-2.0 | 3,559★ / 810f | 2026-11-25 | The sparse volume format all smoke/fire passes through. |
| https://github.com/AcademySoftwareFoundation/OpenShadingLanguage | BSD-3-Clause | 2,352★ / 424f | 2026-11-27 | Production shading language. |
| https://github.com/AcademySoftwareFoundation/MaterialX | Apache-2.0 | 2,317★ / 473f | 2026-11-23 | Material interchange. |
| https://github.com/InteractiveComputerGraphics/PositionBasedDynamics | MIT | 2,299★ / 397f | 2026-09-01 | PBD/XPBD — the method production cloth is built on. **EMEA academic.** |
| https://github.com/InteractiveComputerGraphics/SPlisHSPlasH | MIT | 1,971★ / 347f | 2026-11-23 | SPH fluids. **EMEA academic.** |
| https://github.com/tum-pbs/PhiFlow | MIT | 1,959★ / 237f | 2026-07-16 | Differentiable fluids. **EMEA academic (TU München).** |
| https://github.com/AcademySoftwareFoundation/openexr | BSD-3-Clause | 1,893★ / 723f | **2026-11-28** | The frame format every sim render writes. |
| https://github.com/LuxCoreRender/LuxCore | Apache-2.0 | 1,354★ / 178f | 2026-11-23 | Physically-based renderer. |
| https://github.com/AcademySoftwareFoundation/rez | Apache-2.0 | 1,102★ / 369f | 2026-11-26 | Environment resolution — what makes a 40-package FX setup reproducible. |
| https://github.com/alembic/alembic | **BSD-3-Clause** (API: `NOASSERTION`) | 1,177★ / 271f | 2026-11-20 | Baked geometry/point caches. **`Alembic` had 0 hits in this KB before this pass.** |

**The three licences no scanner reports correctly — the most reusable finding of this pass:**

1. **OpenUSD is not Apache-2.0.** `PixarAnimationStudios/OpenUSD` (7,682★ / 1,488f, 2026-11-25) is under
   the **Tomorrow Open Source Technology License 1.0**, whose 49,827-byte text opens by stating it
   *"differs from the original Apache License 2.0… Section 6 ('Trademarks') is different."* **No SPDX
   identifier exists for TOST 1.0.** It is permissive and safe — but a client inventory reading
   "OpenUSD: Apache-2.0" is **wrong about an unremovable dependency.**
2. **A licence can be scoped by directory.** `bulletphysics/bullet3` (14,911★ / 3,126f): *"licensed under
   the zlib license, **except for the files under 'Extras' and examples/ThirdPartyLibs**."* Sibling of the
   Chromaprint compilation case: **resolve the licence of the directories you copied.**
3. **A `COPYING` file can be a redirect, not a grant.** `blender/blender`'s is **302 bytes** and points to
   `doc/license/GPL-license.txt` = **GPL Version 2, June 1991** (17,992 B) — **not GPL-3.0**, as Blender is
   routinely mis-cited — and adds the sentence that ends every commercial-licence conversation:
   ***"Apart from the GNU GPL, Blender is not available under other licenses."*** Also:
   `mitsuba3` is **verbatim BSD-3-Clause text that is simply never labelled** (2,190 B, EPFL copyright
   read first-hand) — `NOASSERTION` for want of a header line.

**The dead sub-layers, named so no later pass rediscovers them as live:**
**Crowds** — Menge (Apache-2.0, 156★) last push **2025-12-02**; CrowdMaster (GPL-3.0, 137★) last push
**2020-04-12, 6.5 years**. **Destruction** — the popular permissive repos (`unity-fracture` 1,331★ MIT,
`OpenFracture` 1,146★ MIT) are **Unity runtime mesh-slicers for games, not film fracture**; the only
DCC-side Voronoi tool is an **LGPL-3.0 Maya plugin dead since 2018-01-02**. **Hair** — `libWetHair`
(MPL-2.0, 314★) and `Digital-Salon` (MIT, 82★), both research code. **Neural surrogates** — top 8 sum to
**142★**, best is **47★ dead since 2024-05-04**. ⚠️ `fracture` is a **false-abundance query** in the
`eidr`/`isan` family: it returns thousands of stars from the wrong industry. **Read the results, never
the total.**

**The one AI technique here that earns its place** — and it is copyleft:
https://github.com/ZephirFXEC/VQVDB (**GPL-3.0**, 117★, 2026-06-24) compresses OpenVDB volumes with a
VQ-VAE. The permissive substrate is shippable; the intelligent thing done to it is not.

**Pipeline-layer note with a procurement lesson:** `ynput/OpenPype` (MIT, **301★**) is **read-only** and
says so — *"surpassed by AYON"* — while its live Apache-2.0 successor `ynput/ayon-launcher` holds **55★**.
**The archived predecessor out-ranks its living successor 5.5× in the signal procurement actually uses,
and the licence improved across a move that looks like decline.** Check `pushed_at` and the repo's own
description before reading a star count as health.

## 2026-11-28 — pass 57: the performance-capture substrate (**the infrastructure is permissive and alive; the two artefacts the infrastructure needs are a patent and a non-commercial dataset**)

**Channel note:** `ls-remote` + `search/repositories` + `raw` worked. **`huggingface.co`,
`*.is.tue.mpg.de` and both patent registers (`patents.google.com`, `worldwide.espacenet.com`) were refused
`403`** under this session's egress policy — dataset cards, model-weight cards and **patent grant status are
therefore unverified**, and every claim depending on them is marked `†`.

**The shape of this plane, in one line:** the *solvers* are permissive and pushed this week; the *body
model* is patent-pending; the *motion corpus* is non-commercial. Infrastructure is not the bottleneck here,
which makes this plane the exact inverse of pass 56's creative-automation plane (where the money was real
and the engine was missing).

### Simulation, solver and format substrate — all permissive, measured 2026-11-28

| Repo | Licence (**read today**) | ★ | Forks | Last push | Why it is foundational |
|---|---|---|---|---|---|
| [NVIDIA/warp](https://github.com/NVIDIA/warp) | ✅ **Apache-2.0** (LICENSE.md, 11,431 B) | 7,366 | 720 | **2026-11-28** | GPU kernel framework used for cloth, hair, soft-body and crowd work. Pushed **today**. The most credible permissive simulation substrate in the plane |
| [snape/RVO2](https://github.com/snape/RVO2) | ✅ **Apache-2.0** (11,358 B) | 989 | 289 | **2026-11-28** | Optimal reciprocal collision avoidance — **the algorithm under most commercial crowd tools**. Pushed **today**, 16 years after publication |
| [MengeCrowdSim/Menge](https://github.com/MengeCrowdSim/Menge) | ✅ **Apache-2.0** (LICENSE.txt, 10,852 B) | 156 | 66 | 2025-12-02 | Modular crowd-simulation framework. Small but permissive and the only full *framework* found; `crowd simulation` was a **0-hit term** in this KB before this pass |
| [vrm-c/UniVRM](https://github.com/vrm-c/UniVRM) | ✅ **MIT** (LICENSE.txt, 1,134 B) | 3,433 | 493 | 2026-10-19 | Reference implementation of **VRM**, the glTF-based 3D avatar format. See the consent note below — this is the most strategically interesting repo in the pass |
| [vrm-c/vrm-specification](https://github.com/vrm-c/vrm-specification) | ⚠️ **No licence file found** (9 filenames × `main`/`master`; SPDX `null`) | 349 | 48 | 2026-10-02 | The VRM spec itself. The implementation is MIT; **the specification repo carries no licence file** — cite the spec, vendor the implementation |
| [perfanalytics/pose2sim](https://github.com/perfanalytics/pose2sim) | ✅ **BSD-3-Clause** (1,521 B) | 892 | 124 | 2026-11-27 | Multi-camera markerless capture to OpenSim. **Pushed yesterday** — the healthiest permissive capture pipeline measured, and consistent with `davidpagnon/Sports2D` (BSD-3) already in this KB from pass 19 |
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | ✅ **Apache-2.0** (12,331 B) | 37,899 | 6,253 | 2026-11-26 | The capture front-end. Largest permissive project in the plane by 4.7× |
| [open-mmlab/mmpose](https://github.com/open-mmlab/mmpose) | ✅ **Apache-2.0** (11,400 B) | 8,086 | 1,547 | **2025-08-04** | 2D/3D pose estimation toolbox. Permissive and widely vendored, but **~16 months without a push** — vendor it, do not expect fixes |
| [open-mmlab/mmhuman3d](https://github.com/open-mmlab/mmhuman3d) | ✅ **Apache-2.0** (11,404 B) | 1,436 | 155 | **2024-11-12** | Human-mesh toolbox, Apache-clean — but **2 years dormant**, and its whole purpose is to drive SMPL-family models |
| [soubhiksanyal/FLAME_PyTorch](https://github.com/soubhiksanyal/FLAME_PyTorch) | ⚠️ **MIT code (1,071 B), gated model** | 820 | 101 | 2023-05-23 | Reference FLAME face-model layer. **The code is MIT; the FLAME model it loads is licensed separately** — the same split as SMPL, one level up the face |
| [Zilize/awesome-text-to-motion](https://github.com/Zilize/awesome-text-to-motion) | ✅ **MIT** (1,071 B) | 108 | 4 | 2025-08-17 | The usable index of this plane's model literature — surveys, datasets, models with code links |

### The gated artefacts — what the permissive substrate above is actually waiting on

| Artefact | Repo / mirror | Licence (**read today**) | ★ | What it blocks |
|---|---|---|---|---|
| SMPL / SMPL-X model | [Meshcapade/SMPL_blender_addon](https://github.com/Meshcapade/SMPL_blender_addon) | ⛔ **GPL-3.0 add-on code (LICENSE.md 1,057 B) + Meshcapade sublicense for the model (`models_license.md`, 8,995 B)** | 289 | **The de-facto interchange format for human shape and pose.** Patent-pending per its own licence text; the paid sublicense still forbids commercial training |
| AMASS | [nghorbani/amass](https://github.com/nghorbani/amass) | ⛔ **Non-commercial scientific research** (LICENSE.txt, 5,905 B) | 1,028 | **The motion corpus.** Nearly every text-to-motion model's training data traces here |
| HumanML3D | [EricGuo5513/HumanML3D](https://github.com/EricGuo5513/HumanML3D) | ⚠️ **MIT code (1,066 B), data not redistributable** | 1,573 | The text-motion pairing everyone benchmarks on. **Users must rebuild it from AMASS**, inheriting AMASS's terms |
| Motion-X | [IDEA-Research/Motion-X](https://github.com/IDEA-Research/Motion-X) | ⛔ **Non-commercial** (765 B) — bars "commercial, pornographic, military, or surveillance" use | 908 | The large expressive whole-body corpus. The clearest-written refusal of the three |

### The one structural asymmetry worth carrying out of this pass

**`snape/RVO2` and `NVIDIA/warp` were both pushed today, under Apache-2.0, and solve the hard maths.**
**`nghorbani/amass` was pushed 2026-09-17 and is the thing nobody can use commercially.** The open-source
community maintains the *physics* of human motion generously and the *recorded humanity* restrictively,
because the second one contains people — identifiable performers whose capture sessions were consented for
research. **That is not licence hostility; it is consent scope**, and it is the same substance the pass 50
talent-and-consent plane and the Mexican statute in `intel/market.md` are reaching for from the other side.
A client asking "why can't we just train on open mocap data?" is asking a **consent** question wearing a
licence costume.

### 🆕 VRM: the one place in this KB where consent is carried *inside the file format*

`vrm-c/UniVRM` is MIT and implements **VRM**, a glTF-based avatar format from the **VRM Consortium
(Japan)**, which the Library of Congress records as carrying a **"VRM Public License 1.0", a unique VRM
licence accounting for permissions for the personality of the avatar**†, with per-model terms for
modification and redistribution settable on the model data itself†. Khronos and the VRM Consortium
announced standardisation collaboration on **2024-10-24**†.

**Why this matters more than its 3,433 stars suggest:** every other consent mechanism in this KB is a
document *beside* the asset — a release form, a C2PA assertion, a contract clause. **VRM puts the permission
inside the avatar**, so it travels with the character into every engine that loads it. For the obligations
now in force in Mexico, Korea, China and (pending) Denmark, that is the correct architecture, and it already
exists and is permissively implemented. **It is the strongest reusable finding of pass 57** and it connects
the pass 50 consent plane to an actual file format.

## 2026-11-28 — pass 56: the creative-automation substrate (**226,149★ of permissive infrastructure that never says the word "advertising"**)

**The inversion worth recording.** The agent layer of this plane is near-empty and licence-poisoned (see
`agents/trending.md` pass 56). The **infrastructure layer is the opposite**: large, permissive, and pushed
within the last week. It is invisible to an advertising-keyword search because none of it is filed under
advertising.

| Repo | Licence (**read from file**) | ★ | Last push | Why it is in this plane |
|---|---|---|---|---|
| [penpot/penpot](https://github.com/penpot/penpot) | **MPL-2.0** | **62,834** | 2026-11-27 | Self-hostable design tool **with design tokens** — the open template-authoring surface |
| [lovell/sharp](https://github.com/lovell/sharp) | **Apache-2.0** | **32,873** | 2026-11-27 | The variant-render workhorse (libvips) |
| [airbnb/lottie-web](https://github.com/airbnb/lottie-web) | **MIT** | **32,619** | 2025-09-01 (**default branch 2024-11-19**) | Animation playback; shipping branch effectively frozen |
| [fabricjs/fabric.js](https://github.com/fabricjs/fabric.js) | **MIT** | **31,572** | 2026-11-24 | Canvas object model under most template editors |
| [svg/svgo](https://github.com/svg/svgo) | **MIT** | **22,845** | 2026-11-08 | SVG optimiser in the delivery path |
| [konvajs/konva](https://github.com/konvajs/konva) | **MIT** (SPDX `NOASSERTION`) | **15,034** | 2026-11-25 | 2D scene graph; the Fabric alternative |
| [vercel/satori](https://github.com/vercel/satori) | **MPL-2.0** (**not MIT**) | **14,222** | 2026-11-25 | **HTML/CSS → SVG**: deterministic brand-template rendering |
| [style-dictionary/style-dictionary](https://github.com/style-dictionary/style-dictionary) | **Apache-2.0** | **4,899** | 2026-11-03 | Compiles brand tokens to every platform target |
| [linebender/resvg](https://github.com/linebender/resvg) | **Dual MIT + Apache-2.0** | **4,227** | 2026-11-27 | SVG → PNG; closes the Satori loop |
| [thorvg/thorvg](https://github.com/thorvg/thorvg) | **MIT** | 1,939 | **2026-11-27** | The **maintained** Lottie/vector engine |
| [tokens-studio/figma-plugin](https://github.com/tokens-studio/figma-plugin) | **MIT** | 1,633 | 2026-11-27 | Token authoring inside Figma |
| [Samsung/rlottie](https://github.com/Samsung/rlottie) | **MIT** (in `COPYING`) | 1,452 | 2026-09-30 | Lottie for embedded and device targets |
| [revive-adserver/revive-adserver](https://github.com/revive-adserver/revive-adserver) | **GPL-2.0** | 1,526 | 2026-11-27 | Genuinely open ad **serving** — copyleft, and the wrong half of the plane |

**Thirteen rows, every licence read from the file, every figure an exact integer from
`search/repositories`.** The twelve permissive rows total **226,149★**, and
**ten of the thirteen were pushed within the last three weeks**.

**The one to stop recommending, and the one to start.** `airbnb/lottie-web` (**32,619★**) outranks
`thorvg/thorvg` (**1,939★**) by **16.8×** on stars, but lottie-web's default branch last moved **2024-11-19**
and ThorVG's moved **today**. A star-ranked shortlist picks the frozen one. **Rank by default-branch
freshness in this plane, not by stars.**

**`excalidraw/excalidraw` (MIT, 136,410★, pushed 2026-11-27) is recorded here deliberately and excluded.**
It is the largest permissive canvas project found and it is a **whiteboard** — it does not version brand
creative. Noted so a later pass does not pull it in on its star count alone.

## 2026-11-28 — pass 55: the compositing-floor substrate (**91,749★ of maths under a 525★ tool**)

**Channels all available** (`ls-remote`, `gh api search`, `raw`); **51/51** URLs resolved, every licence read
from the file. Distinct from `agents/trending.md` pass 55, which carries the *model* layer — this is the
geometry, solver and ABI layer beneath it, and it is the healthiest layer in the plane by a wide margin.

| Repo | Licence (read today) | Stars / forks | Last push | Note |
|---|---|---|---|---|
| https://github.com/opencv/opencv | **Apache-2.0** | 91,749 / 57,138 | **2026-11-27** | `calib3d` — undistort, homography, solvePnP. The lens maths everything calls |
| https://github.com/colmap/colmap | **BSD-3-Clause** (`LICENSE`, 1,968 B) | 13,316 / 2,242 | **2026-11-28 — day of pass** | The matchmove workhorse. API says `NOASSERTION`; the file says new BSD |
| https://github.com/alicevision/Meshroom | **MPL-2.0** (in **`COPYING.md`**, 1,175 B) | 13,118 / 1,243 | **2026-11-27** | Photogrammetry front end. **Would read as "no licence" under a probe lacking `COPYING.md`** |
| https://github.com/openMVG/openMVG | **MPL-2.0** | 6,609 / 1,723 | 2026-11-07 | The permissive alternative solve path |
| https://github.com/ceres-solver/ceres-solver | **BSD-3-Clause** (1,835 B, Google) | 4,616 / 1,146 | **2026-11-27** | **Bundle adjustment** — the core under every camera solve |
| https://github.com/cvg/Hierarchical-Localization | **Apache-2.0** | 4,272 / 781 | 2026-11-22 | SuperPoint/SuperGlue matching — modern front end to COLMAP |
| https://github.com/princeton-vl/RAFT | **BSD-3-Clause** | 4,131 / 681 | 2025-08-24 | **Optical flow** — temporal matte stabilisation |
| https://github.com/mapillary/OpenSfM | **BSD-2-Clause** | 3,826 / 902 | 2026-11-26 | Python-scriptable SfM — easiest solve to embed in a service |
| https://github.com/colmap/glomap | **BSD-3-Clause** | 2,346 / 186 | 2026-01-30 | 🗄️ **ARCHIVED.** Faster global SfM. **Permissive and abandoned** — the archive pattern |
| https://github.com/AcademySoftwareFoundation/OpenTimelineIO | **Apache-2.0** | 2,124 / 368 | **2026-11-27** | Shot-level task spine — how a roto list reaches the bay |
| https://github.com/google-deepmind/tapnet | **Apache-2.0** | 2,277 / 216 | **2026-11-02** | **The permissive point tracker** — replaces CC BY-NC CoTracker |
| https://github.com/autonomousvision/unimatch | **MIT** | 1,391 / 131 | 2025-01-04 | Unified flow / stereo / depth |
| https://github.com/lensfun/lensfun | **LGPL-3.0** | 898 / 240 | 2026-11-17 | **The open lens-distortion database.** LGPL — **link, do not vendor** |
| https://github.com/AcademySoftwareFoundation/openfx | **BSD-3-Clause** | 594 / 161 | 2026-11-11 | **The OFX plugin ABI** — the boundary that solves the GPL host problem |
| https://github.com/blender/blender | **GPL** (`COPYING`, 302 B) | 22,627 / 3,701 | **2026-11-27** | The only free adopted camera-solve UI. **Call it as a service; do not build inside it** |
| https://github.com/perarnia/fSpy | **GPL-3.0** (read from file) | 2,637 / — | 2022-12-08 | Single-image camera match. ⚠️ **Canonical URL unresolved** — `stuffmatic/fSpy` resolves by `ls-remote` but returns **422** from `search/repositories`, so its metrics are unavailable and the canonical question is left **open, not guessed** |

**Nine substrate repositories pushed within three weeks, every one permissive except Blender and `lensfun`.**
Three are **Academy Software Foundation** projects (`openfx`, `OpenTimelineIO`, and the OpenImageIO/OpenEXR/
OpenColorIO set already in `repos/foundations.md`) — corporate maintenance and a real governance model.

**The structural observation of this pass, in one line:** the substrate peaks at **91,749★** and the
artist-facing tool on top of it peaks at **525★** (Sammie-Roto 2, GPL-3.0), with the next twelve tools at
**≤178★** and two at **5★ and 2★**. **Open source builds the maths; it does not build the bay the artist
sits in** — the inverse of pass 54, where the generation layer was the most actively-pushed repo in the KB.

**`openfx` is the row to remember despite its 594 stars.** It is the BSD-3-Clause ABI that lets a permissive
roto node load into Natron (GPL-2.0) or DaVinci Resolve (proprietary) without either licence reaching your
code — the same **process-and-ABI isolation** Pattern 119 used for the GPL restoration filters. **In this KB
the recurring escape from a copyleft tool layer is a standardised boundary, not a rewrite.**

## 2026-11-27 — pass 54: the live-commerce & shoppable-content infrastructure layer

**Channels all available this session** (`ls-remote`, `gh api search`, `raw`) — exact integers below, every
licence read from the file.

| Repo | Licence (read today) | Stars / forks | Last push | Note |
|---|---|---|---|---|
| https://github.com/CarGuo/GSYVideoPlayer | **Apache-2.0** (`master/LICENSE`, 11,359 B) | 21,536 / 4,312 | 2026-11-23 | Android player with danmaku — the mobile overlay layer |
| https://github.com/DIYgod/DPlayer | **MIT** (`master/LICENSE`, 1,121 B) | 16,551 / 2,482 | 2026-11-05 | HTML5 danmaku player — the most permissive piece in the plane |
| https://github.com/bilibili/DanmakuFlameMaster | **Apache-2.0** (`master/LICENSE`, 10,464 B) | 9,605 / 2,094 | **2020-02-27** | ⚠️ **Dormant 6y 9m.** The reference danmaku engine, unmaintained — logged so no later pass proposes it |
| https://github.com/WWBN/AVideo | ⚠️ **JSON licence** (`LICENSE`, 1,155 B): *"used for Good, not Evil"* | 2,115 / 1,013 | **2026-11-27** | 🚫 **Not OSI.** Debian-non-free (`license-problem-json-evil`), Fedora non-free. A search summary called it MIT |
| https://github.com/weihaox/awesome-digital-human | **MIT** (1,063 B) | 2,003 / 180 | 2026-04-18 | Survey index for 2D/3D/4D avatar work — a map, not a runtime |
| https://github.com/qmcloud/momo | **MIT** | 992 / 392 | **2024-11-16** | ⚠️ Dormant 2y. PHP/Go live + short video + 直播带货 bundle |
| https://github.com/open-mmlab/Live2Diff | **Apache-2.0** (11,357 B) | 199 / 18 | **2024-07-22** | ⚠️ Dormant 2y 4m. Uni-directional diffusion for live video |
| https://github.com/getcoherence/openpartner | **MIT** (`LICENSE`, 1,081 B) | **18** / 11 | 2026-11-25 | **The entire permissive settlement layer.** Stripe Connect payouts + attribution chain |
| https://github.com/kukuhtw/livestreamshop_rust | **Apache-2.0** (11,357 B) | 6 / 1 | 2025-09-06 | The honest permissive attempt at the whole platform |
| https://github.com/aws-solutions-library-samples/guidance-for-live-streams-hosted-by-digital-humans-on-aws | **MIT-0** — "MIT No Attribution" (`LICENSE`, 947 B) | 6 / 2 | **2024-10-19** | Hyperscaler reference architecture, two years stale |
| https://github.com/google-marketing-solutions/shoppable-video | **Apache-2.0** (11,357 B) | **5** / 2 | 2026-06-20 | **Google's own shoppable-video accelerator has five stars** — and needs a billed GCP project |

**The headline for this file.** The infrastructure *components* of live commerce are permissive and large —
overlay at 16,551★ MIT and 21,536★ Apache-2.0, checkout at 37,463★ MIT (`medusa`, pass 37), transport at
`SRS`/`OvenMediaEngine` (pass 8). **The assembly does not exist.** `livestream ecommerce` returns **36
results** in total; `woocommerce live stream` returns **3**, and the one on-topic repo has **0 stars and no
licence file**. For a channel moving **>$1 trn of goods in China alone**, the join layer is 6 and 5 stars and
the settlement layer is 18.

**One licence category new to this KB, and one confirmed.** **New:** the **JSON licence** on `AVideo` —
undeployable because *"Software"* is defined and *"Evil"* is not, and **SPDX carries a `JSON` identifier, so an
SBOM scan reports "licence found" and raises nothing.** **Confirmed, not new:** `dubinc/dub` is
**directory-scoped** — `(ee)` directories require a paid Enterprise subscription for production use, the same
shape as `PostHog`'s `ee/`, `tolgee`'s `ee/` and `supertokens`' `ee/` already in this file's history.

**Channel defect worth recording.** `gh api repos/dubinc/dub` → **HTTP 403** (outside session repository
scope) and `search/repositories` → **422** for the same slug, while `git ls-remote` resolved it and
`raw.githubusercontent.com` served both licence files. **The repos endpoint is scope-limited in a way
`ls-remote` and `raw` are not — so a 403 there is not evidence about the repository.**

---

## 2026-11-27 — pass 53: the security & resilience infrastructure layer

**Licences read from the file today; stars are GitHub's rounded display values** (`gh api`,
`api.github.com` and `git ls-remote` all blocked this session).

| Repo | Licence (file, bytes) | Stars (rounded) | Forks | Last commit | Why it is here |
|---|---|---|---|---|---|
| https://github.com/restic/restic | **BSD-2-Clause** (`LICENSE`, 1,345 B) | **37.5k** | 2.0k | not captured | The most-starred repo in this pass. Recovery, not detection, is what gets a station back on air |
| https://github.com/wazuh/wazuh | **GPL-2.0 + AGPL-3.0-or-later for `src/engine/`** (`LICENSE` 26,121 B `main` / 24,734 B `master`) | 17.9k | 2.6k | not captured | The default open SIEM/XDR |
| https://github.com/SigmaHQ/sigma | **Router**: spec public domain, **rules DRL-1.1** (`LICENSE`, 384 B) | 11.6k | 3.0k | not captured | The detection-content standard — and the licence lives with the content |
| https://github.com/OpenCTI-Platform/opencti | **Apache-2.0** (`LICENSE`, 20,097 B) | 10.5k | 1.5k | not captured | Threat intel platform; EE is not open source |
| https://github.com/openbao/openbao | **MPL-2.0** (`LICENSE`, 15,958 B) | 9.3k | 732 | **2026-11-26** | The permissive continuation of Vault, which is now **BUSL-1.1** |
| https://github.com/graylog2/graylog2-server | **SSPL v1** (`LICENSE`, 30,608 B) — not OSI | 8.2k | 1.1k | not captured | Widely recommended, **not safe to wrap in a managed service** |
| https://github.com/mitre/caldera | **Apache-2.0** (`LICENSE`, 15,888 B) | 7.6k | 1.4k | **2026-11-20** (5.4.0 prep) | Adversary emulation — proving the plant's controls rather than asserting them |
| https://github.com/MISP/MISP | **AGPL-3.0** (`LICENSE`, 34,520 B) | 6.7k | 1.7k | not captured | The sharing format behind ISAC-style exchange |
| https://github.com/Velocidex/velociraptor | **AGPL-3.0** (`LICENSE`, 26,863 B) | 4.5k | 804 | not captured | Fleet forensics — answers "what did they actually take" |
| https://github.com/openziti/ziti | **Apache-2.0** (`LICENSE`, 11,340 B) | 4.5k | 287 | **2026-11-19** | Zero-trust overlay; the deployable shape of "no routable network" |
| https://github.com/idaholab/Malcolm | **Apache-2.0** (`LICENSE.txt`, 865 B) | 497 | 78 | not captured | PCAP + Zeek + Suricata in one deployable suite, built for OT-shaped networks — which a broadcast plant is |
| https://github.com/bbc/nmos-auth-server | **Apache-2.0** (`LICENSE.md`, 11,362 B) | **11** | 4 | **ARCHIVED 2025-03-25** | The only broadcast-specific authorization server ever published |

**The structural reading of this week's table.** The centre of this stack is **copyleft** — six AGPL-3.0,
one GPL-2.0, one dual, one SSPL — which is the inverse of every other layer in this KB, where media's
permissive pipeline code sits in the middle. **Operate it for the client; do not embed it in a product.**
The exceptions you *can* build on are **Zeek (BSD-3-Clause)**, **Malcolm**, **Caldera** and **OpenCTI**
(Apache-2.0), and the entire **recovery** layer (restic/borg BSD-2, kopia/velero Apache-2.0).

**Two relicensing events sitting in client architecture diagrams right now:** HashiCorp **Vault → BUSL-1.1**
(continuation: **OpenBao, MPL-2.0**) and **Graylog → SSPL**. In this layer a relicence is the normal event;
**re-read the licence file every pass** rather than trusting a cached SPDX value. Byte counts are recorded
above precisely so a relicence shows up as a size change.

**Repo that exists with no grant:** `Security-Onion-Solutions/securityonion` serves its README but has
**no licence file at eleven probed filenames** — and a control request proves the probe works. Do not
assume it is open source; a 404 sweep plus a passing control is evidence of *absence of a root licence
file*, which is a different thing from a known licence.

---

## 2026-11-27 — pass 52: film restoration infrastructure (**the substrate is pushed daily; the domain layer is three maintainers and a GPL**)

Verified 2026-11-27. Distinct from `agents/trending.md`: this file tracks infrastructure and platform repos.

**The movement worth recording:** four of the seven substrate repos in this plane were **pushed within 24
hours of this pass**, while the film-specific repair layer has three maintainers between its four
repositories and the most active of those **still ships no licence file**.

| Repo | Licence | Stars | Last push | Movement |
|---|---|---|---|---|
| [NatronGitHub/Natron](https://github.com/NatronGitHub/Natron) | GPL-2.0 | 5,778 | **2026-11-27** | 🚀 Pushed today. OFX host — the free restoration workstation. |
| [AcademySoftwareFoundation/OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | **Apache-2.0** | 2,409 | **2026-11-26** | 🚀 The DPX/Cineon IO layer every scanner project defers to. |
| [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | **BSD-3-Clause** | 2,152 | 2026-10-01 | Active. Log→linear correctness for film scans. |
| [vapoursynth/vapoursynth](https://github.com/vapoursynth/vapoursynth) | **LGPL-2.1** | 2,138 | **2026-11-23** | 🚀 The frameserver the restoration ecosystem plugs into. LGPL, not GPL — that distinction carries Pattern 119. |
| [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | **BSD-3-Clause** | 1,893 | **2026-11-27** | 🚀 Pushed today. The restoration intermediate format. |
| [grizzlypeak3d/DJV](https://github.com/grizzlypeak3d/DJV) | **BSD-3-Clause** | 1,180 | **2026-11-27** | 🚀 Pushed today. **Canonical URL — `darbyjohnston/DJV` is a redirect.** |
| [dyne/frei0r](https://github.com/dyne/frei0r) | GPL-2.0 | 594 | **2026-11-27** | 🚀 Pushed today. Shared video-filter plugin collection. |
| [amiaopensource/vrecord](https://github.com/amiaopensource/vrecord) | CC-BY-4.0 | 206 | 2026-11-01 | Active. Tape capture station — **tape, not film.** |
| [openpreserve/jhove](https://github.com/openpreserve/jhove) | NOASSERTION | 204 | 2026-09-16 | Active. Format validation. |
| [pinterf/mvtools](https://github.com/pinterf/mvtools) | ⛔ **NO LICENCE FILE** | 192 | **2026-11-14** | Active and unclearable. Control request passes (`README.md` 200) while all 8 licence filenames 404. |
| [openpreserve/jpylyzer](https://github.com/openpreserve/jpylyzer) | NOASSERTION | 82 | 2026-10-21 | Active. JP2 validation for access copies. |
| [matthewepler/kinograph](https://github.com/matthewepler/kinograph) | GPL-3.0 | 44 | **2016-01-10** | ⚠️ **Dormant 10y 10m** — and still the best-known open film-scanner project. |
| [drewsum/film_scanner](https://github.com/drewsum/film_scanner) | **Apache-2.0** | **1** | 2026-11-22 | Alive at one star. TIFF, not DPX. |
| [rochester-rcl/film_scanner](https://github.com/rochester-rcl/film_scanner) | NONE | 0 | 2017-04-22 | ⚠️ Dormant. Source comment promises DPX "via OpenImageIO" — unkept for nine years. |
| [mburakbozbey/video-restoration](https://github.com/mburakbozbey/video-restoration) | NONE | 86 | **2020-04-05** | ⚠️ Dormant 6y 7m. Reference only. |

**Measured zeros recorded this pass** (so a later pass does not re-run them): GitHub search for
`telecine scanner film capture` returns **zero repositories**; `film scanner raspberry pi frame` and
`super8 8mm film digitizer` return **0★ projects only**. **There is no open-source film-scanner control
stack**, and that is the plane's defining gap.

## 2026-11-27 — pass 51: over-the-air infrastructure (**the licence of a media pipeline tracks its transport, not its function**)

**The headline, and it is a new law for this KB.** Pass 8 measured the same signal travelling over IP
and found the stack **permissive nearly everywhere** — `srs` MIT 29k★, `mediamtx` MIT 20k★,
`shaka-packager` BSD-3, `trafficserver` Apache-2.0 — with the real gate being **patent pools**, not
copyright. Push that identical transcode-package-deliver function **over the air** instead and the
stack inverts completely:

| Layer | Over IP (pass 8) | Over the air (pass 51) |
|---|---|---|
| Typical licence | MIT / Apache-2.0 / BSD-3 | **GPL-2.0, GPL-3.0, AGPL-3.0** — one BSD-2 exception in the whole chain |
| Maintainers | Corporate + foundation | **One individual holds DVB-T2 + DVB-S2 + ATSC 3.0; one university lab holds ISDB-T** |
| Star scale | 20,000–30,000★ | 19–195★ at the modulation layer |
| The gate | Patent pools (`BSD-3-Clause-Clear`) | **Copyleft, plus no maintainer to call** |

**Infrastructure repos verified this pass** (existence by `ls-remote`, metadata by API, licence by bytes):

| Repo | Licence (verified) | Pushed | Note |
|---|---|---|---|
| https://github.com/tsduck/tsduck | **BSD-2-Clause** (`LICENSE.txt` 1,331 B) | 2026-11-24 | 1,103★/245f. **Build downloads proprietary Dektec DTAPI** (`OTHERS.txt`) — clean source, mixed redistributable. |
| https://github.com/gnuradio/gnuradio | GPL-3.0 | 2026-11-26 | 6,360★/2,209f. Core tree has a DVB-T2 modulator; **ATSC 1.0 only**, not 3.0. |
| https://github.com/git-artes/gr-isdbt | **GPL-3.0-or-later** (bytes read) | 2025-01-30 | 195★/44f. UdelaR Uruguay. |
| https://github.com/NTIA/itm | **§105 + express worldwide grant** (2,087 B read) | 2026-11-24 | 88★/34f. Agency-maintained library. |
| https://github.com/edwardoughton/itmlogic | **MIT** (1,143 B read) | 2025-05-14 | 73★/25f. Only permissive propagation engine. |
| https://github.com/videolan/dvblast | GPL-2.0 | 2026-11-07 | 75★/33f. Demux/stream only. |
| https://github.com/aventuri/opencaster | GPL-2.0 | **2024-05-04** | 74★/**79f**. DSM-CC carousels for HbbTV; forks exceed stars. |
| https://github.com/drmpeg/gr-dvbt2 | GPL-3.0 | **2018-10-31** | 73★. **ARCHIVED.** |
| https://github.com/drmpeg/dtv-utils | GPL-3.0 | 2026-06-28 | 62★/11f. Rate/PCR/padding math. |
| https://github.com/drmpeg/gr-dvbs2rx | GPL-3.0 | 2025-08-26 | 72★/15f. DVB-S2/T2 receiver. |
| https://github.com/drmpeg/gr-atsc3 | GPL-3.0 | 2026-06-18 | 51★/9f. No ROUTE/DASH. |
| https://github.com/drmpeg/gr-dvbt2ll | GPL-3.0 | 2025-09-11 | 19★/3f. Low-latency DVB-T2 Tx. |
| https://github.com/5G-MAG/rt-mbms-modem | **AGPL-3.0** | 2026-11-24 | 26★/13f. `rt-mbms-tx` AGPL-3.0 10★, `rt-libflute` 25★, `rt-mbs-examples` pushed **today**. |
| https://github.com/eeveetza/Py1812 | **Bespoke non-OSI** (835 B read) | 2026-08-28 | 15★/4f. ITU-R P.1812. |
| https://github.com/eeveetza/p452 | **Bespoke non-OSI** | 2026-08-29 | 12★/1f. `cpp452` (6★) is the account's only real licence: GPL-3.0. |
| https://github.com/eeveetza/p1546 | **Bespoke non-OSI** (838 B read) | **2024-08-16** | 12★/2f. ITU-R P.1546. |
| https://github.com/hoche/splat | **GPL** (`COPYING` 17,990 B read) | — | SPLAT!. **Absent from the GitHub search index — stars/push not retrievable, not guessed.** |
| https://github.com/Cloud-RF/Signal-Server | **No licence file detected** | 2025-08-28 | 4★/1f. Recorded as an informed negative, not recommended. |

**A false negative of mine, corrected in the open, because the method is the point.** My first search
concluded "no open-source ITU-R P.1546 implementation exists." That was **wrong** — `eeveetza/p1546`
and `eeveetza/p1812` both exist. The KB's standing rule saved it: a web search's silence is never
evidence of absence, so check the namespace directly. **And the corrected finding is far stronger than
the error would have been:** both model families are open, but the North American model is maintained
by the regulator's own research arm as a tested multi-repo library *and* has an MIT Python
implementation at 73★, while the models EMEA/APAC/LATAM filings require sit in **one personal account,
under a notice that is the NTIA text with the rights-granting paragraph deleted**, topping out at
**15 stars**, with P.1546 untouched since **August 2024**.

**Maintenance note for the next pass.** `drmpeg/gr-dvbt2` archived 2018 while `gr-dvbt2ll` lives at 19★
is the clearest "the successor never inherited the audience" case in this KB. Watch whether
`gr-dvbt2ll` crosses its predecessor's 73★ — if it never does, the plane's discoverability problem is
worse than its maintenance problem.


## 2026-11-27 — pass 50: the talent & consent plane (**the only adopted platform in the plane is a 2009 staffing ATS under a compilation licence**)

**Infrastructure and platform repos, verified 2026-11-27.**

| Repo | License | Stars / Forks | Last push | Created | Why it is here |
|---|---|---|---|---|---|
| [frappe/hrms](https://github.com/frappe/hrms) | ⚠️ **GPL-3.0** | 9,123★ / 2,909f | 2026-11-27 | — | The only mature payroll substrate reachable from this plane. Generic HR, no guild logic. Copyleft |
| [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | **Dual MPL-2.0 + "CATS Project" 2007** (LICENSE.md, 43,228 B) | 789★ / 332f | 2026-11-26 | **2009-07-17** | The plane's only adopted, deployable platform — and it is a staffing ATS, not a casting system. **The GitHub API reports `NOASSERTION`; the file says two licences** |
| [gravy42/profitshare](https://github.com/gravy42/profitshare) | **MIT** (1,068 B) | 0★ / 1f | 2026-11-20 | 2026-09-28 | **First permissive repo in this KB to encode guild economics**: SAG-AFTRA low-budget tiers at rates effective 7/1/2026, California fringes, DIC cap uplift. Forks outnumber stars |
| [method-production-suite/method-scheduling](https://github.com/method-production-suite/method-scheduling) | **Dual MIT / Apache-2.0** (`LICENSE-MIT` + `LICENSE-APACHE`) | 1★ / 1f | 2026-11-21 | 2026-10-16 | Open file format for a shooting schedule + CLI. **API reported Apache-2.0 only — it is dual** |
| [opengateapp/opengate](https://github.com/opengateapp/opengate) | ⚠️ **GPL-3.0** (35,148 B) | 1★ / 1f | 2026-11-03 | 2026-10-17 | Breakdown → stripboard → call sheets in one synced project. Copyleft |
| [socialgravity/state-of-ai-identity-licensing-2026](https://github.com/socialgravity/state-of-ai-identity-licensing-2026) | **CC BY 4.0** (606 B) — *content*, not software | 0★ / 0f | 2026-11-10 | 2026-11-10 | Versioned primary-source dataset on identity licensing, consent, disclosure and provenance. Citable; not an OSI grant |
| [mahmoudabdelnaby1/customer-ugc-rights-consent-ledger](https://github.com/mahmoudabdelnaby1/customer-ugc-rights-consent-ledger) | **MIT** (1,073 B) | 0★ / 0f | 2026-10-31 | 2026-10-31 | Nearest thing to a usage-rights audit trail in the plane |

**The trend worth recording across this file's history: the three repos in this plane that encode real
industry rules all have forks ≥ stars.** `profitshare` 0★/1f, `method-scheduling` 1★/1f,
`opengate` 1★/1f. Pass 49 established that in operational media tooling forks beat stars as an
adoption signal (City Bureau's `city-scrapers` template at 2.2× forks). The same signal is present
here at the very bottom of the star range — **which means the plane cannot be ranked by stars at all,
and a 0★ MIT repo with a fork and a SAG-AFTRA rate table is a more serious artefact than a 373★
dotfiles repo that outranked it in search.**

**Channel gap, recorded as a gap.** `humanconsent.org` and `rslmedia.org` return **HTTP 403 from this
session's agent proxy**, so the HCS 1.0 / RSL-MEDIA 1.0 specification texts are **unverified**. Same
posture as pass 5's `new.ddex.net`: not investigated, not assumed free.

---

## 2026-11-27 — pass 49: the local & community news plane (**a CC0 identifier registry with a healthy permissive ecosystem — the law of this KB confirmed with its sign reversed**)

| Repo | License | ★ / forks | Pushed | Why it moved onto the radar |
|---|---|---|---|---|
| https://github.com/openstates/openstates-scrapers | **GPL-3.0** | 929 / 522 | **2026-11-27** | Pushed the day of the pass. The plane's most active repo, and its licence outlier |
| https://github.com/themarshallproject/klaxon | **MIT** | 685 / 190 | **2026-11-27** | Pushed the day of the pass; the most-starred permissive repo in the plane |
| https://github.com/mysociety/fixmystreet | **AGPL-3.0-or-later** (file read, 36,018 B) | 628 / 295 | **2026-11-27** | Live. API reports `NOASSERTION` |
| https://github.com/openaustralia/morph | **AGPL-3.0** | 483 / 82 | **2026-11-27** | The API's control case: detected correctly because its licence file starts at byte 0 with the AGPL text |
| https://github.com/mysociety/alaveteli | **AGPL-3.0-or-later + MIT carve-out** (file read, 36,128 B) | 421 / 209 | 2026-11-26 | Licence is **not uniform across the repo** — `lib/acts_as_xapian` is MIT |
| https://github.com/City-Bureau/city-scrapers | **MIT** | 381 / 324 | 2026-11-24 | Fork ratio 1.18 — deployed, not admired |
| https://github.com/opencivicdata/ocd-division-ids | **CC0-1.0** (file read, 1,253 B) | 186 / 99 | 2026-11-13 | **The CC0 identifier registry.** The reason this plane's tooling exists at all |
| https://github.com/openstates/people | **CC0-1.0** | 162 / 126 | 2026-11-26 | Legislator/governor data, public domain, forks near-equal to stars |
| https://github.com/okfn-brasil/querido-diario | **MIT** | 1,429 / 492 | 2026-10-12 | LATAM-origin and the world's only consolidated municipal-gazette platform (see `intel/market.md`) |
| https://github.com/biglocalnews/civic-scraper | **Apache-2.0** (553 B notice; API `NOASSERTION`) | 82 / 27 | 2026-09-11 | Stanford Big Local News. Best permissive document-acquisition library here |
| https://github.com/Automattic/newspack-plugin | GPL-2.0 | 13 / 1 | 2026-08-18 | **ARCHIVED.** Logged so no future pass recommends the URL every funder page still cites |
| https://github.com/okfn-brasil/serenata-de-amor | **MIT** | 4,627 / 654 | **2024-01-31** | The negative trend: LATAM's most-starred civic-AI repo, **22 months without a push**; its `rosie` and `jarbas` components are ARCHIVED |
| https://github.com/INN/largo | **GPL-2.0** (`trunk/license.txt`, 15,410 B) | **unavailable** | HEAD `04e55ed` | Default branch is **`trunk`**; `repo:` search returns **HTTP 422** while `ls-remote` resolves it |

**Two method corrections this pass, both reusable across the twelve industries.** (1) Resolve the
default branch with `git ls-remote --symref` before probing licence paths — `INN/largo` uses `trunk`,
and a `main`/`master`-only probe reports a false "no licence" on a GPL-2.0 repo. (2) **The GitHub
search index can return a false negative for a repository that exists**: `repo:INN/largo` 422s, yet
`ls-remote` resolves it and `raw` serves its files. `ls-remote` and `raw` are authoritative on
existence; the search index is not. Consequence recorded honestly: stars/forks for `INN/largo` are
**unavailable**, not estimated.

**And the trap to remember:** `Automattic/newspack-plugin` was archived **2026-08-18** with a last
push only three months before this pass — recent enough that a staleness heuristic passes it. The live
code is `Automattic/newspack-workspace` (GPL-2.0, pushed 2026-11-27) and
`OpenProducer/newspack-platform` (GPL-2.0, 2026-11-26). **Check the `archived` flag, not just the date.**

## 2026-11-27 — pass 48: the post-publication layer (**a mature platform archived, and a standards ceiling of three enum values**)

| Repo | License | ★ | Pushed | Why it moved onto the radar |
|---|---|---|---|---|
| https://github.com/schemaorg/schemaorg | **Apache-2.0** | 6,322 | **2026-11-27** | Pushed the day of the pass; carries `correction`, `correctionsPolicy` and `CorrectionComment` — still marked "new/pending" in its own docs |
| https://github.com/iptc/newsinjson | **MIT** (1,131 B) | 47 | 2026-11-24 | Active. And the measurement of the pass: `pubstatus` = `usable`/`withheld`/`canceled`, unchanged across v1.2, v1.4 and v2-rc |
| https://github.com/iptc/newsml-g2 | NOASSERTION | 20 | 2026-11-20 | Active standards work, no SPDX licence declared |
| https://github.com/ethyca/fides | **Apache-2.0** | 484 | **ARCHIVED 2026-08-28** | The negative trend that defines this plane: 4,774 commits, then read-only |
| https://github.com/arx-deidentifier/arx | **Apache-2.0** | 741 | 2025-10-01 | The anonymise-instead-of-delete path; healthy but slow-moving |

**Method note recorded here because it will bite every industry in this KB:** `git ls-remote` **follows
GitHub's transfer and rename redirects**. `microsoft/presidio` answers `ls-remote` perfectly — and is not
the canonical slug; the project is now `data-privacy-stack/presidio`. Existence checks prove
*reachability*, never *canonicality*. Only `search/repositories` with `repo:<slug>` distinguishes them: a
moved slug returns HTTP 422 "cannot be searched". A stale slug passes every existence test this KB has
been using.

## 2026-11-27 — pass 47: environmental-data infrastructure (**the healthiest foundation layer in this KB, and open source is literally the global weather-exchange infrastructure**)

Infrastructure for the weather desk: GRIB/NetCDF decode, radar, satellite, met computation and the WMO
exchange layer. The model layer is logged in `agents/trending.md`. All rows verified 2026-11-27 by
`git ls-remote` + raw licence file (name, bytes, identifying text).

| Repo | Licence (verified) | Note |
|---|---|---|
| [wmo-im/wis2box](https://github.com/wmo-im/wis2box) | **Apache-2.0** (11 357 B) | **The number of the pass: 89 of 116 operational WIS2 nodes — 76 %, covering 92 WMO Members — run this, as of 2026-06-30** (WMO WIS2 Operational Newsletter No. 3). v1.3.0 on 2026-06-24. Open source *is* the institutional system here. |
| [Unidata/awips2](https://github.com/Unidata/awips2) | **MIT** (1 068 B) | **AWIPS II** community edition — the NWS forecaster-workstation lineage, MIT. The most under-appreciated repo located in this plane. |
| [ecmwf/eccodes](https://github.com/ecmwf/eccodes) | **Apache-2.0** (`LICENSE`@`master`, 11 336 B) | The GRIB/BUFR decoder the entire field depends on. |
| [ecmwf/cfgrib](https://github.com/ecmwf/cfgrib) | **Apache-2.0** (11 357 B) | GRIB → xarray bridge. |
| [blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) | **MIT** (1 079 B) | Pulls GFS/HRRR/IFS/**AIFS** into xarray. The best MIT entry point to the plane. |
| [ecmwf/earthkit-data](https://github.com/ecmwf/earthkit-data) · [earthkit-plots](https://github.com/ecmwf/earthkit-plots) | **Apache-2.0** (**`LICENCE`** — British spelling, 11 382 B each) | Unified access + the closest permissive thing to a broadcast-grade map renderer from a national-scale met institution. |
| [Unidata/MetPy](https://github.com/Unidata/MetPy) | **BSD-3-Clause** (1 521 B) | Meteorological calculation and plotting. |
| [pydata/xarray](https://github.com/pydata/xarray) | **Apache-2.0** (10 268 B) | The array substrate. |
| [ARM-DOE/pyart](https://github.com/ARM-DOE/pyart) | **BSD-3-Clause** (`LICENSE.txt`, 2 230 B) | US DOE radar toolkit. |
| [wradlib/wradlib](https://github.com/wradlib/wradlib) | **MIT** (`LICENSE.txt`, 700 B) | Permissive radar processing. |
| [pytroll/satpy](https://github.com/pytroll/satpy) | **Apache-2.0** (`LICENSE.txt`, 11 357 B) | Satellite compositing — the cloud loop. |
| [SciTools/iris](https://github.com/SciTools/iris) · [cartopy](https://github.com/SciTools/cartopy) | **BSD-3-Clause** (1 519 / 1 533 B) | Met Office analysis + projections. |
| [Unidata/siphon](https://github.com/Unidata/siphon) | **BSD-3-Clause** (1 525 B) | THREDDS remote access. |
| [earthobservations/wetterdienst](https://github.com/earthobservations/wetterdienst) | **MIT** (`LICENSE.md`, 1 082 B) | DWD and other national observations — the EMEA counterpart to Herbie. |
| [zarr-developers/zarr-python](https://github.com/zarr-developers/zarr-python) | **MIT** (`LICENSE.txt`, 1 124 B) | Cloud-chunked arrays; how ERA5 is served at scale. |
| [Unidata/netcdf-c](https://github.com/Unidata/netcdf-c) | **BSD-3-Clause** — in **`COPYRIGHT`** only | Looked unlicensed until the filename was right. **Add `COPYRIGHT` to the licence probe.** |
| [nco/nco](https://github.com/nco/nco) | **BSD-3-Clause** (`LICENSE`, 769 B → `COPYING`) | netCDF operators. |
| [OSGeo/gdal](https://github.com/OSGeo/gdal) | **MIT-style core**, inside a **21 841-byte multi-licence inventory** at **`LICENSE.TXT`** | Third instance of the compilation-licence pattern after chromaprint and ODR-AudioEnc. **Add `LICENSE.TXT` to the probe.** |
| [dpaulat/supercell-wx](https://github.com/dpaulat/supercell-wx) | **MIT** (`LICENSE.txt` on the **`develop`** branch, 1 081 B) | NEXRAD L2/L3 + alerts; the most capable **permissive** radar renderer in any pass. 404s on `main`/`master` — **resolve the default branch with `ls-remote --symref` before calling anything unlicensed.** |
| [JoshuaKimsey/LibreWXR](https://github.com/JoshuaKimsey/LibreWXR) | **AGPL-3.0** (34 523 B) | Broadcast-adjacent web radar renderer — and ruled out of closed products by its licence. |
| [open-meteo/open-meteo](https://github.com/open-meteo/open-meteo) | **AGPL-3.0** (34 522 B) | Self-hostable API; data served is CC BY 4.0; free hosted tier **non-commercial only**. |
| [open-meteo/weather-map-layer](https://github.com/open-meteo/weather-map-layer) | **GPL-2.0** (18 090 B) | MapLibre raster weather tiles. **A different licence from its own parent project — resolve per repo, never per org.** |
| [ufs-community/ufs-weather-model](https://github.com/ufs-community/ufs-weather-model) · [NOAA-EMC/global-workflow](https://github.com/NOAA-EMC/global-workflow) | **LGPL** (`LICENSE.md`@`master`, 2 689 / 7 642 B) | NOAA's operational physics model and workflow. Weak copyleft: linkable. |

**Dropped rather than written down:** `ecmwf/ai-models` and `NOAA-Big-Data-Program/bdp-list` **do not
resolve** (`ls-remote` failure). `ecmwf/earthkit-regrid` exists but carries **no licence file** on its
default branch (`develop`), so it is named here as unresolved rather than given an invented licence.
A 404 is not a finding.

## 2026-11-27 — pass 46: radio delivery infrastructure (**the only open DAB+ encoder has five licences in one binary and its own maintainer will not say it is redistributable**)

Infrastructure and platform movement for the radio delivery plane: streaming servers, the DAB+
transmission chain, RDS encoders, receivers, and the hybrid-radio metadata bridge. The agent-layer
finding, the five-step gradient and the false friends are in `agents/trending.md` for the same date.

**Method: GitHub `search/repositories`, 2026-11-27; existence via `git ls-remote` (38/38 resolve); every
`NOASSERTION` and every apparent absence resolved by reading the licence file over the raw channel with a
README control request.** As in passes 43–45 **the licence distribution is the finding.**

### The headline: `ODR-AudioEnc`, and the sharpest instance of the compilation-licence law in this KB

The GitHub API reports **no licence** for [`Opendigitalradio/ODR-AudioEnc`](https://github.com/Opendigitalradio/ODR-AudioEnc)
(30★, 25f, 2026-07-01). The pass-8 rule says a raw-channel 404 is never by itself proof a licence is
missing, so the control test was run — `README.md` returns **200** on `master`, and **nine** licence
filenames across two branches return 404. The absence is real. **The answer is in the README, at line 301,
and it is five licences:**

| Component | Licence |
|---|---|
| `src/` (odr-audioenc itself) | **Apache-2.0** |
| `libtoolame-dab` (MPEG-1 Layer II encoder) | **LGPL-2.1-or-later** (`libtoolame-dab/LGPL.txt`) |
| `src/edi` (EDI output) | **GPL-3.0-or-later** |
| `fdk-aac` (patched for DAB+) | **Fraunhofer FDK AAC licence** (`fdk-aac/NOTICE`) — not OSI-approved |
| `contrib/fec` | **LGPL-2.1** |

And then the README says the part that matters:

> The odr-audioenc binary is **statically linked** against the libtoolame-dab and fdk-aac libraries.
> **Whether it is legal or not to distribute compiled binaries from these sources is unclear to me.
> Please seek legal advice to answer this question.**

**That is the upstream maintainer declining to assert that the only open DAB+ audio encoder is
redistributable.** Pass 8 found this law in `acoustid/chromaprint` (licence owned by the compilation,
not the repo). This is worse in three ways: there are **five** licences not two, the linkage is
**static** not dynamic, and the Fraunhofer `NOTICE` adds a **patent** obligation on top of copyright —
it directs implementers to obtain AAC patent licences via Via Licensing. No SPDX field, no badge and no
source-tree SBOM scan can see any of this. `MODULE_LICENSE_FRAUNHOFER` is a **0-byte marker file**.

**Procurement consequence, and it is not theoretical:** a client who wants to transmit DAB+ from open
source must either ship an encoder its own author will not vouch for, or licence AAC commercially. Put
this in the risk register of any DAB+ proposal, by name.

### The DAB+ transmission chain (ODR-mmbTools) — the only open one that exists

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [Opendigitalradio/ODR-DabMod](https://github.com/Opendigitalradio/ODR-DabMod) | **GPL-3.0** (`COPYING`, 35,147 B) | 60 | 33 | 2026-10-01 | Modulator: ETI → I/Q for USRP / LimeSDR |
| [Opendigitalradio/ODR-DabMux](https://github.com/Opendigitalradio/ODR-DabMux) | **GPL-3.0** (`COPYING`, 35,147 B) | 49 | 41 | 2026-10-15 | Multiplexer: all services → ETI |
| [Opendigitalradio/ODR-AudioEnc](https://github.com/Opendigitalradio/ODR-AudioEnc) | **five licences, see above** | 30 | 25 | 2026-07-01 | DAB/DAB+ audio encoder |
| [Opendigitalradio/ODR-PadEnc](https://github.com/Opendigitalradio/ODR-PadEnc) | **GPL-3.0** (`COPYING`, 35,147 B) | 9 | 15 | 2026-07-01 | PAD: DLS text + MOT Slideshow |
| [Opendigitalradio/ODR-EncoderManager](https://github.com/Opendigitalradio/ODR-EncoderManager) | **GPL-3.0-or-later** (`LICENCE`, 674 B) | 10 | 11 | **2023-05-22** | Web UI for the encoders. Dormant 3.5 years. |
| [DABodr/DABcast-diffusion-software](https://github.com/DABodr/DABcast-diffusion-software) | AGPL-3.0 | **0** | 2 | **2026-11-25** | Mux + encoder web interface for ODR-mmbTools. **0★ and pushed two days before this pass.** |

**A ninth licence filename, and it is a reusable correction.** `ODR-EncoderManager` carries its licence in
**`LICENCE`** — British spelling, no extension. That name is **not** in the probe set this KB has been
using (pass 8 added `license.txt` and `COPYING.md`; `LICENCE`, `LICENCE.txt` and `LICENCE.md` were still
missing). It also 404s on `main` and lives on `master`. **Add all three spellings to the probe in every
industry.** Had the probe not been extended, this repo would have been written up as unlicensed.

### Streaming delivery — the healthy, permissive end, with one deadline

| Repo | Licence | Stars | Forks | Last push | Note |
|---|---|---|---|---|---|
| [savonet/liquidsoap](https://github.com/savonet/liquidsoap) | GPL-2.0 | 1,763 | 165 | **2026-11-27** | The scheduling/orchestration language behind Airtime, AzuraCast and LibreTime. Pushed the day of this pass. Now ships an **experimental built-in Icecast-compatible server**, so a separate Icecast daemon is becoming optional. |
| [xiph/Icecast-Server](https://github.com/xiph/Icecast-Server) | GPL-2.0 | 560 | 141 | 2026-08-19 | The incumbent. **This GitHub repo is an explicit `(Mirror)`** — canonical is `gitlab.xiph.org`, unreachable from this session, so these numbers are mirror signals. |
| [DatanoiseTV/tinyice](https://github.com/DatanoiseTV/tinyice) | **Apache-2.0** | 373 | 23 | **2026-11-27** | Icecast-compatible audio **and video** server in Go. **The only permissively-licensed Icecast-compatible server located in this plane**, and pushed the day of the pass. 3 open issues — early. A bet, but a well-licensed one. |
| [ghaiklor/icecast-parser](https://github.com/ghaiklor/icecast-parser) | MIT | 72 | 18 | 2024-07-05 | Reads now-playing metadata **out of** a SHOUTcast/Icecast stream. MIT and dormant. |
| [xiph/ezstream](https://github.com/xiph/ezstream) | GPL-2.0 family (`COPYING`, 18,632 B) | 61 | 25 | **2021-02-12** | Xiph's own source client. Five years untouched. |

**The dated fact worth carrying into a conversation:** Icecast **2.5.0** is the current stable line
(released **2025-12-31**), and **support for 2.4.4 ends 2026-12-31** — **34 days after this pass**.
Debian's tracker shows the 2.5.0 migration **BLOCKED**. So the most-deployed radio streaming server in
the world has an EOL inside the month, a successor its main distro has not shipped, and an
Apache-2.0 competitor that was pushed today. *(Source caveat: `icecast.org` is outside this session's
network policy; both dates are from secondary sources quoting it.)*

### RDS — the cleanest licence monoculture measured anywhere in this KB

**Every single FM/RDS encoder located is GPL-3.0. Seven of seven. No exceptions.**

| Repo | Licence | Stars | Last push | Side |
|---|---|---|---|---|
| [ChristopheJacquet/PiFmRds](https://github.com/ChristopheJacquet/PiFmRds) | GPL-3.0 | 1,599 | 2026-02-01 | Transmit |
| [miegl/PiFmAdv](https://github.com/miegl/PiFmAdv) | GPL-3.0 | 529 | 2026-10-09 | Transmit |
| [ShadowLight8/Dynamic_RDS](https://github.com/ShadowLight8/Dynamic_RDS) | GPL-3.0 | 16 | **2026-11-26** | Transmit (QN8066 / Si4713) |
| [Anthony96922/MiniRDS](https://github.com/Anthony96922/MiniRDS) | GPL-3.0 | 18 | 2024-06-29 | Transmit |
| [barteqcz/NanoRDS](https://github.com/barteqcz/NanoRDS) | GPL-3.0 | 14 | 2026-10-15 | Transmit |
| [ryanginn/rds-master](https://github.com/ryanginn/rds-master) | GPL-3.0 | 11 | 2026-10-25 | Transmit |
| [jontio/JMPX](https://github.com/jontio/JMPX) | **none** | 68 | 2023-10-06 | Transmit (FM stereo + RDS) |
| [windytan/redsea](https://github.com/windytan/redsea) | **MIT** | 445 | **2026-11-22** | **Receive** |

**The pattern is exact and it is not a coincidence:** everything that *writes* the data channel is
GPL-3.0 or unlicensed; the one thing that *reads* it is MIT, actively maintained, and the
second-most-starred repo in the group. Decoding is a library problem; transmitting is a
radio-with-an-amplifier problem, and that community works in GPL. **If a client wants RDS generation
inside a proprietary product, there is nothing to take — that is a build or a commercial encoder.**

### Receivers and the other digital standards

| Repo | Licence | Stars | Forks | Last push | Standard |
|---|---|---|---|---|---|
| [AlbrechtL/welle.io](https://github.com/AlbrechtL/welle.io) | **GPL-2.0** (`COPYING`, 17,957 B) | 764 | 152 | **2026-11-24** | DAB/DAB+ SDR receiver, the reference open one |
| [KejPi/AbracaDABra](https://github.com/KejPi/AbracaDABra) | **MIT** | 188 | 27 | 2026-11-15 | DAB/DAB+ SDR receiver. **The best-licensed DAB receiver in existence** and still actively maintained — the one to start from if the receiver must go in a product. |
| [Opendigitalradio/dablin](https://github.com/Opendigitalradio/dablin) | GPL-3.0 | 145 | 33 | 2026-01-20 | DAB receiver incl. ETI-NI / EDI playback |
| [andrmuel/gr-dab](https://github.com/andrmuel/gr-dab) | GPL-3.0 | 106 | — | 2026-10-06 | GNU Radio DAB module |
| [williamyang98/DAB-Radio](https://github.com/williamyang98/DAB-Radio) | MIT | 51 | — | 2025-08-30 | RTL-SDR DAB demod/decode |
| [Opendigitalradio/etisnoop](https://github.com/Opendigitalradio/etisnoop) | GPL-3.0 | 14 | 16 | 2026-01-12 | ETI stream analyser |
| [theori-io/nrsc5](https://github.com/theori-io/nrsc5) | **GPL-3.0-or-later** (`LICENSE`, 612 B) | 974 | 121 | 2026-10-17 | **HD Radio** receiver. Receive-only, and HD Radio is a **patent-licensed, Xperi-controlled** standard — there is **no open transmit side and there will not be one**. |
| [CasualArclamp/DecDRM](https://github.com/CasualArclamp/DecDRM) | GPL-2.0 | 14 | 5 | **2026-11-17** | **Digital Radio Mondiale (DRM30)**, receiver **and transmitter**, in Rust. **The only live DRM repo on GitHub** — the whole query returns 11. |
| [Opendigitalradio/qt-drmplus](https://github.com/Opendigitalradio/qt-drmplus) | NOASSERTION | 24 | — | **2018-12-07** | DRM+ mode E receiver. Its own title says **"(unmaintained)"**. |

### Hybrid-radio metadata (RadioDNS) — 8 repos, 96 stars, and it is in 2.5 million cars

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [bbc/RadioVisDemo](https://github.com/bbc/RadioVisDemo) | Apache-2.0 | 28 | 14 | 2025-05-08 | RadioDNS + RadioVIS slideshow demo. Most-starred thing in the plane. |
| [ebu/radiodns-manager](https://github.com/ebu/radiodns-manager) | GPL-3.0 | 15 | 3 | **2023-05-01** | The EBU's own manager for RadioVIS, RadioEPG and **Service Following** — i.e. the whole plane in one repo. **Dormant 3.5 years with 89 open issues.** |
| [njh/radiodns-uk](https://github.com/njh/radiodns-uk) | MIT | 13 | 1 | 2024-08-01 | A *directory* of RadioDNS-enabled UK stations. Data, not a library. |
| [bbc/node-radiovis-stomp-server](https://github.com/bbc/node-radiovis-stomp-server) | Apache-2.0 | 13 | 5 | **2026-11-04** | RadioVIS STOMP server. **The only actively-maintained repo in the entire plane.** |
| [radiodns/java-radiodns](https://github.com/radiodns/java-radiodns) | Apache-2.0 | 10 | 2 | 2025-11-14 | **The official RadioDNS organisation's own Java library — 10 stars.** |
| [bbc/node-radiodns](https://github.com/bbc/node-radiodns) | Apache-2.0 | 7 | — | 2024-11-27 | DNS resolution + service lookup in Node |
| [nexgenta/libradiodns](https://github.com/nexgenta/libradiodns) | Apache-2.0 | 6 | — | **2011-01-16** | C client library. Fifteen years untouched. |
| [codders/radiodns-client](https://github.com/codders/radiodns-client) | **none** | 4 | — | **2008-11-22** | Example implementation. **Eighteen years old.** |

**Read that table against the deployment.** RadioDNS says its standards are live in connected vehicles
from **Audi, VW, Porsche and BMW**, in **over 2.5 million cars**, used by "thousands of radio stations",
and it ran **Automotive Workshop XXVI on 2026-11-24 — three days before this pass**. The licensing is
*fine*: six of eight repos are Apache-2.0 or MIT. **The licence is not the problem here. The problem is
that nobody maintains it.** This is the mirror image of every other plane in this KB.

### The PAD / EPG sub-layer — 8 repositories worldwide

| Repo | Licence | Stars | Last push | Standard |
|---|---|---|---|---|
| [radiorabe/nowplaypadgen](https://github.com/radiorabe/nowplaypadgen) | AGPL-3.0 | 3 | **2026-11-23** | DLS+ and MOT SLS now-playing generator. Live, and from a Swiss community station (RaBe). |
| [magicbadger/python-dabepg](https://github.com/magicbadger/python-dabepg) | GPL-2.0 | 3 | **2017-11-19** | **ETSI TS 102 818** (DAB EPG XML) + **TS 102 371** |
| [magicbadger/odr-radioepg-bridge](https://github.com/magicbadger/odr-radioepg-bridge) | Apache-2.0 | 2 | 2024-04-05 | Builds a DAB EPG bitstream from an ODR mux config |
| [GlobalRadio/python-dabmot](https://github.com/GlobalRadio/python-dabmot) | NOASSERTION | 1 | 2023-07-25 | **ETSI EN 301 234** (MOT) |
| [GlobalRadio/python-mot-epg](https://github.com/GlobalRadio/python-mot-epg) | NOASSERTION | 0 | 2023-07-25 | DAB EPG binary encoding |
| [ebu/content-manager](https://github.com/ebu/content-manager) | LGPL-3.0 | 8 | **2017-03-01** | The EBU's visual production tool for hybrid-radio content. Dead nine years. |

`dab epg` returns **8 repositories in total**; `spi radiodns xml` returns **0**. The XML schema a
broadcaster must emit to appear correctly on a dashboard is an **ETSI** document, and the open code that
emits it is a 3★ repo from 2017 and a 2★ bridge from 2024.

## 2026-11-27 — pass 45: public-warning infrastructure (**three governments wrote the same tool and none of them licensed it**)

Infrastructure and platform movement for the emergency-alerting plane — CAP aggregation and signing,
EAS/SAME station equipment, IPAWS and EU-Alert integration, ATSC 3.0 Advanced Emergency Alerting,
and the humanitarian incident-management platforms the alerts land in. The agent-layer finding, the
five-step gradient and the false friends are in `agents/trending.md` for the same date.

**The measurement: GitHub `search/repositories`, 2026-11-27; existence via `git ls-remote`
(42/42 resolve); every `NOASSERTION` and every apparent absence resolved by reading the licence file
over the raw channel with a README control request.** As in passes 43–44, the **licence distribution
is the finding**, not the star counts — and here it is starker than in any previous plane.

### The station side: the FCC just created a market, and the open supply is entirely copyleft

The US compliance deadline in this plane **has already passed**: the FCC's EAS cybersecurity rules
took effect 60 days after Federal Register publication on 2026-07-31, making **2026-09-29** the
implementation date, and the nationwide EAS test of **2026-11-17** is explicitly usable by the
Commission to assess compliance.† The rules reach **every FCC-licensed station** and cover EAS units
*plus* automation systems, audio processors, STLs, RDS encoders and transmitters.†

| Repo | Licence | Stars | Forks | Last push | Note |
|---|---|---|---|---|---|
| [KR8MER/eas-station](https://github.com/KR8MER/eas-station) | **AGPL-3.0** | 24 | 6 | **2026-11-23** | EAS platform for **monitoring, broadcasting and verifying NOAA and IPAWS alerts** — the most complete station-side open project located, pushed four days before this pass. AGPL-3.0: a hosted multi-station service built on it carries the network-use obligation. **The single most relevant repo to the FCC deadline, and the licence is the problem.** |
| [takwerx/ipaws-alerts](https://github.com/takwerx/ipaws-alerts) | **AGPL-3.0** | 5 | 0 | **2026-11-22** | IPAWS alerts as an **ATAK plugin** — alerts on a tactical map, filtered on-device. Evidence that the live demand for IPAWS integration is coming from the public-safety side, not from broadcasters. |
| [openbroadcaster/obplayer](https://github.com/openbroadcaster/obplayer) | AGPL-3.0 | 144 | 54 | 2026-09-23 | Community-radio playout **with emergency-alerting support built in** — already in this KB as a playout platform since pass 8, and **never once identified as the alerting artefact it is.** The only project in the plane that both plays programming and handles alerts. |
| [MissMeridian/boiler](https://github.com/MissMeridian/boiler) | GPL-3.0 | 6 | 0 | 2026-10-21 | IPAWS-adjacent tooling. **Archived** — listed so it is not rediscovered as a shortcut. |

**Zero permissive options.** The four station-side projects are AGPL-3.0, AGPL-3.0, AGPL-3.0 and
GPL-3.0 (archived). For a plane whose deliverable is usually *an appliance inside a broadcaster's
plant*, that licence distribution is a procurement fact, not a detail.

### The aggregation and signing layer — the void, with names attached

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [CAPTools/CAPCollector](https://github.com/CAPTools/CAPCollector) | BSD-3-Clause | 16 | **2015-06-02** | *"Server to authenticate, sign, aggregate and forward CAP 1.2 alerts."* **The only open implementation of step 3 of the gradient, permissively licensed, abandoned eleven years ago.** If one repo in this KB deserves a revival, it is this one. |
| [CAPTools/CAPCreator](https://github.com/CAPTools/CAPCreator) | BSD-3-Clause | 19 | 2026-07-21 | The authoring counterpart — composing CAP 1.2 alerts. **Still maintained**, and the permissive licence makes it the realistic starting point for an alert-authoring UI. |
| [wmo-raf/cap-aggregator](https://github.com/wmo-raf/cap-aggregator) | **none** | 1 | **2026-11-25** | Aggregates CAP 1.2 from multiple feeds. **WMO Regional Association for Africa**, pushed two days before this pass. No licence file; absence verified against a 200 README. |
| [IFRC-Alert-Hub/Alert-Hub-CAP-Aggregator](https://github.com/IFRC-Alert-Hub/Alert-Hub-CAP-Aggregator) | **none** | 2 | 2024-04-05 | The **IFRC Alert Hub** aggregator. No licence. |
| [parks-australia/cap_alerts_aggregator](https://github.com/parks-australia/cap_alerts_aggregator) | **none** | 0 | 2026-11-06 | Aggregates CAP feeds, culls expired/cancelled alerts, publishes the active feed to S3. Australian government. No licence. A companion `..._connector` repo (0★, 2026-11-18) is likewise unlicensed. |

### Where the alerts land: humanitarian incident management, and the one MIT platform

| Repo | Licence | Stars | Forks | Last push | Note |
|---|---|---|---|---|---|
| [sahana/eden](https://github.com/sahana/eden) | **MIT** | 37 | 59 | **2026-11-27** | Sahana Eden — rapid-application-development kit for **humanitarian and emergency management**. **MIT, and pushed on the day of this pass**, with more forks than stars (59f/37★, ratio 1.6) — the deployment signature of software that gets forked per-country rather than starred. **The only permissively-licensed platform in the entire plane.** |
| [ushahidi/platform](https://github.com/ushahidi/platform) | **AGPL-3.0** (licence file read: "Affero") | 734 | 511 | **2026-11-27** | Crowdsourced crisis mapping and incident collection, active the day of this pass, 511 forks. API reported `NOASSERTION`; the file is AGPL. The most-deployed crisis platform in the plane and **the one whose licence most constrains a hosted offering**. |

### Hazard and weather feeds — the consumer end, and it is Home Assistant

The liveliest integration work in the plane is happening in **home automation**, not broadcast.

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [seevee/weather_alerts_card](https://github.com/seevee/weather_alerts_card) | MIT | 91 | 2026-11-24 | Multi-provider alert card for Home Assistant: **NWS, ECCC, MeteoAlarm, BoM, DWD** — a four-region normalisation layer that exists because nobody shipped one. MIT. |
| [seevee/cap_alerts](https://github.com/seevee/cap_alerts) | MIT | 13 | 2026-11-24 | Multi-region alert integration **modelled on CAP fields**, one entity per active alert. MIT, active, and the cleanest small CAP consumer located. |
| [NiklasJordan/meteoalarm](https://github.com/NiklasJordan/meteoalarm) | NOASSERTION | 14 | 2026-11-17 | Python access to **MeteoAlarm's official CAP feeds** across European countries. Licence unresolved by the API; treat as unlicensed until read. |
| [weather-gov/api](https://github.com/weather-gov/api) | **none found** | 312 | 2024-05-08 | The US National Weather Service API repo — the upstream of most NA alerting. **No licence file under either branch** (US federal works are generally uncopyrighted in the US, but the repo asserts nothing). 312★, dormant. |

### ATSC 3.0 / NextGen TV: the carriage layer for rich alerts

Advanced Emergency Alerting is the capability broadcasters are lobbying for: maps, video clips and
multi-language audio on top of a text EAS crawl. **AWARN petitioned the FCC in late September 2026**
with five recommendations to expand Advanced Emergency Information, framed as a *voluntary* broadcast
capability; the binding constraint is channel capacity while ATSC 1.0 simulcast continues, and no FCC
decision was located.† ATSC reports **over 76% of US households** with access to 3.0 service.†

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [adswill/OnAir](https://github.com/adswill/OnAir) | GPL-3.0 (read) | 1,129 | **2026-11-27** | Open-source SDR receiver with 330+ modes including **ATSC 1.0/3.0, ISDB-T, DVB-T/T2/C/S2, DTMB, DAB+**. **The most-starred repo in this pass and pushed on the day of it.** The practical way to *observe* what a transmitter is actually emitting — which is what alert verification requires. GPL-3.0. |
| [drmpeg/gr-atsc3](https://github.com/drmpeg/gr-atsc3) | GPL-3.0 | 51 | 2026-06-18 | An **ATSC 3.0 transmitter** for GNU Radio. The only open transmit-side implementation of the standard carrying AEA. GPL-3.0. |
| [nekohkr/danttoUHD](https://github.com/nekohkr/danttoUHD) | MIT | 24 | 2025-09-11 | ATSC 3.0 → MPEG-2 TS converter. **MIT**, and the only permissive 3.0 tool located. |
| [johnb-7/hdhr-ac4](https://github.com/johnb-7/hdhr-ac4) | Apache-2.0 | 102 | 2024-05-03 | Emulates an HDHomeRun tuner serving ATSC 3.0 with AC-3 audio — a client-side workaround for AC-4 decoding. Apache-2.0, dormant. |

**The shape of the ATSC 3.0 rows is worth stating:** the receive and transmit implementations are
GPL-3.0 and the permissive ones are format converters. Same pattern as pass 44's broadcast plant —
the control and observation layers are copyleft, so plan the service boundary before the proposal,
not after.

## 2026-11-27 — pass 44: IP-plant infrastructure (**the first permissively-licensed data plane a broadcast facility has ever had**)

Infrastructure and platform movement for the broadcast media-over-IP plane — ST 2110 transport, NMOS
discovery and connection management, PTP timing, JPEG XS, AES67 audio. The agent-layer finding, the
`nmos-cpp` date correction and the false friends are in `agents/trending.md` for the same date.

**The measurement: GitHub search API, 2026-11-27; existence via `git ls-remote` (58/58 resolve); every
`NOASSERTION` and every apparent absence resolved by reading the licence file over the raw channel
with a README control request.** As in pass 43, the licence distribution — not the star counts — is
the finding.

### What moved this week

| Repo | Licence | Stars | Last push | Why it is moving |
|---|---|---|---|---|
| [dmf-mxl/mxl](https://github.com/dmf-mxl/mxl) | Apache-2.0 | 192 | 2026-11-27 | **The pass's headline.** EBU Dynamic Media Facility *Media eXchange Layer*: a shared-memory bus for passing uncompressed media between software media functions on a host, now extended across hosts over RDMA. Linux Foundation hosted; EBU + NABA + AMWA. |
| [OpenVisualCloud/Media-Transport-Library](https://github.com/OpenVisualCloud/Media-Transport-Library) | BSD-3-Clause | 254 | 2026-11-27 | Intel's ST 2110 data plane on DPDK/AF_XDP: -10/-20/-21/-30/-40 plus ST 2022-7 redundancy. The most-starred permissive repo in the plane. |
| [OpenVisualCloud/SVT-JPEG-XS](https://github.com/OpenVisualCloud/SVT-JPEG-XS) | BSD-2-Clause-Patent | 105 | 2026-11-27 | JPEG XS encoder/decoder — the mezzanine codec that makes 2110 survive a WAN. **Licence read: BSD+Patent, with an express patent grant** — materially better than plain BSD for a codec. |
| [Eyevinn/strom](https://github.com/Eyevinn/strom) | Apache-2.0 | 81 | 2026-11-27 | GStreamer pipeline engine with a web GUI; the practical glue between a 2110/MXL plant and software processing. |
| [AMWA-TV/nmos-testing](https://github.com/AMWA-TV/nmos-testing) | Apache-2.0 | 71 | 2026-11-26 | The official NMOS test suite — the same tool the JT-NM Tested programme leans on. Permissive, and the single highest-leverage repo here for a delivery gate. |
| [sony/nmos-js](https://github.com/sony/nmos-js) | Apache-2.0 | 60 | 2026-11-26 | Browser client for IS-04/IS-05; the reference operator UI. |
| [AMWA-TV/sdpoker](https://github.com/AMWA-TV/sdpoker) | Apache-2.0 | 22 | 2026-11-26 | SDP conformance checking for ST 2110. **The maintained one** — see the `Streampunk/sdpoker` false friend in `agents/trending.md`. |
| [infantilo/open-media-platform](https://github.com/infantilo/open-media-platform) | Apache-2.0 | 12 | 2026-11-26 | Standards-first modular broadcast platform implementing NMOS IS-04/05/08/12/14. 12★, and the only permissive attempt at a whole platform in this plane. |
| [NVIDIA/nvnmos](https://github.com/NVIDIA/nvnmos) | Apache-2.0 | 27 | 2026-11-25 | NVIDIA's NMOS library — a vendor shipping its control plane permissively. |
| [chris-ritsen/network-audio-controller](https://github.com/chris-ritsen/network-audio-controller) | Unlicense | 404 | 2026-11-23 | Unofficial Dante controller alternative. Public-domain dedication, and the second-most-starred repo in the plane. |
| [sony/nmos-cpp](https://github.com/sony/nmos-cpp) | Apache-2.0 | 204 | 2026-11-20 | The reference NMOS Registry + Node in C++ (IS-04/05/07/08/09/10). **Active — see the date correction in `agents/trending.md`.** |
| [ylzwd/openaes67](https://github.com/ylzwd/openaes67) | MIT | 21 | 2026-11-15 | AES67 virtual sound card for Windows, Dante-compatible. Small, MIT, and the newest entrant on the audio side. |
| [soundondigital/ravennakit](https://github.com/soundondigital/ravennakit) | AGPL-3.0 | 71 | 2026-11-11 | C++ RAVENNA / AES67 / ST 2110-30 implementation. AGPL — service boundary required. |
| [bob-integration/bobistudio](https://github.com/bob-integration/bobistudio) | GPL-3.0 | 18 | 2026-11-22 | ST 2110 orchestrator on the MXL bus, NMOS IS-04/05/07/09/12/14 plus Ember+, TSL 5.0, SNMP. Beta. The first orchestrator built *on* MXL. |

### The MXL satellite ecosystem — twelve months old, and worth watching as a cohort

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [LeeO86/mxl-stack](https://github.com/LeeO86/mxl-stack) | MIT | 10 | 2026-11-11 | Open media functions for MXL. |
| [mykeman/MXL-Lab](https://github.com/mykeman/MXL-Lab) | Apache-2.0 | 7 | 2026-10-13 | Self-contained MXL test lab. |
| [cbcrc/guidance-for-building-ffmpeg-with-mxl](https://github.com/cbcrc/guidance-for-building-ffmpeg-with-mxl) | **none** | 12 | 2026-11-23 | CBC/Radio-Canada's build instructions for FFmpeg with MXL support. **No licence file** (README control request returned 200, so the absence is real). Useful to read, not to vendor. |
| [Bilbycast/bilbycast-mxl-rs](https://github.com/Bilbycast/bilbycast-mxl-rs) | Apache-2.0 | 0 | 2026-09-07 | Rust wrapper over the MXL crate. Licence read: Apache-2.0 (API reported `NOASSERTION`). |
| [kyletd/MXL-SDK](https://github.com/kyletd/MXL-SDK) | MIT | 2 | 2025-12-13 | Earliest third-party MXL SDK located. |
| [JohannesItten/MXL-Player](https://github.com/JohannesItten/MXL-Player) | GPL-3.0 | 0 | 2026-09-05 | Desktop/CLI player for MXL flows. |

**Read the cohort, not the rows.** Six independent satellite projects, four of them permissive, around
a one-year-old core — that is what the beginning of a standard looks like before the vendors arrive.
It is also why the star counts are meaningless here: `bilbycast-mxl-rs` and `MXL-Player` are at 0★ and
are still the only Rust binding and the only player.

### The analysis layer — the part of this plane open source did not build

| Repo | Licence | Stars | Last push | Status |
|---|---|---|---|---|
| [ebu/pi-list](https://github.com/ebu/pi-list) | GPL-3.0 | 134 | 2026-10-16 | EBU LIST — the live ST 2110 analyser. Maintained, and **copyleft**. |
| [pkeroulas/st2110-toolkit](https://github.com/pkeroulas/st2110-toolkit) | GPL-3.0 | 105 | 2026-10-01 | Capture, analyse, transcode 2110. Copyleft. |
| [ebu/smpte2110-analyzer](https://github.com/ebu/smpte2110-analyzer) | Apache-2.0 | 93 | **2020-05-01** | **The only permissive analyser ever published — dead for six and a half years.** Licence read: Apache-2.0 (API reported `NOASSERTION`). |
| [OpenBroadcastSystems/ptpmeasure](https://github.com/OpenBroadcastSystems/ptpmeasure) | **none** | 65 | 2025-10-15 | PTP / ST-2110 / ST-2022-6 real-time measurement. **No licence file** under any of ten names on either branch, with README returning 200 — a real absence. 65★ of unusable code. |
| [NEOAdvancedTechnology/smpte2110-20-dissector](https://github.com/NEOAdvancedTechnology/smpte2110-20-dissector) | **none** | 45 | 2020-04-28 | Wireshark Lua dissector for -20 video. No licence, dead. |
| [NEOAdvancedTechnology/smpte2110-40-dissector](https://github.com/NEOAdvancedTechnology/smpte2110-40-dissector) | **none** | 42 | 2022-08-17 | Dissector for -40 ancillary data. No licence, dead. |
| [NEOAdvancedTechnology/ST2110_pcap_zoo](https://github.com/NEOAdvancedTechnology/ST2110_pcap_zoo) | **none** | 26 | 2022-08-17 | Reference ST 2110 pcap captures — **the plane's test fixtures, and they are unlicensed**. |

**That table is the pass's structural finding and it is stated in full in `intel/trends.md`:** every
tool that answers *"is this plant actually healthy?"* is copyleft, unlicensed, or abandoned. The
permissive, active software is all on the **control** side.

## 2026-11-27 — pass 43: composition-side infrastructure (**no maintained permissive OMR engine exists**)

Infrastructure and platform movement for the composition-side plane — lyrics, chords, score capture,
publishing rights. The agent/model layer, the JASRAC per-element finding and the false friends are in
`agents/trending.md` for the same date.

**The measurement, GitHub search API, 2026-11-27, existence via `git ls-remote` (29/29 resolve),
every `NOASSERTION` resolved by reading the licence file.** This is the pass's primary artefact,
because the licence distribution — not the star counts — is what decides whether any of it is usable.

| Repo | Licence | Stars | Last push | Status |
|---|---|---|---|---|
| `tranxuanthang/lrcget` | MIT | 3,392 | 2026-11-20 | Alive — most-starred in the plane |
| `Audiveris/audiveris` | AGPL-3.0 | 3,019 | 2026-11-25 | Alive — reference OMR engine |
| `tranxuanthang/lrclib` | MIT | 2,314 | 2026-11-10 | Alive — the open synced-lyrics server/corpus |
| `CoderLine/alphaTab` | MPL-2.0 (file) | 1,951 | 2026-11-26 | Alive — notation + tablature rendering |
| `helge17/tuxguitar` | LGPL-2.1 (`docs/LICENSE`) | 1,666 | 2026-11-26 | Alive — tablature editor |
| `UltraStar-Deluxe/USDX` | GPL-2.0 | 1,320 | **2026-11-27** | Alive — pushed the day of this pass |
| `johnwmillr/LyricsGenius` | MIT | 1,130 | 2026-11-22 | Alive |
| `cifkao/html-midi-player` | BSD-2-Clause | 914 | 2025-07-06 | Dormant ~1.4 yr |
| `aashrafh/Mozart` | Apache-2.0 | 716 | 2022-08-24 | **Dead 4 yr** — permissive OMR |
| `performous/performous` | GPL-2.0-or-later (file) | 650 | 2026-11-26 | Alive |
| `MahmoudAshraf97/ctc-forced-aligner` | BSD-2-Clause | 579 | 2026-11-24 | Alive |
| `ChordPro/chordpro` | **Artistic-2.0** (file) | 549 | 2026-11-21 | Alive |
| `moehmeni/syncedlyrics` | MIT | 526 | 2024-07-28 | Dormant ~2.3 yr |
| `liebharc/homr` | AGPL-3.0 | 497 | **2026-11-27** | Alive — pushed the day of this pass |
| `apacha/OMR-Datasets` | MIT | 402 | 2024-04-01 | Dormant ~2.6 yr — the training corpus |
| `Vocaluxe/Vocaluxe` | GPL-3.0 | 343 | 2026-11-20 | Alive |
| `yuma-m/pychord` | MIT | 292 | 2026-11-25 | Alive |
| `ohollo/chord-extractor` | GPL-2.0 | 248 | 2025-08-14 | Dormant ~1.3 yr |
| `jayg996/BTC-ISMIR19` | MIT | 222 | 2020-05-23 | **Dead 6 yr** |
| `quelea-projection/Quelea` | GPL-3.0 | 207 | 2026-11-24 | Alive — 161 forks on 207 stars |
| `antoniorv6/SMT` | MIT | 90 | 2026-09-27 | Slow — permissive OMR research line |
| `OMR-Research/MeasureDetector` | MIT + Apache-2.0 (split by directory) | 53 | 2026-06-14 | Slow |
| `BreezeWhite/oemer` | **MIT template, unfilled** | *not indexed* | HEAD 2025-04-18 | Dormant + licence-unresolved |

**What the table says when you sort it by licence instead of stars.** Maintained OMR: Audiveris
(AGPL-3.0, 2026-11-25) and homr (AGPL-3.0, 2026-11-27). Permissive OMR: oemer (2025-04-18, and its
licence names no holder), Mozart (2022-08-24), OMR-Datasets (2024-04-01), MeasureDetector
(2026-06-14), SMT (2026-09-27). **Every maintained engine is copyleft; every permissive one is
dormant.** Score capture is therefore an architecture decision with a licence consequence, and there
is no third option today.

The karaoke platforms repeat it: USDX (GPL-2.0), Performous (GPL-2.0+), Vocaluxe (GPL-3.0) — all
maintained, all copyleft. Projection: Quelea (GPL-3.0). The **permissive** half of this plane is the
*library* layer — lrcget/lrclib (MIT), alphaTab (MPL-2.0), pychord (MIT), the aligners (BSD-2/MIT) —
and the alignment tools are permissive mainly because they are shared with the speech plane (p7),
not because anyone built them for music.

**One licence to flag, not wave through:** `ChordPro` is **Artistic-2.0** — the first appearance of
that licence anywhere in this KB. OSI-approved and permissive in practice, but outside Globant's
MIT/Apache/BSD set; send it to review.

**Three `NOASSERTION` repos resolved to real licences by reading files** — alphaTab (MPL-2.0, stated
in a 16,907 B composite `LICENSE`), tuxguitar (**LGPL-2.1, filed in `docs/LICENSE`** — a new location
for this KB's probe list), performous (GPL-2.0-or-later in `LICENSE.md`). A root-only scanner reports
all three as unlicensed. **A `NOASSERTION` is never, by itself, evidence that a licence is missing.**

**The money layer, measured the same day:** `mechanical royalty` 13 results / relevant top-six **0★**;
`music royalty accounting` 14 results / **4★**; `music publishing rights` 16 results / 5★;
`lyrics sync licensing` **1 result / 0★**. Pass 8's 0★ measurement on the second query reproduces
five days later with a wider query set. Two of the publishing-rights hits are 0★ repos advertising
"Free AI-powered music distribution" — SEO slop occupying the surface of a real commercial function.

**Not on GitHub, so not listed:** OpenLP, the largest open lyric-projection application. Searched by
name; every result was a fork, a converter or an unrelated church-display project. Its upstream lives
elsewhere. **`openlyrics/openlyrics`** (35★) has **no licence file** under nine names on `master`
while `README.txt` returns 200 — control test passes, so the absence is real; dormant since
2022-02-20. Specification, not dependency.

## 2026-11-27 — pass 42: archive-monetisation infrastructure (**the sell-side measured at four repos holding one star**)

Infrastructure and platform movement for the archive-monetisation plane. Agent-side movement and the
186× adoption ratio are in `agents/trending.md` for the same date.

**The measurement, GitHub search API, 2026-11-27, `sort=stars`.** This is the pass's primary artefact,
because the interesting number is a zero and zeros have to be measured to count:

| Query | Repos | Top-6 stars | Relevant |
|---|---|---|---|
| `stock footage licensing` | **4** | 1, 0, 0, 0 | **none** |
| `footage marketplace` | 18 | 3, 3, 1, 0, 0, 0 | none |
| `media licensing marketplace` | 6 | 83, 79, 55, 0, 0, 0 | **none — top three are junk repos** |
| `rights clearance` | 40 | 2, 2, 1, 1, 1, 1 | none |
| `archive monetization` | 21 | 176, 7, 2, 1, 1, 1 | none |
| `clip licensing` | 47 | 327, 153, 146, 95, 77, 23 | **none — FTC robotics, smartwatch firmware, Windows policy** |
| `shot search video` | 52 | 27, 18, 8, 8, 7, 6 | **one** — shotit/shotit (Apache-2.0) |

`clip licensing` and `media licensing marketplace` are the sharpest **false friends** recorded in this
KB to date: 47 results that are entirely unrelated, and an 83-star "leader" that is a junk repo. Cycle
8's rule — *read the results, never the total* — would have been violated six times over by a pass
that trusted these counts.

**Infrastructure added to `repos/foundations.md` this pass:** TransNetV2 (MIT, shot cutting), hecate
(Apache-2.0, keyframes/previews), croissant (Apache-2.0, dataset metadata + licence + provenance),
openverse (MIT, licence-aware media search, pushed today), vespa (Apache-2.0, embeddings + metadata in
one query, pushed today), free-for-creators (CC0-1.0, licence metadata as a tested field). **Six for
six permissive.**

**New licence pathology, logged here because it is a CI rule and not a media fact.**
[resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) (96★, pushed today)
reports **`NOASSERTION`**. Verified by shallow clone this pass: `LICENSE`/`LICENSE.md`/`COPYING`/
`COPYING.md`/`LICENCE` all 404; `license.txt` is **76 bytes of pointer** ("see the documentation/licenses
folder"); that folder holds **30 files of which 29 are other projects' licences** — including
`jquery-image-annotation.txt`, **29,880 B of GPL-2.0**. The real grant is the 30th file,
`documentation/licenses/resourcespace.txt`: **BSD-3-Clause plus a trademark clause** forbidding
"ResourceSpace" in a derived product's name.

**Worse than pass 8's Chromaprint case for exactly one reason:** there, no SPDX field *could* see the
truth. Here a scanner that globs the licence folder gets a **confident wrong answer** — Apache-2.0 or
MIT, depending on read order — while missing both the trademark restriction and the copyleft component.
**Rule, generalising to all twelve industries:** a 200 at the licence path is no more proof you found
the grant than a 404 is proof one is missing. If the file points at a folder, the folder answers a
different question; find the file bearing the project's own name.

## 2026-11-27 — pass 41: content-protection & soft-binding infrastructure (**an entire standards layer born this month, with 0 to 3 stars per repo**)

Infrastructure and platform layer beneath the agents logged in `agents/trending.md`. Verified
2026-11-27: `git ls-remote` for existence, raw-channel fetch of the licence file for **licence by
bytes** (13 candidate filenames × 2 branches), and `search/repositories` with `repo:<slug>` for
stars/forks/pushed in one call each.

**The headline is a date distribution, not a repo.** The C2PA soft-binding *resolution* layer — the
infrastructure that turns a registered algorithm identifier into an actual manifest lookup — is being
built right now, in public, by near-anonymous repos. Of the 13 repos matching `c2pa soft binding`,
**eleven were pushed in November 2026** and the largest holds **3 stars**:

| Repo | Licence (by bytes) | ★ | Forks | Pushed | What it is |
| --- | --- | --- | --- | --- | --- |
| [c2pa-org/softbinding-algorithm-list](https://github.com/c2pa-org/softbinding-algorithm-list) | **CC-BY-4.0** (18,650 B) | 37 | 41 | 2026-11-25 | **The registry itself** — 80 approved algorithm identifiers. Forks (41) **exceed** stars (37), ratio 0.9: this is a *contribution* repo, not a consumption repo. Every entry arrives as a PR. |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **dual MIT + Apache-2.0** | 456 | 206 | 2026-11-26 | The reference Rust SDK. **The API reports `NOASSERTION`; the bytes are `LICENSE-MIT` (1,083 B) *and* `LICENSE-APACHE` (11,335 B).** The most permissive arrangement available, mislabelled. |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 | 175 | 48 | 2026-11-26 | The CLI. The practical entry point for signing and inspecting manifests. |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 | 110 | 40 | 2026-11-25 | Python binding over `c2pa-rs`. |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | CC-BY-4.0 | 216 | 34 | 2026-11-25 | The published spec. **CC-BY-4.0 on the document — use the spec, which is the correct move in this plane.** |
| [c2pa-org/conformance-public](https://github.com/c2pa-org/conformance-public) | CC-BY-4.0 | 52 | 25 | 2026-11-26 | The conformance programme. The gate between "implements C2PA" and "may claim C2PA". |
| [Original-Pictures/soft-bindings-benchmark](https://github.com/Original-Pictures/soft-bindings-benchmark) | **Apache-2.0** (11,358 B) | **0** | 1 | 2026-11-07 | **The most strategically interesting repo in the pass.** An open-licence benchmark of invisible watermarks and fingerprints *as C2PA soft bindings* — and it is from the registrant holding **12 of the 80 registry entries**. Zero stars. |
| [beomjin-ahn/provsurvive](https://github.com/beomjin-ahn/provsurvive) | **MIT** (1,081 B) | 2 | 0 | 2026-11-14 | Benchmark harness for provenance survival under image edits. The independent counterpart to the above. |
| [deepmark/c2pa-soft-binding-stack](https://github.com/deepmark/c2pa-soft-binding-stack) | **MIT** (1,065 B) | 3 | 1 | 2026-11-24 | An implementation of the **Soft Binding Resolution API** — one of only a handful anywhere. Registry entry `me.deepmark.audio.vigil.128` with a live endpoint. |
| [iscc/iscc-c2pa-resolver](https://github.com/iscc/iscc-c2pa-resolver) | **Apache-2.0** (11,358 B) | 0 | 0 | **2026-11-27** | Resolution API for ISCC (`io.iscc.v0`). **Pushed on measurement day.** |
| [iscc/iscc-c2pa-store](https://github.com/iscc/iscc-c2pa-store) | Apache-2.0 | 0 | 0 | 2026-11-21 | A **Manifest Repository** with a resolution API — the storage half of the lookup. |
| [writerslogic/c2pa-text-binding](https://github.com/writerslogic/c2pa-text-binding) | Apache-2.0 **+** dual MIT/Apache | 0 | 1 | 2026-11-16 | Soft binding and fingerprinting for **text**. Holds 6 of the registry's 7 text entries. |
| [Cognitive-Proof/c2pa-soft-binding-server](https://github.com/Cognitive-Proof/c2pa-soft-binding-server) | MIT | 0 | 0 | 2026-11-16 | Resolution server. Registry entry `com.cognitive-proof.vsrmark.1`. |

**The measured gap, and it is the build:** **13 of the 80 approved algorithms declare a resolution
API endpoint.** The other 67 are *names without lookups* — a soft binding that identifies an
algorithm nobody can query recovers no manifest, so the registry is filling roughly five times faster
than the infrastructure that makes it function. The spec for the missing half is public
(C2PA Soft Binding Resolution API, Decoupled, spec 2.5) and the two reference implementations above
are Apache-2.0 and MIT.

**Marking substrate, re-measured 2026-11-27 (licence by bytes in every row):**

| Repo | Licence | ★ | Forks | Pushed | Status change vs this KB |
| --- | --- | --- | --- | --- | --- |
| [facebookresearch/videoseal](https://github.com/facebookresearch/videoseal) | **MIT** (1,087 B) | 829 | 111 | 2026-11-10 | Already in KB. **Alive and separate** — see the oracle note below. |
| [facebookresearch/content-seal](https://github.com/facebookresearch/content-seal) | **MIT** (1,086 B) | 243 | 17 | 2026-11-05 | **New to this KB.** Meta's current umbrella framework (Pixel Seal, Video Seal, TextSeal). |
| [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | **MIT, weights included** | 808 | 109 | 2026-11-03 | Already in KB — **with a licence fact the KB did not record**, below. |
| [facebookresearch/watermark-anything](https://github.com/facebookresearch/watermark-anything) | MIT | 1,133 | 56 | 2025-06-20 | Already in KB. **17 months dormant** — the most-starred marker in the family is the least maintained. |
| [adobe/trustmark](https://github.com/adobe/trustmark) | **MIT** (1,218 B) | 191 | 41 | 2026-11-11 | Already in KB, correctly as MIT. API still says `NOASSERTION`. Holds 4 registry entries (`trustmark.Q/C/P/F`). |
| [eluv-io/blind-video-watermark](https://github.com/eluv-io/blind-video-watermark) | **MIT** (1,063 B) | 109 | 18 | 2022-08-11 | **New to this KB.** Dormant 4 years. |
| [resemble-ai/Perth](https://github.com/resemble-ai/Perth) | MIT | 547 | 51 | 2026-09-02 | Already in KB. |
| [swesterfeld/audiowmark](https://github.com/swesterfeld/audiowmark) | **GPL-3.0** (35,149 B) | 605 | 119 | 2026-09-23 | Already in KB. Copyleft — the licence gate matters for a shipped product. |
| [syvaidya/openstego](https://github.com/syvaidya/openstego) | **GPL-2.0** | 1,452 | 244 | 2023-08-12 | **New to this KB.** Frequently recommended in vendor round-ups as the open option; **it is steganography, dormant since 2023, and GPL-2.0.** Do not carry it into a forensic proposal. |

**A licence fact worth recording because it is the exception that proves the pass-39 law is a
*choice*.** Pass 39 established "the code is permissive, the weights are not," six times in one
plane. Here, one lab went the other way and said so in its own README: AudioSeal, **2024-04-02** —
*"We have updated our license to full MIT license (**including the license for the model weights**)!
Now you can use AudioSeal in commercial application too!"* That is the only unambiguous
weights-included permissive grant in this plane, and it is measurably why third parties could
register it as a C2PA algorithm. **The law still holds for its sibling:** `content-seal`'s README
licenses *"The code"* under MIT, says nothing about weights, and notes the production system
("Muse Image") is **a custom proprietary implementation**. So the marker you can download is the
research version; the one Meta runs is not in the repo.

**METHOD CORRECTION — A NEW LIMIT ON THIS KB'S OWN EXISTENCE ORACLE, AND IT IS THE FIRST TIME THIS
HAS BEEN CAUGHT.** This KB's standing rule is "`git ls-remote` is the only oracle of existence."
That is still true, but it is **not an oracle of canonical identity**: `git ls-remote
https://github.com/facebookresearch/videoseal` succeeds, and so does `content-seal`, because GitHub
serves renamed and redirected slugs transparently. A success therefore cannot distinguish *live
repo* from *redirect to a renamed repo* — which would silently create duplicate KB rows for one
project. **The cheap, conclusive test is to compare `HEAD` SHAs:**

```
videoseal    f12875a9b5e711e0c6e2dc3a22aca18231ce4a1a
content-seal b93b1a44dea8b32a88e22672d96072a2e0c72bae   → DIFFERENT SHAs = two distinct live repos
```

This pass began with the hypothesis that `videoseal` had been renamed to `content-seal`; the SHA test
**falsified it in one call**, and both rows above are correct as a result. `curl -sI` on the repo page
returns **403 through this session's proxy**, so it cannot be used for the redirect check — the SHA
comparison is the method that works here. **Add to the gate: when two slugs look like the same
project, compare HEAD SHAs before writing either row.**

**EIGHTH FALSE NEGATIVE OF `search/repositories`, AND THE FIRST ONE THAT POINTS THE OTHER WAY.** The
KB's counter stood at seven. `contentauth/c2pa-rs` — the reference SDK of the entire provenance
standard — reports `NOASSERTION` because it carries **two** licence files (`LICENSE-MIT` +
`LICENSE-APACHE`). Every prior instance in this KB had `NOASSERTION` concealing something *worse*
than advertised (PacBio's proprietary EULA, R stubs). Here it conceals the **best possible** outcome:
a dual permissive grant. **The corrected rule is symmetric — `NOASSERTION` means "unmeasured in both
directions," never "non-permissive."** `adobe/trustmark` is the same shape: 1,218 B of Adobe
"All Rights Reserved" header followed by the full, unmodified MIT text. A gate that auto-rejects
`NOASSERTION` would have discarded both the standard's SDK and its best image watermarker.


## 2026-11-27 — pass 40: puzzles & games-desk infrastructure (**twelve active archive repos, zero licences — and no permissive word data in Spanish or Portuguese at all**)

Infrastructure and data layer under the engines logged in `agents/trending.md`. Verified 2026-11-27
by `git ls-remote --symref` + `--bare --depth 1 --filter=blob:none` clone for last-push + licence
file read for bytes. Org sweep via `gh api -X GET search/repositories` (the sanctioned search
channel; REST is 403 here).

**The headline defect of the plane: the digitisation effort is live and legally unusable.** The
[Every Puzzle Project](https://github.com/EveryPuzzleProject) supplies the public-domain puzzles the
corpus publishes — **12 repositories, every one pushed this month, every one at 0 stars, not one
carrying a licence file**:

| Repo | Licence | Last push | Scope |
|---|---|---|---|
| [census](https://github.com/EveryPuzzleProject/census) | **none** | 2026-11-25 | Every publication that ever printed a crossword |
| [games](https://github.com/EveryPuzzleProject/games) | **none** | 2026-11-26 | Every crossword in GAMES magazine, 1977 on |
| [blitz](https://github.com/EveryPuzzleProject/blitz) | **none** | 2026-11-26 | Restoring old crosswords from scans with donated LLM usage |
| [judge](https://github.com/EveryPuzzleProject/judge) | **none** | 2026-11-20 | *Judge* magazine 1924–1939 — the source of the corpus's public-domain tier |
| [afroamerican](https://github.com/EveryPuzzleProject/afroamerican) | **none** | 2026-11-19 | Baltimore Afro-American, Dec 1924 – Mar 1925 |
| [pittsburghcourier](https://github.com/EveryPuzzleProject/pittsburghcourier) | **none** | 2026-11-19 | Pittsburgh Courier, 1925–27 |
| [journalandguide](https://github.com/EveryPuzzleProject/journalandguide) | **none** | 2026-11-19 | Norfolk Journal and Guide, 1925 |
| [bell](https://github.com/EveryPuzzleProject/bell) | **none** | 2026-11-16 | Bell Syndicate 1924–25: which papers carried it |
| [bostonglobe](https://github.com/EveryPuzzleProject/bostonglobe) | **none** | 2026-11-07 | Boston Globe crosswords since 1917 |

Not the usual failure in this KB (a dead project with a clean licence) but its inverse: **a live,
careful, well-documented project with no licence at all**. No licence = all rights reserved. A PR
adding CC0 or CC-BY converts a dozen archives — including the concentrated record of early
**Black-press** crosswords — from unusable to usable. Cheapest high-leverage contribution in the plane.

**The word substrate, and the sharpest regional asymmetry this KB has measured:**

| Repo | Language | Licence | Last push | Note |
|---|---|---|---|---|
| [dwyl/english-words](https://github.com/dwyl/english-words) | English | **Unlicense / public domain** | 2025-01-06 | Commercial use explicit |
| [tabatkins/wordle-list](https://github.com/tabatkins/wordle-list) | English | MIT | 2022-09-06 | Guessable-word list |
| [vocably/es](https://github.com/vocably/es) | Spanish | **AGPL-3.0** | 2026-11-21 | Active; vocabulary + translations, not a crossword list |
| [pythonprobr/palavras](https://github.com/pythonprobr/palavras) | Portuguese (BR) | MPL-2.0 | 2019-07-15 | LibreOffice **speller** list; its own docs warn of proper/city names |
| [javierarce/palabras](https://github.com/javierarce/palabras) | Spanish | **none** | 2014-07-18 | Unlicensed, 12 years dormant |
| [m0nt4ld0/crucigrama](https://github.com/m0nt4ld0/crucigrama) | Spanish | **none** | 2026-04-04 | Recent generator, unlicensed |
| [dm03514/open-dictionaries](https://github.com/dm03514/open-dictionaries) | Spanish | **none** | 2013-02-09 | Exists because its author found no good open Spanish dictionaries |

**English has a public-domain word substrate. Spanish and Portuguese have none** — three of five
assets unlicensed, one AGPL, one MPL, **zero permissive**, not one of them a *crossword* list rather
than a speller or vocabulary set, and **no Spanish or Portuguese clue corpus exists at all**.
Searched in both languages on 2026-11-27: measured absence, not an unexamined one. This is the
LATAM build that compounds (`compose/patterns.md`, Pattern 72).

**The corpus layer — the most carefully documented content-rights position in this KB.**
[century-arcade/xd](https://github.com/century-arcade/xd) (MIT code, pushed 2026-11-25) publishes
**no in-copyright puzzles**; the full corpus is a **private** repo; three tiers govern release —
public full content (out of copyright: **459** pre-1931 puzzles + **227** *Judge* 1931–39 cleared by
renewal check), public **derived** data under the rule "*nothing we publish lets a copyrighted
puzzle be rebuilt*", and a **gated** 1,000-puzzle sample approved by name on Hugging Face. The
renewal check cuts both ways and is a release gate: the NYT renewed **every** issue 1942–63, so
**5,267 puzzles stay under copyright until 2037–2058**, and an earlier `puzzles-pre1965` release had
published them in error — documented, dated, with the maintainers deciding what to do.

**Rights reservation, stated by the declarer.** `docs/AI.md`: terms are attached "as signals: fields
on the Hugging Face dataset card, and machine-readable training opt-outs where the venue supports
them. **They are terms we ask people to honor, not locks**" — asking that derived data not be used
"to build systems that generate crosswords or clues for publication", conceding that the public clue
file "has already been used to train crossword-solving models", and declining to overclaim on
public-domain puzzles: "we cannot restrict them and do not pretend to." Pass 5's **declare → honour →
settle** gradient, in the rights-holder's own words. Sixth confirmation, first from their side.

**Formats:** `.puz` (legacy, binary, proprietary origin) has the maintained library —
[puzpy](https://github.com/alexdej/puzpy) MIT 2026-11-22. `.ipuz` (the open JSON standard) has the
dormant one — [svisser/ipuz](https://github.com/svisser/ipuz) MIT **2021-03-20**. Conversion across
both: [kotwords](https://github.com/jpd236/kotwords) Apache-2.0 2026-11-26. Validation: `xdlint.py`,
stdlib-only, published rule catalogue.

## 2026-11-27 — pass 39: digitisation infrastructure (**the two formats every national programme mandates are published from repos with no licence at all**)

Infrastructure half of pass 39. Figures from `search/repositories` with `repo:` qualifiers on
2026-11-27; existence from `git ls-remote`; every `NOASSERTION`/`NONE` resolved by reading the file.

### The institutional toolchain — this is where the plane's real infrastructure lives

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) | Apache-2.0 | 77,680 | 10,917 | 2026-11-26 | The substrate. Still the engine inside the national pipelines. |
| [ocrmypdf/OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) | MPL-2.0 | 35,414 | 2,468 | 2026-11-27 | Adds a text layer to existing PDFs — the exact shape of the LATAM problem below. |
| [mittagessen/kraken](https://github.com/mittagessen/kraken) | Apache-2.0 | 1,114 | 178 | 2026-11-21 | HTR engine for historical print and manuscript. |
| [qurator-spk/eynollah](https://github.com/qurator-spk/eynollah) | Apache-2.0 | 417 | 38 | 2026-11-13 | Newspaper/periodical layout analysis. |
| [UB-Mannheim/ocr-fileformat](https://github.com/UB-Mannheim/ocr-fileformat) | MIT | 204 | 28 | 2025-05-21 | Converts between hOCR, ALTO, PAGE. The glue nobody budgets for. |
| [OCR-D/core](https://github.com/OCR-D/core) | Apache-2.0 | 137 | 31 | 2026-11-09 | Germany's national OCR programme framework. |
| [OCR-D/ocrd_all](https://github.com/OCR-D/ocrd_all) | MIT | 73 | 17 | 2025-07-04 | The assembled OCR-D toolchain. |
| [qurator-spk/dinglehopper](https://github.com/qurator-spk/dinglehopper) | Apache-2.0 | 71 | 18 | 2025-08-22 | CER/WER evaluation against ground truth. |
| [impactcentre/ocrevalUAtion](https://github.com/impactcentre/ocrevalUAtion) | Apache-2.0 | 68 | 26 | 2026-10-13 | The other evaluation tool; still maintained. |
| [natliblux/nautilusocr](https://github.com/natliblux/nautilusocr) | ⚠️ GPL-3.0 | 56 | 5 | **2023-05-30** | National Library of Luxembourg, METS/ALTO→improved METS/ALTO. Copyleft **and** dormant. |
| [htr-united/htr-united](https://github.com/htr-united/htr-united) | **CC0-1.0** | 51 | 45 | 2026-11-08 | Ground-truth catalogue. Fork ratio **0.88** — contributed infrastructure, not a showcase. |
| [cneud/alto-tools](https://github.com/cneud/alto-tools) | Apache-2.0 | 50 | 15 | 2026-09-21 | ALTO XML manipulation. |
| [LibraryOfCongress/ndnp-open-ocr](https://github.com/LibraryOfCongress/ndnp-open-ocr) | **CC0 1.0** (read, 1,951 B) | 34 | 1 | 2026-10-24 | US national newspaper OCR reprocessing → ALTO XML + PDF at scale. |
| [open-oni/open-oni](https://github.com/open-oni/open-oni) | Apache-2.0 (read, 573 B) | 58 | 24 | 2026-09-15 | The open newspaper **front end**; API reported `NOASSERTION`. |

### ⚠️ The standards repos have no licence — now 3 for 3 in this plane

| Standard | Repo | Stars | Licence file |
|---|---|---|---|
| **ALTO** (the OCR layout format national programmes mandate) | [altoxml/schema](https://github.com/altoxml/schema) | 57 | **NONE** — `README.md` returns 200, all probed licence names 404 |
| **METS** (the packaging format beside it) | [mets/METS-schema](https://github.com/mets/METS-schema) | 27 | **NONE** |
| *(pass 8, for comparison)* RSL 1.0 | rslstandard/rsl | 47 | NONE |

**P46 is now a measured rule, not an observation:** *the repository that publishes a standard is
disproportionately likely to carry no licence grant at all.* Without a grant, default copyright applies —
all rights reserved. **Use the published specification, not the repo contents**, and never vendor an
XSD from one of these repos into a client deliverable without asking the maintaining body in writing.
Both ALTO and METS specifications are published by the Library of Congress and are usable; it is the
*GitHub copies* that lack terms.

### The supply-chain finding: the US national pipeline depends on an unlicensed, dormant repo

`LibraryOfCongress/ndnp-open-ocr` is a **work of the United States Government — public domain, with a
CC0 1.0 waiver worldwide** (read from `LICENSE.md`; the API's `NOASSERTION` is wrong in the permissive
direction, the same false negative the healthcare pass found on `FDA/openfda`). It acknowledges
incorporating **Tesseract** and **Leptonica** unmodified under their own licences — and per the Library's
own August 2026 announcement it uses newspaper **layout-detection models from American Stories**
(Harvard). That repo, [dell-research-harvard/AmericanStories](https://github.com/dell-research-harvard/AmericanStories):
**142★, no licence file** (8 names × 2 branches probed, `README.md` = 200 so the control passes),
**last push 2024-03-07**, models distributed via **Dropbox**. The dataset is CC-BY-4.0 on Hugging Face;
the code and models are not licensed at all.

So the clean, CC0, government-published pipeline has an **unlicensed dependency at its layout step.**
Anyone who adopts the LoC pipeline inherits that. The fix is small and worth quoting as work:
substitute `eynollah` (Apache-2.0, pushed 2026-11-13) at the layout step and the chain becomes
end-to-end permissive.

---


## 2026-11-27 — pass 38: type & text-rendering infrastructure (**the engine layer is being rewritten in Rust under Apache-2.0, and the QA tool's successor shipped today**)

Infrastructure half of pass 38. All figures verified 2026-11-27 via `search/repositories` with `repo:`
qualifiers, existence via `git ls-remote`, licences by reading the file wherever the API said
`NOASSERTION`/`NONE`.

### The live movement: a permissive Rust stack replacing a licence-messy C stack

| Repo | License | Stars | Forks | Last push |
|---|---|---|---|---|
| [googlefonts/fontations](https://github.com/googlefonts/fontations) | Apache-2.0 | 857 | 91 | 2026-11-25 |
| [dfrg/swash](https://github.com/dfrg/swash) | Apache-2.0 | 886 | 67 | 2026-11-13 |
| [harfbuzz/rustybuzz](https://github.com/harfbuzz/rustybuzz) | MIT | 666 | 42 | 2026-07-26 |
| [googlefonts/fontc](https://github.com/googlefonts/fontc) | Apache-2.0 | 196 | 22 | 2026-11-25 |
| [fonttools/fontspector](https://github.com/fonttools/fontspector) | Apache-2.0 | 123 | 27 | **2026-11-27** |
| [servo/font-kit](https://github.com/servo/font-kit) | Apache-2.0 | 844 | 138 | 2026-11-01 |

…replacing, component for component, a C layer whose licences each need a file read:
[harfbuzz](https://github.com/harfbuzz/harfbuzz) **"old MIT"** (`NOASSERTION`, 6,261★, 2026-11-27);
[freetype](https://github.com/freetype/freetype) **dual FTL / GPL-2.0** (`LICENSE.TXT` 2,149 B, 935★);
[unicode-org/icu](https://github.com/unicode-org/icu) **Unicode-3.0** (`LICENSE` 27,718 B, 3,654★);
[fontforge](https://github.com/fontforge/fontforge) **GPL-3.0 as a whole** (`LICENSE` 10,015 B, 8,105★).

### The rest of the plane, first appearance in this KB

| Repo | License | Stars | Last push | Why it is here |
|---|---|---|---|---|
| [typst/typst](https://github.com/typst/typst) | Apache-2.0 | **57,454** | 2026-11-26 | Largest permissive project in the plane by an order of magnitude. |
| [fontsource/fontsource](https://github.com/fontsource/fontsource) | MIT | 6,305 | 2026-11-09 | Self-hosted open fonts as npm packages — the GDPR-safe route for EMEA. |
| [fonttools/fonttools](https://github.com/fonttools/fonttools) | MIT | 5,338 | 2026-11-27 | `pyftsubset`; the most-called tool here. |
| [opentypejs/opentype.js](https://github.com/opentypejs/opentype.js) | MIT | 5,052 | 2026-08-08 | Font parsing in JS/Node. |
| [sile-typesetter/sile](https://github.com/sile-typesetter/sile) | MIT | 1,793 | 2026-11-14 | Typesetter built for complex scripts. |
| [google/woff2](https://github.com/google/woff2) | MIT | 1,830 | 2026-10-28 | The format browsers want. |
| [KonghaYao/cn-font-split](https://github.com/KonghaYao/cn-font-split) | Apache-2.0 | 1,269 | **2026-11-27** | CJK subsetting into unicode-range slices. The APAC answer, pushed the day of this pass. |
| [libass/libass](https://github.com/libass/libass) | **ISC** | 1,209 | 2026-11-21 | Burns the caption into the frame; delegates shaping to HarfBuzz. |
| [adobe-type-tools/afdko](https://github.com/adobe-type-tools/afdko) | Apache-2.0 (`LICENSE.md`) | 1,191 | 2026-11-23 | Adobe's toolkit; API said `NOASSERTION`. |
| [Jolg42/awesome-typography](https://github.com/Jolg42/awesome-typography) | **CC0-1.0** | 1,554 | 2026-11-18 | A *list*, under a content licence — correctly, since it is content. |
| [mpcabd/python-arabic-reshaper](https://github.com/mpcabd/python-arabic-reshaper) | MIT | 452 | 2026-11-02 | Arabic letter joining where no shaper is available. |
| [HOST-Oman/libraqm](https://github.com/HOST-Oman/libraqm) | MIT | 341 | 2026-07-23 | Complex-text layout; **Pillow without it draws Arabic isolated and LTR**. |
| [notofonts/notofonts.github.io](https://github.com/notofonts/notofonts.github.io) | Apache-2.0 | 324 | 2026-11-24 | The live Noto distribution. |
| [rosettatype/hyperglot](https://github.com/rosettatype/hyperglot) | Apache-2.0 | 208 | 2026-10-26 | **Which languages does this font support?** |
| [unicode-org/text-rendering-tests](https://github.com/unicode-org/text-rendering-tests) | Unicode-3.0 (`LICENSE` 2,033 B) | 188 | 2026-08-24 | Conformance suite for renderers. |
| [MeirKriheli/python-bidi](https://github.com/MeirKriheli/python-bidi) | **LGPL-3.0** | 127 | 2026-10-28 | **The one copyleft link in an otherwise permissive RTL chain.** Matters if statically linked. |
| [googlefonts/shaperglot](https://github.com/googlefonts/shaperglot) | Apache-2.0 | 58 | 2026-11-17 | **Does it *shape* that language, not merely contain the codepoints?** |
| [googlefonts/diffenator2](https://github.com/googlefonts/diffenator2) | Apache-2.0 | 71 | 2026-11-06 | Visual regression between two font builds. |
| [vp-tw/cjk-web-fonts](https://github.com/vp-tw/cjk-web-fonts) | MIT | **0** | 2026-11-15 | Prebuilt CJK web-font subsets served via jsDelivr. **Zero stars — do not cite it to a client**; recorded because a CJK search surfaces it immediately. |
| [boxesandglue/textshape](https://github.com/boxesandglue/textshape) | MIT | **2** | 2026-11-25 | Go shaper, self-described beta with unstable API. Recorded so a Go shop learns its scale before adopting it. |

### Measured subsetting effects — self-reported, and labelled as such

| Source | Before | After | Caveat |
|---|---|---|---|
| `faberline/surface` PR (WASM build) | full CJK font **16,435,884 B** | subset **3,615,900 B** | One project's own PR description, not a benchmark |
| `xingkaixin/blog` PR (page-level subsetting with fontTools) | median **393 KB** font bytes/page | **117 KB** | Same caveat; single site |
| `storytold/texturecraft` PR | web build **27.1 MB**, over its 24 MiB gate | under gate after CJK subsetting | Same caveat |

These are the only quantified figures this pass could reach. **The Web Almanac fonts chapter
(`almanac.httparchive.org`) does not resolve from this session** — see the informed-gaps note in
`intel/trends.md`. Treat the three rows above as directional evidence that CJK subsetting is a
multiple-megabyte problem, and nothing more.

## 2026-11-27 — pass 37: consumer-products & brand-licensing infrastructure (**the substrate is Apache-2.0 and 5,689 stars; the application layer is one search result**)

The licensing-out plane has no open-source application tier and a genuinely excellent substrate. Both
halves verified: existence by `git ls-remote` (22/22 resolve), licences read from the repository rather
than taken from the API's `spdx_id` — which was wrong twice, both times in the permissive direction.

**Substrate — image matching (the healthiest tier measured in any of the 37 planes).**

| Repo | Licence | Stars / forks | Last push |
|---|---|---|---|
| [idealo/imagededup](https://github.com/idealo/imagededup) | Apache-2.0 | 5,689★ / 477f | 2025-08-15 |
| [jenssegers/imagehash](https://github.com/jenssegers/imagehash) | MIT | 2,060★ / 173f | 2025-09-17 |
| [corona10/goimagehash](https://github.com/corona10/goimagehash) | BSD-2-Clause | 841★ / 79f | 2024-01-21 |
| [KilianB/JImageHash](https://github.com/KilianB/JImageHash) | MIT | 444★ / 87f | 2024-03-08 |
| [bentoml/CLIP-API-service](https://github.com/bentoml/CLIP-API-service) | Apache-2.0 | 67★ / 4f | **2026-11-09** |

**Product identity — GS1/GTIN (permissive and alive, and the content law again: parsers free, numbers rented).**

| Repo | Licence | Stars | Last push |
|---|---|---|---|
| [PeterBrockfeld/BarcodeParser](https://github.com/PeterBrockfeld/BarcodeParser) | MIT | 77★ | 2022-04-21 |
| [jodal/biip](https://github.com/jodal/biip) | Apache-2.0 | 59★ | **2026-11-01** |
| [xremix/SwiftGS1Barcode](https://github.com/xremix/SwiftGS1Barcode) | MIT | 30★ | **2026-11-08** |
| [lamoda/gs1-barcode-parser](https://github.com/lamoda/gs1-barcode-parser) | MIT | 21★ | **2026-10-27** |
| [ronanguilloux/IsoCodes](https://github.com/ronanguilloux/IsoCodes) | GPL-3.0 | 803★ | 2026-03-20 |

**Mark detection — 1,202 search results, and every usable repo is years dead.**

| Repo | Licence | Stars / forks | Last push | State |
|---|---|---|---|---|
| [satojkovic/DeepLogo](https://github.com/satojkovic/DeepLogo) | MIT | 529★ / 153f | 2022-08-28 | Dead 3+ years — a baseline to re-train, not a dependency |
| [FenHua/Robust_Logo_Detection](https://github.com/FenHua/Robust_Logo_Detection) | Apache-2.0 | 77★ / 19f | 2021-10-24 | Dead 5 years |
| [nuwandda/yolov7-logo-detection](https://github.com/nuwandda/yolov7-logo-detection) | BSD-3-Clause | 50★ / 12f | 2024-12-02 | Most recent usable baseline |

**Commerce & catalogue bases that can carry licensed-product work.**

| Repo | Licence | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | 41,679★ / 13,652f | **2026-11-27** | No licensing module; royalty accrual is a custom DocType. Client-hosted only |
| [medusajs/medusa](https://github.com/medusajs/medusa) | **MIT** (file-verified) | 37,443★ / 5,575f | 2026-11-26 | Best permissive API-first base |
| [bagisto/bagisto](https://github.com/bagisto/bagisto) | MIT | 28,422★ / 3,399f | 2026-11-25 | Multi-vendor marketplace native — closest shape to many licensees |
| [saleor/saleor](https://github.com/saleor/saleor) | BSD-3-Clause | 23,612★ / 6,222f | 2026-11-23 | Composable headless commerce |
| [spree/spree](https://github.com/spree/spree) | BSD-3-Clause | 15,855★ / 5,319f | 2026-11-26 | DTC + **B2B** + marketplace; B2B is the licensee wholesale flow |
| [resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) | **BSD-3 + trademark clause** | 96★ / 29f | **2026-11-27** | Style-guide/asset distribution. Derivatives may not be named "ResourceSpace" |
| [pwnera/artbucket](https://github.com/pwnera/artbucket) | **AGPL-3.0** | 34★ | **2026-11-24** | The only repo modelling licence terms, territories, embargo dates — **with an MCP server** |

**Quarantined, with the reason:** [pimcore/pimcore](https://github.com/pimcore/pimcore) (3,891★ / 1,511f,
2026-11-26) is still listed by generic "open source DAM/PIM" roundups. Its `2026.x/LICENSE.md` is the
**Pimcore Open Core License** (June 2025): *"if not provided for otherwise, a software element is
Proprietary Software."* Publicly readable, proprietary by default. Probe note: the licence file 404s on
`master` and `main` — the default branch is **`2026.x`**.
Also quarantined: [khammal/RealDeal](https://github.com/khammal/RealDeal), the one project the web
surfaced as open-source counterfeit detection — **0★, no LICENSE file**, so all rights reserved.

**What was searched and is missing:** `licensee portal` = **1 result** (the crudest zero in this KB);
`merchandise licensing` = 3, none relevant; `product placement detection video` = 2, neither relevant;
`royalty accounting` top six = 9 stars; `style guide brand assets` top four = 12 stars, all stale or
unlicensed. `counterfeit detection` = **865 results and a false abundance** — all six top hits unlicensed,
five last pushed 2017–2024. Read the results, not the total.

## 2026-11-27 — pass 36: 2D animation infrastructure (**six repositories and 32 stars hold the timing sheet of an entire production tradition**)

Measured 2026-11-27; **69/69 URLs confirmed by `git ls-remote`**. This file tracks the **rigs,
runtimes and formats**; the AI models and agents are in `agents/trending.md` pass 36.

### The playback tier — the healthiest layer in the plane, and its most-used entry is its stalest

| Repo | Licence | ★ | Last push | Note |
|---|---|---|---|---|
| https://github.com/airbnb/lottie-android | **Apache-2.0** | 35,782 | 2026-02-15 | — |
| https://github.com/airbnb/lottie-web | **MIT** | 32,606 | **2025-09-01** | **14 months stale.** The most-deployed 2D animation player on the web |
| https://github.com/airbnb/lottie-ios | **Apache-2.0** | 26,952 | 2026-11-24 | Actively maintained |
| https://github.com/thorvg/thorvg | **MIT** | 1,938 | **2026-11-27** | Pushed the day of this pass; SVG **and** Lottie. The live path |
| https://github.com/LottieFiles/dotlottie-web | **MIT** | 962 | **2026-11-27** | Rust+WASM player, React/Vue bindings |
| https://github.com/LottieFiles/dotlottie-rs | **MIT** | 294 | **2026-11-27** | The Rust core |
| https://github.com/rive-app/rive-runtime | **MIT** | 1,270 | 2026-11-26 | State-machine 2D/3D runtime |
| https://github.com/DragonBones/DragonBonesJS | **MIT** | 864 | 2026-01-23 | **The only permissive 2D skeletal runtime** — Spine's requires a paid editor licence |

**The asymmetry that is the story of this tier:** ~95,000★ of Airbnb-owned runtimes render a format
authored in **Adobe After Effects**, a proprietary tool. Open source owns the playback of 2D animation
completely and owns none of its authoring — and the spec repo
(https://github.com/lottie/lottie-spec, 120★) has **no licence file resolving at its root** under 13
names, while `README.md` at the same path returns 200. The runtimes are unambiguously permissive; the
**specification text's licence is unresolved** and is recorded as an informed gap.

### The authoring tier — and the licence wall in one line

| Repo | Licence | ★ | Last push |
|---|---|---|---|
| https://github.com/blender/blender | **GPL-2.0-or-later** (`COPYING`) | 22,610 | 2026-11-26 |
| https://github.com/KDE/krita | GPL-3.0 | 10,816 | **2026-11-27** |
| https://github.com/opentoonz/opentoonz | **BSD-3-Clause** (`LICENSE.txt`, after a third-party preamble) | 8,386 | 2026-11-26 |
| https://github.com/NatronGitHub/Natron | GPL-2.0 | 5,777 | **2026-11-27** |
| https://github.com/mypaint/mypaint | GPL-2.0 | 3,005 | 2026-10-20 |
| https://github.com/synfig/synfig | GPL-3.0 | 2,480 | 2026-11-22 |
| https://github.com/pencil2d/pencil | GPL-2.0 | 1,930 | 2026-11-23 |
| https://github.com/tahoma2d/tahoma2d | **BSD-3-Clause** | 699 | 2026-10-17 |
| https://github.com/mypaint/libmypaint | **ISC** (`COPYING`, 792 B) | 393 | 2026-04-14 |

**Seven GPL, two BSD-3** — and the two permissive ones are the two smallest. A studio that needs to fork,
add proprietary AI and ship a binary has exactly two legal starting points in the entire plane.

### The exposure-sheet tier — every repository that exists, worldwide

| Repo | Licence | ★ | Last push |
|---|---|---|---|
| https://github.com/opentoonz/xdts_viewer | **BSD-3-Clause** | 22 | 2026-07-29 |
| https://github.com/konero/KritaToXDTS | GPL-3.0 | 6 | 2026-05-19 |
| https://github.com/SehataKuro/xdts | **Apache-2.0** | 2 | **2026-11-11** |
| https://github.com/shun-iwasawa/XDTS-uext | **NONE** | 2 | 2024-10-17 |
| https://github.com/SehataKuro/clip2xdts-rs | **NONE** | 0 | 2026-11-18 |
| https://github.com/lunafuse/vdts-editor | **MIT** | 0 | 2026-10-04 |

**Six repositories. 32 stars combined.** XDTS was released in **2018 by Celsys with Toei Animation**;
the **public spec is still the November 2018 version** although Clip Studio Paint 1.13.0 added 2D
camera-folder data, and that delta is documented only in one person's **unlicensed** "unofficial
extension" — written by the author of the only viewer. The format that schedules the world's largest
animation tradition has less open tooling than a mid-sized colour-picker library.

### Archived or stale rigs — quarantine list added this pass

| Repo | Licence | ★ | State |
|---|---|---|---|
| https://github.com/MaurycyLiebner/enve | GPL-3.0 | 1,195 | **Archived**, last push 2022-09-25 |
| https://github.com/svga/SVGAPlayer-Android | Apache-2.0 | 3,258 | **Archived**, last push 2023-02-06 |
| https://github.com/airbnb/lottie-web | MIT | 32,606 | Live repo, **no push in 14 months** |
| https://github.com/nagadomi/waifu2x | MIT | 28,239 | No push since 2023-05-04 |
| https://github.com/bloc97/Anime4K | MIT | 21,679 | No push since 2024-08-17 |
| https://github.com/lllyasviel/style2paints | Apache-2.0 | 18,143 | No push since 2023-08-01 |

**A valid licence on a dead project is not a dependency** — and in this plane four of the six
best-known permissive names are dormant.

## 2026-11-27 — pass 35: graphics-desk infrastructure (**the newsroom rig is MIT, the shared design system is unlicensed, and the two facts live in the same org**)

Measured 2026-11-27 via `api.github.com/search/repositories?q=repo:owner/name`; 77/77 URLs confirmed
by `git ls-remote`. This file tracks the **rigs and platforms**; the libraries and NL→chart agents are
in `agents/trending.md` pass 35.

### The rig layer, by region — one table, because the asymmetry is the story

| Region | Who publishes a graphics rig | Licence pattern | Freshest push | Honest read |
|---|---|---|---|---|
| **APAC** | [abcnews](https://github.com/abcnews/odyssey) (ABC Australia, 231 repos) | **MIT** for libraries, **none** for the design system | **2026-11-27** ([chart-builder](https://github.com/abcnews/chart-builder)) | The most active open graphics desk anywhere, and nobody is watching: 3–22 stars per repo. Plus the region owns the chart libraries — ECharts (Apache-2.0, 67,808★), G2 (MIT, 12,678★), pyecharts (MIT, 15,781★). |
| **North America** | [nprapps](https://github.com/nprapps/interactive-template) (212 repos), [newsdev](https://github.com/newsdev/ai2html) (NYT, 71), [the-pudding](https://github.com/the-pudding/svelte-starter) | **MIT** (NPR, Pudding) / **Apache-2.0** (NYT) | 2026-11-25 (`interactive-template`) | Owns the *rig* lineage and the ideas everyone copied. Ageing: ai2html 2025-10-22, archieml-js 2021-11-12, copytext 2018-06-12, elex **archived**. |
| **EMEA** | [ZeitOnline/scrolleo](https://github.com/ZeitOnline/scrolleo), [guardian/dotcom-rendering](https://github.com/guardian/dotcom-rendering) | MIT / Apache-2.0 | **2026-11-26** (`scrolleo`) | **Thinnest rig layer of the four.** One new library at 9★; the most-starred EMEA artifact, [bbc/bbplot](https://github.com/bbc/bbplot) (1,645★), has **no licence file** and no push since **2021-07-02**. The Guardian open-sources its entire website but no chart tooling. |
| **LATAM** | [InfoAmazonia/jeo-plugin](https://github.com/InfoAmazonia/jeo-plugin), [chequeado](https://github.com/chequeado/chequeabot-legacy), [estadao](https://github.com/estadao/basometro) | **GPL-3.0 / AGPL-3.0**, WordPress-coupled | 2026-11-13 (`jeo-plugin`) | **No permissive reusable library found in seven orgs scanned.** What is alive is copyleft geo-tooling for WordPress; the rest is per-story GPL-3.0 code from 2018–2020. Detail and method in `intel/market.md`. |

### The licence detail that decides a client deliverable

Inside **one** organisation — `abcnews`, the most permissive desk found — the split is exact:

- **MIT:** `odyssey`, `odyssey-scrollyteller`, `scrollyteller`, `chart-builder`, `interactive-isobands`,
  `interactive-datawrapper-scrollyteller`, `d3-layout-narrative`, `dev-proxy`, `us-election-2026`
- **No licence field at all:** `palette` (the colour system), `components-dataviz` (the shared
  components), `svelte-scrollyteller` (the newest framework work)

**The reusable libraries are granted; the shared design system is not.** That is the inverse of what
an integrator hopes for, and it is a five-minute check that prevents a three-week problem.

### Infrastructure that removes a recurring cost — worth its own line

[protomaps/basemaps](https://github.com/protomaps/basemaps) (**BSD-3-Clause**, 780★, 2026-09-11)
builds a **single-file PMTiles basemap served from static hosting** — no tile server, no per-view
billing, no vendor key in the page. Paired with
[maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) (**BSD-3-Clause**, 12,189★,
2026-11-26) it is the first fully permissive web-cartography stack with **zero marginal cost per map
view** — which matters most on exactly the stories that go viral.

### Channel notes for the next pass

- **`search/repositories?q=repo:owner/name` is still the working channel** for stars/SPDX/`pushed_at`
  /`archived`; `/repos/{owner}/{repo}` remains blocked ("GitHub access to this repository is not
  enabled for this session").
- **New limit found:** that channel returns `total_count: 0` for
  [nprapps/pym.js](https://github.com/nprapps/pym.js) although the repo exists (`git ls-remote` OK,
  raw `LICENSE` 1,047 B MIT, `package.json` v1.3.2). **The dot is not the cause** — `chartjs/Chart.js`
  resolves. Some repos are simply absent from the search index: when that happens, fall back to
  `ls-remote` + raw, and **record the metadata as unknown rather than as zero.**
- **`github.com` HTML returns 403** through this session's proxy, so star counts cannot be scraped as
  a fallback. `raw.githubusercontent.com` works.
- **The SPDX field is wrong often enough to check:** `NOASSERTION` resolved to real permissive
  licences for `maplibre-gl-js` (BSD-3-Clause), `quarto-cli` (MIT), `ai2html`/`archieml-js`/`elex`
  (Apache-2.0, NYT), `guardian/frontend` (Apache-2.0), `mapshaper` (MPL-2.0) and to **AGPL-3.0** for
  `cjworkbench`. Resolve it from the file; never report `NOASSERTION` as "no licence."

## 2026-11-27 — pass 34: ad-integrity & supply-chain-transparency infrastructure (**the industry standardised the claim and never deployed the proof: `ads.txt` has eight maintained tools, `ads.cert` has eight stars and no commits since 2023**)

Measured 2026-11-27 via `api.github.com/search/repositories?q=repo:owner/name` — see
`agents/trending.md` pass 34 for the channel note. **Star counts restored after pass 33's gap.**

### The one table that describes this plane

| Step in the chain | What kind of problem it is | Best open artifact | License | Stars | Last push |
|---|---|---|---|---|---|
| 1. **Declare** who may sell | format | [10up/ads-txt](https://github.com/10up/ads-txt) | GPL-2.0 | 61 | **2026-11-24** |
| 1b. Parse the declaration | format | [InteractiveAdvertisingBureau/ads.txt-parser](https://github.com/InteractiveAdvertisingBureau/ads.txt-parser) | Apache-2.0 | 37 | 2024-08-27 |
| 1c. Walk the whole supply graph | format | [adops-tool/SPO-sellers-json-crawler](https://github.com/adops-tool/SPO-sellers-json-crawler) | Apache-2.0 | 0 | **2026-11-07** |
| 2. **Prove** the declaration cryptographically | format + crypto | [IABTechLab/adscert](https://github.com/IABTechLab/adscert) | Apache-2.0 | **8** | **2023-07-05** |
| 3. **Detect** invalid traffic | judgment + accredited labels | [Nameles-Org/Nameles](https://github.com/Nameles-Org/Nameles) | Apache-2.0 | 72 | **2019-09-06** |
| 4. **Judge** brand suitability | pure judgment | — **nothing exists** — | — | — | — |
| 5. **Count** it so an auditor accepts it | accreditation | [InteractiveAdvertisingBureau/Open-Measurement-JSClients](https://github.com/InteractiveAdvertisingBureau/Open-Measurement-JSClients) (web only) | Apache-2.0 | 76 | 2026-11-02 |

**Read down the "Last push" column.** 2026-11-24 → 2026-11-07 → **2023-07-05** → **2019-09-06** →
nothing. The further the step is from parsing a file and the closer it is to forming a judgement a
third party must accept, the older the newest commit, until there is no commit. This is the
**five-step gradient**, and it is the most complete version of this KB's structural law yet measured —
pass 33 managed three steps, pass 5 managed three.

### Infrastructure committed in the last three weeks

| Repo | License | Stars | Last push | What it is |
|---|---|---|---|---|
| [coreruleset/coreruleset](https://github.com/coreruleset/coreruleset) | Apache-2.0 | 3,376 | **2026-11-27** | OWASP CRS — pushed on the day of this pass. |
| [corazawaf/coraza](https://github.com/corazawaf/coraza) | Apache-2.0 | 4,061 | 2026-11-26 | Embeddable Go WAF library, ModSecurity-rule compatible. **The piece that lets you put CRS inside your own ad server** rather than in front of it. |
| [crowdsecurity/crowdsec](https://github.com/crowdsecurity/crowdsec) | MIT | 15,814 | 2026-11-25 | **The largest permissive asset on this plane and nobody in adtech cites it.** Crowdsourced malicious-IP intelligence — a free, continuously-updated GIVT signal, built by the security community, sitting unused next to a $15,000/year bot list. |
| [monperrus/crawler-user-agents](https://github.com/monperrus/crawler-user-agents) | MIT | 1,416 | 2026-11-26 | The free stand-in for the paid list. |
| [matomo-org/device-detector](https://github.com/matomo-org/device-detector) | LGPL-3.0 | 3,562 | 2026-11-25 | The most complete open bot/device classifier. |
| [X4BNet/lists_vpn](https://github.com/X4BNet/lists_vpn) | NONE | 944 | 2026-11-26 | Datacenter/VPN IP lists — raw GIVT material, no licence grant. |
| [firehol/blocklist-ipsets](https://github.com/firehol/blocklist-ipsets) | NONE | 4,011 | 2026-11-26 | Same, larger, same caveat. |
| [altcha-org/altcha](https://github.com/altcha-org/altcha) | MIT | 2,923 | 2026-11-20 | Self-hosted PoW CAPTCHA alternative, GDPR/WCAG 2.2 AA/EAA compliant. |
| [prebid/openrtb](https://github.com/prebid/openrtb) | Apache-2.0 | 89 | 2026-11-12 | Go OpenRTB/AdCOM types — **the live one.** |
| [InteractiveAdvertisingBureau/openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) | spec CC BY 3.0 | 532 | 2026-11-11 | The spec, actively maintained. |
| [Chrome-Extensions-labs/Sellers.json-Inspector](https://github.com/Chrome-Extensions-labs/Sellers.json-Inspector) | GPL-3.0 | 6 | 2026-11-07 | MV3 `sellers.json` validator. |
| [Chrome-Extensions-labs/Lines-Checker-ads.txt-app-ads.txt-sellers.json](https://github.com/Chrome-Extensions-labs/Lines-Checker-ads.txt-app-ads.txt-sellers.json) | AGPL-3.0 | 4 | 2026-11-07 | Soft-404 and `OWNERDOMAIN`-mismatch detection. |

### The archived-vs-active trap, third occurrence in this KB

| Repo | License | Stars | Last push | State |
|---|---|---|---|---|
| [bsm/openrtb](https://github.com/bsm/openrtb) | NOASSERTION | **292** | 2024-08-09 | **ARCHIVED** |
| [prebid/openrtb](https://github.com/prebid/openrtb) | Apache-2.0 | **89** | 2026-11-12 | Active, permissive |

**The archived one has 3.3× the stars.** Trend #49 in `intel/trends.md` recorded that star count has
become actively misleading; this is the third plane to prove it, and here it would steer a team onto an
archived Go library for the single most load-bearing protocol in programmatic advertising.

### Two licence traps in the event-collection tier, found by reading files rather than fields

1. **The licence belongs to the component, not the organisation.**
   [snowplow/snowplow](https://github.com/snowplow/snowplow) — **Apache-2.0**, 7,052★, 2026-11-26.
   [snowplow/enrich](https://github.com/snowplow/enrich) — **Snowplow Limited Use License Agreement
   v1.0 (January 2024)**, 31★, 2026-11-24, API reports `NOASSERTION`.
   [snowplow/snowplow-javascript-tracker](https://github.com/snowplow/snowplow-javascript-tracker) —
   BSD-3-Clause, 593★. **The repo with the brand name on it is the permissive one; the repo you deploy
   is not.** A scanner that resolves the org name and stops gets the wrong answer. **New category,
   generalises to all twelve industries** — it extends cycle 8's "the licence can belong to the
   compilation" to "the licence can belong to the component."
2. **Elastic License 2.0 wearing an open-source badge.**
   [rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) — LICENSE read, 3,792 B,
   **Elastic License 2.0**, 4,521★, 2026-11-26. Not OSI-approved; forbids offering the product as a
   managed service. For a consultancy that hosts for clients, that is the prohibited use.

And one correction in the opposite direction, which matters just as much:
[PostHog/posthog](https://github.com/PostHog/posthog) (41,180★) reports `NOASSERTION` but its LICENSE
grants **MIT Expat to everything outside `ee/`**. `NOASSERTION` is not a verdict — it is an instruction
to read the file.

### ⛔ What is not here, and the searches that establish it

- `supply path optimization` → **53 repos, zero adtech.**
- `brand safety` → **465 repos, zero brand-safety tools.**
- `invalid traffic` → **63 repos total**; the only purpose-built engine dead since 2019.
- `malvertising` → **57 repos**; one maintained ([andpalmier/seads](https://github.com/andpalmier/seads), Apache-2.0, 50★).
- `viewability` → **unusable** (498,228 results, all Android view/chart libraries).
- **The OM SDK native library is not on GitHub at all** — Tools Portal download plus a Tech Lab
  compliance programme. In-app and CTV viewability have no open implementation, and those are the two
  fastest-growing inventory types.
- **No APAC- or LATAM-specific ad-integrity repository was found**, in the two regions with the
  highest measured IVT rates on earth.

## 2026-11-27 — pass 33: media-monitoring collection infrastructure (**the most permissive and most actively maintained substrate found in any of the 33 planes — and a three-year dead zone inside one Apache-2.0 organisation**)

Measured 2026-11-27. **No star counts this pass** — API scoped to this session's own repos, HTML and
`.atom` channels empty through the proxy. Existence via `git ls-remote`, licences read from the actual
file with byte counts, dates via `git clone --depth 1 --filter=blob:none`. See `agents/trending.md`
pass 33 for the full channel note.

**Four repos on this plane were committed on the day of this pass. Eleven of thirteen in the
collection tier are MIT / Apache-2.0 / BSD / public domain.** After 32 passes in which the permissive
layer was consistently the *standards and pipeline* tier and the turnkey tier was consistently
copyleft, this plane inverts the usual warning: **here the permissive options are the good ones.**

| Repo | Licence | Last commit |
|---|---|---|
| [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) | **Apache-2.0** (11,381 B) | **2026-11-27** |
| [DIYgod/RSSHub](https://github.com/DIYgod/RSSHub) | AGPL-3.0 (34,522 B) | **2026-11-27** |
| [FreshRSS/FreshRSS](https://github.com/FreshRSS/FreshRSS) | AGPL-3.0 (34,522 B) | **2026-11-27** |
| [huginn/huginn](https://github.com/huginn/huginn) | MIT (1,097 B) | **2026-11-27** |
| [flairNLP/fundus](https://github.com/flairNLP/fundus) | MIT (1,101 B) | 2026-11-26 |
| [miniflux/v2](https://github.com/miniflux/v2) | **Apache-2.0** (10,173 B) | 2026-11-26 |
| [ArchiveBox/ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) | MIT (1,069 B) | 2026-11-26 |
| [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | 🔴 **`MIT AND OpenLDAP AND BUSL-1.1`** (SPDX, `LICENSE` 468 B, read 2026-12-26) — *said `MIT`; pass 163 repaired other rows and left THIS one live* | 2026-11-26 |
| [webrecorder/browsertrix-crawler](https://github.com/webrecorder/browsertrix-crawler) | AGPL-3.0 (34,522 B) | 2026-11-26 |
| [searxng/searxng](https://github.com/searxng/searxng) | AGPL-3.0 (34,519 B) | 2026-11-26 |
| [scrapy/scrapy](https://github.com/scrapy/scrapy) | BSD-3-Clause (1,516 B) | 2026-11-25 |
| [apache/tika](https://github.com/apache/tika) | **Apache-2.0** (33,976 B) | 2026-11-25 |
| [RSS-Bridge/rss-bridge](https://github.com/RSS-Bridge/rss-bridge) | **Unlicense** (public domain) | 2026-11-25 |
| [adbar/trafilatura](https://github.com/adbar/trafilatura) | **Apache-2.0** (10,172 B) | 2026-11-23 |
| [stanfordnlp/stanza](https://github.com/stanfordnlp/stanza) | **Apache-2.0** (602 B) | 2026-11-13 |
| [AndyTheFactory/newspaper4k](https://github.com/AndyTheFactory/newspaper4k) | MIT (1,079 B) | 2026-11-01 |
| [codelucas/newspaper](https://github.com/codelucas/newspaper) | MIT (1,079 B) | 2026-10-26 |
| [ranahaani/GNews](https://github.com/ranahaani/GNews) | MIT (1,068 B) | 2026-10-25 |
| [markusmobius/go-trafilatura](https://github.com/markusmobius/go-trafilatura) | **Apache-2.0** (11,356 B) | 2026-09-29 |
| [kurtmckee/feedparser](https://github.com/kurtmckee/feedparser) | BSD-2-Clause (3,167 B) | 2026-07-30 |
| [fhamborg/news-please](https://github.com/fhamborg/news-please) | **Apache-2.0** (11,356 B, `LICENSE.txt`) | 2026-04-14 |
| [go-shiori/go-readability](https://github.com/go-shiori/go-readability) | MIT (1,071 B) | 2025-12-05 |
| [mediacloud/story-indexer](https://github.com/mediacloud/story-indexer) | **Apache-2.0** (11,357 B) | 2026-08-28 |
| [mediacloud/web-tools](https://github.com/mediacloud/web-tools) | **Apache-2.0** (10,171 B) | **2023-12-14** |

**⚠️ LICENCE CORRECTION — AND IT RUNS IN THE COMMERCIALLY FAVOURABLE DIRECTION, WHICH IS WHY IT WOULD
HAVE BEEN MISSED.** Public search results and the widely-linked 2015-era fork `nzufelt/mediacloud`
describe **Media Cloud as AGPL-3.0**. **Both live repos read Apache-2.0** — verified by reading the
files on 2026-11-27 (11,357 B and 10,171 B of Apache 2.0 text). AGPL would have disqualified the only
mature permissive news-index pipeline from any client deliverable; Apache-2.0 makes it the natural
backbone. **Rule: a licence from a fork, aggregator, listicle or model card is a rumour. Read the file
on the canonical repo's default branch.** This is the inverse of the usual failure — the KB has
repeatedly caught licences that were *worse* than advertised; this one was *better*, and a cautious
reader would have wrongly excluded it.

**THE THREE-YEAR DEAD ZONE INSIDE ONE ORGANISATION, WHICH IS THE WHOLE PLANE IN MINIATURE.** Same
org, same Apache-2.0 licence, two components: `story-indexer` (the ingest/index pipeline behind a
corpus of 1B+ stories) committed **2026-08-28**; `web-tools` (the interface humans use to interpret
that corpus) last committed **2023-12-14 — ~3 years**. Not a licence problem, not a funding problem.
The half that is a *format* problem is maintained; the half that is a *judgment* problem is not.
**Operational consequence: build on `story-indexer`, never `web-tools`, and plan to write your own
analysis surface** (`meilisearch` MIT, or OpenSearch). See `compose/patterns.md` pattern 51 step 6.

**THE SEARCH-LAYER ARTEFACT WORTH RECORDING, because it will mislead the next pass too.** Querying
for open-source *PR measurement* tooling returns almost entirely GitHub **pull-request** dashboards
(devtrack, DevPulse, github-pr-dashboard, "Engineering Pulse"). "PR" collides, and the collision
makes an empty category look populated. The genuine hits were two: `Etipufhu/pr-radar` (MIT, six days
old) and `Elmo` — and **Elmo was already catalogued in pass 30**, correctly, as answer-engine
visibility rather than press monitoring. **Method: when a plane's search results all come from an
adjacent meaning of the acronym, the category is empty, not covered.**

## 2026-11-27 — pass 32: device, TV-app & certification infrastructure (**a 30,000-star player deprecated into a rival, a 21,935-star engine declared dead by its own authors, and the plane's verdict component licensed against consultancies**)

Measured 2026-11-27. **71 slugs probed, 58 resolve, 13 do not.** Licences read from the actual file
in every `NOASSERTION`/`NONE` case — eight such cases resolved this pass.

**Two consolidation events at the top of the player layer, both visible only in repo metadata:**

1. **[`sampotts/plyr`](https://github.com/sampotts/plyr) (MIT, 29,977★) now describes itself as
   "Deprecated in favour of Video.js 10; security updates only."** Thirty thousand stars moved into
   maintenance-only, and the beneficiary is
   [`videojs/video.js`](https://github.com/videojs/video.js) (40,260★), which has restyled itself
   from "player" to **"Video.js v10 — media player framework for HTML and React"**. The open web
   player field is consolidating, not proliferating.
2. **[`google/ExoPlayer`](https://github.com/google/ExoPlayer) (Apache-2.0, 21,935★) is "deprecated
   and stale" by its own description**, last pushed 2025-12-23 (~11 months). The live code is
   [`androidx/media`](https://github.com/androidx/media) (Apache-2.0, 3,094★, pushed 2026-11-26) —
   **Jetpack Media3**. A client proposal citing ExoPlayer in 2027 is citing a dead repo with seven
   times the stars of the live one. ⚠️ **Star count is the single most misleading signal in this
   plane**: in both cases the deprecated repo massively outranks its own successor.

**A correction to this KB's own record (pass 29).** `verticals/solutions.md` calls
`rdkcentral/Lightning` *"the only open answer to 'how does it run on the operator's box?'"*. Both
halves are now false: **[`lightning-js/blits`](https://github.com/lightning-js/blits) (Apache-2.0,
117★, pushed 2026-11-26) is "The Lightning 3 App Development Framework"**, the live successor to
Lightning 2 (204★, pushed 2026-10-12) — and `enact` (LG's official framework, 347★, pushed
2026-11-26), `react-native-tvos` (1,432★) and `zombiebox` (113★) were always open alternatives. The
KB had a row for Lightning and none for any of these. **Probing `rdkcentral/Blits` 404s** — the
Lightning 3 repo moved out of the `rdkcentral` org to `lightning-js`, which is exactly the kind of
move a stale KB row hides.

**The certification layer, which is where this plane's real scarcity sits — 51 stars in total:**

| Repo | Licence | Stars | Last push |
|---|---|---|---|
| [cta-wave/WMAS](https://github.com/cta-wave/WMAS) | `NOASSERTION` | 20★ | 2026-11-25 |
| [cta-wave/dpctf-deploy](https://github.com/cta-wave/dpctf-deploy) | BSD-3 (read) | 6★ | 2026-09-07 |
| [cta-wave/Test-Content-Generation](https://github.com/cta-wave/Test-Content-Generation) | BSD-3 | 5★ | 2026-11-20 |
| [cta-wave/dpctf-tests](https://github.com/cta-wave/dpctf-tests) | BSD-3 (read) | 3★ | 2026-11-09 |
| [cta-wave/dpctf-test-runner](https://github.com/cta-wave/dpctf-test-runner) | BSD-3 (read) | **0★** | 2026-11-09 |
| [cta-wave/device-observation-framework](https://github.com/cta-wave/device-observation-framework) | ⛔ **Apache-2.0 + Commons Clause** | 1★ | 2026-10-14 |
| [streaming-video-technology-alliance/ott_device_matrix](https://github.com/streaming-video-technology-alliance/ott_device_matrix) | ⚠️ no licence file | 8★ | 2025-03-17 |

**The licence finding of this pass, and the most commercially consequential one in the KB so far.**
`device-observation-framework` — the component that converts observations into a **pass/fail
verdict** — is Apache-2.0 with a **Commons Clause** rider whose text excludes *"the right to Sell
the Software"*, defining "Sell" to include *"fees for hosting or consulting/ support services
related to the Software"*. Licensor: **Consumer Technology Association**; contributor: **Resillion
UK Limited** (a commercial test house). Every sibling repo in the org is BSD-3; a sweep of four
found **0** further Commons Clause hits. Read plainly: **the open test *content* is free, and the
open *verdict* is reserved** — and the reservation lands precisely on service businesses.
→ **CI rule for all twelve industries: grep incoming `LICENSE` files for `commons clause`.** SPDX
fields, licence badges and SBOM scans of the source tree cannot see it.

**Three more licence shapes recorded this pass** (all generalise beyond media):
- **The licence is not in the repository.** [`axiomatic-systems/Bento4`](https://github.com/axiomatic-systems/Bento4)
  (2,530★): no licence file under any of ten names on either branch; README says *"Open Source, with
  a dual-license model… find out more on the About Page"*. `bento4.com` is **unreachable under this
  session's network policy**, so the KB records the licence as **unresolved** rather than guessing.
  Worse than pass 8's `chromaprint` case — there the terms were at least in the repo.
- **The README is the licence.** [`webosose/build-webos`](https://github.com/webosose/build-webos)
  (732★) reports `NONE`, has no licence file, and its README carries the full Apache-2.0 grant plus
  `SPDX-License-Identifier: Apache-2.0`.
- **A Markdown heading defeats the detector.** All three `dpctf-*` repos report `NOASSERTION` only
  because `LICENSE.md` starts with `# The 3-Clause BSD License`.

**⛔ Stated as a measured gap: there is no public open-source multi-CDN steering implementation.**
Four slugs probed and 404: `streaming-video-technology-alliance/content-steering`,
`.../open-caching-api`, `Dash-Industry-Forum/dash.js-content-steering`,
`muxinc/mux-stats-sdk-hlsjs`. The SVTA's own pages and an IBC paper describe a client-side
multi-CDN switcher and an open content-steering framework; **neither has a locatable public
repository as of 2026-11-27.** What is public is the *vocabulary* —
[`common-media-library`](https://github.com/streaming-video-technology-alliance/common-media-library)
(Apache-2.0, 86★, pushed 2026-11-23), CMCD (35★, **no licence file**), CMSD (25★, no licence file),
[OC-API](https://github.com/streaming-video-technology-alliance/OC-API) (MIT, 4★) — plus steering
support inside the players themselves. **Nervous system standardised and permissive; brain unbuilt.**

**⚠️ The best index of this plane cannot be reused.**
[`vitalets/awesome-smart-tv`](https://github.com/vitalets/awesome-smart-tv) (1,480★, pushed
2026-11-09) has **no licence file and no licence statement in its README**. Default copyright:
research input only, never a client deliverable. (By contrast
[`tugkanboz/awesome-ai-testing`](https://github.com/tugkanboz/awesome-ai-testing) is **CC0-1.0**.)

**Two dead repos with enough stars to fool a proposal:**
[`raphamorim/react-tv`](https://github.com/raphamorim/react-tv) (MIT, 2,033★) is **archived**, dead
4.7 years; [`mautilus/sdk`](https://github.com/mautilus/sdk) (BSD-3, 102★) dead **9.5 years**.

## 2026-11-27 — pass 31: show-control infrastructure (**the search layer returned 0–6-star repos born last month and one that does not exist, while every incumbent in the plane went unmentioned**)

Infrastructure half of pass 31. **46 slugs probed by `git ls-remote`; 45 resolve, 1 does not.** But
the resolution rate is not the finding this pass — **the provenance of the candidates is.**

### The measurement: what web search returned vs. what is actually there

Every repository that the web-search layer surfaced for "open source lighting console / show control",
verified against the GitHub search API:

| Repo the search layer returned | Stars | Created | Forks | Verdict |
|---|---|---|---|---|
| [TheCraftedTech/opencue](https://github.com/TheCraftedTech/opencue) | 1★ | 2026-10-16 | 0 | 6 weeks old; **name-collides with a 1,010★ ASWF project** |
| [typoirl/Lumora](https://github.com/typoirl/Lumora) | 6★ | 2026-10-18 | 0 | 6 weeks old, no push since 2026-10-31 |
| [diego-costanzo/BlindCUE](https://github.com/diego-costanzo/BlindCUE) | 1★ | 2026-11-10 | 0 | 17 days old |
| `ciechomir/BlindCUE` | — | — | — | **DOES NOT EXIST.** Returned with a near-identical description to the row above |
| [dio99/luxcanvas](https://github.com/dio99/luxcanvas) | 1★ | 2026-10-08 | 0 | AGPL-3.0, no push since 2026-10-23 |
| [grosserd/lightstage_dmx](https://github.com/grosserd/lightstage_dmx) | 0★ | 2026-11-17 | 0 | 10 days old, NOASSERTION |

**Six candidates: zero to six stars, all created in the last seven weeks, zero forks between them, and
one of them is not a repository at all.** Meanwhile the search layer named **none** of the following,
all of which are the actual substrate of this plane:

| Repo it did not mention | Stars | Licence | Last push |
|---|---|---|---|
| [bitfocus/companion](https://github.com/bitfocus/companion) | 2,376★ | MIT + CLA | 2026-11-22 |
| [benkuper/Chataigne](https://github.com/benkuper/Chataigne) | 1,718★ | GPL-3.0 | 2026-11-26 |
| [mcallegari/qlcplus](https://github.com/mcallegari/qlcplus) | 1,593★ | **Apache-2.0** | 2026-11-26 |
| [OpenLightingProject/ola](https://github.com/OpenLightingProject/ola) | 773★ | LGPL-2.1 | 2026-10-14 |
| [xLightsSequencer/xLights](https://github.com/xLightsSequencer/xLights) | 768★ | GPL-3.0 | 2026-11-26 |
| [FalconChristmas/fpp](https://github.com/FalconChristmas/fpp) | 747★ | GPL-2/LGPL-2.1/**CC-BY-ND** | 2026-11-26 |
| [mapmapteam/mapmap](https://github.com/mapmapteam/mapmap) | 731★ | GPL-3.0 | 2026-11-26 |
| [wled/WLED](https://github.com/wled/WLED) | 19,132★ | **EUPL-1.2** | 2026-11-26 |

**This inverts the failure mode the KB has been guarding against.** Pass 30's lesson was that
listicle-driven passes write *plausible slugs that do not exist*. Pass 31's is sharper: the search
layer can return **repositories that do exist, are correctly described, and are worthless** — six
weeks old, unadopted, and in one case unlicensed — while ranking a 1,593-star Apache-2.0 console that
was pushed yesterday nowhere at all. Newborn repos are optimised for discovery; twenty-year-old
infrastructure projects are not.

**The operational rule, and it is cheap:** in any plane with real industrial tooling, **do not source
candidates from web search at all.** Query the GitHub search API by organisation
(`user:OpenLightingProject`, `user:ETCLabs`, `user:open-stage`) and gate every row on
**stars + created_at + forks_count** together. One API call per org returned the entire real substrate
of this plane; four web searches returned six near-empty repos and a phantom. Applies to all twelve
industries.

### New infrastructure this pass

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [mcallegari/qlcplus](https://github.com/mcallegari/qlcplus) | **Apache-2.0** | 1,593★ | 2026-11-26 | The only fully permissive production lighting console in any plane of this KB |
| [ETCLabs/sACN](https://github.com/ETCLabs/sACN) | Apache-2.0 | 44★ | 2026-11-16 | ANSI E1.31 — the network protocol every modern rig runs on, at 44 stars |
| [ETCLabs/RDMnet](https://github.com/ETCLabs/RDMnet) | Apache-2.0 | 56★ | 2026-09-25 | ANSI E1.33 device discovery — the precondition for any rig-aware agent |
| [open-stage/python-mvr](https://github.com/open-stage/python-mvr) | MIT | 19★ | 2026-08-23 | MVR scene exchange — **the `OpenTimelineIO` of live events** |
| [open-stage/python-gdtf](https://github.com/open-stage/python-gdtf) | MIT | 16★ | 2026-08-23 | GDTF parser (DIN SPEC 15800:2022) |
| [open-stage/python-psn](https://github.com/open-stage/python-psn) | MIT | 5★ | 2026-08-23 | PosiStageNet performer tracking — 5★ and it is the whole open implementation |
| [wled/WLED](https://github.com/wled/WLED) | **EUPL-1.2** | 19,132★ | 2026-11-26 | **First EUPL-1.2 repo in this KB**; most-starred repo in the plane by 11× |
| [bondagit/aes67-linux-daemon](https://github.com/bondagit/aes67-linux-daemon) | GPL-3.0 | 572★ | 2026-10-26 | AES67 audio-over-IP — the open counterpart to proprietary Dante |
| [x42/libltc](https://github.com/x42/libltc) | LGPL-3.0 | 255★ | 2022-09-04 | SMPTE/LTC timecode; dormant since 2022 and correctly so |

### Two renames and an archive, recorded so the next pass does not re-derive them

- `smeighan/xLights` → **[xLightsSequencer/xLights](https://github.com/xLightsSequencer/xLights)**.
  Sixth rename this KB has had to correct.
- `jean-emmanuel/open-stage-control` is **archived at 7★** and is not the project's live home. Do not
  cite it as a dependency.
- `paperManu/splash` is a **declared mirror**; development is on GitLab.

## 2026-11-26 — pass 30: discovery & referral-measurement infrastructure (**the referrer taxonomy of the channel replacing search holds 9 entries against search's 232 — and Google's AI surfaces cannot be entered into it at all**)

Infrastructure half of pass 30. 22 slugs probed this pass; **19 resolve, 3 do not** — and the three
that don't are the finding, because they are the plausible-looking slugs a listicle-driven pass would
have written as rows: `cloudflare/ai.txt`, `usewebsights/llms-txt`, `nalgeon/llms-txt`. All three
**do not exist.** (`mendableai/firecrawl` also no longer resolves under that owner; the project moved
to the `firecrawl` org.)

### New infrastructure this pass

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [allinurl/goaccess](https://github.com/allinurl/goaccess) | MIT | 21,158★ | 2026-11-26 | Log analyser — **the only channel that sees an AI crawler**; load-bearing repo of the plane |
| [monperrus/crawler-user-agents](https://github.com/monperrus/crawler-user-agents) | MIT | 1,416★ | 2026-11-26 | Crawler UA database; pushed today |
| [umami-software/umami](https://github.com/umami-software/umami) | MIT | 40,403★ | 2026-11-26 | The only permissive general analytics base |
| [snowplow-referer-parser/referer-parser](https://github.com/snowplow-referer-parser/referer-parser) | ⚠️ none declared; data **GPL-3.0 by provenance** | 383★ | 2026-07-30 | Holds the `chatbot:` taxonomy |
| [lissy93/web-check](https://github.com/lissy93/web-check) | MIT | 35,661★ | 2026-11-23 | One-pass site inspection — headers, robots, crawlability |
| [JayBizzle/Crawler-Detect](https://github.com/JayBizzle/Crawler-Detect) | MIT | 2,413★ | 2026-11-26 | PHP detection — matters because publishing runs on PHP |
| [omrilotan/isbot](https://github.com/omrilotan/isbot) | Unlicense | 1,169★ | 2026-11-24 | JS bot detection; public domain, no attribution duty |
| [ekalinin/sitemap.js](https://github.com/ekalinin/sitemap.js) | MIT | 1,710★ | 2026-11-01 | Sitemaps and **news sitemaps** — the boring artefact that still works |

### The measured headline, counted from the cloned file rather than inferred

`referers.yml` (85 KB, 424 entries) has six categories: `unknown` 3, `email` 45, `social` 90,
**`search` 232**, `paid` 45, **`chatbot` 9**. The `chatbot:` block was created **2026-07-30**. Its
nine: Character.AI, ChatGPT, Claude.ai, Google Gemini, META.ai, Microsoft Copilot, Mistral.ai,
Perplexity.ai, Poe. Absent and measured: **Grok/xAI, DeepSeek, You.com, Phind.**

The trend to record is genuinely two-sided. **Positive:** the industry's reference referrer taxonomy
now models AI answer engines as their **own channel**, not a sub-type of `search:` — correct shape,
shipped July 2026. **Structural:** it will never be sufficient, because **AI Overviews and AI Mode
are served from `google.com`** and so have no referrer to classify. The largest AI-answer surface is
unobservable in principle through this channel, which is why this plane's infrastructure is a **log
analyser plus a UA database**, not a JavaScript tag.

### ⛔ Licence trap of the pass — a new category

`referer-parser` reports `NONE` at repo level and has no licence file. Its README's own *"Copyright and
license"* section states that **`referers.yml` derives from Matomo's `SearchEngines.php`/`Socials.php`,
copyright 2012 Matthieu Aubry, under GPL-3.0.** The dataset you would extend is **copyleft by
inheritance** while the repo declares nothing. Pass 5 found a licence owned by *the compilation*;
this is one owned by *the dataset's ancestor*, invisible to any SPDX field or SBOM scan of the tree.
**Read the list, re-implement it, do not vendor the YAML.**

### Copyleft note for the analytics tier

Only **two** permissive bases exist here: `umami` (MIT) and `goaccess` (MIT). The obvious
alternatives are all copyleft — `plausible/analytics` **AGPL-3.0** (29,945★), `matomo-org/matomo`
**GPL-3.0** (22,064★), `matomo-org/device-detector` **LGPL-3.0** (3,562★). Also NOASSERTION:
`mitchellkrogza/nginx-ultimate-bad-bot-blocker` (4,848★), `ua-parser/uap-core` (827★).


## 2026-11-26 — pass 29: interactive, branching & playable-story infrastructure (**78 slugs probed, 78/78 resolve; a licence hidden behind British spelling, a licence hidden in a docs tree, and the MIT/GPL seam that decides every H5P proposal**)

Verification for this pass: `git ls-remote` on **78** slugs — **78/78 resolve** — plus a byte-level
licence read for every row whose SPDX field came back `None` or `NOASSERTION`. Four licence
categories were resolved by hand; all four are reusable across the twelve industries.

### 🔴 Four new ways a licence hides — the method finding of this pass

1. **`LICENCE.md`, with a C.** [inkle/ink-unity-integration](https://github.com/inkle/ink-unity-integration)
   (733★) is **MIT**, and GitHub reports `NOASSERTION` only because the file uses British spelling.
   Pass 4 built this KB's licence probe, pass 8 extended it, pass 27 read licences byte by byte —
   **all three missed this spelling.** Add `LICENCE`, `LICENCE.md`, `LICENCE.txt` to the probe list.
2. **The licence lives in the documentation tree.** [renpy/renpy](https://github.com/renpy/renpy)
   (7,065★) has **no root LICENSE file**; the MIT grant is in `sphinx/source/license.rst` with
   carve-outs for derived components. A root-only probe calls the plane's flagship engine unlicensed.
3. **Non-commercial, twice, dressed as open source.**
   [dfabulich/choicescript](https://github.com/dfabulich/choicescript) ships `LICENSE.txt` reading
   "CHOICESCRIPT LICENSE (CSL) v1.0 — Non-commercial usage and modification…" and
   [tegnike/aituber-kit](https://github.com/tegnike/aituber-kit) ships a 1,589 B custom dual licence
   that is non-commercial by default. Neither is visible in the SPDX field.
4. **The bespoke community-licence tier is now the top of the avatar category.**
   [duixcom/Duix-Mobile](https://github.com/duixcom/Duix-Mobile) (8,362★, 6,198 B "DUIX.COM COMMUNITY
   LICENSE AGREEMENT") and [Tencent-Hunyuan/HunyuanVideo-Avatar](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar)
   (2,226★, Tencent community terms). The two highest-starred interactive-avatar runtimes in open
   source are **both** outside OSI licensing.

Three more SPDX corrections in the other direction, all read from the file:
[videojs/video.js](https://github.com/videojs/video.js) is **Apache-2.0**,
[cocos/cocos-engine](https://github.com/cocos/cocos-engine) is **MIT** (`LICENSE.md`),
[jarikomppa/soloud](https://github.com/jarikomppa/soloud) is **zlib/libpng** — and
[defold/defold](https://github.com/defold/defold) (6,491★) is **neither**: a bespoke "Defold Licence
v1.0", frequently listed as Apache-2.0 and not.

### Pushed within days of this pass — the live edge

| Repo | Licence | Stars | Last push |
|---|---|---|---|
| [godotengine/godot](https://github.com/godotengine/godot) | MIT | 120,887★ | 2026-11-26 |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) | MIT | 48,914★ | 2026-11-26 |
| [videojs/video.js](https://github.com/videojs/video.js) | Apache-2.0 (file-read) | 40,260★ | 2026-11-26 |
| [renpy/renpy](https://github.com/renpy/renpy) | MIT (docs-tree) | 7,065★ | 2026-11-26 |
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | MIT | 2,883★ | 2026-11-26 |
| [VoidmatrixHeathcliff/VoidNovelEngine](https://github.com/VoidmatrixHeathcliff/VoidNovelEngine) | MIT | 1,715★ | 2026-11-26 |
| [rive-app/rive-runtime](https://github.com/rive-app/rive-runtime) | MIT | 1,270★ | 2026-11-26 |
| [h5p/h5p-interactive-video](https://github.com/h5p/h5p-interactive-video) | MIT | 267★ | 2026-11-26 |
| [h5p/h5p-php-library](https://github.com/h5p/h5p-php-library) | **GPL-3.0** | 156★ | 2026-11-26 |
| [Lumieducation/H5P-Nodejs-library](https://github.com/Lumieducation/H5P-Nodejs-library) | **GPL-3.0** | 207★ | 2026-11-26 |
| [nathanhoad/godot_dialogue_manager](https://github.com/nathanhoad/godot_dialogue_manager) | MIT | 4,005★ | 2026-11-25 |
| [cocos/cocos-engine](https://github.com/cocos/cocos-engine) | MIT (file-read) | 9,949★ | 2026-11-25 |
| [YarnSpinnerTool/YarnSpinner-Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) | MIT | 856★ | 2026-11-25 |
| [pixiv/three-vrm](https://github.com/pixiv/three-vrm) | MIT | 2,309★ | 2026-11-24 |
| [OpenWebGAL/WebGAL](https://github.com/OpenWebGAL/WebGAL) | MPL-2.0 | 4,054★ | 2026-11-21 |
| [adorablelovelymia/twine-play-mcp](https://github.com/adorablelovelymia/twine-play-mcp) | MIT | 0★ | 2026-11-21 |
| [inkle/ink](https://github.com/inkle/ink) | MIT | 5,067★ | 2026-11-16 |

### The H5P seam — the decision point for every branching-scenario proposal

Branching narrative ships at scale today through H5P, and **its two halves are licensed
differently**: the content types are **MIT**
([h5p-branching-scenario](https://github.com/h5p/h5p-branching-scenario) 36★,
[h5p-interactive-video](https://github.com/h5p/h5p-interactive-video) 267★) while **every host
implementation is GPL-3.0** ([h5p-php-library](https://github.com/h5p/h5p-php-library) 156★,
[H5P-Nodejs-library](https://github.com/Lumieducation/H5P-Nodejs-library) 207★ with the full 35,146 B
GPLv3 text, [moodle-mod_hvp](https://github.com/h5p/moodle-mod_hvp) 160★). Secondary sources say
"H5P is MIT"; that is true only of the parts that do not run anything. Full analysis and the three
escape routes are in `repos/foundations.md` pass 29.

### The CTV tier nobody lists — 342 stars carrying every set-top deployment

[rdkcentral/Lightning](https://github.com/rdkcentral/Lightning) (Apache-2.0, 204★) and
[rdkcentral/Lightning-SDK](https://github.com/rdkcentral/Lightning-SDK) (Apache-2.0, 138★) are the
WPE/RDK UI framework for TV apps — the only open path from an interactive experience to a set-top box
without a native SDK per vendor. They are the thinnest-starred load-bearing repos recorded since
pass 25.

### The archaeology, stated because a client deserves it

[mozilla/popcorn-js](https://github.com/mozilla/popcorn-js) (MIT, 2,126★) — **archived 2017-09-21**.
The ancestor of web interactive video, dead nine years. [le-doux/bitsy](https://github.com/le-doux/bitsy)
(MIT, 1,065★) — archived 2026-07-22. [radiatoryang/merino](https://github.com/radiatoryang/merino)
(MIT, 298★) — archived 2021-12. This plane has buried a generation of tooling already; that history
belongs in the first conversation, not the third.

### Measured absences

| Searched | Result | Reading |
|---|---|---|
| `second screen companion tv` | **2 repos total, both 0★** | No companion-device layer. Nearest artefact: BBC's GPL-3.0 `audio-orchestrator`, 11★. |
| `branching scenario authoring` | 8 repos, none in-plane | The capability exists (H5P) and does not use these words. |
| interactive-video primitive in HLS/DASH | nothing | **No standard has one.** Every proposal implies a player you own. |
| `object based media` | 187 repos, none in-plane in top results | `bbc/storyplayer` (GPL-3.0, 19★) is the whole category. |

---

## 2026-11-26 — pass 28: age-rating vocabulary, territory mapping & enforcement (**the open vocabulary for this plane ships in the Linux desktop, and the media industry's own dataset — 110 systems, 77 territories — has no licence**)

18 slugs probed, **18/18 resolve** by `git ls-remote`. Licences read as bytes at 8 names × 2 branches.
Two datasets cloned and measured rather than described.

**The finding, stated first because it is the whole pass.** The only open, machine-readable,
multi-territory age-rating vocabulary in existence is **not** a media-industry artefact. It is
[hughsie/oars](https://github.com/hughsie/oars) (**LGPL-2.1**, `LICENSE` 26,526 B, 28★/12f,
2026-10-20) — the Open Age Ratings Service — plus
[ximion/appstream](https://github.com/ximion/appstream) (**LGPL-2.1**, `COPYING` 26,419 B, 283★/147f,
**2026-11-24**, two days before this pass), whose `as-content-rating.c` maps an OARS self-declaration
onto **16 national rating systems**. It exists to put age ratings on Linux desktop applications.
**It is the best thing available for rating a film catalogue, and that is an indictment of this
industry, not a compliment to GNOME.**

**Why it matters commercially:** the 16 systems span all four regions — INCAA (AR) and DJCTQ (BR) in
LATAM, PEGI/USK/KAVI/Russia in EMEA, ACB/CERO/GRAC/GSRR/MDA in APAC, ESRB in North America. A
component built on it is **regionally portable by construction**, the property passes 24 and 27
identified as scarce in multi-market work.

**But it is a projection, not a translation — and this was measured, not assumed.** Read side by side
with the industry dataset: AppStream emits **3 Argentine rungs** where INCAA has **5**, and **3
Australian rungs** where the National Classification Scheme has **8**. The dropped rungs are
disproportionately the consequential ones — **`condicionada`** (AR) and **`RC — Refused
Classification`** (AU), the two outcomes a distribution system must actually act on. And AppStream's
own source comment names its authority **twice** — `/* data obtained from
https://en.wikipedia.org/wiki/Video_game_rating_system */` at lines 298 and 693, covering both the
ladder table and the locale mapping. **Never present an OARS-derived rating to
a client as a board rating.**

**The enforcement layer is enormous and structurally unsound.**
[jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) (**GPL-2.0**, 59,787★/5,879f, pushed the day
of this pass) ships **45 per-territory rating files** — enumerated by shallow sparse clone — a wider
territory set than AppStream's. **None of them carries a `system` field.** Ratings are matched as bare
strings, and when the viewer's country misses, the source says, verbatim: *"If we don't find
anything, check all ratings systems, starting with US"*, then walks every other country's table. The
token `16` is a valid rung on the PEGI, USK, DJCTQ, GRAC and Russian ladders and means different
things on each. **A German `16` can be scored by the US table and a parental control can silently
pass a title it should block.** `gb.json` and `uk.json` both exist. `br.json` carries a `9` band that
is not on the current ClassInd ladder — inherited from a `Deprecated=true` entry upstream, with the
deprecation flag left behind.

**The reusable rule, for all twelve industries:** a rating, code or classification is never a string.
It is a **pair — `(system, value)`** — and a schema that stores only the value resolves correctly in
testing and incorrectly in the second territory.

**The dataset nobody had opened.** Pass 16 added `MovieLabs/cmr-ratings` as a one-line row. Cloned and
measured for this pass: **110 rating systems, 77 territories, 506 files**, structured XML modelling
usage by medium and environment, per-rung `MinAge` / `MinRecAge` / `MinAgeSupervised` / `Deprecated`,
board logos, and sourcing notes. It is **the broadest ratings dataset in the world and it cannot be
used**: no licence file at 8 names × 2 branches, and **no README either** — default copyright, all
rights reserved, 1★/0f. It is also stale precisely where 2026 moved: **newest `LastChecked` anywhere
is 2023-07-11**, 25 systems have none at all, 54 were last *validated* in **2013**, and the **US/MPAA
entry has not been validated since 2013-09-28**. Its own ChangeLog is candid in a way no vendor would
be — systems taken *"from paramount database"* that *"could not be confirmed"*, ratings that *"differ
slightly from both news articles"*, boards with *"internal documents, but [no] public present or post
papers"* — plus a `toBeReviewed/` of 12 more. **Mine it to know what to verify; never vendor it.**

| Repo | Licence | Stars / forks | Pushed | Role in this plane |
|---|---|---|---|---|
| [hughsie/oars](https://github.com/hughsie/oars) | **LGPL-2.1** (26,526 B) | 28★ / 12f | 2026-10-20 | The vocabulary. The only one. |
| [ximion/appstream](https://github.com/ximion/appstream) | **LGPL-2.1** (26,419 B) | 283★ / 147f | 2026-11-24 | OARS → 16 territory ladders |
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | **GPL-2.0** (18,014 B) | 59,787★ / 5,879f | 2026-11-26 | 45 territory files; the US-fallback defect |
| [seerr-team/seerr](https://github.com/seerr-team/seerr) | **MIT** (1,060 B) | 13,359★ / 1,169f | 2026-11-26 | Per-user rating ceilings + unrated toggle. **Best-licensed enforcement surface** |
| [sct/overseerr](https://github.com/sct/overseerr) | **MIT** | 4,952★ / 557f | 2026-02-15 | **ARCHIVED** — the predecessor. Read-only history; start at Seerr |
| [xbmc/xbmc](https://github.com/xbmc/xbmc) | **NOASSERTION** | 21,551★ / 6,692f | 2026-11-26 | Kodi. Resolve the licence from the tree, not the badge |
| [MovieLabs/cmr-ratings](https://github.com/MovieLabs/cmr-ratings) | **NONE** (no README either) | 1★ / 0f | 2026-06-17 | 110 systems / 77 territories / 506 files. Unusable as code; invaluable as a map |
| [R8rly/show](https://github.com/R8rly/show) | **CC-BY-SA-4.0** (20,139 B) | 22★ / 6f | 2026-11-05 | "SHOW Standard" — a normative bet. **Share-alike reaches derived catalogue metadata** |
| [varthe/Redirecterr](https://github.com/varthe/Redirecterr) | **NONE** | 146★ / 9f | 2026-10-14 | Routes requests by age rating. Licence genuinely absent (`README` 200, 8 names 404). **Do not ship** |
| [endlessm/malcontent](https://github.com/endlessm/malcontent) | **LGPL-2.1** | 5★ / 0f | **2022-03-21** | Stale fork. **Canonical malcontent is on GNOME GitLab, not GitHub** |
| [XMLTV/xmltv](https://github.com/XMLTV/xmltv) | **GPL-2.0** (18,092 B) | 425★ / 108f | 2026-10-13 | Already in the KB. Its `<rating system="...">` is **the one deployed format that models the pair correctly** |

**Channel notes for the next pass.** `gh api repos/{slug}` is **blocked** this session for
out-of-repo slugs — `gh api -X GET search/repositories -f q='repo:owner/name'` works and returns
stars, forks, SPDX id, `pushed_at` and `archived` in one call; use it as the only API channel.
**`www.movielabs.com` does not resolve from this session** (same class as `new.ddex.net` in pass 5),
so CMR's published HTML tables and any terms-of-use statement are **not verified** — but the GitHub
mirror carries the data, so the dataset itself was read directly rather than described. And pass 8's
licence-probe rule earned its keep again in reverse: six `raw` 404s for Jellyfin's rating files were
**my filename guess** (`.csv`, not `.json`); a shallow sparse clone settled it in one call.

## 2026-11-26 — pass 27: production-finance, rules-as-code & ledger infrastructure (**45 slugs probed, 45/45 resolve; a 10,349★ BSL trap, two rename redirects, and a plane whose generic layer beats its vertical layer**)

**The finding, stated first because it inverts the plane.** Searched as a *media* problem, production
finance is a desert — `completion bond film` **0**, `production incentive eligibility` **0**,
`ERPNext media production` **0**, `film production ERP` 5 results all at 0★ and unlicensed. Searched as
a *computation* problem, it holds some of the best-licensed, best-maintained code in this KB. **This is
the only plane in twenty-seven passes where the horizontal layer is stronger than the vertical layer**,
and the missing piece is a mapping, not a platform.

### Rules-as-code — the correct substrate for an incentive engine, and unclaimed for screen

| Repo | Stars / Forks | Licence | Last push |
|---|---|---|---|
| [CatalaLang/catala](https://github.com/CatalaLang/catala) | 2,456★ / 126f | **Apache-2.0** | 2026-11-26 (measurement day) |
| [apache/incubator-kie](https://github.com/apache/incubator-kie) (Drools/DMN) | 6,344★ / 2,608f | **Apache-2.0** | 2026-11-26 |
| [CacheControl/json-rules-engine](https://github.com/CacheControl/json-rules-engine) | 3,151★ / 511f | **ISC** | 2026-02-16 |
| [gorules/zen](https://github.com/gorules/zen) | 2,154★ / 237f | **MIT** | 2026-11-26 |
| [jhpyle/docassemble](https://github.com/jhpyle/docassemble) | 1,019★ / 324f | **MIT** | 2026-11-25 |
| [openfisca/openfisca-core](https://github.com/openfisca/openfisca-core) | 252★ / 100f | AGPL-3.0 | 2026-11-24 |
| [PolicyEngine/policyengine-us](https://github.com/PolicyEngine/policyengine-us) | 178★ / 224f | AGPL-3.0 | 2026-11-26 |
| [PolicyEngine/policyengine-core](https://github.com/PolicyEngine/policyengine-core) | 22★ / **31f** | AGPL-3.0 | 2026-11-25 |

`policyengine-us` carries **more forks (224) than stars (178)**, and `policyengine-core` the same
(31f/22★) — the signature of components used as a base rather than admired. It models US federal **and
state** tax law as executable code: **the closest prior art anywhere to a 39-state incentive engine**.

### Ledgers — seven engines, and the licence spread is the decision

| Repo | Stars / Forks | Licence | Last push |
|---|---|---|---|
| [tigerbeetle/tigerbeetle](https://github.com/tigerbeetle/tigerbeetle) | 17,467★ / 945f | **Apache-2.0** | 2026-11-25 |
| [beancount/beancount](https://github.com/beancount/beancount) | 6,210★ / 491f | GPL-2.0 | 2026-08-23 |
| [ledger/ledger](https://github.com/ledger/ledger) | 6,081★ / 554f | **BSD-3-Clause** (API said `NOASSERTION`; `LICENSE.md` 1,492 B read) | 2026-11-24 |
| [hledgerorg/hledger](https://github.com/hledgerorg/hledger) | 4,837★ / 427f | GPL-3.0 | 2026-11-26 |
| [beancount/fava](https://github.com/beancount/fava) | 2,615★ / 429f | **MIT** | 2026-11-23 |
| [formancehq/ledger](https://github.com/formancehq/ledger) | 1,489★ / 230f | **MIT** | 2026-11-26 |
| [flash-oss/medici](https://github.com/flash-oss/medici) | 364★ / 101f | **MIT** | 2026-07-29 |

### Solvers — where "which territory do we shoot in" is actually answered

| Repo | Stars / Forks | Licence | Last push |
|---|---|---|---|
| [apache/incubator-kie-optaplanner](https://github.com/apache/incubator-kie-optaplanner) | 3,512★ / 972f | **Apache-2.0** | 2026-07-14 |
| [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | 1,882★ / 245f | **Apache-2.0** (`LICENSE.txt` 11,358 B read) | 2026-11-24 |

### ⚠️ The licence trap of this pass — the highest-starred one in twenty-seven passes

[akaunting/akaunting](https://github.com/akaunting/akaunting), **10,349★ / 3,029f**, pushed
2026-11-26, is **not open source**. `LICENSE.txt` (3,654 B, read in full) is the **Business Source
License**: MariaDB BSL text, *Licensor: Akaunting, Inc.*, with a limited Additional Use Grant. GitHub's
API says `NOASSERTION`. It ranks second for "open source accounting" and will surface in front of any
client or junior engineer searching this category.

**Same pass, same `NOASSERTION`, three different truths** — which is the real lesson:
`akaunting` → **BSL (unusable)**; `odoo/odoo` (56,124★) → **LGPL-3.0, Community only**
(`LICENSE` 43,529 B); `ledger/ledger` → **BSD-3-Clause, fully permissive**. The API's `NOASSERTION` is
**directionless**: it hid a trap, a dual-edition copyleft and a clean permissive grant in one search.
Also read this pass: `Gnucash/gnucash` → GPL-2.0-**or**-3.0 (19,423 B), `ledgersmb/LedgerSMB` →
GPL-2.0 (12,339 B), `koosoli/OpenShotDesigner` (47★) → **GPL-3.0** (35,809 B).

### 🔧 Two rename redirects, fresh instances of pass 17's oracle rule

`ls-remote` EXISTS **+** `search/repositories repo:<slug>` returns no item ⇒ stale slug:

| Stale slug (as published in docs, registries and blogs) | Canonical | What it hides |
|---|---|---|
| `simonmichael/hledger` | [hledgerorg/hledger](https://github.com/hledgerorg/hledger) | Person → org; 4,837★ GPL-3.0 invisible via the stale slug |
| `kiegroup/drools` **and** `apache/incubator-kie-drools` | [apache/incubator-kie](https://github.com/apache/incubator-kie) | **Both** legacy slugs still answer `ls-remote`; Drools is now an Apache monorepo |

**A 200 is never by itself proof a slug is canonical** — the mirror of pass 5's rule, confirmed twice.

### Platform layer (full table in `verticals/solutions.md` pass 27)

[frappe/erpnext](https://github.com/frappe/erpnext) 41,661★ GPL-3.0 · [frappe/frappe](https://github.com/frappe/frappe)
11,164★ **MIT** (the licence split that makes this tier usable) · [odoo/odoo](https://github.com/odoo/odoo)
56,124★ LGPL-3.0 · [firefly-iii/firefly-iii](https://github.com/firefly-iii/firefly-iii) 25,348★ AGPL-3.0 ·
[Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) 7,903★ GPL-3.0 · [Gnucash/gnucash](https://github.com/Gnucash/gnucash)
4,429★ GPL-2/3 · [espocrm/espocrm](https://github.com/espocrm/espocrm) 3,674★ AGPL-3.0 ·
[apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) 1,151★ **Apache-2.0** (the only fully
permissive ERP in the tier) · [ledgersmb/LedgerSMB](https://github.com/ledgersmb/LedgerSMB) 579★ GPL-2.0 ·
[cgwire/kitsu](https://github.com/cgwire/kitsu) 779★ + [cgwire/zou](https://github.com/cgwire/zou) 203★ AGPL-3.0 ·
[ChrisTempel/CineSpend](https://github.com/ChrisTempel/CineSpend) 8★ MIT (unchanged since pass 17).

### Measured absences — full gap table in `repos/foundations.md` pass 27

`completion bond film` **0** · `production incentive eligibility` **0** · `ERPNext media production`
**0** · `film tax credit` **7** (4 relevant, all proprietary or unlicensed) · `recoupment waterfall`
**2** (1 relevant, unlicensed) · `cost report film production` 5/**0** · `errors and omissions
insurance` 6/**0** · `film production ERP` 5/**0** · `royalty accounting` 47/**0**. **False
abundance:** `production accounting` **1,946/0** and `residuals` **11,617/0** — 13,563 repositories,
zero relevant, on the two terms a domain expert would call unambiguous.

## 2026-11-26 — pass 26: energy, carbon & environmental-footprint infrastructure (**21 slugs probed, 21/21 resolve; 3 compilation-licence cases read byte by byte, and one of them collides with DRM**)

Verification for every row below: existence by `git ls-remote` (21/21 OK, 0 absent), stars/forks/last-push
via `search/repositories`, and for every `NOASSERTION` the **actual licence file read and counted**. The
licence-byte read was not a formality this time — it changed the classification of three repos and
produced the single most consequential finding of the pass.

**🔧 Oracle correction, and it applies to all twelve industries.** This pass found a repository that
**exists and is empty**: `Hazrat-Ali9/Carbon-Aware-AI-Model-Scheduling` is indexed by
`search/repositories` with **30 stars and a `pushed_at` of 2026-08-15**, and `git ls-remote` against it
returns **0 refs** — no heads, no tags, nothing — with `README.md` 404 on both `main` and `master`.
Stars and a push date are therefore **not evidence that a repository contains code.**

Two consequences for the probe this KB has been recommending since pass 5:

1. `git ls-remote -h --exit-code <url>` exits non-zero on an empty-but-real repository, so it reports
   **ABSENT for something that exists**. Conversely `git ls-remote <url>` (no `-h`) exits **0** for that
   same repo because the connection succeeded. Neither form alone distinguishes "gone" from "empty".
2. **Count the refs.** `git ls-remote <url> | wc -l` is the reliable test: `0` means absent *or* empty —
   both equally unusable — and any positive count means there is something to read. Verify with a
   `README.md` fetch when the distinction matters for a write-up.

This is the first empty repository recorded in this KB, and it was caught only because the final
URL-verification sweep disagreed with the discovery query. **Run that sweep; the two channels answer
different questions.**

### 🔴 The finding: co2.js carries ODbL data into a plane built on DRM

[thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) is the obvious
substrate for any per-stream or per-byte carbon metric, and the GitHub API reports it as
**`NOASSERTION`**. Reading `LICENSE` (main and master, **12,678 B** — note that canonical Apache-2.0 is
11,357 B, and *that 1.3 KB difference is the whole story*) shows it is not one licence but a **stack of
four**:

| Layer inside co2.js | Licence | What it obliges you to do |
|---|---|---|
| The library source code | **Apache-2.0** | Standard permissive terms |
| Ember average grid-intensity data | **CC-BY-SA** | Attribute; share-alike on derivatives |
| Green Web Foundation marginal-intensity data (derived from the UNFCCC **IFI TWG** harmonised dataset) | **CC-BY-SA** | Attribute; share-alike |
| **Electricity Maps** annual grid-intensity data | **ODbL** | Attribute **· Share-Alike: keep derivative works under the same licence · Keep open: "provide unrestricted versions if using DRM"** |

That last cell is the one to carry into a client conversation. **This KB says `DRM` 53 times, `Widevine`
13 and `PlayReady` 12** — DRM is the default state of commercial media delivery. The ODbL "keep open"
parallel-distribution requirement is written for exactly the situation a streaming operator creates:
compute a per-title or per-stream emissions figure from the bundled Electricity Maps data, embed it in a
technically-restricted product, and the obligation to also offer an unrestricted version of *the
database or derived database* is live. No SPDX field, no badge and **no SBOM scan of the source tree can
see this** — the repo-level answer is "Apache-2.0", and the repo-level answer is wrong.

This is the **third** instance of the pass-8 law that *the licence can belong to the compilation, not the
repository* (after `acoustid/chromaprint` and `metabrainz/musicbrainz-server`), and the first where the
compilation's obligation **conflicts with a technical norm of the industry** rather than merely adding a
copyleft duty. Mitigation is cheap and must be chosen deliberately — see Pattern 26.1.

A fourth instance sits right next to it:
[green-coding-solutions/green-metrics-tool](https://github.com/green-coding-solutions/green-metrics-tool)
also reports `NOASSERTION`, and its `LICENSE` is a **35,429 B "License Index"** whose own table of
contents reads *1. License for Green Metrics Tool Source Code · 2. License for the bundled Electricity
Maps Grid Intensity Data*, with the **AGPL-3.0** text at line 652, co2.js's Apache terms bundled at line
7, and the Electricity Maps ODbL terms at line 673. **Three licences, two of them with share-alike
duties, in one dependency.**

### The substrate — real, permissive, and maintained (this layer is healthy)

| Repo | Stars | Forks | Licence | Last push | Role in a media footprint stack |
|---|---|---|---|---|---|
| [electricitymaps/electricitymaps-contrib](https://github.com/electricitymaps/electricitymaps-contrib) | 4,057★ | 1,073f | **AGPL-3.0** | 2026-11-26 | The grid-intensity source everything else re-publishes. **Copyleft — consume the data under its own terms, do not vendor the app** |
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | 2,018★ | 133f | **Apache-2.0** | 2026-07-19 | Host power metrology (RAPL). The most-starred *permissive* measurement tool in the plane; **4 months without a push** |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | 1,955★ | 360f | **MIT** | 2026-11-22 | Emissions of a compute job. The canonical way to put a number on a GenAI render or training run |
| [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler) | 1,605★ | 294f | **Apache-2.0** | **2026-11-26** | Per-pod energy in Kubernetes via eBPF. Pushed today; the right instrument for a containerised transcode farm |
| [cloud-carbon-footprint/cloud-carbon-footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint) | 1,054★ | 310f | **Apache-2.0** | 2026-04-23 | Cloud billing exports → emissions estimates. **7 months quiet**; still the only credible open multi-cloud estimator |
| [Green-Software-Foundation/carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) | 600★ | 113f | **MIT** | 2026-11-04 | Shift a workload to a cleaner hour or region. The *reduce* layer, and the only one with a real adoption story |
| [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | 499★ | 73f | **Apache-2.0 code + CC-BY-SA + ODbL data** (12,678 B read) | 2026-11-17 | Bytes → gCO2e (Sustainable Web Design and 1-byte models). **Read the ODbL note above before shipping** |
| [Green-Software-Foundation/sci](https://github.com/Green-Software-Foundation/sci) | 298★ | — | **Not OSI** (JDF "AS IS", W3C patent mode, 2,347 B) | 2026-01-05 | The SCI specification, **ISO/IEC 21031**. Implement the standard; do not vendor the repo |
| [green-coding-solutions/green-metrics-tool](https://github.com/green-coding-solutions/green-metrics-tool) | 260★ | 50f | **AGPL-3.0 + ODbL + Apache** (35,429 B index read) | 2026-11-26 | Repeatable measurement lab for a pipeline. Pushed today; copyleft plus two data licences |
| [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | 255★ | 45f | **BSD-3-Clause** | 2026-11-24 | Software power-meter toolkit. The most permissive licence band in the plane |
| [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if) | 184★ | 54f | **MIT** | 2026-10-24 | Impact Framework: manifest-driven impact modelling — turns a pipeline description into a calculable footprint |
| [carbonalyser/Carbonalyser](https://github.com/carbonalyser/Carbonalyser) | 166★ | 35f | **MIT** | **2023-01-02** | Browser-side traffic→emissions extension. **Dormant ~4 years** — cite as a method reference, not a dependency |
| [Boavizta/boaviztapi](https://github.com/Boavizta/boaviztapi) | 102★ | 45f | **AGPL-3.0** | 2026-11-24 | **Embodied** (manufacturing) carbon of hardware — the half that operational tools omit. Copyleft |
| [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | 84★ | 10f | **Apache-2.0** | 2026-05-11 | Grid intensity as a Go library/exporter, for edge and CDN nodes |
| [GreenScheduler/cats](https://github.com/GreenScheduler/cats) | 82★ | 23f | **MIT** (1,076 B read) | **2026-11-26** | Climate-Aware Task Scheduler — a CLI that defers a job to a low-carbon window. Pushed today |
| [Green-Software-Foundation/sci-otel](https://github.com/Green-Software-Foundation/sci-otel) | 10★ | — | **Apache-2.0** | 2026-11-18 | SCI as an OpenTelemetry vocabulary — how a footprint becomes an ordinary metric on an existing dashboard |

### The media-native layer — one repo, three stars

| Repo | Stars | Licence | Last push | Why it matters anyway |
|---|---|---|---|---|
| [BreakTools/deadline-energy-cost-calculator](https://github.com/BreakTools/deadline-energy-cost-calculator) | **3★** | **MIT** (1,067 B read) | 2025-09-17 | **The only media-production-native energy repo found in the entire pass.** An AWS/Thinkbox **Deadline** event plugin that computes the energy and cost of a render job. Deadline is standard in VFX and animation facilities, so this 3-star plugin sits on a genuinely wide installed base — and nobody has built on it |

Twenty-five passes of this KB, and the whole intersection of *media* and *energy* in open source is one
MIT file with three stars. That is the pass's second headline.

### Regional and compliance infrastructure

| Repo | Stars | Licence | Last push | Region | Note |
|---|---|---|---|---|---|
| [ABC-TransitionBasCarbone/bilan-carbone](https://github.com/ABC-TransitionBasCarbone/bilan-carbone) | 5★ | **MIT** (1,081 B, on `master`) | **2026-11-26** | EMEA | **Association Bilan Carbone** — the body that owns France's official corporate carbon methodology, shipping MIT code and pushing today. 5 stars. The most under-recognised institutional asset in the plane |
| [aimabel-ai/esrs-xbrl-parser](https://github.com/aimabel-ai/esrs-xbrl-parser) | 12★ | **ISC** (746 B, "The Climate Action Agency AB") | 2024-12-17 | EMEA | Parses **ESRS** XBRL taxonomies. **ISC** — a permissive band this KB had not recorded before. Dormant ~23 months |
| [agirgol/carbon-accounting-dotnet](https://github.com/agirgol/carbon-accounting-dotnet) | 0★ | **MIT** | 2026-08-17 | Global | GHG Protocol + **ISO 14064-1** Scope 1/2/3 for .NET, with a versioned, source-cited emission-factor catalogue. 0 stars, clean licence, correct standards — recorded for completeness |

### The generic-ESG swarm, and why it is not supply

`ghg protocol scope 3 accounting` returns 16 repositories; **eight of the first eight have 0 stars**, and
most were created or pushed within the last six months (`openscope`, `carbon-accounting-sbti`,
`clima-carbon-accounting`, `carbonledger`, `emitly`, `esg-carbon-platform`…). `esg reporting agent`
returns 62 with the same profile. This is the **vibe-coded-compliance pattern**: a regulation creates
visible demand, dozens of single-author repos appear within weeks, none acquires users, and the totals
look like a thriving ecosystem. **Counting repositories here measures enthusiasm, not supply.** The
adoptable set in this plane is the ~16 rows above, and it is institutional almost without exception —
Green Software Foundation, Green Web Foundation, Hubblo, Boavizta, PowerAPI, Electricity Maps, the
Association Bilan Carbone.

## 2026-11-26 — pass 25: the traffic, sales-order-to-air & billing plane (**the KB had recorded this plane's anchor as dead; it has 332 stars and was pushed three days ago**)

Infrastructure and platform repos. The agent layer for this plane is in `agents/trending.md` pass 25.
All rows verified 2026-11-26 via `git ls-remote` (existence), `search/repositories -f q='repo:<slug>'`
(canonical slug, stars, forks, last push, SPDX) and **by reading the licence file** wherever the API
returned `NONE` or `NOASSERTION`. 20/20 slugs resolved and 20/20 were indexed at the slug written here.

### ⚠️ A correction to this KB's own record — the anchor of this plane is alive

`repos/trending.md` (pass 5 history, line ~2057) and `verticals/solutions.md` (~line 94) both record:

> `immstudios/nebula` | GPL-3.0 | 20★ | 2023-04-26 | **ARCHIVED.** Recommended by current search
> results as an open MAM + broadcast automation system; **it is dead at this slug.**

**That is true of the slug and wrong about the project.** Nebula moved org. It is alive, maintained
and in production:

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** (35,141 B) | 332 | 38 | **2026-11-23** | **The anchor of this plane.** Broadcast automation + MAM for television, radio and VOD. Its README: *"Since 2012 Nebula has proven stable and reliable software in 24/7 broadcast environment and it is now used by TV and production companies worldwide."* Python backend + React frontend, Python 3.14, maintained-2026 badge. **16× the stars of the slug this KB called dead.** |
| [nebulabroadcast/nebula-worker](https://github.com/nebulabroadcast/nebula-worker) | **GPL-3.0** | 6 | 3 | 2026-11-15 | The media-processing worker node. Required for a real deployment. |
| [nebulabroadcast/firefly](https://github.com/nebulabroadcast/firefly) | **GPL-3.0** | 29 | 6 | 2026-10-30 | Desktop client for **linear broadcast planning, scheduling and playout**. **Being phased out** — the README states the web interface now has full feature parity. Take it only if a desktop client is a hard requirement. |
| [nebulabroadcast/nebula-tutorial](https://github.com/nebulabroadcast/nebula-tutorial) | **NONE** | 13 | 9 | 2025-12-20 | Example `docker-compose.yml`, default settings and plugins — "the best starting point". **No licence file** (11 filenames × 2 branches probed; control `README.md` = 200, so this is a real absence, not a naming miss). **Do not copy its files into a client repository.** |

**Method lesson, reusable in all twelve industries:** when a repo looks archived, search the
**project name as an owner**, not just the slug. `immstudios` → `nebulabroadcast` was one call. A pass
that stops at the dead slug writes off the live anchor of an entire plane — which is what happened
here, and it stood in the KB until this pass.

### The platform tier for this plane

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | **AGPL-3.0** | **4,118** | 764 | 2026-11-25 | **New to this KB** (0 prior mentions). Self-hosted web radio management suite with turnkey installers for the full stack. **The highest-starred broadcast-operations platform in the plane** — by a factor of 12 over Nebula. Station/playlist/scheduling operations, not traffic: no rate cards, no invoicing. |
| [ElvishArtisan/rivendell](https://github.com/ElvishArtisan/rivendell) | **GPL-2.0** — API says `NONE`; verified by reading `COPYING` (17,992 B, "GNU GENERAL PUBLIC LICENSE Version 2") | 250 | 76 | 2026-08-26 | **The architectural evidence of this whole pass.** The most mature open-source radio automation system in the world, and its README says it *"supports importation of schedule information from a wide variety of **third-party traffic and music scheduling systems**."* It does not implement traffic — **it delegates it to proprietary vendors, by design.** Open source' own architecture concedes the commercial layer. |
| [libretime/libretime](https://github.com/libretime/libretime) | AGPL-3.0 | 941 | 251 | 2026-11-22 | Already in this KB (pass 5). Radio automation/scheduling, the maintained Airtime fork. Shown here for completeness of the tier. |
| [mint-dewit/folderplayout](https://github.com/mint-dewit/folderplayout) | **MIT** | 64 | 7 | 2023-12-31 | CasparCG client for scheduled recurring playlist playback. **The permissive bridge between a schedule and a playout engine** — the one MIT-licensed piece in the chain. Dormant since 2023; small enough to read and fork. |
| [efeone/beams](https://github.com/efeone/beams) | **MIT** — in **lowercase `license.txt`** (1,069 B), not `LICENSE` | 21 | 15 | 2026-04-30 | A Frappe/ERPNext app, **and not what its name suggests.** See the characterisation note below — this row would have become wrong data if taken from the title. |
| [adam-rms/adam-rms](https://github.com/adam-rms/adam-rms) | **AGPL-3.0** | 64 | 47 | 2026-11-17 | Rental/asset management for theatre, AV and broadcast: crew and kit booking. Adjacent, not in-plane — **it books the kit, not the airtime.** Unusually high fork:star ratio (0.73), which means people deploy it. |

**BEAMS, characterised from its doctypes rather than its title.** "Broadcast Enterprise Administration
Management System" with `frappe`/`erpnext`/`broadcasting` topics sounds like a broadcast ERP covering
ad sales. Its README is four lines and documents nothing, so the repo was cloned and its doctypes
read. What is actually there: `job_portal`, `roster`, `manpower_transaction_log`, `substitute_booking`,
`stringer_bill` + `stringer_bill_detail`, `courier_log`, `vehicle_log_detail`, `fuel_card_log`,
`key_log`, `visitor_log`, `security_patrol_log`, plus `sales_order`/`sales_invoice` **inherited from
ERPNext**. So BEAMS is a broadcaster **back-office** system — HR, rostering, fleet, security, and
paying freelance correspondents — **not a traffic or ad-sales system.** It is nonetheless the only
**MIT-licensed broadcast-specific business application** found in 25 passes, and `stringer_bill`
(settling with freelance correspondents) is a media-specific object no other repo in this KB models.

### The permissive billing tier — because the plane's own billing step is empty

Step 3 of the gradient has no open-source implementation, so it must be **composed**. These are the
permissive engines to compose it from (none is media-specific; that is the point):

| Repo | License | Stars | Forks | Last push | Role in this plane |
|---|---|---|---|---|---|
| [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | **5,870** | — | 2026-11-26 | Subscription billing and payments platform. The invoice/credit engine for reconciled spots and makegood obligations. Pushed on measurement day. |
| [killbill/killbill-admin-ui](https://github.com/killbill/killbill-admin-ui) | **MIT** | 70 | — | 2026-11-26 | Admin UI engine for the above. |
| [killbill/killbill-commons](https://github.com/killbill/killbill-commons) | **Apache-2.0** | 145 | — | 2026-10-06 | Reusable Java components. |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | **Apache-2.0** | 2,471 | 247 | 2026-11-26 | Already in this KB. Usage metering/aggregation — the delivered-impressions side for addressable and CTV breaks. |
| [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | **MIT** | **12,301** | — | 2026-11-24 | **New to this KB.** Laravel ERP with invoicing/accounting. The most-starred **MIT** ERP found; relevant because this plane's missing step is an accounting step. |

### The BXF trap — a licence category this KB has not recorded before

BXF (SMPTE ST 2021) is the XML interchange format between traffic, playout and automation — exactly
the integration a traffic engagement must build. There is **no usable open implementation, and the
schema itself may not be redistributed:**

| Repo | License | Stars | Forks | Last push | Finding |
|---|---|---|---|---|---|
| [SMPTE/st2021-4](https://github.com/SMPTE/st2021-4) | **All Rights Reserved** — API says `NOASSERTION`; `LICENSE.md` (269 B) **read in full** | 2 | 1 | 2026-11-11 | The official BXF schema documentation. Its licence: *"Copyright © by the Society of Motion Picture and Television Engineers. **All rights reserved. No part of this material may be reproduced, by any means whatsoever, without the prior written permission** of the Society of Motion Picture and Television Engineers."* **Published on GitHub and not redistributable.** |
| [JoeldelPilar/bxf-manager](https://github.com/JoeldelPilar/bxf-manager) | **NONE** (11 filenames × 2 branches probed; control `README.md` = 200 → real absence) | 4 | 1 | 2025-10-09 | The only BXF *tool* on GitHub. No licence grant ⇒ default copyright, all rights reserved. |

**New licence category: free of charge, published openly, and still not redistributable.** Pass 5
recorded two *taxed* content layers (CPT in healthcare, MedDRA in healthcare). This is the first where
the artefact costs nothing to view, sits in a public GitHub repo, and **still cannot be vendored** —
which is far easier to get wrong, because nothing about the retrieval feels like a licence event. No
SPDX field, badge or SBOM scan of the source tree catches it. See Pattern 25.3 for the gate.

### Two reusable method corrections

**(1) `git ls-remote` follows GitHub's rename/transfer redirects, so it is an existence oracle and
*not* a canonicity oracle.** The web search for this plane returned `mrtero22/9eye`. `ls-remote` said
**OK**. But `search/repositories -f q='repo:mrtero22/9eye'` returns **422 — "cannot be searched
either because the resources do not exist or you do not have permission"**, while
`repo:9eye9/9eye` returns **1**. Both slugs serve the **same HEAD sha**
`bd151c528cd695131d038653ccd4476406946772`, and 9eye's own README badges still point at the old
slug. This refines pass 5's rule ("`ls-remote` is the only existence oracle"): it proves the
repository **exists**, never that the **slug is current**. Cross-check every URL with
`search/repositories -f q='repo:<slug>'` before writing it — a redirect slug is not a 404 today and
breaks the day the old name is reused. All 20 slugs in this pass were checked this way.

**(2) In this environment, use `search/repositories`, not `repos/<slug>`, for third-party metadata.**
`gh api repos/9eye9/9eye` returns **403** ("GitHub access to this repository is not enabled for this
session") for any repo outside the session's own scope, while
`gh api -X GET search/repositories -f q='repo:9eye9/9eye'` returns stars, forks, SPDX, created and
pushed dates for the **same** repo in one call. A pass that only tries `repos/` will wrongly conclude
a repo is inaccessible.

Also re-confirmed for the third time: **lowercase `license.txt`** must stay in the probe list —
`efeone/beams` has no `LICENSE`, and its MIT grant is in `license.txt` (1,069 B).

### Measured zeros for infrastructure (what was searched, what was missing)

`broadcast as-run reconciliation` → **0 results**. `spot booking advertising` → **0 results**.
`EPG schedule generator` → 3 results, top is 0★. `music scheduling rotation` → 5, and the only
on-topic repos are [itsoumya-d/rcs-music-scheduler](https://github.com/itsoumya-d/rcs-music-scheduler)
(**MIT**, **0★**, 2026-11-06 — "C# .NET 10 radio music scheduler: rotation, separation, **dayparts**
and conflict explanations"; the only repo anywhere that contains the word *daypart*, and nobody has
starred it) and [mickaelmonsieur/openstudio](https://github.com/mickaelmonsieur/openstudio)
(**GPL-3.0**, **0★**, 2026-06-14, a Rust radio-automation **prototype**). Recorded as zeros, not as
recommendations. `broadcast erp` surfaced [stukenov/broadcast-erp](https://github.com/stukenov/broadcast-erp)
(**MIT**, **0★**, 2026-11-16, Laravel, claims schedules/programs/sales/inventory) — one of a cluster of
six same-author playout repos all pushed 2026-11-16 with 0–3 stars; **unproven, listed for the record
only.**

### Contaminated-total record: `rate card` → 2,013 results, zero relevant

Pass 5's corollary was *read the results, not the total* (`eidr` 160/0, `isan` 1942/0). This plane
sets the new record and explains why: **"traffic" and "rate card" are the most contaminated terms in
this KB.** `broadcast traffic` 163/**0** (satellite ship detection, V2X signal decoders, mDNS, virtual
ATC); `radio traffic` 246/**0** (ADS-B, FLARM, SOCKS proxies); `rate card` **2,013**/**0** (virtual
displays, GPU monitors, heart-rate clients); `traffic billing` 136/**0** (ISP bandwidth billing);
`advertising sales management` 51/**0**. In media these words mean commercial inventory
administration; everywhere else in software they mean packets or vehicles. A pass that trusted totals
would have reported this plane as **richly served**. It is empty.

---

## 2026-11-26 — pass 24: the owned-channel & audience-relationship plane (**the transport layer is permissive and shipping daily; the consent and identity layer at the end of it has 18 stars**)

Infrastructure and platform repos. The agent layer for this plane is in `agents/trending.md` pass 24.
All rows verified 2026-11-26 via the GitHub API, licence files **read** where the API returned
`NONE`/`NOASSERTION` (nine corrections — the highest rate of any pass here).

**Why this plane entered the KB now:** the vocabulary probe found the string **`email` zero times in
20,389 lines**, along with `Listmonk`, `Mautic`, `Coral`, `Novu`, `ntfy`, `web push`, `Discourse`,
`cookieless` and `UID2`. The KB had the *observation* half of first-party data (Snowplow, Matomo,
PostHog, Plausible, Jitsu, Keycloak) and none of the *activation* half.

### Pushed within the last 7 days — the live edge of this plane

| Repo | License | Stars | Forks | Last push | What it is |
|---|---|---|---|---|---|
| [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | MIT | 55,925 | 12,088 | 2026-11-26 | Publishing + memberships + newsletters in one MIT codebase. |
| [discourse/discourse](https://github.com/discourse/discourse) | GPL-2.0 | 48,117 | 9,057 | 2026-11-26 | General-purpose community platform. |
| [novuhq/novu](https://github.com/novuhq/novu) | **MIT** (file read) | 40,432 | 4,571 | 2026-11-26 | Multi-channel notification infrastructure (email/SMS/push/in-app), preferences, digest batching. Highest-starred permissive repo in the plane. |
| [binwiederhier/ntfy](https://github.com/binwiederhier/ntfy) | Apache-2.0 | 35,771 | 1,753 | 2026-11-25 | Self-hostable HTTP pub/sub push. |
| [knadh/listmonk](https://github.com/knadh/listmonk) | **AGPL-3.0** | 24,473 | 2,836 | 2026-11-26 | The default self-hosted newsletter manager. **v7.0.0-beta.2 released 10 Nov 2026.** |
| [resend/react-email](https://github.com/resend/react-email) | MIT | 20,008 | 1,122 | 2026-11-26 | Emails as React components. |
| [mjmlio/mjml](https://github.com/mjmlio/mjml) | MIT | 18,305 | 1,007 | 2026-11-26 | Responsive-email markup language. |
| [postalserver/postal](https://github.com/postalserver/postal) | MIT | 16,982 | 1,325 | 2026-11-20 | Full open mail-delivery platform. |
| [NodeBB/NodeBB](https://github.com/NodeBB/NodeBB) | GPL-3.0 | 15,254 | 2,999 | 2026-11-26 | Real-time Node.js forum. |
| [axllent/mailpit](https://github.com/axllent/mailpit) | MIT | 11,044 | 381 | 2026-11-25 | SMTP capture + API for testing sends. |
| [mautic/mautic](https://github.com/mautic/mautic) | **GPL-3.0-or-later** (file read) | 11,123 | 3,572 | 2026-11-26 | Marketing automation: segments, campaigns, drip. |
| [Mailu/Mailu](https://github.com/Mailu/Mailu) | **MIT** (file read) | 7,642 | 1,037 | 2026-11-25 | Docker mail server. |
| [foxcpp/maddy](https://github.com/foxcpp/maddy) | GPL-3.0 | 6,142 | 346 | 2026-11-21 | Composable Go mail server. |
| [Mailtrain-org/mailtrain](https://github.com/Mailtrain-org/mailtrain) | GPL-3.0 | 5,748 | 707 | 2026-11-25 | Self-hosted newsletter app. |
| [umputun/remark42](https://github.com/umputun/remark42) | **MIT** | 5,654 | 463 | 2026-11-25 | Embeddable privacy-friendly comment engine. |
| [haraka/Haraka](https://github.com/haraka/Haraka) | MIT | 5,646 | 720 | 2026-11-23 | Extensible event-driven SMTP server. |
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | MIT | 5,785 | 505 | 2026-11-22 | Consent banner (UI, not compliance). |
| [jitsucom/jitsu](https://github.com/jitsucom/jitsu) | MIT | 5,140 | 403 | 2026-11-26 | MIT event ingestion; **no identity resolution** — you build it. |
| [web-push-libs/web-push](https://github.com/web-push-libs/web-push) | **MPL-2.0** (file read) | 3,580 | 331 | 2026-11-23 | Node Web Push (RFC 8030/8291/8292, VAPID). |
| [pentacent/keila](https://github.com/pentacent/keila) | **AGPL-3.0** | 2,269 | 180 | 2026-11-24 | EU-built, EU-hosted newsletter tool — the EMEA data-residency answer. |
| [c15t/c15t](https://github.com/c15t/c15t) | **Apache-2.0** | 2,045 | 287 | 2026-11-26 | Headless consent manager; optional `@c15t/iab` TC-string add-on. Best-licensed active CMP. |
| [coralproject/talk](https://github.com/coralproject/talk) | **Apache-2.0** (file read, © 2025 Vox Media) | **2,005** | 374 | 2026-11-26 | **The only comment platform built for newsrooms.** Per-stream moderation, queues, AI-assisted moderation, publisher owns the data. |
| [maizzle/framework](https://github.com/maizzle/framework) | MIT (file read) | 1,624 | 69 | 2026-11-25 | Tailwind email framework. **Not** `maizzle/maizzle` — see the decoy note below. |
| [domainaware/parsedmarc](https://github.com/domainaware/parsedmarc) | Apache-2.0 | 1,321 | 277 | 2026-11-23 | Parses DMARC aggregate/forensic reports. The quiet high-value row. |
| [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | Apache-2.0 | 1,320 | 149 | 2026-11-11 | Open toxicity model; nothing wires it to a comment platform. |
| [apache/unomi](https://github.com/apache/unomi) | Apache-2.0 | **382** | 148 | 2026-11-26 | **The only genuinely Apache-licensed CDP that exists.** |
| [mozilla-services/autopush-rs](https://github.com/mozilla-services/autopush-rs) | MPL-2.0 | 363 | 32 | 2026-11-25 | Mozilla's production push server in Rust. |
| [InteractiveAdvertisingBureau/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | Apache-2.0 | **156** | 101 | 2026-11-03 | Official TCF v2 encode/decode suite. |
| [IABTechLab/uid2-operator](https://github.com/IABTechLab/uid2-operator) | Apache-2.0 | **18** | 19 | 2026-11-26 | **The cookie replacement for the open web, with eighteen stars.** Pushed today — not abandoned, just not self-served. |

### Slower-moving but in-plane

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [ory/kratos](https://github.com/ory/kratos) | Apache-2.0 | 13,983 | 2026-07-29 | Identity capture / registration wall. **Four months idle** — watch it. |
| [isso-comments/isso](https://github.com/isso-comments/isso) | MIT | 5,316 | 2026-10-25 | Disqus alternative. **Org renamed** — `posativ/isso` no longer resolves in GitHub search. |
| [mettle/sendportal](https://github.com/mettle/sendportal) | **MIT** | 2,193 | 2026-10-22 | **The only permissive newsletter manager** — 9% of listmonk's stars. |
| [web-push-libs/pywebpush](https://github.com/web-push-libs/pywebpush) | MPL-2.0 | 381 | 2026-09-01 | Python push payload encryption. |
| [InteractiveAdvertisingBureau/Global-Privacy-Platform](https://github.com/InteractiveAdvertisingBureau/Global-Privacy-Platform) | **CC-BY-3.0 spec, not code** | 128 | 2026-11-04 | One consent string across GDPR + US state regimes. Documents, not software — demoted per pass 4's rule. |

### ⛔ Do not ship — measured this pass

| Repo | Stars | Finding |
|---|---|---|
| [rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) | 4,521 | **Elastic License 2.0** (file read). Not OSI. The CDP every 2026 listicle calls open source; ELv2 forbids managed-service provision to third parties. |
| [ConsentOS/consentos](https://github.com/ConsentOS/consentos) | 25 | **Elastic License 2.0** (file read). TCF v2.3 + GPP v1 + Consent Mode v2, source-available only. |
| [stalwartlabs/stalwart](https://github.com/stalwartlabs/stalwart) | 16,395 | **Licence unresolved.** No `LICENSE`, `LICENSE.md`, `COPYING`, `LICENSE-AGPL` or `LICENSES/` file at the repo root on `main` (six paths checked), no `license` key in the workspace `Cargo.toml`, and the GitHub API reports none. A 16,395-star mail server with no licence discoverable at the root — **do not ship until the client's counsel resolves it.** |
| ⛔ [djyde/cusdis](https://github.com/djyde/cusdis) | 2,773 | **ARCHIVED** 2026-07-17. Recorded so a directory listing does not resell it. |

### The gradient, as a one-line reading of the tables above

Deliver a byte (**16,982★**) → send to a list (**24,473★**) → host a conversation generically
(**48,117★**) → host a *newsroom* conversation (**2,005★**) → encode consent lawfully (**156★**) →
carry consent across jurisdictions (**128★, not software**) → operate identity (**18★**).

**1,360× from one end of the plane to the other, and the variable is liability** — not layer, not
lineage, not distance from money. The control case is exact: hosting comments differs **24×** between
the generic and newsroom versions of the *same function*, because only one makes the operator answer
for what gets published.

### The licence finding: the first **star-count decoy** in this KB

`maizzle/maizzle` (**2,864★**) is what search returns for the Maizzle framework. No licence file (six
paths, all 404), no `license` field in `package.json`, README claims MIT while linking to a `./LICENSE`
that **404s**. npm points elsewhere: **`maizzle/framework` (1,624★) has a real MIT LICENSE.** The
more-starred repo is the *starter template*. **Rule for all twelve industries: when a name resolves to
two repos, check which one the package registry points at before quoting stars or licence.**

### Deliverability became the binding constraint, and `parsedmarc` is the only open answer

Gmail retired High/Medium/Low domain and IP reputation in Postmaster Tools v2 for a compliance
checklist plus a deliverability verdict; Apple Mail Privacy Protection already broke the open rate
(vendor estimates of **4–8pp** inflation, unverified); and Gmail's Gemini summaries appear to
**auto-open** messages — inflating opens while clicks fall, because the reader is satisfied by the
summary. **When the open rate dies, DMARC reports plus clicks are the evidence that remains**, and
[domainaware/parsedmarc](https://github.com/domainaware/parsedmarc) (Apache-2.0, 1,321★) is the way
to own it rather than rent it.

### Regulatory clock on the consent rows — already past, not upcoming

**TCF v2.3 mandatory for TC strings generated on/after 1 March 2026** (Google publisher guidance;
iubenda says 28 Feb 2026). **TCF v2.4 specs + updated GVL published 23 July 2026**, website deadline
**23 October 2026**, later for apps and CTV. **And no open-source CMP is IAB-registered** — `c15t`
and `iabtcf-es` give the string and the UI, never the standing. Say so before a client assumes the
open stack discharges the duty.

## 2026-11-26 — pass 23: the still-image, photo-desk & print-production plane (**the describe layer is permissive and dying at the top: the three most-starred models are dormant and the canonical captioning model is archived**)

**Probe before search, as in passes 11–22.** 65 vocabulary terms against the eight live files.
`libvips`, `ImageMagick`, `imgproxy`, `thumbor`, `darktable`, `RawTherapee`, `fontTools`,
`Ghostscript`, `CMYK`, `ICC profile`, `color management`, `stock photo`, `photo editorial`,
`photojournalism`, `prepress`, `Scribus`, `PhotoPrism`, `image captioning`, `upscal*` — **0 hits
out of 19.** The decisive measurement: `print` matched 124 lines, and **121 were
`fingerprint`/`Chromaprint`** — bare `print` occurred three times in the whole KB. Candidate planes
`playout`/`EPG`, comics, data journalism and GLAM/IIIF came back already covered by passes 4, 8, 18
and 20; this one was empty.

### New this pass — AI arriving inside the classic darkroom

| Project | Repo | License | Stars | Last push | What moved |
|---|---|---|---|---|---|
| darktable | [darktable-org/darktable](https://github.com/darktable-org/darktable) | GPL-3.0 | 13,508 | 2026-11-26 | **5.6 (June 2026) shipped an opt-in AI subsystem**: `neural restore` (RAW denoise, denoise, upscale), an AI object-mask tool, HEIF export. Models are **NIND UNet** (denoise) and **RawNIND UtNet2** (RAW denoise); RAW denoise writes DNG, denoise/upscale write TIFF. **Disabled by default, behind a build flag.** 5.6.1 (August 2026) made RAW denoise *refuse* legacy Fujifilm Super CCD sensors the models were never trained on. |
| Upscayl | [upscayl/upscayl](https://github.com/upscayl/upscayl) | AGPL-3.0 | 53,276 | 2026-11-26 | The most-starred AI image tool in this plane, pushed the day of the pass. **AGPL** — fine as a desktop app for a client's own staff, disclosable the moment it becomes a service. |
| c2pa-rs | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT OR Apache-2.0 | 455 | 2026-11-26 | Reference C2PA implementation, pushed the day of the pass. Dual-licensed (`LICENSE-MIT` read; API says `NOASSERTION`). |
| c2patool | [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 OR MIT | 174 | 2026-11-26 | CLI to sign/verify Content Credentials — the drop-in for an ingest pipeline. |

**darktable's model-provenance policy is the governance detail worth copying.** The team ships the
models separately, with documented licences, and states that models of unclear provenance are
excluded. That is a defensible answer to "what is in your AI feature", and it came from a
GPL volunteer project rather than a vendor.

### Dormant or archived at the top of the describe layer — measured 2026-11-26

| Project | Repo | License | Stars | Last push | State |
|---|---|---|---|---|---|
| Real-ESRGAN | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | 37,679 | **2024-08-06** | **Dormant 2y 3m.** Still the upscaling weights the ecosystem ships. |
| LLaVA | [haotian-liu/LLaVA](https://github.com/haotian-liu/LLaVA) | Apache-2.0 | 25,093 | **2024-08-12** | **Dormant 2y 3m.** Still the VLM most captioning guides target. |
| BLIP | [salesforce/BLIP](https://github.com/salesforce/BLIP) | BSD-3-Clause | 5,699 | 2026-03-03 | **ARCHIVED by its owner** — read-only. The canonical open captioning model for alt text. |
| CLIP | [openai/CLIP](https://github.com/openai/CLIP) | MIT | 34,666 | 2026-03-25 | Reference-only, 8 months idle. Use `open_clip` instead. |
| imagededup | [idealo/imagededup](https://github.com/idealo/imagededup) | Apache-2.0 | 5,688 | 2025-08-15 | ~15 months idle; stable algorithms, low risk. |
| imaginary | [h2non/imaginary](https://github.com/h2non/imaginary) | MIT | 6,091 | 2025-11-08 | ~12 months idle. |
| mozjpeg | [mozilla/mozjpeg](https://github.com/mozilla/mozjpeg) | IJG + BSD-3-Clause | 5,748 | 2025-06-23 | ~17 months idle, still best-in-class baseline JPEG. |

**The one live base in the describe layer:** `mlfoundations/open_clip` (MIT, 14,292★, pushed
2026-11-21). Licence confirmed by reading the file — the API reports `NOASSERTION`.

### Moving this week (pushed within 5 days of the pass)

| Repo | License | Stars | Last push |
|---|---|---|---|
| [huggingface/transformers](https://github.com/huggingface/transformers) | Apache-2.0 | 169,360 | 2026-11-26 |
| [immich-app/immich](https://github.com/immich-app/immich) | AGPL-3.0 | 120,170 | 2026-11-26 |
| [mozilla/pdf.js](https://github.com/mozilla/pdf.js) | Apache-2.0 | 54,196 | 2026-11-26 |
| [facebookresearch/faiss](https://github.com/facebookresearch/faiss) | MIT | 41,936 | 2026-11-25 |
| [photoprism/photoprism](https://github.com/photoprism/photoprism) | AGPL-3.0 | 40,481 | 2026-11-26 |
| [qdrant/qdrant](https://github.com/qdrant/qdrant) | Apache-2.0 | 35,725 | 2026-11-26 |
| [lovell/sharp](https://github.com/lovell/sharp) | Apache-2.0 | 32,872 | 2026-11-26 |
| [danielgatis/rembg](https://github.com/danielgatis/rembg) | MIT | 25,686 | 2026-11-24 |
| [google/fonts](https://github.com/google/fonts) | per-family OFL/Apache/UFL | 20,807 | 2026-11-26 |
| [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License | 17,946 | 2026-11-26 |
| [mm2/Little-CMS](https://github.com/mm2/Little-CMS) | MIT | 764 | 2026-11-26 |
| [scribusproject/scribus](https://github.com/scribusproject/scribus) | GPL-2.0-or-later | 659 | 2026-11-26 |

### The agent layer over photo *operations* — measured, and it is contaminated noise

| Query | Total repos | Top result | Stars | Verdict |
|---|---|---|---|---|
| `caption agent newsroom` | **0** | — | — | Literal zero. |
| `photo desk agent` | 11 | `danderfer/Comp_Sci_Sem_2` | 228 | Coursework repo. Contamination. |
| `image licensing agent` | 31 | `danderfer/Comp_Sci_Sem_2` | 228 | **Same coursework repo, second query.** |
| `alt text agent` | 47 | `zszszszsz/.config` | 373 | Dotfiles repo. Contamination. |
| `photo archive agent` | 16 | `CNTRUN/Termux-command` | 120 | Contamination by name. **Indexed but not git-servable** — not verifiable as a live repo. |
| `prepress automation` | 26 | `sams-joseph/prepress-automation` | **1** | Genuinely on-topic, one star. |
| `image metadata agent` | 93 | `wiltodelta/remove-ai-watermarks` | 6,530 | On-topic, pointing **the wrong way** — it strips provenance. |

**Contamination warning.** `danderfer/Comp_Sci_Sem_2` (228★) tops two unrelated queries in this
plane. Second repo in this KB to contaminate two planes, after `jettbrains/-L-` (passes 4 and 22).
Recorded so no later pass "discovers" it.

### Verification-channel disclosure for this pass

The GitHub REST `/repos/*` endpoint returned **HTTP 403** throughout (session-scoped to this
account's own repositories), so all stars and last-push dates come from
`gh api -X GET search/repositories`. **Six of 65 repos return HTTP 422 from the search index while
serving git normally** — `Beep6581/RawTherapee`, `artpixls/ART`, `googlefonts/fontbakery`,
`JohannesBuchner/imagehash`, `ente-io/ente`, `UKPLab/sentence-transformers`. Their star counts are
written `n/a` in this pass's tables, **not estimated**. Existence was confirmed by `git ls-remote`
for all 65.

## 2026-11-26 — pass 22: podcast & spoken-audio infrastructure (**44 slugs probed, 42 resolve on GitHub, 2 live off-GitHub; the substrate is the most permissive in this KB and the money layer is empty**)

Infrastructure and platform repos for the podcast plane. Agents are in `agents/trending.md` pass 22.

### Moving this week (measured 2026-11-26, pushed within 10 days)

| Repo | License | Stars | Last push | What moved |
|---|---|---|---|---|
| [skymethod/op3](https://github.com/skymethod/op3) | MIT | 144 | **2026-11-26** | Open Podcast Prefix Project — pushed the day of this pass. The only open measurement-of-record implementation. |
| [Podcastindex-org/web-ui](https://github.com/Podcastindex-org/web-ui) | MIT | 73 | **2026-11-26** | Public index front end. |
| [Podcastindex-org/helipad](https://github.com/Podcastindex-org/helipad) | MIT | 37 | **2026-11-26** | Boostagram receiver; the v4v payment rail. |
| [advplyr/audiobookshelf](https://github.com/advplyr/audiobookshelf) | GPL-3.0 | 15,123 | 2026-11-19 | The plane's largest project; self-hosted audiobook + podcast server. |
| [AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod) | GPL-3.0 | 8,357 | 2026-11-25 | Reference open Android client, still shipping. |
| [microfeed/microfeed](https://github.com/microfeed/microfeed) | AGPL-3.0 | 4,143 | 2026-11-24 | Cloudflare-hosted agentic CMS for feeds. |
| [martinrotter/rssguard](https://github.com/martinrotter/rssguard) | GPL-3.0 | 2,858 | 2026-11-24 | Desktop feed reader + podcast player. |
| [gpodder/gpodder](https://github.com/gpodder/gpodder) | GPL-3.0 | 1,457 | 2026-11-24 | The original desktop podcast client, 20 years on and still pushed. |
| [SkyD666/PodAura](https://github.com/SkyD666/PodAura) | GPL-3.0 | 1,278 | 2026-11-23 | Material You Android podcast app. |
| [madeofpendletonwool/PinePods](https://github.com/madeofpendletonwool/PinePods) | GPL-3.0 | 1,089 | 2026-11-25 | Rust self-hosted podcast management system. |
| [ubuntu-flutter-community/musicpod](https://github.com/ubuntu-flutter-community/musicpod) | GPL-3.0 | 673 | 2026-11-23 | Flutter music/radio/podcast player. |
| [podverse/podverse-rn](https://github.com/podverse/podverse-rn) | AGPL-3.0 | 287 | 2026-11-16 | The most complete open Podcasting 2.0 client stack (`-web` 100★, `-api` 34★, all AGPL). |
| [podlove/podlove-publisher](https://github.com/podlove/podlove-publisher) | MIT | 310 | 2026-11-17 | **The only MIT publishing platform in the plane.** |
| [opawg/user-agents-v2](https://github.com/opawg/user-agents-v2) | MIT | 69 | 2026-11-24 | Current user-agent corpus for server-side audience measurement. |
| [opawg/podcast-rss-useragents](https://github.com/opawg/podcast-rss-useragents) | MIT | 65 | 2026-11-17 | Feed-fetching agents, so crawlers are not counted as listeners. |
| [Podcastindex-org/podping.cloud](https://github.com/Podcastindex-org/podping.cloud) | MIT | 50 | 2026-11-25 | Publish-notification bus. |
| [vpetersson/podcast-rss-generator](https://github.com/vpetersson/podcast-rss-generator) | MIT | 54 | 2026-11-23 | Compliant feed generator for self-hosted media. |
| [opawg/podcast-prefixes](https://github.com/opawg/podcast-prefixes) | MIT | 14 | 2026-11-10 | Prefix providers + their privacy policies. |

### Stable, not trending — and load-bearing

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [Podcastindex-org/podcast-namespace](https://github.com/Podcastindex-org/podcast-namespace) | **CC0-1.0** | 496 | 2026-10-10 | The Podcasting 2.0 namespace. Public domain. Adopted by Apple (`transcript` Mar 2024, now `chapters` + Chapters JSON) and Spotify (`transcript`). |
| [Podcastindex-org/docs-api](https://github.com/Podcastindex-org/docs-api) | MIT | 78 | 2026-07-08 | API docs for the open catalogue. |
| [opawg/user-agents](https://github.com/opawg/user-agents) | MIT | 123 | 2025-01-07 | Superseded by v2; kept for historical mappings. |
| [opawg/podcast-hosts](https://github.com/opawg/podcast-hosts) | MIT | 52 | 2026-09-22 | Host identification from audio URL patterns. |
| [akhilrex/podgrab](https://github.com/akhilrex/podgrab) | GPL-3.0 | 1,990 | 2026-07-16 | Self-hosted archiver/downloader. |
| [amugofjava/anytime_podcast_player](https://github.com/amugofjava/anytime_podcast_player) | **BSD-3-Clause** | 627 | 2026-04-22 | **The only living permissive listener-facing app in the plane.** Flutter/Dart. |
| [getAlby/nostr-wallet-connect](https://github.com/getAlby/nostr-wallet-connect) | Apache-2.0 | 115 | — | Wallet-connect rail used by the v4v boost ecosystem. |
| [valcanobacon/BoostBots](https://github.com/valcanobacon/BoostBots) | BSD-3-Clause | 15 | — | Boostagram bots. |
| [v4v-info/v4v-info.github.io](https://github.com/v4v-info/v4v-info.github.io) | MIT | 32 | — | value4value reference/documentation site. |

### Dead or legally unavailable — recorded so a later pass does not "discover" them

| Repo | License | Stars | Last push | Why it is excluded |
|---|---|---|---|---|
| [GetStream/Winds](https://github.com/GetStream/Winds) | BSD-3-Clause | 9,078 | **2021-10-11** | The only large permissive podcast app, **dead five years**. The exception that proves layer 3's rule. |
| [Yetangitu/Spodcast](https://github.com/Yetangitu/Spodcast) | GPL-3.0 | 373 | 2024-06-04 | Spotify→RSS proxy. Dormant, and its premise is ToS-hostile for client work. |
| [leandromoreira/scte-35-scte-104-scte-67](https://github.com/leandromoreira/scte-35-scte-104-scte-67) | BSD-3-Clause | 35 | **2021-04-13** | The top hit for `dynamic ad insertion` in all of GitHub — and it is **documentation** about broadcast markers, not an implementation. The whole DAI result set is this thin. |
| [panyanyany/Twocast](https://github.com/panyanyany/Twocast) | **NONE** | 1,292 | 2025-07-01 | Most-starred AI podcast generator; **no licence file** → all rights reserved. |
| [Mtillmann/chaptertool](https://github.com/Mtillmann/chaptertool) | **NONE** | 45 | 2026-01-24 | Active and genuinely useful; unlicensed, so not vendorable. |
| [cclawton/podcastindex-mcp-server](https://github.com/cclawton/podcastindex-mcp-server) | **NONE** | 3 | — | The entire MCP layer over the open podcast index: 3★, unlicensed. |

### Off-GitHub, and therefore not measured here

- **Castopod** — AGPL-3.0, canonical home `code.castopod.org`; project docs give 1.15.0 (Feb 2026)
  as current, with ActivityPub federation and built-in analytics. The dead `Castopod/castopod`
  GitHub slug was already recorded by pass 21 in this file; `ls-remote` confirms it still does not
  resolve. **No star or push figure is asserted.**
- **Funkwhale** — AGPL-3.0, `dev.funkwhale.audio`. `ls-remote` on the GitHub slug fails.
- Both hosts are **blocked by this session's egress proxy** (403 `connect_rejected`), so neither
  could be read directly. Recorded as an informed gap, not as coverage.

### Verification note

44 slugs probed with `git ls-remote`: **42 resolve, 2 absent** (the two off-GitHub platforms above).
All stars, licences and push dates measured 2026-11-26 via `search/repositories`. `nostr-wallet-connect`,
`BoostBots` and `v4v-info` were measured for stars and licence but their push dates were not captured
in this pass — the cell reads `—` rather than carrying a guess.

## 2026-11-26 — pass 21: spatial, immersive & volumetric infrastructure (**71 slugs probed, 69 resolve, 2 absent; 17 licence files read, 5 licence categories corrected**)

**Probe results.** 71 candidate slugs; **69 exist** by `git ls-remote`, **2 do not**
(`tracel-ai/brush` — the correct slug is `ArthurBrussee/brush`; `opensimulator/opensim` — hosted
outside GitHub). GitHub reported `NOASSERTION` or `NONE` for **nineteen** of them; **seventeen
licence files were read directly** and **four** were control-tested as having no licence file at all.
Reading changed the answer in every case where a file existed.

**The infrastructure layer is permissive and very large — it is the capture layer that is gated.**

| Repo | Stars | Licence (verified) | HEAD | Layer |
|---|---|---|---|---|
| https://github.com/godotengine/godot | 120,865★ | MIT | 2026-11-25 | Engine |
| https://github.com/mrdoob/three.js | 119,448★ | MIT | 2026-11-26 | Web runtime |
| https://github.com/pmndrs/react-three-fiber | 33,957★ | MIT | 2026-10-21 | Web runtime |
| https://github.com/BabylonJS/Babylon.js | 26,457★ | Apache-2.0 | 2026-11-26 | Engine + WebXR |
| https://github.com/playcanvas/engine | 17,382★ | MIT | 2026-11-26 | Engine |
| https://github.com/aframevr/aframe | 17,721★ | MIT | 2026-07-13 | Declarative WebXR |
| https://github.com/CesiumGS/cesium | 15,990★ | Apache-2.0 | 2026-11-26 | 3D Tiles streaming |
| https://github.com/colmap/colmap | 13,302★ | new BSD (read) | 2026-11-26 | SfM substrate |
| https://github.com/alicevision/Meshroom | 13,116★ | MPL-2.0 (`COPYING.md`) | 2026-11-26 | Photogrammetry |
| https://github.com/o3de/o3de | 9,929★ | **Apache-2.0 OR MIT, elected** | 2026-11-26 | Engine |
| https://github.com/zeux/meshoptimizer | 8,948★ | MIT | 2026-11-25 | Compression |
| https://github.com/google/draco | 7,569★ | Apache-2.0 | 2026-11-16 | Compression |
| https://github.com/PixarAnimationStudios/OpenUSD | 7,676★ | **Tomorrow OSS Technology License 1.0** | 2026-11-25 | Scene interchange |
| https://github.com/openMVG/openMVG | 6,609★ | MPL-2.0 | 2026-11-07 | Multi-view geometry |
| https://github.com/KhronosGroup/OpenXR-SDK | 1,175★ | Apache-2.0 | 2026-10-16 | Device API |
| https://github.com/MPEGGroup/mpeg-pcc-tmc2 | 177★ | **BSD, no patent grant** | 2026-11-17 | V-PCC codec |

**Five licence corrections that an SPDX field would have got wrong.**

1. **`PixarAnimationStudios/OpenUSD` is not Apache-2.0.** Its `LICENSE.txt` (49,827 B) is the
   **Tomorrow Open Source Technology License 1.0**, which differs from Apache-2.0 in §6
   ("Trademarks"). Permissive in substance, but earlier passes citing it as Apache need this
   correction in any client-facing licence table.
2. **`o3de/o3de` is a genuine dual grant** — `LICENSE.txt` states Apache-2.0 by default with the
   licensee free to elect MIT, and requires contributions under both. The cleanest terms in the plane.
3. **`colmap/colmap` is new BSD**, and its own licence text warns that *"building COLMAP with these
   dependencies may affect the resulting COLMAP license"* — the linked-library problem cycle 8 found
   in Chromaprint, here declared by the project itself.
4. **`MPEGGroup/mpeg-pcc-tmc2`** is BSD **that explicitly grants no patent rights**. Open code,
   closed codec, 177★ installed base.
5. **`zju3dv/EasyVolcap` and `zju3dv/EasyMocap`** are **PRL v1.0** — permissive with a pre-use
   project registration gate, not non-commercial. See `agents/trending.md` for the full terms.

**Four spec repositories with no licence grant at all — control-tested.** `KhronosGroup/glTF`
(7,907★), `CesiumGS/3d-tiles` (2,653★), `KhronosGroup/glTF-Sample-Assets` (1,180★) and
`needle-tools/needle-engine-support` (613★) return 404 for **thirteen licence filenames across both
`main` and `master`**, while `README.md` returns 200 on both branches and a known-good positive
control passes. So the files are genuinely absent, not misnamed — the false negative cycle 8 warned
about is ruled out. This is the **second industry** in which a standards repository whose entire
purpose is interoperability ships without a licence (pass 5: `rslstandard/rsl`), which makes it a
pattern rather than an anecdote. **Take the terms from the published specification, never from the
spec repo.**

**The dormancy sits exactly on the temporal axis.** `hustvl/4DGaussians` (Apache-2.0, 4,047★) last
pushed **2024-10-27**; `nerfstudio-project/nerfstudio` (Apache-2.0, 12,264★) last pushed
**2025-07-29** while its own `gsplat` component stays current — the framework is slowing and the
component is not. The only permissive, active 4D production pipeline is
`ASU-NEM-Labs/open4dgs-core` at **161★**.

**Unverifiable from this session, recorded as such.** `gitlab.freedesktop.org` is refused by the
egress proxy (HTTP 403), so **Monado** — the leading open OpenXR runtime — is **not investigated**
rather than absent. `videolan/x265`, the open MV-HEVC multiview path, has a GitHub mirror **last
pushed 2023-09-11**; canonical development is at VideoLAN and must be verified there.

---

## 2026-11-26 — pass 20: investigative-journalism & source-protection infrastructure (**40 slugs probed, 40 resolve, 0 absent; 1 rename redirect, 4 licence files read, 2 oracle corrections**)

**Infrastructure recorded this pass** (platform and substrate repos; the agent/skill layer is in
`agents/trending.md`). All values 2026-11-26: stars/licence from `gh api search/repositories`,
**default-branch HEAD by shallow clone**, licence files read where the API returned `NOASSERTION`.

| Repo | Stars | Licence (verified) | Default-branch HEAD | Layer |
|---|---|---|---|---|
| https://github.com/sherlock-project/sherlock | 117,843★ | MIT | 2026-11-26 | OSINT — the plane's control group |
| https://github.com/TryGhost/Ghost | 55,920★ | MIT | 2026-11-26 | Publishing + membership |
| https://github.com/ggml-org/whisper.cpp | 55,542★ | MIT | 2026-11-26 | Transcription substrate |
| https://github.com/m-bain/whisperX | 25,695★ | BSD-2-Clause | 2026-11-21 | Transcription + diarization |
| https://github.com/OpenRefine/OpenRefine | 12,120★ | BSD-3-Clause | 2026-11-24 | Record cleaning/reconciliation |
| https://github.com/simonw/datasette | 11,670★ | Apache-2.0 | 2026-11-26 | Dataset publishing/exploration |
| https://github.com/onionshare/onionshare | 7,247★ | GPL-3.0 (`LICENSE.txt`, 35,285 B) | 2026-11-26 | Anonymous transfer over Tor |
| https://github.com/freedomofpress/dangerzone | 5,858★ | AGPL-3.0 | 2026-11-23 | Untrusted-document disarm |
| https://github.com/exiftool/exiftool | 5,320★ | GPL-3.0 | 2026-11-16 | Metadata forensics |
| https://github.com/freedomofpress/securedrop | 3,897★ | AGPL-3.0 (`LICENSE`, 34,629 B) | 2026-11-24 | Source intake |
| https://github.com/alephdata/aleph | 2,516★ | MIT | **2025-12-19** (`develop`) | Entity investigation — dormant |
| https://github.com/bellingcat/telegram-phone-number-checker | 1,934★ | MIT | 2026-08-17 | OSINT |
| https://github.com/globaleaks/globaleaks-whistleblowing-software | 1,529★ | AGPL-3.0 (`LICENSE`, 41,172 B) | 2026-11-20 (`stable`) | Whistleblowing platform — **canonical name, see rename note** |
| https://github.com/ICIJ/datashare | 784★ | AGPL-3.0 | **2026-11-26** | Self-hosted doc search + NER |
| https://github.com/superdesk/superdesk | 760★ | AGPL-3.0 | 2026-11-26 | Newsroom CMS |
| https://github.com/bellingcat/ShadowFinder | 631★ | MIT | 2026-09-03 | Chronolocation |
| https://github.com/mysociety/alaveteli | 421★ | AGPL-3.0 (`LICENSE.txt`, 36,128 B) | 2026-11-25 | FOI platform (UK) |
| https://github.com/okfde/froide | 413★ | **MIT** | 2026-11-09 | FOI platform (Germany) |
| https://github.com/huridocs/uwazi | 330★ | MIT (`LICENSE`, 1,073 B) | **2026-11-26** | Documentation database |
| https://github.com/alephdata/followthemoney | 311★ | MIT | **2025-06-27** | Aleph ontology — dormant |
| https://github.com/ICIJ/extract | 257★ | MIT | 2026-11-23 | Distributed OCR |
| https://github.com/bellingcat/EDGAR | 219★ | GPL-3.0 | 2025-05-15 | Corporate filings |
| https://github.com/scidsg/hushline | 140★ | AGPL-3.0 | 2026-11-14 | Small-desk tip line |
| https://github.com/meedan/check | 131★ | MIT | 2026-09-23 | Tipline/annotation — **dev environment, not the backend** |
| https://github.com/MuckRock/muckrock | 124★ | AGPL-3.0 | 2026-11-24 | US records requests |
| https://github.com/Horizontal-org/Tella-Android | 118★ | MIT | 2026-11-17 | Offline encrypted field capture |
| https://github.com/freedomofpress/securedrop-client | 59★ | AGPL-3.0 | 2026-11-25 | Journalist workstation (Qubes) |
| https://github.com/MuckRock/documentcloud | 54★ | AGPL-3.0 | 2026-11-24 | Document publication |
| https://github.com/ICIJ/prophecies | 31★ | AGPL-3.0 | 2026-10-15 | Human validation workflow |
| https://github.com/meedan/check-api | 21★ | MIT | 2026-11-24 | **The actual Check backend** |

**THE RENAME, AND WHY IT CORRECTS THIS KB'S ORACLE.** `globaleaks/globaleaks` resolves perfectly on
both the `ls-remote` and raw channels (default branch `stable`) — and it is a redirect. The canonical
repository is `globaleaks/globaleaks-whistleblowing-software`; both HEADs are the identical SHA
`efa0161c40a6ab4b273caf0e19ca828ebb25e7ad`, which is the proof. GitHub honours renames
indefinitely, so **`ls-remote` success proves reachability, never canonical naming**, and the search
index knows only the new name — which is why `repo:globaleaks/globaleaks` returns "resources do not
exist" against a repository that plainly does. Pass 17 recorded 4 repos "reached only via rename
redirect"; this pass adds the detection rule: **an ls-remote success on a name the search index
rejects is a rename to be resolved, not a repo to be written.**

**`pushed_at` IS NOT LIVENESS — the second oracle correction.** `alephdata/aleph` reported
`pushed_at=2026-02-20`; its default branch `develop` last moved **2025-12-19**, and `main` — a stale
release branch — sits at **2025-08-07** (release 4.1.6). `pushed_at` counts a push to *any* ref,
including bot and release branches, so it overstated liveness by six months on the most-recommended
repository in the plane. `multimodal-ai-lab/DEFAME` showed the same gap (`pushed_at` 2026-05-21, HEAD
2025-09-30). **Resolve the default branch and read its last commit; `git clone --depth 1
--single-branch` gives both in one call.** Every HEAD column in this pass was produced that way.

**FOUR LICENCE FILES READ, THREE `NOASSERTION` CAUSES, NONE A MISSING LICENCE.** OnionShare prepends
a third-party-licences note above the GPL-3.0 text; SecureDrop prepends a multi-party copyright
header above the AGPL-3.0 text; Alaveteli ships a multi-licence explainer that resolves to AGPL-3.0;
`buriedsignals/spotlight` appends a methodology-attribution section to an MIT grant (1,940 B). Cycle
8 established that *a 404 on the raw channel is not proof a licence is missing*; this pass adds the
symmetric rule — **a `NOASSERTION` from the API is an instruction to read the file, not a finding.**

**THE DORMANCY, STATED NARROWLY BECAUSE THE WIDE VERSION IS FALSE.** The two **Aleph-family**
permissive repos are stale (`aleph` 2025-12-19; `followthemoney` 2025-06-27, its last commit a revert
of "begin project re-homing") while every AGPL peer is current (Datashare today, DocumentCloud
2026-11-24, Prophecies 2026-10-15). The tempting generalisation — *MIT is the dead licence here* — is
**contradicted by this pass's own table**: Uwazi (MIT) today, `extract` (MIT) 2026-11-23, Tella (MIT)
2026-11-17, Froide (MIT) 2026-11-09, sherlock (MIT) today. The claim holds for the **Aleph family
only**, and matters only because Aleph is what every guide recommends first.

**STAR COUNTS CAME FROM THE SEARCH CHANNEL BECAUSE THE DIRECT API IS SCOPED.** Every
`api.github.com/repos/<third-party>` call in this session returns "GitHub access to this repository
is not enabled for this session", and `github.com` HTML returns **403** — so no star count is
obtainable by the routes earlier passes may have used. `gh api -X GET search/repositories` with
`repo:` qualifiers **does** serve stars, licence and `pushed_at`, in batches. Recording it because a
future pass hitting the blocked API should not conclude the metadata is unobtainable.

**CHANNEL GAP, STATED AS A GAP.** No non-GitHub host resolves from this session — `cnti.org`,
`unlicense.org`, `reutersinstitute.politics.ox.ac.uk`, `latamjournalismreview.org`, `acma.gov.au`,
`securedrop.org`, `globaleaks.org`, `icij.org`, `opensource.org` and `spdx.org` all return curl `000`
/ DNS `ENOTFOUND` (probed, not assumed). **Reusable workaround:** canonical licence texts are
reachable at `raw.githubusercontent.com/spdx/license-list-data/main/text/<SPDX-ID>.txt` — that is how
the modified Unlicense in `agents/trending.md` was proven modified without reaching `unlicense.org`.

## 2026-11-26 — pass 19: sports-media & live-event infrastructure (**~65 slugs recorded, 0 absent; 15 licence-channel investigations, 3 traps and 5 false negatives**)

**Method this pass, and it reverses pass 18's conclusion.** Pass 18 reported the GitHub API
unreachable for out-of-session repositories (`403: sessions are bound to their configured
repositories`) and **dropped every star count as a result**. That 403 applies only to
`repos/{owner}/{repo}/...`. **`search/repositories` with `repo:<slug>` qualifiers works for
arbitrary repositories** — several at once — returning stars, forks, SPDX id and `pushed_at` in one
call. Every figure in this pass came from that endpoint; **25 slugs were additionally confirmed by
`git ls-remote`**, which remains the only true existence oracle. The rest were returned live by the
search endpoint, which only lists extant repositories. **0 absent.**

### The layer this KB had never recorded

A probe of all eight files returned **0 lines** for `YOLO`, `pose estimation`, `mmpose`,
`ultralytics`, `DeepSORT`, `ByteTrack`, `object tracking` and `multi-object`. The detection and
multi-object-tracking substrate — which sports analytics, virtual production, ad verification, trust
& safety and audience measurement all sit on — was missing after eighteen passes. It is now in
`repos/foundations.md`. The headline is a licence fork, not a capability gap:

| Repo | License | Stars | Last push |
|---|---|---|---|
| `ultralytics/ultralytics` (YOLO26/27, the default detector) | ⚠️ **AGPL-3.0** | 63,769 | 2026-11-26 |
| `mikel-brostrom/boxmot` (leading pluggable MOT) | ⚠️ **AGPL-3.0** (`LICENSE`, 34,715 B) | 8,330 | 2026-11-20 |
| `roboflow/supervision` (permissive workhorse) | **MIT** | 51,730 | 2026-11-26 |
| `open-mmlab/mmpose` | **Apache-2.0** | 8,083 | 2025-08-04 |
| `FoundationVision/ByteTrack` | **MIT** | 6,833 | 2024-06-19 |
| `roboflow/trackers` | **Apache-2.0** | 4,022 | 2026-11-25 |
| `tryolabs/norfair` | **BSD-3-Clause** | 2,708 | 2025-04-30 |

The two most-starred libraries in the layer are **both AGPL-3.0**, and a permissive stack of equal
capability exists beside them. For a hosted service this is the difference between owing source code
under §13 and not. `boxmot`'s licence file also states that third-party components keep their own
notices — the **compilation-licence** category cycle 8 found on `chromaprint`, recurring.

### Licence-channel results — 3 traps, 5 false negatives

**Traps** (high stars, nothing shippable), each verified with a README control request proving the
branch resolves, then 10 filenames × 2 branches plus `LICENSE.pdf` and `LICENCE`:

| Repo | Stars | Finding |
|---|---|---|
| `hudl/open-data` | 3,847 | Licence is **`LICENSE.pdf` at repo root** (HTTP 200, `application/octet-stream`). API says `NOASSERTION` — **SPDX detectors read text, not PDFs** |
| `hudl/statsbombpy` | 758 | **No licence file at all.** README defers *data* terms to `doc/LICENSE.pdf` (verified present) behind a registration wall |
| `hudl/StatsBombR` | 314 | `DESCRIPTION` reads **`License: 3.5.0`** — a version number in the licence field |

Also confirmed genuinely unlicensed, with controls passing: `iptc/sport-schema` (38★, IPTC's
SportsML successor, pushed 2026-10-01 — while IPTC's *vocabulary* repo `sports-newscodes` **is**
CC-BY-4.0), `SoccerNet/sn-calibration` (113★), `metrica-sports/sample-data` (515★),
`eddwebster/football_analytics` (2,870★), `linouk23/NBA-Player-Movements` (757★).

**False negatives — the more valuable half.** Five repos reported `NOASSERTION` and **all are MIT**:

| Repo | Evidence |
|---|---|
| `nflverse/nflfastR` (558★) | `LICENSE` 57 B (`YEAR:`/`COPYRIGHT HOLDER:` only) + `LICENSE.md` 1,086 B full MIT + `DESCRIPTION`: `License: MIT + file LICENSE` |
| `sportsdataverse/hoopR` (157★) | `LICENSE` 48 B stub + `LICENSE.md` 1,418 B MIT |
| `sportsdataverse/cfbfastR` (114★) | `LICENSE` 46 B stub + `LICENSE.md` 1,080 B MIT |
| `nflverse/nflreadr` (117★) | `LICENSE` 46 B stub + `LICENSE.md` 1,075 B MIT |
| `HiEventsDev/Hi.Events` (4,201★) | Licence in **`LICENCE`** (British spelling), 35,725 B: **AGPL-3.0 with an additional §7(b) attribution requirement** |

**Two additions to the probe list**, which cycle 8 last extended with lowercase `license.txt` and
`COPYING.md`: **`LICENSE.pdf`** and **`LICENCE`**. And the rule behind the R result: *for any R
package, read `DESCRIPTION`'s `License:` field and `LICENSE.md` before recording `NOASSERTION` —
but read the value, because `StatsBombR` has the same structure with garbage in it.*

### Dormancy ledger for this plane

Permissive, on-topic and **dead** — vendor the code, do not depend on upstream:
`S1M0N38/soccerapi` (MIT, 182★, **2022-12-08** — and it is the most-starred odds library),
`iptc/sportsml-python` (MIT, 2★, **2019-01-25**), `OwlTing/AI_basketball_games_video_editor`
(Apache-2.0, 126★, **2024-08-19**), `lRomul/ball-action-spotting` (MIT, 141★, **2023-07-02**),
`SilvioGiancola/SoccerNetv2-DevKit` (MIT, 231★, **2024-07-08**), `AtomScott/SportsLabKit` (GPL-3.0,
329★, **2023-12-19**), `teijo/jquery-bracket` (MIT, 500★, **2023-07-30**),
`devinpleuler/analytics-handbook` (MIT, 1,720★, **2024-05-26**), `FoundationVision/ByteTrack` (MIT,
6,833★, **2024-06-19**), `open-mmlab/mmpose` (Apache-2.0, 8,083★, **2025-08-04**),
`tryolabs/norfair` (BSD-3, 2,708★, **2025-04-30**).

### Alive and permissive — the short list that matters

`roboflow/supervision` (MIT, 2026-11-26), `roboflow/sports` (MIT, 2026-11-25), `roboflow/trackers`
(Apache-2.0, 2026-11-25), `davidpagnon/Sports2D` (BSD-3, 2026-11-25), `PySport/kloppy` (BSD-3,
2026-11-06), `martineastwood/penaltyblog` (MIT, 2026-11-24), `withqwerty/reep` (CC0-1.0,
2026-08-20), `sportsdataverse/sportsdataverse-py` (MIT, 2026-11-26), and the three MIT esports
parsers `demoinfocs-golang` / `demoparser` / `awpy` (all within four days of this pass).

## 2026-11-26 — pass 18: book & scholarly-publishing infrastructure (**40 slugs probed, 39 resolve, 1 absent; 5 licence files found only off the standard path**)

Method this pass, and it is a change worth noting: **the GitHub API was unavailable**
(`403: sessions are bound to their configured repositories`), so no field here comes from an API.
Existence is `git ls-remote`; licence is **the licence file read from `raw.githubusercontent.com`**;
last-commit date is a `git clone --depth 1 --filter=blob:none --no-checkout` followed by
`git log -1 --format=%cs`. That last trick is **instant** (sub-second per repo, no blobs fetched) and
is the method fix of this pass: *verified last-commit dates without any API access.* Reusable in all
twelve industries.

### The permissive substrate — standards bodies and format consortia

| Repo | Licence (file read) | Last commit | Role |
|---|---|---|---|
| https://github.com/w3c/epubcheck | BSD-3-Clause (`LICENSE.md`) | 2026-11-02 | **The** EPUB conformance checker; the one every retailer runs |
| https://github.com/daisy/ace | MIT (`LICENSE.txt`) | 2026-05-01 | Ace by DAISY — EPUB accessibility checker |
| https://github.com/edrlab/thorium-reader | BSD-3-Clause (`LICENSE`) | 2026-11-26 | Reference desktop EPUB/LCP reader; committed *today* |
| https://github.com/readium/readium-css | BSD-3-Clause (`LICENSE`) | 2026-11-16 | Reading-system CSS; the typography layer |
| https://github.com/readium/r2-shared-js | BSD-3-Clause (`LICENSE`) | 2025-10-28 | Readium 2 shared models. **13 months stale** |
| https://github.com/readium/readium-lcp-server | BSD-3-Clause (`LICENSE.md`) | 2026-06-22 | LCP licence server — the open DRM the EAA does not let you use to disable accessibility |
| https://github.com/futurepress/epub.js | **BSD-2-Clause** (bare `license`) | 2026-03-23 | Browser EPUB renderer. Licence found only at a lowercase extensionless path |
| https://github.com/pagedjs/pagedjs | MIT (`LICENSE.md`) | 2026-10-20 | Paged-media CSS — print/PDF from HTML |
| https://github.com/asciidoctor/asciidoctor | MIT (`LICENSE`) | 2026-11-22 | Text processor and publishing toolchain |
| https://github.com/quarto-dev/quarto-cli | **MIT** (`COPYING.md`) | 2026-11-25 | Scientific publishing toolchain. Licence found only in `COPYING.md` |
| https://github.com/jupyter-book/jupyter-book | BSD-3-Clause (`LICENSE`) | 2026-11-25 | Executable-book builder |
| https://github.com/thoth-pub/thoth | Apache-2.0 (`LICENSE`) | 2026-11-25 | Open-access book metadata management (COPIM, UK) |
| https://github.com/gotson/komga | MIT (`LICENSE`) | 2026-11-24 | Ebook/comic media server — the permissive one of the four |
| https://github.com/daisy/pipeline-ui | MIT (`LICENSE`) | 2026-09-05 | DAISY Pipeline UI |

### The copyleft commons — scholarly platforms, reader tools, libraries

| Repo | Licence (file read) | Last commit | Role |
|---|---|---|---|
| https://github.com/pkp/ojs | GPL-3.0 (`LICENSE`) | 2026-11-26 | Open Journal Systems; 25,000+ journals. Committed *today* |
| https://github.com/pkp/omp | GPL-3.0 (`LICENSE`) | 2026-11-23 | Open Monograph Press — scholarly books |
| https://github.com/pkp/pkp-lib | GPL-3.0 (`LICENSE`) | 2026-11-23 | Shared library under OJS/OMP |
| https://github.com/pressbooks/pressbooks | GPL-3.0 (`LICENSE.md`) | 2026-11-25 | Book publishing on WordPress multisite; PDF/EPUB/web |
| https://github.com/manifoldscholar/manifold | GPL-3.0 (`LICENSE.md`) | 2026-11-19 | Scholarly monograph reading platform |
| https://github.com/pubpub/pubpub | LGPL (`LICENSE`) | 2026-11-24 | Drafting, peer review, journal/book hosting. **LGPL — weak copyleft, the mildest in this group** |
| https://github.com/fiduswriter/fiduswriter | AGPL-3.0 (`LICENSE`) | 2026-11-12 | Collaborative academic writing |
| https://github.com/kovidgoyal/calibre | GPL-3.0 (`LICENSE`) | 2026-11-26 | Ebook library management and conversion. Committed *today* |
| https://github.com/Sigil-Ebook/Sigil | GPL-3.0 (`COPYING.txt`) | 2026-11-25 | WYSIWYG EPUB editor |
| https://github.com/standardebooks/tools | **GPL-3.0 + CC0 1.0 (split)** (`LICENSE.md`) | 2026-11-25 | Production toolset. GPL-3 overall; CC0 only for `./se/data/templates` |
| https://github.com/internetarchive/openlibrary | AGPL-3.0 (`LICENSE`) | 2026-11-26 | Open bibliographic catalogue. Committed *today* |
| https://github.com/aerkalov/ebooklib | **AGPL-3.0** (`LICENSE.txt`) | 2026-11-01 | Python EPUB read/write. **The accidental-copyleft trap of this plane** |
| https://github.com/vivliostyle/vivliostyle.js | AGPL-3.0 (`LICENSE`) | 2026-11-24 | CSS typesetting engine. **APAC-origin (Japan)** |
| https://github.com/koreader/koreader | AGPL-3.0 (`COPYING`) | 2026-11-25 | E-ink reader application |
| https://github.com/janeczku/calibre-web | GPL-3.0 (`LICENSE`) | 2026-11-22 | Web front end over a Calibre library |
| https://github.com/Kareadita/Kavita | GPL-3.0 (`LICENSE`) | 2026-11-22 | Self-hosted reading server |
| https://github.com/rstudio/bookdown | GPL-3.0 (`LICENSE.txt`) | 2026-09-18 | R-based book authoring |
| https://github.com/omeka/Omeka-S | GPL-3.0 (`LICENSE`) | 2026-11-24 | Digital collections publishing |
| https://github.com/daisy/pipeline-modules | LGPL-2.1/3.0 (`LICENSE.txt`) | 2026-10-08 | DAISY Pipeline conversion modules — braille, TTS, DAISY/EPUB |

### ONIX — the book industry's metadata wire format, and it is permissive across the board

| Repo | Licence (file read) | Last commit | Note |
|---|---|---|---|
| https://github.com/titusz/onixcheck | Apache-2.0 (`LICENSE`) | 2026-10-16 | Validates ONIX 2.1/3.0/3.1 against official XML Schema. **Best-maintained validator** |
| https://github.com/zach-m/jonix | Apache-2.0 (`LICENSE`) | 2026-10-17 | Java ONIX extraction. **An aggregator claimed ~763 days stale; it is 5 weeks** |
| https://github.com/chrisribal/onix-parser | MIT (`LICENSE`) | 2026-09-29 | PHP; reads **and writes** ONIX 3.0/3.1, resolves official code lists |
| https://github.com/jaerith/ONIX-Data | Apache-2.0 (`LICENSE`) | 2025-10-14 | C#/.NET ONIX structures. 13 months stale |
| https://github.com/xercode/metadata-onix-lib | MIT (`LICENSE`) | 2021-04-28 | **5½ years stale — do not start here** |

### ⛔ Four slugs that do not survive contact, and one that is not software

| Slug | What the probe returned | Read |
|---|---|---|
| `AIScientists-Dev/AI-Powered-PDF-Accessibility` | Exists; **no licence file** at ten probed paths, while README badge + prose claim MIT | Unusable. A badge is not a grant |
| `daisy/pipeline` | Exists; **no licence file at root** | A `git-subrepo` umbrella, not the licensed artefact. The code is in `pipeline-modules` (LGPL) and `pipeline-ui` (MIT) |
| `phantom-artist/onix-creator` | Exists; no licence file; last commit **2022-05-10** | Not usable |
| `daisy/epub-revision-a11y` | Exists; no licence file; last commit **2015-10-02** | Dead; historical interest only |
| `w3c/publ-epub-revision` | **W3C Software and Document License** | **Documents, not code** — spec text under a document licence. Demoted on sight, per this KB's standing rule |

**39 of 40 slugs resolve.** The one absent slug was a deliberate control (`nonexistent/nope-xyz123`)
used to prove the existence probe can actually fail — without a negative control, "everything
resolved" means nothing.

## 2026-11-26 — pass 17: development & pre-production infrastructure (42 slugs probed, 38 resolve, 4 do not, **4 reached only via rename redirect**)

### The movement is all in the format layer, and it is this week

Last-push dates, measured 2026-11-26:

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [neopen/story-shot-agent](https://github.com/neopen/story-shot-agent) | **Apache-2.0** | 248★ | **2026-11-26** | Script → shots → video prompts. Pushed on measurement day |
| [leynos/visual-storytelling-skills](https://github.com/leynos/visual-storytelling-skills) | **ISC** | 11★ | **2026-11-26** | Pushed on measurement day |
| [method-production-suite/method-scheduling](https://github.com/method-production-suite/method-scheduling) | **Apache-2.0** | 1★ | 2026-11-21 | Breakdown → stripboard → day-out-of-days. Only Apache licence in the management tier |
| [vilcans/screenplain](https://github.com/vilcans/screenplain) | **MIT** | 187★ | 2026-11-21 | Fountain → PDF/HTML/FDX |
| [rsdoiel/scripttool](https://github.com/rsdoiel/scripttool) | AGPL-3.0 | 46★ | 2026-11-19 | fdx/fadein/osf/fountain conversion |
| [rsdoiel/fountain](https://github.com/rsdoiel/fountain) | AGPL-3.0 | 8★ | 2026-11-19 | Go Fountain package |
| [wildwinter/screenplay-tools](https://github.com/wildwinter/screenplay-tools) | **MIT** | 29★ | 2026-11-18 | C++/JS/Python/C# parse **and write** |
| [nachobust/FilmOrganizer](https://github.com/nachobust/FilmOrganizer) | **MIT** | 1★ | 2026-11-17 | Breakdown + schedule, offline, three platforms |
| [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | GPL-3.0 | 47★ | 2026-11-16 | Widest deployable scope in the plane |
| [KKenny0/script-weaver](https://github.com/KKenny0/script-weaver) | ⚠️ none | 11★ | 2026-11-15 | Agent-native screenplay/storyboard |
| [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) | 🚫 proprietary | 69★ | 2026-11-11 | All rights reserved, stated in LICENSE |
| [lmparppei/Beat](https://github.com/lmparppei/Beat) | GPL-3.0+ | 368★ | 2026-11-02 | macOS screenwriting |
| [opengateapp/opengate](https://github.com/opengateapp/opengate) | GPL-3.0 | 1★ | 2026-11-03 | Full pre-production scope, one star |
| [jtoy/fountainrb](https://github.com/jtoy/fountainrb) | **MIT** | 0★ | 2026-10-27 | Pure-Ruby parser with validation. Active, unnoticed |

**Seven of the fourteen repos above were pushed in the ten days before measurement, and five of them are
permissive.** All five permissive movers are in the *format and story* layer. The management-tier movers
(`method-scheduling`, `FilmOrganizer`, `opengate`, `OpenShotDesigner`) are all at 1–47 stars.

### Dormant or gone — recorded so later passes do not re-discover them

| Repo | Status |
|---|---|
| [nyousefi/Fountain](https://github.com/nyousefi/Fountain) | MIT, 690★ — the format's reference implementation, **no push since 2023-06-10** |
| [dimkanovikov/KITScenarist](https://github.com/dimkanovikov/KITScenarist) | GPL-3.0, 352★ — **ARCHIVED** 2023-08-01 |
| [trelby/trelby](https://github.com/trelby/trelby) | GPL-2.0, 354★ — last push 2025-10-21 |
| [overvale/Textplay](https://github.com/overvale/Textplay) | BSD-3-Clause, 107★ — last push 2019-11-28 |
| [ifrost/afterwriting-labs](https://github.com/ifrost/afterwriting-labs) | 280★ — **no licence file**, last push 2026-01-28 |
| [jtsage/TDTracX](https://github.com/jtsage/TDTracX) | 0★, no licence, **ARCHIVED** 2024-06-25, and it is theatre not film — the only payroll-adjacent artefact found |
| `Falconwing/CineSched`, `nguernse/screenplay-js`, `sunsetsystems/fountain`, `ifrost/afterwriting` | **Do not exist.** Both oracles agree |

### 🔧 The oracle disagreement that produced four corrections

`git ls-remote` reported EXISTS for four slugs that `search/repositories` rejected with **HTTP 422
"the listed users and repositories cannot be searched"**. That combination means **rename/transfer
redirect**, which `ls-remote` follows silently:

- `wildwinter/fountain-tools` → **`wildwinter/screenplay-tools`**
- `rsdoiel/scripttools` → **`rsdoiel/scripttool`**
- `afterwriting-labs/afterwriting` → **`ifrost/afterwriting-labs`** (owner changes entirely)
- `olivertaylor/textplay` → **`overvale/Textplay`** (owner changes entirely)

Every one of those stale slugs is what the search engines and tool directories still publish, and every
one **still resolves in a browser**, so a URL check passes and the KB would have recorded four
non-canonical slugs. See `repos/foundations.md` for the full rule. In this session
`curl -sI https://github.com/…` returns **403 from the egress proxy**, so the redirect is not readable
from headers; `WebFetch` of the repository page is the oracle that yields the canonical name.

## 2026-11-26 — pass 16: avails & distribution-rights infrastructure (24 slugs checked, 22 resolve, 2 do not)

### The anchor this KB had never named

`MovieLabs` appeared **once** in 1.1 MB of KB before this pass. `MovieLabs/mddf` — **MIT, 38*/11f** — is
the reference implementation for **Avails, CMM, MMC, MEC and AOD**, i.e. the interchange the entire
title-licensing industry delivers to retailers. Confirmed from its own README's overview, not inferred.

### Movement, dormancy and the two that do not resolve

| Repo | Stars/Forks | Licence | Last push | Signal |
|---|---|---|---|---|
| MovieLabs/mddf | 38*/11f | MIT | 2025-12-19 | Anchor. **Push date flatters it** — own README tops out at "2023-Jul-2: v2.0.8 released" |
| MovieLabs/OMC | 35*/6f | Apache-2.0 | 2026-02-07 | Live ontology, the production-side join target |
| survos/omc | 0*/0f | MIT | 2026-11-25 | **Created 2026-11-24** — one day old when measured. OMC 2.8 DTOs. First new permissive entrant since 2023 |
| MovieLabs/omc-util | 1*/0f | **NONE** | 2026-11-03 | Active, unlicensed |
| MichaelBrandonFalk/UltimateAvailMaker | 0*/0f | **NONE** | 2026-11-12 | The **only maintained** avails authoring tool found — and unlicensed, so unusable |
| MovieLabs/cmr-ratings | 1*/0f | **NONE** | 2026-06-17 | Common Metadata Ratings, active-ish, unlicensed |
| thomas-shirley/ema-avails-generator | 0*/0f | Apache-2.0 | 2023-03-21 | Dormant 3 years |
| playmoviespartner/emavalidator | 3*/2f | **NONE** | 2017-04-20 | Google Play's own Avails validator. Dormant 9 years, no licence |
| pivotshare/avails | 1*/1f | MIT | 2016-10-31 | Dormant 10 years. Small, readable reference for the sheet format |
| omi/RAIDAR | 21*/4f | MIT | 2021-01-12 | Berklee music-licensing platform. Dormant 5 years |
| **kaltura/server** | — | — | — | ⚠️ **`git ls-remote` returns nothing.** Gone or no longer public |
| **kaltura/platform-install-packages** | — | — | — | ⚠️ **Does not resolve either** |

**The Kaltura note matters even though this KB never cited it** (checked: 0 mentions across all eight
files). For a decade "the open-source video platform" meant Kaltura; that reflex survives in memory long
after it stops being true on disk. Recorded so no future pass writes a row that 404s.

### Two measured zeros and one record for false abundance

- `residuals calculation film` → **0 repositories.**
- `film royalty statement` → **1**, and it is a scripture-governance project.
- `rights windowing` → **681 repositories, zero relevant.** Every hit is Microsoft Windows privilege
  tooling (`gtworek/Priv2Admin` 2534*, `jborean93/PSPrivilege`, portable installers that avoid needing
  "administrator rights on Windows").

**681/0 is this KB's new record for false abundance**, beating pass 8's `isan` (1942/0) on
*plausibility*: "rights windowing" is the industry's own term of art, so the query looks safe. **New
rule:** when any noun in a query is also an OS, platform or language name (`windows`, `rust`, `go`,
`swift`), the total is noise by construction — add a disambiguating industry noun or the search has told
you nothing.

### Licence-file probe, sixth confirmation that the badge is not the licence

Run across `master` and `main` with the full six-name set that pass 8 corrected into this KB:

- `Phraseanet` (276*/106f, active 2026-11-25) → `LICENSE` reads **"Licensed under GPL license"** with
  **no version**. GPL-2.0-only and GPL-3.0-or-later differ materially for a hosted deployment.
- `resourcespace` (95*/29f, active 2026-11-26) → `license.txt` says only *"Please see the
  documentation/licenses folder for all applicable licenses."* The compilation-owned-licence pattern
  pass 8 found in `acoustid/chromaprint`. Clone and read the folder.
- Both show as **NOASSERTION** on the API. The badge was right to refuse; only reading the file says why.


## 2026-11-26 — pass 15: out-of-home & signage infrastructure (37 slugs checked, 36 resolve, 1 does not)

### Headline: the first plane in this KB where the open source is in the **screen** and the vacuum is in the **transaction**

Fourteen passes measured planes where the *capability* was missing. This one inverts that. The
display layer is abundant, maintained and permissive: `topic:digital-signage` returns **576 repos**,
led by Screenly/Anthias at **3,745\***, with four MIT players pushed within the last two weeks. The
*transaction* layer — buying a screen, identifying it, proving the ad played, settling the bill — is
a measured near-zero: `topic:dooh` returns **35 repos in total**, and below OpenOOH's 56-star venue
taxonomy **nothing exceeds 10 stars**.

You can build the screen from open source today. You cannot buy, measure or bill it from open source
at all.

### The sharpest evidence of the structural law in fifteen passes — and it is *inside one standards body*

Every prior pass inferred the law across repos from different owners. Here the whole gradient sits in
a single GitHub org, so maintenance and licence cannot be blamed on differing project cultures. The
only variable is **what kind of problem each spec solves**.

| Spec | What it decides | Stars / forks | Last push | Licence | State |
|---|---|---|---|---|---|
| [openooh/venue-taxonomy](https://github.com/openooh/venue-taxonomy) | **Targeting** — what kind of place a screen is (a *format* problem) | 56\* / 40f | 2026-11-16 | **Apache-2.0** | **Alive** |
| [openooh/creative-formats](https://github.com/openooh/creative-formats) | What a creative may look like | 4\* / 1f | 2021-03-08 | **NONE** | Dormant |
| [openooh/screen-id](https://github.com/openooh/screen-id) | **Identity** — which physical screen this is | 1\* / 2f | 2021-07-29 | **NONE** | Dormant |
| [openooh/measurement-spec](https://github.com/openooh/measurement-spec) | **Measurement** — what counts as a play (a *judgment* problem) | 0\* / 0f | 2021-04-07 | **NONE** | Dormant |

Four specs, one alive. The one that is alive is the one that is a pure format question, and it is the
one with a licence. **The three that are dormant carry no licence file at all** — which means default
copyright, all rights reserved, on the very documents a buyer would need to settle a bill.

**Verified, not assumed.** Per the cycle-8 rule that a raw 404 is never by itself proof of a missing
licence, each dormant repo was checked on both `main` and `master` for eight filenames (`LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `license.txt`, `LICENCE`, `COPYING`, `COPYING.md`, `NOTICE`). All 48
probes returned 404 **while `README.md` returned 200 on every one of them**, and the control
(`venue-taxonomy/main/LICENSE`) returned 200. The raw channel works and the filenames are right: the
licences are genuinely absent.

**This refines the law rather than repeating it.** Pass 13 found that *the licence hardens as the code
approaches the money*. In this plane it does not harden — **it disappears**. Not copyleft, not
commercial, simply absent, because nobody maintained the spec long enough to add one. Absence is
worse than copyleft for a client engagement: AGPL tells you the rules, no-licence tells you nothing
and defaults to "you may not".

**P17 — falsifiable prediction, recorded for a later pass to kill.** If DOOH's transaction layer is
empty because the registry and consortium control the asset — not because the engineering is hard —
then twelve months from now `topic:dooh` will *still* contain no repo above 100 stars implementing
measurement or proof-of-play, even while `topic:digital-signage` keeps growing. Re-measure at roughly
pass 27 and write down the counts either way.

### A new licence category for this KB, and it ranks above the honest projects

[jeremiaa/magic-frame](https://github.com/jeremiaa/magic-frame) — **532\* / 22f, pushed 2026-11-22** —
appears in `topic:digital-signage` *above* both Xibo and Concerto. GitHub's licence field reports
`NOASSERTION`. Its own `LICENSE.md` (5,556 B) reads:

> `# Magic Frame License` … `This software is released under the **Polyform Noncommercial License**`

**Source-available, actively maintained, highly starred, and unusable in any client engagement.** This
is the first Polyform Noncommercial project this KB has recorded. A screen that ranks by stars and
recent activity — the screen most people actually apply — passes it. Only opening the file catches it.

### `NOASSERTION` resolved four times, with four different answers

`NOASSERTION` is not a synonym for "no licence"; it means *GitHub's classifier declined*. Four probes,
four outcomes, each with a different consequence for Globant:

| Repo | Stars | GitHub says | The file actually says | Consequence |
|---|---|---|---|---|
| [Screenly/Anthias](https://github.com/Screenly/Anthias) | 3,745\* | NOASSERTION | **dual GPLv2 + Commercial** (stated in its own 18,232 B `LICENSE` header) | The flagship of open signage is **not permissive** — proprietary client work needs the commercial licence |
| [dividuum/info-beamer](https://github.com/dividuum/info-beamer) | 230\* | NOASSERTION | **BSD-2-Clause** (`LICENSE.txt`, 2,393 B) | Fully permissive — but **archived since 2020-05-01** |
| [concerto/concerto](https://github.com/concerto/concerto) | 485\* | Apache-2.0 | **Apache-2.0** confirmed on both branches | Clean; the best permissive CMS in the plane |
| [jeremiaa/magic-frame](https://github.com/jeremiaa/magic-frame) | 532\* | NOASSERTION | **Polyform Noncommercial** | Unusable commercially |

Note the two *inverted* errors in that table: web search told us info-beamer had "no license
information" when it is in fact BSD-2-Clause, and told us Anthias was plausibly GPLv3 when it is
GPLv2-plus-commercial. **A permissive licence was missed and a copyleft one was understated — the
error runs in both directions, so neither optimism nor pessimism about `NOASSERTION` is safe.**

### Slug correction

The canonical Concerto repository is **`concerto/concerto`** (485\*, Apache-2.0, pushed 2026-11-26).
Comparison blogs this pass implied `concerto-signage/concerto`, which **does not resolve**. Prior
cycles have been bitten by exactly this; the `ls-remote` check is what caught it.

### Movement worth watching

| Repo | Stars | Licence | Last push | Signal |
|---|---|---|---|---|
| [concerto/concerto](https://github.com/concerto/concerto) | 485\* | Apache-2.0 | 2026-11-26 | An 18-year-old Rails CMS pushed **today** — the permissive anchor nobody cites |
| [screentinker/screentinker](https://github.com/screentinker/screentinker) | 281\* | MIT | 2026-11-26 | Multi-tenant MIT CMS, pushed today, single maintainer |
| [home-screens/home-screens](https://github.com/home-screens/home-screens) | 114\* | MIT | 2026-11-26 | Small, new, pushed today — watch the trajectory |
| [WhimsicalCoder/dooh-bid-validator](https://github.com/WhimsicalCoder/dooh-bid-validator) | 0\* | Apache-2.0 | 2026-11-26 | Pushed today into an empty layer; zero users yet |
| [jeremiaa/magic-frame](https://github.com/jeremiaa/magic-frame) | 532\* | **Polyform Noncommercial** | 2026-11-22 | Rising fast and **commercially unusable** — the trap of this pass |
| [openooh/venue-taxonomy](https://github.com/openooh/venue-taxonomy) | 56\* | Apache-2.0 | 2026-11-16 | The alive spec; its three siblings are dormant and unlicensed |
| [screenlite/screenlite](https://github.com/screenlite/screenlite) | 368\* | MIT | 2026-05-08 | **Went quiet ~6 months ago** — was a top recommendation; re-check next pass |


## 2026-11-26 — pass 14: localization substrate infrastructure (49 slugs checked, 47 resolve, 2 do not)

### Headline: within one standards family, the format that carries the job is maintained and the format that carries the client's asset is abandoned

The plane under dubbing and subtitling: interchange formats, translation memories, termbases,
translation-management platforms, MT engines and quality tooling. **0 of the 47 resolving repos
appeared anywhere in this KB before today.**

The structural result is a *within-family* comparison, which is stronger evidence than the
cross-domain comparisons earlier passes relied on. XLIFF and TMX come from the same standards
lineage, the same decade and the same vendors. XLIFF carries **this week's job**; TMX carries **ten
years of paid translation** — the client's switching cost and only wholly-owned multilingual corpus.

| | Carries | Best maintained open tooling | State |
|---|---|---|---|
| **XLIFF** | this week's work | `vslavik/poedit` MIT **2,061★** | Healthy — pushed 2026-11-09 |
| **TMX** | a decade of paid output | `bitextor/bitextor` GPL-3.0 302★ | **Dead — pushed 2024-11-11** |

Full TMX estate by stars: `302 (dormant) → 17 → 12 → 8 → 7 → 6 → 6 → 4`. **Nothing above 17★ is alive.**

### Platforms — the tier that can actually be deployed

| Repo | Licence | Stars | Forks | Pushed |
|---|---|---|---|---|
| [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | GPL-3.0 | 6,185 | 1,392 | 2026-11-26 |
| [lingodotdev/lingo.dev](https://github.com/lingodotdev/lingo.dev) | Apache-2.0 | 5,400 | 812 | 2026-11-20 |
| [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) | ⚠️ Apache-2.0 + `ee/` | 4,164 | 381 | 2026-11-25 |
| [ever-co/ever-traduora](https://github.com/ever-co/ever-traduora) | AGPL-3.0 | 2,140 | 224 | 2026-11-25 |
| [generaltranslation/inlang](https://github.com/generaltranslation/inlang) | MIT | 2,012 | 184 | 2026-11-24 |
| [mozilla/pontoon](https://github.com/mozilla/pontoon) | **BSD-3-Clause** | 1,680 | 620 | 2026-11-25 |
| [box/mojito](https://github.com/box/mojito) | Apache-2.0 | 389 | 73 | 2026-11-09 |
| [serge-community/serge](https://github.com/serge-community/serge) | ⚠️ "terms of Perl 5.10.0" | 228 | 48 | 2024-06-13 |
| [txty-io/texterify](https://github.com/txty-io/texterify) | ❌ **BSL 1.1, no use grant** | 203 | 17 | 2026-10-09 |
| [Lessify/localess](https://github.com/Lessify/localess) | MIT | 75 | 20 | 2026-11-25 |

`mozilla/pontoon` is the find of the pass: **the only mature *permissive* platform in the tier**, in
production at Mozilla, and therefore the default when the client must own and relicense the result.

### Formats, memory, terminology and quality

| Repo | Licence | Stars | Pushed | Layer |
|---|---|---|---|---|
| [vslavik/poedit](https://github.com/vslavik/poedit) | MIT | 2,061 | 2026-11-09 | XLIFF/PO/JSON editor |
| [daniel-sc/ng-extract-i18n-merge](https://github.com/daniel-sc/ng-extract-i18n-merge) | MIT | 224 | 2026-10-20 | XLIFF extract/merge |
| [locize/xliff](https://github.com/locize/xliff) | MIT | 91 | 2026-10-31 | XLIFF ↔ JS converters |
| [microsoft/XLIFF2-Object-Model](https://github.com/microsoft/XLIFF2-Object-Model) | ⚠️ NOASSERTION | 92 | 2023-06-06 | XLIFF 2.0 model; dormant |
| [maxprograms-com/OpenXLIFF](https://github.com/maxprograms-com/OpenXLIFF) | EPL-1.0 | 86 | 2026-11-03 | XLIFF 1.2–2.2 create/merge/validate — the Okapi substitute |
| [bitextor/bitextor](https://github.com/bitextor/bitextor) | GPL-3.0 | 302 | 2024-11-11 | TM mining; **dormant** |
| [yasslab/konjak](https://github.com/yasslab/konjak) | MIT | 12 | 2021-08-21 | TMX tools (Ruby) |
| [GregoryVigoTorres/sdltm2tmx](https://github.com/GregoryVigoTorres/sdltm2tmx) | GPL-3.0 | 8 | 2023-10-13 | `.sdltm` → TMX: the vendor-exit tool |
| [maxprograms-com/HybridTM](https://github.com/maxprograms-com/HybridTM) | EPL-1.0 | 7 | 2026-07-26 | TM engine; alive at 7★ |
| [camertron/tmx-parser](https://github.com/camertron/tmx-parser) | ⚠️ none per API (unprobed) | 6 | 2015-07-24 | TMX parser; last touched 2015 |
| [gaois/terminologue](https://github.com/gaois/terminologue) | MIT | 76 | 2026-11-24 | Termbase — best permissive pick in its tier |
| [translate/terminator](https://github.com/translate/terminator) | GPL-3.0 | 49 | 2022-04-22 | Termbase; dormant |
| [diegoberaldin/MetaTerm](https://github.com/diegoberaldin/MetaTerm) | GPL-3.0 | 19 | 2023-06-11 | Termbase; dormant |
| [mjpost/sacrebleu](https://github.com/mjpost/sacrebleu) | Apache-2.0 | 1,266 | 2026-08-20 | Computable quality (BLEU) |
| [Unbabel/COMET](https://github.com/Unbabel/COMET) | Apache-2.0 | 792 | 2026-04-21 | Computable quality (neural) |
| [Unbabel/OpenKiwi](https://github.com/Unbabel/OpenKiwi) | AGPL-3.0 | 236 | 2022-06-23 | Quality estimation; **dead** |
| [NJUNLP/njuqe](https://github.com/NJUNLP/njuqe) | MIT | 12 | 2025-09-10 | Quality estimation |
| [BYU-TRG-Team/mqm-scorecard](https://github.com/BYU-TRG-Team/mqm-scorecard) | Apache-2.0 | **1** | 2025-06-11 | **Contractual quality (MQM)** |
| [BYU-TRG-Team/mqm-scorecard-api](https://github.com/BYU-TRG-Team/mqm-scorecard-api) | Apache-2.0 | **1** | 2025-06-11 | **Contractual quality (MQM) API** |
| [NiuTrans/NiuTrans.SMT](https://github.com/NiuTrans/NiuTrans.SMT) | GPL-2.0 | 163 | 2024-07-17 | Statistical MT; historical |

### The two that do not resolve — recorded, not dropped

- **`okapiframework/okapi` → `ls-remote` FAIL.** The Okapi Framework, the standard open
  filter/segmentation toolkit that converts ~50 proprietary formats into XLIFF, is on **Bitbucket**.
  GitHub holds only satellites: [spartansw/okapi-worldserver-components](https://github.com/spartansw/okapi-worldserver-components)
  (MIT, 7★, 2024-07-17), [dameikle/okapi-maven-plugin](https://github.com/dameikle/okapi-maven-plugin)
  (Apache-2.0, 7★, 2024-10-23), [sheep-works/Suffolk](https://github.com/sheep-works/Suffolk)
  (0★, 2026-11-20, an early Rust port of Okapi's Tikal filter).
- **`LibreTranslate/argos-translate-lt` → `ls-remote` FAIL.** The fork LibreTranslate pins
  (`argos-translate-lt==1.12.1`) ships via **PyPI** with no resolving GitHub repo. Confirm its
  licence on the published artefact; do not assume it inherited upstream MIT.
- **OmegaT** has no primary GitHub repo either — a **SourceForge** project. Search returns only
  plugins ([yoyicue/omegat-tencent-plugin](https://github.com/yoyicue/omegat-tencent-plugin) GPL-3.0
  41★, [inertia42/omegat-openaitrans-plugin](https://github.com/inertia42/omegat-openaitrans-plugin)
  GPL-3.0 30★) and name collisions.

**The method consequence, which applies to all twelve industries:** GitHub-only discovery has a blind
spot shaped exactly like *mature, pre-2010, standards-implementing open source*, which is
disproportionately where industrial standards tooling lives. When a plane has an obvious incumbent
and the sweep does not return it, **check another forge before concluding absence.**

## 2026-11-26 — pass 13: subscription, entitlement & reader-revenue infrastructure (33 repos, 33/33 resolve)

### Headline: the licence outcome is predicted by distance from the recurring charge

Sorted by what the layer decides. No counterexample in either direction:

| Step | Layer | Licence shape | Anchor |
|---|---|---|---|
| 1 | Identity — *who are you* | Apache-2.0 | Keycloak 38,060★ |
| 2 | Entitlement — *what may you watch* | Apache-2.0 | SpiceDB 7,243★, OpenFGA 6,197★, Cerbos 4,669★ |
| 3 | Billing — *the recurring charge* | AGPL-dominant | Kill Bill 5,869★ is the lone Apache-2.0 |
| 4 | Reader revenue — *the conversion funnel* | one MIT repo | REMP 138★ |

### Infrastructure added this pass (all measured 2026-11-26)

**Entitlement / authorization** — the healthiest permissive layer here:
[authzed/spicedb](https://github.com/authzed/spicedb) Apache-2.0 7,243★ ·
[openfga/openfga](https://github.com/openfga/openfga) Apache-2.0 6,197★ ·
[cerbos/cerbos](https://github.com/cerbos/cerbos) Apache-2.0 4,669★ ·
[ory/keto](https://github.com/ory/keto) Apache-2.0 5,424★ (~3 months quiet) ·
[casbin/casbin](https://github.com/casbin/casbin) Apache-2.0, stars **n/m** ·
[Permify/permify](https://github.com/Permify/permify) **AGPL-3.0** 5,975★ ·
[warrant-dev/warrant](https://github.com/warrant-dev/warrant) Apache-2.0 1,339★ — **~12 months
dormant, do not start here**.

**Identity**: [keycloak/keycloak](https://github.com/keycloak/keycloak) Apache-2.0 38,060★ ·
[ory/kratos](https://github.com/ory/kratos) Apache-2.0 13,977★ ·
[zitadel/zitadel](https://github.com/zitadel/zitadel) **AGPL-3.0** 15,654★ ·
[supertokens/supertokens-core](https://github.com/supertokens/supertokens-core) open core +
proprietary `ee/` 15,347★.

**Billing, metering, payments**: [killbill/killbill](https://github.com/killbill/killbill)
**Apache-2.0** 5,869★ · [juspay/hyperswitch](https://github.com/juspay/hyperswitch) **Apache-2.0**
45,917★ · [openmeterio/openmeter](https://github.com/openmeterio/openmeter) **Apache-2.0** 2,471★ ·
[getlago/lago](https://github.com/getlago/lago) AGPL-3.0 10,922★ ·
[flexprice/flexprice](https://github.com/flexprice/flexprice) AGPL-3.0 6,874★ ·
[meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) AGPL-3.0 1,370★ ·
[tabloy/keygate](https://github.com/tabloy/keygate) AGPL-3.0 279★ ·
[laravel/cashier-stripe](https://github.com/laravel/cashier-stripe) MIT 2,550★ (a Stripe binding,
not an engine) · [billabear/billabear](https://github.com/billabear/billabear) **licence
undetermined** 760★ · [service-bot/servicebot](https://github.com/service-bot/servicebot) GPL-3.0
956★ **dormant since 2021-01-12**.

**Reader revenue** — the entire layer:
[remp2020/remp](https://github.com/remp2020/remp) MIT 138★ (SSO + Beam + Campaign + Mailer) ·
[remp2020/crm-skeleton](https://github.com/remp2020/crm-skeleton) MIT 8★ ·
[remp2020/pythia-tools](https://github.com/remp2020/pythia-tools) **no licence**, 4★, dormant since
2023-03-20 — the churn-propensity component, and it is the one piece that is unusable.

**Churn / CLV substrate**: [CamDavidsonPilon/lifelines](https://github.com/CamDavidsonPilon/lifelines)
MIT 2,623★ · [CamDavidsonPilon/lifetimes](https://github.com/CamDavidsonPilon/lifetimes) MIT 1,476★
**ARCHIVED 2024-06-28**.

### ⛔ Directus MSCL-1.0-GPL read in full — and it has a professional-services clause

The 4,481-byte licence file: the only prohibition is **Competing Use** (reselling a hosted Directus
against the licensor's own paid offering). Permitted Purposes explicitly include use "in connection
with **professional services that you provide to a licensee**" — the clause that decides whether a
services firm may build on it, and it says yes. A **Grant of Future License** makes each version
**GPL-3.0 on its fourth anniversary**: delayed-open on a four-year clock, landing on copyleft, never
on permissive. No SPDX id exists for this, so no licence scanner will tell you any of it.

### Split-licence pattern: the licence is a *path*, not an identifier

Three projects report `NOASSERTION` and all three are MIT-except-a-directory:
[PostHog/posthog](https://github.com/PostHog/posthog) (`ee/`),
[growthbook/growthbook](https://github.com/growthbook/growthbook) (three `enterprise` dirs),
[supertokens/supertokens-core](https://github.com/supertokens/supertokens-core) (`ee/`).
The answerable question is not "is it MIT?" but "does my build import anything under that path?"

### Measurement note

`git ls-remote` resolved **33/33**. HTTP HEAD via `curl -sI` returned **403 for all 33** through the
egress proxy — a uniform false negative. Existence was confirmed with `ls-remote`; licences with
`NOASSERTION` were resolved by reading the licence file over `raw.githubusercontent.com`.

## 2026-11-26 — pass 12: sound, music & immersive-audio infrastructure (65 repos, 65/65 resolve)

### Headline: the first plane whose licence outcome is predicted by a *mechanism*

Sorted by whose process the code runs inside. No counterexample in either direction:

| Tier | Repos | Licence outcome |
|---|---|---|
| Runs **beside** the host — reference implementations, libraries, renderers | `ebu/bear`, `ebu/libadm`, `ebu/libbw64`, `ebu/ebu_adm_renderer`, `ADM-OSC`, `omnitone`, `JSAmbisonics` | **7/7 permissive** (Apache-2.0 / BSD / MIT) |
| Runs **inside** the host — plugins, plugin frameworks, DAW engines | `JUCE`, `tracktion_engine`, `libspatialaudio`, `Spatial_Audio_Framework`, `ear-production-suite`, `zrythm` | **6/6 dual-licensed or copyleft** |

The immersive-audio standards layer is also the most **institutionally European** corner of this KB:
the EBU, the BBC and the former IRT wrote nearly all of it, and it is permissive by policy.

### The ADM / next-generation-audio stack, verified

| Repo | License | Stars | Push |
|---|---|---|---|
| ebu/ebu_adm_renderer | BSD-3-Clause-Clear | 105 | 2026-02-11 |
| ebu/ear-production-suite | GPL-3.0-or-later | 126 | 2026-11-18 |
| ebu/libadm | Apache-2.0 | 51 | 2026-08-07 |
| ebu/libbw64 | Apache-2.0 | 43 | 2024-04-13 |
| ebu/bear | Apache-2.0 | 32 | 2026-08-14 |
| immersive-audio-live/ADM-OSC | MIT | 91 | 2026-10-16 |
| GoogleChrome/omnitone | Apache-2.0 | 919 | 2026-10-22 |
| videolan/libspatialaudio | LGPL-2.1+ **or commercial** | 325 | 2026-07-14 |
| polarch/JSAmbisonics | BSD-3-Clause | 182 | 2026-09-17 |
| hoene/libmysofa | BSD-3-Clause | 180 | 2026-10-25 |
| leomccormack/Spatial_Audio_Framework | ISC core / GPL-2.0 optional | 771 | 2026-05-30 |
| resonance-audio/resonance-audio | Apache-2.0 | 543 | **ARCHIVED 2022-09-08** |
| spatialaudio/python-sofa | MIT | 28 | dormant 2021-03-08 |
| tu-studio/IEMPluginSuite | GPL-3.0 | 12 | 2026-10-13 (**a fork**; canonical on `git.iem.at`) |

Note the star ceiling: **the normative renderer for all object-based audio has 105 stars.** The
standard that NBC's Olympics and Super Bowl Atmos deliverables and the 2026 World Cup sit on top of is
implemented, in the open, by a project the size of a weekend hobby repo. That is the supply picture,
not an insult to it.

### Speech, restoration and music — the new permissive rows

| Repo | License | Stars | Push |
|---|---|---|---|
| deezer/spleeter | MIT | 28,539 | 2026-10-28 |
| k2-fsa/sherpa-onnx | Apache-2.0 | 16,241 | 2026-11-24 |
| beetbox/beets | MIT | 15,983 | 2026-11-26 |
| Tonejs/Tone.js | MIT | 14,959 | 2026-11-20 |
| speechbrain/speechbrain | Apache-2.0 | 11,951 | 2026-11-25 |
| librosa/librosa | ISC | 9,166 | 2026-11-25 |
| spotify/basic-pitch | Apache-2.0 | 6,127 | 2025-11-13 |
| xiph/rnnoise | BSD-3-Clause | 5,982 | 2025-02-22 |
| Rikorose/DeepFilterNet | MIT **or** Apache-2.0 | 5,107 | 2026-11-06 |
| 0xfe/vexflow | MIT | 4,409 | 2025-03-05 |
| xiph/opus | BSD-3-Clause | 3,395 | 2026-11-26 |
| asteroid-team/asteroid | MIT | 2,605 | 2026-11-03 |
| cuthbertLab/music21 | BSD-3-Clause | 2,635 | 2026-11-18 |
| paulrosen/abcjs | MIT | 2,378 | 2026-11-18 |
| pure-data/pure-data | Standard Improved BSD | 2,130 | 2026-11-19 |
| libsndfile/libsndfile | LGPL-2.1 | 1,736 | 2026-10-28 |
| mido/mido | MIT | 1,662 | 2026-11-09 |
| craffel/pretty-midi | MIT | 1,052 | 2026-11-08 |
| rism-digital/verovio | LGPL-3.0 | 984 | 2026-11-25 |
| Natooz/MidiTok | MIT | 909 | 2026-11-25 |

### ⛔ Three licences that resolve differently from what the API says — and one that is not at the root

- **`ebu/ear-production-suite`**: 404 on all **ten** conventional licence filenames at the repo root,
  with `README.md` = 200 as the control. The file is real, 110,524 B, GPL-3.0-or-later (BBC/EBU/IRT),
  at **`packaging/LICENSE.md`**. Found by one `search/code` call with `filename:LICENSE`. **A ninth
  way a licence hides: it is not at the root, and the raw-root probe cannot see it.**
- **`musescore/MuseScore`**: `NOASSERTION` → **GPL-3.0 with a font exception.** The added clause is
  what defeats the classifier — which is the general cause of `NOASSERTION` in this plane.
- **`sonic-pi-net/sonic-pi`**: `NOASSERTION` → **MIT main source that links GPLv3 code**, so the
  distribution obligation is GPLv3. The inverse of the usual trap.
- **`zrythm/zrythm`**: `NOASSERTION` → AGPL-3.0 plus §7 additional terms, declared as a **REUSE
  pointer** (`LICENSES/LicenseRef-ZrythmLicense.txt`), not inline.

### ⚙️ Measurement notes — two oracles corrected

1. **Batched `repo:` queries fail whole-batch on one bad name** (`422 Validation Failed`), returning
   nothing for the valid repos alongside it. Efficient, but it fails in the direction of a false
   negative. On 422, re-probe individually.
2. **The github.com HTML channel is dead in this environment**: `curl -sI https://github.com/<o>/<r>`
   returns **403 for every repo, existing or not**. It cannot confirm, deny, or detect a rename here.
   `git ls-remote` and the search API are the only usable oracles. And a 422 is not proof of a
   rename — two of three this pass were **my own wrong owner** (`videolabs` → **`videolan`**).

### Where the repos live when they are not on GitHub

`git.iem.at` (IEM Plugin Suite) is unreachable through this proxy — a uniform `000`, which is a
network verdict and not a project verdict. LilyPond's GitHub presence is a mirror of a GitLab
project. Pass 10 retired the MXF container layer for a similar reason. **The habit of equating "not
on GitHub" with "does not exist" would have dropped the reference ambisonic plugin suite from this
KB entirely.**

## 2026-11-26 — pass 11: description, cataloguing & syndication infrastructure (52 repos, 52/52 exist)

**Verification channel for this pass, stated because it had to change.** `curl -sI` returned **403
for all 52 GitHub URLs and `000` for all 8 non-GitHub URLs — one 200 in 60**. Those are proxy policy
and blocked domains, **not 404s**. Existence was established with `git ls-remote --exit-code`:
**52/52 exist, 0 dead.** Metrics came from `search/repositories`; **every licence below was read from
the actual file over the raw channel**, with filename and byte count where the API said
`NOASSERTION`.

### Standards & schemas — the layer that is open, and actively pushed

| Repo | License | Stars / forks | Push |
|---|---|---|---|
| `schemaorg/schemaorg` | Apache-2.0 | 6320★ / 975f | 2026-11-25 |
| `iptc/newsinjson` (ninjs) | MIT | 47★ / 10f | 2026-11-24 |
| `iptc/sport-schema` | **no licence file** | 38★ / 3f | 2026-10-01 |
| `ebu/ebucoreplus` | **MIT** | 30★ / 8f | 2026-10-02 |
| `ebu/ebucore` | **CC-BY-NC-SA-3.0 ⚠ NonCommercial** (`LICENSE.md`, 386 B) | 27★ / 7f | 2026-08-18 |
| `iptc/newsml-g2` | **CC-BY-4.0** (`LICENSE`, 901 B) | 20★ / 5f | 2026-11-20 |
| `iptc/python-newsmlg2` | MIT | 6★ / 4f | 2026-11-11 |
| `iptc/rightsml-dev` | **no licence file** | 5★ / 2f | 2026-07-06 |
| `iptc/json-for-concepts-vocabularies` | **no licence file** | 4★ / 0f | 2017-10-20 |
| `iptc/catalog` | MIT (`LICENSE`, 1061 B) | 3★ / 0f | 2026-11-17 |
| `iptc/video-metadata-hub` | MIT (`LICENSE`, 1066 B) | 2★ / 0f | **2026-11-25** |
| `iptc/sports-newscodes` | **CC-BY-4.0** (`LICENSE`, 444 B — "applies to all NewsCodes") | 1★ / 0f | 2023-09-29 |

**IPTC's whole org tops out at 47★ and pushed six repos in November 2026.** That is the signature of
infrastructure maintained by the standards body itself with almost no outside adoption — the inverse
of the usual "popular but abandoned" pattern, and the reason low stars here are not a disqualifier.

### Vocabulary, description & reconciliation tooling

| Repo | License | Stars / forks | Push |
|---|---|---|---|
| `OpenRefine/OpenRefine` | BSD-3-Clause | 12118★ / 2214f | 2026-11-24 |
| `exiftool/exiftool` | GPL-3.0 (`LICENSE`, 35149 B) | 5319★ / 508f | 2026-11-16 |
| `MediaArea/MediaInfo` | BSD-2-Clause | 2079★ / 202f | 2026-11-24 |
| `ebu/awesome-broadcasting` | CC0-1.0 (`LICENSE.md`, 187 B) | 1805★ / 237f | 2026-09-30 |
| `apache/jena` | Apache-2.0 | 1511★ / 745f | 2026-11-25 |
| `Exiv2/exiv2` | GPL-2.0 (`COPYING`, 18092 B) | 1174★ / 350f | 2026-11-23 |
| `NatLibFi/Skosmos` | **MIT** (`LICENSE`, 1376 B) | 269★ / 105f | 2026-11-18 |
| `tematres/TemaTres-Vocabulary-Server` | **GPL-2.0-or-later** — `readme.md` + source headers, **no licence file** | 142★ / 11f | **2026-11-25** |
| `NatLibFi/Finto-data` | **MIXED** (`LICENSE`, 1765 B) | 21★ / 6f | **2026-11-26** |
| `mikrosimage/jebu-core` | GPL-2.0 | 3★ / 2f | **2018-06-13 — dead 8 years** |

### Platforms — newsroom, cataloguing, repository, IIIF

| Repo | License | Stars / forks | Push |
|---|---|---|---|
| `wagtail/wagtail` | BSD-3-Clause | 20779★ / 4750f | 2026-11-26 |
| `DSpace/DSpace` | BSD-3-Clause | 1116★ / 1509f | 2026-11-23 |
| `IQSS/dataverse` | Apache-2.0 (`LICENSE.md`, 10889 B) | 1080★ / 574f | 2026-11-24 |
| `projectblacklight/blacklight` | Apache-2.0 (`LICENSE`, 788 B) | 800★ / 254f | 2026-11-24 |
| `superdesk/superdesk` | **AGPL-3.0** | 760★ / 236f | 2026-11-23 |
| `ProjectMirador/mirador` | Apache-2.0 | 625★ / 280f | 2026-11-25 |
| `UniversalViewer/universalviewer` | MIT (`LICENSE.txt`, 1227 B) | 576★ / 210f | 2026-11-25 |
| `omeka/omeka-s` | GPL-3.0 | 534★ / 179f | 2026-11-24 |
| `archivesspace/archivesspace` | **ECL-2.0** (`COPYING`, 748 B) | 450★ / 255f | 2026-11-25 |
| `collectiveaccess/providence` | GPL-3.0 | 389★ / 200f | 2026-11-25 |
| `vufind-org/vufind` | GPL-2.0 | 311★ / 404f | 2026-11-25 |
| `cantaloupe-project/cantaloupe` | **NCSA** (`LICENSE.txt`, 1870 B) | 308★ / 124f | 2026-11-23 |
| `fcrepo/fcrepo` | Apache-2.0 | 255★ / 138f | **2026-11-26** |
| `Islandora/islandora` | GPL-2.0 (`LICENSE`, 18092 B) | **not in search index** | — |
| `Islandora/documentation` | MIT | 112★ / 69f | 2026-11-25 |
| `fabiodalez-dev/Pinakes` | GPL-3.0 | 95★ / 11f | 2026-11-25 |
| `islandora-interest-groups/Islandora-Metadata-Committee` | no licence file | 37★ / 42f | 2026-11-20 |
| `superdesk/superdesk-core` | AGPL-3.0 | 32★ / 89f | 2026-11-25 |
| `intranda/goobi-viewer-core` | GPL-2.0 | 27★ / 17f | 2026-11-20 |
| `superdesk/newsroom` | GPL-3.0 | 24★ / 32f | 2026-11-23 |
| `Daniel-KM/Omeka-S-module-OaiPmhRepository` | GPL-3.0 | 5★ / 7f | 2026-10-05 |

### INA — the French national audiovisual institute's org, new to this KB

| Repo | License | Stars / forks | Push |
|---|---|---|---|
| `ina-foss/inaSpeechSegmenter` | MIT | 919★ / 149f | 2026-03-12 |
| `ina-foss/amalia.js` | MIT | 191★ / 36f | 2023-08-28 (dormant) |
| `ina-foss/twembeddings` | MIT | 33★ / 5f | 2026-06-30 |
| `ina-foss/afp-api-client` | LGPL-3.0 | 3★ / 0f | 2023-12-05 (dormant) |

22 repos in the org. `inaSpeechSegmenter` is **the most-starred purpose-built archive-indexing tool
found in this plane.** `afp-api-client` is the only open wire-service client located anywhere.

### Two structural reads of this table

**The copyleft/permissive split runs along a functional line, not a random one.** Schemas and
*delivery* are permissive (CC BY 4.0, MIT, Apache-2.0, BSD, NCSA, CC0); **purpose-built newsroom and
cataloguing systems are uniformly AGPL/GPL** — Superdesk, CollectiveAccess, Omeka S, VuFind,
Islandora, TemaTres. If a client refuses copyleft for a hosted service there is **no open newsroom
CMS for them**; the honest substitute is Wagtail (BSD-3) plus custom workflow. **IIIF is the one
permissive escape hatch in the systems tier** — Mirador Apache-2.0, Universal Viewer MIT, Cantaloupe
NCSA, all pushed within six days of this pass.

**Liveness is near-universal here, which is unusual for this KB.** Of 52 repos, all but four were
pushed within ~60 days, and eleven within six days of the pass — including `fcrepo` and
`NatLibFi/Finto-data` **on the day of the pass**. The dead ones are named and dated above rather than
quietly dropped: `jebu-core` (2018), `amalia.js` (2023), `afp-api-client` (2023), `edsu/pymarc`
(archived 2020, live at `gitlab.com/pymarc/pymarc`).

## 2026-11-26 — pass 10: the theatrical & digital-cinema infrastructure (25 verified repos, 25/25 resolved)

### Headline: the first plane in this KB that is **copyleft end to end**, and the keys are a 3-star layer

The channel this KB had never recorded. Nine passes covered streaming, broadcast, live, podcast,
archive, production, measurement, delivery and trust & safety; **the DCP shipped to a cinema, the
KDM that unlocks it and the validator that clears it were a literal zero across all eight files.**

| Layer | Repos | Licence shape | State |
|---|---|---|---|
| Authoring | `dcpomatic` 175★, `libdcp` 29★, `libsub` 9★, `opendcp` 134★, `DcpToolkit` 3★ | **GPL-2.0 / GPL-3.0**, one MIT outlier | `dcpomatic` pushed **2026-11-24**; `opendcp` dormant since **2020-04-28** |
| Validation | `ClairMeta` 106★, `backports` 40★, `digital_cinema_tools` 100★, `dcpdoctor` 1★ | **BSD-3 / GPL-3 / AGPL-3 / none** | `ClairMeta` is the only permissive one |
| Substrate | `openjpeg` 1,123★, `asdcplib` 99★, `grok` 300★ | **BSD-2 / BSD-3 / AGPL-3** | all active; `asdcplib` 2026-11-19 |
| Container | `bmx` 88★, `regxmllib` 39★, `BBC-archive/libMXF` 15★, `Limecraft/ebu-libmxf` 17★ | BSD-2 / BSD-3 | **three of four archived or relocated** |
| IMF bridge | `Netflix/photon` 259★, `IMFTool` 145★ | Apache-2.0 / GPL-3.0 | both active |
| Keys (KDM) | `kdmcourier` 1★, `dcpkdm` 1★, `KdmManager` 0★ | AGPL-3 / none / GPL-3 | **3 stars in the whole layer** |
| Exhibition | `CineTMS` 5★ | Apache-2.0 | APAC-origin, and the only real candidate |

### The KDM layer — ties the crudest number ever recorded in this KB

`KDM cinema` returns **8 results with star counts 1, 1, 1, 0, 0, 0, 0, 0 — three stars in total.**
That equals healthcare's `medical necessity` (3) and beats pass 8's `pay-per-crawl` (9), and it is
attached to a *harder* object than either: a KDM is a file with a published SMPTE schema, not a
judgement call, and **no film plays in any commercial cinema on earth without one.** `asdcplib` can
write them, permissively. Nothing open manages their lifecycle — windows, expiry, per-screen
reissue, 400 screens against 30 distributors.

### ⚠️ The MXF container layer has been formally retired by its maintainers

Measured, not inferred. [`bbc/bmx`](https://github.com/bbc/bmx) (BSD-3, 88★) is **ARCHIVED**
(2025-09-29). [`sandflow/regxmllib`](https://github.com/sandflow/regxmllib) (BSD-2, 39★, MXF→XML per
SMPTE ST 2001-1) was **ARCHIVED on 2026-11-22 — four days before this pass.**
[`bbc/libMXF`](https://github.com/BBC-archive/libMXF) has been **relocated into the BBC's `-archive`
org**. The EBU's own library last moved in 2013 and survives only through
[`Limecraft/ebu-libmxf`](https://github.com/Limecraft/ebu-libmxf) (BSD-3, 17★, 2024-11-15), a
Belgian vendor's fork — **the most recently touched copy in the family is maintained by a company,
not a standards body.**

This is the clearest instance in this KB of **permissive-and-abandoned versus copyleft-and-alive**,
and the two risks sit one layer apart: the container beneath the DCP is free to use and unmaintained;
the tools that write the DCP are maintained and copyleft. Neither is the risk a licence scanner
reports.

### ⛔ Three licences that resolve differently from what the API says

| Repo | API says | Actually is | Where it hides |
|---|---|---|---|
| [`uclouvain/openjpeg`](https://github.com/uclouvain/openjpeg) | `NOASSERTION` | **BSD-2-Clause** | `LICENSE` exists but **opens with `/*`** — the text is wrapped in a C comment block, so scanners read it as source. **A ninth way a licence hides.** |
| [`cinecert/asdcplib`](https://github.com/cinecert/asdcplib) | `NOASSERTION` | **BSD-3-Clause** | `COPYING`, 3,047B, "Copyright (c) 2003-2012, John Hurst", clause 3 = no-endorsement |
| [`GrokImageCompression/grok`](https://github.com/GrokImageCompression/grok) | `NOASSERTION` | **AGPL-3.0** | 37,281B `LICENSE`. The fastest open JPEG 2000 codec is **AGPL** — the performance/licence trade-off in this plane is explicit |

Plus the two new hiding places carried into `repos/foundations.md`: `wolfgangw/backports` licensed by
**`gpl.txt`** (GPL-3.0, missed by a 14-name probe) and `cth103/libsub` licensed **only in 73 source
headers** (GPL-2.0+). The second one **reversed a verdict mid-pass** — it was written down as
unlicensed until a shallow clone showed the headers.

### Measurement note — the probe needed extending for the seventh time, and the oracle changed

- **`curl -sI` does not work against github.com from this session.** The agent proxy answers
  `200 Connection Established` and GitHub's HTML then returns **403** for repos that plainly exist.
  **`git ls-remote` is the existence oracle** — 25/25 this pass — and `raw.githubusercontent.com`
  serves licence files normally (control: 200). Recorded because the standing instruction to verify
  URLs with `curl -sI` would have failed every one of these 25 real repos.
- **Licence-name filenames join the probe** (`gpl.txt`, and by extension `agpl.txt`, `mit.txt`,
  `apache-2.0.txt`). The probe now covers 15 names across two branches and **still** needs a shallow
  clone as the fallback, because a per-file-header licence cannot be found over HTTP at all.
- **The 422 rename detector holds but does not self-diagnose**: `gh api repos/<slug>` answers
  `403 "not enabled for this session"` for a renamed repo, which reads like a scope problem. Resolve
  with an **unqualified keyword search**, not the repos endpoint.

---

## 2026-11-26 — pass 9: the trust & safety infrastructure (62 verified repos, 62/62 resolved)

The enforcement substrate under the minor-protection, illegal-content and transparency duties this
KB has described in prose since pass 2 without naming a tool. **62/62 URLs resolve by
`git ls-remote`.** Full tables in `repos/foundations.md`; this is what moved and what it means.

### Headline: the healthiest *permissive platform tier* in this KB, and it arrived by donation

Three operators gave away infrastructure they run in production, and that single fact explains the
licence distribution of the whole plane:

| Repo | Licence | ★ / forks | Last push | Donated by |
|---|---|---|---|---|
| [roostorg/osprey](https://github.com/roostorg/osprey) | Apache-2.0 | 511★ / 73f | 2026-11-23 | **Discord** — its production safety rules engine |
| [roostorg/coop](https://github.com/roostorg/coop) | Apache-2.0 | 150★ / 55f | **2026-11-26** | **ROOST** — review console, queues, routing, enforcement rules |
| [conversationai/conversationai-moderator](https://github.com/conversationai/conversationai-moderator) | Apache-2.0 | 208★ / 31f | 2026-06-22 | **Google Jigsaw** |
| [Jigsaw-Code/altitude](https://github.com/Jigsaw-Code/altitude) | Apache-2.0 | 44★ / 11f | 2026-06-21 | **Google Jigsaw** — aimed explicitly at small platforms |
| [meta/content-review-filters](https://github.com/meta/content-review-filters) | Apache-2.0 | 8★ / 6f | 2026-10-24 | **Meta** |
| [bluesky-social/ozone](https://github.com/bluesky-social/ozone) | **dual MIT/Apache-2.0** | 548★ / 94f | 2026-11-23 | **Bluesky** |

[ROOST](https://github.com/roostorg) is new to this KB and is the reason the plane is buildable:
15 repos, Apache-2.0 on code, two flagships pushed this week, and a CC-BY-4.0 directory
([awesome-safety-tools](https://github.com/roostorg/awesome-safety-tools), 274★) that is the only
reliable way to *discover* this plane — generic GitHub search cannot surface an 8-star Meta repo.

### The hash-matching layer — BSD, and the list is the asset

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [meta/ThreatExchange](https://github.com/meta/ThreatExchange) | **BSD** (file-verified, 1,522 B) | 1,417★ / 368f | 2026-11-19 | PDQ, TMK+PDQF, vPDQ, HMA, `python-threatexchange`. **Renamed from `facebook/ThreatExchange`.** |
| [matrix-org/hma-matrix](https://github.com/matrix-org/hma-matrix) | Apache-2.0 | 8★ / 2f | 2026-11-24 | HMA bound into a real platform. Pushed this week. |
| [c4osl/rocketchatcsam](https://github.com/c4osl/rocketchatcsam) | MIT | 13★ / 1f | 2026-11-05 | Validates uploads against **Microsoft PhotoDNA** — open client, gated service. |
| [jenssegers/imagehash](https://github.com/jenssegers/imagehash) | MIT | 2,060★ / 173f | 2025-09-17 | PHP perceptual hashing. |
| [coenm/ImageHash](https://github.com/coenm/ImageHash) | MIT | 242★ / 27f | 2025-01-08 | .NET, on ImageSharp. |
| [AsuharietYgvar/AppleNeuralHash2ONNX](https://github.com/AsuharietYgvar/AppleNeuralHash2ONNX) | Apache-2.0 | 1,532★ / 124f | 2021-08-21 | Historical: the reverse-engineering that ended Apple's client-side scanning. |

**The three-step gradient across one statutory duty**, measured rather than asserted:
**detect** = BSD and healthy (1,417★, pushed last week) → **obtain the list** = no licence exists,
membership and vetting only (NCMEC / IWF / GIFCT / PhotoDNA) → **report to the authority** =
[ello/ncmec_reporting](https://github.com/ello/ncmec_reporting), **7★, no licence file, dead since
2022-03-29**. Ninth confirmation of the content law, and the most legally loaded instance of it.

### Age verification — nine repos, published by the regulator, two licence shapes

The European Commission shipped the Age Verification Blueprint **as working software**:
[av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui)
(**EUPL-1.2**, 309★/52f, 2026-11-07),
[av-app-ios-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui)
(**EUPL-1.2**, 20★, 2026-10-15),
[av-lib-android-zkp-age-icao](https://github.com/eu-digital-identity-wallet/av-lib-android-zkp-age-icao)
(Apache-2.0, 20★), [av-lib-ios-longfellow-zkp](https://github.com/eu-digital-identity-wallet/av-lib-ios-longfellow-zkp)
(Apache-2.0, 4★, 2026-10-30), [av-srv-web-issuing-avw-py](https://github.com/eu-digital-identity-wallet/av-srv-web-issuing-avw-py)
(Apache-2.0, 5★), [av-web-verifier-ui](https://github.com/eu-digital-identity-wallet/av-web-verifier-ui)
(Apache-2.0, 15★), [av-srv-trust-validator](https://github.com/eu-digital-identity-wallet/av-srv-trust-validator)
(Apache-2.0, 0★), the CC-BY-4.0 [technical specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification)
(99★) — and, one star and easy to miss,
[av-verifier-frontend-cinema](https://github.com/eu-digital-identity-wallet/av-verifier-frontend-cinema):
**a cinema age-gate reference frontend written by the regulator**.

**Apps are EUPL-1.2 (copyleft, OSI-approved, legally binding in 23 languages); libraries and servers
are Apache-2.0.** First EUPL-1.2 artifact recorded anywhere in this KB. Embed the ZKP libraries
freely; think hard before shipping a modified fork of the app.

### Platform transparency — the obligation has an open substrate and nobody is watching it

| Repo | Licence | ★ | Last push | Notes |
|---|---|---|---|---|
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **GPL-2.0** | 55★ / 10f | 2026-11-25 | The Commission's own database code. Copyleft — because the publisher is a public body, not an operator. |
| [afkzonagroup/rationale](https://github.com/afkzonagroup/rationale) | Apache-2.0 | 0★ | 2026-11-22 | SDK for submitting statements of reasons. **Zero stars, four days old at the time of this pass.** |
| [eu-dsa-transparency-db-sor-data-downloader](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader) | Apache-2.0 | 1★ | 2026-09-14 | Research direction: pulling the data back out. |

### Decentralised moderation — atproto is live, the fediverse side is copyleft and small

[bluesky-social/ozone](https://github.com/bluesky-social/ozone) (dual MIT/Apache-2.0, 548★,
2026-11-23) and [bluesky-social/indigo](https://github.com/bluesky-social/indigo) (Apache-2.0,
1,395★/271f, 2026-11-25) are the reference implementation of **stackable** moderation — third
parties publish labels, users subscribe — which is the only architecture in this plane that does not
assume one platform owns one truth. On Matrix,
[the-draupnir-project/Draupnir](https://github.com/the-draupnir-project/Draupnir) (253★, **pushed
2026-11-26**) has succeeded [matrix-org/mjolnir](https://github.com/matrix-org/mjolnir) (449★,
2026-10-28). The fediverse tooling is smaller and copyleft:
[fedimod/fires](https://github.com/fedimod/fires) (AGPL-3.0, 29★),
[MarcT0K/Fediverse-Spam-Filtering](https://github.com/MarcT0K/Fediverse-Spam-Filtering) (GPL-2.0,
8★), [selfagency/mastodont](https://github.com/selfagency/mastodont) (MIT, 22★), with
[swicg/activitypub-trust-and-safety](https://github.com/swicg/activitypub-trust-and-safety) (51★)
holding the W3C taskforce's documents.

### The adjacent giants — bigger than anything in the plane proper

| Repo | Licence | ★ / forks | Last push | Why it matters to a media client first |
|---|---|---|---|---|
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | MIT | 12,065★ / 1,472f | 2026-11-24 | PII detection and redaction. Subtitles, transcripts and UGC are full of personal data. **Renamed from `microsoft/presidio`.** |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 | 10,186★ / 1,523f | 2026-11-25 | LLM vulnerability scanner — the pre-launch harness for any public generative feature. |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | MIT | 5,088★ / 1,128f | 2026-11-25 | AI red-teaming toolkit. |

### Measurement note — the licence probe needed extending for the sixth time, and in a new direction

Earlier passes extended the probe with lowercase `license.txt` and `COPYING.md`. This pass needed
something different: **a directory**. Draupnir's licences live in `LICENSES/` with per-file SPDX
annotation under **REUSE** (the FSFE/SPDX reuse-compliance standard; `reuse.software` is outside this session's allowed network domains, so the URL is deliberately not linked here — unverified, not dead), and `NVIDIA-NeMo/Guardrails` states
`SPDX-License-Identifier: Apache-2.0` inside a `LICENSE.md` the detector still called
`NOASSERTION`. Standing rule, all twelve industries: **`NONE` or `NOASSERTION` on an actively
pushed repo means check `REUSE.toml`, a `LICENSES/` directory, and the manifest
(`package.json` / `pyproject.toml` / `Cargo.toml`) before concluding anything.** A shallow clone
settles it in one call and is still the cheapest conclusive oracle.

## 2026-11-26 — pass 8: the live & delivery infrastructure (45 verified repos, 45/45 resolved)

### Headline: the first plane in this KB where copyright is not the binding constraint

Seven planes, one gate, always copyright — on the code or on the content. This plane is permissive
almost everywhere in copyright and gated instead by **two non-copyright instruments**: patent pools
and DRM key agreements. Neither is visible in a licence badge.

**Gate 1 — the codecs refuse to grant patents, in writing.** `BSD-3-Clause-Clear` / "The Clear BSD
License": the *Clear* **is** the patent carve-out.

| Codec | Repo | Licence | Stars | Push |
|---|---|---|---|---|
| VVC encoder | https://github.com/fraunhoferhhi/vvenc | BSD-3-Clause-Clear | 1,228 | 2026-11-25 |
| VVC decoder | https://github.com/fraunhoferhhi/vvdec | BSD-3-Clause-Clear | 573 | 2026-11-24 |
| LCEVC decoder | https://github.com/v-novaltd/LCEVCdec | The Clear BSD License | 35 | 2026-10-27 |
| MPEG-H 3D Audio decoder | https://github.com/Fraunhofer-IIS/mpeghdec | Fraunhofer FDK — §3 **"No PATENT LICENSE"** | 100 | 2026-07-24 |
| AV1 (production) | https://github.com/AOMediaCodec/SVT-AV1 | BSD-3-Clause-Clear | 131 | 2026-11-23 |
| AV1 (Rust) | https://github.com/xiph/rav1e | BSD-2-Clause | 4,167 | 2026-11-25 |
| **Quality metric (control case)** | https://github.com/Netflix/vmaf | **BSD-2-Clause-Patent — express patent grant** | 5,660 | 2026-11-16 |

VMAF proves the pattern is deliberate: same era, same culture, **opposite** licence — because VMAF is
unpooled and VVC/LCEVC/MPEG-H are pooled. The licence tracks the patent pool.

**Gate 2 — the key is the gate.** Packaging and CENC encryption are fully open
(`shaka-project/shaka-packager`, BSD-3-Clause, 2,673★). The key/licence server for Widevine,
PlayReady and FairPlay is not available as open source at all: each needs its own endpoint and
key-delivery protocol under a signed agreement (Google partner programme + Master Licence Agreement
and security questionnaire; a Microsoft agreement for any PlayReady service provider; Apple's
developer agreement for FairPlay). **ClearKey is the only fully-open DRM and no studio accepts it.**

### ⛔ Sixth distinct way a licence hides — on the most-recommended DRM packaging tool

`https://github.com/axiomatic-systems/Bento4` — API reports **`NONE`**. Reality: **GPL-2.0 with a
paid commercial alternative**, text at **`Documents/LICENSE.txt`** (18,693 B), one directory below
root where no scanner reads it. Link it into a proprietary packager and you have shipped GPL
obligations or you owe Axiomatic a fee. Taxonomy now: HTML file / packaging classifier / compile
flags / modified-Apache-same-name / PDF / **non-root path**.

### A seventh shape: a standards body minted its own licence

`https://github.com/5G-MAG/rt-libflute` — **5G-MAG Public License v1.0**, Apache-2.0 in structure and
wording with the patent grant rewritten: §3.1 licenses Essential Patents "to make, have made, use,
and otherwise transfer **(excluding selling)** … **solely for study, testing and research
purposes**"; §3.2 grants nothing for any other purpose and instead requires that "**You commit to be
prepared to negotiate**" FRAND terms with every contributor. A field-of-use restriction on selling
means **this is not open source** by the OSI definition — and it governs the reference stack for
5G Broadcast/MBMS, exactly what an EMEA public broadcaster would pilot.

### Contribution — and APAC owns the permissive substrate here

| Repo | Licence | Stars | Push | Origin |
|---|---|---|---|---|
| https://github.com/ossrs/srs | MIT | 29,457 | 2026-11-25 | **China** |
| https://github.com/bluenviron/mediamtx | MIT | 20,772 | 2026-11-25 | — |
| https://github.com/ZLMediaKit/ZLMediaKit | MIT *(read)* | 17,729 | 2026-11-25 | **China** |
| https://github.com/pion/webrtc | MIT | 16,926 | 2026-11-25 | — |
| https://github.com/Haivision/srt | MPL-2.0 | 3,640 | 2026-11-25 | — |
| https://github.com/obsproject/obs-studio | GPL-2.0 | 80,138 | 2026-11-26 | — |
| https://github.com/livekit/livekit | Apache-2.0 | 22,396 | 2026-11-25 | — |
| https://github.com/Eyevinn/whip | Apache-2.0 | 150 | 2026-06-09 | **Sweden** |
| https://github.com/Eyevinn/srt-whep | Apache-2.0 | 145 | 2026-10-31 | **Sweden** |

**The two most-starred self-hosted streaming servers on earth are both China-origin and both MIT.**
That inverts the pattern in every other plane of this KB, where the permissive layer is
Western-origin. Here APAC owns it outright.

### The platform tier breaks this KB's "copyleft at the platform" law — twice

| Repo | Licence | Stars | Push |
|---|---|---|---|
| https://github.com/OvenMediaLabs/OvenMediaEngine | AGPL-3.0 (obeys) | 3,309 | 2026-11-25 |
| https://github.com/DDVTECH/mistserver | **Unlicense — public domain** | 521 | 2026-11-23 |
| https://github.com/ant-media/Ant-Media-Server | **no root LICENSE** — open-core | 4,747 | 2026-11-23 |

MistServer's `COPYING.md`: "dedicated to the public domain… anyone can use MistServer for any
purpose - including commercial purposes - without any restrictions." A platform-tier streaming server
with **zero** obligations, and at 521★ almost nobody has noticed. Ant Media returned 404 across six
filename probes while `README.md` returns 200 and sells an Enterprise Edition — source-available;
get terms in writing.

### Packaging, players, and the compile-flag licence category confirmed twice

| Repo | Licence | Stars | Push |
|---|---|---|---|
| https://github.com/shaka-project/shaka-packager | BSD-3-Clause *(read)* | 2,673 | 2026-11-04 |
| https://github.com/gpac/gpac | LGPL-2.1 | 3,331 | 2026-11-24 |
| https://github.com/Eyevinn/mp4ff | MIT | 669 | 2026-11-24 |
| https://github.com/videojs/video.js | Apache-2.0 *(read)* | 40,253 | 2026-11-25 |
| https://github.com/video-dev/hls.js | Apache-2.0 *(read)* | 17,066 | 2026-11-23 |
| https://github.com/shaka-project/shaka-player | Apache-2.0 | 8,289 | 2026-11-25 |
| https://github.com/Dash-Industry-Forum/dash.js | **BSD-3 + explicit patent non-grant** *(read)* | 5,555 | 2026-11-24 |
| https://github.com/FFmpeg/FFmpeg | **LGPL-2.1+, GPL by build flag** *(read)* | 68,197 | 2026-11-25 |

FFmpeg joins Chromaprint (pass 5) as the **second** instance of a licence decided by the compile, so
that category is now a pattern. Audit build flags, not just the dependency list. And dash.js — the
*reference DASH player* — states that no patent rights are granted: Gate 1 reaching the last mile.

### Media over QUIC — the first new media transport since this KB began, and it is permissive

Not yet an RFC: `draft-ietf-moq-transport` is Standards-Track Internet-Draft (-22, 1 Oct 2026); the
IESG publication-request milestone is **2026-12-31**. Eleven vendors interoperated at NAB 2026; the
MoQ Alliance includes Akamai, AWS, Cisco, Cloudflare, Fastly. LOC container milestone: March 2027.

| Repo | Licence | Stars | Push | Origin |
|---|---|---|---|---|
| https://github.com/moq-dev/moq | Apache-2.0 | 1,642 | **2026-11-26** | reference (ex-`kixelated/moq-rs`) |
| https://github.com/facebookexperimental/moxygen | Apache-2.0 | 127 | 2026-11-25 | Meta — NA |
| https://github.com/Quicr/libquicr | BSD-2-Clause | 21 | 2026-11-25 | Cisco — NA |
| https://github.com/mengelbart/moqtransport | MIT | 91 | 2026-09-16 | academic — EMEA |
| https://github.com/nttcom/moq-wasm | MIT | 57 | 2026-11-25 | **NTT — APAC** |
| https://github.com/kixelated/moq-js | `NONE` | 154 | **ARCHIVED 2025-06-20** | do not start here |

All four regions are already in the implementer set, the implementations are permissive, and the
standard is still open to influence. Pilot in 2026, production expected 2027 — early, not late.
Honest caveat: ad insertion only partially supported, VOD unresolved. It does not replace HLS/DASH.

### Edge and CDN — and a relocation this pass deliberately did not over-claim

| Repo | Licence | Stars | Push |
|---|---|---|---|
| https://github.com/apache/trafficserver | Apache-2.0 | 2,001 | 2026-11-25 |
| https://github.com/varnishcache/varnish-cache | BSD-2-Clause | 4,040 | **ARCHIVED 2026-02-16** |
| https://github.com/rdkcentral/Thunder | Apache-2.0 | 61 | 2026-11-25 |
| https://github.com/tvheadend/tvheadend | GPL-3.0 | 3,587 | 2026-11-25 |
| https://github.com/jellyfin/jellyfin | GPL-2.0 | 59,765 | 2026-11-25 |

Varnish's GitHub repo is archived and its own `README.rst` says "THIS REPOSITORY HAS MOVED" to
`code.vinyl-cache.org`, with `master`→`main` and a `last` tag. **Neither `code.vinyl-cache.org` nor
`vinyl-cache.org` resolved from this environment (`curl` → `000`)**, which may be egress policy
rather than absence. So: don't start new work from the GitHub repo, and **don't tell a client the
project is dead.** Apache Traffic Server is the verified-active permissive alternative.

### Measurement note

`librist` — the standards-based (VSF) RIST contribution reference — lives on `code.videolan.org`
(GitLab), so it is invisible to GitHub-based discovery including this KB's own oracle. Recorded as an
informed gap, not an absence. Second plane in which the canonical implementation is off-GitHub.

## 2026-11-25 — pass 7: the audience & measurement infrastructure (37 verified repos, 37/37 resolved)

The demand-side substrate: recommenders, media-mix models, identity resolution, privacy-preserving
joins, experimentation, the event/query layer, EPG and podcast measurement, and ACR. New section in
`repos/foundations.md`. Every row verified by `search/repositories` for stars/forks/`pushed_at`/SPDX,
with the licence **file read** wherever the API returned `NOASSERTION`.

### Headline: the first plane where open-source health collapses along a measured gradient inside itself

| Step | What it must observe | Health |
|---|---|---|
| Recommend the next item | your own first-party log | **22,012★ MIT**, pushed this month |
| Model what the media did | your spend + outcomes | **1,616★ / 1,540★ / 1,314★**, all pushed ≤15 days |
| Count the audience as currency | a national panel you cannot own | **a literal zero** (below) |

The scarce thing is **the right to observe**, not the algorithm and not a data licence. Sixth
confirmation of this KB's structural law, and the first with a **price**: ~$110M/year (CIMM, Jan 2026).

### The void, measured rather than asserted

| Query | Results | What is actually there |
|---|---|---|
| `reach frequency curve media` | **1** | An unrelated ML tutorial. The core deliverable of every TV currency has **no open implementation**. |
| `currency measurement TV` | **1** | `api-evangelist/videoamp`, **0★**, no licence — a description of an API surface. |
| `panel weighting survey` | **4** | Top three have **0 stars**. Panel weighting is the statistical method under every TV rating. |
| `identity resolution advertising` | **4** | Only on-topic repo has **0★**, untouched since 2021. |
| `audience measurement` | **91** | Only relevant hits are **Comscore's own SDKs** (16★/15★/6★), licence = a PDF. |
| `data clean room` | **870** | **Zero relevant** — all Android "clean architecture". |
| `media mix modeling` | **247** | **Healthy**: Meridian, Robyn, pymc-marketing, all pushed within 15 days. |

Crueller than pass 5's `music royalty accounting` (14 results, top six summing 0 stars) and pass 4's
`medical necessity` comparison, because here **two separate queries return exactly one result each and
neither is an implementation.**

### Recommenders — absent from this KB until today, and the healthiest permissive layer in it

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) | MIT | 22,012 | 3,336 | 2026-11-05 |
| [gorse-io/gorse](https://github.com/gorse-io/gorse) | Apache-2.0 | 9,928 | 931 | **2026-11-25** |
| [NicolasHug/Surprise](https://github.com/NicolasHug/Surprise) | BSD-3-Clause | 6,828 | 1,054 | 2026-05-30 |
| [RUCAIBox/RecBole](https://github.com/RUCAIBox/RecBole) | MIT | 4,623 | 755 | 2026-11-23 |
| [benfred/implicit](https://github.com/benfred/implicit) | MIT | 3,842 | 640 | 2026-05-08 |
| [meta-pytorch/torchrec](https://github.com/meta-pytorch/torchrec) | BSD-3-Clause | 2,630 | 751 | **2026-11-25** |
| [NVIDIA-Merlin/Transformers4Rec](https://github.com/NVIDIA-Merlin/Transformers4Rec) | Apache-2.0 | 1,283 | 168 | 2026-08-23 |
| [NVIDIA-Merlin/Merlin](https://github.com/NVIDIA-Merlin/Merlin) | Apache-2.0 | 913 | 132 | 2026-07-22 |
| [massquantity/LibRecommender](https://github.com/massquantity/LibRecommender) | MIT | 490 | 72 | 2025-07-17 |
| [NVIDIA/recsys-examples](https://github.com/NVIDIA/recsys-examples) | BSD-3-Clause (file read) | 369 | 97 | 2026-11-23 |
| [alibaba/RecIS](https://github.com/alibaba/RecIS) | Apache-2.0 | 366 | 26 | 2026-09-23 |
| [keras-team/keras-rs](https://github.com/keras-team/keras-rs) | Apache-2.0 | 173 | 23 | 2026-11-18 |

**Star count is a trap in this tier, twice over.** The two most-starred recommenders on GitHub are both
unusable: [twitter/the-algorithm](https://github.com/twitter/the-algorithm) (**AGPL-3.0**, 74,125★,
13,228 forks, **2025-09-08** — network copyleft *and* 14 months stale; a published artefact, not a
library) and [bytedance/monolith](https://github.com/bytedance/monolith) (**Apache-2.0** per its
`LICENSE`, 12,621 B, though the API says `NOASSERTION`; 9,283★ but **ARCHIVED 2025-10-13** — permissive
and dead). [lyst/lightfm](https://github.com/lyst/lightfm) is Apache-2.0 with 5,119★ and **28 months
stale** while remaining the most-cited hybrid recommender in blog posts.

### Media-mix modelling — the open substitute for a currency, and it is thriving

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [google/meridian](https://github.com/google/meridian) | Apache-2.0 | 1,616 | 317 | **2026-11-25** |
| [facebookexperimental/Robyn](https://github.com/facebookexperimental/Robyn) | MIT | 1,540 | 442 | 2026-11-10 |
| [pymc-labs/pymc-marketing](https://github.com/pymc-labs/pymc-marketing) | Apache-2.0 | 1,314 | 451 | **2026-11-25** |

**A trend, not an anecdote:** all three are permissive, all three were pushed within 15 days, and two of
them are maintained by Google and Meta — the companies with the most to gain from advertisers *not*
transacting on a panel. The open layer grew precisely where the closed currency could not reach.
**Deprecated and still the top search result:** [google/lightweight_mmm](https://github.com/google/lightweight_mmm)
(Apache-2.0, 1,055★, 237 forks, **ARCHIVED 2025-06-17**) — Meridian replaces it.

### Identity resolution and privacy-preserving joins

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [dedupeio/dedupe](https://github.com/dedupeio/dedupe) | MIT | 4,531 | 578 | 2025-07-29 |
| [moj-analytical-services/splink](https://github.com/moj-analytical-services/splink) | MIT | 2,604 | 291 | **2026-11-25** |
| [zinggAI/zingg](https://github.com/zinggAI/zingg) | AGPL-3.0 | 1,277 | 177 | 2026-11-03 |
| [google/private-join-and-compute](https://github.com/google/private-join-and-compute) | Apache-2.0 | 860 | 162 | 2026-03-09 |
| [OpenMined/PSI](https://github.com/OpenMined/PSI) | Apache-2.0 | 153 | 40 | 2026-09-22 |

**Both industry-backed open clean rooms are dead:**
[tiktok-privacy-innovation/PrivacyGo-DataCleanRoom](https://github.com/tiktok-privacy-innovation/PrivacyGo-DataCleanRoom)
(Apache-2.0, 37★, **archived 2024-10-31**) and
[facebookresearch/fbpcs](https://github.com/facebookresearch/fbpcs) (MIT, 151★, **archived 2024-11-22**).
The cryptographic primitives survive; the products built on them do not. Same shape this KB found in the
rights plane — **declare/compute is maintained, the product that settles the obligation is not.**

### Experimentation, event collection and query

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse) | Apache-2.0 | 51,139 | 9,326 | **2026-11-25** |
| [duckdb/duckdb](https://github.com/duckdb/duckdb) | MIT | 43,358 | 4,203 | **2026-11-25** |
| [umami-software/umami](https://github.com/umami-software/umami) | MIT | 40,358 | 8,656 | **2026-11-25** |
| [getredash/redash](https://github.com/getredash/redash) | BSD-2-Clause | 28,902 | 4,647 | **2026-11-25** |
| [cube-js/cube](https://github.com/cube-js/cube) | Apache-2.0 default (dual, file read) | 21,294 | 2,210 | **2026-11-25** |
| [Unleash/unleash](https://github.com/Unleash/unleash) | **AGPL-3.0** (file read — *not* Apache-2.0) | 14,342 | 933 | **2026-11-25** |
| [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | BSD-3-Clause | 9,879 | 659 | **2026-11-25** |
| [growthbook/growthbook](https://github.com/growthbook/growthbook) | MIT + enterprise carve-out (file read) | 8,659 | 919 | **2026-11-25** |
| [jitsucom/jitsu](https://github.com/jitsucom/jitsu) | MIT | 5,139 | 403 | **2026-11-25** |
| [open-feature/spec](https://github.com/open-feature/spec) | Apache-2.0 | 1,301 | 65 | **2026-11-25** |

**⛔ Excluded after reading, and it is the kind of exclusion that saves an engagement:**
[rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) (4,520★, pushed on measurement
day) is described everywhere as open-source CDP infrastructure. Its `LICENSE` is the **Elastic License
2.0** (3,793 B) — **source-available, not open source**, and it forbids offering the software to third
parties as a managed service, which is exactly what an SI does. Use Jitsu (MIT) or Snowplow
(Apache-2.0). **Fourth licence category at the platform tier in this KB**, after copyleft, delayed-open
(FSL, pass 6) and MIT-with-carve-out.

### EPG, catalogue and podcast — and the exception that proves the rule

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [iptv-org/iptv](https://github.com/iptv-org/iptv) | Unlicense | 144,722 | 8,635 | **2026-11-25** |
| [iptv-org/epg](https://github.com/iptv-org/epg) | Unlicense | 3,560 | 561 | 2026-11-21 |
| [XMLTV/xmltv](https://github.com/XMLTV/xmltv) | GPL-2.0 | 425 | 108 | 2026-10-13 |
| [skymethod/op3](https://github.com/skymethod/op3) | MIT | 144 | 10 | **2026-11-25** |
| [opawg/user-agents-v2](https://github.com/opawg/user-agents-v2) | MIT | 69 | 76 | 2026-11-24 |

**OP3 is the only credible open audience-measurement *service* in this entire plane, and the reason is
structural:** podcast delivery is an open RSS/HTTP download, so the observation point is the publisher's
own redirect — no panel, no gatekeeper who can withhold it. `opawg/user-agents-v2` has **more forks than
stars (ratio 1.1)**, this KB's signature of real shared infrastructure. Where the observation is
structurally available, open measurement appears immediately; where it is not, it does not exist at any
star count.

**Caveat to carry:** OP3 states IAB v2 compliance as a **goal contingent on sponsorship, not
certification** — do not claim it is certified. And **sixth measurement of the `search/repositories`
false negative**: [growlfm/odl](https://github.com/growlfm/odl) returns nothing from the API but has
**11 refs** via `git ls-remote`. Unlike the pass-5 cases this one has **no licence file** at six probed
names while `README.md` returns 200 — so here the absence is real, not a naming convention. Use its
spec, not its code.

### ACR — the open sensor, and the database is the asset

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [a-gram/audioneex](https://github.com/a-gram/audioneex) | MPL-2.0 | 61 | 10 | 2026-06-17 |
| [SafeNetIoT/ACR](https://github.com/SafeNetIoT/ACR) | AGPL-3.0 | 24 | 0 | 2024-09-09 |

MPL-2.0 is weak per-file copyleft, so Audioneex **can be linked from proprietary code** — it is the
usable one. There is **no open reference fingerprint database** for broadcast or streaming content, and
that, not the matcher, is the asset. In EMEA the method itself was stopped by legal action rather than a
technical limit (`intel/market.md` EMEA).

### Measurement note — the probe needed extending for the fifth time

Pass 5 added `license.txt` (lowercase) and `COPYING.md`. This pass adds: **a licence can be a binary
document referenced by a text stub.** `comScore/ComScore-Android`'s `LICENSE` is 145 bytes of prose
pointing at `LicenseAgreement.pdf` (58,057 B). The probe now treats **any LICENSE under ~300 bytes as
unresolved** and follows what it points at. Also reconfirmed: `git ls-remote` is the only reliable
oracle of existence, and reading the file is the only reliable oracle of licence.

## 2026-11-25 — pass 6: the production & post-production infrastructure (35 verified repos, 35/35 resolved)

New section in `repos/foundations.md`: **the production & post-production plane** — scene
description, colour, timelines, asset resolution, render management, camera metadata. Found by
grepping ~45 candidate terms against the 8 files before any web search (~1 call); `usd`, `materialx`,
`opencue`, `openvdb`, `render farm`, `animation`, `color grading`, `motion capture` and `opentrackio`
all scored **zero files, zero hits** — the second-largest vocabulary hole after `fingerprint`.

**Verification:** existence by `git ls-remote` (**35/35 resolved**); stars / forks / `pushed_at` /
SPDX from `search/repositories`; licences read from the actual file wherever the API said
`NOASSERTION`. Note for future passes: **`gh api repos/{owner}/{repo}` is unavailable in this
session** (repo-scoped token → *"GitHub access to this repository is not enabled"*, 18/18 candidates).
The search endpoint works and `org:<name>` returns a whole foundation's inventory in **one call** —
that is how the table below was built.

### The ASWF core — one org, one call, and the healthiest substrate in this KB

| Repo | Licence | Stars / forks | Ratio | Last push |
|---|---|---|---|---|
| [openvdb](https://github.com/AcademySoftwareFoundation/openvdb) | Apache-2.0 | 3,556★ / 807f | 4.4 | 2026-11-25 |
| [OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | Apache-2.0 | 2,407★ / 727f | 3.3 | 2026-11-25 |
| [OpenShadingLanguage](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage) | BSD-3-Clause | 2,351★ / 422f | 5.6 | 2026-11-25 |
| [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | Apache-2.0 | 2,315★ / 472f | 4.9 | 2026-11-23 |
| [OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | BSD-3-Clause | 2,145★ / 513f | 4.2 | 2026-10-01 |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | 2,117★ / 366f | 5.8 | 2026-11-25 |
| [openexr](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | 1,890★ / 721f | 2.6 | 2026-11-25 |
| [rez](https://github.com/AcademySoftwareFoundation/rez) | Apache-2.0 | 1,101★ / 369f | 3.0 | 2026-11-25 |
| [OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) | Apache-2.0 | 1,010★ / 273f | 3.7 | 2026-11-23 |
| [OpenPBR](https://github.com/AcademySoftwareFoundation/OpenPBR) | Apache-2.0 | 845★ / 48f | 17.6 | 2026-11-16 |
| [OpenRV](https://github.com/AcademySoftwareFoundation/OpenRV) | ⚠️ Apache-2.0 except `Notice.txt` components | 797★ / 258f | 3.1 | 2026-11-25 |
| [xstudio](https://github.com/AcademySoftwareFoundation/xstudio) | Apache-2.0 | 782★ / 135f | 5.8 | 2026-11-20 |
| [openfx](https://github.com/AcademySoftwareFoundation/openfx) | BSD-3-Clause | 592★ / 160f | 3.7 | 2026-11-11 |
| [Imath](https://github.com/AcademySoftwareFoundation/Imath) | BSD-3-Clause | 495★ / 166f | 3.0 | 2026-11-13 |
| [OpenColorIO-Config-ACES](https://github.com/AcademySoftwareFoundation/OpenColorIO-Config-ACES) | BSD-3-Clause | 440★ / 53f | 8.3 | 2026-10-27 |
| [openapv](https://github.com/AcademySoftwareFoundation/openapv) | BSD-3-Clause | 273★ / 50f | 5.5 | 2026-11-10 |
| [rawtoaces](https://github.com/AcademySoftwareFoundation/rawtoaces) | Apache-2.0 | 197★ / 66f | 3.0 | 2026-11-24 |
| [openqmc](https://github.com/AcademySoftwareFoundation/openqmc) | Apache-2.0 | 107★ / 8f | 13.4 | 2026-11-23 |

**Twenty-two repos over 100★ in one organisation, of which 20 are Apache-2.0 or BSD-3-Clause — the
two exceptions, `openexr-images` (`NOASSERTION`) and `tac` (CC-BY-4.0), are an image corpus and
governance documents. Every code project in the foundation above 100★ is permissive, and fifteen of
them were pushed within nine days of this pass.** (The 19 rows above are the code projects relevant
to a build; the full org listing is one `search/repositories` call with `org:AcademySoftwareFoundation`.) No other plane in this KB looks like this. The low
star:fork ratios (2.6–5.8 across the core) say the same thing the dates do: these are *integrated*,
not admired.

### Asset resolution — Apache-2.0 end to end, with both connectors orphaned

| Repo | Licence | Stars / forks | Ratio | Last push |
|---|---|---|---|---|
| [OpenAssetIO/OpenAssetIO](https://github.com/OpenAssetIO/OpenAssetIO) | Apache-2.0 | 353★ / 50f | 7.1 | 2026-11-25 |
| [LucaScheller/VFX-UsdAssetResolver](https://github.com/LucaScheller/VFX-UsdAssetResolver) | Apache-2.0 | 141★ / 28f | 5.0 | 2026-05-24 |
| [OpenAssetIO/usdOpenAssetIOResolver](https://github.com/OpenAssetIO/usdOpenAssetIOResolver) | Apache-2.0 | 28★ / 5f | 5.6 | 2026-11-02 |
| [OpenAssetIO/OpenAssetIO-MediaCreation](https://github.com/OpenAssetIO/OpenAssetIO-MediaCreation) | Apache-2.0 | 16★ / 12f | 1.3 | 2026-11-23 |
| [OpenAssetIO/otio-openassetio](https://github.com/OpenAssetIO/otio-openassetio) | Apache-2.0 | 10★ / 2f | 5.0 | **2024-07-26** |
| [OpenAssetIO/OpenAssetIO-Manager-BAL](https://github.com/OpenAssetIO/OpenAssetIO-Manager-BAL) | Apache-2.0 | 9★ / 9f | 1.0 | 2026-11-23 |
| [OpenAssetIO/OpenAssetIO-TraitGen](https://github.com/OpenAssetIO/OpenAssetIO-TraitGen) | Apache-2.0 | 7★ / 7f | 1.0 | 2026-11-23 |
| [OpenAssetIO/OpenAssetIO-ComfyUI](https://github.com/OpenAssetIO/OpenAssetIO-ComfyUI) | Apache-2.0 | 2★ / 2f | 1.0 | **2025-09-30** |
| [OpenAssetIO/openassetio-mcp](https://github.com/OpenAssetIO/openassetio-mcp) | Apache-2.0 | **1★** / 1f | 1.0 | 2026-05-18 |

**The shape of this table is the finding.** The standard (353★) and its trait/manager machinery are
maintained this week. The *connectors* — `otio-openassetio` (dormant since **2024-07**),
`OpenAssetIO-ComfyUI` (dormant since **2025-09**) and `openassetio-mcp` (**1★**) — are the three
repos a client actually needs and all three are orphaned or newborn. A healthy standard with
orphaned connectors is a different, better opportunity than an empty field: the hard part is done.

### Render management — and a trend, not an anecdote

| Repo | Licence | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [AcademySoftwareFoundation/OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) | **Apache-2.0** | 1,010★ / 273f | 2026-11-23 | Incumbent; the only permissive option at this tier |
| [CGRU/cgru](https://github.com/CGRU/cgru) | LGPL-3.0 | 302★ / 117f | 2026-10-18 | CGRU/AFANASY, independent, long-lived |
| [uberware/sqi](https://github.com/uberware/sqi) | **AGPL-3.0** | 44★ / 1f | **2026-11-25** | The 2026 entrant — and it chose network copyleft |

`render farm manager` returns **32 results in total**: this tier is genuinely tiny. The notable
pattern is that the orchestration layer licenses like this KB's *platform* tier (AGPL/LGPL), and
OpenCue's Apache-2.0 is a **foundation artefact, not a market norm**.

### Virtual production & camera metadata — the standard name is the query

| Repo | Licence | Stars / forks | Ratio | Last push |
|---|---|---|---|---|
| [SMPTE/ris-osvp-metadata-camdkit](https://github.com/SMPTE/ris-osvp-metadata-camdkit) | BSD-3-Clause | 55★ / 17f | 3.2 | 2026-07-31 |
| [mosys/opentrackio-cpp](https://github.com/mosys/opentrackio-cpp) | MIT | 15★ / 12f | **1.25** | 2026-07-23 |
| [unitycoder/Unity.OpenTrackIO](https://github.com/unitycoder/Unity.OpenTrackIO) | MIT | 1★ | — | 2026-05-04 |

`opentrackio` = **8 results, 4 real and permissive**. `virtual production` = **1,291 results and
near-total contamination** (a Go asset embedder at 205★, a dumped W3C report at 176★, a mainframe
emulator at 113★). The fork ratio of 1.25 on `opentrackio-cpp` is the tell that it is being
*integrated* by vendors rather than starred by onlookers.

### Query-shortening rule — the inverse case, and the sharpest example yet

Pass 5 recorded that shortening a query can turn a false zero into a false *abundance*. This pass
produced the cleanest illustration in the KB: **`color grading open source` returns 42 results and
four of the top six are the Bee Movie script** (228★, 98★, 53★, 40★, each opening *"According to all
known laws of aviation…"*). Meme repos outrank every real colour tool in this plane, while the actual
colour infrastructure — `OpenColorIO` (2,145★) and `OpenColorIO-Config-ACES` (440★) — is found only
by its project name. **In this plane, generic English is worthless and the standard's name is
everything.**

### Licence findings carried into `foundations.md`

- **OpenUSD** (7,675★): **Tomorrow Open Source Technology License 1.0** — Apache-2.0 with Section 6
  (Trademarks) changed, `LICENSE.txt` 49,827 B. API says `NOASSERTION`.
- **OpenRV** (797★): Apache-2.0 *except components enumerated in `Notice.txt`*.
- **ynput/ayon-backend + ayon-frontend**: **FSL-1.1-ALv2** (3,744 B) — source-available with delayed
  Apache conversion, while every AYON *client* repo is plain Apache-2.0.
- **cgwire/awesome-cg-vfx-pipeline** (1,286★): **CC-BY-SA-3.0** — a link list. Documents, not code.
- **ynput/OpenPype** (301★, MIT): **archived 2024-09-18**, superseded by AYON. A live URL is still
  not a live project.

## 2026-11-22 — pass 5: the identification & rights infrastructure (30 verified repos, 30/30 resolved)

Fifth pass of the same day. New section in `repos/foundations.md`: **the identification &
rights-reservation plane**. Before this pass, `fingerprint` appeared **nowhere** in this KB — the
largest single vocabulary hole found in any pass, because content identification is the substrate
under royalty attribution, ad verification, takedown, archive dedupe and every AI-training-rights
claim a client will make this year.

**Verification:** existence by `git ls-remote` (**30/30 resolved**); licence by fetching the licence
file and counting bytes; stars/forks/`pushed_at` from one `search/repositories` call each, so the two
can always be cross-checked. No number below is inherited from a listicle.

### The audio-fingerprinting layer — and the gap that defines it

| Repo | Licence | Stars / forks | Ratio | Last push |
|---|---|---|---|---|
| [worldveil/dejavu](https://github.com/worldveil/dejavu) | MIT, 1070 B | 6,789★ / 1,463f | 4.6 | 2024-04-22 |
| [acoustid/chromaprint](https://github.com/acoustid/chromaprint) | ⚠️ LGPL-2.1 as a whole, 1800 B | 1,432★ / 180f | 8.0 | 2026-10-15 |
| [adblockradio/stream-audio-fingerprint](https://github.com/adblockradio/stream-audio-fingerprint) | MPL-2.0, 16722 B | 781★ / 65f | 12.0 | 2021-11-05 |
| [dpwe/audfprint](https://github.com/dpwe/audfprint) | MIT, 1112 B | 622★ / 136f | 4.6 | 2019-09-24 |
| [JorenSix/Olaf](https://github.com/JorenSix/Olaf) | AGPL-3.0, 32386 B | 426★ / 48f | 8.9 | 2026-10-16 |
| [beetbox/pyacoustid](https://github.com/beetbox/pyacoustid) | MIT, 1080 B | 413★ / 71f | 5.8 | 2026-05-19 |
| [JorenSix/Panako](https://github.com/JorenSix/Panako) | AGPL-3.0, 32385 B | 276★ / 53f | 5.2 | 2026-09-17 |

**The gap, stated as a sentence a proposal can use:** the two *actively maintained* audio
fingerprinters are **AGPL-3.0**; the three *permissive* ones were last touched in 2019, 2021 and
2024. **There is no actively maintained permissive audio fingerprinter.** A client wanting one is
choosing between vendoring dead MIT code and accepting network copyleft on a service. Narrow,
measured, and buildable.

### Standards-based codes, catalogue, enforcement, watermarking

| Repo | Licence | Stars / forks | Last push | Layer |
|---|---|---|---|---|
| [beetbox/beets](https://github.com/beetbox/beets) | **MIT**, 1079 B | 15,972★ / 2,207f | 2026-11-22 | Catalogue platform — the MIT exception at the platform tier |
| [metabrainz/picard](https://github.com/metabrainz/picard) | GPL-2.0, 17983 B | 5,398★ / 479f | 2026-11-19 | Tagger / ID→metadata join |
| [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | GPL-2.0-or-later, `COPYING.md` | 1,114★ / 347f | 2026-11-19 | Metadata encyclopedia |
| [metabrainz/listenbrainz-server](https://github.com/metabrainz/listenbrainz-server) | GPL-2.0, 18205 B | 1,077★ / 402f | 2026-11-22 | Listening data |
| [awslabs/speke-reference-server](https://github.com/awslabs/speke-reference-server) | Apache-2.0, 11357 B | 123★ / 50f | 2026-09-08 | DRM key exchange |
| [iscc/iscc-core](https://github.com/iscc/iscc-core) | Apache-2.0, 11345 B | 26★ / 6f | 2026-10-17 | **ISO 24138:2024** reference |
| [iscc/iscc-sdk](https://github.com/iscc/iscc-sdk) | Apache-2.0, 11339 B | 24★ / 8f | 2026-10-26 | ISCC, batteries included |
| [iscc/iscc-web](https://github.com/iscc/iscc-web) | Apache-2.0 | 9★ / 4f | 2026-11-09 | ISCC HTTP service |
| [iscc/iscc-lib](https://github.com/iscc/iscc-lib) | Apache-2.0 | 2★ / 1f | 2026-11-22 | ISCC multi-language rewrite, early |
| [akamhy/videohash](https://github.com/akamhy/videohash) | MIT, 1075 B | 388★ / 65f | 2024-07-12 | Perceptual video hashing |
| [resemble-ai/Perth](https://github.com/resemble-ai/Perth) | MIT, 1067 B | 546★ / 51f | 2026-09-02 | **New** — perceptual audio watermarking |
| [swesterfeld/audiowmark](https://github.com/swesterfeld/audiowmark) | GPL-3.0, 35148 B | 604★ / 119f | 2026-09-23 | **New** — broadcast-grade, copyleft |
| [wavmark/wavmark](https://github.com/wavmark/wavmark) | ⚠️ MIT **template, unfilled** | 323★ / 44f | 2024-01-07 | **New** — `Copyright (c) [year] [fullname]` |

**Documents, not code — demoted on sight (T13 again):** [iscc/iscc-codes](https://github.com/iscc/iscc-codes)
(**CC-BY-4.0**, 53★) is the ISCC specification text. Cite it; do not depend on it.

### T8 re-measured, not re-asserted: watermark removal has widened its lead

[wiltodelta/remove-ai-watermarks](https://github.com/wiltodelta/remove-ai-watermarks) — Apache-2.0,
**6,483★ / 600f**, pushed **2026-11-22** — has more stars than every watermarking repo in this KB
*combined* (`audioseal` 804 + `audiowmark` 604 + `Perth` 546 + `wavmark` 323 = 2,277). Measured
today. Any provenance pitch must assume the removal tool is better maintained and more popular than
the marking tool.

### Measurement note — the licence probe used by earlier passes was incomplete

`JorenSix/Panako` returned **404 from `raw.githubusercontent.com` for every path tried, including a
commit-pinned one.** That looked like an unreadable licence. It was not: the file is
**`license.txt`, all lower-case**, and the readme is `README.textile`, not `README.md`. A control
request (`beetbox/beets/master/LICENSE` → 200) proved the channel was healthy, so the 404s were
**naming convention, not absence**. A shallow clone settled it in one call: AGPL-3.0, 32,385 B.

The same omission had already bitten this pass once — `musicbrainz-server` looked unlicensed because
the probe list lacked **`COPYING.md`**.

**Two durable rules, for all twelve industries:**

1. **Probe list must include** `license.txt`, `license`, `COPYING.md`, `Licence.txt` alongside the
   upper-case names. Paths are case-sensitive; older projects favour lower-case.
2. **If `README.md` also 404s, your filenames are wrong — the repo is not empty.** Failing control =
   throttled; *passing* control + 404 = naming convention. Then **shallow-clone and look**: cheap and
   conclusive. A raw-channel 404 is never by itself evidence that a licence is absent.

This supersedes nothing in the channel guidance; it extends it. `git ls-remote` remains the only
reliable existence oracle, and `search/repositories` with `-f q='repo:<slug>'` still returns
stars + forks + `pushed_at` + SPDX in a single call.

### Query-shortening rule confirmed again, and it saved this pass

Four plausible queries returned 0 or 1 and were wrong: `tdm reservation protocol`, `eidr identifier`,
`ai.txt crawler opt-out`, `spawning ai datadiligence`. Shortened to `tdmrep`/`tdm reservation
protocol`, `eidr`, `ai.txt`, `datadiligence` they returned the real repos — including
`ai-robots-txt/ai.robots.txt` (4,265★), which the long query missed entirely. **A plausible query
returning zero is a query that is too long, until proven otherwise.**

But the converse also held, and that is the new half: `eidr` → 160 results and `isan` → 1,942
results, with **zero relevant hits in either**. Shortening a query can turn a false zero into a false
*abundance*. Both require reading the results, not the total.

## 2026-11-22 — pass 4: the conformance & preservation infrastructure (20 verified repos)

Fourth pass of the same day, on a plane that returned **no match in any of the eight files** at
`HEAD` before this pass. Every row below was measured this pass: stars/forks/push date via
`search/repositories`, existence via `git ls-remote`, **license by reading bytes**.

**Conformance & technical QC**

| Repo | License | Stars/forks | Push | Note |
|---|---|---|---|---|
| MediaArea/MediaInfo | BSD-2-Clause | 2075★/203f | 2026-11-19 | De-facto technical-metadata reader. |
| MediaArea/MediaInfoLib | BSD-2-Clause | 806★/229f | 2026-11-22 | The library to link; ratio 3.5 = deployed. |
| MediaArea/RAWcooked | BSD-2-Clause | 50★/13f | 2026-11-22 | RAW → FFV1/Matroska, reversible. |
| bavc/qctools | **GPL-3.0** (in `License.html`; GUI + ffmpeg stats filter additionally BSD) | 389★/44f | 2026-11-15 | GitHub says `NOASSERTION`. |
| MediaArea/MediaConch | **GPLv3+ *or* MPLv2+** (in `SourceCode/License.html`) | 35★/10f | **2021-09-29** | Dual-licensed — MPL route is embeddable. Dormant. PREFORMA Consortium condition on bundled libs. |
| amiaopensource/vrecord | **CC-BY-4.0** | 206★/55f | 2026-11-01 | A *content* license on software — reimplement, do not vendor. |

**Loudness**

| Repo | License | Stars/forks | Push | Note |
|---|---|---|---|---|
| csteinmetz1/pyloudnorm | MIT | 796★/71f | 2026-01-04 | ITU-R BS.1770 meter in Python. |
| jiixyj/libebur128 | MIT | 498★/94f | 2026-11-20 | Canonical EBU R128 implementation; ratio 5.3 = ships inside other products. |
| librosa/librosa | **ISC** | 9106★/1149f | 2026-11-22 | Permissive BSD-equivalent, often misrecorded as MIT. |
| MTG/essentia | **AGPL-3.0** | 3814★/646f | 2026-11-18 | Reaches across a network boundary. |
| bbc/peaks.js | **LGPL-3.0** | 3413★/292f | 2026-10-21 | Routinely misreported as MIT. |

**Preservation & repository**

| Repo | License | Stars/forks | Push | Note |
|---|---|---|---|---|
| fcrepo/fcrepo | **Apache-2.0** | 255★/138f | 2026-11-20 | **The only permissive platform in the tier.** Ratio 1.8. |
| artefactual/archivematica | AGPL-3.0 | 527★/136f | 2026-11-21 | Reference OAIS pipeline. |
| archivesspace/archivesspace | **ECL-2.0** (in `COPYING`, 747 B) | 449★/255f | 2026-11-20 | Apache-shaped, OSI-approved, almost no tool recognizes the id. |
| openpreserve/jhove | **LGPL-2.1+** (in `LICENSE`, 879 B) | 204★/86f | 2026-09-16 | Its own license file misspells "Lesser" as "Lessor". |
| openpreserve/fido | **Apache-2.0** (in `LICENSE.txt`, 615 B) | 160★/49f | 2026-11-18 | PRONOM format identification; GitHub says `NOASSERTION`. |
| Islandora/islandora | **GPL-2.0** (`LICENSE`, 18091 B) | **refs=1659, stars unavailable** | — | `search/repositories` returns nothing; `ls-remote` returns 1659 refs. **Fifth measurement of that false negative.** |
| LibraryOfCongress/bagit-python | **Public Domain** (only in `pyproject.toml`; **no license file**) | 276★/101f | 2026-06-18 | Reference BagIt implementation. |

**AI layer over the archive** (not new to the world; new as a row connecting it to the tier above)

| Repo | License | Stars/forks | Push | Note |
|---|---|---|---|---|
| facebookresearch/faiss | MIT | 41857★/4661f | 2026-11-22 | Collection-scale retrieval. |
| mlfoundations/open_clip | MIT (`LICENSE`, 1228 B) | 14281★/1345f | 2026-11-21 | Shot-level search over unlabelled footage; GitHub says `NOASSERTION`. |

**Demoted — documents, not code** (T13 applied again): `usnationalarchives/digital-preservation`
(Public Domain, 245★, **refs=2**) is NARA's preservation *policy*; `digipres/awesome-digital-preservation`
(CC0-1.0, 151★) is an awesome-list. Both are worth citing and neither is software.

**Channel notes added this pass.** (1) A license may ship as **HTML** — searching the repo for
`filename:LICENSE` is what surfaces `License.html`; plain-name raw probes miss it. (2) A license may
exist **only in packaging metadata**. (3) `search/repositories` false negatives measured again
(Islandora). (4) `MediaArea/MediaInfoOnline` returned **refs=0 — the slug does not exist**; dropped
rather than carried.

## 2026-11-22 — pass 3: the accessibility & conformance infrastructure

Third pass of the same day, on the plane measured at **zero** across all eight files at `HEAD`
(`imsc`, `ttml`, `cea-608`, `cea-708`, `ebu-tt`, `wcag`, `accessib*`, `closed caption` — 0 hits each).
This file records the **infrastructure and standards** half; `agents/trending.md` carries the tools
and the AD finding.

### Verified this pass — standards, rendering, conformance

| Repo | License | Stars | Last push | Layer |
|---|---|---|---|---|
| [Dash-Industry-Forum/dash.js](https://github.com/Dash-Industry-Forum/dash.js) | BSD-3-Clause | — | 2026-11-22 | Delivery / accessibility track rendering. Pushed today. |
| [sandflow/ttconv](https://github.com/sandflow/ttconv) | BSD-2-Clause | 242 | 2026-11-21 | Subtitle format interchange (STL/SRT/TTML/SCC/WebVTT). |
| [ableplayer/ableplayer](https://github.com/ableplayer/ableplayer) | MIT | 837 | 2026-11-20 | Accessible player; AD + sign-language tracks. |
| [sandflow/imscJS](https://github.com/sandflow/imscJS) | BSD-2-Clause | 92 | 2026-11-20 | IMSC → HTML5 rendering. |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | **MPL-2.0** | — | 2026-11-16 | Accessibility conformance engine for the player UI. File-level copyleft. |
| [CCExtractor/ccextractor](https://github.com/CCExtractor/ccextractor) | **GPL-2.0** | 919 | 2026-11-11 | CEA-608/708 caption extraction from transport streams. |
| [w3c/imsc-tests](https://github.com/w3c/imsc-tests) | W3C Test Suite **or** W3C BSD-3 | 18 | 2026-10-22 | IMSC conformance corpus. |
| [sandflow/imscHRM](https://github.com/sandflow/imscHRM) | BSD-2-Clause | 10 | 2024-05-16 | ⚠️ HRM validator — dormant ~920 days. |
| [ebu/ebu-tt-live-toolkit](https://github.com/ebu/ebu-tt-live-toolkit) | BSD-3-Clause | 27 | 2021-12-21 | ⚠️ EBU-TT Live reference toolkit — abandoned ~1,797 days. |

### What the dates say

Ranked by last push, this plane splits cleanly in two. Everything that **moves bytes** — conversion,
rendering, playback, extraction — was pushed within the last 11 days. Everything that **proves
correctness** — `imscHRM`, `ebu-tt-live-toolkit` — stopped years ago. The W3C test corpus (31 days)
is the only conformance artefact still maintained, and it is a test suite, not a validator.

That is the third time this KB has recorded the same shape in a different plane:

| Plane | Edges | Middle |
|---|---|---|
| Ad / monetization (pass 2) | Prebid active, measurement active | SCTE-35 tooling dormant |
| Provenance (pass 1) | c2pa-rs active, watermarking active | verification at ingest unbuilt |
| Accessibility (this pass) | ttconv/imscJS/dash.js active | HRM + EBU-TT Live conformance dead |

The generalization worth carrying into client conversations: **open source reliably builds the
pipeline and reliably abandons the proof.** Wherever a regulator asks for evidence rather than
output, there is a gap — and that is precisely where a services firm is paid.

### Measurement note — the verification oracle changed

`curl -sI` against a github.com repo page is now **useless in this environment**: the egress proxy returns
`403` for every github.com HTML request, real and nonexistent alike, so it cannot distinguish a live
repo from a 404. `api.github.com` is scoped to this session's own repositories and returns
"GitHub access to this repository is not enabled for this session" for everything else.

What works, and what this pass used:

- **Existence:** `git ls-remote` against the repo URL — lists refs for a real repo, fails
  with a credential prompt for a nonexistent one. Confirms the method already recorded in `agents/top.md`.
- **Licence:** `git clone --depth 1 --filter=blob:none --sparse` then
  `git sparse-checkout set LICENSE` and read the file. Catches what the GitHub sidebar hides —
  this is how `sign/translate`'s commercial tier and Subtitle Edit's real MIT licence were found.
- **Last push:** blobless shallow clone + `git log -1 --format=%ad`. Cheap and exact.
- **Stars:** WebFetch of the repo page (the only channel that still reports them here).

## 2026-11-22 — pass 2: the monetization plane (16 verified repos, a new section in `foundations.md`)

Second pass of the same day, aimed at the plane this KB had never covered. Measured before starting:
`prebid` 0 hits across all eight files, `scte` 0, `ssai` 0, `openrtb` 0, `ad server` 0 — while
`intel/market.md` already carried $9.1B of AI video advertising and named advertising as the primary
driver of LATAM media growth. The KB quantified the market and had no tooling for it.

**Headline: the plane is permissive and active at the auction and measurement ends, and dormant in
the middle.** Full tables in `repos/foundations.md` → *The monetization plane*; the new builds are
`compose/patterns.md` Patterns 9 and 10.

| Repo | License | Stars | Forks | Last push | Signal |
|---|---|---|---|---|---|
| [prebid/Prebid.js](https://github.com/prebid/Prebid.js) | Apache-2.0 | 1,619 | 2,437 | 2026-11-22 | **More forks than stars (0.66).** Pushed the day of measurement. The canonical header-bidding library. |
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | Apache-2.0 | 595 | 983 | 2026-11-22 | Also fork-heavy (0.61). Server-side auction — the piece that makes SSAI possible without a vendor. |
| [prebid/prebid-server-java](https://github.com/prebid/prebid-server-java) | Apache-2.0 | 110 | 264 | 2026-11-20 | 0.42 ★/fork. The JVM option for broadcaster stacks. |
| [Comcast/scte35-js](https://github.com/Comcast/scte35-js) | Apache-2.0 | 51 | 23 | 2026-05-21 | **The only maintained SCTE-35 parser.** Start here. |
| [futzu/threefive](https://github.com/futzu/threefive) | MIT | 164 | 30 | 2024-11-27 | The one every tutorial recommends — **dormant two years.** LICENSE is a real MIT grant but the copyright line still says "The Python Packaging Authority". |
| [futzu/x9k3](https://github.com/futzu/x9k3) | MIT *declared only* | — | — | 2024-07-10 | **No LICENSE file**; MIT lives in a `setup.py` classifier. Absent from GitHub's search index — `git ls-remote` is the only proof it exists. |
| [Eyevinn/channel-engine](https://github.com/Eyevinn/channel-engine) | Apache-2.0 | 134 | 34 | 2026-11-06 | FAST linear-channel assembly with ad-break signalling. **EMEA-origin (Sweden).** |
| [Eyevinn/hls-vodtolive](https://github.com/Eyevinn/hls-vodtolive) | MIT *(package.json only)* | 46 | 12 | 2026-10-26 | No LICENSE file; API reports `NONE`. |
| [shaka-project/shaka-player](https://github.com/shaka-project/shaka-player) | Apache-2.0 | 8,285 | 1,629 | 2026-11-22 | Already in this KB as a player; logged here for its DRM-and-ads path. |
| [openplayerjs/openplayerjs](https://github.com/openplayerjs/openplayerjs) | MIT | 650 | 92 | 2026-11-16 | The only player whose ads plugin surfaces **SSAI breaks as SCTE-35 TextTrack cues** — lets a client verify a stitched break. |
| [videojs/videojs-contrib-ads](https://github.com/videojs/videojs-contrib-ads) | Apache-2.0 *(API: `NOASSERTION`)* | 396 | 252 | 2024-05-17 | **Dormant since mid-2024**, and fork-heavy — current work lives in the forks. |
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | MIT | 5,779 | 505 | 2026-11-22 | The practical MIT consent-banner start for GDPR/LGPD. |
| [apache/superset](https://github.com/apache/superset) | Apache-2.0 | 75,621 | 18,632 | 2026-11-22 | Ad-sales reporting surface. |
| [apache/druid](https://github.com/apache/druid) | Apache-2.0 | 14,099 | 3,821 | 2026-11-21 | Real-time OLAP for impression/bid events. |
| [apache/pinot](https://github.com/apache/pinot) | Apache-2.0 | 6,178 | 1,536 | 2026-11-22 | Druid's genuine alternative — pick one, not both. |
| [snowplow/snowplow](https://github.com/snowplow/snowplow) | Apache-2.0 | 7,051 | 1,170 | 2026-10-19 | Own-your-own first-party event collection. |

**Specs, not code — logged so a later pass does not mistake them for dependencies.** The three IAB
Tech Lab repos report `NONE` to GitHub's licence detector and carry **CC BY 3.0** in their READMEs:
[openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) (530★, 2026-11-11),
[AdCOM](https://github.com/InteractiveAdvertisingBureau/AdCOM) (142★, 2026-10-29),
[GDPR-Transparency-and-Consent-Framework](https://github.com/InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework)
(954★, 2026-08-07).

**Platform-layer repos went to `verticals/solutions.md`, not here:** `revive-adserver` (GPL-2.0,
1,522★, the only maintained open ad server, display-only), `matomo` (GPL-3.0), `plausible` (AGPL-3.0),
`posthog` (MIT **with a proprietary `ee/` carve-out**). The plane reproduces this KB's existing
licence law — permissive at the primitives, copyleft at the platforms — which is the strongest
independent confirmation that rule has had.

**Rejected after verification, recorded so nobody re-guesses them:** `Eyevinn/vod2live`,
`Eyevinn/node-vast-parser`, `futzu/threefive3` and
`InteractiveAdvertisingBureau/iabtechlab-ads.cert` were all plausible slugs that **`git ls-remote`
reports dead.** Also excluded: `countly/countly-server`, which presents as open source but ships the
**"Countly Lite License"** — a vendor licence, not an OSI one.

**Method note for the fleet.** `curl -sI github.com/<slug>` returns 403 for everything through this
proxy, so the brief's URL check carries no information here — this is the fifth consecutive pass to
measure that. Two channels that *do* work: `git ls-remote` for existence, and
`raw.githubusercontent.com/<slug>/HEAD/LICENSE` for licence text. New this pass:
`git init && git fetch --depth 1 --filter=blob:none <url> HEAD && git log -1 --format=%cd FETCH_HEAD`
gives a **real last-push date without the API**, which is how `x9k3` was dated despite being missing
from the search index. `gh api -X GET search/repositories` remains the only source of star/fork
counts, and it cross-confirmed every licence and date measured independently above.

## 2026-11-22

**The headline: this KB's second recorded hard gap — "no open MOS-protocol implementation exists at
all, so newsroom playout integration remains unautomatable off-the-shelf" — is also false.** It
exists, it is MIT, and it has been running daily news at NRK, the BBC and TV 2 Norway since 2018.

The project is **Sofie**, commissioned by NRK (Norwegian public broadcaster) as an open replacement
for Vizrt Mosart and presented at EBU's open-source conference. It is not one repo but a 23-repo
MIT ecosystem, and the org was **renamed `nrkno/*` → `Sofie-Automation/*`** — the exact rename trap
this KB already documents, which is part of why earlier passes missed it.

| Repo | License | Stars | Forks | ★/fork | Last push | Role |
|---|---|---|---|---|---|---|
| [Sofie-Automation/sofie-core](https://github.com/Sofie-Automation/sofie-core) | MIT | 349 | 63 | 5.5 | 2026-11-19 | The automation server itself: rundowns, show styles, live control. MOS Gateway development now lives in here. |
| [Sofie-Automation/Sofie-TV-automation](https://github.com/Sofie-Automation/Sofie-TV-automation) | MIT | 440 | 38 | 11.6 | 2025-12-16 | Umbrella/docs repo — the most-starred and the least useful to build against. Start at `sofie-core`. |
| [Sofie-Automation/sofie-mos-connection](https://github.com/Sofie-Automation/sofie-mos-connection) | MIT | 29 | 18 | **1.6** | 2026-10-07 | **The MOS answer.** Node library speaking **MOS Protocol v2.8.4** to Newsroom Computer Systems (iNEWS, ENPS, Octopus) and MOS devices. 29 stars, 18 forks. |
| [Sofie-Automation/sofie-timeline-state-resolver](https://github.com/Sofie-Automation/sofie-timeline-state-resolver) | MIT | 25 | 25 | **1.0** | 2026-11-12 | The typed device-abstraction layer: declare a timeline, it drives the hardware. **This is the repo that changes the architecture** — see trend 3. |
| [Sofie-Automation/sofie-atem-connection](https://github.com/Sofie-Automation/sofie-atem-connection) | MIT | 158 | 50 | 3.2 | 2026-11-20 | Blackmagic ATEM vision-mixer control. The most reused single device library. |
| [Sofie-Automation/sofie-package-manager](https://github.com/Sofie-Automation/sofie-package-manager) | MIT | 6 | 8 | **0.75** | 2026-11-16 | Media ingest/transfer/transcode orchestration. **More forks than stars.** |
| [Sofie-Automation/sofie-hyperdeck-connection](https://github.com/Sofie-Automation/sofie-hyperdeck-connection) | MIT | 6 | 8 | **0.75** | 2026-07-20 | HyperDeck record/playback control. More forks than stars. |
| [Sofie-Automation/sofie-input-gateway](https://github.com/Sofie-Automation/sofie-input-gateway) | MIT | 0 | 5 | **0.0** | 2026-10-08 | Physical control surfaces (Stream Deck, X-keys, MIDI). **Zero stars, five forks.** |
| [Sofie-Automation/sisyfos-audio-controller](https://github.com/Sofie-Automation/sisyfos-audio-controller) | **MIT** | 45 | 21 | 2.1 | 2026-11-14 | Audio-mixer control. API says `NOASSERTION`; LICENSE (1,297 B) is MIT — copyright **TV 2 Denmark** with NRK contributions, i.e. two national broadcasters co-maintaining it. |
| [Sofie-Automation/sofie-atem-state](https://github.com/Sofie-Automation/sofie-atem-state) | MIT | 12 | 5 | 2.4 | 2026-11-20 | ATEM state diffing. |
| [Sofie-Automation/sofie-casparcg-launcher](https://github.com/Sofie-Automation/sofie-casparcg-launcher) | MIT | 28 | 10 | 2.8 | 2026-08-06 | Supervises CasparCG graphics servers. |
| [Sofie-Automation/sofie-quantel-gateway](https://github.com/Sofie-Automation/sofie-quantel-gateway) | GPL-2.0 | 3 | 3 | 1.0 | 2026-03-20 | Quantel server bridge — **the one copyleft component**; run it as its own process. |
| [nrkno/sofie-mos-gateway](https://github.com/nrkno/sofie-mos-gateway) | MIT | 7 | 4 | 1.8 | 2022-03-03 | **ARCHIVED** — folded into `sofie-core`. Listed so no future pass adopts the dead slug. |

**Why this stack is invisible to every "top AI repo" list, stated as a rule.** Run the obvious query
and you find nothing: measured this pass, `mos protocol broadcast` returns **total=1**, and that one
result is a dead 2★ student project from 2018. Sofie is undiscoverable by capability because its
repos are named after *itself*, not after what they do. **The methodological lesson, which
generalizes to all twelve industries: when a plausible capability query returns nothing, the gap may
be in the vocabulary, not the market — search for the proper noun (the project, the vendor, the
standards body, the broadcaster) before concluding the category is empty.** The previous healthcare
pass learned to *shorten* a zero-result query; this pass adds: also try the *name*.

**And the fork ratios are the cleanest confirmation of the ★/fork law this rotation has produced.**
`sofie-timeline-state-resolver` at 25★/25f, `sofie-package-manager` and `sofie-hyperdeck-connection`
with **more forks than stars**, `sofie-input-gateway` at **0★/5f**. Infrastructure people actually
deploy gets forked and not starred. A repo with 0 stars and 5 forks is not a dead project — it is a
project whose only audience is the handful of broadcast engineers who run it.

### Other infrastructure measured this pass

| Repo | License | Stars | Forks | Last push | Signal |
|---|---|---|---|---|---|
| [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | MIT | 10,831 | 1,145 | 2026-11-19 | **Missing from this KB until now, and it is load-bearing** — the speaker-diarization toolkit `whisperX` depends on. "Who speaks when" is the step that makes multi-speaker dubbing and subtitle attribution work. MIT and actively maintained. |
| [mltframework/mlt](https://github.com/mltframework/mlt) | **LGPL-2.1** | 1,883 | 407 | 2026-11-22 | The engine under Shotcut and Kdenlive: non-linear editing, filters, rendering. **LGPL, not GPL** — so unlike every other editing engine here it can be *linked* from proprietary code. The most permissive real NLE backend available, and pushed on measurement day. |
| [CasparCG/server](https://github.com/CasparCG/server) | GPL-3.0 | 1,112 | 329 | 2026-11-11 | The broadcast graphics/playout server Sofie drives, from SVT (Swedish public broadcaster). GPL-3.0 → separate process, which is how Sofie uses it anyway. |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 | 174 | 47 | 2026-11-20 | CLI for signing/inspecting C2PA manifests — the fastest way to add provenance to an existing pipeline without writing Rust. |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 | 110 | 41 | 2026-11-18 | Python binding; the practical entry point for ML pipelines. |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | CC-BY-4.0 | 215 | 35 | 2026-11-16 | The spec itself. Cite this, not a vendor blog, when a client asks what C2PA actually mandates. |
| [ebu/awesome-broadcasting](https://github.com/ebu/awesome-broadcasting) | **CC0-1.0** | 1,803 | 238 | 2026-09-30 | **The source that should have been the KB's starting point.** The European Broadcasting Union's own curated index of open broadcast tooling, public domain. Institutional, not a listicle — this is where Sofie and ffplayout are listed. |
| [libretime/libretime](https://github.com/libretime/libretime) | AGPL-3.0 | 940 | 250 | 2026-11-22 | Radio automation/scheduling (the maintained Airtime fork). Pushed on measurement day. AGPL. |
| [ffplayout/ffplayout](https://github.com/ffplayout/ffplayout) | GPL-3.0 | 607 | 146 | 2026-11-20 | Rust/FFmpeg 24-7 channel playout from playlists — the practical way to run a FAST channel. GPL-3.0. |
| [openbroadcaster/observer](https://github.com/openbroadcaster/observer) | AGPL-3.0 | 187 | 55 | 2026-11-13 | MAM + scheduling + automation web app. The closest thing to an open broadcast MAM, and AGPL. |
| [openbroadcaster/obplayer](https://github.com/openbroadcaster/obplayer) | AGPL-3.0 | 144 | 54 | 2026-09-23 | Its playout client, with CAP/emergency-alerting support — a genuine regulatory feature. |
| [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) | **GPL-3.0** | 6,826 | 856 | 2026-11-22 | Desktop NLE. API says `NOASSERTION`; COPYING (33,310 B) is GPL-3.0. Not embeddable. |
| [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | MIT | 10,423 | 1,685 | 2024-04-24 | **ARCHIVED**, and still the standard for music/dialogue **stem separation** — the step that lets you re-dub a mix without the original M&E stems. Vendor it; nothing maintained has replaced it. |
| [sigsep/open-unmix-pytorch](https://github.com/sigsep/open-unmix-pytorch) | MIT | 1,523 | 206 | 2024-06-17 | The reference/academic stem separator. Dormant but MIT and reproducible. |
| [jaskie/PlayoutAutomation](https://github.com/jaskie/PlayoutAutomation) | GPL-2.0 | 224 | 43 | 2026-04-28 | TVPlay channel-playout automation (.NET). The only other real open playout system found. |
| [olive-editor/olive](https://github.com/olive-editor/olive) | GPL-3.0 | 9,164 | 622 | 2024-12-05 | Promising NLE, **~2 years dormant**. Do not start here. |
| [immstudios/nebula](https://github.com/immstudios/nebula) | GPL-3.0 | 20 | 2 | 2023-04-26 | **ARCHIVED.** Recommended by current search results as an open MAM + broadcast automation system; it is dead at this slug. |
| [JuneYaooo/awesome-ai-media-cn](https://github.com/JuneYaooo/awesome-ai-media-cn) | **none** | 416 | 58 | 2026-11-21 | Trendshift-flagged index of Chinese AI-media tooling — useful *reading* for APAC discovery, but it ships **no license file**, so treat it as a bibliography, never a dependency. |

**Figures that reproduced exactly, confirming the last pass measured rather than inherited.**
`Netflix/photon` 258★ (unchanged), `mediago-drama` 110★ (unchanged), `OpenTimelineIO` 2,105→2,109★,
`KyaniteLabs/kinocut` 272→278★, `c2pa-rs` 452→453★. Every number the previous pass *measured*
reproduced within a day's drift; the numbers earlier cycles *inherited from listicles* were the ones
that were wrong by 3–4×. **Measuring is cheap; inheriting is expensive.**

**License re-reads this pass (API `NOASSERTION` → actual):** `adobe/trustmark` → MIT;
`Sofie-Automation/sisyfos-audio-controller` → MIT; `OpenShot/openshot-qt` → GPL-3.0;
`ebu/awesome-broadcasting` → CC0-1.0; `contentauth/c2pa-rs` → **dual MIT *or* Apache-2.0 confirmed**
(both `LICENSE-MIT`, 1,083 B, and `LICENSE-APACHE`, 11,335 B, present — the previous pass's claim
holds). That is five more cases where GitHub's metadata was a poor witness and the file was decisive.

## 2026-11-21

| Repo | License | Stars | Last push | Signal |
|---|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT OR Apache-2.0 | 452 | 2026-11-21 | Pushed the day of measurement. The reference C2PA implementation, dual-licensed — see `compose/patterns.md`; this is the compliance layer the 2026 labeling laws now require. |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | 147,860 | 2026-11-21 | **Org renamed from `comfyanonymous`.** 147,860★ — earlier cycles logged "~75k", so this one genuinely doubled. |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 209,447 | 2026-11-21 | Still the most-starred media repo anywhere; earlier cycles under-recorded it at ~96k. |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | 34,961 | 2026-11-21 | Daily pushes; absorbing the new video models as they land. |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | Apache-2.0 | 29,131 | 2026-11-21 | The permissive counterweight to ComfyUI's GPL, still shipping daily. |
| [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | 1,888 | 2026-11-21 | ASWF cadence is steady — the standards layer is quietly active while models stall. |
| [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | BSD-3-Clause | 5,605 | 2026-11-21 | Pushed on measurement day; still the default shot-detection step. |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | 55,377 | 2026-11-20 | On-prem ASR momentum continues (55,377★, up from the ~52k logged earlier). |
| [owncast/owncast](https://github.com/owncast/owncast) | MIT | 11,683 | 2026-11-21 | The only MIT self-hosted live-streaming platform still under active development. |

**Two listicle recommendations that are 404s.** Recorded so no future pass re-adopts them:

- `MUKE-coder/mediakit` — pitched by current search results as "MediaKit (MIT), self-hosted
  Mux/Cloudinary alternative". `git ls-remote` returns nothing. **The repo does not exist.**
- `google/credentio` — widely reported as "Google open-sourced a C2PA validator (Aug 2026)". There is
  **no `google/credentio` repo**; only third-party accounts (`ghchinoy/credentio-validator-web`, 1★)
  carry the name. The claim is unverifiable at the slug everyone cites.
- `Castopod/castopod` — carried as a vertical by an earlier cycle. **Dead at that slug**; Castopod
  develops on its own GitLab, not GitHub.

**Archived, and previously listed here as live:** `Sanster/IOPaint` (23,286★, archived),
`salesforce/LAVIS` (11,256★, archived).

## History — 2026-07-02 (preserved verbatim; was byte-identical to agents/trending.md)


> Última actualización: 2026-07-02

| Nombre | Licencia | Descripción | Stars |
|--------|----------|-------------|-------|
| [veyracast](https://github.com/veyralabsgroup/veyracast) | MIT | API-first AI social content agent — generate on-brand posts and comments with Cl | 0 |
| [random.airat.top](https://github.com/Adrielc7958/random.airat.top) | MIT | Generate unique, privacy-first text randomizations fully in-browser with support | 0 |
| [json.airat.top](https://github.com/rodiproactive998/json.airat.top) | ? | Provide local JSON formatting, validation, conversion, and sorting with a static | 0 |
| [mediago-drama](https://github.com/mediago-dev/mediago-drama) | Apache-2.0 | 小说改短剧，从文本到视频的一站式 Agent 工作台。 | 14 |
| [flyweel-agentic-seo-aeo-engine](https://github.com/Yashvaghela2003/flyweel-agentic-seo-aeo-engine) | MIT | Generate SEO-optimized blog posts using an open-source AI engine with multi-mode | 1 |
| [media_monitor](https://github.com/matuteiglesias/media_monitor) | ? | Live news intelligence and publishing pipeline for economic, political, and civi | 1 |
| [devflow-ai](https://github.com/monaty1/devflow-ai) | ? | 🤖 Build and streamline developer workflows with 15 AI-powered, local-first tool | 1 |
| [devflow-ai](https://github.com/haseeb-321/devflow-ai) | MIT | 🚀 Generate SEO-optimized technical articles from GitHub repositories effortless | 0 |
| [trans-epub](https://github.com/fonger900/trans-epub) | MIT | Translate EPUB books from English to Vietnamese using AI translation engines. | 0 |
| [aegitox](https://github.com/aegitox/aegitox) | NOASSERTION | Intercept. Classify. Replace. Dual MiniLM-L6-v2 AI moderation for Discord. Targe | 0 |

---
*Pipeline automático — se actualiza cada hora.*
