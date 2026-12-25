# `p147-carriage-gate` — the instruments of pass 147

**Two of these shipped BROKEN and are kept that way on purpose.** This KB's rule is that when a pass's
own instrument fails against reality, the failure is the artefact — so the v1 files stay, labelled, with
the defect written into their header comments, beside the v2 that fixes it.

| File | What it is |
|---|---|
| `carriage_survival_test.sh` | 🥇 **The instrument that produced the pass's headline.** Builds an asset carrying a real C2PA `uuid` box and runs it through four ffmpeg delivery profiles. **Result: all four destroy the field and exit 0.** |
| `c2pabox.py` | Inserts and detects a C2PA `uuid` box (UUID `d8fec3d6-1b0e-483c-9297-5828877ec481`). No dependencies. Run with `python3 -I`. |
| `mp4ff_roundtrip.go` | The control: decode→encode through `Eyevinn/mp4ff` (MIT). **Preserves the box byte-for-byte** — 23,447 → 23,447 B, and 23,482 → 23,482 B for the two-box merkle case. |
| `licence_probe_v1_BROKEN.sh` | 🔴 **DEFECT (`147-R2`):** probes `main` **and** `master` as if that were two branches. GitHub redirects renamed branches, so `master` returns 200 on repos with no `master` ref — it reads the default branch twice and **cites a path that does not exist**. It does *not* produce false absences; it produces false **path provenance**. |
| `licence_probe_v2.sh` | ✅ Resolves the real default branch with `ls-remote --symref` first. One extra call. |
| `carriage_probe_v1_BROKEN.sh` | 🔴 **DEFECT (`147-R4`):** case-insensitive substring grep. Reported `c2pa=2`/`aigc=32` on `owncast` — all of it npm **integrity hashes** and **base64** in build bundles. |
| `carriage_probe_v2.sh` | ✅ Case-sensitive, source paths only, build layer excluded, **positive control required** in every batch. |
| `census_repos.txt`, `cited_repos.txt` | The repositories probed, and the ones cited in this pass's tables. |
| `carriage_results_v1.txt`, `carriage_results_v2.txt` | Raw output of both probe revisions, so the correction is auditable. |

## Reproducing the headline

```bash
./carriage_survival_test.sh /tmp/p147lab          # ffmpeg: field destroyed in all four profiles
go run mp4ff_roundtrip.go /tmp/p147lab/signed.mp4 /tmp/out.mp4   # mp4ff: byte-identical
```

## What the gate must return

Three verdicts per object, never two — `PRESENT`, `STRIPPED`, `NOT_CARRIABLE`. See `P70` in
`compose/patterns.md`. A two-valued check accuses MPEG-TS of non-compliance for a container property.

## Limits of these instruments, stated

- **The visible half of the duty is NOT attested.** `tesseract` is not installed in this environment;
  `147-P4` is **UNSCORED**, not passed.
- **The five-reader interoperability matrix was NOT run** (`147-G6`). `147-P1` is **UNSCORED**.
- `curl -sI` against `*.gov` / `eur-lex` hosts remains unusable here (403); `raw.githubusercontent.com`,
  `git clone`, `git ls-remote`, `go test` and `ffmpeg` all work.
