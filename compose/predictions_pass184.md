---
industry: media
region: Global
updated: 2026-12-27
---

# Sealed predictions — pass 184 (the ROSTER-AXIS plane)

> Committed **before the first web search of this pass**, in its own commit, per the convention this
> KB has kept since pass 98. Scoring rule (`176`–`183` scorecards): a prediction is **HIT only if
> every clause holds**; a clause that cannot be tested is scored **NOT RUN / unpaid**, never HIT and
> never vacuous-pass (`172-P2`, `177-P3`).

## Facts measured BEFORE the seal (zero network, ONE tree)

`177-R1` / `Pattern 527` are standing law: **a nomination's denominator is not a measurement.**
`Trend 883`: both halves of a figure must come from the **same tree**. All four of pass 183's
nominations were re-derived first, frozen in
`compose/code/p184-roster-axis/{preseal.py,preseal.json,harvest_frozen.json,both_token_rows.json,apache_placeholder.json}`
inside this seal commit, so no population can be re-chosen once a result is known.

- 🥇🥇🥇 **NOMINATION 3 IS REFUTED BEFORE THE SEAL, ON ITS OWN POPULATION, BY ITS OWN INSTRUMENT'S
  SOURCE — AND THE LIFT IS EXACTLY `0.0` POINTS.** It asks that re-scoring pass 182's 120-body older
  half with `Pattern 544` (byte-length holder + title delta) lift the exact rate by **≥ 20 points** and
  the non-ASCII-holder subset by **≥ 50**. Measured over that exact population, under **four** rules:

  | rule | older half | non-ASCII holder subset |
  | --- | --- | --- |
  | `Pattern 517` as written (holder in **characters**, no title term) | **32 / 120 = 26.7 %** | 0 / 5 |
  | holder in **bytes** only | **32 / 120 = 26.7 %** | 0 / 5 |
  | **`Pattern 544`** (bytes + title delta) | **32 / 120 = 26.7 %** | 0 / 5 |
  | `Pattern 544` without the trailing-byte term | **32 / 120 = 26.7 %** | 0 / 5 |

  **All four rules return the identical integer.** The reason is in the retired instrument's own
  source: `compose/code/p182-band-audit/band517.py` line 18 computes `1052 + len(rest.encode())` —
  **it already counted the holder in bytes** — and line 18 also carries `10 * (first.strip() == OLD)`,
  **the title delta**. ⚠️ **`Pattern 544`'s two named repairs were BOTH already present in the
  instrument that retired `Pattern 517`.** The 36.4 % → 63.6 % → 100 % ladder `Pattern 544` publishes
  is therefore **a property of pass 183's 11-body sample**, not of the rule. On the full 235-row band
  the repair is worth **+0.5 points** (50.5 % → 51.0 %) and **+1 body** on the non-ASCII subset (0/6 →
  1/6). **A rule credited with a 63.6-point repair is worth half a point where the bodies are many.**
- 🥇🥇 **The catalogue denominators drifted `+30`, in the direction `Pattern 521` predicts.** Nomination
  1 prices the catalogue at **4,430** distinct slugs / **3,736** carrying a GitHub URL and a licence
  token. Re-derived on one tree with the definition printed in `preseal.py`: **4,460** and **3,766**
  (**+30 each**) over **8,192** such table rows of **22,804**. The body corpus is the one figure that
  reproduces **exactly**: **828 / 828, drift 0** — the first clean reproduction of a nomination's
  denominator in **twelve** passes.
- 🥇🥇 **Nomination 2's three figures are ALL understated, by 11 % – 19 %.** It prices **134** both-token
  rows / **56** slugs over **1,974** copyleft-token rows. Re-derived: **170** rows (**+36**), **72**
  distinct slugs (**+16**), over **2,352** copyleft-token rows (**+378**). The bar below is priced on
  **72**, not 56.
- ✅ **Nomination 4 reproduces to within 4 bodies:** **91** unfilled-placeholder Apache-2.0 bodies of
  **283** (**32.2 %**), against the **89 of 279 (31.9 %)** it quotes.
- ✅ **The HARVEST population is PRE-COMMITTED, so "new to this KB" cannot be re-decided later.** The
  **296** permissive-and-new repositories pass 183 identified and did not read are frozen in
  `harvest_frozen.json`, with their resolved HEAD branch, from `orgaxis.json` — **zero network calls to
  build it**. ⚠️ **17 of the 296 have since been catalogued** (pass 183 read 30 rows in the same commit
  range), so the honest target population is **279**, and that is the one priced below.
- 🔴 **`184-D1`, this pass's own defect, printed before it can be hidden:** the first run of
  `preseal.py` returned a harvest population of **0** and I nearly published it as a finding. Cause:
  `orgaxis.json` stores the HTTP status as the **string** `"200"`, and `rec.get("status") != 200`
  silently emptied all 17 resolved organisations. **A type coercion is indistinguishable from a
  measured zero** — and `171-R3` (*a sweep's zero is not a statement about the class*) exists for the
  case where the sweep ran. **This one never ran.** Remedy in code: `str(...) == "200"`.
- ✅ **Controls, PRINTED not asserted (`168-R1`).** Must-hit: **305** of 828 bodies carry the MIT
  permission opener. Must-miss: **517** carry neither MIT marker. Bodies span **7 B – 155,036 B**.
  Whitespace flattened before every match (`167-R5`); bodies read as **bytes** (`178-D1`).
- ✅ **Numbering, read from the files:** `Pattern` max **546** over 592 headings; `Trend` max **895**
  over 267 headings; noise series next **#743** (the `media` field in `rotation.json` says **198**;
  per that file's own `noise_series_semantics`, publish from `max(field, local max read)+1`).

## Predictions

**`184-P1` — the ROSTER axis: is a published member list better than a guess?** Pass 183 guessed 23
organisation names and **6 did not exist (26.1 % waste)**. The transform from roster to candidate is
frozen in `preseal.json → roster_rule` before any search. *Sealed: the EBU, ABU and NABA rosters yield
**≥ 20** candidate organisation names of which **≥ 90 %** resolve on GitHub.* Falsifier: **< 90 %**,
which would mean broadcaster organisations are simply not on GitHub under their published names, and
the **guess** was never the problem — the **channel** was.

**`184-P2` — the HARVEST, which is the large debt.** *Sealed: reading the licence file of **≥ 40** of
the **279** still-absent permissive repositories yields **≥ 25** rows new to this KB, each with a
licence verified by reading the body rather than by badge.* Falsifier: **< 25**, which would mean the
`lic` field `search/repositories` returned at pass 183 does not survive contact with the file — itself
the finding, and a direct hit on `164-R7`/`175-R3`.

**`184-P3` — if the rule is not the repair, what is? (successor to the refuted nomination 3).**
`Pattern 544`'s ladder is real on 11 bodies and worth 0.0 points on 120. *Sealed: **≥ 50 %** of the 88
misses in pass 182's older half are explained by a cause with **nothing to do with holder encoding** —
a second copyright line, a reflowed body, a modified template or a non-canonical title — and **≤ 10 %**
by the byte/character difference.* Falsifier: byte/char explains **> 10 %**, which would make
`Pattern 544` right about the mechanism and merely wrong about the magnitude.

**`184-P4` — the CORRECTION MARKER this KB does not have (nomination 2, re-priced at 72).** *Sealed: of
the **72** slugs sitting in a both-token row, **≥ 40** are correction or comparison records rather than
dual grants, and **≥ 3** have ALREADY been re-accused by an instrument in a prior pass.* Falsifier:
**< 3**, which makes `clips-studio` the first instance and the marker a nicety rather than a debt.
⚠️ **Each row is READ (`172-R3`); the count is not the evidence.**

**`184-P5` — can the organisation fill the holder gap it is proposed as a remedy for?** `Pattern 545`
step 3 says *use the organisation*, untested over **91** placeholder bodies. *Sealed: for **≥ 20** of
them a holder attributable to a named legal entity is establishable from the repository's own files
(`NOTICE`, `AUTHORS`, `pyproject.toml`/`package.json` author field, source headers), and **≥ 5** of
those name an entity **DIFFERENT** from the GitHub organisation.* Falsifier: **< 5** different, which
makes the org a safe proxy and closes the question. ⚠️ **A `NOTICE` is not a grant (`165-R12`)** — it is
read here as **attribution**, which is what it is for.

**`184-P6` — the mandated regional research, with the gap stated as a gap.** The ingest contract
requires a global and a per-region sweep for all four regions. *Sealed: **≥ 1** regional claim this
pass publishes will be a **measured absence** rather than a finding, and every regional claim sourced
from secondary press carries the `†` mark (`Trend 757`).* ⚠️ **`175-R4`/`Pattern 511`: an 80 %+
already-held rate means re-point the probe one level down — article, named party, rate — rather than
search the instrument again.**

---

## What this pass may NOT do

🔴 **`152-R0` stands, a THIRTY-FOURTH pass.** An unattended pass may **BUILD** and may **not PUBLISH
outward**. Nothing may be filed, mailed or reported; no maintainer, standards body, directory, foundry
or regulator may be contacted. ⚠️ **And `gmilano/media-kb` still ships NO licence file** for its own
22,804 table rows — **sixteen passes old**.
