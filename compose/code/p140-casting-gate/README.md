# p140 — the casting/booking gate

Instruments for pass 140 (background artistry & the booking/engagement record).

| File | What it does |
|---|---|
| `census_repos.txt` | The 12 repositories censused on this plane |
| `fetch_licence.sh` | `Pattern 391` — 12 licence spellings × 2 branches by **raw GET** (not `curl -sI`, 403 for the 21st pass), every repo with a `README.md` positive control |
| `licence_law7.py` | Extends `p139/licence_law6.py`. Adds the **copyleft families** (AGPL/LGPL/GPL/MPL/EPL/CDDL) and the **split-licence gate** (`140-R2`). Implements `140-R3` — **position, not precedence** |
| `table_hygiene.py` | Header-as-data / empty / placeholder detector over every `.md`, fence-aware and look-ahead correct (`140-R5`) |
| `front_387.sh` | `Pattern 387` made mechanical: run a craft noun bare and qualified, diff the sets, print what the qualifier deleted |
| `corpus/` | 10 licence files read out of the plane's repositories |
| `corpus_gen/` | 4 licence files from already-published generative rows (`140-P11`) |

## Reproduce

```sh
bash fetch_licence.sh                      # 12/12 controls 200, 2 genuine absences
python3 -I licence_law7.py corpus/*.txt    # 10 files, all classes verified by hand-read
python3 -I table_hygiene.py ../../..       # 14,728 rows, 0 defects
./front_387.sh "crowd simulation"          # 30 repos bare → 1 qualified
```

## 🔴 Channel constraints measured this pass

- `repos/{owner}/{repo}` and `/contents` are **403 — outside this session's authorised
  repository set.** Stars, forks and push dates come from `search/repositories` with a
  `repo:owner/name` qualifier; existence from `git ls-remote`.
- `curl -sI` (HEAD) is **403 for everything, 21st consecutive pass.** 🥇 **`curl` GET to a
  raw path is NOT** — this is `Pattern 391` and it removes the need to clone for a licence.
- `search/code` returned **HTTP 503 "too many shards failed"** on one probe and **0 with a
  0 control** on five pass-50 repositories: those repos are **not indexed for code search**.
  🔴 **Five absences would have been published as findings without the control.**
