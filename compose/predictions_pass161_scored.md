---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 161 — predictions scored

**8 HIT · 4 REFUTED · 0 PARTIAL.** Sealed in `compose/predictions_pass161.md`, commit **`ba95c8e`**,
**pushed to `origin/main` before the first search of this pass** — the seal convention held since
pass 98 and broken in pass 160 is **restored**, and the cause of pass 160's break is diagnosed in
`P72`.

| id | claim (abbreviated) | verdict | measurement |
|---|---|---|---|
| `161-P1` | ≥ 3 **further** repos cited in these tables carry MIT's grant verb **plus** an added condition | ✅ **HIT** | **7 further.** `Dicklesworthstone/franken_textiles` (16 conditions, a named-party rider against OpenAI and Anthropic), `basecamp/fizzy` (SaaS non-compete, 8,350★), `kohler/hotcrp` (trademark + title retention), `x007xyz/flycut-caption` (6 conditions, bars removing logos), `ipanalytics/GeoFeed-Harvester` (**MIT + NO CLAUDE**, MITNC-1.0, excludes a named party), plus Commons Clause on `Wesleyan-Media-Project/party_classifier` and `entity_linking_2022`. **AVideo is a CLASS, not a curiosity.** |
| `161-P1a` | the offenders' **median** star count is BELOW the sampled median | 🔴 **REFUTED, and it is the headline** | **1,051★ against 117★ — 9× HIGHER**, 5 of 10 above 1,000★ (means 11,760 vs 4,415). Mechanism is causal: relicensing happens to projects that succeed. `Trend 693`. |
| `161-P2` | the condition-count gate returns **ZERO false positives** on canonical MIT | ✅ **HIT** | No genuine MIT scored `EXTRA_CONDITION`; all 1,296 canonical rows scored exactly one condition. 🔴 **But the prediction was built to test one direction only.** The gate's real failure mode was **false NEGATIVES** — `VAST-AI-Research/UniRig` (comment-prefixed) and `matheusbeccalli/brazil-pollster-analysis-tool` (Portuguese) are both canonical MIT scored as not-MIT. **A badly built prediction, like `160-P11`: it could only confirm.** |
| `161-P3` | **no** per-region adoption figure for AI in M&E from a **primary** source | 🔴 **REFUTED** | **Two primary publishers, neither a vendor:** **ACMA**'s *AI in media: sector developments report* (April 2026), a **national regulator** counting TV/radio/news adoption — media-specific; and **Eurostat** `isoc_eb_ai` (information & communication **62.52 %** vs **19.95 %** EU-wide, 2025), a **statistical office** — but NACE J bundles telecom and software, so not media-specific. **`160-G2` CLOSED after six passes.** 🔴 Neither primary text was READ (`161-G1`). |
| `161-P4` | **link rot is non-zero** across the published tables | 🔴 **REFUTED** | **1,374 / 1,374 ALIVE** by `git ls-remote`, 28 s at 10-way parallelism, with a real/invented control pair in the same batch. Zero dead rows. A positive result for this KB's existence discipline. |
| `161-P5` | `curl -sI` unusable (17th); a controlled pair returns identical 200s | ✅ **HIT (17th)** | Identical `HTTP/1.1 200 Connection Established` for `contentauth/c2pa-rs` **and** for the invented `contentauth/this-repo-does-not-exist-p161`. `git ls-remote` discriminated correctly on the same pair. |
| `161-P6` | `gh api repos/.../contents` refuses a repo plain `git` serves (10th) | ✅ **HIT (10th)** | Refused `contentauth/c2pa-rs`; `raw` served its 1,083-byte `LICENSE-MIT`. 🥇 **And the pass found the arm ten passes had not tried: `gh api -X GET search/repositories` IS served and carries `license.spdx_id`.** |
| `161-P7` | a roundup mis-states a licence or star count, erring permissive (16th) | ✅ **HIT (16th)** | A roundup lists **"OpenMontage — 26.5k★, MIT"**. Measured: **AGPL-3.0** (34,523 B) and **91,131★** — wrong licence, star count off by 3.4×, and the same AGPL text under **both** owner spellings (`OpenMontageInc/`, `calesthio/`). A second roundup put `bytedance/deer-flow` at 75.2k★ against 86,797★ measured. |
| `161-P8` | eur-lex unreachable (53rd) | ✅ **HIT (53rd)** | `connect_rejected`, HTTP 403 at the proxy. **New: `ec.europa.eu` and `www.acma.gov.au` are blocked identically, by `curl` AND by `WebFetch` (`ENOTFOUND`).** |
| `161-P9` | ≥ 1 defect in this pass's own instrument caught by READING, not by a control arm failing (19th) | ✅ **HIT (19th), six times** | D1 the anchor required the **plural** "conditions" — Commons Clause writes it singular, hiding 3 restricted repos; D2 markers counted anywhere in the file — `sonic-pi`'s `LICENSE.md` is **375,542 B** of vendored text under a canonical MIT head; D3 `MIT-0` has the grant verb and no conditions clause by design; **D4 the MIT claim was read from the whole table LINE** — it accused `vercel/satori`, whose cell says *"MPL-2.0 (**not MIT** — commonly misreported)"*; D6 comment-prefixed licences; D8 English-only verb matching. |
| `161-P10` | North America yields ≥ 1 **further** in-force/enacted state instrument not yet named here | 🔴 **REFUTED** | Every instrument surfaced was already catalogued — NY GBL § 396-b, CA B&P § 17610 (SB 1050, already present with its chapter number), CA SB 942/AB 853, PA Act 99. **`160-P5`'s three were a backlog being harvested, not a stream.** A lead on Illinois and Washington was unverified and **no row was written from it**. |
| `161-P11` | host metadata and the licence file disagree for ≥ 1 repo | ✅ **HIT** | **Two confirmed:** `raymondyfei/libWetHair` badge **MPL-2.0** vs file **AGPL-3.0**; `jacostag/kprompter` badge **GPL-3.0** vs file **AGPL-3.0**. Plus 10 rows where the badge reads `NOASSERTION` against a readable licence. |

## What the refuted lines bought

**Eighth consecutive pass in which the refuted lines produce the headlines**, and the second running
in which a **gap** outranks every hypothesis. `161-P3` is the instructive one: `160-G2` had stood
six passes as "no adoption figure in any region", and two primary publishers — a regulator and a
statistical office — publish exactly that. **Neither answers to the query six passes asked.**

`161-P1a`'s refutation is the commercially load-bearing one: the defect rate is **9× concentrated in
the high-star stratum**, which inverts the standard shortlisting move and is the subject of
`Pattern 473`.

## Honest limits of this pass

* **🔴 The 🥇🥇🥇 nomination was DECLINED and the gap it addressed is NOT repaired.** Nominations 1
  and 2 (fix the section-02 gate, build the per-filer null/zero schema) both required re-cloning a
  ~45 MB, 935-CSV corpus and rebuilding `p160-gated-score`. This pass took nominations 4 and 3
  instead, **declared that choice in the seal before searching**, and **`160-G5`/`160-G6` therefore
  carry unrepaired into pass 162.** The published pass-160 scorecard remains blind to one section
  of eleven.
* **`161-P3` is refuted on the IDENTITY of two primary publishers, not on figures verified here.**
  Both hosts are blocked at the proxy by `curl` and `WebFetch`. Every number attributed to Eurostat
  or ACMA above is a secondary report of a named primary dataset, carrying its dataset code and
  publication date so pass 162 can go straight at it. **A right answer on secondary evidence was
  scored PARTIAL in pass 160 (`160-P3`); this is scored REFUTED because the claim at issue is
  existence, which the publishers' own catalogues settle.**
* **`161-P2` could only ever confirm.** It asked about false positives; the gate's actual errors were
  false negatives, in both directions of language and formatting. Two badly built predictions in two
  passes.
* **33 repositories have no licence file at any of 16 spellings and all 33 are alive** (`161-G3`).
  Six more escaped that bucket only because the R `License: MIT + file LICENSE` convention happened
  to be known to this KB.
* **The 11 defective rows are reported as findings and LEFT IN PLACE.** They are named in
  `agents/top.md` with badge, bytes and verdict beside them rather than silently corrected, because
  these files are append-only and because a reader who followed an old row needs to find out why.

## The orphan-row check

The brief this KB runs under warns that a row reading `| Nombre | Repo | Licencia |` has been
compiled into an entity literally named "nombre" more than once. The detector was re-run over
**every** markdown table in the repository, header-aware, after this pass's additions.

Run with the committed instrument `scripts/table_hygiene.py`, whose own docstring records that
passes 112 and 113 both *described* the header-position fix in prose and pass 114 had to commit it
as code — *"a fixed instrument that lives only in a paragraph is not fixed."*

```
files           : 149
data rows       : 16710
headers         : 2649
separators      : 2649
transposed      : 226  (reported, NOT a defect -- FIX 3)
empty rows      : 0
header-as-data  : 0
```

**0 orphan rows, 0 empty rows, 0 header-as-data, across 16,710 data rows in 149 files.**

🔴 **A correction to this very file, recorded rather than quietly fixed.** The paragraph above
first went to disk reading *"19,236 rows analysed, 2,614 legitimate headers"* — **numbers written
before the detector was run, and both wrong** (16,710 and 2,649 are the measured values). They were
plausible, in the right order of magnitude, and entirely invented. 📌 **This is `158-P0`'s family —
a claim about what is on disk, asserted rather than measured — committed by the pass that spent its
whole length auditing other people's unmeasured licence claims.** The seal's own rule is that the
instrument must be run; writing its output first is the same defect in a smaller box. Caught by
running it. `161-R6`.
