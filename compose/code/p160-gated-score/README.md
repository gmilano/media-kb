# p160-gated-score — the gated scorecard, the null/zero separator, and the conformance test

Pass 160 took nominations 1, 2 and 4 from pass 159 (all computed over the same corpus) plus
nomination 3 as the regional read. **Three of the four predictions these instruments test were
refuted.**

## Files

| file | what it is |
|---|---|
| `score_gated.py` | **the scorecard.** Imports `scan` from `../p159-leafmap/census_sections_v3.py` rather than re-implementing it. Defines *binding* as `{ALL, VLOP_ONLY, PLATFORM, HOSTING}` and counts `UNMARKED`/`FREETEXT`/`NOCOL` separately — never as binding (`160-R4`) |
| `weighting.py` | **`160-R3`.** The same scorecard row-weighted, section-weighted and section-median, with the dominant section's share of the denominator beside each. The verdict is stable; the ranking is not |
| `separator.py` | **the null/zero separator** (nomination 2), built on v3's *measured* `lead_col`/`header_row`, never on a constant. Emits a per-table vs per-cell verdict per filer |
| `conformance.py` | **nomination 4.** The 85 filers against the Commission's own vendored Annex I part-templates, with COUNT and ORDER as **separate** verdicts because 15 of 85 filers localise their headers (`159-R4`) |
| `replay_v3.json` | v3 replayed on a fresh clone — **md5-identical** to `../p159-leafmap/section_census_v3.json` |
| `scorecard.json`, `weighting.json`, `separator.json`, `conformance.json` | generated |

## The control arm

`../p159-leafmap/zero_vs_blank.py` is **kept unchanged and re-run** on this pass's corpus. It
reproduces pass 159's published **35** both-convention filers exactly, while `separator.py` gives
**56**. That reproduction is what makes the 35→56 difference a *correction attributable to the
geometry fix* rather than a disagreement between two passes. **Do not "fix" the control arm.**

## Run

```sh
git clone --filter=blob:none --no-checkout --depth 1 \
    https://github.com/krmayn/dsa-transparency-data corpus      # HEAD dc3ecd4d7637, NO LICENCE
cd corpus && git sparse-checkout init --cone && git sparse-checkout set harmonised-reports
git checkout HEAD -- harmonised-reports        # 45 MB, 935 CSVs under harmonised-reports/extracted
git cat-file -p HEAD:vlop-dsa.json > ../vlop-dsa.json    # 30 designated services
cd .. && git clone --depth 1 \
    https://github.com/johnou/dsa-transparency-report-generator gen   # MIT, 11 vendored templates

python3 -I score_gated.py corpus/harmonised-reports/extracted vlop-dsa.json --json scorecard.json
python3 -I weighting.py
python3 -I separator.py
python3 -I conformance.py
python3 -I ../p159-leafmap/zero_vs_blank.py corpus/harmonised-reports/extracted   # control arm
```

## Known defects, declared rather than fixed

* **`160-G5` — the scorecard is BLIND to section 02**, which carries no applicability column at all
  (`160-R2`: the template is a *third* schema, not two). It reports `0/0`, not "cannot see".
* **`160-G6` — §02's `supplied` verdict scores the wrong column.** The only field right of the lead
  is the optional `Contextual information`, so LinkedIn reads 0/107 while visibly carrying a full
  category dictionary, and Pinterest's 100/100 reflects who wrote notes. **Excluded from every
  published figure this pass; not corrected in code.** Nomination 1 for pass 161.
