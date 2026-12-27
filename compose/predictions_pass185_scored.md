---
industry: media
region: Global
updated: 2026-12-27
---

# Scored predictions — pass 185 (the UNPUBLISHED-READ plane)

> Scoring rule, unchanged since `176`: a prediction is **HIT only if every clause holds**; a clause
> that cannot be tested is scored **NOT RUN / unpaid**, never HIT and never vacuous-pass (`172-P2`,
> `177-P3`). A prediction rewritten after the result is not a prediction (`181-P5`).

**2 HIT — 0 REFUTED outright — 2 SPLIT — 1 NOT RUN.**

## `185-P1` — harvest the frozen 196; R&D org set ≥ 2× the 25.0 % baseline — ✅ **HIT, both clauses**

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| rows new to this KB from reading 60 of the frozen 196 | ≥ 40 | **60 of 60** | ✅ |
| media-specific share of an R&D-targeted org set | ≥ 50.0 % | **10 of 20 = 50.0 %** | ✅ |

🔴 **Recorded as a HIT and read as a near-miss, and both are printed.** Clause 2 clears the bar
**at exactly the first decimal place**, and **7 of the 10 media-specific rows are `nhkrd`, the
organisation pass 184 had already found**. **Without it the axis returns 3 of 13 = 23.1 %, below the
25.0 % baseline it was meant to double.** ⚠️ **And `bbcrd` — the exemplar the nomination was built on —
returns `total_count` 0.** The organisations that paid were found by **`media lab type:org`**, not by
any `rd` suffix (`Trend 910`). **A bar met by a population you brought with you is not evidence the
axis works.** Not rewritten.

Licence files read: **92 of 92 found, badge agrees 92 of 92**, spellings `LICENSE` 72 / `LICENSE.txt`
16 / `LICENSE.md` 2 / `LICENCE.txt` 1 / `LICENCE` 1 (`170-R9`, thirteenth).

## `185-P2` — a title term lifts the screen ≥ 10 pt; whitespace is next — 🟡 **SPLIT**

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| lift on the 446 distinct bodies from a title-normalising term | ≥ +10.0 pt | **+1.3 pt** (65.8 % → 67.1 %) | 🔴 **REFUTED** |
| whitespace is the largest remaining residual class | — | **92 of 130 = 70.8 %** | ✅ |

🥇🥇🥇 **The refutation is the finding, twice over.** The 38.5 % *non-canonical title* class the term
was aimed at **was an artefact of the pre-seal classifier's branch order** — it charged every
**titleless** body to *title*, and those are bodies `Pattern 547` already handles. **And of the 55
distinct "titles" it counted, the largest group (12) is the literal string `Apache License`** — the
classifier was reporting `Trend 907`'s contamination and calling it a title defect.

🥇🥇 **The cheapest improvement was deleting non-members, not adding a term:**

| change | population | exact | lift |
| --- | --- | --- | --- |
| `Pattern 547` as published | 446 | **65.8 %** | — |
| add the title term (`Pattern 551`-era) | 446 | 67.1 % | +1.3 |
| **drop the 19 Apache-titled bodies** | 427 | **68.6 %** | **+2.8** |
| **sub-3,000 B population** | 422 | **69.5 %** | **+3.7** |

## `185-P3` — Spanish/Portuguese index axis — 🟡 **SPLIT; the falsifier did NOT fire**

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| LATAM organisations new to this catalogue | ≥ 6 | **4** (`globoi`, `Infoglobo`, `RedeGlobo`, `mediatechlab`) | 🔴 **REFUTED** |
| of those, holding a permissive repository | ≥ 3 | **4 of 4** | ✅ |

**The falsifier was set on clause 2 and did not fire, so the four-pass question CLOSES:** `globocom`
is **not** LATAM's only permissive media substrate. 🔴 **And the honest half: all four are Globo.**
Five logins, one conglomerate — **the count went 1 → 5 and the number of companies went 1 → 1**
(`Trend 911`). Probe yields: `radiodifusión` **0**, `radiodifusora` **0**, `televisão` **1**
(Portugal → EMEA), `emisora` **2** (no indexable repos), `Grupo` **13,479** (almost none media),
`Globo` **227**. **The common nouns are empty; the brand pays.**

## `185-P4` — a correction marker drops the accusation count ≥ 15 % — ⬜ **NOT RUN / unpaid**

Measured **before building anything**: `make gate` → **`ACCUSATIONS: 0`**; `make accuse` →
**`ACCUSATIONS: 0`**. **A 15 % reduction of zero is not a testable clause.** ⚠️ **And the gate already
solves this one level up:** `oracle_gate4.py` recognises a correction **table by its HEADER**
(`166-R1`) and exempts **967 rows** on that basis. 🔴 **The `112 of 170 (65.9 %) AMBIGUOUS` that priced
the nomination is `184-P4`'s classification of both-token ROWS, not an accusation count** — two
instruments' outputs were conflated in the nomination (`Trend 912`). **Scored unpaid, not vacuous-pass.**

## `185-P5` — the publication gap is general — ✅ **HIT as written; the honest unit gives 2**

| clause | bar | measured | verdict |
| --- | --- | --- | --- |
| committed bodies whose slug is in no table | ≥ 20 % | **351 of 1,104 = 31.8 %** | ✅ |
| distinct pass directories at ≥ 20 % (≥ 5 slugs) | ≥ 3 | **3** | ✅ as written |

🔴 **One of the three is an `exhibits` directory — evidence of a defect, not candidate rows.
Restricted to HARVEST directories it is 2.** And the split matters more than the rate:

| population | what it is | slugs | unpublished | rate |
| --- | --- | --- | --- | --- |
| `p184/bodies` | an **AUDIT** set, read to measure a hygiene RATE | 279 | 261 | **93.5 %** |
| `p184/bodies_index` | a **CANDIDATE** set, selected to catalogue | 52 | 33 | **63.5 %** |
| `p174`/`p175`/`p181`/`p182`/`p183` | candidate sets | 717 | **0** | **0.0 %** |

**An audit population is not a publication queue; 93.5 % of it being unpublished is correct.** The
**63.5 %** is the defect, and **five harvest directories published 100 % of what they read over 717
slugs** — so the clause holds while the generalisation it was testing does **not** (`Pattern 553`).

## Defects of this pass, published rather than fixed quietly (`168-R1`)

- **`185-D1`** — the pre-seal's newest-section detector returned **185** on a tree with no pass-185
  content: its regex matched **`## Nominations for pass 185`**, a forward reference written by pass
  184. **A detector that reads nominations counts the future as the past.**
- **`185-D2`** — the publication-gap instrument assumed one body-filename convention and **silently
  dropped 544 of 1,188 bodies (45.8 %)** written by passes 174–182. Re-run with both conventions and a
  conservative split, the rate moved **57.0 % → 31.8 %**. **An instrument that cannot parse a name
  must print it.**
- **`185-D3`** — the harvest was written against `gh api repos/{slug}/contents/{spelling}` and returned
  **zero bodies in thirteen minutes**. 🔴 **That is `157-R3`, already on this KB's unusable-token list
  and recorded there for the thirty-third time by pass 184.** The working channel is
  `raw.githubusercontent.com` over `curl -D -`, second status line (`181-R1`).
- **`185-D4`** — the first control **asserted** `bbc/bbc-a11y` was catalogued. It is not: its body is
  on disk and it is in no table, which is `Trend 908`. **A control chosen by assumption tests the
  assumption.**
- **`185-D5`** — the table-hygiene detector was wrong **three** times (separator rows read as
  placeholders, 2,886; legitimate headers read as orphans; Spanish headers read as templates) and its
  **control caught a fourth** (`licencia` missing from the header vocabulary, so the synthetic bad row
  did not fire). Corrected, it reports **0 suspicious rows of 19,997** — the distinction that was
  missing is that **a header followed by a separator is a header; an orphan has no separator under it.**

## Controls, printed not asserted

- `globocom/clappr@master/LICENSE` → **HTTP 200, 1,492 B, BSD** — and this KB catalogues
  `clappr/clappr` as **BSD-3-Clause**. **Control agrees with the published cell.**
- invented slug `gmilano/no-such-repo-185` → **HTTP 404**. Without both, a malformed URL template and
  a repository with no licence look identical.
- All seven `nhkrd` bodies catalogued at pass 184 re-read independently: **1,083 B each, identical to
  the published cells.**
- `make gate`: **DEFECTS 0, ACCUSATIONS 0** over 4,390 single-repo rows. `make accuse`: **0**.
- Of 1,188 pre-seal bodies, **468 carry the flattened MIT grant verb and 720 do not**; smallest MIT
  body **927 B**, largest **155,036 B** — the population is *not* pre-filtered to the sub-1,500 B band
  every prior score was measured in.
