---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 162 — predictions scored

**8 HIT · 5 REFUTED · 1 PARTIAL.** Sealed in `compose/predictions_pass162.md`, commit **`538a624`**,
**pushed to `origin/main` before the first search of this pass** — verified by `git ls-remote` against
the local HEAD before any network research began. The seal convention holds for a second consecutive
pass after pass 160 broke it.

| id | claim (abbreviated) | verdict | measurement |
|---|---|---|---|
| `162-P1` | 🥇🥇🥇 `isoc_eb_ai` appears in ≥ 1 public repo reachable over `raw` | ✅ **HIT** | **503 hits** on `search/code`; `raw.githubusercontent.com` answers **HTTP 200**. Path-classified, not counted: 149 `.json`, 116 `.md`, 80 `.py`, **34 `.csv`**. **`161-G1` CLOSED.** 🔴 `total_count` reported **550** on one call and **503** on a later one in the same session — recorded, not smoothed |
| `162-P1a` | the NACE breakdown can be READ from a mirror, incl. a figure for information and communication, without touching `ec.europa.eu` | ✅ **HIT — and it corrected the citation it was testing** | `isoc_eb_ai` carries **one** `nace_r2` value (`C10-S951_X_K`) across **three** independent extracts — **no sector dimension at all**. The breakdown is in **`isoc_eb_ain2`**, whose full dictionary (50 × 63 × 6 × 36) was read from a mirror. **The figure was right and the dataset code beside it was wrong.** `162-R2` |
| `162-P1b` | the mirrored values will DISAGREE with pass 161's 62.52 % / 19.95 % pair | ✅ **HIT, and the cause is the headline** | **Eurostat archived `isoc_eb_ai` and `isoc_eb_ain2` on 2026-12-15** — eleven days before this KB quoted one. EU-wide reconciles to the digit (**`19.95`**); the replacement table gives **19.9**, rounding to one decimal. **Pass 161's figure was correct and is superseded** |
| `162-P2` | 🥇🥇 the reverse-direction defect rate **EXCEEDS 0.80 %** | 🔴 **REFUTED — and it is a headline** | **3 genuine defects in 1,244 badged rows = 0.241 %**, a third of pass 161's 0.801 %. **Mechanism: 636 of 1,270 non-permissive rows (50.1 %) are `NOASSERTION` or no-licence.** An unfalsifiable label cannot be wrong. **The reverse direction has fewer defects because it makes fewer claims** — a low error rate over non-assertions is a coverage deficit wearing a quality signal |
| `162-P2a` | the `UNKNOWN` stratum beats the `RESTRICTIVE` stratum for defect rate | ✅ **HIT** | `UNKNOWN` **3/483 = 0.621 %** against `RESTRICTIVE` **1/787 = 0.127 %** — **4.9×**, exactly as sealed, because `NOASSERTION` is host metadata rather than a reading |
| `162-P3` | 🥇 a badge-vs-cell comparison finds **MORE than 11** defective rows | 🔴 **REFUTED, and the recommendation it carried inverts** | **27 leads → 7 genuine defects, 74 % false-lead rate.** **17 of 20 false leads are DUAL-LICENSED rows where this KB is RIGHT** (`storytold/artcraft` ★44,322, `google/or-tools`, `image-rs/image`, `linebender/resvg`, the `contentauth` family) — **one SPDX field cannot hold `MIT OR Apache-2.0`**. `162-R7`. **The byte-reading census is NOT demoted** |
| `162-P4` | ≥ 1 region returns nothing relevant and is written down as an **explicit gap** | 🟡 **PARTIAL** | **Every region returned a primary publisher** — the prediction's premise failed. But a **real gap was found one level down and written down**: `162-G4`, **no media-sector breakdown for LATAM in any country**; IBGE and INEGI both returned nothing. 🔴 **Scored PARTIAL, not HIT: the gap is narrower than the claim, and claiming the HIT would be grading on a curve** |
| `162-P5` | `curl -sI` unusable; a controlled pair returns identical headers (**18th**) | ✅ **HIT (18th)** | Identical `HTTP/1.1 200 Connection Established` for `contentauth/c2pa-rs` **and** for the invented `contentauth/this-repo-does-not-exist-p162`. `git ls-remote` discriminated correctly on the same pair in the same batch |
| `162-P6` | eur-lex unreachable (**54th**) | ✅ **HIT (54th)** | `connect_rejected`, HTTP 403 at the proxy |
| `162-P7` | `gh api repos/.../contents` refuses a repo `raw`/`git` serves (**11th**) | ✅ **HIT (11th)** | Refused `contentauth/c2pa-rs`; `raw` served it |
| `162-P8` | ≥ 1 defect in this pass's own instrument, caught by READING (**20th**) | ✅ **HIT (20th), six times** | **D1** the licence-cell finder took the **title** cell — *"English Premier League"* contains **"EPL"**; **D2** `Artistic-2.0` wrongly in the restrictive list; **D3** a cell quoting *another* publisher's claim read as this KB's own; **D4** no package-metadata arm (`162-R1`); **D5** staleness not distinguished from defect; **D6** the condition count cannot see a **version boundary** (`162-R5`) |
| `162-P9` | a roundup mis-states a licence or star count, erring permissive (**17th**) | ✅ **HIT (17th)** | A roundup called `FlowiseAI/Flowise` *"51,000+ stars, MIT"*; measured **Apache-2.0** (10,541 B, canonical) at **★55,621** — **and its badge says `NOASSERTION` over a canonical licence**. A second put `bytedance/deer-flow` at 75.2k against **★86,797**. `langgenius/dify` is *"a modified Apache-2.0 with additional conditions"* in **1,801 B** |
| `162-P10` | the `search/repositories` absence/422 ambiguity recurs, and **no row is written from it** | ✅ **HIT** | **23 of 1,356** absent in the forward census and **26 of 1,270** in the reverse — including `11ty/eleventy`, `adefossez/demucs`, `RVC-Boss/GPT-SoVITS` and **`ahujasid/blender-mcp`**, all alive. **No verdict was written from any absence** |
| `162-P11` | the ACMA April 2026 report is **NOT** mirrored over `raw` | ✅ **HIT** | **3 hits, none of them the report.** Two are a bibliography entry in `pakchank/ethics_book` for *a different paper*; one is a news-brief JSON carrying the headline. 📌 **A dataset gets mirrored because people compute with it; a regulator's PDF does not, because people only cite it.** And `162-R3`: **a quoted-phrase match is not an attribution match** |

## What the refuted lines bought

**Ninth consecutive pass in which the refuted lines produce the headlines.** Both census predictions
failed, and failing told more than passing would have:

* `162-P2` assumed the unscrutinised direction would be worse. It is **three times better**, and only
  because **half the population asserts nothing**. 📌 **This KB's restrictive side is not accurate; it
  is silent.** That reframes the inverse census from an audit into a **coverage** finding, and it is
  why nomination 2 for pass 163 asks for the 483 `UNKNOWN` rows to be re-probed rather than re-graded.
* `162-P3` assumed a cheap channel could replace an expensive one. It cannot: **74 % false leads**, and
  it was **structurally blind** to the largest defect in the catalogue — `ahujasid/blender-mcp`,
  ★41,470, **absent from its own result set**.

## The single most consequential finding

`ahujasid/mcp-for-blender` and `ahujasid/blender-mcp` (**★41,470 each, byte-identical, two rows**) are
published here as **`MIT`**. Their `LICENSE` is **35,149 B of GPL-3.0**; their `LICENSE-MIT` is
canonical MIT **pinned to ≤ v2.3.4, commit `6105436`**. 🔴 **A studio embedding today's HEAD on this
KB's row takes GPL-3.0 into a product.** The condition-count gate pass 161 prescribed **passes the
file clean**, because a version boundary is not a condition. `162-R5`, gate shipped as `P73`.

## Honest limits of this pass

* **🔴 No primary host was reached.** `ec.europa.eu`, `www.acma.gov.au` and `www.abs.gov.au` are
  blocked or unprobed. **Every figure in this pass is a mirror of a named primary dataset**, carrying
  its dataset code and publication date. `162-G1`.
* **🔴 The EMEA headline is SINGLE-SOURCED.** The 70.7 % comes from **one** curated mirror. Nomination 1
  for pass 163 exists to find a second, and **until it does, the figure should be labelled as
  single-sourced wherever it is quoted.**
* **🔴 The sha256 digests handed to this pass were NOT verified.** `datasets/europe-business-ai-use`
  publishes a digest per source file. This KB has never checked a published digest it was given.
* **🔴 Four of five EMEA §J values are back-cast.** 2021–2025 carry Eurostat's `estimated` flag; only
  **2026 is clean**. The level is firm for 2026; the growth curve is a reconstruction. `162-G1`.
* **🔴 APAC's figure is secondary.** ABS *"Information, media and telecommunications" 38 % (2024–25)*
  reached this KB through a third-party summary only, and **ANZSIC Division J bundles media with
  telecom**, so APAC cannot separate media either. `162-G3`.
* **🔴 LATAM has no media-sector figure at all** (`162-G4`), and the probe that looked for it has a
  captor: **a Spanish-language query for LATAM enterprise statistics returns SPAIN** (`162-R4`). The
  Portuguese channel found Cetic.br; the Spanish channel found INE.
* **🔴 Nothing was reported outward, an ELEVENTH pass.** `152-R0`. Seven mislabelled projects, two of
  them ★41,470, and a wrong Eurostat citation. **No maintainer, no regulator, no issue. Left for a
  human.**
* **`162-P4`'s premise was wrong and it is scored PARTIAL rather than argued into a HIT.** Pass 159
  recorded that a region "answering correctly" is not the same as the instrument working; the mirror
  of that is scoring a prediction on a gap it did not predict.

## The orphan-row check

Re-run over **every** markdown table in the repository after this pass's additions, with the committed
instrument `scripts/table_hygiene.py` — **run before these numbers were written**, which is `161-R6`'s
whole lesson.

```
files           : 154
data rows       : 16858
headers         : 2680
separators      : 2680
transposed      : 234  (reported, NOT a defect -- FIX 3)
empty rows      : 0
header-as-data  : 0
```

**The brief this KB runs under warns that a row reading `| Nombre | Repo | Licencia |` has been
compiled into an entity literally named "nombre".** The detector is header-aware and reports
transposed tables separately as a non-defect (FIX 3).

**0 orphan rows, 0 empty rows, 0 header-as-data, across 16,858 data rows in 154 files** — up from
16,710 rows in 149 files at pass 161, i.e. **+148 data rows and +5 files this pass**, every one of
them carrying real repository URLs, read licences and byte counts. **No header or example row was
left as data.**
