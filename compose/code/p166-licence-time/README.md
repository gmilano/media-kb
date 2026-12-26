# p166 — the licence-TIME census and the ORACLE gate

Three instruments. Each was wrong before it was right, and the corrections are the finding.

## 1. `census.py` → `fetch_lt.sh` → the token sweep

Nomination 1 asked whether the licence-TIME family — `FSL-1.1-MIT`, `FSL-1.1-ALv2`, `BUSL-1.1`,
and the `Change Date` / `Change License` / `Additional Use Grant` clause set — is published
correctly by this KB, now that the family has a NAME instead of the past-tense prose two
passes hunted.

Swept **all 4,135** distinct slugs × 8 licence-file spellings at `raw.../HEAD/` → **3,498
licence files** in 3,065 repos.

**Result: 10 repos carry a time-converting licence, and NINE were already catalogued
correctly**, most with *Licensor*, *Additional Use Grant*, *Change Date* and *Change License*
spelled out. The prediction was that more than half would be published as unqualified
permissive. **It is 1 of 10.** `charmbracelet/crush` is the exception pass 165 mistook for a
rule, exactly as `ahujasid/mcp-for-blender` was the exception pass 164 mistook for a rule —
**a third consecutive pass in which a nomination made mandatory on the strength of one
repository found this KB substantially clean.**

**Zero of the ten token hits were false positives**, refuting `166-P3`: `Change Date` and
`Business Source License` do not collide with ordinary English inside licence files.

The ten files are in `corpus/`. The 3,498-file sweep itself is **not committed** — it is
third-party licence text and is `.gitignore`d; re-run `fetch_lt.sh` to rebuild it.

## 2. The one real defect: `thecont1/c2pa-viewer`

Published here as **`Apache-2.0`**. The file is **Business Source License 1.1, 4,327 B** —
and its **Change License IS Apache-2.0**. The cell was the grant this repo *becomes*, written
where the grant it *is* belongs (**`166-R3`**).

The same cell already read *"🔴 4,327 B is not canonical Apache-2.0 (11,357–11,358 B); the
appendix is missing."* **The byte anomaly was detected correctly and explained by the wrong
mechanism** — a short licence file is more often a *different* licence than a *truncated* one.
This KB had already written the right rule, in `repos/foundations.md`, for `hashicorp/vault`:
*"a 5 KB licence file is itself a red flag worth probing."* **`166-R2`: a rule stated in prose
in one file and not enforced in the call path is not a rule.**

## 3. `repo_gate.py` + `oracle_gate.py` + `pre-commit`

Nomination 2 asked for the gate to be **run**, not shipped. It is installed:

```bash
ln -sf ../../compose/code/p166-licence-time/pre-commit .git/hooks/pre-commit
```

`repo_gate.py` (extended from p165) now carries the **`FSL` family, which was entirely
absent**, and drops a time-converting licence's *future* family so `FSL-1.1-MIT` is never
read as bare `MIT`.

`oracle_gate.py` is new, and exists because **the 165 gate cannot see the defect above**: it
compares this KB's rows against *each other* and fires on INTERNAL inconsistency.
`c2pa-viewer` says `Apache-2.0` in its only row, so there is nothing to contradict. **A
licence stated wrongly but CONSISTENTLY is invisible to it.** The oracle gate adds the
missing external reference: the licence **file**.

### The funnel, and the four defects in my own instrument

| stage | over-claims | rule |
|---|---|---|
| first run | **39** across 17 repos | — |
| + the QUALIFIER check the 165 gate already had | **13** | shipped without it |
| + family by **earliest title in the TEXT**, not pattern-list order | **6** | `166-R4` |
| + header = **top of the contiguous table block** | **1** | `166-R5` |
| + **rebuild** the census instead of reading it | **0** after repair | `166-R6` |

**`166-R1` is the one worth carrying.** **31 of the 38 false positives were CORRECTION TABLES
quoting the defect they fixed** — pass 161's table *"The 11, every one read by hand"* has a
column headed **`KB cell`** whose values are `MIT`, `MIT`, `MIT`. In an append-only KB that
documents its own repairs, **every honest correction permanently plants a row that is
indistinguishable, at row level, from the defect it corrected. The noise floor RISES with
every repair.** The guard is to read the table HEADER, not the row.

**`166-R6` is the most embarrassing.** `oracle_gate.py` cites *"165-R9: always rebuild the
census"* in its own docstring and then read the cached `repo_rows.json`, so a correctly
repaired row reported its pre-repair cell. **A rule in a docstring is documentation; a rule in
the call path is a gate.**

## Status

Both gates exit **0** on pass 166's output: 4,110 single-repo rows examined (106 multi-repo
rows skipped per `164-R4`), 3,065 repos with a licence file read as oracle, **0 defects**.
`166-P5` is therefore **REFUTED** — the gate blocked nothing this pass was about to publish,
and `164-R2`'s leak stays where pass 165 located it: in the **repair**, not the append.
