---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 173 — predictions, sealed before the first search

> **Plane: the REDUNDANT-REMEDY plane.** Pass 172 found that **100.0 %** of pass 171's postdating
> figure is produced by OVERREACH — a dated claim whose span never closes — and shipped
> `Pattern 502`, the `as-of-scope: BEGIN/END` marker, around its own five sections. Nomination 1
> then asks for two things at once: put the terminator **in the call path** (`166-R2`), and
> **retro-annotate the 39 historical claims** that have none.
>
> Reading `asof_audit.py` and `scope_audit.py` before sealing says those two things are not the same
> size. `scope_audit.py` already closes a claim at the next `## ` heading and reports **650 rows
> owned in-section against 1 postdating**. If a `## ` heading is already a terminator, then the gate
> needs **one line** and the 39 annotations buy **nothing measurable** — and `Pattern 502`'s
> annotation step is ceremony that a future pass will cite as a remedy while the heading does the
> work. **That is this pass's own axis, and it is sealed against the nomination that produced the
> pass** — the third consecutive pass to do so.
>
> **Order of operations, fifth consecutive pass (procedure, not event):**
> `add_repo access:"push"` → `make hooks` → `make gate` → `make asof` → `make scope` → **this seal
> commit** → first search. Measured before sealing, on a fresh full clone:
> `make hooks` reports SOURCE/INSTALLED/EXECUTABLE on `p170-symmetric-grant/pre-commit` (1,981 B);
> `make gate` exits 0 at **DEFECTS: 0 / ACCUSATIONS: 0** over 4,155 repos and 5,147 rows (oracle
> 2,888 repos, 285 withheld NEEDS-TEXT, 76 CC-ABSTAIN, 3 WAIVED); `make asof` exits 0 at **AS-OF
> ACCUSATIONS: 0**, 52 claims, 0 file-level, 48 historical, **4,408 of 7,809 rows (56.4 %)
> postdating**; `make scope` reports **40 of 52 claims overreaching**, in-section 650 rows / 1
> postdating, widest spans **1,042 / 746 / 429**.
>
> **Instrument timings measured before sealing, so the budgets below are real and not guesses:**
> `git ls-remote --symref … HEAD` = **0.34 s** per repository (and it resolves `pimcore/pimcore` to
> `2026.x` in one call); `git log --reverse -S⟨slug⟩ --format=%cI -- ⟨file⟩` = **0.29 s** per slug.
> At those rates the two sweeps nomination 1–3 wanted sampled are affordable **in full**: the
> catalogue holds **4,289 distinct slugs**, so the branch census is ~4 min at `-P6`, and only the
> **4,408** blame-postdating rows can ever flip under a creation oracle (creation ≤ last edit), so
> the re-test population is bounded without sampling. **No nomination is paid on a sample this pass.**
>
> Noise series: `rotation.json`'s `media` field reads **198** on open and `noise_series_next` reads
> **497**; the maximum noise id actually present in these files is **`#658`** (Trend 811). Pass 173
> publishes from **`max(198, 497, 658) + 1 = #659`**, never from the field — gaming's rule, and a
> **ninth** consecutive pass of stale counters it protects against. Unit counters read from the
> files: Trend **811** → 812, Pattern **502** → 503, pass dir `p173-redundant-terminator/`.

| id | claim | falsifier |
|---|---|---|
| `173-P1` | **Nomination 1, its letter.** Teaching the non-overlapping attribution to close a claim at its own section bound drops "rows that postdate their own nearest claim" from **4,408 to under 100**, and the three widest spans (1,042 / 746 / 429) go to **zero** | the figure barely moves — the overreach is not where `172-P2` measured it |
| `173-P2` | *(mine, the pass's own axis, sealed AGAINST nomination 1's mandatory clause)* **The `as-of-scope` END marker contributes ZERO, and the 39 retro-annotations are therefore ceremony.** Claim: bounding at `## ` **alone** and bounding at `## ` **plus** the committed END markers produce **identical** per-file figures, on the very sections pass 172 wrote the markers around. If so, the terminator that works is the one the gate **INFERS**, the remedy belongs in ~1 line of the call path, and `Pattern 502` must be **demoted in writing** rather than propagated to 39 more places | the markers move the figure by **≥ 1 row** on any file — the annotations earn their place and all 39 must be written |
| `173-P3` | **Nomination 2, and I seal it AGAINST the nomination.** Re-running the attribution with `git log --reverse -S` as a CREATION oracle moves the headline figure by **< 10 points** and finds **< 200** rows that were corrected rather than inserted. Reason sealed in advance: pass 172 found exactly **1** blame-accusation in 18,098 rows, which says repairs are rare, and `172-R1` is a statement about **which row** is accused, not about **how many** | **≥ 10 points** or **≥ 200** corrected rows — blame is not an acceptable proxy and every figure pass 171 and 172 published on this axis is an upper bound that must be restated |
| `173-P4` | **Nomination 3, SPLIT in the seal.** The branch census over all **4,289** distinct catalogued slugs finds **≥ 20** whose default branch is none of `master`/`main`/`develop` — **and fewer than 5** of those are rows this KB marks "no licence file" or "not determinable", because `172-R3` says the prose already closed those gaps | **< 20** non-standard trunks (`2026.x` is a curiosity, and the sweep's blind spots must be stated); **or ≥ 5** such rows, which upgrades `172-R2` from a reader defect to a catalogue defect |
| `173-P5` | **Nomination 4 is PAID, and the axis difference is named BEFORE the measurement (`172-D2`'s lesson).** The committed partition in `p168-platform-ownership/locations_platform.json` (746 owners) is joined to **owner-ACCOUNT age** from `gh api users/⟨owner⟩`, which is **not** the axis pass 172 measured (repo age on 319 localisation owners). Prediction: the age effect **does NOT reproduce** at ≥ 10 % median difference on owner-account age, localising `172`'s finding to repo age | it reproduces at ≥ 10 % in the same direction (unplaced older) — the effect is a property of owners, not of repositories, and every sourcing filter in this KB is skewed |
| `173-P6` | **`predictions_pass172_scored.md` DOES NOT EXIST, and no gate in this KB watches for it.** Claim: of the 47 passes since the scored-file convention began at 126, **exactly one** (172) is missing its scored file, and the convention is enforced by nothing but habit | more than one pass since 126 is missing one, or a gate already checks |
| `173-P7` | **My instrument breaks ≥ once, and wherever it accuses this KB the KB is right — a SEVENTEENTH consecutive pass** | the instrument is clean, or an accusation against the KB is upheld |
| `173-P8` | **LATAM is not the thinnest region, a THIRTEENTH consecutive pass** — and thinnest is said **per axis**, never as a global word (`167`) | LATAM thinnest on every axis measured |
| `173-P9` | **A secondary roundup is wrong about licence, stars or last-push again** | every roundup claim checked is correct on every column |
| `173-P10` | **Link rot < 1 %** across every repository this pass cites, by `git ls-remote` with a real/invented control pair **printed**; `curl -sI` used **only** against `raw.githubusercontent.com` (`171-R1`) and never against `github.com` | ≥ 1 % rot, no printed control pair, or `curl -sI` used as a verifier against `github.com` |
| `173-P11` | **Every region that returns nothing is written down as an informed gap, by name, with the query that found nothing** — `Japan`, `Argentina`, `Colombia` are the standing three | a region returns nothing and the file is silent about it |
| `173-P12` | **Nothing reported outward — a TWENTY-SECOND pass under `152-R0`.** An unattended pass may BUILD and may not PUBLISH outward | anything is filed, mailed or reported |

## What would make this pass worth reading

`173-P2` is the whole point. Pass 172 proved the defect (100 % overreach) and then shipped **two**
remedies in one breath: a marker in the files and a nomination to spread it to 39 more places. Only
one of them can be measured, and it is the cheaper one. If the `## ` heading already terminates a
claim, then writing 39 annotations is work that produces **no change in any number this KB prints**,
and a later pass will cite `Pattern 502` as the fix while the heading quietly does the fixing. This
KB has a name for a rule that lives in prose and not in the call path — `166-R2` — and nomination 1
says so about `Pattern 502` itself. The honest test is to put the bound in the gate **twice**, once
inferring the terminator and once reading it, and print both columns.

`173-P3` and `173-P1` interact, and the interaction is sealed here because it is the kind of thing
that looks like a finding afterwards. A creation date can only be **earlier** than a last-edit date,
so the creation oracle can only ever **lower** the figure — which means the 4,408 rows are the
entire re-test population and nomination 2's "≥ 200 of the 4,401" is bounded by it. But if `173-P1`
lands, the population nomination 2 is asking about **stops existing**: there is no 4,401 to move
10 points, because section-bounded attribution leaves under 100 rows attributed-and-postdating at
all. Both are therefore measured **on the unbounded attribution**, apples to apples, and the bounded
figure is reported separately.

## What this pass is NOT doing, and why

- **Sampling.** Both sweeps are run in full; the timings above are why (`0.34 s` and `0.29 s`).
- **Retro-annotating the 39 claims before measuring whether annotations do anything** — that is
  `173-P2`'s question, and doing the work first would answer it by assumption.
- **Editing any historical dated claim** (`171-R2`): terminators, if they turn out to earn their
  place, are **annotations placed beside** a claim, never edits to it.
- **`워터마크` as a probe** (`171-R10`), **`"MAM"` as a probe** (`171-R6`), **a bare 법령ID**
  (`172-R7`), **`git blame` as a creation date** (`172-R1`), **a hardcoded default-branch list**
  (`172-R2`), **`curl -sI` against `github.com`** (`171-R1`).
- **Reporting anything outward** (`152-R0`, twenty-second pass).
