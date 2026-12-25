# p146 — the foreign-asset pass

Pass 145 built an Annex E reader and read only fixtures it had written itself, so
*correct* meant *self-consistent*. This pass read assets this KB did not write.

## What is here

| File | What it does |
|---|---|
| `census_assets.sh` | Clones the five implementer repos and scans every committed image/video at **byte** level for the TC260 namespace, with an **XMP-presence control** so an absent field and an unreadable container cannot be confused. |
| `census_result.tsv` | The result: **1,155 assets, 233 carrying XMP, 0 carrying Annex E.** |
| `container_matrix.sh` | Writes a custom key and a standard key into six containers and reads both back with `ffprobe`. |
| `matrix.tsv` | The result: custom keys survive **only** Matroska (**uppercased**); standard tags survive 5 of 6; **MPEG-TS carries neither**. |
| `aigc_reader_v3.py` | The corrected reader. Fixes D1/D2/D3 below and adds the `NOT_CARRIABLE` verdict. Retains pass 145's PNG/JPEG/ISO-BMFF readers **by delegation** rather than reimplementing them. |
| `proof_matrix.tsv` | v1 against v3 on four fixtures: 3 corrected, 1 unregressed. |
| `rider_probe.sh` | The `145-R2` rider screen. ⚠️ **Shipped with its defect recorded** — see below. |

## The three reader defects, measured against real output

* **D1 — the delimited comment.** `read_ffmpeg` parsed the `comment` tag only as
  JSON or as XMP. `xixihhhh/clipforge` (1,762★) writes a **semicolon-delimited
  `key=value` string**. Genuine compliant output read as **ABSENT**.
* **D2 — an invented vocabulary.** `CN_KEYS` mapped `生成标识 / 内容生成者 /
  生成编号`. clipforge's actual keys are **`内容 / 服务提供者 / 内容制作编号`**.
  The map did not contain the only Chinese vocabulary in production. v3 keeps the
  pass-145 guesses as aliases so nothing previously readable regresses.
* **D3 — case sensitivity.** Keys were matched case-sensitively. The Matroska
  family **uppercases tag names**, so `Label` returns as `LABEL` and **every**
  `.mkv`/`.webm` asset read ABSENT.

## Run it

```sh
./census_assets.sh /path/to/empty/dir     # the asset census (clones ~3 GB)
./container_matrix.sh                     # the container x key-class matrix
AIGC_V1_DIR=../p145-annexe-reader python3 -I aigc_reader_v3.py ASSET...
```

`AIGC_V1_DIR` tells v3 where pass 145's module is. If it cannot import it, v3
reports `v1_available: false` rather than silently narrowing to one reader —
the failure mode this directory exists to stop.

## 🔴 `rider_probe.sh` ships with its own defect recorded

Its first run flagged `authzed/spicedb` as carrying a rider on the marker
`may not use`, which is **inside canonical Apache-2.0 boilerplate**, and it
flagged every GPL/AGPL repo on `Additional Terms`, which is a **section heading
of the GPL itself**. It also reported `directus/directus` as having **no licence
file** across 8 spellings — a false absence, because Directus keeps its licence
at lowercase `license`, which **`Pattern 414` and this KB's own `Trend 343`
already prescribe probing for.**

It is kept, unfixed and labelled, because the lesson is the artefact: a marker
list applied without a canonical baseline manufactures riders, and a short
spelling list manufactures absences. Use `fetch_licence_v2.sh` in
`../p145-annexe-reader/` for the licence itself; use this only as a reminder.
