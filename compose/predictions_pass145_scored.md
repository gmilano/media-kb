---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 145 — predictions SCORED

> Sealed in commit `df97691` **before the first search**, and pushed before the first search ran.
> Scored here against what was measured. **Order of this file follows the seal, not the outcome.**

**SCORECARD: 6 HIT (`P1`,`P2`,`P3`,`P5`,`P6`,`P9`) — 2 REFUTED (`P7`,`P10`) — 2 UNRESOLVED
(`P4`,`P8`).** Sub-predictions: `P1a` HIT, `P1b` HIT, `P2a` HIT, `P2b` **REFUTED by 25**.

🥇 **The pass's biggest finding was predicted by nothing in this file.** `P1` was a hit about *cost*
— 189 lines, one hand-written parser — but running the thing it predicted surfaced
**`Trend 548`: the mov/mp4 muxer silently discards the Annex E keys and exits 0.** **Seventh
consecutive pass in which the headline came from executing a prediction rather than from the
prediction's own claim.**

---

## `P1` — 🥇 HIT (both sub-predictions HIT)

**Predicted:** reader < 200 lines; ≥ 1 of four containers needs a parser neither `PIL` nor
`ffmpeg` supplies.
**Measured:** `aigc_reader.py` = **189 lines**. **Two** containers need hand-written parsing — JPEG
`APP1` (~20 lines) and the ISO-BMFF top-level `AIGC` box (~30 lines).
- **`P1a` HIT** — the box is the irreducible one and the walker is **~30 lines**, under the predicted
  60; it is a length+fourcc chain exactly as predicted.
- **`P1b` HIT** — `ffprobe -show_format` does **not** expose the unknown top-level box
  (`ffprobe_sees_AIGC_box: false`); it reports only `major_brand`, `minor_version`,
  `compatible_brands`, `encoder`. **`PIL` cannot open an MP4 at all.**

🔴 **The falsifier's consequence applies anyway, in part.** The seal said that if all four fell out
of existing libraries, the plane's problem would be "a convention problem, not a tooling problem". It
is **mostly** a convention problem — the parsing is trivial once written — **with one real tooling
constraint that no prediction anticipated**: MP4/MOV cannot carry the field through the `ffmpeg`
shape at all.

## `P2` — 🥇 HIT (`P2a` HIT, `P2b` REFUTED)

**Predicted:** ≥ 1 repository implements or names the Indian duty, findable **only** by the rule's own
vocabulary.
**Measured:** **8 repositories**, reached by `"synthetically generated information"` (525) and
`"G.S.R. 120(E)"` (247) — including three that name it in a **code path**
(`ai-authenticity-checker :: core/cyber_complaint.py`, `NyayaSahayak :: app/middleware.py`,
`worldmonitor :: src/config/ai-regulations.ts`) and one whose dossiers are literally named
`sgi-label.md`. Classified by path per healthcare `3052-R2`.
- **`P2a` HIT, and it justified running the captor check first.** Bare **`SGI` = 5,986 hits, 0 of
  the top 20 about synthetic content** — Silicon Graphics STL, IRIX, geometry processing, a Sins of a
  Solar Empire mod. Predicted < 10 %; measured **0 %**.
- **`P2b` REFUTED by 25.** Predicted the spelled-out phrase would return **< 500**; it returned
  **525**. The *purpose* of the sub-prediction held — the count is small enough to read in full — but
  **the number was wrong and is recorded as wrong.**

## `P3` — 🥇 HIT, exactly as specified

**Predicted:** 0 tables, 1 column, four verdicts → five.
**Measured:** `compose/code/p145-suspension/build_suspension.py` against the real ChurchCRM-derived
schema: **0 new tables, 1 new column (`vrev_Kind`)**, verdicts **4 → 5**. Neither falsifier fired:
it needed no table, and **`SUSPENDED` does not collapse into `VALID`**.
🥇 **Unpredicted bonus:** SQLite **accepted** `ALTER TABLE … ADD COLUMN … CHECK(…)`, so the 12-step
rebuild this pass expected to have to report was never needed — and **a reinstatement turned out to
be a ROW, not an un-revoke**, because pass 143's repeating group had already paid for reversibility.

## `P4` — ⬜ UNRESOLVED, and converted into a gap

**Predicted:** the three-value `Label` domain is the standard's; OneBox's fixed `"1"` is an
application choice, **recoverable from a third implementation or a conformance fixture**.
**Measured:** **no third implementation and no conformance fixture was reached.** The reader was
built to report `label_in_domain` against the three-value domain rather than to assume either
reading, which is the defensible engineering choice — **but the question is not answered.** Recorded
as **`145-G4`** and carried to pass 146 as nomination 1. 🔴 **Scored UNRESOLVED, not HIT: building
around a question is not answering it.**

## `P5` — 🥇 HIT

**Predicted:** the strip test fails closed.
**Measured:** `roundtrip_test.py` — write → read four → strip → **reader reports `present: false`,
all seven keys in `missing`**. `ACCEPTANCE: PASS`. Neither falsifier fired.
⚠️ **Caveat stated:** the strip path is a **reimplementation** of the documented behaviour
(`rsfree/qwen2api` has **no licence file** in 22 spellings — read, never vendored), not the stripper
itself. **The test is honest about what it proves: the reader notices removal.**

## `P6` — 🥇🥇 HIT, four times over

**Predicted:** ≥ 1 cited repository disagrees with its badge, or is dual-licensed with one half
unrecorded.
**Measured, 4 disagreements:**

| Repo | Badge | Bytes |
|---|---|---|
| `contentauth/c2pa-rs` | `NOASSERTION` | **MIT (1,083 B) OR Apache-2.0 (11,335 B, patent grant)** |
| `contentauth/c2pa-python` | `Apache-2.0` | **dual — badge publishes HALF** |
| `zerone-agents/agent-hub` | `NOASSERTION` | Apache text **+ Part I commercial rider** |
| `langgenius/dify` | `NOASSERTION` | **"modified Apache 2.0" + rider** |

🥇 **The most consequential is `c2pa-rs`: the C2PA reference implementation, reporting no licence to
the API while carrying a clean dual MIT-or-Apache-2.0.** An organisation filtering candidates by
badge excludes the most important permissive repository on this plane. **The canonical-template
hypothesis of pass 144 is dead** — the clean streak lasted exactly one pass.

## `P7` — 🔴 **REFUTED on both halves — and it produced the headline**

**Predicted:** India is the only jurisdiction pairing a duty with a clock; **LATAM has no
AI-labelling instrument in force**.
**Measured — both wrong:**
- **Two clocks, of different kinds.** India: a **takedown** clock (3 h; 2 h intimate deepfakes).
  Brazil: a **publication window** — no newly created or altered AI electoral content from **72 h
  before** voting until **24 h after** (TSE Resolution 23,755/2026).
- **LATAM has three instruments in force**, not bills: TSE Resolution 23,755/2026, **Decree
  12,976/2026** and **Decree 12,975/2026**.

🥇 **The refutation is worth more than the prediction would have been**: a build that treats "the
clock" as one configurable number gets both wrong, because one is a deadline after a notice and the
other is a blackout window around an event. 🔴 **And the regional inversion only visible because the
prediction failed: LATAM is the one region with a duty in force and NO machine-readable
requirement** — Brazil regulates publication and conduct, not metadata. **Sixth consecutive pass of
this KB in which the refuted line produces the headline.**

## `P8` — ⬜ UNRESOLVED, and the honest reading is "not attempted"

**Predicted:** the seven keys are re-confirmable from a **third** independent implementation without
reaching the standard's text, leaving `144-G6` unclosed but **de-risked**.
**Measured:** **not attempted this pass.** The reader was built *using* the seven keys as pass 144
recovered them from `OneBox` and `zerone-agents/agent-runtime` — **two** implementations — and no
third was read for the purpose of corroborating the key *names*. `openstd.samr.gov.cn` and
`std.samr.gov.cn` remain **NO_DNS**.
🔴 **This is scored UNRESOLVED rather than PARTIAL because the pass spent the budget elsewhere and
should say so.** `145-G1` carries at **three passes**. **Everything this KB publishes about the seven
key names still rests on two implementations and no authority.**

## `P9` — 🥇 HIT

**Predicted:** `noise_series_by_industry.media` still reads 198 or anything below `#330`.
**Measured: 198** — **132 behind** the local maximum. **Fourteenth consecutive stale reading**;
corrections by passes 138–144 have all been clobbered. Published from `max(local)+1` = **`#331`–
`#341`**; field corrected to **341**; **`noise_series_next` NOT touched — seventeenth consecutive
pass.**

## `P10` — 🔴 REFUTED, and the debt is restated rather than quietly dropped

**Predicted:** this is the first pass to run its instrument against a **real third-party artefact**.
**Measured: no.** Every asset the reader read this pass was written by this pass's own writer. The
only third-party material touched was **licence text** and **source code read for shape**. The
falsifier's instruction is followed exactly: **this is the fifth consecutive fixture-only pass**, and
**`G66-7` stands at 35 passes** — nothing deployed or tested against a real system.
🥇 **This is why nomination 1 for pass 146 is "read an asset this KB did not write", and why
`145-G4` exists.** The reader is runnable by anyone who clones the repo, which is more than the
previous four execution passes delivered — **but runnable is not validated.**

---

## Instruments this pass shipped, and the one it broke

| File | What it does | Status |
|---|---|---|
| `p145-annexe-reader/aigc_reader.py` | Four-container Annex E reader, 189 lines | ✅ round-trips 4/4 |
| `p145-annexe-reader/aigc_writer.py` | Single-shape writer + strip path, 77 lines | ✅ |
| `p145-annexe-reader/roundtrip_test.py` | Write → read 4 → strip → assert absent | ✅ **PASS** |
| `p145-annexe-reader/silent_drop.py` | The MP4/MOV silent-drop measurement | ✅ reproducible |
| `p145-annexe-reader/fetch_licence_v2.sh` | `Pattern 414` corrected — collects **every** filename | ✅ replaces pass 144's |
| `p145-annexe-reader/licence_law10.py` | Verb + **rider** + oversize gate (`145-R2`) | ⚠️ screen, not verdict |
| `p145-suspension/build_suspension.py` | `144-G2` — suspension, 0 tables / 1 column | ✅ |

🔴 **Broken in the hand, as every pass:** `licence_law9.py` — this pass's own first classifier —
called `zerone-agents/agent-hub` **"Apache-2.0, patent grant YES"** because it matched the grant verb
in Part II and never looked for a Part I. **Fifth consecutive pass in which the instrument the pass
inherited or wrote first is wrong, and the fix is the finding** (`145-R2`, `Pattern 419`).
🔴 **And a second self-inflicted one:** the MIT-formula extractor required `Copyright (c)` and
returned an **empty holder** for Adobe's `© Copyright 2020 …` form, **manufacturing a formula miss
before the data did**.

## Quality gate

`compose/code/p144-gate/orphan_rows_v4.py` on the **8 content files**: **16,080 data rows, 2,224
tables, 0 defects** across all five rules — no header repeated as data, no placeholder token, no
column-count mismatch. **The 4 defects the gate reports repository-wide are all in
`compose/predictions_pass120.md` and are pre-existing**, not introduced by this pass, and are left
untouched because the two `trending.md` files and the prediction archive are **append-only history**.
