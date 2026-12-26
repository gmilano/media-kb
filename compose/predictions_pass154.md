---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 154 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result or a single byte of experimental output from this pass. Scored
> in `predictions_pass154_scored.md` at close. Pass number measured from the repository
> (`predictions_pass153*` is the newest and it has a `_scored` twin, so 153 is CLOSED), not from
> `rotation.json` — whose `last_status` field still describes **healthcare pass c52** and whose
> conventions are explicitly not this KB's.

**Plane: EXECUTION #13 — THE SEQUENCE.** Taken verbatim from this KB's own **nomination 1 for pass
154**, with **nomination 2** (the adversarial corpus) as its necessary instrument.

Pass 153 built arm C for ISOBMFF and found that the architecture this KB had recommended for three
passes produces a file that is tiling-clean, single-copy, correctly merged, passes `ffprobe` at exit 0
with the right duration, and **does not decode** — because `stco` holds absolute offsets into `mdat`
and a label growing inside `moov` relocates `mdat` underneath them. Two architectures survived: **C1**
(label + explicit chunk-offset fixup) and **C3** (tail-`moov`, where the label costs nothing because
`mdat` precedes `moov`).

C3 is the cheap one, and it has an obvious production problem: a tail-`moov` file does not stream.
The production sequence that the whole plane implies, and that no pass has run, is therefore
**label into a tail-`moov` file first, then `+faststart` LAST** — letting the tool that already
relocates `moov` and rewrites the offsets do the arithmetic this KB has spent two passes writing by
hand. If that works, every line of offset code pass 153 wrote is unnecessary. If it does not, the
arithmetic is unavoidable and C1 is the only architecture.

Secondary planes, all from this KB's own nominations: **nomination 2** (`153-G1`, build a packager and
test the 2/8 propagator against `sidx`/`tfra`/`mfro`/`saio`), **nomination 3** (`153-G3`, the wording
of Japan's Article 27-2), **nomination 4** (the annual-public-report duty as a generated artefact),
and the standing four-region method.

## Measured BEFORE sealing, and therefore NOT predictions

Six facts were established before this file was written, and are recorded here so that none can later
be presented as a finding of this pass.

1. 🔴 **`149-R1` reproduces for the SIXTH consecutive pass.** `MP4Box`, `mp4fragment`, `mp4info`,
   `gpac`, `shaka-packager`, `packager`, `exiftool` and `opa` are **ABSENT** again. A fresh container
   inherits nothing from a prior pass's build. **Present:** `ffmpeg` / `ffprobe` **6.1.1-3ubuntu5**,
   `python3`, `cargo`, `rustc`, `go`, `node`, `jq`, `gh`, `curl`.
2. 🟢 **`cmake`, `make`, `gcc`, `g++` and `pkg-config` ARE present.** This is the fact that makes
   nomination 2 attemptable rather than carried: the packager debt is now a *build* debt, not an
   availability one. Stated before any build is attempted.
3. The pass 153 corpus is **not committed** — `compose/code/p153-boxlength/corpus/` holds a
   `.gitignore` and `s1512_result.json` only. Every asset this pass measures must be regenerated
   locally from `ffmpeg -f lavfi testsrc`, as pass 153's did.
4. The instrument this pass reuses is pass 153's own: `armc.py` (`iso_write_label_c1`,
   `iso_insert_label`, `iso_patch_chunk_offsets`, `iso_read_label`, `iso_walk`) and `strict.py`
   (`tiling_errors`, `stco_offsets`, `mdat_span`, `decoded_hash`). **`153-R2` applied in advance:**
   the repository is read before anything is rewritten.
5. Pass 153's propagator patches **`stco` and `co64` only** — 2 of the 8 boxes `c2pa-rs`'s
   `adjust_known_offsets` handles. The other six are `iloc`, `sidx`, `tfra`, `mfro`, `saio`, `tdhd`.
   `iloc` was demonstrated on AVIF; the remaining five are untested because the corpus has only `stco`.
6. `curl -sI` has been unusable as a verifier for **fifteen consecutive passes** (403 for everything).
   Any URL claim this pass makes will be verified by a channel that actually answers, and the channel
   will be named.

## Predictions

### The sequence (nomination 1)

**`154-P1` — THE HEADLINE CLAIM, AND I EXPECT IT TO FAIL.** The nomination's own wording is that
`ffmpeg -c copy -movflags +faststart` applied **after** the label is written preserves the label and
produces a decodable faststart file. **I predict REFUTED.** `+faststart` is not a byte relocation: it
is a second pass of the **muxer**, which rebuilds `moov` from the demuxer's parsed structures. A
`uuid` box under `moov/udta` is not a structure the mov muxer carries, so it should be **dropped**,
not relocated — exit 0, clean output, no label. Falsifier: `iso_read_label` finds the label in the
faststart output.

* **`154-P1a`** The faststart output **decodes** (baseline frame hash) — i.e. ffmpeg's own offset
  arithmetic is correct even where its metadata handling is not. Expect **HIT**.
* **`154-P1b`** The failure, if it occurs, is **silent**: exit 0, empty stderr, no warning that a
  box was discarded. Expect **HIT** — this would be the seventh consecutive pass in which this
  toolchain destroys a provenance label at exit 0.
* **`154-P1c`** The **reverse** sequence — `+faststart` first, then label with C1 — works, because
  after faststart the file is front-`moov` and C1's fixup is exactly the arithmetic required.
  Expect **HIT**. If `P1` is refuted and `P1c` holds, **the correct production architecture is the
  reverse of the nominated one**, and the offset code pass 153 wrote is load-bearing after all.
* **`154-P1d`** There exists **no** `ffmpeg` flag combination that both relocates `moov` and
  preserves an unknown `uuid` box in `udta`. Expect **HIT**, tested across ≥ 4 profiles.

### The adversarial corpus (nomination 2)

**`154-P2`** A packager can be **built from source** here (Bento4 or GPAC, cmake present), closing a
fifth-pass tool debt. Expect **HIT**, and it is the cheapest of this pass's claims to falsify.

**`154-P3`** A fragmented/segmented MP4 carries **`sidx`** and, in a DASH-indexed profile, `tfra` +
`mfro` in an `mfra` box. Pass 153's 2/8 propagator — which patches `stco`/`co64` only — **corrupts
≥ 2 of those four profiles**. Expect **HIT**.

* **`154-P3a`** `sidx` is the one that bites first and hardest, because `sidx` offsets are
  **relative to the end of the `sidx` box** rather than absolute, so a propagator that is correct for
  `stco` is wrong for `sidx` in a *different direction* — it must leave it alone, not fix it up.
  Expect **HIT**, and if it holds, "patch every offset box" is itself the wrong instruction.
* **`154-P3b`** A fragmented MP4 has **no `stco` at all** (offsets live in `trun`, relative to the
  `moof`), so pass 153's propagator is not merely incomplete on this profile — it is a **no-op** that
  reports success. Expect **HIT**. That would make the 2/8 figure optimistic rather than conservative.

### Japan (nomination 3)

**`154-P4`** Article 27-2 of `413AC0000000137`, as amended by `508AC1000000058`, imposes the
**annual public report** duty rather than the labelling duty; the labelling duty sits in the Public
Offices Election Act limb. Expect **HIT**. Falsifier: 27-2 is the labelling article.

### The report-as-artefact census (nomination 4)

**`154-P5`** **No permissive repository addresses a platform transparency-report obligation as a
generated artefact.** Expect **HIT** (the gap is total). This is the prediction this pass would most
like to be wrong about: a refutation is the most valuable row this KB could add.

### Region and method

**`154-P6`** At least **one** of the four regions returns **no new in-force instrument** on this
plane this pass, and it will be written down as a gap rather than omitted. Expect **HIT**.

**`154-P7`** `search/code` totals for this plane are again dominated by **non-media** material, and
at least one token this pass tries will have to be added to the unusable list. Expect **HIT** — it
has held every pass since 145.

**`154-P8`** This pass's **own instruments break at least twice**, and the defects will be recorded in
the code that had them. Expect **HIT**: it has been true for four consecutive passes, and a pass that
claims otherwise is more likely under-testing than correct.
