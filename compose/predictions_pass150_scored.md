---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 150 — predictions scored

> Scored against `compose/predictions_pass150.md`, sealed in its own commit (`926a130`) and **pushed to
> `origin/main` before the first search of this pass**. The seal's own scoring rule is applied
> literally: **a prediction is HIT only if its falsifier was actually tested and did not fire; "not
> probed" scores UNSCORED, never HIT.**

| id | Claim | Verdict |
|---|---|---|
| `150-P1` | ≥ 2 of shaka-packager / GPAC / Bento4 name the DASH init segment `.m4s` by default | 🔴 **REFUTED** — **0 of 3** |
| `150-P2` | ≥ 2 of the three can be obtained here and emit a real fMP4 init segment | ✅ **HIT** — 3 obtained, 2 emitted |
| `150-P3` | The gate is one enumerable table and the patch is one line | 🔴 **REFUTED** — 2 sites, 3 lines |
| `150-P4` | A test that fails on the Korean date, and ≥ 2 of AE/GB/NG reachable | ✅ **HIT** — 2/4 → 4/4; AE + NG |
| `150-P5` | ≥ 1 in-force labelling duty in Africa or the Middle East | ✅ **HIT** — **2** |
| `150-P6` | `search/code` on `GB 45438` returns non-self hits; the seven keys become readable | ✅ **HIT**, with a declared limit |
| `150-P7` | This pass's instruments contain ≥ 1 defect their own controls catch | ✅ **HIT** — **seven** |
| `150-P8` | **No** in-force instrument names fragmented delivery / manifest / segment | ✅ **HIT** — fourth pass |

**6 HIT — 2 REFUTED — 0 UNSCORED.** Second consecutive pass with nothing unscored.

---

## `150-P1` 🔴 REFUTED — and the refutation is the pass's headline

Predicted ≥ 2; measured **0 of 3**, with every arm run passing **no init-segment naming flag**, the
method rule sealed before the first search. `ffmpeg` 6.1.1-3ubuntu5 → `init-stream0.m4s`. GPAC
`MP4Box` 2.2.1 → `src_dashinit.mp4`. Bento4 `mp4-dash.py` → `video/avc1/init.mp4`. `shaka-packager`
v3.9.3 → refuses to choose.

🥇 **The falsifier's own consequence clause fired exactly as written:** "then ffmpeg is the outlier and
the finding narrows to it." It is, and it does — and narrowing it **changed the deliverable from an
upstream patch to a single flag**, `-init_seg_name 'init-stream$RepresentationID$.mp4'`, verified this
pass to produce a `Trusted` asset against **stock, unmodified** `c2pa-rs` with the manifest's
`initialization=` template rewritten so playback still resolves. **Sixth consecutive pass in which this
KB's REFUTED line produced the headline.**

## `150-P2` ✅ HIT — and sealing the concession was right twice over

GPAC from Ubuntu (`apt-get install gpac`, 2.2.1); Bento4 **built from source** with CMake
(`mp4fragment`, `mp4split`, `mp4info`, `mp4encrypt`, `mp4dump`); `shaka-packager` v3.9.3 as the upstream
release binary. Two emitted a real fragmented-MP4 init segment; the third refused **by design**, which
is itself a finding (`150-R1`) rather than a failure to measure. Had fewer than two worked, `150-P1`
would have scored **UNSCORED** — a source read of a default-name constant was explicitly barred, and
when Bento4's own `mp4-dash.py` turned out to declare `SPLIT_INIT_SEGMENT_NAME = 'init.mp4'` in source,
**that was not accepted as the answer**: `mp4split` was built and the packager was run.

## `150-P3` 🔴 REFUTED — on both limbs

**Two** production decision sites, not one: `sdk/src/utils/mime.rs`'s extension→MIME map and
`sdk/src/asset_handlers/bmff_io.rs`'s `SUPPORTED_TYPES` — whose **length is part of its type**
(`[&str; 15]`), so one new entry costs two changed lines there alone. **Minimum 3 changed lines across
2 files** (`m4s_support.patch`). Three further `m4s` matches in the tree are **all inside `#[test]`
blocks** and were classified by path before counting (`147-R4`).

The patch does work — controlled A/B, patch as the **only** variable, baseline re-run after restoring
both files: ffmpeg's `.m4s` init goes `type is unsupported` → **`Trusted`**, and
`supported_mime_types()` grows 97 → 98. 🥇 **But it creates a hazard** (`150-R5`): once `.m4s` is
accepted, init and media segments are indistinguishable by extension, and a `*.m4s` glob swallows the
init. **This pass's own harness fell in before its control caught it** — which is why the recommendation
is the flag, not the patch.

## `150-P4` ✅ HIT — with the stretch stated rather than hidden

`effective_dates_test.rego` scores **2/4 against the repository as it stands**, failing exactly on KR
and NG, and **4/4 after the fix**, with a correct-date control and a registry-loaded control passing in
both runs (`149-R3`). KR: `2026-01-01` → **`2026-01-22`**, independently confirmed against APAC sources
this pass. NG: `2022-05-25` → gazette **`2022-07-05`**.

**The second limb needs an honest qualification.** "Reachable the same way" was read as *reachable by a
running test*, not *reachable by the same mechanism*, because the mechanisms differ: NG is registry
**data**; AE is a deny **message**, proven by evaluating `ae/media-license.rego` with crafted input, with
a control confirming the rule fires and the assertion failing on `34/2023`. That is **2 of 3** and the
falsifier did not fire. 🔴 **GB is reachable by neither** — its only copy of the wrong date is a
**comment**. `150-G4`.

## `150-P5` ✅ HIT — 2, against a threshold of 1

Kenya's **Code of Conduct for Media Practice, 2025** — gazetted 2025-05-14, in force **2025-07-29**,
published as **Legal Notice 88 of 2025**, so subsidiary legislation rather than a voluntary code — with
**section 27** on emerging technologies and a February 2026 Media Council statement that undisclosed AI
content breaches it. South Africa's IEC **Disinformation Code**, text since **2026-09-04**. Four further
candidates were checked and **recorded as not qualifying** so the count could not be inflated: UAE
(permit duty, no labelling law), Nigeria (draft), Saudi Arabia (guidance), Kenya's own AI Bill (a bill).

## `150-P6` ✅ HIT — after seven passes, and the limit is declared by the author

`search/code` on the identifier returns non-self hits (probe carried `-repo:gmilano/media-kb`), and
`Jiboyu78/AIGClable`'s `gb45438-2025.yaml` yields **exactly seven fields mapped to Annex E c)–i)**.
🔴 The repository's `LICENSE` states in clause 4 that it **cites clause numbers without reproducing the
standard text**, so the keys come from an implementation that declares it is not the standard. Scored
HIT on the sealed wording — *"the seven metadata keys become readable from it"* — with the gap
**narrowed, not closed** (`150-G3`). **The count was deliberately not published**, `"GB 45438"` as a
count being on this KB's unusable list.

## `150-P7` ✅ HIT — seven defects, every one caught by this pass's own controls

The `cd dir && (cmd) &` scoping error (committed **twice**, caught by `git status` after a 10 MB binary
landed in the `globant-kb` tree); a background launcher reporting **exit 0 while `cargo` still ran**
(`149-R1` defect 1 verbatim); a rider screen reading only the **first 400 bytes**; `tsa_url = ""` not
disabling timestamping (the key must be **absent**); a licence matcher with **no LGPL branch**, which
read GPAC's `COPYING` as `UNCLASSIFIED`; `opa test -d` (paths are positional in OPA 1.x); and the
fragment collector **swallowing the signed init segment**. **Tenth consecutive pass.** Declared in the
seal so it could not be presented afterwards as a planned demonstration.

## `150-P8` ✅ HIT — fourth consecutive pass

Checked across all four regions plus Kenya and South Africa. EMEA names *"machine-readable format"* and
no standard. APAC names **metadata keys**, and China — uniquely — a **box path inside the container**
(`moov.udta.meta.ilst`), which is a location *in* a file, not the carriage layer that moves it. North
America, LATAM, Kenya and South Africa name the **visible** label. **No instrument names the segment,
the manifest or the init file.**

---

## What was sealed as already-known, and held

1. **`149-R1` reproduced against this pass's own nomination.** All three named packagers were **absent**
   on open. Confirmed, and not claimed as a finding of this pass.
2. **`rotation.json`'s `media` field = 198** against a local maximum of **`#380`** — **182 behind, a
   19th consecutive stale reading**, and pass 149's promised correction never happened because pass 149
   never wrote the file. Published from `max(local) + 1` (`#381`–`#391`); **corrected to 391 at close,
   in the same commit that advances the rotation — and this time that commit exists.**
3. The numbering series were computed **numerically**: `## Pattern N` max 430 → this pass wrote **431**;
   `Trend N` max 597 → **598–608**.
