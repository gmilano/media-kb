---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 160 — predictions scored

**7 HIT · 5 REFUTED · 1 PARTIAL.** Sealed in `compose/predictions_pass160.md`, commit `ab465dc`,
pushed to `origin/main` **before the first search of this pass**.

| id | claim (abbreviated) | verdict | measurement |
|---|---|---|---|
| `160-P1` | the five designated VLOPs split into exactly two populations, none in the 25–75 % band | 🔴 **REFUTED** | **CONTINUUM under all three weightings.** Row-weighted 2 in band (Pinterest 60.5, Roblox 54.5); section-weighted 3; section-median 1. Verdict stable, ranking not. |
| `160-P1a` | the AI-limb 4-vs-1 split does NOT reproduce across all 11 sections | ✅ **HIT** | Gated on `{ALL, VLOP_ONLY, PLATFORM, HOSTING}`, **all five** supply something in §08: 194/212, 17/41, 14/35, 12/35, 2/35. Pass 159's "four supply nothing" was a narrower gate. |
| `160-P2` | ≥ 10 both-convention filers are per-table (consistent within a table) | 🔴 **REFUTED** | **5 per-table vs 51 per-cell**, of 56 both-convention filers. The separator is per-cell 91 % of the time. |
| `160-P3` | Peru's 31814 regulation carries transparency but NOT a labelling duty | 🟡 **PARTIAL** | Correct on three concordant secondary sources — DS 115-2025-PCM Art. 25.2, labelling `se puede incluir`, in force 2026-01-22. 🔴 **Primary text never read:** `busquedas.elperuano.pe` ENOTFOUND (`160-G1`). A right answer on insufficient evidence is not a HIT. |
| `160-P4` | ≥ 10 of 85 filers disagree with the vendored template on column count or order | ✅ **HIT** | **19 of 85** (12 count, 17 order). Order tested only where header vocabulary overlaps, per `159-R4`; 11 filers had ≥ 1 untestable section. |
| `160-P5` | North America again returns no new in-force AI-media instrument | 🔴 **REFUTED** | **Three.** NY synthetic-performer duty in force 2026-06-09 ($1k/$5k, no media exception); CA SB 942/AB 853 operative 2026-08-02; PA Act 99 of 2026 signed October. **`159-G1` was a probe artefact.** |
| `160-P6` | `curl -sI` unusable; a controlled `git ls-remote` pair discriminates | ✅ **HIT (16th)** | `curl -sI` → identical `HTTP/1.1 200 Connection Established` for the real repo **and** the invented `johnou/this-repo-does-not-exist-p160`. `ls-remote` served a SHA for one, refused the other. |
| `160-P7` | `gh api repos/.../contents` refuses a repo `git` serves | ✅ **HIT (9th)** | `gh api repos/WWBN/AVideo/contents/LICENSE` → *"GitHub access to this repository is not enabled for this session"*; `git cat-file` served 1,155 bytes. |
| `160-P8` | a roundup mis-states a licence or star count, erring permissive | ✅ **HIT (15th)** | Roundups disagreed on OpenHands (86.9k vs 89k), put Dify under plain MIT (it is the Dify OSS Licence), described an **AGPL-3.0** repo as a self-hosted studio without naming the licence; one aggregator admits a list "pairs project names with the wrong repositories". |
| `160-P9` | eur-lex remains unreachable — 52nd pass | ✅ **HIT (52nd)** | `connect_rejected`, HTTP 403 at the proxy. |
| `160-P10` | ≥ 1 instrument defect caught by READING, not by a control arm failing | ✅ **HIT (18th), three times** | (a) `p159/zero_vs_blank.py` hardcodes `r[5:]`/`rows[1:]` though v3 measures `lead_col` per file → 35-vs-56 undercount; (b) §02's "supplied" verdict scores the optional `Contextual information` column, so LinkedIn reads 0/107 while carrying a full dictionary (`160-G6`); (c) **this pass's own orphan-row detector**, v1, flagged the two `\| Nombre \| Licencia \|` rows in the 2026-07-02 history blocks — both **legitimate table headers** with a separator and nine data rows beneath. Acting on it would have deleted a valid header from an append-only file. Fixed to be header-aware: **19,001 rows, 2,595 headers, 0 orphans.** |
| `160-P11` | the designated-VLOP roster has moved; the set read is not byte-identical to the vendored list | 🔴 **REFUTED** | The vendored list is **unchanged** (30 services, ChatGPT included) because the corpus itself is unchanged. The *falsifier as written* — an unchanged roster — occurred. |
| `160-P12` | the corpus re-clone returns a different HEAD; ≥ 1 section file changed | 🔴 **REFUTED** | Replaying v3 on a **fresh clone** reproduced `section_census_v3.json` **md5-identically** (`1d20c1af…`), 0 differing cells across 85 filers. 🔴 Pass 159 never recorded a HEAD, so only counts were comparable (935 = 935; 45 MB vs a recorded "57 MB", unattributable). |

## What the refuted lines bought

**Seventh consecutive pass in which the refuted lines produce the headlines**, and the first in which
a refuted **gap** outranks every refuted hypothesis. `160-P5` is the instructive one: `159-G1`
recorded "no instrument found" and this pass sealed that it would repeat. It did not. 📌 **A gap is a
claim about the world that looks like a claim about one's own coverage, and it ages worse than a
hypothesis because nobody re-tests it.**

`160-P1`'s refutation is the load-bearing one commercially: there is **no compliant/non-compliant
switch** to sell against this template, only a graded scorecard — and `160-R3` says such a scorecard
is undefended unless the weighting rule ships with it.

## Honest limits of this pass

* **`160-P3` is a right answer on weak evidence** and is scored PARTIAL for that reason alone.
* **`160-P11` was unfalsifiable through the channel used.** Reading the roster *from the corpus* can
  only ever reproduce the corpus. Testing whether the Commission's live designation list has moved
  needed a different channel, and that channel was not opened. The prediction was badly built, not
  merely wrong.
* **The scorecard published this pass is blind to §02 and mis-measures it where it can see it**
  (`160-G5`, `160-G6`). Nomination 1 for pass 161 exists to fix exactly that, and its falsifier is
  whether the fix overturns `160-P1`'s refutation.

## A note on the orphan-row check

The brief this KB runs under warns that a row reading `| Nombre | Repo | Licencia |` has been
compiled into an entity literally named "nombre" more than once. This pass therefore ran a detector
over **every** markdown table in the repository, not only the rows it added.

**Result: 19,001 rows analysed, 2,595 of them legitimate headers, 0 orphan or placeholder rows.**

The detector's **first** version reported 2 orphans, both in the oldest preserved history blocks.
They were false positives — real headers, each followed by a separator row and nine real data rows.
📌 **Two consecutive passes have now shipped a row-level detector that was wrong in the permissive
direction, and in both cases the fix was to teach it the file format rather than to edit the
corpus.** The rule earned: *a detector that proposes an edit to append-only history is to be
suspected before the history is.*
