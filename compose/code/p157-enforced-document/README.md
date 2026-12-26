# p157-enforced-document — the first real Article 28 report this KB has ever read

Nomination 1 for pass 157 asked for **one real report, or proof it is unreadable from here**.
Both halves were answered: the regulator's own copies are unreachable in all three channels, and
**three real reports were recovered anyway** — vendored as PDFs inside a third-party repository.
`G66-7` is discharged at **46 passes**.

## Files

| file | what it is |
|---|---|
| `transcribe.py` | the published YouTube report → the keyed shape `p155-article28/validate.py` reads. A leaf is written **only** where the document supplies it |
| `real_report_youtube.json` | generated, **arm = as-published**. Numbers are the report's own |
| `control_complete.json` | generated, **arm = control**. Same adapter, absences filled with marked placeholders |
| `coverage_matrix.py` | which statutory provisions each of the three real reports actually cites — a measurement over locally extracted text |
| `pdf_provenance.txt` | bytes, pages and sha256 of the four PDFs, because their text is **not** vendored here |
| `verify_repos.sh` | existence (`git ls-remote`) + licence by file-read in **22 spellings** |

## Run

```sh
python3 -I transcribe.py                 # -> real_report_youtube.json
python3 -I transcribe.py --control       # -> control_complete.json
python3 -I ../p155-article28/validate.py real_report_youtube.json --revision v2026  # exit 1, 26 C3
python3 -I ../p155-article28/validate.py control_complete.json   --revision v2026  # exit 0
python3 -I coverage_matrix.py /path/to/extracted-text-dir
./verify_repos.sh krmayn/dsa-transparency-data Gtank0420/kasumigaseki-daily
```

## The result

**The real report fails 26 checks, every one of them C3 — a required matter missing.** The control,
built by the same adapter against the same schema, passes with **0 failures**. The 26 are therefore
attributable to the **document**, not to the instrument.

And the ground type matches the regulator's published ground exactly:
**公表すべき事項の全部又は一部が欠けていた** — required matters wholly or partly missing. Pass 156
reversed Pattern 448's build order on the *prediction* that presence is what gets enforced. **A real
document now confirms it on 26 counts.**

The most quotable omission is self-declared. At p.4 the report cites Article 28 (iv), then supplies
no figures and says instead: *"We will continue to collaborate with MIC to provide content
moderation data that meets the requirements of the Information Platform Act in future iterations of
this report."* **The gap is legible in the regulated artefact itself**, which is why the per-company
grounds did not need to come from the regulator.

## Instrument defects

* **`157-D1`** — `transcribe.py`'s two `publication_requirements` `ja` strings were written **from
  memory of the ordinance** instead of read from `schema_art28.PUBLICATION_REQUIREMENTS`, so **both
  C5 checks fired on the control arm as well**. The control was built to fail on nothing; it failed
  on two, and **both were mine, not the document's**. Fixed by taking the strings from the schema by
  id. *Without the control arm, these two would have been reported as the real report's defects.*
* **`157-D2`** — a defect in **pass 155's validator**, not in this pass's code. **C5 tests that a
  publication requirement is NAMED, never that it is MET.** Verified three ways with a positive
  control: both limbs asserted with `met: False` → 0 failures; the `met` key removed entirely → 0
  failures; one limb deleted → 1 failure. **So a provider can state in terms that it does not
  satisfy the machine-readability mandate and still clear C5** — and the real report is a **PDF**,
  which is precisely the limb it fails. The validator **under-reports on the one document it was
  built for.**
* **`157-D3`** — `coverage_matrix.py`'s first probe set used a bare document number (`001106451`) as
  a search token. Measured: **1,422 hits**, none of them the document — bare digits match hashes and
  ids across every language. Replaced with narrow provision regexes (`157-R1`).

## Rights — read before reusing any of this

Three layers, and they do **not** share an answer:

1. **The specification is free.** 著作権法 13 puts 法令 at item 一 and 告示・訓令・通達 at item 二
   outside copyright (measured in pass 156). The Act, the ordinance and the forthcoming 指針 are
   free to implement and redistribute.
2. **The reports are NOT free.** They are private companies' publications — ordinary copyright,
   no 13 exemption. **This is the inverse of `156-R6`**, where the licence question was the wrong
   gate because the material was non-copyrightable. Here the material *is* copyrightable, so this
   directory records **sha256, bytes and page counts and does not vendor a line of their text.**
3. **The channel is unlicensed.** All three repositories this pass depends on carry **no licence
   file in 22 spellings** (3/3). Harvest the documents; do not fork the harvester.
