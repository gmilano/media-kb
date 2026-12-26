# Pass 168 — the PLATFORM-OWNERSHIP plane

Instruments for the pass that measured ownership of the **platform** layer (nomination 2), closed
`167-G2` (the Mexican Reglamento, nomination 1), and found that **two of the four nominations it
inherited were false about artefacts pass 167 itself had written** (nomination 3, `168-R2`).

## What is in here

| file | what it is |
|---|---|
| `platform_owners.txt` | the 746 distinct owners of every repo-bearing row of `verticals/solutions.md` |
| `platform_owner_rows.json` | owner → row count, for weighting |
| `locsweep3.py` | the location test oracle **plus** the owner-type partition. Run: `python3 -I locsweep3.py platform_owners.txt` |
| `locsweep3.log` | the run, including the first run that **crashed on the must-miss assert** (`168-R1`) |
| `locations_platform.json` | full output: controls, partition, region hits, per-term hits, placed / unplaced |
| `verify_lic.sh` | licence verification **by file**, obeying `167-R5`, `167-R4`, `167-R7`, `167-R6`, `164-R3`, `165-R3`, `164-R11` |
| `lic_verify*.tsv` | what it read: slug, file@branch, bytes, first line, grant verb, Affero clause, verdict |
| `apache/` | the three Apache-2.0 files behind `168-R3`, kept so the claim can be re-diffed |
| `mx/` | the Reglamento evidence: `brechas.json`, `discovered.json`, `nota.txt`, `reg_lfcine.md`, and the `search/code` hit paths `A.tsv` / `B.tsv` |
| `nace/` | the Eurostat attempt — empty by design, because the host is network-blocked (`165-R14`) |
| `stars.tsv`, `linkrot.txt`, `allcited.txt` | stars / last-push, and the 22-repo liveness run with its invented control |

## `168-R1` — the reason the first run crashed, which is the reason this pass trusts the second

Pass 167's sweep wrote `ctl["must_miss_Antarctica"] = len(r) if r else -1`. **An empty list is falsy**,
so the control *passing* and the request *failing* both recorded `-1`.
`../p167-ownership/locations.json` records **`-1`**; pass 167's README and trends published *"must
return 0"*. **The control was computed and never asserted.**

`locsweep3.py` fixes both halves: `r is None` is the only failure, and **every control is asserted**.
The first run therefore crashed instead of lying, and the second returned a genuine `0`:

```
CONTROLS {"bare_batch0": [40, 40, null], "known_positive_US": [3, null], "must_miss_Antarctica": [0, null]}
```

## The owner-type partition — and why it is still not complete

`type:org` and `type:user` partition GitHub accounts **exactly**, so the two arms must sum to the
population. That sum is a control the location oracle can never have.

**Measured: `org` 537 + `user` 208 = 745 of 746, overlap 0, errors 0.**

🔴 The missing member, `Tetrakern`, returns **422 in every casing** while
`git ls-remote https://github.com/Tetrakern/fictioneer` answers **ALIVE** (control `user:Opencast`
returns 1 in the same batch). **A 422 empties both arms at once**, so an exhaustive partition has a
refusal class: `UNCLASSIFIED-BY-PROBE`, the owner-type twin of `UNPLACED-BY-PROBE` (`168-R8`).

## Result

```
PLACED   = 269/746 (36.1%)
UNPLACED = 477/746 (63.9%)     [agent layer, pass 167: 62.7%]
EMEA 137 · North America 93 · APAC 34 · LATAM 7
Organization 196/537 = 36.5%   User 73/208 = 35.1%   -> 1.4 points
Organization SHARE: 72.0%      [agent layer: 23.5%]  -> 48.5-point inversion
multi-region ambiguities 2 · errors 0 · type errors 0
```

⚠️ **Use the case-folded figures.** `locations_platform.json` computes `unplaced_by_probe` as
`set(owners) − placed`, and `placed` carries **GitHub's** canonical casing while `owners` carries this
KB's — which inflates that field to **479** against the true **477**. Pass 167's population was
unaffected (its casings agreed) so its published 62.7 % is exact. Reproduce with:

```
python3 -I - <<'PY'
import json
d=json.load(open('locations_platform.json'))
own={l.strip().lower() for l in open('platform_owners.txt') if l.strip()}
placed={x.lower() for x in d['placed']}
print(len(own-placed), 'unplaced of', len(own))
PY
```

## `mx/` — how `167-G2` closed

1. `search/code` for the exact phrase `"Reglamento de la Ley Federal de Cine y el Audiovisual"` →
   **5 hits, all of them the statute defining the term** (`B.tsv`). Controls: the statute **73**, an
   invented statute **0**.
2. `brechas.json` (37,051 B, snapshot 2026-12-13, 824 laws) → transitory *cuarto* **180 días hábiles**
   from **2026-05-23**, transitory *quinto* continuation clause, `status:
   orphaned_in_transition_window`, `replacement_deadline_date: **null**`.
   ✅ Its weekday arithmetic re-derived independently: **145 at snapshot, 155 today**, weekday-only
   180th day **2027-01-29**, true *día hábil* date later.
3. `reg_lfcine.md` (45,017 B, 72 articles) → the dubbing route, as a **filing**.
   ⚠️ `grep -c doblaje` returns **0**; the stem `dobla` returns **4**. **Probe a legal corpus by stem**
   (`168-R11`) — the 2026 statute uses the noun, the 2001 reglamement uses the verb and participle.

## Gate

The pre-commit gate is **inherited unchanged from pass 167** — nomination 3's premise that it lacks the
`LICENSES/` rule is false (`oracle_gate2.py` line 75). 🔴 **But `.git/hooks/pre-commit` does not exist
in a fresh clone**, because git never clones hooks, so this pass installed it by hand:

```
cp compose/code/p167-ownership/pre-commit .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
```

**`committed ≠ installed ≠ fires`** — the third term `167-R11` needs.

Run **twice, exit 0 both times**, and both are published because the second is the one that matters:

| run | when | repair gate | oracle gate |
|---|---|---|---|
| 1 | on the **fresh clone**, before any append — proving pass 167's committed-input fix works | 4,127 repos / 108 multi skipped / **0 defects** | 2,977-repo oracle / 5,287 rows / 947 correction rows / 66 qualified / **0 defects** |
| 2 | on this pass's **full output**, before the content commit | 4,130 repos / 109 multi skipped / **0 defects** | 2,977-repo oracle / **5,325 rows** / 958 correction rows / 66 qualified / **0 defects** |

**A SIXTH consecutive clean pass**, and run 1 is the evidence that `167-R11`'s input fix was real:
pass 166's gate could not run in a fresh clone at all.
