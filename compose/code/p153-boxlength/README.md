# p153-boxlength — does arm C generalise off PNG?

Instruments for pass 153. Everything here runs with no network and no third-party asset: the test
media is generated locally by `ffmpeg` from `lavfi testsrc`.

| file | what it is |
|---|---|
| `armc.py` | The arm C library. PNG `iTXt`, JPEG `APP1`, ISOBMFF `moov/udta/uuid`. Written against the bytes because `pymp4` is absent (`149-R1`, 5th pass). |
| `bench.py` | Counts the length fields a conformant in-place write must touch, per container. Scores `153-P1`, `P1a`, `P1c`. |
| `strict.py` | A **strict** ISOBMFF oracle: box tiling + chunk-offset range + **decoded frame hash**. Written because `ffprobe` is not an oracle. |
| `bench2.py` | Scores four architectures (arm C, C1, C2, C3) on whether the video survives. |
| `ffmpeg_remedy.py` | `153-P1b`: six `ffmpeg` profiles, all destroying the label. |
| `s1512_matrix.py` | Nomination 2 / `153-P2`: the NY § 1512 procurement matrix, with positive and negative controls. |
| `avif_test.py` | The seventh box: `iloc`, on a real AVIF. |
| `gap.py` | Scopes this pass's 2/8 coverage honestly against c2pa-rs's eight-box adjustment set. |

## Run

```bash
python3 -I bench.py && python3 -I strict.py && python3 -I bench2.py
python3 -I ffmpeg_remedy.py && python3 -I s1512_matrix.py
python3 -I avif_test.py && python3 -I gap.py
```

## The headline result

Arm C **as pass 152 specified it** — in-place merge-then-replace with every ancestor `size` field
corrected — produces a file that is tiling-clean, single-copy, correctly merged, passes `ffprobe` at
exit 0 with the right duration, and **whose video does not decode**. `stco`/`co64` hold absolute
offsets into `mdat`; a label growing inside `moov` relocates `mdat` underneath them.

| architecture | size fields | chunk offsets | tiling | `ffprobe` | decoded hash |
|---|---|---|---|---|---|
| arm C (pass 152's spec) | 2 | 0 | clean | exit 0 | 🔴 exit 69 |
| **C1 — + offset fixup** | 2 | 1 | clean | exit 0 | ✅ baseline |
| C2 — `free`-absorb | — | — | — | — | 🔴 unavailable (`free` 8 B < 25 B) |
| **C3 — tail-`moov`** | 2 | 0 | clean | exit 0 | ✅ baseline |

## Three defects, recorded in the code that had them

* **`153-D1`** `png_itxt_text` — `split(b"\x00",4)[4]` cannot parse iTXt. Caught by a control.
* **`153-D2`** `iso_insert_label` — corrected sizes, not offsets, so the C1 bench ran on an
  already-broken input. **Caught by reading the numbers**, not by a control.
* **`153-D3`** `AIGC_UUID` — shared ten bytes with the real C2PA UUID. **Caught by reading c2pa-rs.**

## What this does NOT establish

The corpus contains **only `stco`**. `iloc` is demonstrated on AVIF; `sidx`, `tfra`, `mfro`, `saio`
and `tdhd` are **untested** because `MP4Box`, `mp4fragment`, `shaka-packager`, Bento4 and `gpac` are
all absent. **This bench cannot distinguish a 2/8 propagator from an 8/8 one.** Use
`contentauth/c2pa-rs` (MIT OR Apache-2.0), whose `adjust_known_offsets` handles all eight.
