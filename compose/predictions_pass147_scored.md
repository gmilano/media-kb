---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 147 — predictions scored

> Scored against `predictions_pass147.md`, which was sealed in its own commit (`a808691`) **before the
> first search of this pass**. The seal's own scoring rule is applied literally: **a prediction is HIT
> only if its falsifier was actually tested and did not fire; "not probed" scores UNSCORED, never HIT.**

| id | Claim | Verdict |
|---|---|---|
| `147-P1` | No single asset satisfies all five implementers' readers | 🔴 **UNSCORED** |
| `147-P2` | The carriage gap is **total** — no implementation anywhere | 🔴 **REFUTED** |
| `147-P3` | ≥ 1 further published passage traces to a generated corpus **or an unmarked mirror** | ✅ **HIT** |
| `147-P4` | OCR check < 150 lines, false-negative rate > 20 % | 🔴 **UNSCORED** |
| `147-P5` | No region's **in-force** instrument addresses transport/delivery | ✅ **HIT** |
| `147-P6` | This pass's own instrument breaks, caught by its own control | ✅ **HIT** (three defects) |
| `147-P7` | A carriage repo ships ≥ 1 asset and **zero** carry provenance | ✅ **HIT** |

**3 HIT · 1 REFUTED · 1 HIT-as-method · 2 UNSCORED.**

---

## `147-P2` — REFUTED, and it produced the headline

**Sealed:** *"There is no open-source implementation of AI-content labelling at the carriage layer at
all — not in HLS or DASH manifests, not in SCTE-35, not in any packager."* The stated falsifier was
"≥ 1 packager, manifest generator or transport muxer writes any provenance/label field."

**The falsifier fired, in a form the seal did not anticipate.** Five permissive carriage-layer
implementations exist: `qualabs/c2pa-live-video-toolkit` (Apache-2.0 — live CMAF DASH/HLS signing by
**C2PA §19.3 ManifestBox** and **§19.4 VSI**, with an attack-proxy and three npm packages),
`ARD-C2PA-SAMPLES/C2PA-hls.js-validation` (MIT — a public broadcaster's fragment-level validator with
trust lists), `streaming-video-technology-alliance/common-media-library` (Apache-2.0, 85★ — the industry
alliance's own validator), `Security4Media/c2pa-video-player` (Apache-2.0) and
`blakewallan/c2pa-manifest-validator` (Apache-2.0).

🔑 **But the sealed sentence was half right in a way worth keeping: not one of them lives in a
packager.** Every one is a **sidecar** — a signer after the packaging step or a validator inside the
player. **`shaka-packager`, `srs`, `owncast`, `gpac` and `OvenMediaEngine` contain zero provenance
tokens**, and the HLS playlist and DASH MPD carry no provenance field. **So the refutation is precise:
the carriage layer is implemented, and the PACKAGER is not** (`147-G1`, `147-G2`, `147-G3`).

**Sixth consecutive pass of this KB whose headline comes from a refuted line.**

## `147-P5` — HIT

No in-force instrument in any of the four regions names a manifest, a stream or a transport packet.
California SB 942/AB 853, New York GBL § 396-b, Texas TRAIGA, EU AI Act Art. 50, China's labelling
measures and Korea's AI Basic Act all bind a **provider, deployer, platform or advertiser**. The single
near-miss is a **Mexican initiative of March 2026** that would amend telecommunications and broadcasting
law — **and it is not law**, so the falsifier did not fire. 🔑 **The regulatory gap sits in the same
layer as the engineering gap.**

## `147-P6` — HIT, three defects

1. **`147-R2`** — `main`/`master` is not a two-branch probe; GitHub redirects renamed branches, so the
   probe reads the default twice and **cites a branch with no ref**. Caught by a control: an arbitrary
   branch name returns 404 while `master` returns 200 on repos with no `master`.
2. **`147-R4`** — a case-insensitive substring grep matched `c2pa` inside an **npm integrity hash** and
   `aigc` inside **base64**. Caught by reading the matching paths instead of trusting the count.
3. **The silent one** — the shipped `carriage_survival_test.sh` resolved its helper relatively, before
   `cd`, so every step got no input and it **still printed a clean, empty report**. Caught only by
   running the **published copy from its published location**.

**Declared in the seal precisely so it could not be presented afterwards as a planned demonstration.**

## `147-P7` — HIT

`Eyevinn/mp4ff` ships **54** committed media assets; `shaka-packager` ships **630**. **None of the 684
carries a C2PA or JUMBF structure.** With pass 146's 1,155: **1,839 assets, zero conformant.** 🥇 The
library that provably preserves the field ships **no fixture containing it** — its C2PA test builds the
box in code from a string literal.

## `147-P3` — HIT, on the limb that is worse than the one predicted

The seal allowed "a generated corpus **or an unmarked mirror**". **No further synthetic statute was
found; an unauditable citation was.** This KB publishes a multi-sentence **verbatim** quotation of
India's Cinematograph (Certification) Rules, 1983, attributed only to *"a GitHub mirror of the Indian
central-rules corpus"* — **and names no repository, commit or path.** Of 464 distinct GitHub URLs cited
across `market.md` and `trends.md`, **zero** fall within ±300 lines of that quotation. 📌 **The text
reads as authentic and may well be genuine — which is the problem: it is unauditable by construction and
nothing about it looks wrong.** Carried to pass 148 as `147-R5`.

---

## The two UNSCORED, stated without softening

**`147-P1` — not tested.** The five implementers' readers were **not installed and not run**. What this
pass did instead is strictly *upstream*: whether a conformant asset survives **carriage** at all. It does
not, under the default packager — which makes reader interoperability moot for streamed delivery until
the carriage gate exists. **That is a reason the question changed, not a reason to call the prediction
answered.** Carried as `147-G6`, and 🥇 **now cheaper than when it was sealed**: `@svta/cml-c2pa`,
`@contentauth/c2pa-web` and the Qualabs plugins are all on npm, and `node` v22 and `go` 1.27 both work
here.

**`147-P4` — not testable here.** `tesseract` is **not installed**, which the seal named in advance as
the unscored condition. The visible half of the duty is unmeasured for a second consecutive pass, and
every report produced by `P70`'s gate marks it **UNVERIFIED** rather than assuming it.

---

## What the seal got right about method, and what it missed

**Right:** declaring the channel before the numbers (`147-R1`) caught both probe defects, because the
controls were written into the plan rather than added after a surprising result. **Missed:** the seal
treated "census" and "execution" as the same kind of evidence. They are not. **Six passes of counting
repositories could not have produced this pass's headline; one asset and four commands did** — and the
environment had been able to run `ffmpeg` and `go test` for all 146 previous passes.
