---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 168 — predictions scored

> Scored against `compose/predictions_pass168.md`, sealed in commit `e571ef4` **before the first
> search** and **pushed to `origin/main` before the research phase began** — the write-channel probe
> `167-R1` demands. 🥇 **It succeeded this pass, and the reason is the ORDER:** `add_repo` was called
> with `access:"push"` **before** the clone, so pass 167's experience (clone fine, push 403) did not
> recur. **The lesson is the sequence, not the outcome.**
> **Scorecard: 6 HIT · 4 REFUTED · 1 SPLIT · 1 HELD.**
> 📌 **For the TENTH consecutive pass of this KB the REFUTED lines produced the headline** — and this
> pass refutes **a nomination's description of the nominating pass's own work**, twice, before the
> first network call.

| id | claim | verdict |
|---|---|---|
| `168-P1` | **Nomination 2's letter REFUTED: UNPLACED ≥ 35 %** over the 746 platform owners | ✅ **HIT decisively** — **477 of 746 = 63.9 %**, against the nomination's *"below 35 %"*: **28.9 points the wrong side of its own threshold**, and **1.2 points WORSE** than the agent layer it was supposed to beat by 28. The prose rested on two named institutions out of 746 |
| `168-P2` | *(mine)* the asymmetry is real but **scoped**: `type:org` placed share **> 50 %** | 🔴 **REFUTED** — **196/537 = 36.5 %**. My own rescue of the prose fails too: institutions do **not** declare a home more often |
| `168-P3` | *(mine)* owner type splits placement by **> 15 points** on this layer | 🔴 **REFUTED decisively** — **1.4 points** (`Organization` 36.5 %, `User` 35.1 %), reproducing `167-P4`'s **1.8 points** on a population **2.34× larger** and **48.5 points different in composition**. 🥇 **Unplaceability is flat across owner type on BOTH layers, so it is a property of GitHub, not of either plane** — and the falsifier I wrote is the finding (`168-R9`) |
| `168-P4` | *(mine)* **LATAM is NON-ZERO** on the platform layer | ✅ **HIT** — **7 of 746**: `Brazil` 4, `Brasil` 2, `Uruguay` 1. The first non-zero LATAM owner count in this KB's owner probes. 🥇 **And the Uruguayan one builds SUBTITLING** (`URUWorks/TeroSubtitler`, MPL-2.0, 16,725 B) — exactly the limb Art. 29 leaves lawful. ⚠️ Read as a **floor**: a test oracle cannot distinguish *no location* from *a location I did not guess* |
| `168-P5` | **Nomination 1: NO mirror of a Reglamento for this law**, so the delegation is unexercised | ⚠️ **SPLIT — letter HIT, intent REFUTED, and the intent is the headline.** Letter: the exact phrase returns **5 hits and all five are the statute DEFINING the term** (controls: statute **73**, invented statute **0**) — a new captor, *the name of a reglamento inside the law that delegates to it*. 🔴 Intent: the delegation is **not** "unexercised" — transitory *cuarto* sets **180 días hábiles** from **2026-05-23** (weekday-only 180th day **2027-01-29**, true date later), and transitory *quinto* keeps the **2001 Reglamento (72 articles)** applicable, **which carries the dubbing route as a FILING**. `Pattern 490`. The mandated on-disk check was performed: the DOF nota mirror is **190,612 B**, exactly as the nomination said |
| `168-P6` | **Nomination 3: wiring the `LICENSES/` rule changes ZERO rows** | 🔴 **REFUTED IN ITS PREMISE** — there was nothing to wire. **`oracle_gate2.py` line 75 already reads `if spelling.startswith("LICENSES/"): continue`**, with `167-R7` in the docstring at line 18, and the p166 repair gate beside it matches **0** licence-file tokens. ✅ **The mandatory clause was honoured anyway: the gate was RUN and its exit code published — `0`**, over 4,127 repos / 5,287 rows against a 2,977-repo oracle, **0 defects, a SIXTH consecutive clean pass** |
| `168-P7` | **My instrument breaks ≥ once and the KB is right wherever it accuses it — a TWELFTH pass** | ✅ **HIT** — **four breaks plus a fifth at the reporting layer**, and the KB correct in all five: the falsy-empty control (`168-R1`), four region cells written from project ORIGIN (`168-R7`, `ossrs/srs` declares **Canada**), `grep doblaje` = 0 against stem `dobla` = 4 (`168-R11`), `Tetrakern` misread as dead (`168-R8`), and "absent from the sample frame" mislabelled as "probed and refused" |
| `168-P8` | **LATAM not thinnest, an EIGHTH consecutive pass** | ✅ **HIT, and first on THREE axes** — the only closed gap (`167-G2`), the only verbatim operative text, the only running statutory clock, and the only coincidence of lawful limb + regional statute + placeable regional owner. Last on authorship volume |
| `168-P9` | **`repos/{owner}/{repo}` SCOPE-gated, not path-gated — `167-R1` reproduces** | ✅ **HIT verbatim** — attached repo **200** (serves `license`, `stargazers_count`, `owner.type`); unattached **403 *"GitHub access to **this repository** is not enabled"***; `users/{login}` **403 *"This GitHub API **path** is not available"***. Three distinct responses, two distinct messages, reproduced word for word |
| `168-P10` | **A roundup's licence is wrong a TWENTY-THIRD consecutive pass** | 🔴 **REFUTED — the streak BREAKS at 22.** Four roundup licence claims checked against the file, **four correct** (`ShortGPT` MIT 1,067 B · `deer-flow` MIT 1,134 B · `VideoLingo` Apache-2.0 11,357 B · `mediacms` AGPL-3.0 33,902 B), and two roundups **declined** to claim licences they had not checked. 🥇 **The failure moved column: `RayVentura/ShortGPT` is recommended in 2026 with a last commit of 2025-02-10 — 684 days** (`168-R4`) |
| `168-P11` | **Link rot < 1 %**, with a real/invented control pair, never `-sI`, never against `github.com` | ✅ **HIT** — **22 of 22 cited repositories ALIVE by `git ls-remote`, 0 % rot**, with the invented control `gmilano/media-kb-does-not-exist-168` correctly **GONE**. On the owner axis, **1 of 746 is `UNCLASSIFIED-BY-PROBE` (0.13 %)** and that owner's repository is **ALIVE** |
| `168-P12` | **Nothing reported outward — a SEVENTEENTH pass under `152-R0`** | ✅ **HELD** — no maintainer contacted, no issue filed, nothing reported to GitHub, Eurostat, the Census Bureau, the DOF or any directory |

## What this pass learned that it did not predict

**`168-R2` is the finding of the pass, and it cost one `grep`.** Two of the four nominations inherited
from pass 167 are **false about artefacts pass 167 itself wrote** — `167-P4` was scored (nomination 2
says it was not), and the `LICENSES/` rule is in the gate's call path at line 75 (nomination 3 says it
is not). **Both errors describe as undone work the pass had just finished.** 🥇 **A nomination is a
memory, and what a pass remembers least reliably is what it did last.** `158-P0` is hereby extended
from the corpus to the KB's **own artefacts**: scored predictions, gate source, instrument code.

**`168-P6` is the most useful refutation because it refuted a premise rather than a measurement**, and
it is the **fifth consecutive pass** in which a nomination's mandatory clause would have damaged correct
work and repaired nothing. Obeying it would have produced a changelog entry for a fix to a defect that
never existed.

🔴 **And `167-R11` still needs a third term.** Pass 167's **input** fix genuinely worked — the committed
256 KB `multi_hits.tsv` let the gate run clean in this pass's **fresh clone**. But
**`.git/hooks/pre-commit` does not exist after a clone**, because git never clones hooks, so this pass
copied the committed file into place by hand before the first content commit. **`committed ≠ installed
≠ fires`**, and nomination 4 for pass 169 exists to close it.

⚠️ **One inherited arithmetic defect, corrected and bounded.** `locations.json` and this pass's
`locations_platform.json` both compute `unplaced_by_probe` as `set(owners) − placed`, where `placed`
carries **GitHub's** canonical casing and `owners` carries **this KB's**. On this pass's population the
raw field reads **479** against the true **477**. ✅ **Pass 167's figure is exonerated** — re-derived
case-insensitively it is **200 of 319 = 62.7 %**, exactly as published. **Every figure in this pass's
output is the case-folded one.**
