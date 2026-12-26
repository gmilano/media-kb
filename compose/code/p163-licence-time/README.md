# p163 — THE DIGEST, THE SECOND MIRROR, AND THE LICENCE SWEEP

Three arms, two network channels, one pass. All three nominations from pass 162 were TAKEN.

## Run order

```
# from the repo root
python3 -I compose/code/p162-mirror-and-inverse/extract_nonperm.py \
        compose/code/p163-licence-time/population_nonperm.json
python3 -I compose/code/p161-condition-count/extract_pop2.py \
        compose/code/p163-licence-time/population_mit.json

# control arm FIRST, always -- see "the control that was not a control" below
python3 -I sweep.py control_pop.json UNKNOWN control_out.json

python3 -I sweep.py population_nonperm.json UNKNOWN unknown_sweep.json
python3 -I sweep.py population_mit.json     MIT     mit_sweep.json
python3 -I adjudicate_unknown.py unknown_sweep.json population_nonperm.json unknown_adjudicated.json
python3 -I conflict_census.py    conflicts.json
```

## Results

| arm | population | probes | elapsed | headline |
|---|---|---|---|---|
| UNKNOWN (nomination 2) | 488 rows | 9,760 | 52.6 s | **171 licence files (35.0 %)**, of which **8 genuine defects** |
| MIT (nomination 3) | 1,384 rows | 27,680 | 144.9 s | **ZERO** further time-scoped grants — `163-P3` **REFUTED** |
| digests (nomination 1) | 3 files | 3 | — | **3 of 3 verify** — the first digest this KB has ever checked |
| second mirror (nomination 1) | 3 dataset codes | ~60 | — | `Keimeno/world-economy-model`, **70.7 % reproduced exactly** |

Zero network errors in 37,443 probes.

## Channel notes, measured this pass

* `raw.githubusercontent.com` serves at **200**, is **case-sensitive**, accepts **`HEAD` as a ref**, and
  returns a **14-byte body** on 404.
* **`curl -sI` is broken on ONE HOST, not as a method** (`163-R8`). Three-way control, two hosts:
  on `raw` it answers 200 / 404 / 404 for a real file, an invented file and an invented repo; on
  `github.com` this proxy answers **403 to everything**. Eighteen passes carried the rule without
  separating the two.
* `gh api repos/{owner}/{repo}` is **refused** for out-of-scope repositories; `search/repositories`
  and `search/code` **serve the same repositories** (`161-R2`).
* `gh api -X GET search/code` returned HTTP **503 `too many shards failed`** once. **Not a zero.**
* **`-repo:gmilano/media-kb` is mandatory.** Self-inflation: 14.8 % / 20.0 % / **31.3 %** across the
  three dataset codes — **largest on the rarest code**.
* `cetic.br` **does not resolve** in this session.

## The three instrument defects, all caught by READING OUTPUT (`163-P7`)

1. **`relicens` is canonical boilerplate in FOUR licence families** — GPL-3.0 §7 (*"permits
   relicensing or conveying"*), the AGPL-3.0 preamble, **GFDL §11 (a section titled `RELICENSING`)**,
   and bespoke prohibition clauses (Remotion). Tested against **eight** canonical texts it fired on
   **2 of 2** copyleft controls while every other pattern was clean on all eight. **The first fix
   stripped one phrase and was insufficient**; the pattern is **retired**, not patched.
   *It is kept in `TIME_SCOPED` deliberately so the stored results stay reproducible — it is excluded
   at analysis time, which is only possible because each hit records WHICH pattern matched (`163-R9`).*
2. **The sweep stopped at the first licence file**, reproducing `158-R3` inside an instrument written
   to find *second* licence files: `blender-mcp` answered `LICENSE` (35,149 B of GPL-3.0) on probe 1,
   so `LICENSE-MIT` — the entire reason nomination 3 exists — was never fetched. Fixed: **all 20
   spellings, always**.
3. **The control that was not a control.** The first boilerplate run used `blender-mcp/LICENSE-MIT` —
   the known positive — as its canonical MIT specimen, and scored three **true** positives as
   boilerplate. 📌 **A control arm drawn from the population under test is not a control.**

A fourth defect sits in `conflict_census.py` and is **reported, not hidden**: its negation list misses
*"published elsewhere as MIT"*, *"MIT grant verb ABSENT"*, *"MIT-ish … are wrong"* and *"documented MIT
carve-out"*, so **3 of its 4 conflicts are correct rows mis-scored**. Nomination 1 for pass 164 must fix
this before re-running, because a false finding and a true one are the same shape.

## Files

| file | what it is |
|---|---|
| `sweep.py` | the 20-spelling licence probe + time-scope scanner |
| `adjudicate_unknown.py` | splits "asserts absence" from "mentions NOASSERTION" — the defect that makes 171 into 8 |
| `conflict_census.py` | per-repo licence-claim census across the three catalogue files |
| `control_pop.json` / `control_out.json` | the control arm: 2 positives, 1 hard negative, 1 badge-null, 1 dual-file |
| `ace_pop.json` / `ace_out.json` | the 20-spelling zero for `fspecii/ace-step-ui`, run with the working control |
| `unknown_sweep.json`, `mit_sweep.json` | full results, every probe |
| `mit_nofile.json` | the 64 MIT-published repos with no licence file at 20 spellings |
| `digests/*.csv` | the three digest-verified SDMX-CSV responses |
| `mirror2/ai-use.csv` | the second mirror's built table — holds BOTH NACE vintages |
| `mirror2/keimeno_fetch.py` | proof the second mirror issues the identical SDMX key |
| `mirror2/fichamento.md`, `mirror2/lacunas.md` | the two LATAM mirrors of *TIC Empresas 2025* |
| `mirror_hits.txt` | every `search/code` hit for the three dataset codes, with paths |
