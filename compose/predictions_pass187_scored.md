---
industry: media
region: Global
updated: 2026-12-27
---

# Scorecard — pass 187 (the PLACED-CELL plane)

> Scoring rule, unchanged since pass 176: **HIT only if every clause holds**; a clause that cannot be
> tested is **NOT RUN / unpaid**, never HIT and never vacuous-pass (`172-P2`, `177-P3`).

## **2 HIT (`P1`, `P3`) — 1 REFUTED (`P4`) — 2 PARTIAL (`P2`, `P5`)**

### `187-P1` — ✅ **HIT**, both clauses, and the falsifier is not triggered

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| 1 — organisations the classifier scored non-`ORGANISATION` | ≥ 25 with **no legal-form token** | **25** (plus 4 carrying `AG`, a token the regex omits; 29 in all) | ✅ **met exactly** |
| 1b — defensible non-organisational holders | ≤ 35 | **31** | ✅ |
| 2 — cells whose body cannot name a holder, correct on the organisation axis | ≥ 18 of 20 | **20 of 20** | ✅ |
| 2 falsifier — cells naming the WRONG region | ≥ 3 would refute | **0** | **not triggered** |

🥇🥇🥇 **The finding is the direction of the cost.** The channel-domain defect `186-F1` published did
**not** put wrong regions into this KB. It made this KB **withhold** placements it could justify —
`uol/geo-br` and `deltafolha/voz_delas_folha` sit in pass 186's own tables as `unplaced` with
Brazilian owners placed LATAM elsewhere in the same file (`Trend 920`). ⚠️ **Bound stated: all 20
belong to a statutory broadcaster or a named national newspaper. The axis is untested on a company** —
and `Trend 931` then found the class that breaks it.

### `187-P2` — ⚠️ **PARTIAL**: clauses 1 and 2 HIT by two orders of magnitude, clause 3 does not survive a strict read

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| 1 — LATAM organisations new to this catalogue | ≥ 6 | **376** (of 416 returned, against 3,437 already catalogued) | ✅ |
| 2 — of those, media | ≥ 2 | **26 organisations / 39 repositories** | ✅ |
| 3 — ≥ 1 holding a permissive repository **placed by its own grant file** | ≥ 1 | **0 strictly / 3 loosely** | ⚠️ **PARTIAL** |

🔴 **Clause 3 is where the honest answer costs the prediction.** The candidate is `hyz-is` — three MIT
repositories (RTMP, WebRTC, a Go proxy), 1,074 B each, pushed 2026-11-13 … 2026-12-16 — whose grant
files name **`HYZIS`**. **An acronym names an entity and places nothing** (`Trend 931`). Every prior
success of `Pattern 551` worked because the entity's *name* carried its country. The region here comes
from the index's `location:` qualifier, i.e. `Pattern 548`. **Scored PARTIAL rather than HIT, and
`Pattern 558` gains an eighth non-placing read: `NAMES-AN-UNPLACEABLE-ENTITY`.**

🥇🥇🥇 **And the pass's largest regional finding sits inside a PARTIAL:** **30 of the 39 media
repositories (76.9 %) carry no grant file on any of 15 spellings** — the highest unlicensed rate this
KB has measured. `Trend 917` read LATAM's substrate as *copyleft or nothing*; measured at scale and in
Portuguese it is overwhelmingly **nothing** (`Trend 930`).

### `187-P3` — ✅ **HIT**, all three clauses — and clause 2 is near-vacuous, which this pass says rather than banks

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| 1 — publishing 100 rows costs zero network | 0 calls | **0** — every licence read from a committed body | ✅ |
| 2 — `make gate` still reports 0 accusations and 0 defects | 0 / 0 | **DEFECTS 0, ACCUSATIONS 0**; `repos examined` 4,474 → **4,574**, exactly +100 | ✅ |
| 3 — the mix differs from EMEA-26 / APAC-8 by ≥ 20 points of share for some region | ≥ 20 pts | **North America +27.8**, LATAM +16.5, EMEA **−40.4** | ✅ |

🔴 **Clause 2 is weaker than it reads and `Trend 933` prices it:** `make coverage180` on the
post-growth tree shows the p167 oracle is **20 passes old**, **1,217 of 4,721 catalogued slugs are
absent from it (25.8 %)**, and the last ten passes are **378 of 378 = 100.0 % absent**, ratio
**5.73×** and monotonic across seven passes. **The gate could not have accused these 100 rows.** Any
future clause of this shape must rebuild the oracle first or be scored NOT RUN. **Nomination 1 for pass
188.**

🥇🥇 **Clause 3's finding, stated with its bound:** the debt is not EMEA-shaped; **pass 186's 34 were a
sample of pass 185's probe.** `nytimes` alone supplies 17 of the 100, and all **16 LATAM rows are
`globocom`** — an organisation already in this catalogue. **The organisation was never missing; 16 of
its repositories were** (`Trend 926`).

### `187-P4` — 🔴 **REFUTED**, both clauses — and clause 2 was VACUOUS BY CONSTRUCTION

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| 1 — bodies matching ≥ 2 of the six branches | ≥ 30 | **19** | 🔴 **REFUTED** |
| 2 — the "unexplained" 51 falls below 30 | < 30 | **exactly 51, unmoved** | 🔴 **REFUTED** |

🔴 **Clause 2 could not have been true.** Un-chaining branches **redistributes** bodies that already
matched at least one. **A body that matches none is invariant under every ordering.** One line —
`sum(1 for r in rows if not r["classes"])` — is zero-network and zero-cost and would have shown it
before the seal. **This is `186-D2` a second time in one pass** (`187-D1` was the first): the corpus
answers the clause for free and nobody asks it.

🥇🥇🥇 **The refutation produced the better result anyway.** Reading the 51 named **four** branches the
chain does not contain — an inserted `All rights reserved.` line (**7 bodies, exactly +22**, all seven
`nhkrd`), an extra trailing newline (**9, exactly +1**), no blank line after the title (**6**), and the
third title spelling `The MIT License` (**5, exactly +4**). **51 → 27 named + 21 not-a-canonical-MIT-body
+ 3 genuinely unknown: 39.8 % of the residual down to 2.3 %** (`Trend 923`, `Trend 924`,
`Pattern 559`).

### `187-P5` — ⚠️ **PARTIAL**: three regions clear the bar, LATAM's clause is NOT RUN against a primary source

| clause | measured | verdict |
| --- | --- | --- |
| a named 2026 instrument in **North America** | † California **AB 853**, platform detection duty **2027-01-01**, device duty **2028-01-01** | ✅ † |
| a named 2026 instrument in **EMEA** | † **Regulation (EU) 2026/1744** in force 2026-07-27; Art. 50 applies 2026-08-02; the 50(2) transition closed **2026-12-02** | ✅ † |
| a named 2026 instrument in **APAC** | † India's IT Rules amendment **2026-02-20** + ASCI guidelines **2026-09-17**; Korea's AI Basic Act **2026-01-22**; Japan's Public Offices Election Act amendment applying **2027-03-01** | ✅ † |
| **a LATAM instrument that is NOT PL 2338/2023 and that this KB does not already carry** | **none found** | ⚠️ **falsifier not triggered; clause NOT RUN against primary text** |

⚠️ **Every candidate LATAM instrument this pass surfaced is already in these files:** Peru's Law 31814
regulation (35 occurrences), Chile's Boletín 16.821-19 (1), Colombia's CONPES 4144 (5), Mexico's
2026-05-14 Federal Copyright and Labour Law amendments. **The one genuinely new item — a General Law
published in Mexico's Senate Gazette on 2026-12-10 — is reported by a single tracker and contradicted
by others, and is therefore recorded as a GAP (`3187-G4`) and not as a finding.** **Measured a second
consecutive pass, "LATAM lags on instruments" is now publishable as a property of the SOURCES an
unattended run can reach, not of the region** (`Trend 929`: the mandated sweep is **88.5 % saturated**).

## Defects this pass printed on itself (`168-R1` caught all six)

| id | what broke | how it was caught |
| --- | --- | --- |
| `187-D1` | nomination 1's two bars were **already true at seal time**, by 4× and 2× | the pre-seal grep, which was free |
| `187-D2` | the holder reader returns **CC0 deed prose** as a holder (`and Related Rights (defined below) upon the creator and`) — **reproduced twice, on two different corpora** | the printed holder list |
| `187-D3` | `gh api users/{login}` is **HTTP 403** here, and `new_to_catalogue` was computed inside the success branch → **"416 organisations returned, 0 new"**, an impossible pair | the printed controls |
| `187-D4` | a trailing `\b` on a stem list **rejected every plural** → 14 media repositories instead of 39, a **2.8× undercount** | the positive control `portal de noticias` printed **False** |
| `187-D5` | nine rows typed **from memory of a printout** instead of generated → **4 of 9 star/push pairs wrong (44.4 %)**, against **0 %** on the 100 generated rows in the same pass | re-reading the JSON before commit |
| `187-D6` | the pre-commit orphan-row gate flagged **10 empty rows**, and all ten are the deliberately blank HEADER of a two-column headerless table from a prior pass — **a detector that does not know the idiom accuses the corpus** | reading the ten before believing them |

## What this pass did NOT do

`152-R0`, a **thirty-seventh** pass: nothing was filed, mailed or reported; no maintainer, standards
body, directory, foundry or regulator was contacted. ⚠️ **`gmilano/media-kb` still ships NO licence
file** for its own **23,341** table rows — **twenty passes old**.
