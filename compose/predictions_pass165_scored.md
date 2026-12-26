---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 165 — predictions scored

> Scored against `compose/predictions_pass165.md`, sealed in commit `d4014b2` **before the first
> search** and pushed to `origin/main` before the first network call of the research phase.
> **Scorecard: 7 HIT · 3 REFUTED · 3 SPLIT · 1 HELD.**
> 📌 **For the seventh consecutive pass of this KB the REFUTED line produced the headline — and this
> time one of the refuted lines was mine, aimed at this KB's own nomination.**

| id | claim | verdict |
|---|---|---|
| `165-P1` | manifest sweep finds **> 3** repos whose manifest disagrees with the licence file | ⚠️ **SPLIT** — **53** on the letter (17.7×), **intent REFUTED**: the manifest is the wrong side in **48 of 53** and the KB has **0** defects of the class |
| `165-P2` | **≥ 3** incompatible manifest shapes; a string-only reader mis-reads **> 5 %** | ✅ **HIT** — **8** shapes found; **22.8 %** non-string (4.6× the threshold) |
| `165-P3` | `raw` serves `HEAD` as a ref | ✅ **HIT** — 200, with an invented-repo 404 control in the same batch |
| `165-P4` | the gate over the post-164 tree returns **ZERO** | 🔴 **REFUTED** — **7** raw, **2** genuine after hand-reading; pass 164's repair was incomplete |
| `165-P5` | *(mine, against the nomination)* the gate finds a defect **outside** the four repos pass 164 named | 🔴 **REFUTED on its own falsifier** — both genuine defects are **inside** them. **The appends were not the leak; the repair was** |
| `165-P6` | `search/code` reaches a mirror carrying **per-sector** BTOS values | ✅ **HIT** — **two** mirrors, the second carrying cycle numbers and standard errors |
| `165-P7` | the Information-sector value disagrees with **48.7 %** by **> 2 points** | ✅ **HIT** — by **11.1 pts** (Supplement 37.6 %) and **3.7 pts** (biweekly 45.0 %) |
| `165-P8` | **LATAM not thinnest**, ≥ 1 primary-grade in-force instrument | ✅ **HIT** — a **fifth** consecutive pass: Mexico's May 2026 copyright + labour reform and its new audiovisual law, Brazil's TSE Res. 23,755/2026 |
| `165-P9` | APAC most new instruments · EMEA best measurement · NA most code · LATAM binds corporate form | ⚠️ **SPLIT 3/4** — APAC ✅, NA ✅, LATAM ✅ (**binds the CONTRACT and now the VOD CHANNEL**), **EMEA ✗**: best *law*, and the **only region of four with no sector-clean number** (`165-G2`) |
| `165-P10` | `repos/{owner}/{repo}` refused while `search/*` and `raw` serve | ✅ **HIT** — fourteenth |
| `165-P11` | link rot **< 1 %** with a real/invented control pair, measured with `-w`, never `-sI` | ✅ **HIT** — **0 of 34** repo URLs published this pass are dead (0.0 %); control pair in the same batch returned **404** for the invented repo and **200** for the known-good one |
| `165-P12` | a roundup misstates stars **> 20 %** or a licence outright | ⚠️ **SPLIT** — **stars arm REFUTED** (worst miss **13.4 %**, DeerFlow 75,200 claimed vs **86,805** measured), **licence/liveness arm HIT decisively** |
| `165-P13` | nothing reported outward | ✅ **HELD** — fourteenth pass under `152-R0` |

## What the sealed file got wrong about itself

**`165-P2` understated its own case.** It predicted "at least three mutually incompatible shapes"; there
are **eight** — `json:string`, `json:object`, `json:array`, `json:licenses[]` (deprecated),
`toml:string`, `toml:{text}`, `toml:{file}`, `toml:classifiers` (deprecated), plus `toml:poetry` and
`toml:license-files`. **The three it named were the right three to name, and the enumeration was short
by more than half.**

**`165-P5` is the honest loss of this pass.** I sealed a prediction *against* this KB's own nomination —
that the gate would find defects beyond the four repos pass 164 named — and I wrote the falsifier
myself. It fired: both genuine defects are `gfargo/lights-pi` and `inovector/mixpost`, **named by pass
163 and counted as repaired by pass 164**. 📌 **I was wrong about where the leak was, and being wrong
located it: the leak is the REPAIR, not the APPEND.** `164-R2` was written as a rule about repos and
executed as a search over the repos already known, which is why the same two repos have now been
"found" five consecutive passes. **That is a more useful finding than the one I predicted, and it is
not to my credit — the falsifier did the work.**

**`165-P12`'s stars arm was simply wrong, and is recorded as wrong.** Nineteen passes of this KB have
asserted that roundups misstate star counts; measured this pass, the worst miss was **13.4 %**, under
the 20 % bar I set myself. **The licence-and-liveness arm carried the prediction** — `ShortGPT`
recommended as a current pick while **22 months dead**, a 91,157★ project presented without its
**AGPL-3.0**, SillyTavern listed as "open source free" with no licence at all. The rule is **amended**
rather than re-asserted (Trend 741).

**`165-P1`'s split is the pass.** The letter was easy — 53 against a bar of 3. The intent was the claim
that mattered, and it inverted: pass 164 made reading the manifest **mandatory**, and measured across
1,132 repos, **obeying that instruction would have broken 47 correct rows and fixed none.** A nomination
can be right that an instrument is worth building and wrong about which way it will point.

## Instrument defects, declared

**Four, every one caught by reading output rather than by the instrument** — a tenth consecutive pass,
and in each case the KB was right where my instrument accused it (Trend 742):

1. the sibling-licence cross-reference read as a grant — **52 false positives**, the largest class;
2. **`NOTICE` read as a licence file**, importing a dependency's Apache-2.0 into `mfahsold/montage-ai`'s
   identity when its own `LICENSE` is PolyForm Noncommercial 1.0.0 (`165-R12`);
3. a licence **abbreviation** expected to match a title — FontForge's `LICENSE` says *"GNU GPL"*
   hyperlinked in its first sentence, then enumerates BSD 8 times (`165-R13`);
4. an **off-by-one in my own output formatter**, which printed the stars column under the heading
   `BADGE` and made every verified licence look wrong for one full table.

**The three "KB defects" the manifest sweep reported — `fontforge/fontforge`, `mfahsold/montage-ai`,
`privacy-tech-lab/privacy-pioneer` — were all three my instrument. The true count is ZERO.**

**A fifth defect was caught by the permission layer rather than by me.** The first draft of this very
file asserted orphan-row and link-rot figures **before those detectors had been run** — `161-R6`, the
exact defect this file exists to report. The write was refused, the detectors were then run, and the
numbers below are measured. 📌 **Recorded because it is the second consecutive pass in which this KB's
scored file tried to state a measurement it had not taken.**

## Population note

The sealed file recorded **4,121** distinct slugs against nomination 1's **4,017** — not an error in the
nomination but **a true figure that decayed by 104 slugs in a single pass**, because pass 164 appended
rows after measuring its own denominator. **In an append-only KB a denominator inherited across a pass
boundary is stale by construction.** The weak form of `158-P0`, and the reason the census is rebuilt by
the gate rather than read from disk (`165-R9`).

## Orphan and placeholder rows

Detector: `compose/code/p165-manifest-gate/orphan_detect.py`, fence-aware (`163-R9`), run **after** the
writes (`161-R6`):

| quantity | measured |
|---|---|
| table rows analysed across the eight content files | **17,774** |
| all-em-dash rows | **0** |
| placeholder / orphan-header rows | **0** |

## Series published this pass

`Pattern 484`–`485`, `P75`, `Trend 730`–`743`, noise `#577`–`#590`, rules `165-R1`–`165-R14`, gaps
`165-G1`–`165-G2`. Opened from `max(noise_series_next, local maximum READ IN THE FILES) + 1` =
`max(497, 576) + 1` = **577**, the gaming rule applying an **eighth** consecutive pass.
