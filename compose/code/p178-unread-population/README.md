# p178 — the INHERITED-DENOMINATOR plane

Pays pass 177's nominations **1, 2, 3 and 4**, and finds that **all five denominators those
nominations price work against are unreproducible — including the two `177-R1` itself created to
replace unreproducible ones.**

## What ran

| script | what it does | result |
|---|---|---|
| `crossprobe2.py` | nomination 2: re-probes the no-grant slugs at **every remaining cell** of the generated 85-cell space (`Pattern 516`), not a hand-typed slice. Trunks reused; `175-D4` armed. | **28,032 probes** over **584** slugs × **48** cells → **4 grants**, 3 of them `LICENCE.rst`. `404`×28,028 · `200`×4 · **`429`×0** |
| `read272.py` | nomination 1: reads **all 272** rows of the re-derived population, classifying for explicit prohibitions and the two-grant class | **272 of 272 read** · **10 prohibitions** · two-grant class **9** (the first classifier said 221 — `178-D3`) |
| `verify_new.py` | verifies this pass's candidate rows by reading the licence file over the generated space, with **`COPYRIGHT` sorted last** (nomination 3's fix applied here too) | **12 of 14 read**; 2 return nothing at any of 85 cells, one of them carrying an **`spdx_id: MIT` badge** |
| `datescope2.py` | nomination 4: classifies every `2026-12-02` citation by sub-article, **with the map written before the regex** (`177-D2`) | **181** occurrences (pass 177 published 176), **105 bare** (nomination said 101); marking-vocabulary **29** against a sealed ≥ 60 |
| `accuse.py` / `refingerprint.py` (patched) | nomination 3: `COPYRIGHT` sorted **after** every `COPYING*`/`LICEN[CS]E*` spelling, at **both** call sites (`173-R5`) | accusations **1 → 0**, agreements **196 → 197**, **none introduced**; class bounded at **1** exploitable instance in 780 records |

## The five denominators, re-derived before the seal

| stated by pass 177 | measured | |
|---|---|---|
| 287 rows | **272** rows / **271** slugs | 🔴 and `287` has **no committed derivation** — one `grep` hit, in prose |
| 588 slugs | **584** | 🔴 |
| 42 cells remaining | **48** | 🔴 |
| 50 cells missing | **56** | 🔴 |
| 101 bare of 176 | **105** of **181**, by pass 177's **own instrument, re-run unmodified** | 🔴 |

`Pattern 516`'s prose says the space is **81** cells; the code block printed beneath it yields **85**.
`81 − 31 = 50` and `50 − 8 = 42` are where nomination 2's figures come from — and 2 of the 31
(`LICENSE.MIT`, `LICENSE.other`) are not cells of the product, so the intersection is **29**.

## Channel facts, measured this pass

- `curl -o /dev/null -w '%{http_code}'` works; the proxy prints `HTTP/1.1 200 Connection Established`
  before the origin's status line, so `curl -sI` alone still cannot be read as a status.
- `eur-lex.europa.eu` → **`000`**, proxy line: `connect_rejected, HTTP 403 (this session's network
  settings don't allow this host)` — **43rd** consecutive pass. **Positive controls printed:**
  `api.github.com` → 200, `raw.githubusercontent.com/Zulko/moviepy/master/LICENCE.txt` → 200.
  Never read as a 404 (`165-R14`).
- `search/repositories` remains the only working channel for stars and last-push.
- 🥇 **The mandated web channel returned 0 novel facts across all EIGHT probes** (four global, four
  regional), against **14 novel slugs** from `search/repositories` re-pointed onto sub-layers in the
  same hour. `Trend 850`'s strongest form.

## Defects this pass introduced or found, and what happened to them

- **`178-D1`** — `verify_new.py` measured bytes with a **text-mode read**. Python's universal-newline
  translation under-reports a **CRLF** file by exactly its CR count: `GlobalBroadcastAutomation`'s
  `LICENSE` is **1,118 B** by `stat` and was reported at **1,096 B**. 🥇 **The row therefore scored
  `+1` against `Pattern 517` and read as a near-hit; against the true file it is `+23`.** `164-R6` in
  a form the rule's wording does not cover. `Pattern 523` fixes the screen and the byte source.
- **`178-D2`** — `read272.py` defaulted an unresolved trunk to **`"main"`** and reported **143 of
  272**, which would have been published as *"129 rows are unreadable"*. **None** of the 271 slugs is
  in the 780-slug fingerprint, so the default fired on all of them. Resolving `HEAD` per slug took it
  to **272 of 272**. This is `172-R2` — *a hardcoded default-branch list* — **reproduced by the script
  written to honour the carried rules.**
- **`178-D3`** — the family scan matched **`MPL` inside `IMPLIED`** and **`ISC` inside `DISCLAIM`**,
  both present in every MIT and BSD warranty paragraph, flagging **221 of 272** files as multi-grant.
  Word-bounded: **12**. Under `Pattern 512`'s criteria: **9**. **The nomination's bar of ≥ 15 is above
  the class's true size**, so it was confirmable only by the defect. `ANDA`'s third consecutive pass.
- **`178-D4`** — `crossprobe2.py` writes its summary JSON **only after the last probe**, and the run
  hung at **28,028 / 28,032**. Every number would have been lost. `crossprobe2_found.json` is
  reconstructed from the `bodies_cross2/` listing, which is the authoritative record of a 200 — and
  the lesson is `177-D1`'s in a new form: **write results incrementally, or a hang costs the run.**
- **`178-R5`** — 🥇 **`make gate` refused this pass's own first-draft row.** `ODR-DabMux`'s `LICENCE`
  names Apache-2.0 and BSD, and the draft published those as the project's licence; the gate named
  the contradiction against two rows carrying **GPL-3.0 (`COPYING`, 35,147 B)**. The catalogue was
  right: the file is a **path-bound sub-grant index** (`lib/edi/PFT` Apache-2.0, `lib/charset` BSD,
  `lib/zmq.hpp` BSD, **`lib/farsync` GPLv2+**, `lib/fec/` → another file). **`172-R3` runs backwards
  for the first time in thirteen reproductions: the census caught the prose.**

## Corrected before commit, and published as the correction rather than the draft

`verticals/solutions.md`'s first draft restated *"there is still no open broadcast MAM"* **citing a
probe it had not run**. Run: `total_count = 2` (control `= 71`), returning
`nebulabroadcast/nebula` — **GPL-3.0, 333★, pushed 2026-12-18** — which this KB has held for passes as
*"the anchor of this plane"*. **The gap is a LICENCE gap, not an existence gap.**

## Build artefacts

`bodies_cross2/`, `bodies_new/` and `bodies_272/` hold fetched third-party licence text and are
**gitignored**. ⚠️ **Every number published from them is also committed as JSON beside the script**
(`crossprobe2_found.json`, `read272.json`, `read272_scored.json`, `verify_new.json`,
`mit_formula.json`, `datescope2.json`, `datereferent.json`, `pop287.json`, `trunk_cache.json`).
