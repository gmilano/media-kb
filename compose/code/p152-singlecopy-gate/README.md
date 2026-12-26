# p152 — the SINGLE-COPY gate

Instruments for pass 152. **Every one of them was run from this directory**, and the numbers published
in `intel/trends.md`, `intel/market.md`, `agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md` and `compose/patterns.md` come from these runs and from nowhere else.

## The question

`GB 45438—2025` clause **6.1 c)**, read from the mirror pass 151 committed
(`../p151-diagnostic-gate/corpus/GB45438-2025_pdftotext_mirror.md`, line 411):

```
c) 人工智能生成合成的内容文件中,应仅保留一份文件元数据隐式标识。
   "in an AI-generated synthetic content file, only ONE COPY of the file-metadata
    implicit label shall be retained."
```

Passes 148–150 built and recommended a **post-packager sidecar** signer. Does that architecture
produce one copy or two?

## Files

| file | what it does |
|---|---|
| `xmp_aigc.py` | Faithful Python port of `wangzhishou/OneBox :: XmpAigcPacket.kt` (Apache-2.0, 5,076 B). Kotlin is **not installed** in this container, so the port exists — and `fidelity_control()` tests the port, because a port is not the original. |
| `singlecopy_gate.py` | The gate. Real 64×64 PNG from `ffmpeg`, real `iTXt` chunks, real CRC32s. Arms A (producer only), B (post-packager sidecar), C (in-place merge-replace). Counts chunks, not strings. |
| `arm_d_matrix.py` | Adds arm D (naive in-place overwrite) and scores all four arms against **both** instruments — CN cl. 6.1 c) and NY § 1512 — plus element completeness against cl. 6.1 a). |
| `carriage_ny1512.py` | Runs the arm-A asset through five routine image profiles and measures label survival against § 1512's no-degradation duty. |
| `licence_bytes.sh` | Licence by bytes, 22 spellings, whitespace-normalised grant verb, whole-file rider screen with a **copyleft exclusion** (`151-R7`) and an **Apache-masthead exclusion** (new, defect 3 below). |
| `element_audit.py` | Screens fetched implementations for all five cl. 6.1 a) elements and for dedup signals. **Selects candidates only** — every hit was then read by hand (`Trend 560`). |
| `fetch_impls.sh` | Existence by `git ls-remote`, content by `raw.githubusercontent.com`. |
| `corpus/NY-S6954-A_delivered-to-governor_mirror.txt` | 10,261 B, SHA-256 `fe6072dc54214ef40f079265809d5b7aa9069ff1a173e277c12c265583fe26e6`. The NY statutory text, from a repository mirror after `www.nysenate.gov` returned **403 at the proxy**. |
| `orphan_check.py` | Carried from p151. Table/placeholder quality gate. |

## Result

```
architecture                               copies   CN 6.1c)   producer elems   NY 1512
A  producer only (no propagator)           1        PASS       3/3              PASS      (3/5 elements)
B  post-packager sidecar (passes 148-150)  2        FAIL (2)   3/3              PASS      (5/5 elements)
C  in-place MERGE then replace             1        PASS       3/3              PASS      (5/5 elements)
D  in-place NAIVE overwrite                1        PASS       0/3              FAIL      (2/5 elements)
```

**Arm C is the only architecture that satisfies both instruments and clause 6.1 a).** Arm B — this
KB's own published recommendation across three passes — is not.

Controls that make arm B a finding rather than an artefact: `arm_b_crc_ok: true` (both chunks valid),
`arm_b_both_parse: true` (both independently parseable), `arm_b_payloads_differ: true`.

## Defects caught, with their controls — `152-P7`, twelfth consecutive pass

1. **The fidelity control's own invariant was wrong.** It asserted `'"{' not in packet`, which **fails
   on a correct packet**: `{` legitimately follows the attribute's opening quote. The control accused
   the port; the port was right. Fixed to measure the invariant on the **extracted value**.
   *Caught by: the control firing on a packet that was manually verified correct.*
2. 🥇 **The rider screen had a false negative — and it was caught by READING a licence, not by
   screening one.** The screen matched `commons clause|additional restriction`. `jeffstric/ZJT`'s
   rider says **"additional conditions"**. The screen returned **0** on a 5,447-byte source-available
   licence carrying a multi-workspace prohibition, a branding-retention duty and an Enterprise gate.
   **It reported clean on the one repository whose licence blocks the engagement.**
   *Caught by: reading the first three lines of a file the screen had already passed.*
3. 🔴 **Fixing defect 2 immediately produced a false positive on every canonical Apache-2.0 file on
   Earth**, because **section 4 of the canonical Apache text says "additional or different license
   terms and conditions"**. Four of the census's repositories were instantly mislabelled as
   rider-encumbered. This is `151-R7` one licence over. Fixed with a **masthead discriminant** — a
   rider is a *preamble*, so a file opening with `Apache License Version 2.0, January 2004` cannot
   carry one — and deliberately **not** a byte count (`148-R3`).
   *Caught by: re-running the whole census after the fix instead of only the repository that
   motivated it. Re-tested in both directions per `149-R3`: control A (ZJT must still flag) passes,
   control B (canonical Apache must not) passes.*

4. 🔴 **`orphan_check.py` invoked with NO arguments printed `rows analysed: 0  flagged: 0` and
   exited 0.** A clean report over nothing, indistinguishable at a glance from a clean report over
   everything — the exact failure shape pass 147 logged ("failing silently while still printing a
   clean empty report"). It was operator error, and the tool made the operator error invisible.
   *Caught by: the row count being implausibly round.* Re-run with the eight content files named:
   **16,559 rows analysed, 0 orphans, 0 placeholders.**
   **`152-R4`: a quality gate that accepts an empty work list must exit non-zero.**

**`152-R2`: a rider screen keyed on rider WORDS has now failed in two consecutive passes on two
different licences. Key it on the structural fact instead.**

## Reproduce

```sh
cd compose/code/p152-singlecopy-gate
ffmpeg -loglevel error -y -f lavfi -i "color=c=teal:s=64x64:d=1" -frames:v 1 input/base.png
python3 -I singlecopy_gate.py
python3 -I arm_d_matrix.py
python3 -I carriage_ny1512.py
./licence_bytes.sh jeffstric/ZJT wangzhishou/OneBox contentauth/c2pa-rs
python3 -I element_audit.py
```

## Declared limits

* **The NY print read is `6954--A`.** Secondary coverage names **`S6954B`/`A6540E`** as the version
  signed, and reports agreed **chapter amendments**. The differences between prints were **not
  measured**. Everything quoted here is marked as the `--A` print. `152-G7`.
* Arm C is demonstrated in **PNG only**. JPEG and ISOBMFF are `152-G1`.
* § 1512 exposure is measured against **`ffmpeg` only**. Pillow, libvips, sharp and ImageMagick are
  `152-G2`.
* `opa` was **absent on open for the fourth consecutive pass**, so the policy firing census of
  `151-G3` was not reached. Recorded as **"not probed"**, which `151-R9` requires be kept distinct
  from pass 151's **"probed and refused"**.
