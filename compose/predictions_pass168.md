---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 168 — sealed predictions

> **Written BEFORE the first search and before the first network call of this pass.** The only
> commands run before sealing were `command -v` tooling probes and `grep`/`sort`/`wc`/`python3`
> passes over files **already in the clone** — no host was touched.
> Scored in `predictions_pass168_scored.md` at close.
> Pass number measured from the repository (`compose/predictions_pass167.md` is the newest and has a
> `_scored` twin, so 167 is CLOSED), **not** from `rotation.json`, whose `last_status` describes
> **healthcare pass c52** in Spanish with `pase cNN` / `## PNNN` / four regions plus a fifth-region
> note, and which says in its own words that those conventions are not this KB's.
> **Conventions re-measured in code this pass, not copied:** `agents/top.md`, `repos/foundations.md`,
> `verticals/solutions.md`, `intel/market.md`, `intel/trends.md` and `compose/patterns.md` **append at
> EOF**; the two `trending.md` files **prepend** a dated `## YYYY-MM-DD (pass NNN)` section;
> `## Pattern N` max is **489** → this pass numbers from **490**; `## Trend N` max is **765** → **766**;
> `intel/market.md` takes a new `## Opportunities by region — pass NNN` block with **four** `###`
> regions and **no `### Global`**, followed by a `## Pass NNN — cross-region reading` block.

## 1. Measured BEFORE sealing, and therefore NOT predictions

1. **Tooling.** `python3` (**3.13.18**, unchanged passes 157–168), `jq` (**1.7**), `curl`, `gh`,
   `pdftotext`, `git` all present.
2. **Population census, re-measured locally** (`158-P0` forbids inheriting a nomination's claim about
   what is on disk): **20,477 table rows · 8,833 repo-bearing rows · 4,159 distinct slugs · 2,497
   slugs in more than one row · 108 multi-repo rows · 3,207 distinct owners.**
   🔴 **The slug count has decayed a FOURTH consecutive pass** — 4,121 (p165) → 4,135 (p166) → 4,142
   (p167) → **4,159** (p168). Append, not loss, but any nomination quoting an older figure is stale.
3. **This pass's own population, measured on disk.** `verticals/solutions.md` holds **1,985 table rows
   · 1,122 repo-bearing rows · 891 distinct slugs · 746 distinct owners** — a population **2.34×** the
   319 owners pass 167 swept on the agent layer.
4. 🥇🥇🥇 **Nomination 2's mandatory clause is FALSE about this KB's own state, and it was written by
   the pass that falsified it.** The nomination says *"`167-P4` was sealed and never scored — the
   owner-type arm of this pass is UNMEASURED and is carried forward as a debt, not as a finding."*
   `compose/predictions_pass167_scored.md` line 24 scores `167-P4` **REFUTED decisively at 1.8 points,
   with both arms of the fraction** (`Organization` 38.7 %, 29/75; `User` 36.9 %, 90/244), and the
   pass's own commit message states the same. **The debt does not exist; the measurement does.** This
   is `158-P0` one level up — a nomination's claim about what is on disk, applied to a **scored
   prediction** rather than to a corpus — and it is measured here **before the first network call**,
   which is the only reason it was not inherited. What follows in `168-P3` is the *new* owner-type
   claim, on a *different* population, and it is a prediction; the clause that calls the old one
   unmeasured is simply wrong.
5. **Noise-series floor.** Local maximum id read **in the files** is `#612`; `rotation.json` carries
   `noise_series_next: 497` and `noise_series_by_industry.media: 198`. Publishing from either field
   alone would **re-emit ids already used**. This pass publishes from **max(497, 612) + 1 = `#613`** —
   the rule `gaming` cycle 63 wrote into `rotation.json` itself.
6. **Write channel probed first.** `167-R1` (second limb) forbids reading a successful clone as push
   access. This file is committed and **pushed** before the research phase begins; if the push is
   refused the pass stops and says so rather than working for an hour against a closed channel.

## 2. Predictions — the PLATFORM-OWNERSHIP plane

> This pass takes **nomination 1** (the Reglamento, `167-G2`), **nomination 2** (platform-layer
> ownership) and **nomination 3** (the `LICENSES/` rule in the gate, in code). **Nomination 4**
> (4-digit NACE, `166-G2`) is at its **third** appearance and the nomination itself says a third
> deferral must be *recorded as a decision*; it is attempted this pass and the outcome published
> either way.

| id | claim | falsifier |
|---|---|---|
| `168-P1` | 🔴 **Nomination 2's letter is REFUTED: `UNPLACED-BY-PROBE` over the 746 platform-row owners is ≥ 35 %** — not "below 35 %, at least 28 points better than the agent layer's 62.7 %". The prose it rests on cites **named institutions** (KDE/Germany, Eyevinn/Sweden); the file's actual row population is dominated by small single-author projects, and a population statistic cannot inherit a claim made about an exemplar | < 35 % → the asymmetry is real at population scale and this pass's scepticism was wrong |
| `168-P2` | *(mine)* **the asymmetry the prose asserts is real but SCOPED**: among platform owners that are `type:org`, the placed share **exceeds 50 %**, i.e. institutions do declare a home — the nomination's error is the denominator, not the direction | `type:org` placed share ≤ 50 % → the prose is wrong on its own exemplar class too |
| `168-P3` | *(mine, the new owner-type claim)* **owner type splits placement by MORE THAN 15 points on this layer**, reversing `167-P4`'s flat 1.8 points on the agent layer — because the platform layer is where foundations and companies live | < 15 points → unplaceability is flat across owner type on **both** layers and is a property of GitHub, not of the plane |
| `168-P4` | *(mine)* **LATAM is NON-ZERO on the platform layer**, against the agent layer's controlled zero: ≥ 1 placeable LATAM owner among 746 | LATAM = 0 again → the zero is a property of M&E open source, not of the agent layer |
| `168-P5` | **Nomination 1: a `search/code` probe for `Reglamento` + `Cine y el Audiovisual` finds NO mirror of a reglamento for this law**, because the statute is ~7 months old and secondary legislation lags — in which case the finding is *the delegation is unexercised*, which is the answer a client needs. **Mandatory: the DOF nota mirror already on disk (`CoyStan/lean-mexican-law :: reviews/dof_2026_12/nota_5808619.txt`) is checked before absence is declared** | a mirror exists |
| `168-P6` | **Nomination 3: wiring the `167-R7` `LICENSES/`-shelf rule into the oracle gate changes ZERO published rows** — the first gate change in this KB adopted purely as regression protection rather than repair, because this KB already reads `COPYING`. **Mandatory: the gate is RUN before the commit and its exit code published** (`166-P5`: installation and execution are different claims) | ≥ 1 row changes → `167-R9`'s clean-pass streak was wrong |
| `168-P7` | **My own instrument breaks at least once and the KB is right wherever it accuses it — a TWELFTH consecutive pass** | instrument clean, or the KB wrong where accused |
| `168-P8` | **LATAM is not thinnest, an EIGHTH consecutive pass**: ≥ 1 primary-grade in-force instrument or verbatim article reachable this pass | LATAM thinnest on every axis |
| `168-P9` | **`repos/{owner}/{repo}` is SCOPE-gated and not path-gated — `167-R1` reproduces**: 200 for a repository `add_repo` has attached, 403 with the *"this repository"* message for one it has not, while `users/{login}` stays 403 with the *"path is not available"* message | the distinction does not reproduce |
| `168-P10` | **A secondary roundup's licence is wrong a TWENTY-THIRD consecutive pass** | every roundup licence checked is right |
| `168-P11` | **Link rot < 1 %**, measured with `-w '%{http_code}'` and a real/invented control pair, never `-sI` (`164-R11`), and never against `github.com` (403 for real and invented alike) | ≥ 1 %, or no control pair |
| `168-P12` | **Nothing is reported outward — a SEVENTEENTH pass under `152-R0`.** An unattended pass may BUILD and may not PUBLISH outward | something reported |

## 3. What would make this pass worthless

If `search/users` has stopped honouring the `location:` qualifier, `168-P1`–`168-P4` are all
unmeasurable and nomination 2 survives. **That outcome is to be published as a CHANNEL finding and
never as a fact about platform owners** (`161-R2`), and the controls exist precisely so the two cannot
be confused: a bare `user:` batch must equal the batch size, a known-positive term must exceed zero,
and a must-miss term must return zero. **Without those three in the same run, a malformed qualifier and
an unplaceable population are indistinguishable** (`167-R2`).
