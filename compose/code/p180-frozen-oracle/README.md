# p180 — the FROZEN-BUCKET plane

Pass 180. Nominations 1, 2, 3 and 4 all taken; **all four denominators rebuilt before the seal**
(`Pattern 527`), frozen in `rebuild.json`, `preseal_n2.json`, `preseal_n3.json`, `preseal_n4.json`
inside the seal commit.

## The finding

`make coverage` read **three** frozen things and the nomination named two:

| artefact | frozen at | named by nomination 1? |
|---|---|---|
| `p167-ownership/multi_hits.tsv` (oracle) | pass 167 | yes |
| `p173-redundant-terminator/census_slugs.txt` (census) | pass 173 | yes |
| **`gapdist.py`'s own `pass 165-174 (the last 10)`** | **pass 175, in source** | 🔴 **no** |

Rebuilding the census moves the recent/old ratio by **−0.01x**; moving the window moves it by **+1.98x**.

## Instruments

| target | script | what it does |
|---|---|---|
| `make rebuild180` | `rebuild.py` | prints every figure **both ways**, frozen and current, so the movement is attributable |
| `make coverage180` | `coverage180.py` | the remedy: census from the **working tree**, every bucket boundary **derived** from the newest pass section. Zero network, never `git blame` (`172-R1`) |
| `make stemaxis` | `stemaxis.py` | nomination 3 / `180-P4`: 17 cells absent from the 135, over 63 slugs. **0 of 1,071** |
| — | `stemcontrol.py` | `168-R1`: proves the stem probe **can** hit before its zero is published (57/63 README, 63/63 must-miss) |
| `make family` | `family.py` | `180-D6`: classify by **TITLE**, corroborate by **BYTES**. 43 bodies, 0 UNKNOWN |
| — | `verify180.py`, `verify180b.py` | read the grant file: trunk per slug (`172-R2`), **every** 200 (`173-R1`), binary (`164-R6`), flattened (`167-R5`) |
| — | `novelcheck.py` | every slug novelty-checked at **0 occurrences** before verification (`173-R7`) |
| — | `analyse.py` | `Pattern 517` screen, `Pattern 525` residue, badge-vs-file (`172-R3`) |
| — | `sat180.sh` | `175-R4` saturation, with `180-D1` and `180-D2` fixed in the call path |
| — | `preseal.py` | the four rebuilt denominators |

## Defects found in my own instruments this pass

- **`180-D1`** `--` before a grep pattern ends option parsing; `--include=*.md` became a file operand.
  222 files → 1,670. `media` 3,165 → 5,409, `LICENSE` 2,873 → 35,915. **Caught by the printed control.**
- **`180-D2`** `awk -F: '{s+=$2}'` reads the wrong field on **3 of 222** `.md` paths containing a colon.
- **`180-D3`** the must-hit control `dash packager` (1,158) is dominated by `dashboard`/`docset`.
- **`180-D4`** `verify180.py`'s status-distribution line was a malformed comprehension and printed empty;
  the `0 × 429` claim rests on the per-probe `429` branch, which prints, **not** on a distribution.
- **`180-D5`** `Pattern 517` is under-specified by three terms (title variant, year range, absent `(c)`).
- **`180-D6`** AGPL ordered before GPL **and** matched in the body: GPL-3 §13 names the Affero licence, so
  every GPL-3.0 file misfamilies. **The badge was right.**

## Exhibits

`exhibits/` holds the **43 licence bodies** read this pass, named `owner__repo::cell`, so no later pass
need take this one's word for a licence text. `stem_bodies/` is empty by result, not by omission.
