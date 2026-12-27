# pass 179 — the UNFETCHED-BODY plane

Nomination 1 asked for a carve-out census over *"≥ 1,000 already-fetched bodies"*. Measured before the
seal: **179 bodies were committed, the addressable ceiling was 593 slugs, and the two populations the
nomination summed share 0 members.** `.gitignore:29` keeps licence bodies *re-fetchable* rather than
*fetched* — by policy, deliberately — so the nomination priced a sweep against files this repository
guarantees are absent. `177-R1` / `Pattern 518`, sixth reproduction.

## What ran, in order

| script | what it did | key output |
|---|---|---|
| `pop_sealed.json` | population frozen **in the seal commit**, before the first search | 431 pairs / 427 slugs / ceiling 593 |
| `carveout.py` | re-fetched the 431 pairs, swept 11 word-bounded carve-out predicates | `carveout.json`, `candidates.json` (44) |
| `bespoke.py` | classified every body by family; separated template boilerplate from bespoke | `families.json`, `bespoke.log` |
| `badge69.py` | nomination 4: badges for the 69 slugs with no file **and** a positive published family | `badge69_result.json` — **22 cases**, controls printed |
| `upcase.py` | 1,540 probes at the 70 cells absent from the 85-cell product | `upcase.json` — **6 grants at `.TXT`** |
| `probe_novel.py` | `search/repositories` re-pointed one level down, novelty by **fixed string** | `novel_slugs.json` — 125 novel slugs |
| `verify_new.py` | read the licence file for 20 candidates at the 135-cell space | `verify_new.json` — 19 read, 1 ungranted |

## Defects of this pass's own instrument, all five printed

- **`179-D1`** the saturation probe manufactured **3 of its own 6 absences**: `grep -E` read `CTRL+J` as
  `CTRLLJ` (`L+` is a quantifier), read `\|` as a literal pipe, and the shell expanded `$520` to `20`.
  Fixed with `grep -F`; honest figure **90.0 % already-held**, controls 3,101 / 3,099 / **0**.
- **`179-D2`** the first boilerplate stripper removed only the Apache **§6** clause and the count moved by
  **zero** — Apache names trademarks in **§4** too. A template is not a clause (`Pattern 525`).
- **`179-D3`** the family test checked **LGPL before MPL**, so every MPL-2.0 file — which names LGPL as a
  *Secondary License* — misfamilied. **The KB had `diffusionstudio/editor` right as MPL-2.0 while this
  instrument had it wrong.**
- **`179-D4`** the wiring verifier **executed** each module to test that it parsed, launching real network
  sweeps. Use `ast.parse`, never `exec_module`.
- **`179-D5`** `verify_new.py` **returned after the first grant file** (`173-R1`, seventh reproduction).
  Five rows would have been published as `MIT`; all five are **dual MIT OR Apache-2.0**. Caught before
  publication, not after.

## Bodies

`bodies/` (430 files, 3.1 MB) is gitignored and re-fetchable from `pop_sealed.json`. **Every body behind
a published row is committed**: `exhibits/` (the 17 carve-out and refusal files quoted in the catalogue),
`bodies_new/` (the 19 verified rows) and `bodies_upcase/` (the 6 recoveries). No later pass has to take
this one's word for a licence text.
