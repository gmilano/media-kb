---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 154 — scorecard

Sealed in `compose/predictions_pass154.md` at commit `4c3514c`, before the first search. Scored here
against what was measured. **6 HIT — 3 REFUTED — 3 PARTIAL**, and for the **seventh consecutive pass**
the refuted line produces the headline.

| id | claim | verdict |
|---|---|---|
| `154-P1` | nomination 1's label→faststart claim is wrong; the `uuid` box is dropped, not relocated | **HIT** (the nomination is **REFUTED**, 4/4 profiles) |
| `154-P1a` | the faststart output still decodes | **HIT** (hash == baseline, 4/4) |
| `154-P1b` | the failure is silent — exit 0, empty stderr | **HIT** (4/4) |
| `154-P1c` | the reverse order works; the offset code is load-bearing | **HIT** (label + baseline hash + 1 offset patched) |
| `154-P1d` | no flag combination both relocates `moov` and preserves the box | **HIT** (4 profiles tried) |
| `154-P2` | a packager can be BUILT here | **HIT** (Bento4, all targets) |
| `154-P3` | the 2/8 propagator corrupts **≥ 2** of `sidx`/`tfra`/`mfro`/`saio` | 🔴 **REFUTED — exactly 1 of 4** |
| `154-P3a` | `sidx` bites first and hardest | 🔴 **REFUTED — immune by construction** |
| `154-P3b` | a fragmented MP4 has **no** `stco` | 🟡 **PARTIAL** — present with `entry_count = 0`; the no-op holds, the mechanism is worse |
| `154-P4` | Article 27-2 imposes the annual report, not labelling | 🟡 **PARTIAL** — not labelling ✅; **not the report either** (Article 28(1)(v)) |
| `154-P5` | no permissive repo treats a transparency report as a generated artefact | 🔴 **REFUTED** — the Commission's own, GPL-2.0 |
| `154-P6` | ≥ 1 region returns no new in-force instrument | **HIT** (Mexico, with the contradiction recorded) |
| `154-P7` | the plane's `search/code` totals are dominated by non-media material | **HIT** |
| `154-P8` | this pass's own instruments break ≥ twice | **HIT — twice** |

## What the refutations bought

**`154-P3` + `P3a` together were wrong, and the replacement is a rule rather than a count.** The
discriminant is **absolute versus relative offsets**: `tfra`, `stco`/`co64` and `iloc` must be
corrected; `sidx`, `saio` and `mfro` must be left alone, because patching them *introduces* the
corruption. That turns the industry shorthand "fix up the offsets" and c2pa-rs's flat eight-box list
into something that must be **classified before it is applied** — a defect class this pass would not
have found had the prediction been right.

**`154-P5` was the prediction this pass hoped to lose, and it lost.** The European Commission's DSA
transparency database is a running implementation of a platform transparency obligation as a generated
artefact. **The gap was never conceptual — it is a licence (GPL-2.0).**

**`154-P4` shows the limit of structured metadata.** Four passes of law IDs, promulgation numbers and
article-level deltas could say *that* Article 27-2 was added; only reading it could say *what it
contains* — a duty plus a ministerial-guidelines mechanism, with the annual report living in Article 28
and joined by a single cross-reference.

## Honest limits

* The `tfra` corruption's **consequence** is reasoned, not demonstrated: no DASH client, CDN or
  byte-range serve was run. Nominated as item 2 for pass 155.
* **SB 1000**'s non-effect on AB 853's operative dates is recorded at **law-firm-summary confidence**;
  the chaptered text was not read.
* **Mexico** is recorded as a contradiction between two 2026 secondary sources, not as a finding.
* **Korea, Vietnam and India** are *placed* by regional analyses, not read as primary instruments.
* The Japanese article text is **primary-grade structured data from an MIT-licensed mirror**
  (`wharfe/lex-diff`), not from a government host; `153-R7` applies and is marked wherever it is cited.
