---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 167 — predictions scored

> Scored against `compose/predictions_pass167.md`, sealed in commit `9b2a864` **before the first
> search** and pushed to `origin/main` — **after `add_repo` had to be called, because the push was
> refused 403 while the clone had succeeded** (Trend 753) — before the first network call of the
> research phase.
> **Scorecard: 8 HIT · 4 REFUTED · 2 SPLIT · 1 HELD.**
> 🔴 **And the pass's last finding came from the commit itself: pass 166's gate, scored as working,
> cannot run in a fresh clone — its corpus was never committed (`167-R11`, Trend 764).**
> 📌 **For the ninth consecutive pass of this KB the REFUTED lines produced the headline** — and this
> pass refutes **its own channel premise**, which fifteen passes had carried as settled fact.

| id | claim | verdict |
|---|---|---|
| `167-P1` | **`users/{login}` is SERVED** for ≥ 90 % of logins, with a `location` key | 🔴 **REFUTED outright** — **0 %**. `users/` *and* `orgs/` are refused as a **PATH CLASS**: *"This GitHub API path is not available: sessions are bound to their configured repositories."* The `location` field **cannot be read at all** |
| `167-P2` | `location` populated for **FEWER THAN HALF** of the owners | ✅ **HIT** — **37.3 % placeable** (119/319); **62.7 % UNPLACED-BY-PROBE**. ⚠️ Read as *placeable*, not *populated*: the oracle cannot distinguish the two (`167-R2`) |
| `167-P3` | of those, **> 40 %** resolve to **APAC** | ✅ **HIT** — **50.4 %** (60/119) raw, **47.7 %** (52/109) captor-cleaned. Inside APAC: `China` 26, `Beijing` 8, `Shanghai` 7, `Hangzhou` 6, `Shenzhen` 5 against **`Japan` 1** |
| `167-P4` | *(mine)* owner **`type`** splits the placement rate by **> 20 points** | 🔴 **REFUTED decisively** — **1.8 points** (`Organization` 38.7 %, 29/75; `User` 36.9 %, 90/244). 🥇 **Unplaceability is FLAT across owner type, so it is a property of the PLANE, not of individual authorship** — and it falsified a sentence this pass had already written into `verticals/solutions.md`, which was corrected in the same pass |
| `167-P5` | *(mine)* the **unplaced share** is the largest single bucket, exceeding APAC's | ✅ **HIT** — **62.7 %** against APAC's **18.8 %** of the population; larger than APAC + EMEA + North America **combined**. The nomination's mandatory clause is honoured |
| `167-P6` | adding `LICENSE-MIT` / `LICENSE-APACHE` / `COPYING.LESSER` raises the two-or-more count by **> 25 %** | ✅ **HIT decisively** — **+189.2 %** (37 → 107 repos, +70). Arm A sees **35 %** of the population it was built to count, and cannot retrieve the exemplar its own nomination cites |
| `167-P7` | **> 60** repos carry ≥ 2 licence files **and > 5** pairs name different families | ⚠️ **SPLIT — letter vs intent, as `163-P2` did.** Letter: **HIT 18× over** (107 repos, **93** differing pairs). Intent (`158-R3`, *a second **dated** file carrying the grant*): 🔴 the nomination's own falsifier fires — **2 of 217 files, both the same project under two slugs. `mcp-for-blender` IS a singleton** |
| `167-P8` | *(mine)* the **dominant pair is a dual GRANT**, not a disagreement | ✅ **HIT** — the commonest file-set is `LICENSE-APACHE` + `LICENSE-MIT` at **31 of 107**, the Rust *MIT **OR** Apache-2.0* convention: a **permission offered to the licensee**. The 93 decompose into dual grants (31), REUSE shelves (21), GPL+LGPL (6) and pointer documents — **none of them `158-R3`** |
| `167-P9` | **< 3** repos carry a territory-conditional output path | ✅ **HIT decisively, with controls** — **0 of 12** file-verified agents contain `territory` / `region lock` / `geoblock` / `geo-restriction`, while the positive control `language` returns **10–2,030** in **every one of the same repos in the same batch**. 🥇 **The plane models LANGUAGE everywhere and TERRITORY nowhere — which is exactly the axis Art. 29 binds** |
| `167-P10` | *(mine)* **> 80 %** of `es-MX` hits are **resource files** | 🔴 **REFUTED, and in the opposite direction** — **1 %** resource-shaped; **86 %** are `README.md` / `readme.md` / `Readme.md`. `es-MX` is a **documentation** token (language-support lists), not a locale-file token. ⚠️ **Frame declared weak**: 100 paths of 1,050,624 by *relevance*, not a random sample — `Trend 693` applies to my own measurement |
| `167-P11` | **LATAM not thinnest**, a SEVENTH consecutive pass | ✅ **HIT, and on a new axis** — it supplied the pass's **only verbatim primary article text**, from two independent mirrors, with a DOF date that **confirms this KB's own**. 🥇 **And simultaneously LAST on authorship at zero placeable owners** — so "thinnest" must now be said **per axis** |
| `167-P12` | my own instrument **breaks ≥ once**, KB right wherever accused — ELEVENTH | ✅ **HIT — five ways** (Trend 763 + below), and the KB's values survived every accusation |
| `167-P13` | `repos/{owner}/{repo}` **still refused** — sixteenth | 🔴 **REFUTED IN ITS PREMISE, and this is the pass's quietest correction.** It is **not** endpoint-refused: after `add_repo` it **serves 200** with `full_name`, `license`, `stargazers_count`, `owner.type`. Fifteen passes recorded a **SCOPE** fact as an **ENDPOINT** fact, and it was liftable the whole time |
| `167-P14` | **link rot < 1 %** with a real/invented control pair, via `-w`, never `-sI`, never `github.com` | ✅ **HIT — 0 of 29 dead (0.0 %)**, control pair discriminating in the same batch (real **200** / invented **404**). ⚠️ First run reported 2 dead; both were **`README.md` absences**, not dead repos (Trend 763, defect 5) |
| `167-P15` | **nothing reported outward** | ✅ **HELD** — sixteenth pass under `152-R0` |

## What the sealed file got wrong about itself

**`167-P1` and `167-P13` were sealed as a matched pair and both were wrong in the same way — I
believed a 403 without reading its message.** The sealed file assumed the *refused* endpoint would stay
refused and the *unprobed* one would serve. The opposite happened, and the distinguishing evidence was
in the response body all along: one 403 says *"this **repository** is not enabled… use `add_repo`"*
and the other says *"this **path** is not available"*. **A status code is not a diagnosis.** §3 of the
sealed file anticipated the right failure mode — *"that outcome is to be published as a CHANNEL
finding and not as a fact about APAC"* — and that instruction is what this pass followed.

**`167-P4` is the most useful refutation of the pass because it broke my own prose, not a
nomination's.** I predicted a 20-point owner-type gap, wrote the corresponding sentence into
`verticals/solutions.md` while the sweep was still running, and then measured **1.8 points**. The
sentence was corrected in the same pass and the unmeasured part demoted to a nomination. 🔴 **This is
`161-R6` — an instrument's output written before the instrument is run — caught by scoring rather than
by the permission layer, which is one layer later than pass 165 caught it and one earlier than
publication.**

**`167-P10` failed on a frame I had warned myself about.** The prediction was about *where a token
lives*; the measurement sampled **by relevance**, which is not a sampling frame (`Trend 693`). The
direction is nonetheless clear — 86 % READMEs against 1 % resource files — and it is published **with
the frame stated**, because a refuted prediction measured on a weak frame is still worth more than a
silent one.

## Instrument defects, all five

| # | defect | what it would have published |
|---|---|---|
| 1 | `nohup … &` in a tracked shell returned **exit 0** while the child was reaped | a ~4-hour sweep reported as *succeeded* with an empty log |
| 2 | a **bracket expression over a multi-byte character** (`Art[íi]culo`) matched **0** where the file has **87** | *"the Mexican statute contains no articles"* — it **fails closed**, which is indistinguishable from absence |
| 3 | a **transient failure and a structural refusal** collapsed into one return value | in a data query, a manufactured `UNPLACED` owner — **inflating the exact number the nomination made mandatory** |
| 4 | the **captor detector contained the captor** (a regex with `dub` matched `dubbo`) | the `dub` captor class at **3 %** instead of **97 %** |
| 5 | **`README.md` used as a liveness artefact** | `sloria/TextBlob` (ships `README.rst`) and `renich/LeyesMexicanas` (ships none) published as **dead**, when both serve other paths at 200 |
| 6–9 | the **oracle gate** shipped with four mechanisms this KB had already named: a licence token read from a **prose** cell, a licence belonging to **another project in the same row** (`164-R4`), a **qualified** cell treated as an over-claim (the check `166-P5` specified), and **correction rows** read as claims (`166-R1`) | 8 false accusations, including `kdenlive`, `natron`, `blender` and `sonic-pi` |
| 10 | the gate took the **shortest** licence cell rather than the leftmost | 🔴 **it accused this pass's OWN rows** — reading `LICENSES/MIT.txt` in an *"Also ships"* column as `kdenlive`'s grant, **committing the exact error `167-R7` exists to name** |
| 11 | the cell regex **did not match bare `MPL`** | `capparselib`'s correct cell (*MPL, 25,755 B*, re-verified byte-exact) skipped, a prose cell read instead |

✅ **In all five the KB was right wherever the instrument accused it** — `kdenlive`'s 34,670 B,
Mexico's `2026-05-22`, and pass 166's 52.8 % permissive all survived.

## Row hygiene

**17,971 table rows analysed at close — 0 orphan header rows, 0 placeholder rows.** Zero deletions in
all nine content files; appends only, with the two `trending.md` files prepended as their format
requires and their dated history untouched.

**Gate ledger: 15 accusations across 4 iterations, 15 false positives, 0 genuine defects — a FIFTH
consecutive clean pass** (Trend 765). Final run: **5,287 rows examined against a 2,977-repo external
oracle, exit 0**, with both gates executed from `.git/hooks/pre-commit` before this pass's content
commit — and the gate's input is **committed** this time, so the next pass can actually run it.
