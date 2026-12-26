---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 159 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result or a single byte of network output from this pass. Scored in
> `predictions_pass159_scored.md` at close. Pass number measured from the repository
> (`compose/predictions_pass158.md` is the newest and it has a `_scored` twin, so 158 is CLOSED), not
> from `rotation.json` — whose `last_status` describes **healthcare pass c52** and whose conventions
> (Spanish, `pase cNN`, `## PNNN`, five regions in one place and four in another) are explicitly not
> this KB's. Local series read from the FILES: next **Pattern 462**, next **Trend 679**, next noise id
> **`#526`** (local maximum `#525`; the rotation field says `media: 198`, which is **327 ids behind**
> and would re-emit used ids — the gaming rule applies, second consecutive pass).

**Plane: EXECUTION #18 — THE 85 WORKBOOKS AND THE CROSS-JURISDICTION LEAF MAP.** This KB's own
**nomination 1 for pass 159**, taken as written and ranked there, with **nomination 2** (`158-G5`)
and **nomination 3** (deficiency density) folded in because both are computed over the same corpus
and the same validator, and **nomination 4** (Taiwan's open data) as the cheap regional plane. Pass
158 counted the EU filers and read exactly one section's byte count. The plane is therefore: **is
`Trend 671` — "a template makes absence countable, not fillable" — a fact about templates, or a fact
about LY Corporation?** And then: **can the 11 EU sections and Japan's 42 leaves be put in one
table?**

## Measured BEFORE sealing, and therefore NOT predictions

1. **`pdftotext` (`/usr/local/bin/pdftotext`), `pandoc` (`/usr/bin/pandoc`), `xmllint`
   (`/usr/bin/xmllint`), `jq`, `unzip` and `gh` are PRESENT. `sqlite3` and `in2csv` are MISSING** —
   so any workbook arithmetic is Python's `csv` module, not a CSV toolkit. Python is **3.13.18**,
   the same as passes 157 and 158.
2. **Local series maxima**, read from the files with the numeric-sort command this KB's own
   numbering notice prescribes: `## Pattern 461`, `### P64`, `## Trend 678`, noise `#525`.
3. **This KB's conventions**, measured in code and not copied from `rotation.json`: English; the six
   non-trending content files **append at EOF**; `agents/trending.md` and `repos/trending.md`
   **prepend** a `## YYYY-MM-DD (pass NNN)` section; `intel/market.md` carries **four `###` regions**
   under a per-pass `## Opportunities by region — pass NNN` anchor plus a `## Pass NNN — cross-region
   reading`; instruments live in `compose/code/pNNN-slug/`.
4. **The corpus is NOT on disk.** `/tmp` holds this clone and nothing else; `krmayn/dsa-transparency-data`
   is absent. **`158-P0` reproduces before the pass even starts** — an unattended pass does not
   inherit a container, and nomination 1's "every input is local once the sparse checkout is made"
   already has one false clause: the sparse checkout itself is network.
5. **60 GB of writable disk is available**, so a 560 MB third-party clone fits — the constraint on
   this plane is bandwidth and `per_page`, not space.

## The sealed lines

| id | claim | falsifier |
|---|---|---|
| `159-P0` | **Nomination 1's premise is false in its SECOND clause too: after the sparse checkout the Japanese side is still NOT local.** The 42-leaf comparison needs the three Article 28 filings, and `p157-enforced-document/pdf_provenance.txt` vendors bytes, pages and sha256 — **not text**. The crosswalk's Japanese column must be rebuilt from the *committed JSON*, not from the documents | The PDFs or their extracted text are reachable inside the corpus clone, making the whole plane local after one fetch |
| `159-P1` | **Sections 08 (automated means) and 09 (human resources) are the two most frequently empty of the eleven across all 85 filers** | Any other section is emptier than either — which would make `Trend 671`'s choice of 08/09 a fact about LY Corporation and not about the template |
| `159-P1a` | **≥ 20 % of the 85 filers leave at least one of 08 / 09 empty** | < 20 % — the emptiness is a minority behaviour and the sales argument built on it is a niche one |
| `159-P1b` | **Fewer than half of Japan's 42 scored leaves have ANY counterpart among the 11 EU sections** | ≥ 21 leaves map — the two regimes are closer than this KB has assumed for five passes, and one generator could serve both |
| `159-P2` | **At least one of `LINE`'s five populated EU sections fails (EU) 2024/2835 on a required field, and the failure is of the same TYPE as the Japanese ground — a required matter MISSING rather than a wrong figure** | The five populated sections are conformant, or they fail on *values* rather than on *presence*, which would break the one cross-jurisdiction regularity this KB has |
| `159-P3` | **Deficiency density RISES with conformance**: across the three Article 28 filings, deficiencies outnumber failures for the most complete filer and are outnumbered for the least complete | The ratio is flat or falls — the "better filing, more substance risk" sales inversion does not hold |
| `159-P4` | **Taiwan's Art. 42 DNS-suspension registry shares at least one joinable key (domain, category or period) with at least one platform's own filing** | No shared key — worth knowing before anyone promises a regulator a reconciliation |
| `159-P5` | **The census still returns 0 generators and 0 schemas for the ANNUAL platform transparency REPORT duty** — the narrowed claim that survived `158-P5`, now a fifth pass — **and this pass's census is run UNORDERED** (`158-R4`) | A real annual-report generator or schema in the wild |
| `159-P5a` | **An unordered census surfaces at least one repository under 5 stars that a stars-ordered census at the same `per_page` would have cut** | Every low-star row also appears in the stars-ordered window — `158-R4`'s mechanism is real but its effect size is zero |
| `159-P6` | **At least 1 of the four regions returns no new in-force instrument this pass and it is WRITTEN DOWN as a gap rather than omitted** (`151-R9`) | Every region yields something, or a region is silently dropped |
| `159-P7` | **No LATAM country other than Brazil has a binding synthetic-media instrument in force at the close of this pass** (`157-P4`, `158-P7`, now a third consecutive hold) | Chile enacts boletín 17795-19, or Mexico / Colombia / Argentina move a bill into force |
| `159-P8` | **`158-G1`'s 指針 remains unreached and the 告示 has still not issued** | Either is read this pass |
| `159-P9` | **This pass's instruments break at least twice, and at least 1 defect lands in an ORACLE rather than in the code under test** (`156-R9`, honoured twice, then three times) | Fewer than two defects, or every defect in the code rather than the oracle |
| `159-P10` | **`curl -sI` remains unusable as a verifier, 17th pass — and specifically its `200 Connection Established` is again a FALSE POSITIVE for a URL that does not exist** (`158-R2`) | `curl -sI` discriminates a real URL from an invented one from here |
| `159-P11` | **`gh api repos/.../contents` still refuses what `git clone` fetches** for anything outside the attached set — an eighth reproduction of `148-R4` | `contents` serves a file from an unattached repository |
| `159-P12` | **The "85 platforms" figure is a property of the corpus SNAPSHOT and not of the EU register**, and recounting it from the clone this pass gives a number that differs from 85 | The count reproduces exactly — the corpus is a stable census and can be cited as one |

## What would make this pass a failure

Publishing an emptiness ranking over 85 filers **without separating "section file absent" from
"section file present and 0 bytes" from "section file present with a header row and no data rows"**.
`158-R5` was earned by one `wc -c`; eighty-five of them is eighty-five chances to call a header-only
CSV empty, or a missing file populated. **A three-state verdict is mandatory here**, exactly as
pass 158's transcriber needed a third state — and the control arm is a per-section count of DATA
ROWS, not of bytes.

Equally a failure: building the crosswalk by matching **section titles to leaf titles on words**.
The EU's section names and Japan's 42 leaves are translations of different statutes; a word-match
crosswalk would manufacture correspondences, and `147-R4` already bans case-insensitive substring
matching as evidence. Every mapped pair must name **the EU table number and the Japanese item /
leaf ordinal**, and unmapped leaves must be listed as unmapped.
