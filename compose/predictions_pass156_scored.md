---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 156 — predictions, scored

Sealed in `compose/predictions_pass156.md` at commit `ee2d4bf`, **pushed to origin before the first
search**. **7 HIT — 1 REFUTED — 3 PARTIAL.**

| id | claim | verdict |
|---|---|---|
| `156-P1` | ≥ 1 Article 28 publication **publicly retrievable this pass** | 🟡 **PARTIAL** — they exist and are linked from 総務省 as 令和7年度分 PDFs; **none retrievable here** (`156-G2`) |
| `156-P1a` | the publication is **not a structured serialisation** | **HIT** — PDFs |
| `156-P2` | validator fails a real report on C3/C4, **specifically 区分** | 🟡 **PARTIAL — 区分 limb REFUTED.** Five real reports failed — to the regulator — on **presence (C2/C3)**; C4 does not fire for the grounds |
| `156-P2a` | a **transcription step** is required and is where defects land | **HIT** — `adapter.py`; 3 of 4 defects in its oracle |
| `156-P3` | **no amendment promulgated** as at this pass | **HIT** — 告示 due early Jan 2027; draft cleared comment 2026-12-15 |
| `156-P4` | **no Japanese instrument names a serialisation** | **HIT** — a 統一的な公表様式 was announced; a form is not an encoding |
| `156-P5` | list nameable, and the count **≠ 13** | 🟡 **PARTIAL** — named in full ✅ (`155-G4` closed); **count is 13** ✗; roster moved twice in 19 months |
| `156-P6` | ≥ 1 of Chile/Colombia/Argentina has a **binding** electoral/broadcasting instrument | **REFUTED** — bills only; the real pattern is the **local legal representative** |
| `156-P7` | ≥ 1 region returns no new in-force instrument, **written down** | **HIT** — `156-G4`, LATAM bill-only, Australia no reporting duty |
| `156-P8` | instruments break **≥ twice** | **HIT — four times**, 7th consecutive pass |
| `156-P9` | census **dominated by statute dumps** | **HIT** — 98 path-classified; 0 schemas/migrations/generators; 4 probes for the 勧告 → 0 |

## What the sealed file got right about itself

The seal **declined nomination 1 before searching**, on the measured ground that its falsifier could
not fire until 2027-03-01, and called a nomination of that shape "a diary entry". It ran nomination 2
instead — and nomination 2 produced the enforcement record, which is the pass's headline. **The
demotion was correct and is recorded as `156-R8`.**

It also predicted that the **adapter**, not the validator, would be the fragile part, and warned:
"If the pass reports zero defects in the adapter, suspect the controls first." **Three of four defects
landed in the oracles and none in the new code** — the warning was the right shape and the specific
location was still slightly wrong, which is itself the finding (`156-R9`).

## What the sealed file got wrong about itself

`156-P1` was sealed as "publicly retrievable **this pass**", conflating *published* with *retrievable
from this environment*. The duty's artefacts are published; this session cannot reach them. The
prediction is scored as written — **PARTIAL, not HIT** — and the conflation is recorded rather than
quietly resolved in the KB's favour.

`156-P5`'s second limb guessed the roster count would not be 13. It is 13. The *reason* for doubting
a press figure was sound — the roster moved twice in nineteen months, including a de-designation — but
the prediction as written is **wrong and is scored wrong**.

## Pre-seal facts, held to

All five held. The first — that `pdftotext`, `pandoc` and `xmllint` were present and had gone
unprobed for seven passes, **inverting `149-R1` a second time** — is recorded in the seal and is not
claimed as a finding here. It acquired a bitter edge: **the extractor was installed and `156-G2` left
it nothing to read.**

## Declined, as sealed

`152-R0` honoured for a **fifth** pass: this pass BUILT and did not PUBLISH. Nothing was pushed to
`contentauth/c2pa-rs`, `digital-services-act/transparency-database`, `kissge/elaws-history`,
`incore-database`, `Gtank0420/kasumigaseki-daily` or any other upstream; no issue was opened; nothing
was reported to 総務省 or to any designated provider; `p151_diagnostic_1site.patch` remains unsent.
Everything built landed in `compose/code/p156-real-report/`.
