# p161 — THE CONDITION COUNT

Implements the gate `160-R1` prescribed — **grant verb PLUS the count of conditions between the
grant and the warranty disclaimer** — and runs it over **the whole population** of repositories
this KB publishes as MIT (n=1,374), not a sample.

## Run order

```
python3 -I extract_pop2.py population2.json          # from the repo root
python3 -I licence_law6.py population2.json census_v4.json
xargs -P 10 -I{} ./rot.sh {} < all_pop.txt           # existence census
```

## Channel (new this pass, and it changes the cost of every future licence question)

`raw.githubusercontent.com/{owner}/{repo}/HEAD/{NAME}` returns **HTTP 200** from this environment.
Every previous pass read licences by `git clone` + `git cat-file`. The census of 1,374 repositories
takes **17 seconds** over `raw` against roughly an hour of cloning. `gh api repos/.../contents` is
still refused (`157-R3`, tenth reproduction) but **`gh api -X GET search/repositories -f q=repo:owner/name`
is SERVED**, and that is the licence **badge** channel this KB had been doing without.

`raw` is **case-sensitive** (healthcare `48-L3`): 16 filename spellings are tried in descending
frequency order.

## Six defects, every one found by READING output rather than by a control arm failing

| id | defect | what it cost |
|---|---|---|
| D1 | the conditions anchor required the **plural** | Commons Clause writes "condition"; 3 Commons-Clause repos scored `GRANT_NO_ANCHOR` instead of restricted |
| D2 | a marker **anywhere in the file** counted as a condition | `sonic-pi-net/sonic-pi`'s `LICENSE.md` is **375,542 B** of vendored third-party licences under a canonical MIT head (`158-R3`) |
| D3 | `MIT-0` has the grant verb and **no conditions clause at all** | scored unclassifiable; it is a real licence and **more** permissive than MIT |
| D4 | the MIT claim was read from the whole **LINE** | scored `vercel/satori` — cell reads "**MPL-2.0** (**not MIT** — commonly misreported)" — as a KB mislabel. **The KB was right and the instrument called it wrong.** Inflated the population by 49 and the defect count by 8 |
| D6 | whitespace normalisation does not strip **comment prefixes** | `VAST-AI-Research/UniRig` is canonical MIT with every line prefixed `# `; "to deal # in the Software" never matches |
| D8 | the grant verb is matched in **English only** | `matheusbeccalli/brazil-pollster-analysis-tool` is MIT **translated into Portuguese** (`Licenca MIT`, 1,098 B) and scored as not-MIT |

**D4 is the one worth carrying.** It is the same class as `160-R5` (a hardcoded column index) one
level up: an attribution rule applied at the wrong granularity. It did not merely add noise — it
manufactured accusations against rows that were **correct and more precise than the instrument**,
and it did so in the direction that flatters the auditor.

## What the gate still cannot do

- It reads **one** licence file per repository, the first that returns 200. `Samsung/rlottie`'s
  `COPYING` is an **index** naming `licenses/COPYING.MIT`; the gate reads the index.
- 33 repositories return **no licence file under any of the 16 spellings** and all 33 are **alive**.
  Whether they carry a licence at a path not tried is **not measured**. `161-G3`.
- The condition count is **sentence-split**, so a licence writing two conditions in one sentence
  reads as one.
