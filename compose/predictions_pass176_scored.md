---
industry: media
region: Global
updated: 2026-12-27
---

# Pass 176 — scorecard (sealed predictions in `compose/predictions_pass176.md`, committed before the first search)

**5 HIT — 1 REFUTED (`P1`) — 3 SPLIT (`P4`, `P7`, `P10`) — 1 HIT-VACUOUS (`P3`).**

| id | claim, in one line | verdict |
|---|---|---|
| `176-P1` | nomination 1: re-fingerprinting the 780 absent slugs produces ≥ 1 accusation against a published licence cell | 🔴 **REFUTED — 1 raised, 0 upheld.** The accusation was my own spelling precedence (`176-D2`); `jgm/pandoc` is right. **The seal named this outcome as the publishable falsifier in advance** |
| `176-P2` | ≥ 50 of the 780 carry no licence file at any swept spelling | ✅ **HIT at 597 — twelve times the bar**, after 25 serial 429 re-probes flipped exactly 1 |
| `176-P3` | ≤ 1 accusation is a bare `NOASSERTION` cell | ✅ **HIT-VACUOUS — there were 0 accusations.** The substance survives independently: only 3 of 780 absent slugs carry such a cell |
| `176-P4` | nomination 3: ≥ 10 % of the 26 bare `NOASSERTION` cells are explicit refusals **and** ≥ 1 is a permissive grant | ⚠️ **SPLIT — clause 2 HIT at 9 (34.6 %), clause 1 REFUTED at 2 of 26 (7.7 %).** `175-R3` does not generalise from n = 2 |
| `176-P5` | *(sealed against nomination 4)* 0 source-available licences in the grant-by-reference sweep, against a ≥ 5 bar | ✅ **HIT at 0 of 31** — a restrictive licence is a byte EXCESS (1,806–5,556 B); the screen looks for a deficit |
| `176-P6` | *(nomination 4)* < 40 confirmed grant-by-reference **and** ≥ 5 of 9 POINTER candidates are `175-D1` false positives | ✅ **HIT on both — 31 and 8 of 9.** Qualified in-pass: 31 is a floor, the screen misses 92 rows (`176-D5`) |
| `176-P7` | *(nomination 2)* the C2PA rate is obtainable from a primary host while EUR-Lex stays unreachable | ⚠️ **SPLIT, premise wrong.** Both hosts are `connect_rejected` HTTP 403 by this session's network settings — **and this KB already holds that fact 38 times** |
| `176-P8` | ≥ 1 further instrument break beyond `176-D1`, KB right wherever it accuses — 20th pass | ✅ **HIT — four further breaks, KB right in all five** |
| `176-P9` | LATAM not thinnest on every axis — 16th pass, per axis | ✅ **HIT — first on three axes, last on none** |
| `176-P10` | ≥ 5 new agents verified by file **and** ≥ 1 third-party licence disagreement | ⚠️ **SPLIT — 10 of 10 verified; 0 disagreements on that population** |

## What the pass is for, in four lines

1. 🥇🥇🥇 **The bill came back clean.** 780 catalogued rows that `make gate` has never been able to see
   were re-fingerprinted with 23,088 probes: **189 published cells agree with the file, 1 accusation
   was raised and 0 upheld.** `172-R3` reproduces an **eleventh** time and for the first time with a
   positive result — **the oracle gap is bookkeeping, not correctness.**
2. 🥇🥇🥇 **The broadcast standards layer does not carry a readable licence.** `SMPTE/st2110-10`,
   `st2110-30` and `st2021-4` ship a byte-identical **269 B `LICENSE.md`** that **forbids reproduction**;
   `w3c/imsc`, `lottie/lottie-spec` and `creator-assertions/*` split a **specification licence** from a
   **code licence**, both by URL. **92 sub-band rows are of this shape and no pass had screened them.**
3. 🥇🥇🥇 **`NOASSERTION` carries no licence information in either direction** — over 26 bare cells it is a
   permissive grant **9** times, a refusal **2**, a source-available licence **3**. And the EU's
   **2026-12-02** date, cited here 178 times, binds **Art. 50(2) alone**: the duty that reaches a
   broadcaster has been live since **2026-08-02**.
4. 🥇🥇 **My own saturation counter counted my own methodology.** Re-pointed probes read **15/15 held**
   automatically and **11/15** by hand, because `` `\bEAD\b` `` matches `BEAD`. **Pass 175's 88.9 % is an
   upper bound** — and re-pointing one level down still **more than doubled** the genuinely-new yield
   (26.7 % against 11.1 %), so `Pattern 511` is vindicated, not dominated.

**Scoring rule honoured:** HIT only if every clause holds. `176-P3` is recorded as **HIT-VACUOUS**
because a condition on accusations cannot be tested where there are none.
