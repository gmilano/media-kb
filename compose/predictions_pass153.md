---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 153 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result or a single byte of experimental output from this pass. Scored
> in `predictions_pass153_scored.md` at close. Pass number measured from the repository
> (`predictions_pass152*` is the newest and it has a `_scored` twin, so 152 is CLOSED), not from
> `rotation.json`.

**Plane: EXECUTION #12 — THE BOX LENGTH.** Taken verbatim from this KB's own **nomination 1 for pass
153**. Pass 152 proved that of four candidate architectures only **arm C — in-place
merge-then-replace** satisfies GB 45438—2025 clause 6.1 c) (one retained copy of the file-metadata
implicit label) *and* New York § 1512 (no degradation, no feasibility defence) at the same time, and
replaced this KB's three-pass post-packager recommendation by name in **Pattern 437**. But it
demonstrated arm C on **PNG `iTXt` only** — the one container where the conformant write is cheap,
because a PNG chunk is a self-contained length-prefixed record at the top level of a flat stream.

The containers that matter commercially are **JPEG APP1** and **ISOBMFF/CMAF** — the very container
passes 147–151 proved the label dies in. This pass tests whether arm C generalises, by **building it**
rather than by asserting it, which also addresses the oldest open debt in this KB (`G66-7`, 42nd
pass: nothing ever deployed or run against a real system).

Secondary planes, all from this KB's own nominations: **nomination 2** (`152-G2`, the § 1512 exposure
of the permissive readers a platform actually runs), **nomination 3** (`152-G3`, Japan by the
statute's own normative formula — SIXTH pass), **nomination 4** (`152-G4`, the Mexican dual-system
initiative), and the standing region method.

## Measured BEFORE sealing, and therefore NOT predictions

Seven facts were established before this file was written, and are recorded here so that none can
later be presented as a finding of this pass.

1. 🔴 **`149-R1` reproduces for the FIFTH consecutive pass.** `opa` is **ABSENT** again, as are
   `shaka-packager`, `packager`, `MP4Box`, `gpac`, `mp4fragment`, `mp4info`, and — for the second
   pass — `exiftool`. A fresh container inherits nothing from a prior pass's build. Present and
   usable: `ffmpeg` **6.1.1-3ubuntu5**, `ffprobe`, `cargo`/`rustc` **1.100.1**, `node` **v22.24.0**,
   `go`, `jq`, `gh`, `git`, `python3` **3.13.18** with **Pillow 13.0.0**, `pip3`, `curl`, `rg`,
   `pdftotext`. 🥇 **Newly PRESENT this pass and directly on this plane: ImageMagick as `convert` and
   `identify`** (but **not** as `magick`). `pymp4` is absent, so any ISOBMFF work is from first
   principles against the bytes. **A nomination may name tools; it may not assert them installed** —
   fifth pass running, and this pass benefits from the rule in reverse.
2. `rotation.json`'s `media` field reads **198** on open; the maximum noise id actually present in
   these files is **`#411`**. The field is **213 behind** — a **TWENTY-SECOND consecutive stale
   reading**, notwithstanding that pass 152's own Trend 628 claims to have fixed it. **Publication is
   from `max(local) + 1` = `#412`, never from the field.** Whether this pass's commit actually
   corrects the field is a fact about this pass, not a prediction.
3. Numbering series computed **numerically**, not by file order: `## Pattern N` max **439** → this
   pass numbers from **440**; `## PN` max **70**; `### PN` max **64** → from **65**; `Trend N` max
   **628** → **629**; gap and rule ids are `153-Gn` / `153-Rn`.
4. File conventions read from the files, not copied from another industry's notes: `agents/top.md`,
   `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`, `intel/market.md` and
   `compose/patterns.md` **append at EOF**; the two `trending.md` files **prepend** a dated
   `## YYYY-MM-DD (pass NNN)` section; `intel/market.md` carries **four** `###` regions under
   `## Opportunities by region — pass NNN` plus a `### 🔴 Gaps` subsection, and has **no**
   `### Global`.
5. **Clause 6.1 c) and the five mandatory elements of clause 6.1 a) are read from the mirror
   committed by pass 151** (`compose/code/p151-diagnostic-gate/corpus/GB45438-2025_pdftotext_mirror.md`),
   and the New York text from pass 152's corpus. This pass adds no new reading of either; it tests
   code against them.
6. **ISOBMFF box structure is prior knowledge, not a finding**: a box is `[4-byte big-endian size]
   [4-byte type] [payload]`, size counts the header, `size == 1` means a 64-bit `largesize` follows,
   and boxes nest. That the format is length-prefixed is *given*; what this pass measures is the
   **consequence** for an in-place conformant write, and the **depth** of the ancestor chain.
7. **`152-R0` stands and is not re-litigated**: this is an unattended scheduled run, so it may BUILD
   a contribution and may not PUBLISH one. No pull request will be opened against any third-party
   project this pass, and `p151_diagnostic_1site.patch` stays unsent.

## The predictions

### `153-P1` — the nominated one: **ISOBMFF cannot take arm C by payload substitution alone**

An in-place merge-then-replace of the Annex E label in ISOBMFF **requires rewriting at least one box
`size` field**, and therefore **cannot be done by payload substitution alone** — which is the reason
no permissive implementation has one.

* **Falsifier:** a byte-length-preserving substitution exists and is sufficient — in which case the
  absence of a permissive in-place ISOBMFF writer is *inexplicable*, and that is the larger finding.
* **Sharpened, and scored separately so the headline cannot hide behind the easy half:**
  * `153-P1a` — the number of **ancestor `size` fields** that must be rewritten for a label stored in
    `moov/udta` is **≥ 2** (the container's own box plus every ancestor up to and including `moov`),
    not 1.
  * `153-P1b` — **`ffmpeg` cannot perform this write**: no `-metadata`/`-c copy` invocation produces
    a file in which a pre-existing Annex E label is *merged* rather than *replaced wholesale or
    dropped*. Pass 152 measured ffmpeg as a destroyer on the image layer; this predicts it is **not a
    remedy** on the ISOBMFF layer either.
  * `153-P1c` — **JPEG APP1 sits between PNG and ISOBMFF**: it needs **exactly one** length field
    rewritten (the segment's own 2-byte length), has **no ancestor chain**, and therefore takes arm C
    **more cheaply than ISOBMFF and less cheaply than PNG** — and its 2-byte length imposes a **hard
    65,533-byte ceiling** that PNG and ISOBMFF do not have, so a label larger than that forces
    multi-segment handling that is a *second* conformance hazard against clause 6.1 c).

### `153-P2` — nomination 2: the § 1512 procurement matrix

Of the permissive image pipelines in common platform use, **≥ 3 destroy the label on a resize**, and
**≥ 1 destroys it even with metadata preservation explicitly requested**.

* **Falsifier:** fewer than 3.
* `153-P2a` — at least one pipeline destroys the label **at exit code 0 and with no diagnostic**,
  reproducing the pass-152 finding on a different tool set.

### `153-P3` — Japan, by the formula and not the name (SIXTH pass)

The June 2026 amendment's text is **reachable by its own normative formula** (`この法律において` /
`表示しなければならない`) where six passes of identifier search failed, and it **names an election
period rather than a metadata standard**.

* **Falsifier:** it names a metadata standard or a standards body — which would make Japan the second
  jurisdiction after New York to reach the byte, and a much larger finding than the gap it closes.
* `153-P3a` — the identifier channel fails a **second** time: `公職選挙法` again returns hits without
  a normative text, holding `151-R2`.

### `153-P4` — Mexico: the mirror image of § 1510(1)

The March 2026 Mexican dual-system initiative's **metadata limb names no standard and no body**,
making it the mirror image of New York § 1510(1), which names **C2PA and the Coalition for Content
Provenance and Authenticity by name**.

* **Falsifier:** it names either a standard or a body.

### `153-P5` — the region method

All four regions return a **dated instrument**, and **≥ 2 of 4** are not restatements of their
pass-152 entries.

* **Falsifier:** a region returns nothing — which is written down explicitly as a gap with the query
  that produced it, because silence looks exactly like coverage.

### `153-P6` — `151-G1`, sixth pass: still no agent decides

No agent in the census **decides** anything on the provenance plane: the tier remains populated by
writers, readers, detectors and strippers, and **Tier 1 of `agents/top.md` gains no row** in which a
model or policy engine chooses whether a label is conformant.

* **Falsifier:** one exists, permissively licensed, and becomes a row.

### `153-P7` — the instrument will be wrong before the finding is

**≥ 2 defects in this pass's own instruments** are caught, and **≥ 1 of them is caught by READING the
code rather than by a control firing** — holding the pattern of passes 149–152, where the recommended
instrument broke in the hand four passes running.

* **Falsifier:** zero defects, which on this KB's record is far likelier to mean the auditor is blind
  than that the instrument is sound.

### `153-P8` — the ratio, a fourth time, on a fourth layer

The **countermeasure-to-provenance ratio** exceeds **10×** on the ISOBMFF/JPEG layer measured by
capability rather than by name, reproducing at a fourth layer with a fourth repository pair the 66.4×
that passes 150–152 each measured independently.

* **Falsifier:** ≤ 10×, which would make the ratio a property of the image layer specifically rather
  than of the field.

### `153-P9` — the capability search finds no permissive ISOBMFF in-place writer

Searching by **capability** (in-place box-tree edit with size-field fixup) rather than by **name**
returns **no permissive (MIT/Apache-2.0/BSD) implementation** that merges a label into an existing
ISOBMFF box tree; the permissive results either **append**, **rewrite the whole file through a
demux/remux**, or **only read**.

* **Falsifier:** one exists — in which case it is the most valuable row this KB has ever catalogued on
  this plane and `153-P1`'s "which is why" clause is wrong even if its mechanism is right.

## Stopping rules, declared in advance

* **`公職選挙法` / Japan is on its SIXTH pass.** If the normative formula channel fails too, the gap
  is recorded **CLOSED UNMEASURED** and not re-nominated, per the precedent `151-G3` set at pass 152.
* **The ISOBMFF build is scored on whether it RUNS**, not on whether it is elegant. A library that
  does not produce a byte-verified file with a correct box tree is a **failure of this pass**, not a
  partial credit, and will be reported as one.
* **No count is published from a `search/code` total** (`152-R3`); hits are classified by **path**
  first (`147-R4`).
* **"Not probed" and "probed and refused" are different scorecard entries** (`151-R9`).
