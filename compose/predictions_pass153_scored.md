---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 153 — scorecard

Sealed in `predictions_pass153.md` at commit `b094b51`, before the first search. Scored here against
what was measured. **6 HIT — 1 REFUTED — 2 PARTIAL**, and for the **sixth consecutive pass** the
refuted line produces the headline.

| id | claim | verdict |
|---|---|---|
| `153-P1` | ISOBMFF needs a size-field rewrite; payload substitution alone is insufficient | **HIT, and INSUFFICIENT AS STATED** |
| `153-P1a` | ≥ 2 ancestor size fields for a label in `moov/udta` | **HIT (exactly 2: `moov`, `udta`)** |
| `153-P1b` | `ffmpeg` cannot perform the conformant merge | **HIT, 6/6 profiles, all silent** |
| `153-P1c` | JPEG APP1 sits between PNG and ISOBMFF; 1 length field; hard ceiling | **HIT (1 field, 65,509 B)** |
| `153-P2` | ≥ 3 permissive pipelines destroy the label on resize | **HIT (3 of 3)** |
| `153-P2a` | ≥ 1 destroys at exit 0 with no diagnostic | **HIT (9 of 12 cases silent)** |
| `153-P3` | Japan reachable by normative formula; names an election period not a standard | **PARTIAL — reached, but by a DIFFERENT channel** |
| `153-P3a` | `公職選挙法` returns hits without a normative text | **HIT (11,712 hits, 0 texts)** |
| `153-P4` | Mexico's metadata limb names no standard and no body | **HIT, with a refinement** |
| `153-P5` | four dated instruments, ≥ 2 not restatements | **HIT (4 dated, 3 new)** |
| `153-P6` | no agent decides conformance (6th pass) | **PARTIAL — unmeasurable on this channel** |
| `153-P7` | ≥ 2 instrument defects, ≥ 1 caught by reading | **HIT (3 defects, 2 by reading)** |
| `153-P8` | countermeasure ratio > 10× on this layer | **HIT (31.2×), denominator caveated** |
| `153-P9` | no permissive ISOBMFF in-place writer exists | 🔴 **REFUTED — and it is the headline** |

## `153-P1` — HIT, and insufficient as stated

Measured in `compose/code/p153-boxlength/bench.py` and `bench2.py`, on MP4 generated locally by
`ffmpeg` (no third-party asset). Arm C built exactly as pass 152 specified it — read, merge, replace
in place, every ancestor `size` corrected — produces a file that is **tiling-clean**, carries
**exactly one** label copy, has the propagator's elements **correctly merged**, and whose video
**does not decode**: `ffmpeg` exits **69** with `Invalid NAL unit size (-1835545795 > 3948)`.

The prediction's mechanism is right and its sufficiency claim is wrong. `stco`/`co64` hold
**absolute file offsets** into `mdat`; a label that grows inside `moov` relocates `mdat` underneath
them, and **no size-field fixup repairs that**. Scored as a HIT because the predicted requirement
holds, and flagged as insufficient because this pass's own correction is the finding.

**And `ffprobe` reported exit 0 with the correct duration on every broken file**, including the
naive control whose box tree overruns its parent by 25 bytes. A strict tiling oracle caught the
naive control; it did **not** catch arm C, because arm C is structurally valid and semantically
dead. **The only oracle that separated them was the decoded frame hash.**

| architecture | size fields | chunk offsets | tiling | `ffprobe` | **decode** |
|---|---|---|---|---|---|
| arm C, as pass 152 specified | 2 | 0 | clean | exit 0, 2.000000 | 🔴 **exit 69** |
| **C1 — + chunk-offset fixup** | 2 | 1 | clean | exit 0 | ✅ **byte-identical to baseline** |
| C2 — `free`-box absorption | — | — | — | — | **unavailable: `free` is 8 B, delta 25 B** |
| **C3 — tail-`moov`** | 2 | 0 | clean | exit 0 | ✅ **byte-identical to baseline** |

## `153-P9` — REFUTED, and the refutation is this pass's headline

`contentauth/c2pa-rs` — **MIT OR Apache-2.0**, in this KB's own tables since the provenance plane,
455–467★ — carries `adjust_known_offsets` in `sdk/src/asset_handlers/bmff_io.rs`, whose own comment,
read verbatim through `search/code`, is:

> `` // `iloc`, `stco`, `co64`, `mfro`, `saio`, `sidx`, `tdhd`, and `tfra` elements contain absolute file offsets so they need to be adjusted based on whether content was added or removed. ``

**Eight** offset-bearing boxes. This pass's own implementation handles **two**. The permissive
in-place ISOBMFF writer that pass 152 declared absent has existed throughout, inside the repository
this KB has been reading for four passes — pass 149 catalogued its signing agent, pass 151 wrote a
+59/−6 patch against its diagnostic path. **The KB was inside the file tree that answers the
question it was asking.**

## `153-P3` — PARTIAL: the gap closes, by a channel the prediction did not name

The Japan gap (`152-G3`, **sixth** pass) is **CLOSED**, with structured primary-grade data:

* **Law ID `508AC1000000058`** = 令和八年法律第五十八号 (Reiwa 8, Law No. 58).
* Title: 公職選挙法及び特定電気通信による情報の流通によって発生する権利侵害等への対処に関する法律の一部を改正する法律.
* **Promulgated 2026-07-17.** Amends `413AC0000000137`, the 情報流通プラットフォーム対処法.
* **Effective 2027-03-01**: 新設 **1** (Article **27-2**), 改正 **5** (Articles 1, 4, 20, 27, 28), 削除 0.

**The predicted formula did not reach it.** `表示しなければならない` + `人工知能` returned **4** hits,
three of them mirrors of a **1947 Imperial Order** (`322IO0000000165`) and one an exam paper. What
reached it was the **promulgation number in kanji** — `令和八年法律第五十八号`, **9 hits**, every
readable one on topic. So the prediction's conclusion is confirmed and its mechanism is refuted,
which is scored PARTIAL and produces a **rule for the whole fleet** (`153-R1`): a statute's **name**
is unusable as a channel (`公職選挙法` = **11,712** hits, 0 texts, holding `151-R2` a second time);
a statute's **promulgation number in kanji** is usable. The second limb is a clean **HIT**:
`令和八年法律第五十八号` + `C2PA` = **0**, `508AC1000000058` + `メタデータ` = **0**.

## `153-P4` — HIT, with a refinement

Mexico's dual-system initiative names **no specific standard and no body**: the two layers are
*etiquetado implícito* (signals embedded in the content) and *etiquetado explícito* (visible to the
public), and the companion Senate initiative (Zapata Bello / Colosio Riojas) reaches only the
**generic category** — *metadatos, marcas de agua digitales y estándares de procedencia*. It names
the genus, never a species. **The mirror image of New York § 1510(1), which names C2PA and the
Coalition for Content Provenance and Authenticity by name.** `sil.gobernacion.gob.mx` is reachable
as a URL this pass but was **not fetched** — the finding rests on secondary reporting of the
2026-03-10 document and is marked accordingly.

## `153-P6` — PARTIAL, and honestly downgraded

The prediction is **not scorable on the channel available**. Every query that would distinguish "an
agent that *decides* conformance" from "code that mentions provenance and policy" returned
noise-dominated totals (`"provenance" "policy" "agent" validate mp4` = **38,203**), and `152-R3`
forbids publishing a `search/code` total as a count. **Recorded as PROBED AND UNSCORED, not as
"no agent exists"** — `151-R9`, honoured a second pass. What *is* measured: Tier 1 of `agents/top.md`
gains **no deciding agent** this pass, so the tier is empty for a **fifth** consecutive pass as a
matter of this KB's own contents, which is a fact about the KB and not about the world.

## `153-P7` — HIT: three defects, two caught by reading

1. **`153-D1`** — the `iTXt` reader did `payload.split(b"\x00", 4)[4]`, leaving the
   translated-keyword terminator attached and the JSON unparseable. **Caught by a control firing.**
   iTXt is `keyword \0 cflag cmethod language \0 translated \0 text` — two raw bytes between two
   terminated strings, so a pure split cannot parse it.
2. 🥇 **`153-D2`** — `iso_insert_label` corrected ancestor sizes and **not** the chunk-offset table,
   so every file the C1 bench consumed was **already undecodable before the merge under test ran**,
   and C1 was being scored as a failure of C1. **Caught by READING the numbers**: the fixup reported
   `stco 1443 → 1468` when `mdat` had actually moved to **1609**. No control fired; both arms were
   failing, which looks exactly like a correct negative result.
3. 🥇 **`153-D3`** — the UUID chosen for the Annex E label was
   `d8fec3d6-1b0e-483c-9297-cb3d6b7b1c4a`, sharing its **first ten bytes** with the real C2PA box
   UUID `d8fec3d6-1b0e-483c-9297-5828877ec481`. **Caught by reading c2pa-rs's own source** while
   scoring `153-P9`. A reader that prefix-matches would classify a GB 45438 label as a C2PA
   manifest — a clause 6.1 c) **counting** hazard, not merely a correctness one. Replaced; every
   bench re-run after the change, with results unchanged.

**Fifth consecutive pass in which the instrument broke in the hand**, and the second in which the
defect that mattered was invisible to controls.

## `153-P8` — HIT at 31.2×, with the denominator stated

Path-classified per `147-R4`, tight single terms only per `152-R3`:

* **`adjust_known_offsets` — 6 hits, ALL SIX in one lineage**: `contentauth/c2pa-rs`, three forks,
  `encypherai/c2pa-rs`, and `encypherai/encypher-c2pa`, whose `patch_absolute_offsets` cites
  c2pa-rs's function **by name** in a doc comment. **One origin. Zero independent reimplementations.**
* **`strip_c2pa` — 187 hits**, with purpose-built removers in the readable head:
  `CoderKuo/png-watermark-remover :: stripper.py`, `notemrovsky/claude-png-unsign :: main.py`,
  `Cikappa2904/Cutlery :: src/tools/strip_c2pa.py`.

**187 / 6 = 31.2× > 10×**, so the prediction holds on a fourth layer. **The caveat is published with
the number**: the two terms are not symmetric — one is a function name from a single project's
lineage, the other a generic verb phrase — so 31.2× is a floor on asymmetry, not a population ratio.

🥇 **And a new unusable token fell out of the measurement**: `remove_c2pa` returns **128** hits whose
readable head is **c2pa-rs's own asset handlers** (`png_io.rs`, `mp4_io.rs`, `flac_io.rs`, `zip_io.rs`).
Inside c2pa-rs, removal is **single-copy enforcement** — remove the existing manifest before writing
the new one, which is precisely clause 6.1 c) compliance. **A removal verb counted as a countermeasure
signal scores the most conformant implementation on Earth as a stripper.**

## `153-P5` — HIT: four dated instruments, three of them new

* **NA** — **California AB 853**, Chapter 674 Statutes of 2025: the **large-online-platform** duty to
  detect, retain and expose provenance data is operative **2027-01-01 — six days after this pass** —
  and the **capture-device** duty on **2028-01-01**. New; pass 152's NA entry was the New York text.
* **EMEA** — the Commission's **Article 50 Guidelines, published 2026-07-20**, against the
  **Code of Practice of 2026-06-10**, plus the **EBU and private broadcasters' June 2026 letter**
  asking the Commission to narrow the deepfake definition to avoid systematic over-labelling of
  trusted media. New; pass 152's entry was the Code of Practice alone.
* **APAC** — **Law No. 58 of Reiwa 8**, promulgated **2026-07-17**, effective **2027-03-01**, with
  article-level deltas. New, and the closure of a six-pass gap.
* **LATAM** — Mexico's 2026-03-10 dual-system initiative, **still undictaminated**, plus a
  genuinely fresh item: Argentina's **deepfake bill 3395-D-2026, filed 2026-12-01**. Partly a
  restatement, so counted as the one of four that is not new.

The falsifier did not fire. **Gaps are written down with the queries that produced them**
(`153-G1`–`153-G6` in `intel/market.md`), because silence looks exactly like coverage.
