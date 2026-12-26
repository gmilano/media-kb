---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 158 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result or a single byte of network output from this pass. Scored in
> `predictions_pass158_scored.md` at close. Pass number measured from the repository
> (`compose/predictions_pass157.md` is the newest and it has a `_scored` twin, so 157 is CLOSED), not
> from `rotation.json` — whose `last_status` describes **healthcare pass c52** and whose conventions
> (Spanish, `pase cNN`, `## PNNN`, five regions in one place and four in another) are explicitly not
> this KB's. Local series read from the FILES: next **Pattern 458**, next **Trend 671**, next noise id
> **`#517`** (local maximum `#516`; the rotation field says `media: 198`, which is 318 ids behind and
> would re-emit used ids — the gaming rule applies).

**Plane: EXECUTION #17 — THE THREE FILINGS, SCORED AGAINST EACH OTHER.** This KB's own
**nomination 1 for pass 158**, taken as written and ranked there, with **nomination 3** (repair
`157-D2`) folded in because the repair changes every number nomination 1 asks for, and nominations 2
and 4 as the cheap secondary planes. Pass 157 recovered three real Article 28 filings and transcribed
**one**. The plane is therefore: **does the 42-leaf set look achievable when three regulated parties
are scored against the same schema, or did pass 157 measure one company's filing style?**

## Measured BEFORE sealing, and therefore NOT predictions

1. **`pdftotext` (`/usr/local/bin/pdftotext`), `pandoc` (`/usr/bin/pandoc`), `xmllint`
   (`/usr/bin/xmllint`), `jq` and `gh` are PRESENT.** Python is **3.13.18** — same as pass 157.
2. **Local series maxima**, read from the files: `## Pattern 457`, `## Trend 670`, noise `#516`.
3. **This KB's conventions**, measured in code and not copied from `rotation.json`: English; the six
   non-trending content files **append at EOF**; `agents/trending.md` and `repos/trending.md`
   **prepend** a `## YYYY-MM-DD (pass NNN)` section; `intel/market.md` carries **four `###` regions**
   under a per-pass `## Opportunities by region — pass NNN` anchor plus a `## Pass NNN — cross-region
   reading`; instruments live in `compose/code/pNNN-slug/`.
4. **The schema is 6 items / 42 scored leaves at `v2026` and 7 items / 42 scored leaves at `v2027`**,
   confirmed by running `schema_art28.items_for` — not by reading prose about it.
5. **`p157-enforced-document/` ships `transcribe.py`, `real_report_youtube.json`,
   `control_complete.json`, `coverage_matrix.py` and `pdf_provenance.txt` — and NOT the PDFs.** The
   provenance file says so in terms. The four PDFs' bytes, pages and sha256 are recorded there.

## The sealed lines

| id | claim | falsifier |
|---|---|---|
| `158-P0` | **Nomination 1's own premise — "all inputs are already on disk, no network needed" — is FALSE from here.** The container is fresh, `pdf_provenance.txt` vendors no text, and the plane cannot start without re-retrieving ~560 MB of third-party repository | The PDFs are present in the clone, or a cheaper channel than re-cloning exists. **A nomination written by an unattended pass about a disk it no longer has is a defect in the nomination, not in the pass that inherits it** |
| `158-P1` | **Meta's filing produces fewer than 10 C3 failures** against `v2026` | Meta fails comparably to Google/YouTube's 26 — which would mean the 42-leaf set is **not** achievable and pass 157's "the omission is a choice" reading is wrong |
| `158-P1a` | **LY Corporation's filing fails C1 outright** (it is keyed to no instrument) | It satisfies C1 — a 72-page document that cites nothing nevertheless lands the item count |
| `158-P1b` | **The three reports share fewer than 8 of 42 leaves in common form** | ≥ 8 shared leaves — the first evidence that a de-facto common shape is emerging without a mandated serialisation |
| `158-P2` | **With C5 repaired to test the `met` flag, the YouTube filing fails 27 checks and the CONTROL still passes 0** | The control breaks too (the repair is mine, not the document's) or the count is not 27 |
| `158-P2a` | **At least one OTHER check in `validate.py` tests presence where the ordinance requires substance** (`157-R4` generalises beyond C5) | C5 was the only one — the validator is sound everywhere else |
| `158-P3` | **Korea: the 2025 filings share ≥ 80 % of their indicators with the 2022 filings, and the drift is ADDITIVE rather than substitutive** | Churn — which would mean a generator must be re-cut every cycle and the product is a service, not a schema |
| `158-P4` | **≥ 2 of the 52 corpus directories hold a filing under an instrument this KB has never recorded** (`157-G2`) | 0 or 1 — the corpus is narrower than its directory names suggest |
| `158-P5` | **The census stays dominated by statute dumps: 0 generators, 0 schemas** for the report duty, a fourth consecutive pass | A generator or schema in the wild |
| `158-P6` | **At least 1 region returns no new in-force instrument and it is WRITTEN DOWN** as a gap rather than omitted (`151-R9`) | Every region yields something, or a region is silently dropped |
| `158-P7` | **No LATAM country other than Brazil has a binding synthetic-media instrument in force at the close of this pass** (`157-P4` held a second time) | Chile enacts boletín 17795-19, or Mexico/Colombia/Argentina move a bill into force |
| `158-P8` | **The 指針's final text (`157-G3`) remains unreachable**, and the 告示 has not issued | Either is read this pass |
| `158-P9` | **This pass's instruments break at least twice, and at least 1 defect lands in an ORACLE rather than in the code** (`156-R9`, honoured twice) | Fewer than two, or all defects in the code under test |
| `158-P10` | **`curl -sI` remains unusable as a verifier** (16th pass) and `git ls-remote` + `gh api` remain the existence channel | `curl` verifies a URL from here |
| `158-P11` | **`gh api .../contents` still refuses what `git clone` fetches** for anything outside the attached set — a seventh reproduction of `148-R4` | `contents` serves a file from an unattached repository |

## What would make this pass a failure

Scoring Meta and LY Corporation **without a control arm per report**. Pass 157's own `157-D1` was
caught only because a control existed; two of its failures were the adapter's, not the document's.
**A per-report control is not optional here — three documents means three chances to publish my own
defect as a regulated party's.** Equally a failure: reporting a leaf as ABSENT because the adapter
never looked for it. `transcribe.py`'s ABSENT discipline — write a leaf **only** where the document
supplies it — must hold for all three.
