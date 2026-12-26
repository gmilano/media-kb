---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 166 — predictions scored

> Scored against `compose/predictions_pass166.md`, sealed in commit `5f4b92b` **before the first
> search** and pushed to `origin/main` before the first network call of the research phase.
> **Scorecard: 5 HIT · 7 REFUTED · 3 SPLIT · 1 HELD.**
> 📌 **For the eighth consecutive pass of this KB the REFUTED lines produced the headline — and this
> pass set a record: SEVEN refutations, four of them against predictions this KB's own nomination
> commissioned.**

| id | claim | verdict |
|---|---|---|
| `166-P1` | **> 8** repos carry a time-converting licence | ✅ **HIT** — **10** (`FSL-1.1-MIT` ×1, `FSL-1.1-ALv2` ×2, `BUSL-1.1` ×7) |
| `166-P2` | **> half** of them published here as unqualified permissive / bare `NOASSERTION` | 🔴 **REFUTED decisively** — **1 of 10 (10 %)**. Nine already carried *Licensor*, *Additional Use Grant*, *Change Date*, *Change License* |
| `166-P3` | *(mine, against my own instrument)* **> ⅓** of raw token hits are false positives from `Change`/`Business` | 🔴 **REFUTED on its own falsifier** — **0 of 10**. The token channel was clean; **the GATE was dirty**, four ways (Trend 748) |
| `166-P4` | at least one time-converting repo sits in `agents/top.md` **Tier 1** | 🔴 **REFUTED** — none. `crush` is at line 14,081, far outside Tier 1 |
| `166-P5` | installed as `.git/hooks/pre-commit` and run **before** the commit, the gate **blocks ≥ 1 row** pass 166 was about to publish | 🔴 **REFUTED** — the hook is installed, fires on every commit, and **exits 0 on this pass's own output**. Appends were clean; `164-R2`'s leak stays located in the **repair**, not the append |
| `166-P6` | *(mine, against the nomination)* if the gate fires, the **first** catch is its own false positive | ⚠️ **SPLIT** — the pre-commit gate **never fired** on this pass's output, so the nomination's success condition never arose. But the new **oracle** gate's first run was **38 false positives of 39 (97.4 %)**, which is the claim's substance |
| `166-P7` | a mirror carries `isoc_eb_ai` at **NACE DIVISION** level | ⚠️ **SPLIT** — a **finer-than-section** mirror exists (57,477,044 B / 170,512 rows) and it is **not division level**: 🔴 **`J59` and `J60` are not published at all**, the finest cut is **`J58-J60`**. And the dataset named in the nomination was the **wrong one** (`166-R8`) |
| `166-P8` | the film/TV division is **> 15 points below** section J's 70.7 % | 🔴 **REFUTED** — the gap is **6.32 points** (J 62.52 % → J58-J60 56.20 %). **Direction right, magnitude 2.4× smaller**, and **3.2× smaller than North America's 20.1** |
| `166-P9` | star floor 10, no licence qualifier → **> 20** dubbing/subtitling repos | ✅ **HIT decisively** — **267** dubbing, **806** subtitling |
| `166-P10` | **< ⅓** of them permissive — i.e. a *licence* gap | 🔴 **REFUTED** — **52.8 %** and **48.0 %** permissive; **104** permissive repos ≥ 100★. `165-G1` was neither an existence gap nor a licence gap but a **probe artefact** (`166-R10`) |
| `166-P11` | **LATAM not thinnest**, ≥ 1 primary-grade in-force instrument | ✅ **HIT** — a **sixth** consecutive pass: Mexico's Federal Cinema & Audiovisual Law (pub. 2026-05-22, **Art. 29 bars AI dubbing**), the May 2026 Copyright + Labour reforms, Brazil's Decree 12,975/2026 |
| `166-P12` | four regions separate by **what** they bind; EMEA limb scored as *measurement* | ⚠️ **SPLIT 3/4** — EMEA ✅ (**the measurement limb finally holds**: 56.20 % exists), APAC ✅, LATAM ✅ (**binds the act itself**), **North America ✗ on "most code"**: the twelve verified agents are not North American, and `162-R4` forbids placing them by description language (`166-G5`) |
| `166-P13` | `repos/{owner}/{repo}` refused while `search/*` and `raw` serve | ✅ **HIT** — **fifteenth** |
| `166-P14` | **link rot < 1 %** with a real/invented control pair, via `-w`, never `-sI` | ✅ **HIT** — **0 of 26 dead (0.0 %)**. 🔴 Measured on `search/repositories` + `raw` **because `github.com` returned 403 for all 21 URLs, real and invented alike** (`165-R14` reproduced) |
| `166-P15` | a roundup misstates stars **> 20 %** or a licence outright | ⚠️ **SPLIT** — **stars arm REFUTED** a second pass (worst miss **13.37 %**: DeerFlow 75,200 claimed vs **86,805**), **licence arm HIT decisively**: `block/goose` sold as **MIT**, file is **canonical Apache-2.0, 11,341 B** — **twenty-first** consecutive pass |
| `166-P16` | nothing reported outward | ✅ **HELD** — fifteenth pass under `152-R0` |

## What the sealed file got wrong about itself

**`166-P3` named the right failure and the wrong mechanism — and that is worth more than a hit.** I
predicted my instrument would break, and it did, **four separate ways** (Trend 748). But I predicted
it would break in the **token sweep**, through the ordinary English of `Change Date` and `Business`.
**Zero of ten token hits were false positives.** It broke in the **gate** instead: a missing qualifier
check, `165-R1` applied as pattern-list order, a header found by fixed look-back, and — worst —
**`165-R9` reproduced inside the file that quotes `165-R9` in its docstring**. **The habit of
predicting one's own instrument failure is now 10 for 10; the habit of predicting WHERE is 0 for 2.**

**`166-P2` and `166-P10` failed the same way, and the nomination wrote both.** Each fused a population
claim with a defect-rate claim, and each had its **population** limb confirmed and its **rate** limb
refuted in the same direction: **the thing was there, and this KB was already handling it correctly.**
The sealed file split them from their populations deliberately *because* `165-P1` had been a SPLIT for
exactly this reason — and splitting them is the only reason the refutations are legible.

**`166-P8` is the honest loss on the data side.** I inherited the nomination's "> 15 points" without
asking whether the division it named existed. **It does not** — and the figure I could compute showed
the right direction at **less than half** the predicted size. **A prediction about the value of a cell
that is not published is not a bold prediction; it is an unchecked premise**, and it is the second
consecutive pass in which a nomination's premise about a data source was wrong (`166-R8`).

**`166-P5` is the cleanest refutation of the four nominations.** The nomination assumed the gate would
catch something in this pass's own output and treated that as success. It caught nothing, because the
appends were clean — which is what pass 165 had already concluded when it located the leak in the
repair. **The nomination asked for a demonstration of a conclusion it had already reached.**

## Series published this pass

`Pattern 486`–`487`, `Trend 744`–`751`, noise `#591`–`#598`, rules `166-R1`–`166-R11`, gaps
`166-G1`–`166-G5`. The `#525` hole persists and is again **not** repaired. `P76` was allocated and
**not used** — this pass's two recipes are `## Pattern` headings, so the `### PN` series stays at
**`P75`**.

## Population, re-measured at close

| quantity | at seal | at close | delta |
|---|---|---|---|
| total table rows | 17,774 | **17,846** | +72 |
| repo-bearing rows | 8,768 | **8,797** | +29 |
| distinct slugs | 4,135 | **4,142** | +7 |
| multi-repo rows | 105 | **106** | +1 |

**Orphan rows: 0. Placeholder rows: 0.** Repair gate: **0 defects over 4,110 single-repo rows**.
Oracle gate: **0 over-claims over 3,065 repos with a licence file read**. Both run by
`.git/hooks/pre-commit`, before the commit, per nomination 2's mandatory clause.

---

*Scored honestly at close, including against myself. Seven refutations, and the four that matter were
all against claims this KB's own nominations commissioned.*
