# p145 — the Annex E / GB 45438-2025 AIGC label READER

Executes `Pattern 415` step 4 ("read all four containers, write one"), which passes 144 and earlier
specified and did not run.

## Run it

```bash
python3 roundtrip_test.py     # write -> read 4 containers -> strip -> assert absent
python3 silent_drop.py        # the MP4/MOV silent-drop measurement
python3 aigc_reader.py FILE   # read one asset, JSON out
./fetch_licence_v2.sh         # licence bytes, 22 spellings x 2 branches, EVERY filename
python3 licence_law10.py      # grant verb + rider + oversize gate
```

`roundtrip_test.py` exits 0 on acceptance. It needs `PIL` and `ffmpeg`/`ffprobe` on PATH.
Run from this directory (the scripts import each other by module name).

## What it measured

- **189-line reader**, four containers. Hand-written parsing needed for JPEG `APP1` (~20 lines) and
  the ISO-BMFF top-level `AIGC` box (~30 lines). `ffprobe` cannot see an unrecognised top-level box;
  `PIL` cannot open an MP4.
- 🔴 **The mov/mp4 muxer silently discards arbitrary metadata keys and exits 0.** The Chinese-language
  Annex E keys and a bare `AIGC` key reach **0 bytes** of an MP4 or MOV. MKV and WebM preserve them.
  **The only MP4-safe `ffmpeg` channel is a standard key (`comment`).**
- 🔴 **`145-R2`: a grant verb is necessary, not sufficient.** `zerone-agents/agent-hub` contains the
  complete unmodified Apache-2.0 text and is **not** Apache-licensed — a *Part I* of additional
  conditions rides above it. `licence_law9.py` (this pass's first attempt) called it Apache-2.0;
  `licence_law10.py` is the fix.
- 🔴 **`145-R3`: `git ls-remote` follows rename redirects** — it proves existence, never identity.

## Provenance and licence hygiene

The seven key names come from this KB's pass-144 census of **Apache-2.0** code
(`wangzhishou/OneBox`) and an **MIT** schema (`zerone-agents/agent-runtime`). **The standard's own
text is unread** (`openstd.samr.gov.cn` NO_DNS — `145-G1`, three passes), so the key names are
corroborated by implementations, not by authority.

Nothing here is vendored from an unlicensed repository. The strip path in `aigc_writer.strip_png`
is a **reimplementation** of publicly documented behaviour; `rsfree/qwen2api` has **no licence file**
in 22 spellings and was read, never copied.

`corpus/` holds licence files fetched verbatim from `raw.githubusercontent.com` as **evidence for the
licence claims in `agents/top.md` and `repos/foundations.md`**. They are third-party licence texts,
each under its own terms.
