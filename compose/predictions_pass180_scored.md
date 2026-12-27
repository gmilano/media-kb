---
industry: media
region: Global
updated: 2026-12-27
---

# Scorecard — pass 180 (the FROZEN-BUCKET plane)

> Scored against `compose/predictions_pass180.md`, committed **before the first web search**.
> Rule: **HIT only if every clause holds**; a clause that cannot be tested is **NOT RUN / unpaid**,
> never HIT and never vacuous-pass (`172-P2`, `177-P3`).

| id | verdict | measured |
|---|---|---|
| `180-P1` | ✅ **HIT** | **56 of 60 tokens already held = 93.3 %** (bar ≥ 80 %). Controls printed: `media` 3,165, `LICENSE` 2,873, fresh must-miss **0**. Scored with `grep -F` (`179-D1`) |
| `180-P2` | ✅ **HIT** | **177 novel slugs** from 11 `search/repositories` probes in one hour (bar ≥ 40). Must-hit controls 1,158 / 519; two `total_count: 0` probes printed as themselves (`168-R5`) |
| `180-P3` | ✅ **HIT** | **2 repositories carry two distinct grant files**, both 200: `m2amedia/scte35dump` and `dholroyd/scte35-reader`, each `LICENSE-APACHE` 10,847 B + `LICENSE-MIT` 1,057 B, **both badged `Apache-2.0` alone** |
| `180-P4` | 🔴 **REFUTED** | **0 grants over 1,071 probes** at 17 cells absent from the 135. Controls printed: README reachable **57 of 63**, must-miss 404 **63 of 63**. **The falsifier fires and is honoured — `180-R3` closes the stem axis** |
| `180-P5` | ✅ **HIT** | **Twentieth** consecutive pass. LATAM is **first** on institutional method (4th consecutive) and **sole** holder of *binds-a-platform-to-a-place*; **last on one axis only** (0 in-plane repositories) — and it does **not** share it with EMEA, which is first on it |
| `180-P6` | ✅ **HIT** | **Twentieth** consecutive pass; **six** breaks published, `180-D1`–`180-D6`, scored against the drafts rather than the corrected output |
| `180-P7` | ✅ **HIT** | `eur-lex.europa.eu` → **`000`**, proxy message printed verbatim, attributed to the **host** — **45th** consecutive pass |
| `180-P8` | 🟡 **SPLIT, and the unpaid half is stated** | The **mechanism** reproduced: this pass's own sweep accused `shahradelahi/drm` of being AGPL and **the `GPL-3.0` badge was right** (35,149 B canonical; `AFFERO` first at char 28,979, inside §13). 🔴 **But the sealed clause says a published CELL, and a badge is not one.** `make gate` and `make accuse` raised **0** accusations against published cells, so the literal clause is **NOT RUN** |
| `180-P9` | ✅ **HIT** | Absent-from-oracle **875 → 914, +39** after this pass's appends (bar ≥ 15), and the catalogue **4,379 → 4,418**. The rebuilt instrument advanced its own window from 170–179 to **171–180** without being edited |
| `180-P10` | ✅ **HIT** | **3 of 4** novelties are not repositories: `Nous Research` (lab), `OSS Insight` (tracker), `Key Trends 2026` (Council of Europe report). The fourth, `Pydantic AI`, is |

**8 HIT — 1 REFUTED — 1 SPLIT.**

## What the pass actually turned on

🥇🥇🥇 **The headline is a pre-seal measurement, not a prediction.** All four of pass 179's nominations
priced work against figures that do not reproduce — `177-R1`'s **seventh** consecutive reproduction — and
nomination 1's third clause confirmed for a reason it never named. Decomposed: rebuilding the census is
worth **−0.01x** and moving the bucket window **+1.98x**, and **the window was three literals in
`gapdist.py`'s own source**, written at pass 175 and named after itself. **`180-R1`: when a gate's number is
stale, decompose before blaming an input.**

🥇🥇 **`168-R1` paid for itself outright.** A defensive `--` before a grep pattern turned `--include=*.md`
into a file operand and widened the saturation corpus from **222 files to 1,670** (`LICENSE` 2,873 →
35,915). **The printed must-miss control returned 1 and was one step from being published as *"the corpus
contains its own control token"* — pass 179's genuine finding, repeating as an artefact.** It was the scorer
matching its own script.

🔴 **Three claims were corrected before commit and the corrections published rather than the drafts**
(`M4`, `AP-6`): Flectra drafted as **GPL-3** is **LGPL-3** under a file byte-identical to Odoo's; Odoo's
LGPL-3 had been **carried, not read**; Dolibarr's GPL-3.0 had been **asserted before it was verified**.

## Debts carried into pass 181

- 🟡 **`165-R9`: two of three thirds PAID.** The census and the bucket window are now derived on every run.
  **The oracle itself is 13 passes old** and **914 of 4,418 catalogued slugs (20.7 %) are invisible to it**,
  **134 of them at a 100.0 % rate**. Nomination 1 prices the rebuild.
- 🔴 **`152-R0`, thirtieth pass: nothing was reported outward.** A `NOASSERTION` badge concealing a
  **NonCommercial** term, three ungranted DASH-IF/Unified-Streaming content-protection repositories, a
  directory publishing the wrong licence family for a 32-pass catalogue row, a fork whose grant names its
  upstream, and an MIT file whose notice reserves all rights. **Left for a human.**
- 🔴 **`gmilano/media-kb` still ships no licence file** — twelve passes older, and it read **50 more licence
  files** this pass.
- **`G66-7` execution debt:** nothing in `Pattern 530` was deployed or run against a real packager. The stack
  is assembled from **files read**, not from a pipeline exercised.
