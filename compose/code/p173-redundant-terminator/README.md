# pass 173 — the REDUNDANT-REMEDY plane

Four nominations from pass 172, all four taken, **none on a sample** — because the instruments were
timed before the seal (`git ls-remote --symref` **0.34 s**, `git log --reverse -S` **0.29 s**) and at
those rates the two sweeps that had been deferred for sampling were affordable in full.

## What is here

| file | what it is |
|---|---|
| `asof_audit2.py` | **The terminator, in the call path.** Runs the as-of attribution in four modes in one pass — `none` / `section` / `marker` / `both` — so the contribution of the `## ` heading is separable from the contribution of `Pattern 502`'s `as-of-scope` markers. `--creation` adds nomination 2's `git log --reverse -S` creation oracle, cached per (file, slug). Wired as `make term` / `make term-creation`. |
| `asof2_run.json`, `asof2_creation_run.txt` | the runs |
| `branch_census.sh`, `branch_census.tsv`, `census_slugs.txt` | **HEAD resolved for all 4,289 distinct catalogued slugs.** No sampling. |
| `branch_vs_head.sh`, `branch_vs_head.tsv` | HEAD-only vs guess-only licence read across all **147** non-standard-trunk repositories, same 12 spellings both ways |
| `licread2.sh` | the licence reader that resolves `HEAD` **and** tries the three guesses, because `173-R3` measured that HEAD-only loses more than it gains. Carries the `BSD-3-Clause-Clear` branch `173-R6` needed. |
| `classify_slugs.py`, `slug_classes.json` | separates catalogue rows from prose, from this KB's **printed negative controls** (`173-D1`) and from `gh api` **placeholders** (`173-D2`) |
| `new_licences.tsv`, `new_rows_meta.tsv`, `nonstd_licence.tsv` | the licence files read for this pass's new rows |

## The four results, in one line each

1. **Nomination 1 lands and its mandatory clause is refuted.** Bounding a claim at its own `## `
   heading takes postdating rows from **3,857 to 1** (100.0 % of the baseline). The
   `as-of-scope` markers buy **0 on top of it**, and 0 on their own on the corpus they were written
   for. **The 39 retro-annotations were not written, and that is the finding** (`173-R4`,
   `Pattern 503`).
2. **Nomination 2 splits.** The creation oracle moves the headline **7.3 points** (< 10, as sealed)
   and finds **525 corrected rows** (≥ 200, as the nomination predicted). `172-R1` is a **525-row
   class**, 13.6 % of everything `git blame` accuses here — and it still does not move the rate by
   the predicted margin.
3. **Nomination 3's first half lands at 7.4× the bar (147 non-standard trunks of 4,289), its second
   half is clean (0 upheld of 11 accused), and its PREMISE is refuted.** `172-R2`'s prescribed
   remedy — resolve `HEAD` instead of guessing — is **net −3** on the 147 repositories it was written
   for: 4 gained, **7 lost**, including a 1,069 B MIT grant this KB has published correctly since
   pass 30 (`173-R3`).
4. **Nomination 4 is UNPAYABLE and the refusal is printed.** `gh api users/⟨owner⟩` and
   `gh api repos/⟨slug⟩` are not channels in this session, and **both fail closed** — a real argument
   and an invented one return byte-identical refusals (`171-R1`'s class on two new endpoints).

## The instrument breaks, five in one pass (`173-P7`, a seventeenth consecutive pass)

- `173-D1` — this KB's own **printed negative controls** read as catalogue rows.
- `173-D2` — `gh api` **placeholders** (`OWNER/REPO`, `repos/`, `search/repositories`) read as repositories.
- `173-D3` — a control-detector keyed to the **LINE** instead of the **SLUG**, which reclassified
  three real repositories as controls, `ColinGPT9/clips-studio` among them.
- `173-D4` — a no-grant matcher that accused `xspanger3770/GlobalQuake`, whose cell reads *"The API
  reported no licence; the file says MIT"*.
- a fifth: the END-marker regex counting **11** markers where **9** were written, because it matches
  this KB's own quotations of the marker.
- plus **two** mechanisms proposed for `173-R2` (`raw` serving `master` from a repository that has no
  `master` ref) and **both killed by their own controls**. The mechanism is left undetermined.

**The KB was right in every case where the instrument accused it.**

## Reproducing

```sh
make hooks && make gate && make asof && make scope && make term
make term-creation                      # zero network calls, minutes of CPU
bash compose/code/p173-redundant-terminator/branch_census.sh out.tsv census_slugs.txt
bash compose/code/p173-redundant-terminator/licread2.sh owner/repo
```
