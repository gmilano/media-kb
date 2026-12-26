# p158-three-filings — three real Article 28 filings, scored against each other

Nomination 1 for pass 158 asked whether the 42-leaf set looks achievable when three regulated
parties are scored against one schema, or whether pass 157 measured one company's filing style.
Nomination 3 asked for `157-D2` to be repaired and the scores re-run. Both are here, because the
repair changes every number the first asks for.

## Files

| file | what it is |
|---|---|
| `transcribe_meta.py` | Meta's 47-page filing → the keyed shape. THREE states per leaf, not two |
| `transcribe_lycorp.py` | LY Corporation's 72-page filing → the same shape, mapped **by subject only** |
| `validate_v2.py` | p155's validator with C5 repaired and C7/C8/C9 added. p155's file is untouched |
| `leaf_overlap.py` | which of the 42 leaves all three filings supply, and in what form |
| `korea_stability.py` | does a reporting duty's field set stabilise? Six years of Korean filings |
| `verify_repos.sh` | existence + licence by file-read, through the channels that actually work here |
| `real_report_*.json`, `control_complete_*.json` | generated; one control arm per filing |

## Run

```sh
python3 -I transcribe_meta.py   && python3 -I transcribe_meta.py   --control
python3 -I transcribe_lycorp.py && python3 -I transcribe_lycorp.py --control
for f in real_report_youtube real_report_meta real_report_lycorp; do
  python3 -I validate_v2.py $f.json --revision v2026
done
python3 -I leaf_overlap.py real_report_youtube.json real_report_meta.json real_report_lycorp.json
python3 -I korea_stability.py /path/to/extracted-korea-dir
```

The four Japan PDFs and the eighteen Korea PDFs are **not vendored** (they are private companies'
publications). Re-fetch them from `krmayn/dsa-transparency-data`; `pdf_provenance.txt` in
`../p157-enforced-document/` carries the sha256 of all four Japan files, and this pass reproduced
all four **byte-identically**.

## The result

| filing | pages | p155 `validate.py` | `validate_v2.py` | deficiencies | leaves of 42 |
|---|---|---|---|---|---|
| Google LLC / YouTube | 15 | 26 failures | **27** (28 with `source_format`) | 1 | 16 |
| Meta Platforms | 47 | 7 failures | **9** | **9** | 35 |
| LY Corporation | 72 | 24 failures | **25** | 1 | 13 |
| *every control arm* | — | **0** | 1–2, all C5/C7 | — | — |

**Meta fails 7 of the C3 checks that fail Google 26 times.** The 42-leaf set is achievable: one
filer covers 35 of 42, and the leaves it misses are five sub-items of ordinance para 3 that it says
in terms it cannot disaggregate, plus the two AI-volume limbs it answers by cross-reference.

**Every control arm passes everything a filer can fix by writing.** The 1–2 failures each control
retains are C5-`met` and C7 — the machine-readability limb, which is a property of the FILE. That
is the one check in this validator no amount of better reporting can clear.

## The three states, and why two were not enough

Pass 157's transcriber had PRESENT and ABSENT. Meta's §6.2 cites ordinance limbs (ix) and (x),
supplies no figure, and directs the reader to two tables elsewhere in the same document. Calling
that PRESENT manufactures a pass; calling it ABSENT manufactures a failure of a kind the document
did not commit. It is recorded as `by_reference`, and the choice is worth **2 of Meta's 9
failures** — so it is declared rather than decided silently.

## Instrument defects

* **`158-D1`** — the eight appeal/reversal leaves were built into `APPEALS` and never written into
  the item. **The control arm caught it**: a control built to fail on nothing failed on exactly
  those eight. Without it, Meta would have been published as omitting the one limb it is the only
  filer to supply in full — the precise opposite of the truth. Third consecutive pass in which the
  control arm earns its cost.
* **`158-D2`** — **in the oracle, not the code.** The LY Corporation control was first built by
  filling report-level fields only, and failed 20. For a filing keyed to no instrument, what is
  absent **is the keying**, so a control has to synthesise the whole item set or it is not a
  control. Repaired; it now passes 0.
* **`158-D3`** — three census queries combining a multi-word phrase with `language:` and `stars:`
  returned **0**, where the bare terms return 3, 11 and 4,045. A positive control in the same
  batch (`ffmpeg stars:>1000` → 233) proved the channel was live. The zero was the query's.

## What this does NOT establish

The 指針's final text was **not probed this pass** (`157-G3` carried). Under `151-R9` that is a
different entry from probed-and-empty, and it is recorded as not probed.

## One more measurement, free from the same instrument

Scoring Meta's filing against **`--revision v2027`** instead of `v2026` raises it from **9 failures
to 14**, with the deficiency count unchanged at 9. The extra five are entirely structural: C1 (6
items against the required 7), the missing `art27_2_election_measures` item, and the ordinal drift
on `self_assessment` (5→6) and `ministerial_catchall` (6→7).

**A filing that is 35-of-42 complete today becomes materially less conformant on 2027-03-01 without
one figure changing.** That is `155-R2` — an item ordinal is not an identifier — priced in failures
against a real document rather than argued from the statute.
