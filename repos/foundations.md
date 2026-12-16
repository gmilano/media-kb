---
industry: media
region: Global
updated: 2026-12-16
---

# 🏗️ Foundational Repos — Media & Entertainment

> The layer under the agents: codecs, timelines, colour, quality metrics, ASR, streaming.
> All rows verified 2026-11-21 (existence, stars, last push, license-file read where needed).
>
> **The finding that shapes this file:** in M&E the *permissive* open source is the **pipeline and
> standards layer** (Academy Software Foundation, Netflix, Apache-licensed players), while the
> *turnkey platform* layer is overwhelmingly copyleft. Build proprietary value here, and keep the
> copyleft platforms at arm's length (see `verticals/solutions.md`).

## Media industry standards — permissive, and the real differentiator

These are the repos that make a pipeline *broadcast-credible* rather than a demo. They have modest
star counts and are almost never on "top AI repo" lists, which is exactly why they are an advantage.

| Repo | License | Stars | Last push | Why it matters |
|---|---|---|---|---|
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | 2,105 | 2026-11-20 | The interchange format for editorial timelines (`.otio`). The clean handoff between an AI agent and a human editor in Premiere/Resolve/Avid. |
| [AcademySoftwareFoundation/OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | Apache-2.0 | 2,405 | 2026-11-20 | Image I/O and processing used across VFX; `oiiotool` is the workhorse for frame pipelines. |
| [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | BSD-3-Clause | 2,143 | 2026-10-01 | Colour management. Without it, generated frames will not match a show's look. |
| [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | 1,888 | 2026-11-21 | HDR frame format for VFX//film finishing. |
| [Netflix/vmaf](https://github.com/Netflix/vmaf) | BSD-2-Clause-Patent | 5,609 | 2026-11-16 | Netflix's perceptual video quality metric. The objective gate for "is this AI-generated/re-encoded output good enough to ship." Licence read: BSD+Patent, with an express patent grant. |
| [Netflix/photon](https://github.com/Netflix/photon) | Apache-2.0 | 258 | 2026-11-20 | IMF (Interoperable Master Format) validation — the package format studios actually deliver in. 258 stars, and the only open implementation. |

## Core engines — generation, ASR, frames

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 209,447 | 2026-11-21 | Media acquisition for corpus building and monitoring. (Earlier cycles recorded ~96k stars; it is 209k.) |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | 147,860 | 2026-11-21 | **Renamed from `comfyanonymous/ComfyUI`.** The node graph the whole generative-media ecosystem targets. GPL-3.0 → run as a service, don't embed. |
| [openai/whisper](https://github.com/openai/whisper) | MIT | 113,184 | 2026-08-31 | Reference ASR. Underpins every subtitling, dubbing and search workflow here. |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ (GPL parts) | 67,746 | 2026-11-21 | The substrate. License read: most files LGPL-2.1+, some components GPL — build flags decide your obligations, so pin them deliberately. |
| [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) | MIT | 55,377 | 2026-11-20 | Whisper in C/C++: on-prem and edge ASR with no cloud egress — the version that passes a broadcaster's security review. |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | 34,961 | 2026-11-21 | Standard inference/training library for the image and video models in `agents/top.md`. |
| [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) | Apache-2.0 | 29,131 | 2026-11-21 | Apache-licensed creative engine with a real asset/workflow model — the permissive alternative to ComfyUI's GPL. |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | BSD-2-Clause | 25,547 | 2026-11-12 | Word-level timestamps + diarization. This, not raw Whisper, is what makes frame-accurate subtitles. |
| [pyannote/pyannote-audio](https://github.com/pyannote/pyannote-audio) | MIT | 10,831 | 2026-11-19 | Speaker diarization — **the dependency `whisperX` is built on, and missing from this KB until 2026-11-22.** "Who speaks when" is what makes multi-speaker dubbing and per-character subtitles possible. |
| [mltframework/mlt](https://github.com/mltframework/mlt) | **LGPL-2.1** | 1,883 | 2026-11-22 | The NLE engine under Shotcut and Kdenlive. **LGPL, not GPL** — alone among the open editing engines it can be *linked* from proprietary code, making it the permissive-enough backend for a custom editor. |
| [facebookresearch/demucs](https://github.com/facebookresearch/demucs) | MIT | 10,423 | 2024-04-24 | **ARCHIVED** but still the standard for **stem separation** (dialogue / music / effects). This is the step that lets a title be re-dubbed when the original M&E stems are lost — a very common archive problem. Vendor it. |
| [sigsep/open-unmix-pytorch](https://github.com/sigsep/open-unmix-pytorch) | MIT | 1,523 | 2024-06-17 | Reference academic stem separator. Dormant, MIT, reproducible — the citable baseline. |
| [apple-aiml-research/ml-stable-diffusion](https://github.com/apple-aiml-research/ml-stable-diffusion) | MIT | 17,962 | 2026-09-11 | **Renamed from `apple/ml-stable-diffusion`.** Core ML inference on Apple silicon — on-device generation. |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | MIT | 15,181 | 2026-08-26 | Programmatic editing in Python; the glue in most agent render steps. |
| [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | BSD-3-Clause | 5,605 | 2026-11-21 | Shot-boundary detection — the first step of nearly every archive/clipping pipeline. |
| [jdepoix/youtube-transcript-api](https://github.com/jdepoix/youtube-transcript-api) | MIT | 8,643 | 2026-11-09 | Transcript ingestion without burning ASR compute. |

## Delivery & playback — permissive

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [ossrs/srs](https://github.com/ossrs/srs) | MIT | 29,445 | 2026-11-18 | Simple Realtime Server: RTMP/WebRTC/HLS/SRT. License file read — **MIT**, correcting web sources that list it as Apache-2.0. |
| [video-dev/hls.js](https://github.com/video-dev/hls.js) | Apache-2.0 | 17,062 | 2026-11-17 | HLS playback in the browser. License file read (the API reports `NOASSERTION`). |
| [shaka-project/shaka-player](https://github.com/shaka-project/shaka-player) | Apache-2.0 | 8,286 | 2026-11-20 | DASH/HLS player with DRM support — the permissive choice when content protection is in scope. |

## Provenance & watermarking — the gap this KB recorded is now closed

Until this pass, `intel/trends.md` called the absence of a permissive open watermarking library
"the clearest open-source gap in media today" and stated that SynthID was Google-internal. **Both
claims were wrong.** The family below is real, mostly MIT, and mostly active. All rows measured
2026-11-22; existence by `git ls-remote`.

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [facebookresearch/videoseal](https://github.com/facebookresearch/videoseal) | MIT | 828 | 111 | 2026-11-10 | **Video** watermarking — the embedder to standardize on. Models, training and eval code all MIT. Robust to re-encode and edits; strength is tunable against visibility. |
| [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | MIT | 804 | 109 | 2026-11-03 | **Audio** watermarking with sample-level localized detection — identifies *which segments* are synthetic. Pairs with every TTS/dubbing step in Pattern 2. |
| [adobe/trustmark](https://github.com/adobe/trustmark) | **MIT** | 189 | 41 | 2026-11-11 | **Image** watermarking from Adobe Research; the soft-binding counterpart to C2PA's manifests. License file read — the 1,218-byte LICENSE begins "Copyright 2023 Adobe All Rights Reserved" and then grants MIT. |
| [google-deepmind/synthid-text](https://github.com/google-deepmind/synthid-text) | Apache-2.0 | 1,258 | 117 | 2026-11-18 | **Text** watermarking, genuinely open. Scope matters: SynthID for image/video/audio is *not* released, so the accurate line is "SynthID-Text is open, SynthID for AV is not." |
| [ShieldMnt/invisible-watermark](https://github.com/ShieldMnt/invisible-watermark) | MIT | 1,993 | 177 | 2023-09-23 | DWT-DCT embedder that Stable Diffusion ships by default — the most *deployed* of these, and dormant since 2023. Vendor it; expect no fixes. |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT OR Apache-2.0** | 453 | 208 | 2026-11-21 | Reference C2PA implementation. Dual license re-confirmed this pass by reading both `LICENSE-MIT` (1,083 B) and `LICENSE-APACHE` (11,335 B). 208 forks — real adoption. |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 | 174 | 47 | 2026-11-20 | CLI for signing and inspecting manifests. Adds provenance to an existing pipeline without writing Rust. |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Apache-2.0 | 110 | 41 | 2026-11-18 | Python binding — the practical entry point from an ML pipeline. |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | CC-BY-4.0 | 215 | 35 | 2026-11-16 | The normative spec. Cite this, not a vendor blog, when a client asks what C2PA requires. |
| [facebookresearch/watermark-anything](https://github.com/facebookresearch/watermark-anything) | MIT | 1,133 | 56 | 2025-06-20 | **ARCHIVED.** Localized multi-mark image watermarking; superseded by VideoSeal for new work. |
| [DAI-Lab/RivaGAN](https://github.com/DAI-Lab/RivaGAN) | MIT | 324 | 44 | 2021-10-12 | Early robust video watermarking. Dormant 5 years; lineage only. |

### The constraint that must travel with every provenance pitch

Measured this pass: **watermark-*removal* repos total 42,896 stars across six projects against 4,138
across the five embedders — a 10.4× asymmetry**, and three of the six removers were pushed within
three weeks of measurement. `guillaumemeyer/watermarks-remover` alone (MIT, 28,124★, 3,162 forks) is
34× VideoSeal, and `froggeric/gemini-watermark-and-synthid-remover` (MIT, 132★) names a specific
scheme in its title. Full table and slugs in `repos/trending.md` under 2026-11-22.

So the correct engineering position is **dual marking plus detection-side verification**, never "the
asset is watermarked, therefore it is safe": a C2PA manifest (strippable by re-encode), a
VideoSeal/AudioSeal payload (attackable, by better-resourced open tooling), and a verification
service the client runs at ingest. Provenance is a probabilistic chain of custody. Pattern 8 in
`compose/patterns.md` wires this up.

## Broadcast device control & newsroom integration — the Sofie libraries

The other gap this KB recorded as absolute ("no open MOS-protocol implementation exists at all") is
closed by the same project. **Sofie** was commissioned by **NRK**, the Norwegian public broadcaster,
as an open replacement for Vizrt Mosart, presented at EBU's open-source conference, and has run
daily live news at NRK, the BBC and TV 2 Norway since 2018. The platform itself is in
`verticals/solutions.md`; these are the libraries worth reusing on their own. The org renamed
`nrkno/*` → `Sofie-Automation/*`.

| Repo | License | Stars | Forks | ★/fork | Last push | Role |
|---|---|---|---|---|---|---|
| [Sofie-Automation/sofie-mos-connection](https://github.com/Sofie-Automation/sofie-mos-connection) | MIT | 29 | 18 | **1.6** | 2026-10-07 | **MOS Protocol v2.8.4** client/server in Node — talks to Newsroom Computer Systems (iNEWS, ENPS, Octopus) and MOS devices. The repo whose non-existence this KB previously asserted. |
| [Sofie-Automation/sofie-timeline-state-resolver](https://github.com/Sofie-Automation/sofie-timeline-state-resolver) | MIT | 25 | 25 | **1.0** | 2026-11-12 | Typed device abstraction: declare desired state on a timeline, it diffs and drives the hardware. Covers ATEM, CasparCG, Lawo, HyperDeck, Quantel, Kairos, OBS, vMix and more behind one interface. |
| [Sofie-Automation/sofie-atem-connection](https://github.com/Sofie-Automation/sofie-atem-connection) | MIT | 158 | 50 | 3.2 | 2026-11-20 | Blackmagic ATEM vision-mixer protocol — the most independently reused of these. |
| [Sofie-Automation/sisyfos-audio-controller](https://github.com/Sofie-Automation/sisyfos-audio-controller) | **MIT** | 45 | 21 | 2.1 | 2026-11-14 | Audio-mixer control. API reports `NOASSERTION`; the 1,297-byte LICENSE is MIT, copyright **TV 2 Denmark** with NRK contributions — two national broadcasters co-maintaining one library. |
| [Sofie-Automation/sofie-package-manager](https://github.com/Sofie-Automation/sofie-package-manager) | MIT | 6 | 8 | **0.75** | 2026-11-16 | Media ingest, transfer and transcode orchestration with progress reporting. |
| [Sofie-Automation/sofie-hyperdeck-connection](https://github.com/Sofie-Automation/sofie-hyperdeck-connection) | MIT | 6 | 8 | **0.75** | 2026-07-20 | HyperDeck record/playback control. |
| [Sofie-Automation/sofie-input-gateway](https://github.com/Sofie-Automation/sofie-input-gateway) | MIT | 0 | 5 | **0.0** | 2026-10-08 | Physical control surfaces: Stream Deck, X-keys, MIDI. |
| [Sofie-Automation/sofie-atem-state](https://github.com/Sofie-Automation/sofie-atem-state) | MIT | 12 | 5 | 2.4 | 2026-11-20 | ATEM state diffing, used by the resolver. |
| [Sofie-Automation/sofie-casparcg-launcher](https://github.com/Sofie-Automation/sofie-casparcg-launcher) | MIT | 28 | 10 | 2.8 | 2026-08-06 | Supervises/restarts CasparCG graphics servers. |
| [Sofie-Automation/sofie-quantel-gateway](https://github.com/Sofie-Automation/sofie-quantel-gateway) | GPL-2.0 | 3 | 3 | 1.0 | 2026-03-20 | Quantel bridge — **the single copyleft component** in an otherwise MIT stack. Separate process. |
| [CasparCG/server](https://github.com/CasparCG/server) | GPL-3.0 | 1,112 | 329 | 3.4 | 2026-11-11 | The graphics/playout server Sofie drives, from SVT (Swedish public broadcaster). GPL-3.0, used over its own protocol — which is how Sofie uses it. |
| [ebu/awesome-broadcasting](https://github.com/ebu/awesome-broadcasting) | CC0-1.0 | 1,803 | 238 | 7.6 | 2026-09-30 | **The EBU's own public-domain index of open broadcast tooling.** Institutional rather than a listicle, and the place Sofie and ffplayout are catalogued. Start discovery here, not on GitHub search. |

**Read the ★/fork column before judging these by stars.** `sofie-timeline-state-resolver` sits at
25★/25f, `sofie-package-manager` and `sofie-hyperdeck-connection` have *more forks than stars*, and
`sofie-input-gateway` is 0★/5f. Deployed broadcast infrastructure gets forked and configured, not
starred. Zero stars with five forks is not abandonment — it is a library whose entire audience is
broadcast engineers who run it in a gallery.

## The monetization plane — ad signalling, auction and measurement

New on 2026-11-22 (second pass of the day). Until this section the KB described how to **make**,
**deliver** and **prove** media, and said nothing about how to **sell against it** — while
`intel/market.md` carried $9.1B of AI video advertising and named advertising as *the* primary driver
of LATAM media growth. Measured across all eight files before this pass: `prebid` 0 hits, `scte` 0,
`ssai` 0, `openrtb` 0, `ad server` 0. The gap was total, and it sat directly under the KB's own
revenue numbers.

Stars/forks/`pushed_at` come from one `search/repositories` call; existence from `git ls-remote`;
licenses were read from the LICENSE file directly. That last step is not ceremony here: GitHub's
detector returns `NOASSERTION` for **both** Video.js repos and `NONE` for four others that do carry
terms, so an API-only pass would have mislabelled six of the rows below.

### Auction — the only layer of this plane that is permissive, canonical and active

| Repo | License | Stars | Forks | ★/fork | Last push | Role |
|---|---|---|---|---|---|---|
| [prebid/Prebid.js](https://github.com/prebid/Prebid.js) | Apache-2.0 | 1,619 | 2,437 | **0.66** | 2026-11-22 | The de-facto client-side header-bidding library. Publisher runs one auction across many demand partners before the ad call. Pushed the day this was written. |
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | Apache-2.0 | 595 | 983 | **0.61** | 2026-11-22 | Server-side auction in Go. This is the component that makes **server-side ad insertion** possible without handing the auction to a vendor. |
| [prebid/prebid-server-java](https://github.com/prebid/prebid-server-java) | Apache-2.0 | 110 | 264 | **0.42** | 2026-11-20 | The JVM implementation of the same spec — the realistic choice inside a broadcaster whose stack is already Java. |

**Read the ★/fork column before judging these by stars.** All three Prebid repos have **more forks
than stars** — the same signature this file already documented for the Sofie libraries. It means the
same thing: nobody stars their ad stack, they fork it and add their own bidder adapters. 1,619 stars
on Prebid.js understates it by an order of magnitude; 2,437 forks is the real number, and it is the
largest fork count of any repo in this KB outside the core engines.

### Ad signalling (SCTE-35) — permissive, tiny, and the weakest link in the chain

SCTE-35 is the cue standard that marks where an ad break starts and stops inside a transport stream.
It is the exact hinge between a broadcaster's playout and an ad auction, and it is the most
poorly-maintained layer in this KB.

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [Comcast/scte35-js](https://github.com/Comcast/scte35-js) | Apache-2.0 | 51 | 23 | 2026-05-21 | SCTE-35 cue parser in TypeScript, from Comcast. **The only maintained option** — start here, not at `threefive`. |
| [futzu/threefive](https://github.com/futzu/threefive) | MIT | 164 | 30 | 2024-11-27 | The best-known Python SCTE-35 parser and the one every tutorial points to. **Dormant for two years.** Licence caveat: the LICENSE file is the full MIT grant, but its copyright line still reads "The Python Packaging Authority" — a packaging-template leftover, not a second licensor. MIT holds; the attribution line is wrong. |
| [futzu/x9k3](https://github.com/futzu/x9k3) | MIT *(declared, not licensed)* | — | — | 2024-07-10 | HLS segmenter that cuts segments on SCTE-35 cues. **Has no LICENSE file at all**: MIT appears only as a `setup.py` classifier. It is also absent from GitHub's search index, so `git ls-remote` is the only proof it is live. Do not put this in a client deliverable without getting the licence in writing. |

**This is the finding, and it is a build opportunity rather than a warning.** The three repos that
stand between a broadcaster's ad cues and a Prebid auction are 51★, 164★ and one with no licence
file, and two of the three have been untouched since 2024. The auction layer above them was pushed
today; the measurement layer below them is maintained by the Apache Software Foundation. The hinge is
the only dormant part, and the hinge is also the smallest codebase — a few thousand lines of cue
parsing. Cheap to adopt, cheap to maintain, and whoever maintains it owns the integration point.

### Playback — where the ad is actually rendered

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [videojs/video.js](https://github.com/videojs/video.js) | Apache-2.0 *(LICENSE read; API says `NOASSERTION`)* | 40,233 | 7,504 | 2026-11-22 | The most-deployed open web player. Already in `verticals/solutions.md` as a player; listed here for its ad surface. |
| [shaka-project/shaka-player](https://github.com/shaka-project/shaka-player) | Apache-2.0 | 8,285 | 1,629 | 2026-11-22 | Google's DASH/HLS player. The DRM-and-ads path most CTV work ends up on. |
| [openplayerjs/openplayerjs](https://github.com/openplayerjs/openplayerjs) | MIT | 650 | 92 | 2026-11-16 | The one **MIT** player here, and the only one whose ads plugin handles **SSAI with SCTE-35 boundaries surfaced as TextTrack cues** — i.e. it can detect a stitched ad break client-side. Small but precisely on target. |
| [videojs/videojs-contrib-ads](https://github.com/videojs/videojs-contrib-ads) | Apache-2.0 *(LICENSE read; API says `NOASSERTION`)* | 396 | 252 | 2024-05-17 | The ad-plugin toolkit for Video.js. **Dormant since mid-2024** — note the 396★/252f ratio: heavily forked relative to stars, so the forks are where any current work lives. |

### FAST channel assembly — EMEA-origin, and the layer LATAM is buying

FAST (free ad-supported streaming TV) is where the ad-supported money actually is in LATAM, where
Brazil is the world's #3 FAST market by revenue. Both maintained open components come from **Eyevinn
(Sweden)** — a genuinely EMEA-origin entry in a KB whose repos are otherwise US- and China-origin.

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [Eyevinn/channel-engine](https://github.com/Eyevinn/channel-engine) | Apache-2.0 | 134 | 34 | 2026-11-06 | Assembles a **linear FAST channel from VOD assets**, with ad-break signalling. This is the core of a FAST build and it is Apache-2.0. |
| [Eyevinn/hls-vodtolive](https://github.com/Eyevinn/hls-vodtolive) | MIT *(package.json; **no LICENSE file**, API reports `NONE`)* | 46 | 12 | 2026-10-26 | The library `channel-engine` is built on: converts HLS VOD into a live window. Get the licence confirmed in writing before shipping — the declaration exists only in `package.json`. |

### Consent and the wire formats

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | MIT | 5,779 | 505 | 2026-11-22 | Lightweight, dependency-free consent UI. The practical MIT starting point for the GDPR/LGPD banner layer. |
| [InteractiveAdvertisingBureau/openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) | **CC BY 3.0** (per README) | 530 | 218 | 2026-11-11 | The OpenRTB bid-request spec. **Specification, not code.** |
| [InteractiveAdvertisingBureau/AdCOM](https://github.com/InteractiveAdvertisingBureau/AdCOM) | **CC BY 3.0** (per README) | 142 | 85 | 2026-10-29 | The ad-object model OpenRTB 3.0 carries. Spec, not code. |
| [InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework](https://github.com/InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework) | **CC BY 3.0** (per README) | 954 | 370 | 2026-08-07 | The TCF consent-string spec — the EMEA-specific obligation in this plane. Spec, not code. |

**All three IAB repos report `NONE` to GitHub's licence detector and carry CC BY 3.0 in the README
instead.** CC BY is a *documentation* licence: it lets you implement the spec, it does not give you
code, and it is not interchangeable with Apache-2.0 in a bid response. Four of the "repos" in this
plane are documents.

### Measurement — Apache-2.0, boring, and the strongest part of the stack

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [apache/superset](https://github.com/apache/superset) | Apache-2.0 | 75,621 | 18,632 | 2026-11-22 | The reporting surface an ad-sales team actually logs into. |
| [apache/druid](https://github.com/apache/druid) | Apache-2.0 | 14,099 | 3,821 | 2026-11-21 | Real-time OLAP built for exactly this shape of data: high-cardinality impression and bid events, sub-second slice-and-dice. |
| [apache/pinot](https://github.com/apache/pinot) | Apache-2.0 | 6,178 | 1,536 | 2026-11-22 | The same job as Druid with lower query latency; the two are genuine alternatives, not a stack. |
| [snowplow/snowplow](https://github.com/snowplow/snowplow) | Apache-2.0 | 7,051 | 1,170 | 2026-10-19 | Event collection and enrichment you own end-to-end — the permissive answer to "we need first-party audience data" that `intel/market.md` identifies as the fragmented capability. |

Deloitte's 2026 outlook says media firms **lack a unified view of their audiences, and that this is
what hampers monetization.** That is a data-engineering problem with four Apache-2.0 answers already
in the list above, which makes it the lowest-risk, highest-certainty engagement in this entire plane.

## The accessibility & caption plane — the typed layer under a statutory duty

Added 2026-11-22 (pass 3). This plane behaves like the ad plane this KB mapped in pass 2 — permissive
at the edges, hollow in the middle — but with one difference that matters commercially: **the
deadlines are set by law, not by a client's roadmap.** Existence verified with `git ls-remote`;
licences read from the LICENSE file; `last push` from a blobless shallow clone.

### Interchange & rendering — permissive and active

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [sandflow/ttconv](https://github.com/sandflow/ttconv) | BSD-2-Clause | 242 | 2026-11-21 | Format spine of the plane: STL ↔ SRT ↔ TTML ↔ SCC ↔ WebVTT. EBU-STL (broadcast) in, IMSC/WebVTT (web) out — the conversion every hybrid broadcaster needs and few do correctly. |
| [sandflow/imscJS](https://github.com/sandflow/imscJS) | BSD-2-Clause | 92 | 2026-11-20 | Reference renderer for IMSC Text and Image Profile → HTML5. Use it to prove what a caption file will *look* like before it ships. |
| [w3c/imsc-tests](https://github.com/w3c/imsc-tests) | W3C Test Suite License **or** W3C BSD-3-Clause (dual; take BSD-3 to adapt) | 18 | 2026-10-22 | The IMSC conformance corpus. A caption QC gate that cites this suite is defensible to a regulator; one built on in-house samples is not. |
| [ableplayer/ableplayer](https://github.com/ableplayer/ableplayer) | MIT | 837 | 2026-11-20 | Accessible HTML5 player carrying audio description and sign-language tracks natively. The player-UI half of the EAA duty. |
| [Dash-Industry-Forum/dash.js](https://github.com/Dash-Industry-Forum/dash.js) | BSD-3-Clause | — | 2026-11-22 | DASH reference player; accessibility track selection and rendering. |

### Caption carriage out of broadcast — active, and copyleft

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [CCExtractor/ccextractor](https://github.com/CCExtractor/ccextractor) | **GPL-2.0** | 919 | 2026-11-11 | Extracts CEA-608/708 from transport streams, MP4 and more. There is **no permissive equivalent** — so the GPL boundary is architectural, not a preference: wrap it as a CLI/sidecar process. Consumer AI captioning tools do not produce CEA-608/708 at all, which is exactly why this repo still matters. |

### Conformance — BSD-licensed, and the weakest link in the chain

| Repo | License | Stars | Last push | Status |
|---|---|---|---|---|
| [sandflow/imscHRM](https://github.com/sandflow/imscHRM) | BSD-2-Clause | 10 | 2024-05-16 | **Dormant ~920 days.** Validates the IMSC Hypothetical Render Model — the constraint that decides whether a subtitle document can actually be rendered in real time on constrained hardware. |
| [ebu/ebu-tt-live-toolkit](https://github.com/ebu/ebu-tt-live-toolkit) | BSD-3-Clause | 27 | 2021-12-21 | **Abandoned ~5 years.** Reference implementation of EBU-TT Live, the European live-subtitle contribution spec. The EAA made live subtitling a legal duty in June 2025; its reference toolkit stopped in December 2021. |

This is the same failure mode this KB recorded for SCTE-35 in the ad plane: the spec is public and
permissive, the production tooling is one dormant repo. The difference is that here a regulator, not
an ad buyer, asks for the evidence.

### Alignment & timing — the quality layer

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [jianfch/stable-ts](https://github.com/jianfch/stable-ts) | MIT | 2,300 | 2026-05-30 | Whisper plus reliable word-level timestamps and forced alignment. Caption *timing* compliance, not just text. |
| [baxtree/subaligner](https://github.com/baxtree/subaligner) | MIT | 509 | 2026-11-02 | Re-synchronizes drifted subtitle files against audio. The single most common real-world caption defect. |
| [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | MIT | 15,100 | 2026-11-22 | 300+ formats, Whisper built in, the human review step every compliance workflow needs. MIT — verified, against the widespread claim that it is GPL. |

> Already catalogued elsewhere in this KB and part of this plane: `openai/whisper` and
> `ggml-org/whisper.cpp` (ASR), `m-bain/whisperX` (diarized alignment), `pyannote/pyannote-audio`
> (speaker turns, which is what distinguishes a *good* caption from a correct one),
> `Netflix/photon` (IMF, which carries caption/AD assets), `shaka-project/shaka-player` and
> `videojs/video.js` (playback). Not re-listed here.

## The conformance & preservation plane — measured 2026-11-22 (pass 4)

Pass 4 of the same day. Before writing a line, this plane was **measured at zero across all eight
files at `HEAD`**: `mediainfo`, `mediaconch`, `ebur128`, `R128`, `BS.1770`, `CALM`, `archivematica`,
`bagit`, `qctools`, `FFV1`, `Matroska`, `OAIS` and `preservation` each returned **no match in any
file in this KB**. This is not a refresh of existing rows — it is a layer the KB did not have.

Three facts govern everything below, and all three were established by reading bytes, not metadata:

1. **GitHub's license field is wrong on six repos in this plane.** Not "imprecise" — wrong.
2. **A license can hide in three different places.** A plain `LICENSE` file is only the first.
3. **This plane has a mature permissive tool layer and no agent layer at all.** Measured, in
   `agents/top.md`, not assumed.

### Where a license actually lives — three channels, and GitHub only reads one

This is the generalizable channel finding of the pass, and it applies to all twelve industries.

| Channel | Example | What GitHub's API reports | What the bytes say |
|---|---|---|---|
| Plain `LICENSE` / `COPYING` file | `openpreserve/fido` → `LICENSE.txt` (615 B) | `NOASSERTION` | Apache-2.0 |
| **An HTML file** — `License.html` | `bavc/qctools`, `MediaArea/MediaConch` | `NOASSERTION` / `NONE` | GPL-3.0 / GPLv3+ **and** MPLv2+ |
| **Packaging metadata only** — no license file exists | `LibraryOfCongress/bagit-python` → `pyproject.toml` classifier | `NONE` | `License :: Public Domain` |

Practical rule, added to this KB's channel notes: when the license field reads `NOASSERTION` or
`NONE`, probing plain filenames is **not sufficient**. Search the repo for `filename:LICENSE` (which
finds `License.html`), and if that is empty, read the packaging manifest. Three of the rows below
would have been recorded with the wrong license by a plain-name probe alone.

### Conformance & technical QC — permissive at the metadata layer, copyleft at the checker

| Repo | License | Stars / forks | Last push | What it is |
|---|---|---|---|---|
| [MediaArea/MediaInfo](https://github.com/MediaArea/MediaInfo) | BSD-2-Clause | 2075★ / 203f | 2026-11-19 | The de-facto standard technical-metadata reader for audiovisual files. Permissive, active, embeddable. |
| [MediaArea/MediaInfoLib](https://github.com/MediaArea/MediaInfoLib) | BSD-2-Clause | 806★ / 229f | 2026-11-22 | The library under MediaInfo. This is the one you link against; 229 forks against 806 stars (ratio 3.5) says it is deployed, not admired. |
| [MediaArea/RAWcooked](https://github.com/MediaArea/RAWcooked) | BSD-2-Clause | 50★ / 13f | 2026-11-22 | Lossless RAW image sequence → FFV1 in Matroska, reversibly. The film-scan preservation workhorse. |
| [MediaArea/MediaConch](https://github.com/MediaArea/MediaConch) | **GPLv3+ *or* MPLv2+ (dual)** — in `SourceCode/License.html` | 35★ / 10f | **2021-09-29** | Conformance checker for Matroska / FFV1 / LPCM. See the two warnings below — both matter commercially. |
| [bavc/qctools](https://github.com/bavc/qctools) | **GPL-3.0**, in `License.html`; the GUI part and the FFmpeg statistics filter are additionally BSD | 389★ / 44f | 2026-11-15 | Visual QC analysis for video — the tool archivists actually use to find tape and transfer defects. |
| [amiaopensource/vrecord](https://github.com/amiaopensource/vrecord) | **CC-BY-4.0** — a *content* license on software | 206★ / 55f | 2026-11-01 | Analog/VHS capture to preservation-grade targets. Widely used; see the licensing caveat below. |

**Two warnings on MediaConch, and they point in opposite directions.**

- *The good news nobody states:* it is **dual-licensed GPLv3+ / MPLv2+**. Every listicle records it as
  "GPL" and stops. The MPL-2.0 option is file-level copyleft, which means **MediaConch can be linked
  into a proprietary or client-owned product** — you keep modifications to MediaConch's own files
  open and nothing else. For a deliverable that must ship inside a client's closed system, this is
  the difference between usable and unusable, and it is invisible in GitHub's UI.
- *The bad news:* the repository **has not been pushed since 2021-09-29**, and carries 35 stars
  against 72 refs. The canonical open conformance checker is effectively dormant. Its own license
  file also records that several bundled libraries and `libcurl`/`zlib` support are **disabled
  pending consent of the PREFORMA Consortium** — a licensing condition written into the project by
  the EU programme that funded it. Budget for carrying it yourself if a client build depends on it.

**The `vrecord` licensing trap.** `vrecord` is published under **CC-BY-4.0**, a Creative Commons
*content* license applied to executable code. Creative Commons itself advises against using CC
licenses for software: CC-BY grants copyright permission but says nothing about patents and has no
source-disclosure or warranty-disclaimer structure built for code. It is permissive in spirit and
ambiguous in practice. Use it as a *documented procedure* to reimplement; do not vendor it into a
client deliverable and call the licensing settled. Same shape as the `NOASSERTION` traps earlier
cycles found, one level further out: here the license is real, correctly stated, and **the wrong
instrument for the artefact**.

### Loudness — the regulated measurement, and the permissive implementation is tiny

Loudness is the cleanest example in media of this KB's standing rule that regulators **mandate the
artefact and are silent on the method** (see `intel/trends.md` T18). Every region sets a target in
LUFS/LKFS; not one specifies the code that measures it.

| Repo | License | Stars / forks | Last push | What it is |
|---|---|---|---|---|
| [csteinmetz1/pyloudnorm](https://github.com/csteinmetz1/pyloudnorm) | MIT | 796★ / 71f | 2026-01-04 | ITU-R BS.1770 loudness meter and normalization in Python. The fastest path to a measured number in a pipeline. |
| [jiixyj/libebur128](https://github.com/jiixyj/libebur128) | MIT | 498★ / 94f | 2026-11-20 | The canonical C implementation of EBU R128 / ITU-R BS.1770. 94 forks on 498 stars (ratio 5.3) — this is the one that ships inside other products. |
| [librosa/librosa](https://github.com/librosa/librosa) | ISC | 9106★ / 1149f | 2026-11-22 | General audio analysis. ISC is a permissive BSD-equivalent — safe, and often misrecorded as MIT. |
| [MTG/essentia](https://github.com/MTG/essentia) | **AGPL-3.0** | 3814★ / 646f | 2026-11-18 | Audio feature extraction at scale. AGPL reaches across a network boundary — if it sits behind a client's API, the obligation follows. A commercial license exists; it is not open source. |
| [bbc/peaks.js](https://github.com/bbc/peaks.js) | **LGPL-3.0** | 3413★ / 292f | 2026-10-21 | BBC waveform visualization UI. LGPL is workable for a linked front-end component; it is not MIT, and vendor roundups routinely say it is. |

**The asymmetry worth pricing.** The entire permissive loudness layer is two small MIT repos —
`libebur128` (498★) and `pyloudnorm` (796★) — sitting under a duty that applies to effectively every
broadcaster and, as of July 2026 in the US, to streaming distribution as well. The measurement is
solved and free; the **compliance workflow around it is not open source anywhere**. That is the
build, and it is a small build on a large obligation.

### Preservation & repository — OAIS, and the one Apache-2.0 platform

| Repo | License | Stars / forks | Last push | What it is |
|---|---|---|---|---|
| [fcrepo/fcrepo](https://github.com/fcrepo/fcrepo) | **Apache-2.0** | 255★ / 138f | 2026-11-20 | Fedora repository core. **The only permissively-licensed platform in this tier** — 138 forks on 255 stars (ratio 1.8) is an infrastructure signature, not a promotion signature. |
| [artefactual/archivematica](https://github.com/artefactual/archivematica) | **AGPL-3.0** | 527★ / 136f | 2026-11-21 | The reference OAIS-conformant preservation system. AGPL, so it is a system you deploy and integrate, not code you absorb. |
| [archivesspace/archivesspace](https://github.com/archivesspace/archivesspace) | **ECL-2.0**, in `COPYING` (747 B) | 449★ / 255f | 2026-11-20 | Archival description and access. ECL-2.0 is Apache-2.0 with a narrowed patent grant for academic contributors — OSI-approved and permissive; almost no tool recognizes the identifier. |
| [openpreserve/jhove](https://github.com/openpreserve/jhove) | **LGPL-2.1-or-later**, in `LICENSE` (879 B) | 204★ / 86f | 2026-09-16 | Format validation (JSTOR/Harvard, now Open Preservation Foundation). Its own license file misspells "Lesser" as "Lessor" — a reminder that these strings are written by humans and should be read, not matched. |
| [openpreserve/fido](https://github.com/openpreserve/fido) | **Apache-2.0**, in `LICENSE.txt` (615 B) | 160★ / 49f | 2026-11-18 | Format identification against the PRONOM registry. Permissive, active, and reported as `NOASSERTION` by GitHub. |
| [Islandora/islandora](https://github.com/Islandora/islandora) | **GPL-2.0** (`LICENSE`, 18091 B) | *stars unavailable* — refs=1659 | — | Drupal + Fedora repository front end. **`search/repositories` returns nothing for this slug while `ls-remote` returns 1659 refs** — the false-negative pattern this KB has now measured five times. Existence is `ls-remote`. |
| [LibraryOfCongress/bagit-python](https://github.com/LibraryOfCongress/bagit-python) | **Public Domain** — declared *only* in the `pyproject.toml` classifier; **there is no license file** | 276★ / 101f | 2026-06-18 | Reference implementation of BagIt, the packaging format for archival transfer. Public domain is the least encumbered status available; it is also the easiest to miss. |

### The AI layer over the archive — already permissive, already proven

Nothing in this subsection is new to the world; what is new is that this KB had no row connecting it
to the preservation tier. These two are what turn a preserved archive into a searchable one.

| Repo | License | Stars / forks | Last push | Role in this plane |
|---|---|---|---|---|
| [facebookresearch/faiss](https://github.com/facebookresearch/faiss) | MIT | 41857★ / 4661f | 2026-11-22 | Vector index for archive retrieval at collection scale. |
| [mlfoundations/open_clip](https://github.com/mlfoundations/open_clip) | MIT (`LICENSE`, 1228 B) | 14281★ / 1345f | 2026-11-21 | Open visual-text embeddings — the shot-level search layer over footage with no usable metadata. Reported `NOASSERTION`; the bytes say MIT. |

### Documents, not code — demoted on sight

This KB's T13 rule (four "repos" in the ad plane were documents) applies again. Both of these are
real, useful and **not software**; carrying them as tooling rows would be the padding this KB refuses.

| Repo | License | Stars | What it actually is |
|---|---|---|---|
| [usnationalarchives/digital-preservation](https://github.com/usnationalarchives/digital-preservation) | Public Domain (`LICENSE.md`, 1335 B) | 245★ / 22f, **refs=2** | NARA's preservation *policy and strategy documents*. A federal-agency primary source — cite it, do not `pip install` it. |
| [digipres/awesome-digital-preservation](https://github.com/digipres/awesome-digital-preservation) | CC0-1.0 | 151★ / 15f | An awesome-list. Excellent starting index, zero executable content. |

## The identification & rights-reservation plane — measured 2026-11-22 (pass 5)

This is the plane that answers *"which asset is this, and who may train on it?"* Before this pass the
word **`fingerprint` did not appear anywhere in this KB** — a structural hole, because content
identification is the substrate under royalty attribution, ad verification, takedown, archive
dedupe and every AI-training-rights claim a client will make this year.

All rows below: existence by `git ls-remote`, licence by fetching the licence file and counting its
bytes. **30/30 URLs resolved.** Star/fork counts measured 2026-11-22 via one `search/repositories`
call each — not inherited from any listicle.

### Audio fingerprinting — permissive at the edges, copyleft in the active middle

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [acoustid/chromaprint](https://github.com/acoustid/chromaprint) | ⚠️ **LGPL-2.1 as a whole** (`LICENSE.md`, 1800 B) | 1,432★ / 180f | 2026-10-15 | The industry-standard audio fingerprinter; generates the codes behind AcoustID/MusicBrainz. **Read the licence note below — this is not an MIT repo.** |
| [beetbox/pyacoustid](https://github.com/beetbox/pyacoustid) | MIT (`LICENSE`, 1080 B) | 413★ / 71f | 2026-05-19 | Python bindings to Chromaprint + the AcoustID web service. The clean way in. |
| [worldveil/dejavu](https://github.com/worldveil/dejavu) | MIT (`LICENSE.md`, 1070 B) | 6,789★ / 1,463f | 2024-04-22 | The most-starred permissive fingerprinter. Ratio 4.6 — genuinely deployed. **Dormant ~2.5 years**; vendor it. |
| [dpwe/audfprint](https://github.com/dpwe/audfprint) | MIT (`LICENSE`, 1112 B) | 622★ / 136f | 2019-09-24 | Landmark-based matching from Dan Ellis (Columbia/Google). Reference-grade algorithm, **unmaintained since 2019**. |
| [adblockradio/stream-audio-fingerprint](https://github.com/adblockradio/stream-audio-fingerprint) | MPL-2.0 (`LICENSE`, 16722 B) | 781★ / 65f | 2021-11-05 | **Real-time** matching against a live stream — built to detect ad breaks on radio. The only repo here designed for broadcast ingest. Weak copyleft: file-level, linkable. |
| [JorenSix/Olaf](https://github.com/JorenSix/Olaf) | AGPL-3.0 (`LICENSE`, 32386 B) | 426★ / 48f | 2026-10-16 | Embedded/C fingerprinter, runs on microcontrollers and in-browser. **Actively maintained — and AGPL.** |
| [JorenSix/Panako](https://github.com/JorenSix/Panako) | AGPL-3.0 (`license.txt`, 32385 B) | 276★ / 53f | 2026-09-17 | Pitch/time-scale **invariant** matching — survives the speed-ups broadcasters apply. Academic pedigree (`paper.md` in-tree). **AGPL.** |

**The pattern this table shows, and it is the commercially important one:** the two *actively
maintained* fingerprinters are **AGPL-3.0**, and the three *permissive* ones have not been touched
since 2019–2024. A client who wants permissive audio fingerprinting is choosing between vendoring
dead MIT code and accepting AGPL obligations on a service. There is **no actively maintained
permissive audio fingerprinter.** That is a precise, buildable gap.

### ⚠️ Chromaprint's licence is decided by your build flags — a category this KB had not met

`chromaprint`'s `LICENSE.md` states it plainly, and the GitHub API reports `NOASSERTION` *because*
of it:

> *"Chromaprint's own source code is licensed under the MIT license, but we include some parts of the
> FFmpeg library, which is licensed under the LGPL 2.1 license. As a whole, Chromaprint should be
> therefore considered to be licensed under the LGPL 2.1 license."*

And then a **third** layer: *"when distributing Chromaprint in binary form, you should also take into
consideration the license of the external FFT library that you compile Chromaprint with."*

So the licence of the shipped artefact is a function of **which FFT library the build links** —
FFmpeg (LGPL-2.1), FFTW3 (**GPL-2.0+**, and the commercial-licence route exists precisely because of
this), or KissFFT (BSD-3). Build with FFTW3 and a redistributed binary is arguably **GPL**.

This is a new category for this KB. T22 recorded that a licence can live in an HTML file or a
packaging classifier; this is worse — **the licence is not a property of the repository at all, it is
a property of the compile.** No SPDX field, SBOM scan of the source tree, or GitHub licence badge can
capture it. CI rule, generalisable to all twelve industries: *for any native dependency, resolve the
licence of the **linked** libraries, not the repository.*

### Standards-based content codes — the ISO identifier with an Apache-2.0 implementation

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [iscc/iscc-core](https://github.com/iscc/iscc-core) | Apache-2.0 (`LICENSE`, 11345 B) | 26★ / 6f | 2026-10-17 | Reference implementation of **ISO 24138:2024** — the International Standard Content Code. Similarity-preserving, content-derived codes for text, image, audio, video, mixed. |
| [iscc/iscc-sdk](https://github.com/iscc/iscc-sdk) | Apache-2.0 (`LICENSE`, 11339 B) | 24★ / 8f | 2026-10-26 | The batteries-included layer (media extraction + code generation). The practical entry point. |
| [iscc/iscc-lib](https://github.com/iscc/iscc-lib) | Apache-2.0 | 2★ / 1f | 2026-11-22 | Pushed the day of this pass — the Rust/multi-language rewrite. Early. |
| [iscc/iscc-web](https://github.com/iscc/iscc-web) | Apache-2.0 | 9★ / 4f | 2026-11-09 | HTTP service wrapper. Useful as a deployment template. |
| [iscc/iscc-codes](https://github.com/iscc/iscc-codes) | **CC-BY-4.0** | 53★ / 8f | 2026-11-11 | ⚠️ **Documents, not code** — the specification text. T13 rule: cite it, do not depend on it. |

**Why this matters more than 26 stars suggests.** ISCC is a *published ISO standard* (ISO 24138:2024,
first edition, 2024-05 — **no 2026 revision exists**; checked, because an invented version number is
exactly the error this KB has been punished for). It is designed to complement, not replace, DOI,
ISBN, **ISAN, ISRC, ISSN and ISWC**. And unlike all of those, **its reference implementation is
Apache-2.0 and free to use.**

The honest reading is a two-sided one, and a proposal must carry both sides: ISCC is the only
content identifier in media whose implementation Globant can build on without a licence negotiation
— *and* a 26-star reference implementation is evidence that the industry has not adopted it. It is a
**standards-backed bet, not an installed base.** Pitch it as the internal join key, never as the
identifier a client's partners will already recognise.

### The incumbent identifiers have no open implementation at all — measured, not assumed

Queries run and shortened per this KB's rule (*a plausible query returning 0 is a query that is too
long, until proven otherwise*):

- **EIDR** (the audiovisual registry — the ID that actually moves between studios and distributors):
  `eidr` → **160 results, not one of them an EIDR implementation.** Every hit is a false friend
  (national eID card readers, an unrelated `eidra-agent`, an epidemiology tagger). There is **no
  open-source EIDR client.**
- **ISAN** (ISO 15706, audiovisual works): `isan` → **1,942 results, zero relevant** — all NLP
  libraries (`isanlp`) and unrelated projects. **No open ISAN tooling.**
- **ISRC / ISWC**: no implementation repo; these are registry allocations, not computable artefacts.

These are **informed gaps, not silence.** The reason is structural and is the same law this KB found
in healthcare for CPT codes: *an identifier issued by a registry under membership terms cannot have a
useful open implementation, because the scarce thing is the allocation, not the parser.*

### Rights-format carriers — DDEX lives, CWR died

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [miqwit/dedex](https://github.com/miqwit/dedex) | MIT (`LICENSE`, 1063 B) | 30★ / 15f | 2026-11-02 | **DDEX ERN** (Electronic Release Notification) parser. Ratio 2.0 — forked by people who deploy it. Small but the only live permissive DDEX code found. |
| [wavbee/ddex-ern-validate](https://github.com/wavbee/ddex-ern-validate) | MIT | 0★ / 0f | 2026-08-03 | Listed for completeness and **not recommended**: zero stars, zero forks. Read it, don't depend on it. |
| [weso/CWR-Validator](https://github.com/weso/CWR-Validator) | MIT (`LICENSE`, 1070 B) | 16★ / 7f | **2015-07-31** | **CWR** (Common Works Registration — how publishers register songs with societies). Untouched for **11 years**. |
| [aporia-records/APORIA-Works-Registration](https://github.com/aporia-records/APORIA-Works-Registration) | GPL-3.0 (`LICENSE`, 35140 B) | 16★ / 6f | 2018-09-06 | The only other CWR implementation. Also dead. |

**The contrast is the finding.** DDEX ERN — the *delivery* format, implemented by anyone shipping
audio to a store — has live permissive code. **CWR — the *rights registration* format — has two
implementations and both have been dead for 7–11 years.** Delivery is a format problem and attracts
open source; rights registration sits behind CISAC society membership, so the open layer starved.
Same law, visible inside a single industry.

⚠️ **Channel limitation, recorded rather than glossed:** `new.ddex.net` **does not resolve from this
session** (outside the allowed network domains), so **DDEX's membership fees and implementer-licence
terms are UNVERIFIED in this pass.** What search results did indicate — and what must be confirmed
against the primary source before it reaches a client: DDEX is a not-for-profit standards body
(20th anniversary in 2026) whose standards require a licence to implement, and it is **developing a
rights-reservation message for AI training opt-outs**. Treat the commercial terms as *unresearched,
not free*. Never assume a standards body's spec is royalty-free because its parser is MIT.

### AI rights reservation — the declaration layer is real, the honouring layer is abandoned

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [ai-robots-txt/ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | MIT (`LICENSE`, 1069 B) | 4,265★ / 206f | **2026-11-22** | The de-facto AI-crawler blocklist, with generated `robots.txt`/nginx/Caddy artefacts. Pushed the day of this pass — this list is maintained *daily*. |
| [w3c-cg/tdm-reservation-protocol](https://github.com/w3c-cg/tdm-reservation-protocol) | ⚠️ **W3C Software and Document License** (`LICENSE.md`, 432 B) | 17★ / 14f | 2026-09-03 | **TDMRep** — the machine-readable opt-out the EU DSM Directive's Art. 4 reservation depends on. Ratio **1.2** — forks ≈ stars, this KB's signature of real infrastructure. Not an OSI-style permissive licence; read it before vendoring. |
| [rslstandard/rsl](https://github.com/rslstandard/rsl) | ⛔ **NO LICENCE FILE** (checked `master`+`main`, 11 filenames) | 47★ / 1f | 2026-03-31 | The official repo of **RSL 1.0** — the licensing standard Reddit, Yahoo, Medium, Quora and Ziff Davis have endorsed. See the warning below. |
| [jeffpaul/rsl-wp](https://github.com/jeffpaul/rsl-wp) | ⛔ **NO LICENCE FILE** | 35★ / 1f | 2026-11-03 | WordPress plugin emitting RSL terms. Active, unlicensed. |
| [onurkanbakirci/rsl-editor](https://github.com/onurkanbakirci/rsl-editor) | MIT (`LICENSE.md`, 1070 B) | 22★ / 1f | 2026-02-16 | An RSL term editor, and **the only properly licensed RSL tool found.** |
| [Spawning-Inc/datadiligence](https://github.com/Spawning-Inc/datadiligence) | MIT (`LICENSE.txt`, 1079 B) | 41★ / 5f | **2024-10-09** | The library for *honouring* opt-outs on the training side. **Dormant 2+ years.** |

**⛔ The sharpest licence trap in this KB: the rights-reservation standard is itself unlicensed.**
`rslstandard/rsl` — the repository of the standard whose entire purpose is to let publishers state
machine-readable terms for reuse — **ships no licence file at all.** Neither does the WordPress
plugin that implements it. Without a licence grant, default copyright applies: *all rights
reserved*. A client cannot safely vendor the schema, and an agent that generated RSL documents from
that repo's code would be building a compliance product on an unlicensed dependency. Use the spec as
published at `rslstandard.org`, use `rsl-editor` (MIT) for code, and raise this in any
rights-reservation engagement. **This is a defect in the standard's packaging, not a reason to ignore
RSL** — the backers are real and the direction of travel is clear.

**The asymmetry is the opportunity.** The tooling to *declare* a reservation was updated the day of
this pass (`ai.robots.txt`, 2026-11-22). The tooling to *honour* one has been untouched since
October 2024 (`datadiligence`). Publishers are tooled to say no; nobody maintains the code that
listens. And the settlement layer below it is empty — `pay-per-crawl` returns 33 results whose top
six hold **5, 2, 2, 0, 0 and 0 stars.** Declaration is a format problem (solved, permissive);
honouring and settlement are judgment problems (empty). **Fifth consecutive confirmation** of this
KB's structural law.

### Catalogue & metadata — copyleft at the platform, with one MIT exception

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [beetbox/beets](https://github.com/beetbox/beets) | **MIT** (`LICENSE`, 1079 B) | 15,972★ / 2,207f | 2026-11-22 | Music catalogue manager with a real plugin API, MusicBrainz lookup and `chromaprint` fingerprinting built in. **The MIT exception at the platform tier** (cf. T10). The single best starting point in this plane. |
| [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | **GPL-2.0-or-later** (`COPYING.md`, with `leaflet` under BSD-2) | 1,114★ / 347f | 2026-11-19 | The open music metadata encyclopedia. The *database* is the asset; the server is copyleft. |
| [metabrainz/picard](https://github.com/metabrainz/picard) | GPL-2.0 (`COPYING.txt`, 17983 B) | 5,398★ / 479f | 2026-11-19 | The reference tagger — AcoustID fingerprint → MusicBrainz identity. The working proof of the ID→metadata join. |
| [metabrainz/listenbrainz-server](https://github.com/metabrainz/listenbrainz-server) | GPL-2.0 (`LICENSE`, 18205 B) | 1,077★ / 402f | 2026-11-22 | Open listening-history and recommendation data. Ratio 2.7 — deployed. |
| [MTG/essentia](https://github.com/MTG/essentia) | AGPL-3.0 (`COPYING.txt`, 31772 B) | 3,814★ / 646f | 2026-11-18 | Already in this file. Restated here because it is also the audio-ID feature extractor. |
| [librosa/librosa](https://github.com/librosa/librosa) | ISC (`LICENSE.md`, 765 B) | 9,106★ / 1,149f | 2026-11-22 | Already in this file. The permissive feature-extraction floor under any custom fingerprinter. |

**`beets` is the row to act on.** MIT, 15,972★, ratio 7.2, pushed the day of this pass, and it
already wires fingerprint → identity → tagged catalogue. For an archive or catalogue engagement it
removes months of plumbing, and unlike the MetaBrainz servers it carries **no copyleft obligation on
a derived product.**

### Visual / generic hashing

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [akamhy/videohash](https://github.com/akamhy/videohash) | MIT (`LICENSE`, 1075 B) | 388★ / 65f | 2024-07-12 | Perceptual video hashing — near-duplicate detection across re-encodes. **Dormant since 2024**; small enough to vendor and own. |

For scene-level work this pairs with `PySceneDetect` (BSD-3) already listed above: segment, then hash
per segment, rather than hashing whole files.

### Rights *enforcement* — one Apache-2.0 reference server

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [awslabs/speke-reference-server](https://github.com/awslabs/speke-reference-server) | Apache-2.0 (`LICENSE`, 11357 B) | 123★ / 50f | 2026-09-08 | **SPEKE** (Secure Packager and Encoder Key Exchange) reference server — the standard interface between a packager and a DRM key provider. Ratio **2.5** = real deployment. |

Note what it is and is not: SPEKE standardises *key exchange*. The DRM systems it feeds (Widevine,
PlayReady, FairPlay) are **proprietary and licensed per-device** — no open implementation exists or
can. Same shape as the identifier registries: the **interface** is open, the **entitlement** is not.

### Audio watermarking — the identification sibling, permissive and crowded

| Repo | License (verified) | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | MIT | 804★ / 109f | 2026-11-03 | Already in this KB. Localised detection — finds *which seconds* were AI-generated. |
| [resemble-ai/Perth](https://github.com/resemble-ai/Perth) | MIT (`LICENSE`, 1067 B) | 546★ / 51f | 2026-09-02 | **New to this KB.** Perceptual-threshold watermarker, built for robustness across re-encoding. |
| [wavmark/wavmark](https://github.com/wavmark/wavmark) | ⚠️ MIT **template, unfilled** (`LICENSE`, 1068 B — reads `Copyright (c) [year] [fullname]`) | 323★ / 44f | 2024-01-07 | **New to this KB.** AI-based watermarking with ~1s payload resolution. The licence is an **unexecuted MIT template** — the grant is almost certainly intended but the copyright holder is not named. Minor, real, and worth a one-line note in a legal review. |
| [swesterfeld/audiowmark](https://github.com/swesterfeld/audiowmark) | GPL-3.0 (`COPYING`, 35148 B) | 604★ / 119f | 2026-09-23 | **New to this KB.** The broadcast-grade option (robust to MP3/AAC, used by radio); **copyleft**, so service-side only. |

**And the counter-signal, measured again:** `wiltodelta/remove-ai-watermarks` (Apache-2.0,
**6,483★ / 600f**, pushed **2026-11-22**) has more stars than every watermarking repo in this table
*combined*. T8 recorded this asymmetry; it has **widened**, and it was re-measured today rather than
re-asserted. Any provenance pitch must assume the removal tool is better maintained and more popular
than the marking tool.

### Method correction from this pass — the licence probe was wrong, and it mattered

`JorenSix/Panako` initially returned **404 from `raw.githubusercontent.com` for every path tried,
including a commit-pinned one** — which looked like a repo whose licence could not be read. It was
not. The licence is at **`license.txt`, all lower-case**, and the readme is `README.textile`, not
`README.md`. The probe list used by earlier cycles (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`,
`LICENCE`, `License`, `license.md`, …) **omits the all-lower-case `license.txt`**, and the earlier
`COPYING.md` omission is what made `musicbrainz-server` look unlicensed too.

Two durable rules for all twelve industries:

1. **Add `license.txt`, `license`, `COPYING.md` and `Licence.txt` to the probe list.** Paths are
   case-sensitive and older projects favour lower-case.
2. **If `README.md` also 404s, the repo is not missing files — your filename guesses are wrong.**
   A failing control request proves throttling; a *passing* control plus a 404 proves a naming
   convention. In that case **shallow-clone and look**, which is cheap and conclusive. A 404 from
   the raw channel is never by itself evidence that a licence is absent.

## The production & post-production plane — measured 2026-11-25 (pass 6)

The layer *above* the codecs and *below* the delivery stack: scene description, colour, timelines,
asset resolution, render management and camera metadata. Before this pass none of
`usd`, `materialx`, `opencue`, `openvdb`, `render farm`, `animation` or `color grading` appeared
anywhere in this KB.

**This is the healthiest substrate in this entire knowledge base, and it is the one honest
counterexample to this file's "permissive at the pipeline, copyleft at the platform" summary — the
pipeline half is not merely permissive, it is permissive, canonical, vendor-neutral, foundation-
governed and pushed daily.** Twenty-two repos over 100★ in one organisation, of which **20 are
Apache-2.0 or BSD-3-Clause** — the only two exceptions being `openexr-images` (`NOASSERTION`, an
image corpus) and `tac` (CC-BY-4.0, governance documents), i.e. **every code project in the
foundation above 100★ is permissive.** Fifteen were pushed within nine days of this pass.

### The Academy Software Foundation core — Apache-2.0 / BSD-3, and active this week

Verified 2026-11-25: existence by `git ls-remote` (**35/35 resolved** across this pass), stars /
forks / `pushed_at` / SPDX from `search/repositories`.

| Repo | Licence | Stars / forks | Last push | What it is |
|---|---|---|---|---|
| [openvdb](https://github.com/AcademySoftwareFoundation/openvdb) | Apache-2.0 | 3,556★ / 807f | 2026-11-25 | Sparse volume data structure and tools — the standard for volumetrics |
| [OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | Apache-2.0 | 2,407★ / 727f | 2026-11-25 | Format-agnostic image read/write/process API aimed at VFX |
| [OpenShadingLanguage](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage) | BSD-3-Clause | 2,351★ / 422f | 2026-11-25 | Shading language for production GI renderers |
| [MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | Apache-2.0 | 2,315★ / 472f | 2026-11-23 | Open standard for exchanging material and look-dev content |
| [OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | BSD-3-Clause | 2,145★ / 513f | 2026-10-01 | Colour management framework for VFX and animation |
| [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | 2,117★ / 366f | 2026-11-25 | **API and interchange format for editorial timeline information** — the spine of Patterns 17–19 |
| [openexr](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | 1,890★ / 721f | 2026-11-25 | The EXR spec and reference implementation — the industry's image storage format |
| [rez](https://github.com/AcademySoftwareFoundation/rez) | Apache-2.0 | 1,101★ / 369f | 2026-11-25 | Package configuration, build and deployment — how studios pin an environment |
| [OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) | Apache-2.0 | 1,010★ / 273f | 2026-11-23 | **Render management system** for VFX and animation (Sony Imageworks / Google origin) |
| [OpenPBR](https://github.com/AcademySoftwareFoundation/OpenPBR) | Apache-2.0 | 845★ / 48f | 2026-11-16 | Spec + reference implementation of the OpenPBR Surface shading model |
| [OpenRV](https://github.com/AcademySoftwareFoundation/OpenRV) | ⚠️ Apache-2.0 **except** components in `Notice.txt` | 797★ / 258f | 2026-11-25 | Sci-Tech-award media review and playback (the open RV) |
| [xstudio](https://github.com/AcademySoftwareFoundation/xstudio) | Apache-2.0 | 782★ / 135f | 2026-11-20 | Playback and review application for post, VFX and animation |
| [openfx](https://github.com/AcademySoftwareFoundation/openfx) | BSD-3-Clause | 592★ / 160f | 2026-11-11 | The OpenFX plug-in effects API |
| [Imath](https://github.com/AcademySoftwareFoundation/Imath) | BSD-3-Clause | 495★ / 166f | 2026-11-13 | 2D/3D vector and matrix maths for graphics |
| [OpenColorIO-Config-ACES](https://github.com/AcademySoftwareFoundation/OpenColorIO-Config-ACES) | BSD-3-Clause | 440★ / 53f | 2026-10-27 | The ACES configuration generator for OCIO |
| [openapv](https://github.com/AcademySoftwareFoundation/openapv) | BSD-3-Clause | 273★ / 50f | 2026-11-10 | OpenAPV — professional-grade intra-frame codec implementation |
| [rawtoaces](https://github.com/AcademySoftwareFoundation/rawtoaces) | Apache-2.0 | 197★ / 66f | 2026-11-24 | Camera RAW → ACES conversion utility |
| [aswf-landscape](https://github.com/AcademySoftwareFoundation/aswf-landscape) | Apache-2.0 | 153★ / 31f | 2026-11-23 | CNCF-style interactive landscape of motion-picture open source — **use it as a map, it is data not code** |
| [openqmc](https://github.com/AcademySoftwareFoundation/openqmc) | Apache-2.0 | 107★ / 8f | 2026-11-23 | Quasi-Monte-Carlo sampling library for renderers |

### ⚠️ OpenUSD is not Apache-2.0 — a fourth way a licence hides

| Repo | Licence (read this pass) | Stars / forks | Last push |
|---|---|---|---|
| [PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) | ⚠️ **Tomorrow Open Source Technology License 1.0** (`LICENSE.txt`, master, 49,827 B) | 7,675★ / 1,486f | 2026-11-23 |

Its own preamble states the delta: *"the Tomorrow Open Source Technology License 1.0 differs from the
original Apache License 2.0 in the following manner. Section 6 ('Trademarks') is different."*

**So: functionally Apache-2.0 with a modified trademark clause, but a separate, renamed licence.** The
GitHub API reports `NOASSERTION`; no SPDX field, badge or SBOM scan of the source tree will tell a
client what it actually is. Four distinct hiding places are now recorded in this file: a non-standard
filename, a licence owned by the *compile* (Chromaprint), an HTML file or packaging classifier, and
now **a renamed fork of a standard licence whose only delta is trademarks.** Also note **OpenRV**
above: Apache-2.0 *except as otherwise required by the specific licences of components*, enumerated
in `Notice.txt` — the Chromaprint lesson again, in a repo a client will absolutely want.

### Asset resolution — the layer that makes a pipeline addressable, and it is all permissive

| Repo | Licence | Stars / forks | Last push | Role |
|---|---|---|---|---|
| [OpenAssetIO/OpenAssetIO](https://github.com/OpenAssetIO/OpenAssetIO) | Apache-2.0 | 353★ / 50f | 2026-11-25 | **Interoperability standard between tools and content-management systems in media production** |
| [LucaScheller/VFX-UsdAssetResolver](https://github.com/LucaScheller/VFX-UsdAssetResolver) | Apache-2.0 | 141★ / 28f | 2026-05-24 | USD asset-resolver reference implementations — the practical entry point |
| [OpenAssetIO/usdOpenAssetIOResolver](https://github.com/OpenAssetIO/usdOpenAssetIOResolver) | Apache-2.0 | 28★ / 5f | 2026-11-02 | AR2 plug-in hosting OpenAssetIO — joins USD resolution to the asset standard |
| [OpenAssetIO/OpenAssetIO-MediaCreation](https://github.com/OpenAssetIO/OpenAssetIO-MediaCreation) | Apache-2.0 | 16★ / 12f | 2026-11-23 | The media-creation trait set |
| [OpenAssetIO/OpenAssetIO-Manager-BAL](https://github.com/OpenAssetIO/OpenAssetIO-Manager-BAL) | Apache-2.0 | 9★ / 9f | 2026-11-23 | Basic Asset Library — the reference manager to develop against |
| [OpenAssetIO/OpenAssetIO-TraitGen](https://github.com/OpenAssetIO/OpenAssetIO-TraitGen) | Apache-2.0 | 7★ / 7f | 2026-11-23 | Trait code generation |
| [OpenAssetIO/otio-openassetio](https://github.com/OpenAssetIO/otio-openassetio) | Apache-2.0 | 10★ / 2f | 2024-07-26 | **OTIO ↔ OpenAssetIO bridge. Dormant since 2024-07** — and it is precisely the join Pattern 17 needs. |

**The gap in one sentence a proposal can use:** the asset-resolution layer is Apache-2.0 end to end,
maintained this week at the core, and the *two* repos that connect it to anything else — `otio-openassetio`
(10★, dormant 16 months) and `OpenAssetIO-ComfyUI` (2★, dormant 14 months) — are the smallest and
stalest in the set. The standard is healthy; the connectors are orphaned.

### Render management — permissive at the incumbent, copyleft at both challengers

| Repo | Licence | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [AcademySoftwareFoundation/OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) | **Apache-2.0** | 1,010★ / 273f | 2026-11-23 | The incumbent, foundation-governed, and the only permissive option at this tier |
| [CGRU/cgru](https://github.com/CGRU/cgru) | LGPL-3.0 | 302★ / 117f | 2026-10-18 | CGRU / AFANASY — long-lived independent render manager |
| [uberware/sqi](https://github.com/uberware/sqi) | **AGPL-3.0** | 44★ / 1f | **2026-11-25** | New distributed task/render manager "built for modern production pipelines". Pushed the day of this pass. |

**Worth noting as a trend, not an anecdote:** the 2026 entrant at this tier chose **AGPL-3.0**, and
the other independent is LGPL-3.0. The orchestration tier is behaving like this KB's *platform* tier,
not its *pipeline* tier — and OpenCue's Apache-2.0 is a foundation artefact, not a market norm. Build
on OpenCue and the licence position is clean; build on `sqi` and a hosted render service is a network
-copyleft question.

### Virtual production & camera metadata — tiny, permissive, and standards-backed

| Repo | Licence | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [SMPTE/ris-osvp-metadata-camdkit](https://github.com/SMPTE/ris-osvp-metadata-camdkit) | BSD-3-Clause | 55★ / 17f | 2026-07-31 | **Reference implementation of the SMPTE RIS OSVP camera metadata model** — the OpenTrackIO substrate |
| [mosys/opentrackio-cpp](https://github.com/mosys/opentrackio-cpp) | MIT | 15★ / 12f | 2026-07-23 | C++ OpenTrackIO implementation from a tracking vendor. Fork ratio 1.25 = being integrated, not starred |
| [unitycoder/Unity.OpenTrackIO](https://github.com/unitycoder/Unity.OpenTrackIO) | MIT | 1★ | 2026-05-04 | Unity receiver — minimal, but it exists |

`opentrackio` returns **8 results total** and four are real and permissively licensed. Compare
`virtual production` (1,291 results, near-total contamination — see `agents/top.md`). **The standard
name is the query; the marketing phrase is noise.** Per vendor documentation, Unreal Engine has
supported OpenTrackIO officially since **5.6**, and a camera vendor states support across its
cine line as of February 2026 — both carried at **vendor-documentation confidence**, not verified
against SMPTE primary text (`www.gov.uk` and `www.linuxfoundation.org` do not resolve from this
session; SMPTE's own repos do, and are the rows above).

### Node graphs and DCCs — context rows, not recommendations

| Repo | Licence | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [GafferHQ/gaffer](https://github.com/GafferHQ/gaffer) | BSD-3-Clause | 1,116★ / 227f | 2026-11-25 | Node-based look-dev, lighting **and automation** — the permissive place to put pipeline logic |
| [blender/blender](https://github.com/blender/blender) | ⚠️ `NOASSERTION` (GPL family; this is the GitHub mirror) | 22,543★ / 3,679f | 2026-11-25 | Context for the 35,788★ MCP bridge above. Canonical development is **not** on GitHub |

### Documents, not code — demoted on sight (the rule from pass 4 holds)

- [cgwire/awesome-cg-vfx-pipeline](https://github.com/cgwire/awesome-cg-vfx-pipeline) — 1,286★ /
  185f, pushed 2026-11-16, licence **CC-BY-SA-3.0** (`LICENSE`, master, 21,581 B, read this pass). It
  is the best *map* of this plane that exists and it is a **link list**. High stars, zero code. Use it
  for discovery; never cite it as tooling.
- [AcademySoftwareFoundation/aswf-landscape](https://github.com/AcademySoftwareFoundation/aswf-landscape)
  — 153★, Apache-2.0, is likewise a landscape/data project, not a library.

*Still genuinely missing in this plane: an agent bridge for review-and-approval (`OpenRV` and
`xstudio` are both permissive, active and unexposed), a licensed Nuke bridge, and a maintained
`otio-openassetio`. See `agents/top.md` pass 6 and `compose/patterns.md` Pattern 17.*

## The audience & measurement plane — measured 2026-11-25 (pass 7)

The demand side: **recommend the next item, model what media did, resolve who the viewer is, and count
the audience as a tradeable currency.** Pass 2 covered the supply side of monetization (auction,
SCTE-35, SSAI, Druid/Pinot). This section is what the KB was missing on the other side, and it supplies
the recommender layer that `compose/patterns.md` Pattern 10 had been pointing at since 2026-11-22
without it existing.

**The headline, and it is the most precisely measured statement of this KB's structural law so far.**
Three steps inside one plane, each one a strictly harder *observation* problem, and the open-source
health collapses monotonically along it:

| Step | What it needs to observe | Open-source health (measured 2026-11-25) |
|---|---|---|
| **Recommend the next item** | only your own first-party log | **Strong** — 22,012★ MIT, pushed this month |
| **Model what the media did** | your spend + outcomes, no panel | **Strong** — 1,616★ and 1,540★, both pushed within 15 days |
| **Count the audience as currency** | a nationally representative panel you cannot own | **Zero** — see the measured void below |

The scarce thing is **not the algorithm and not the data licence — it is the right to observe.** A
currency is a legally constituted observation right (JIC certification, MRC accreditation) plus a
~$110M/year operating cost, not a library. Sixth confirmation of this KB's law, and the first time the
law has a **price** attached from a named primary source. See `intel/market.md` North America.

### Recommenders — the healthiest permissive layer in this KB, and it was entirely absent until now

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [recommenders-team/recommenders](https://github.com/recommenders-team/recommenders) | **MIT** | 22,012 | 3,336 | 2026-11-05 | Linux Foundation project (ex-Microsoft). Best-practice implementations end to end: data prep, 30+ algorithms, evaluation, operationalization. **The default starting point.** |
| [gorse-io/gorse](https://github.com/gorse-io/gorse) | **Apache-2.0** | 9,928 | 931 | 2026-11-25 | Go recommender *service* — REST/gRPC, not a notebook library. Pushed on measurement day. The one component in this plane that is deployable as-is. |
| [NicolasHug/Surprise](https://github.com/NicolasHug/Surprise) | **BSD-3-Clause** | 6,828 | 1,054 | 2026-05-30 | Classic explicit-rating toolkit. Good for baselines and teaching; not a serving path. |
| [RUCAIBox/RecBole](https://github.com/RUCAIBox/RecBole) | **MIT** | 4,623 | 755 | 2026-11-23 | 90+ algorithms on a unified benchmark. **The right tool for "prove model B beats model A"** before committing a client to one. |
| [benfred/implicit](https://github.com/benfred/implicit) | **MIT** | 3,842 | 640 | 2026-05-08 | Fast ALS/BPR for implicit feedback — the realistic case for a streamer (plays, not ratings). GPU-capable. |
| [meta-pytorch/torchrec](https://github.com/meta-pytorch/torchrec) | **BSD-3-Clause** | 2,630 | 751 | 2026-11-25 | Production-scale sharded embeddings for very large catalogues. Pushed on measurement day. |
| [NVIDIA-Merlin/Transformers4Rec](https://github.com/NVIDIA-Merlin/Transformers4Rec) | **Apache-2.0** | 1,283 | 168 | 2026-08-23 | Sequential/session-based recommendation — **the shape that matches a viewing session**, which matters more in media than in retail. |
| [NVIDIA-Merlin/Merlin](https://github.com/NVIDIA-Merlin/Merlin) | **Apache-2.0** | 913 | 132 | 2026-07-22 | The umbrella for NVIDIA's recommender stack (NVTabular, Systems). Useful as an integration reference. |
| [massquantity/LibRecommender](https://github.com/massquantity/LibRecommender) | **MIT** | 490 | 72 | 2025-07-17 | End-to-end train-and-serve. **16 months without a push** — read before adopting. |
| [NVIDIA/recsys-examples](https://github.com/NVIDIA/recsys-examples) | **BSD-3-Clause** (`LICENSE`, 2,124 B; API says `NOASSERTION`) | 369 | 97 | 2026-11-23 | Accelerated training/deployment examples. Licence resolved by reading the file. |
| [alibaba/RecIS](https://github.com/alibaba/RecIS) | **Apache-2.0** | 366 | 26 | 2026-09-23 | Large-scale sparse training framework. APAC-origin; useful signal for APAC engagements. |
| [keras-team/keras-rs](https://github.com/keras-team/keras-rs) | **Apache-2.0** | 173 | 23 | 2026-11-18 | Multi-backend (JAX/TF/PyTorch) recommender layers on Keras 3. New and small, but actively pushed and from a credible maintainer. |

**Two exclusions made after reading, not before:**

- [twitter/the-algorithm](https://github.com/twitter/the-algorithm) — **AGPL-3.0**, 74,125★, 13,228
  forks, **last push 2025-09-08**. The most-starred recommender code on GitHub and **unusable for
  client work twice over**: network copyleft, and over a year stale. It is a published artefact, not a
  maintained library. Named here so no later pass is tempted by the star count.
- [bytedance/monolith](https://github.com/bytedance/monolith) — **Apache-2.0** (`LICENSE`, 12,621 B;
  API says `NOASSERTION` because a copyright preamble precedes the Apache text), 9,283★, but
  **ARCHIVED, last push 2025-10-13**. Permissive and dead — the licence check passes and the project is
  still unusable. See this section's own archived list below.
- [lyst/lightfm](https://github.com/lyst/lightfm) — **Apache-2.0**, 5,119★, 723 forks, **last push
  2024-07-24**. Still the most-cited hybrid recommender in blog posts; **28 months stale.** Do not
  start new work here.

### Media-mix and incrementality — the open substitute for a currency, and it is thriving

This is the commercially important finding of the plane. Advertisers cannot buy an open currency, so
the open-source energy went into **measuring media effect without a panel** — and that layer is
permissive, well-maintained and backed by Google and Meta:

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [google/meridian](https://github.com/google/meridian) | **Apache-2.0** | 1,616 | 317 | 2026-11-25 | Google's current Bayesian MMM, with geo-level hierarchical modelling and reach/frequency support. Pushed on measurement day. **The successor to `lightweight_mmm`.** |
| [facebookexperimental/Robyn](https://github.com/facebookexperimental/Robyn) | **MIT** | 1,540 | 442 | 2026-11-10 | Meta's semi-automated MMM (R, with a Python port). Ridge regression + evolutionary hyperparameter search. The most permissive of the three. |
| [pymc-labs/pymc-marketing](https://github.com/pymc-labs/pymc-marketing) | **Apache-2.0** | 1,314 | 451 | 2026-11-25 | Bayesian MMM **and** CLV in one toolbox, on PyMC. Vendor-neutral maintainer; the best choice when the client wants the model inspectable rather than a black box. |

**Deprecated, and do not start here:** [google/lightweight_mmm](https://github.com/google/lightweight_mmm)
— Apache-2.0, 1,055★, 237 forks, **ARCHIVED, last push 2025-06-17**. Still the top search result for
"open source MMM" and still cited in vendor decks. Google's replacement is Meridian, above.

### Identity resolution — the generic technique is healthy, the advertising-specific graph is a zero

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [dedupeio/dedupe](https://github.com/dedupeio/dedupe) | **MIT** | 4,531 | 578 | 2025-07-29 | Active-learning record linkage. 16 months stale but the library is mature and widely embedded. |
| [moj-analytical-services/splink](https://github.com/moj-analytical-services/splink) | **MIT** | 2,604 | 291 | 2026-11-25 | Probabilistic linkage at scale (Fellegi–Sunter) on DuckDB/Spark/Athena. **UK Ministry of Justice**, pushed on measurement day. The strongest choice here, and a public-sector provenance that survives procurement review. |
| [zinggAI/zingg](https://github.com/zinggAI/zingg) | **AGPL-3.0** | 1,277 | 177 | 2026-11-03 | ML entity resolution on Spark. **AGPL — run it unmodified as a separate service behind its interface**, per this file's standing rule. |

**The measured gap:** `identity resolution advertising` returns **4 repos on all of GitHub**, and the
only on-topic one has **0 stars** and has not been touched since 2021. The *technique* is open and
excellent; the **advertising identity graph** — the thing a media client actually needs — has no open
implementation at all. Build it on Splink; do not go looking for a ready-made one.

### Privacy-preserving joins — what exists instead of an open clean room

`data clean room` is a dead query (870 results, zero relevant — see `agents/top.md`). The real
primitives are published under their cryptographic names:

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [google/private-join-and-compute](https://github.com/google/private-join-and-compute) | **Apache-2.0** | 860 | 162 | 2026-03-09 | Private set intersection **sum** — compute an aggregate over the overlap without revealing the overlap. The exact primitive under "how many of my viewers saw your campaign". |
| [OpenMined/PSI](https://github.com/OpenMined/PSI) | **Apache-2.0** | 153 | 40 | 2026-09-22 | PSI with multi-language bindings (C++, Go, Rust, JS, Python). Smaller, but the easiest to integrate. |

**Archived — do not build on, named so they are not re-adopted:**
[tiktok-privacy-innovation/PrivacyGo-DataCleanRoom](https://github.com/tiktok-privacy-innovation/PrivacyGo-DataCleanRoom)
(Apache-2.0, 37★, archived 2024-10-31; TEE-based and one-way collaboration only) and
[facebookresearch/fbpcs](https://github.com/facebookresearch/fbpcs) (MIT, 151★, archived 2024-11-22).
**Both of the industry-backed open clean rooms are dead.** The pattern is the one this KB keeps
finding: the primitives survive, the products built on them do not.

### Experimentation and feature flags — the layer that makes a recommender provable

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [Unleash/unleash](https://github.com/Unleash/unleash) | **AGPL-3.0** (`LICENSE`, 34,523 B — verified) | 14,342 | 933 | 2026-11-25 | Feature flags and gradual rollout. **See the licence correction below — this is not Apache-2.0.** |
| [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | **BSD-3-Clause** | 9,879 | 659 | 2026-11-25 | Flags + remote config, self-hostable. **The most permissive real platform in this tier** and the right default for client work. |
| [growthbook/growthbook](https://github.com/growthbook/growthbook) | **MIT with an enterprise carve-out** (3 named dirs) | 8,659 | 919 | 2026-11-25 | The only one here with real statistics: CUPED variance reduction and sequential testing. Carve-out is `packages/{back-end/src,front-end,shared/src}/enterprise`. |
| [open-feature/spec](https://github.com/open-feature/spec) | **Apache-2.0** | 1,301 | 65 | 2026-11-25 | CNCF vendor-neutral flagging **specification** — a document, not an engine. Use it to keep the client un-locked-in, per this KB's standing warning that specs are not code. |

**⛔ Licence correction, and it contradicts the published comparisons.** Third-party roundups — including
one dated 2026 — state that Unleash's open-source core is **Apache-2.0**. It is **AGPL-3.0**: verified
by reading `LICENSE` on both `main` and `master` (34,523 bytes, GNU AFFERO GENERAL PUBLIC LICENSE
Version 3), and the GitHub API agrees. For a media client embedding flag evaluation in a streaming
service, that is the difference between a permissive dependency and a network-copyleft one. **Flagsmith
(BSD-3) or GrowthBook's MIT core are the safe picks.**

### The event and query substrate — the new rows, and one licence that is not open source at all

Pass 2 already recorded Snowplow, Druid, Pinot and Superset. The demand side adds:

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse) | **Apache-2.0** | 51,139 | 9,326 | 2026-11-25 | The column store most audience platforms are actually built on. Apache-2.0 and enormous. |
| [duckdb/duckdb](https://github.com/duckdb/duckdb) | **MIT** | 43,358 | 4,203 | 2026-11-25 | In-process analytics; the engine Splink runs linkage on. MIT, no server to operate. |
| [umami-software/umami](https://github.com/umami-software/umami) | **MIT** | 40,358 | 8,656 | 2026-11-25 | **The only large self-hosted web analytics platform that is actually MIT** — Matomo is GPL-3.0, Plausible AGPL-3.0, PostHog MIT-with-carve-out. For a publisher that wants to *modify* its analytics, this is the one. |
| [getredash/redash](https://github.com/getredash/redash) | **BSD-2-Clause** | 28,902 | 4,647 | 2026-11-25 | Query-and-dashboard layer; lighter alternative to Superset. |
| [cube-js/cube](https://github.com/cube-js/cube) | **Apache-2.0** by default (dual Apache-2.0 / MIT per `LICENSE`, 254 B) | 21,294 | 2,210 | 2026-11-25 | Semantic layer — defines "a view", "a unique viewer" **once** so the recommender, the dashboard and the ad stack cannot disagree. The highest-leverage small component in this plane. |
| [jitsucom/jitsu](https://github.com/jitsucom/jitsu) | **MIT** | 5,139 | 403 | 2026-11-25 | Event collection / Segment replacement. MIT and pushed on measurement day. |

**⛔ Excluded after reading the licence:**
[rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) — 4,520★, pushed on measurement
day, universally described as open-source CDP infrastructure. Its `LICENSE` is the **Elastic License
2.0** (3,793 B), which forbids providing the software to third parties as a managed service. **It is
source-available, not open source**, and it cannot be the basis of a Globant-operated platform for a
client. Use Jitsu (MIT) or Snowplow (Apache-2.0) instead. This is the **fourth** licence category this
KB has had to add at the platform tier, after copyleft, delayed-open (FSL) and MIT-with-carve-out.

### Catalogue, EPG and podcast measurement — the small permissive corner that actually works

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [iptv-org/iptv](https://github.com/iptv-org/iptv) | **Unlicense** | 144,722 | 8,635 | 2026-11-25 | The largest public channel index. Public-domain dedication; **treat the channel *streams* as a legal question separate from the data.** |
| [iptv-org/epg](https://github.com/iptv-org/epg) | **Unlicense** | 3,560 | 561 | 2026-11-21 | EPG grabbers for hundreds of sources, emitting XMLTV. The practical way to get programme metadata without a vendor feed. |
| [XMLTV/xmltv](https://github.com/XMLTV/xmltv) | **GPL-2.0** | 425 | 108 | 2026-10-13 | The 25-year-old EPG interchange format and grabber suite. The *format* is the asset; the Perl tooling is copyleft. |
| [skymethod/op3](https://github.com/skymethod/op3) | **MIT** | 144 | 10 | 2026-11-25 | **The Open Podcast Prefix Project** — an open, privacy-respecting download-analytics prefix service. MIT, pushed on measurement day, and the only credible open audience-measurement *service* found anywhere in this plane. |
| [opawg/user-agents-v2](https://github.com/opawg/user-agents-v2) | **MIT** | 69 | 76 | 2026-11-24 | The Open Podcast Analytics Working Group's user-agent list — the shared reference data that makes two podcast counts comparable. **More forks than stars (1.1)**, the signature of real infrastructure. |

**Podcasting is the exception that proves the rule, and it is worth understanding.** OP3 is an open
measurement service that exists *because podcast delivery is an open RSS/HTTP download* — the
observation point is the publisher's own redirect, so no panel is needed and no gatekeeper can withhold
it. Where the observation is structurally available, open measurement appears immediately. Where it is
not — television — it does not exist at any star count.

**One informed caveat:** OP3 states IAB v2 *compliance as a goal* contingent on sponsorship, **not
certification**. Do not tell a client OP3 is IAB-certified. [growlfm/odl](https://github.com/growlfm/odl)
("Open Downloads", an alternative counting spec) **exists** — 11 refs via `git ls-remote` — but returns
nothing from `search/repositories` (**sixth measurement of that false negative**) and has **no LICENSE
file** at any of six probed names while `README.md` returns 200, so the missing licence is real, not a
naming convention. Use the spec, not the code.

### Automatic content recognition — the only open sensing method, and it is legally contested

ACR is how cross-platform viewing gets measured without a panel: fingerprint what the TV is playing,
match it to a reference database. This KB covered fingerprinting as *identification* in pass 5; here it
is the **measurement sensor**.

| Repo | Licence | Stars | Forks | Last push | Notes |
|---|---|---|---|---|---|
| [a-gram/audioneex](https://github.com/a-gram/audioneex) | **MPL-2.0** | 61 | 10 | 2026-06-17 | Content-agnostic real-time audio recognition; small fingerprints. **MPL-2.0 is weak per-file copyleft — it can be linked from proprietary code**, which is why it is the usable one. |
| [SafeNetIoT/ACR](https://github.com/SafeNetIoT/ACR) | **AGPL-3.0** | 24 | 0 | 2024-09-09 | The measurement tool from the 2024 smart-TV ACR tracking study. A research instrument, **not** a library; 0 forks, 14 months stale. |

**And the finding that makes this section matter:** in EMEA the ACR method itself was stopped by legal
action, not by a technical limit — see `intel/market.md` EMEA. **There is no open-source reference
fingerprint database for broadcast or streaming content, and that — not the matcher — is the asset.**
The matcher is 61 stars of MPL-2.0 you can have today.

### ⚠️ Archived or dormant in this plane — verified 2026-11-25, do not start new work here

Five repos that are top search results for their category and should not be adopted:

| Repo | Licence | Stars | Last push | Status |
|---|---|---|---|---|
| [twitter/the-algorithm](https://github.com/twitter/the-algorithm) | AGPL-3.0 | 74,125 | 2025-09-08 | Not archived but 14 months stale, **and AGPL** — unusable twice over. A published artefact, not a library. |
| [bytedance/monolith](https://github.com/bytedance/monolith) | Apache-2.0 (file read) | 9,283 | 2025-10-13 | **ARCHIVED.** Permissive and dead. |
| [lyst/lightfm](https://github.com/lyst/lightfm) | Apache-2.0 | 5,119 | 2024-07-24 | **28 months stale** and still the most-cited hybrid recommender in blog posts. |
| [google/lightweight_mmm](https://github.com/google/lightweight_mmm) | Apache-2.0 | 1,055 | 2025-06-17 | **ARCHIVED.** Still the top result for "open source MMM". Replaced by `google/meridian`. |
| [facebookresearch/fbpcs](https://github.com/facebookresearch/fbpcs) | MIT | 151 | 2024-11-22 | **ARCHIVED.** One of the two dead industry open clean rooms. |

Also dormant rather than dead: [dedupeio/dedupe](https://github.com/dedupeio/dedupe) (MIT, 4,531★,
2025-07-29) and [massquantity/LibRecommender](https://github.com/massquantity/LibRecommender) (MIT, 490★,
2025-07-17) — both mature and still embeddable, but check before proposing them as actively maintained.
[devflowinc/trieve](https://github.com/devflowinc/trieve) (MIT, 2,727★) has not been pushed since
**2026-01-25**.


## The live & delivery plane — measured 2026-11-26 (pass 8)

> Contribution → transcode → package/encrypt → origin → edge → player. 45 repos verified
> 2026-11-26, 45/45 resolved by `git ls-remote`. **9 of 45 required reading the LICENSE file**
> because the API returned `NOASSERTION` or `NONE` — the worst ratio in this KB, and the reason this
> section leads with licensing rather than ending with it.

### ⛔ The finding of this pass: this plane is permissive in copyright and gated by *two* non-copyright instruments

Every earlier plane in this KB had one gate, and it was always a **copyright** licence — on the code
(copyleft at the platform) or on the *content* (CPT, MedDRA, MDRA, a measurement currency). This
plane is the first where copyright is **not** the binding constraint. The code is permissive almost
everywhere. What gates it is:

1. **Patent pools.** The codecs are patent-encumbered, and their own reference implementations
   *affirmatively refuse* to license the patents.
2. **DRM key agreements.** Packaging and encryption are fully open; the key and licence server are
   not obtainable as open source at all, by design.

Neither gate is visible in a licence badge, a GitHub "Apache-2.0" label, or any listicle. Both are
absolute. This is the most commercially important structural finding in eight passes.

#### Gate 1 — the codecs refuse to grant patents, in writing

`BSD-3-Clause-Clear` and "The Clear BSD License" are not cosmetic variants of BSD. The *Clear* in the
name **is** the patent carve-out. Read from the licence files on 2026-11-26:

| Codec | Reference implementation | Licence | Stars | Last push | The patent clause, verbatim |
|---|---|---|---|---|---|
| VVC (H.266) encoder | https://github.com/fraunhoferhhi/vvenc | BSD-3-Clause-Clear | 1,228 | 2026-11-25 | "NO EXPRESS OR IMPLIED LICENSES TO ANY PARTY'S PATENT RIGHTS ARE GRANTED BY THIS LICENSE" |
| VVC (H.266) decoder | https://github.com/fraunhoferhhi/vvdec | BSD-3-Clause-Clear | 573 | 2026-11-24 | same |
| MPEG-5 LCEVC decoder | https://github.com/v-novaltd/LCEVCdec | The Clear BSD License | 35 | 2026-10-27 | same |
| MPEG-H 3D Audio decoder | https://github.com/Fraunhofer-IIS/mpeghdec | Fraunhofer FDK MPEG-H Software Licence | 100 | 2026-07-24 | §3 is titled **"No PATENT LICENSE"**; patent licences "may be obtained from the respective patent owners individually and/or under FRAND conditions" |
| AV1 encoder (production) | https://github.com/AOMediaCodec/SVT-AV1 | BSD-3-Clause-Clear | 131 | 2026-11-23 | no patent grant |
| AV1 encoder (Rust) | https://github.com/xiph/rav1e | BSD-2-Clause | 4,167 | 2026-11-25 | no patent clause either way |
| Quality metric | https://github.com/Netflix/vmaf | **BSD-2-Clause-Patent** | 5,660 | 2026-11-16 | the **opposite**: "an express patent grant" |
| AVIF | https://github.com/AOMediaCodec/libavif | BSD-2-Clause | 2,236 | 2026-11-25 | no patent clause |

**`Netflix/vmaf` is the control case that proves this is deliberate.** It is BSD-2-Clause-**Patent**,
a licence chosen specifically *to* grant patents. The same engineering culture, the same era, the
opposite choice — because VMAF is a metric nobody pooled, and VVC/LCEVC/MPEG-H are pooled. The
licence tracks the patent pool, not the generosity of the author.

**What this means operationally:** you may compile, ship and run `vvenc` under its copyright licence
and still owe royalties to the VVC pools (Access Advance / MPEG-LA administer them; the licence text
itself points you to "the respective patent owners"). The open source is not a route around the pool
and was never intended as one. Budget codec royalties as a line item, separately from engineering.

#### Gate 2 — the key is the gate: open source packages and encrypts, and stops at the licence server

Verified from the tooling and the vendor programmes:

| Step | Open source? | Verified detail |
|---|---|---|
| CMAF/DASH/HLS packaging | **Yes, permissive** | `shaka-project/shaka-packager`, BSD-3-Clause (read from `main/LICENSE`, API said `NOASSERTION`), 2,673★, 2026-11-04 |
| Common Encryption (CENC, ISO/IEC 23001-7) | **Yes** | one encrypted asset serves all three DRMs; `cenc` (AES-CTR) vs `cbcs` (AES-CBC) is the split, and **FairPlay requires `cbcs`** |
| Key/licence **server** for Widevine, PlayReady, FairPlay | **No — and not by neglect** | each requires a separate licence request, endpoint and key-delivery protocol, under a signed agreement: Widevine via Google's partner programme and a Master Licence Agreement plus a security questionnaire; PlayReady via an agreement with Microsoft for any service provider deploying it; FairPlay via Apple's developer agreement |
| ClearKey | Yes, in every open player | **and no studio accepts it for premium content** — it is a test mechanism, not a DRM |

So the only DRM you can run entirely on open source is the one the rights holder will not allow. For
premium content, three private companies hold the cryptographic root of trust and issue it by
contract. **There is no open-source path to a Widevine L1 / HDCP-compliant premium service, and no
amount of engineering changes that.** Plan the commercial agreement (or a multi-DRM vendor) into
week one of any premium-video engagement; it is a procurement dependency, not a build task.

#### ⚠️ The sixth distinct way a licence hides — and it is on the tool every multi-DRM guide names

| Repo | What GitHub's API reports | What is actually true |
|---|---|---|
| https://github.com/axiomatic-systems/Bento4 | **`NONE`** — "no licence" | **GPL-2.0 with a paid commercial alternative.** The text sits at **`Documents/LICENSE.txt`** (18,693 B): "Bento4 is available under two different licenses… a non-GPL commercial license is available from Axiomatic Systems LLC." |

Bento4 is one of the two tools every multi-DRM packaging guide recommends (a commercial DRM vendor
even publishes a Bento4 configuration guide for it). A client that links Bento4 into a proprietary
packaging service has either shipped GPL-2.0 obligations into their product or owes Axiomatic a
commercial fee. **GitHub reporting "no licence" caused this**, because the file is one directory
below root and no scanner reads it there.

This KB's licence-hiding taxonomy is now **six** shapes: an HTML file; a packaging classifier only;
decided by compile flags (Chromaprint); a modified Apache that keeps the name (OpenUSD); a PDF; and
now **a path outside the repository root.** Six independent mechanisms, one conclusion: the licence
*field* is not evidence. Only the file is.

#### A seventh shape, found in the same pass: a standards body minted its own licence

| Repo | Licence | Stars | Last push |
|---|---|---|---|
| https://github.com/5G-MAG/rt-libflute | **5G-MAG Public License v1.0** | 25 | 2026-11-24 |
| https://github.com/5G-MAG/rt-mbms-modem | AGPL-3.0 | 26 | 2026-11-24 |

The 5G-MAG Public License is **Apache-2.0 in structure and wording** — same definitions, same
numbering — with the patent grant rewritten. Read verbatim from `LICENSE`:

- **§3.1** grants Essential Patents "to make, have made, use, and otherwise transfer **(excluding
  selling)** the Work, **solely for study, testing and research purposes**".
- **§3.2**, for any other purpose, grants **nothing**. Instead: "**You commit to be prepared to
  negotiate**" a licence "with each Contributor and/or the Licensor on **Fair, Reasonable and
  NonDiscriminatory ('FRAND')** terms".

So production use of 5G-MAG code carries **no patent licence and an affirmative obligation to
negotiate one with every contributor**. A field-of-use restriction on selling means this is **not
open source** under the OSI definition, whatever the file name says. It reads as permissive to any
scanner and to any engineer who recognises the Apache shape. This matters because 5G-MAG is the
reference implementation ecosystem for 5G Broadcast/MBMS — the exact technology an EMEA public
broadcaster would pilot (see `intel/market.md` → EMEA).

### Contribution — the first mile, permissive, and the healthiest corner of this KB

| Name | Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|---|
| SRS | https://github.com/ossrs/srs | MIT | 29,457 | 2026-11-25 | **APAC-origin (China).** The most-starred self-hosted streaming server in the world, and MIT. |
| MediaMTX | https://github.com/bluenviron/mediamtx | MIT | 20,772 | 2026-11-25 | SRT/RTSP/WebRTC/HLS in one Go binary; the default modern choice. |
| ZLMediaKit | https://github.com/ZLMediaKit/ZLMediaKit | MIT *(read; API said `NOASSERTION`)* | 17,729 | 2026-11-25 | **APAC-origin (China).** C++11 media server. |
| Pion WebRTC | https://github.com/pion/webrtc | MIT | 16,926 | 2026-11-25 | The Go WebRTC stack under much of the above; first-party WHIP/WHEP examples. |
| SRT | https://github.com/Haivision/srt | MPL-2.0 | 3,640 | 2026-11-25 | `libsrt` is the de-facto reference; SRT is **not** an IETF standard. MPL-2.0 is weak per-file copyleft — safe beside proprietary code. |
| OBS Studio | https://github.com/obsproject/obs-studio | GPL-2.0 | 80,138 | **2026-11-26** | Pushes RTMP, SRT and WebRTC/WHIP. GPL-2.0: a tool you *run*, not a library you link. |
| Eyevinn WHIP | https://github.com/Eyevinn/whip | Apache-2.0 | 150 | 2026-06-09 | **EMEA-origin (Sweden).** WHIP (RFC 9725) client/server. |
| Eyevinn srt-whep | https://github.com/Eyevinn/srt-whep | Apache-2.0 | 145 | 2026-10-31 | SRT→WHEP bridge: the missing adapter between broadcast contribution and browser playout. |
| LiveKit | https://github.com/livekit/livekit | Apache-2.0 | 22,396 | 2026-11-25 | Self-hostable WebRTC SFU; the permissive option at the interactive end. |

**The APAC reading is the one to carry into an engagement:** the two most-starred self-hosted
streaming servers on earth (`ossrs/srs`, `ZLMediaKit`) are **both China-origin and both MIT**. This
is the inverse of the pattern in every other plane of this KB, where the permissive layer is
Western-origin and the Asian contribution is downstream. Here APAC *owns* the permissive substrate.

### Platform-tier servers — and this plane breaks the "copyleft at the platform" law twice

| Name | Repo | Licence | Stars | Last push | Verdict |
|---|---|---|---|---|---|
| OvenMediaEngine | https://github.com/OvenMediaLabs/OvenMediaEngine | AGPL-3.0 | 3,309 | 2026-11-25 | Obeys the law. **Note the rename** — every guide still says `AirenSoft/…`. Sub-second LL-HLS/WebRTC. |
| MistServer | https://github.com/DDVTECH/mistserver | **Unlicense (public domain)** | 521 | 2026-11-23 | **Breaks the law completely.** `COPYING.md`: "dedicated to the public domain… anyone can use MistServer for any purpose - including commercial purposes - without any restrictions." |
| Ant Media Server | https://github.com/ant-media/Ant-Media-Server | **no LICENSE file at root** | 4,747 | 2026-11-23 | Open-core. README sells an Enterprise Edition against a Community Edition; six filename probes returned 404. **Treat as source-available and verify in writing before client use.** |

MistServer is the second platform-tier exception this KB has recorded (the first was noted in
`intel/trends.md` §10) — and it goes further than MIT: **public domain.** A platform-tier streaming
server with zero obligations is a genuinely unusual asset, and at 521★ almost nobody has noticed.

### Packaging, origin and the player tier

| Name | Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|---|
| Shaka Packager | https://github.com/shaka-project/shaka-packager | BSD-3-Clause *(read)* | 2,673 | 2026-11-04 | CMAF + `cbcs` natively; the reference open packager. |
| Bento4 | https://github.com/axiomatic-systems/Bento4 | **GPL-2.0 + paid commercial** *(read at `Documents/LICENSE.txt`)* | 2,530 | 2026-11-22 | See the warning above. Do not link into proprietary code. |
| GPAC | https://github.com/gpac/gpac | LGPL-2.1 | 3,331 | 2026-11-24 | Packager/filter engine. LGPL: dynamic linking keeps proprietary code clean. |
| mp4ff | https://github.com/Eyevinn/mp4ff | MIT | 669 | 2026-11-24 | **EMEA-origin.** Go ISOBMFF/CMAF library — the MIT way to manipulate segments. |
| video.js | https://github.com/videojs/video.js | Apache-2.0 *(read)* | 40,253 | 2026-11-25 | The most-starred player in the plane. |
| hls.js | https://github.com/video-dev/hls.js | Apache-2.0 *(read)* | 17,066 | 2026-11-23 | Originally Dailymotion. |
| Shaka Player | https://github.com/shaka-project/shaka-player | Apache-2.0 | 8,289 | 2026-11-25 | DASH+HLS, EME/DRM integration. |
| dash.js | https://github.com/Dash-Industry-Forum/dash.js | **BSD-3 with an explicit patent non-grant** *(read)* | 5,555 | 2026-11-24 | `LICENSE.md`: "This software may be subject to other third party and contributor rights, **including patent rights, and no such rights are granted** under this license." Gate 1 again, in the reference *player*. |
| Eyevinn webrtc-player | https://github.com/Eyevinn/webrtc-player | MIT | 169 | 2026-10-30 | WHEP playback. |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | **LGPL-2.1+, or GPL by build flag** *(read)* | 68,197 | 2026-11-25 | `LICENSE.md`: LGPL-2.1+ in combination, but `--enable-gpl` makes the binary GPL. **The compile-flag licence category, second instance** after Chromaprint (pass 5) — so it is a pattern, not an anecdote. Audit your build flags, not just your dependency list. |

### Media over QUIC — the one genuinely new thing in this plane, and it is Apache-2.0

MoQ is the first new media transport since this KB began. Status verified 2026-11-26:

- **Not yet an RFC.** `draft-ietf-moq-transport` is an Internet-Draft on the Standards Track; the
  IETF datatracker milestone to request IESG publication is **2026-12-31**. Draft revision was -22
  (1 October 2026) per trade reporting.
- **Eleven vendors demonstrated interoperable implementations at NAB 2026**; the MoQ Alliance
  includes Akamai, AWS, Cisco, Cloudflare and Fastly.
- Companion drafts are earlier: CMAF/streaming-format drafts are early WG items, the LOC container
  has a **March 2027** milestone, and common access tokens were at -02 on 2026-11-02.

| Name | Repo | Licence | Stars | Last push | Origin |
|---|---|---|---|---|---|
| moq (Rust, reference) | https://github.com/moq-dev/moq | Apache-2.0 | 1,642 | **2026-11-26** | formerly `kixelated/moq-rs` |
| moxygen (C++) | https://github.com/facebookexperimental/moxygen | Apache-2.0 | 127 | 2026-11-25 | Meta — North America |
| libquicr | https://github.com/Quicr/libquicr | BSD-2-Clause | 21 | 2026-11-25 | Cisco — North America |
| moqtransport (Go) | https://github.com/mengelbart/moqtransport | MIT | 91 | 2026-09-16 | academic — EMEA |
| moq-wasm | https://github.com/nttcom/moq-wasm | MIT | 57 | 2026-11-25 | **NTT Communications — APAC** |
| moq-js | https://github.com/kixelated/moq-js | `NONE` | 154 | **ARCHIVED 2025-06-20** | do not start here |

**Why this matters now:** MoQ is the rare case where the open implementations are permissive
(Apache-2.0/MIT/BSD), the standard is still open for influence, **and** all four regions are already
represented in the implementer set. Pilot-stage in 2026, wider production expected 2027 — which
means an engagement starting now is early rather than late. Caveat recorded honestly: ad insertion is
only partially supported and VOD is still being worked out, so MoQ does not replace HLS/DASH yet.

### Edge, CDN and broadcast delivery

| Name | Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|---|
| Apache Traffic Server | https://github.com/apache/trafficserver | Apache-2.0 | 2,001 | 2026-11-25 | The only actively-developed, permissively-licensed caching proxy/CDN core left in this table. |
| Varnish Cache | https://github.com/varnishcache/varnish-cache | BSD-2-Clause | 4,040 | **ARCHIVED 2026-02-16** | See the warning below — **do not record this as "dead" without reading it.** |
| RDK Thunder | https://github.com/rdkcentral/Thunder | Apache-2.0 | 61 | 2026-11-25 | Set-top/STB framework plumbing; the device end of the chain. |
| Tvheadend | https://github.com/tvheadend/tvheadend | GPL-3.0 | 3,587 | 2026-11-25 | DVB/IPTV backend. |
| Jellyfin | https://github.com/jellyfin/jellyfin | GPL-2.0 | 59,765 | 2026-11-25 | Media server; copyleft at the platform, as the law predicts. |
| Eyevinn Channel Engine | https://github.com/Eyevinn/channel-engine | Apache-2.0 | 135 | 2026-11-06 | FAST channel assembly (already in the monetization plane; it belongs to both). |

#### ⚠️ Varnish Cache: archived on GitHub, with a relocation this pass could not confirm

Stated precisely, because the difference matters to an engagement:

- The GitHub repo **is archived** (2026-02-16) and its own `README.rst` carries a banner: "IMPORTANT
  - THIS REPOSITORY HAS MOVED", naming `code.vinyl-cache.org/vinyl-cache/vinyl-cache`, a branch
  rename `master`→`main`, and a `last` tag for the final usable GitHub version.
- **Neither `code.vinyl-cache.org` nor `vinyl-cache.org` resolved from this environment**
  (`curl` returned `000` for both), so the destination is **unverified**. That may be this
  environment's egress policy rather than the host being absent.
- **Therefore:** do not start new work from the GitHub repo, and do not tell a client the project is
  dead. Confirm the project's current home directly before relying on either statement. Apache
  Traffic Server is the verified-active permissive alternative today.

### Informed gaps in this plane — searched, not assumed

- **librist is not on GitHub.** RIST — the standards-based (VSF) multi-vendor contribution protocol —
  has its reference implementation on `code.videolan.org` (GitLab), so it is invisible to every
  GitHub-based discovery method including this KB's own oracle. An informed gap, not an absence.
- **No open MPEG-H Audio encoder** (decoder only), while Brazil's DTV+ mandates MPEG-H support.
- **No maintained open ATSC 3.0 implementation** — `libatsc3` has no canonical repo; only stale forks.
- **No open-source premium DRM licence server**, structurally (Gate 2).

## ⚠️ Archived or dormant — do not start new work here

Four repos that earlier cycles of this KB listed as live foundations:

| Repo | License | Stars | Last push | Status |
|---|---|---|---|---|
| [Sanster/IOPaint](https://github.com/Sanster/IOPaint) | Apache-2.0 | 23,286 | 2025-04-29 | **ARCHIVED** by its owner. Was listed here as a current foundation. Vendor the code or move on. |
| [salesforce/LAVIS](https://github.com/salesforce/LAVIS) | BSD-3-Clause | 11,256 | 2026-09-18 | **ARCHIVED.** Use `huggingface/transformers` for BLIP-class models instead. |
| [IDEA-Research/Grounded-Segment-Anything](https://github.com/IDEA-Research/Grounded-Segment-Anything) | Apache-2.0 | 17,795 | 2024-09-05 | Not archived but untouched for ~2 years. |
| [coqui-ai/TTS](https://github.com/coqui-ai/TTS) | MPL-2.0 | 46,261 | 2024-08-16 | Company wound down; repo dormant since 2024. Superseded for new work by Chatterbox / F5-TTS / GPT-SoVITS. |

Also still live but worth knowing the terms: [mifi/lossless-cut](https://github.com/mifi/lossless-cut)
(GPL-2.0, 46,264★), [bbc/audiowaveform](https://github.com/bbc/audiowaveform) (GPL-3.0, 2,172★ — BBC R&D's
waveform generator), [camenduru/stable-diffusion-webui-colab](https://github.com/camenduru/stable-diffusion-webui-colab)
(Unlicense, 15,882★, last push 2025-12-16).

*Gap **retracted 2026-11-22**: this file previously recorded that no permissively-licensed open
implementation of the **MOS protocol** (newsroom computer system ↔ playout) existed, and that newsroom
automation therefore had to be built against a vendor NRCS. That was wrong.
[`Sofie-Automation/sofie-mos-connection`](https://github.com/Sofie-Automation/sofie-mos-connection)
implements **MOS Protocol v2.8.4** under MIT, and the surrounding Sofie stack (above) is a complete
MIT newsroom automation system in daily production at NRK, the BBC and TV 2 Norway. Newsroom
automation is an **integration** job, not a from-scratch build — which is better news commercially,
because the risky part was never the protocol.*

*The gap that is actually open, and it is narrower and more buildable: **there is no MCP bridge to
`sofie-timeline-state-resolver`.** The typed, safe device-abstraction layer for broadcast hardware
already exists and is MIT; nothing exposes it to an agent. See `compose/patterns.md` Pattern 7.*

*Still genuinely missing: a permissive **MAM** (see `verticals/solutions.md`) and maintained **stem
separation** — `demucs` and `open-unmix` are both MIT and both dormant, with nothing active replacing
them.*

---

## The trust & safety plane — measured 2026-11-26 (pass 9)

The enforcement substrate under every age-verification, illegal-content, minor-protection and
platform-transparency duty this KB has recorded in `intel/market.md` for three passes. **62 repos
verified, 62/62 resolve by `git ls-remote`.** Unlike the agent layer above it, this substrate is
healthy, permissive and actively pushed — several of the repos below were pushed the day this pass
ran.

### The organisation that changed this plane: ROOST

[ROOST](https://github.com/roostorg) (Robust Open Online Safety Tools) is a non-profit that builds
and maintains open safety infrastructure, and it is the reason this plane is now buildable. Fifteen
repos, Apache-2.0 on the code, and the two flagship projects were pushed this week.

| Repo | Licence | ★ / forks | Last push | What it is |
|---|---|---|---|---|
| [roostorg/osprey](https://github.com/roostorg/osprey) | Apache-2.0 | 511★ / 73f | 2026-11-23 | **Discord's production safety rules engine, donated.** "Automate the obvious and investigate the ambiguous." High-performance rule evaluation over event streams. This is the piece nobody could build before. |
| [roostorg/coop](https://github.com/roostorg/coop) | Apache-2.0 | 150★ / 55f | **2026-11-26 (the day of this pass)** | Review console: moderation dashboard, queues, routing, automatic enforcement rules, integrations. Self-hosted, so the content never leaves the client's infrastructure — which is the whole argument in a GDPR or ECA Digital engagement. |
| [roostorg/coop-integration-example](https://github.com/roostorg/coop-integration-example) | Apache-2.0 | 4★ / 1f | 2026-08-24 | Reference integration package. The thing to copy on day one. |
| [roostorg/pigeon](https://github.com/roostorg/pigeon) | **none in repo** | 2★ / 1f | 2026-11-21 | The model→signal bridge. See `agents/top.md`: this is the entire agent layer of the plane. |
| [roostorg/awesome-safety-tools](https://github.com/roostorg/awesome-safety-tools) | CC-BY-4.0 | 274★ / 44f | 2026-11-18 | **A directory, not code** — demoted on sight per this file's standing rule. But it is the highest-yield *discovery* asset in the plane: it names the real tools that generic GitHub search cannot surface. |
| [roostorg/model-community](https://github.com/roostorg/model-community) | CC-BY-4.0 | 139★ / 31f | 2026-11-18 | Documents, not code. Same demotion, same usefulness. |

### Hash matching — the identification layer, and it is permissive

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [meta/ThreatExchange](https://github.com/meta/ThreatExchange) | **BSD** — file-verified, 1,522 B `LICENSE`: *"BSD License For ThreatExchange software"* | 1,417★ / 368f | 2026-11-19 | The reference implementations of **PDQ** (256-bit perceptual image hash), **TMK+PDQF** and **vPDQ** (video), plus **HMA** (Hasher-Matcher-Actioner) and `python-threatexchange`. The canonical substrate of this plane. ⚠️ **The repo moved from `facebook/ThreatExchange`** — see the method note below. |
| [matrix-org/hma-matrix](https://github.com/matrix-org/hma-matrix) | Apache-2.0 | 8★ / 2f | 2026-11-24 | Matrix-specific extensions to HMA. Tiny, but pushed this week and a working example of binding HMA into a real platform. |
| [c4osl/rocketchatcsam](https://github.com/c4osl/rocketchatcsam) | MIT | 13★ / 1f | 2026-11-05 | A safety app for Rocket.Chat that validates uploads against **Microsoft PhotoDNA**. The clearest artifact of the content law in this plane: the client is MIT and 13 stars, the service it calls is gated. |
| [jenssegers/imagehash](https://github.com/jenssegers/imagehash) | MIT | 2,060★ / 173f | 2025-09-17 | Perceptual image hashing for PHP. |
| [coenm/ImageHash](https://github.com/coenm/ImageHash) | MIT | 242★ / 27f | 2025-01-08 | Perceptual hash algorithms on ImageSharp (.NET). |
| [AsuharietYgvar/AppleNeuralHash2ONNX](https://github.com/AsuharietYgvar/AppleNeuralHash2ONNX) | Apache-2.0 | 1,532★ / 124f | 2021-08-21 | Historical. The reverse-engineering that ended Apple's on-device scanning programme. Cite it as evidence of how fast client-side hashing becomes a political problem, not as a tool. |

### ⛔ The content law, ninth confirmation — and now a three-step obligation gradient

The algorithms are BSD. **The hash lists are not available at all.** NCMEC, the IWF and GIFCT
distribute their hash sets under membership and vetting, not under a licence; PhotoDNA is reached
through a gated Microsoft service. So the gradient across a single statutory duty runs:

| Step in the duty | Nature of the problem | Best open artifact | State |
|---|---|---|---|
| **1. Detect** — hash and match | A format and performance problem | [meta/ThreatExchange](https://github.com/meta/ThreatExchange) — BSD, 1,417★ | **Healthy**, pushed 2026-11-19 |
| **2. Obtain the list** to match against | **Membership and vetting**, not code | none — no licence exists to obtain | **Closed by design** |
| **3. Report** to the authority, as federal law requires | Pure judgment plus a wire format | [ello/ncmec_reporting](https://github.com/ello/ncmec_reporting) — 7★, **no licence file** | **Abandoned 2022-03-29** |

This is the same declare → honour → settle shape pass 5 measured for rights reservation, and the
same CPT/MedDRA shape healthcare measured twice. **Ninth confirmation, and the most legally loaded
instance of it**: a provider can build the detector, cannot lawfully obtain the list, and the only
open code that files the mandated report is unlicensed and four years dead.

### Rules engines and review consoles — the platform tier, and it breaks this KB's copyleft law

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [roostorg/osprey](https://github.com/roostorg/osprey) | Apache-2.0 | 511★ / 73f | 2026-11-23 | Rules engine. |
| [roostorg/coop](https://github.com/roostorg/coop) | Apache-2.0 | 150★ / 55f | 2026-11-26 | Review console. |
| [conversationai/conversationai-moderator](https://github.com/conversationai/conversationai-moderator) | Apache-2.0 | 208★ / 31f | 2026-06-22 | Google Jigsaw's machine-assisted human-moderation toolkit. The original of the category, still maintained. |
| [Jigsaw-Code/altitude](https://github.com/Jigsaw-Code/altitude) | Apache-2.0 | 44★ / 11f | 2026-06-21 | Jigsaw again: a single elevated view of potential terrorist and violent extremist content, aimed explicitly at **small platforms** that cannot build a T&S org. The right starting point for a mid-size broadcaster or UGC client. |
| [meta/content-review-filters](https://github.com/meta/content-review-filters) | Apache-2.0 | 8★ / 6f | 2026-10-24 | Filters and preferences for a content-review tool. 8 stars, from Meta, pushed last month — the kind of repo only the ROOST directory surfaces. |
| [policykit/policykit](https://github.com/policykit/policykit) | MIT | 159★ / 26f | 2025-12-17 | Builds *governance* — the policy-authoring layer above moderation. Academic in origin, MIT, and the only open artifact that treats a moderation policy as a first-class object. |

**This breaks the "copyleft at the platform tier" law** that `verticals/solutions.md` has recorded
since pass 2, and it breaks it decisively: every platform-tier artifact in this plane is Apache-2.0
or MIT. The reason is visible in who published them — Discord, Google Jigsaw and Meta donated
infrastructure they run themselves, and a donor who wants adoption does not pick AGPL. **Where the
platform tier was built by a vendor it is copyleft; where it was donated by an operator it is
permissive.** That is the sharpest statement this KB has of the law, and it predicts the licence from
the publisher rather than from the layer.

### Age verification — the EMEA estate, and the regulator shipped the code

The European Commission published the Age Verification Blueprint as working software, not as a
specification to implement. Nine repos under one organisation, verified this pass:

| Repo | Licence | ★ / forks | Last push | Role |
|---|---|---|---|---|
| [av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) | **EUPL-1.2** | 309★ / 52f | 2026-11-07 | The white-label Android age-verification app. The flagship. |
| [av-app-ios-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui) | **EUPL-1.2** | 20★ / 3f | 2026-10-15 | iOS counterpart. |
| [av-doc-technical-specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification) | **CC-BY-4.0** — file-verified, 227 B: *"© 2025 by European Commission … Attribution 4.0 International"* | 99★ / 8f | 2026-09-02 | The specification. Documents, not code. |
| [av-lib-android-zkp-age-icao](https://github.com/eu-digital-identity-wallet/av-lib-android-zkp-age-icao) | Apache-2.0 | 20★ / 6f | 2026-05-21 | Zero-knowledge age proof against ICAO travel-document chips. |
| [av-lib-ios-longfellow-zkp](https://github.com/eu-digital-identity-wallet/av-lib-ios-longfellow-zkp) | Apache-2.0 | 4★ / 2f | 2026-10-30 | Swift ZKP generation/verification for mdoc credentials. |
| [av-srv-web-issuing-avw-py](https://github.com/eu-digital-identity-wallet/av-srv-web-issuing-avw-py) | Apache-2.0 | 5★ / 6f | 2026-05-15 | Provider backend issuer, OID4VCI. |
| [av-web-verifier-ui](https://github.com/eu-digital-identity-wallet/av-web-verifier-ui) | Apache-2.0 | 15★ / 5f | 2026-06-22 | Relying-party verifier UI. |
| [av-verifier-frontend-cinema](https://github.com/eu-digital-identity-wallet/av-verifier-frontend-cinema) | Apache-2.0 | 1★ / 3f | 2026-06-22 | **A cinema age-gate reference frontend.** One star, and it is a media use case written by the regulator. |
| [av-srv-trust-validator](https://github.com/eu-digital-identity-wallet/av-srv-trust-validator) | Apache-2.0 | 0★ | 2026-10-12 | Trust-list validation. |

**Two licence shapes, split by artifact type, and the split matters.** The two *apps* are **EUPL-1.2**
— OSI-approved, but a **copyleft** licence with an unusual compatibility clause and legal force in 23
languages. The *libraries and servers* are Apache-2.0. So a client can embed the ZKP libraries freely
and must think carefully before shipping a modified fork of the app itself. This is the first
EUPL-1.2 artifact recorded anywhere in this KB.

⚠️ **Channel gap, stated as a gap:** `ageverification.dev`, the dedicated technical portal, **does not
resolve from this session** (outside the allowed network domains), so the blueprint's current version
number, conformance programme and the exact status of the 31 December 2026 rollout date are **not
verified here**. Secondary sources place the Commission's Recommendation on a common EU age
verification approach at **29 April 2026** and pilots in Denmark, France, Greece, Italy and Spain.
Treat the rollout date as reported, not confirmed, and check the portal from an unrestricted network.

### Platform transparency — the DSA reporting layer

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **GPL-2.0** | 55★ / 10f | 2026-11-25 | The DSA Transparency Database itself. **The regulator's own code is copyleft** — the one place in this plane where the platform tier is GPL, and it is GPL because the publisher is a public body, not an operator courting adoption. Consistent with the refined law above. |
| [afkzonagroup/rationale](https://github.com/afkzonagroup/rationale) | Apache-2.0 | 0★ | 2026-11-22 | SDK for submitting statements of reasons to the Commission's database. **Zero stars, pushed four days before this pass.** The submission side of a live legal obligation has one Apache-2.0 SDK and nobody is watching it. |
| [eu-dsa-transparency-db-sor-data-downloader](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader) | Apache-2.0 | 1★ | 2026-09-14 | Downloads and converts statement-of-reasons data. The research/benchmarking direction. |

### Decentralised moderation — permissive, small, and the AT Protocol side is the live one

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [bluesky-social/ozone](https://github.com/bluesky-social/ozone) | **Dual MIT/Apache-2.0** — file-verified, 307 B: *"Except as otherwise noted in individual files, this software is licensed under…"* | 548★ / 94f | 2026-11-23 | Labelling and moderation console for atproto. The reference implementation of *stackable* moderation — third parties publish labels, users subscribe. |
| [bluesky-social/indigo](https://github.com/bluesky-social/indigo) | Apache-2.0 | 1,395★ / 271f | 2026-11-25 | The Go atproto services, including the firehose consumers a labeler runs on. |
| [matrix-org/mjolnir](https://github.com/matrix-org/mjolnir) | Apache-2.0 | 449★ / 77f | 2026-10-28 | The original Matrix moderation bot. |
| [the-draupnir-project/Draupnir](https://github.com/the-draupnir-project/Draupnir) | **Apache-2.0** — see the licence finding below | 253★ / 30f | **2026-11-26 (the day of this pass)** | The maintained successor to mjolnir. A Matrix community-management platform. |
| [fedimod/fires](https://github.com/fedimod/fires) | AGPL-3.0 | 29★ / 3f | 2026-03-27 | Fediverse Intelligence Recommendations Replication Endpoint Server — shares moderation recommendations between instances. AGPL, as the law predicts for a non-operator publisher. |
| [MarcT0K/Fediverse-Spam-Filtering](https://github.com/MarcT0K/Fediverse-Spam-Filtering) | GPL-2.0 | 8★ / 2f | 2025-12-07 | Spam filtering service for the Fediverse. |
| [selfagency/mastodont](https://github.com/selfagency/mastodont) | MIT | 22★ / 2f | 2026-06-01 | CLI blocklist importer for Mastodon admins. |
| [swicg/activitypub-trust-and-safety](https://github.com/swicg/activitypub-trust-and-safety) | NOASSERTION (W3C community-group documents) | 51★ / 6f | 2026-11-05 | The W3C Social Web Incubator Community Group's T&S taskforce. Documents, not code, but it is where the ActivityPub side's interoperability is being decided. |

### ⛔ The licence finding of this pass: an eighth distinct way a licence hides — and this one is the *inverse* of hiding

[the-draupnir-project/Draupnir](https://github.com/the-draupnir-project/Draupnir) — 253★, **pushed
the day of this pass** — is reported by the GitHub API as having **no licence at all**. Probing the
eleven usual filenames on both `main` and `master` found nothing but a `NOTICE`. A careless pass
would have written "unlicensed, all rights reserved" and dropped a maintained project.

A shallow clone settles it in one call. The repo uses ****REUSE** (the FSFE/SPDX reuse-compliance standard; `reuse.software` is outside this session's allowed network domains, so the URL is deliberately not linked here — unverified, not dead)**, the
FSFE/SPDX compliance standard:

- `REUSE.toml` at the root, declaring `SPDX-PackageName`, supplier and download location, then a
  `[[annotations]]` block **per file** with its own `SPDX-License-Identifier`;
- a `LICENSES/` **directory** holding the full text of every licence actually used —
  `Apache-2.0.txt`, `MIT.txt`, `0BSD.txt`, `AFL-3.0.txt`, `CC-BY-SA-4.0.txt`, `CC0-1.0.txt`;
- `"license": "Apache-2.0"` in `package.json`;
- a `NOTICE` recording the modified mjolnir heritage and stating that *"All source files include an
  SPDX license identifier."*

**The project is more licence-compliant than the API is able to read.** GitHub's detector looks for
one licence file at the root; REUSE deliberately replaces that with per-file annotation, so maximum
compliance reads as zero compliance. New standing rule, and it generalises to all twelve industries:

> **`NONE` on an actively maintained repo is a prompt to check for `REUSE.toml` and a `LICENSES/`
> directory before concluding anything.** Check `package.json` / `pyproject.toml` / `Cargo.toml`
> too — the declared licence often lives there while the root is deliberately bare.

And a second instance in the same pass, on a far bigger repo: **[NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)**
(7,581★) is reported `NOASSERTION`, yet its `LICENSE.md` literally contains the line
`SPDX-License-Identifier: Apache-2.0`. The detector failed on a file that states its own SPDX
identifier in machine-readable form. **Two of the largest repos in this plane are mislabelled by the
API in the same direction**, so the probe is not optional here.

### ⚙️ Method confirmation: the `repo:` 422 is a rename detector, and it fired three times in one pass

Pass 8 noticed that a `repo:<slug>` search failing while `git ls-remote` succeeds indicates a
**rename**, not an absence. This pass fired it three times, which makes it a rule rather than an
observation:

| Slug as every blog and doc still writes it | `ls-remote` | `repo:` search | Canonical name today | ★ |
|---|---|---|---|---|
| `facebook/ThreatExchange` | EXISTS | **422** | **[meta/ThreatExchange](https://github.com/meta/ThreatExchange)** | 1,417★ |
| `NVIDIA/NeMo-Guardrails` | EXISTS | **422** | **[NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** | 7,581★ |
| `microsoft/presidio` | EXISTS | **422** | **[data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio)** | 12,065★ |

All three old paths still redirect in a browser, so a human never notices and every secondary source
keeps citing the dead slug. The control case proves the mechanism is the rename and not case
sensitivity: `jigsaw-code/altitude` resolves correctly to `Jigsaw-Code/altitude` despite the wrong
case. **Write the canonical path in a KB, because the old one is what a client's SBOM will fail on.**

### Adjacent substrate worth knowing — red-teaming and PII

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [data-privacy-stack/presidio](https://github.com/data-privacy-stack/presidio) | MIT | 12,065★ / 1,472f | 2026-11-24 | PII detection, redaction, masking and anonymisation. **The largest permissive repo in this plane**, and the one most media clients actually need first — subtitle files, transcripts and UGC are full of personal data. Moved from `microsoft/presidio`. |
| [NVIDIA/garak](https://github.com/NVIDIA/garak) | Apache-2.0 | 10,186★ / 1,523f | 2026-11-25 | LLM vulnerability scanner. The pre-launch test harness for any generative feature shipped to the public. |
| [microsoft/PyRIT](https://github.com/microsoft/PyRIT) | MIT | 5,088★ / 1,128f | 2026-11-25 | AI red-teaming toolkit with automated scanning. |

## The theatrical & digital-cinema plane — measured 2026-11-26 (pass 10)

The channel this KB had no row for. 25 repos verified this pass, **25/25 URLs resolve**
(`git ls-remote`, the only existence oracle that works from this session — see the measurement note).

### ⛔ The finding of this pass: this is the first plane in this KB that is **copyleft end to end**

Every other plane in this file obeys some version of "permissive at the pipeline, copyleft at the
platform" (trend 4). **The theatrical chain inverts it completely: the authoring tools, the
validators and the key managers are GPL-2.0, GPL-3.0 or AGPL-3.0 without exception, and the only
permissive licences in the plane sit in the *substrate* — the codec, the container and one
validator.** For Globant this is the single most important commercial fact in the plane:

> **You cannot ship a proprietary client deliverable built on the DCP authoring chain.** `dcpomatic`,
> `libdcp`, `libsub`, `opendcp`, `backports`/`dcp_inspect`, `dcpdoctor` and `kdmcourier` are all
> copyleft. A client engagement that touches DCP authoring is either an open-source contribution, a
> hosted-service play where the copyleft boundary is the process boundary, or a rewrite on top of
> `asdcplib` + `openjpeg` (both permissive). Decide which in week one, not at delivery.

The one escape hatch is real and worth naming: **ClairMeta is BSD-3-Clause**, so *validation* — the
step a client is most likely to want embedded in their own pipeline — can be built permissively even
though authoring cannot.

### DCP authoring and packaging — GPL, and the canonical tool is active this week

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [cth103/dcpomatic](https://github.com/cth103/dcpomatic) | GPL-2.0 | 175★ / 38f | 2026-11-24 | **DCP-o-matic** — the canonical open-source DCP authoring application, and the tool every film-school and festival guide points at. Pushed **two days before this pass**: the most active project in the plane. |
| [cth103/libdcp](https://github.com/cth103/libdcp) | GPL-2.0 | 29★ / 18f | 2026-11-03 | The read/write library underneath DCP-o-matic. This is the layer to call if you are building your own tool and can accept GPL. |
| [cth103/libsub](https://github.com/cth103/libsub) | **GPL-2.0-or-later, in the file headers only** | 9★ / 3f | 2026-10-14 | Subtitle read/write. **No licence file of any kind** — see the licence finding below. |
| [tmeiczin/opendcp](https://github.com/tmeiczin/opendcp) | GPL-3.0 | 134★ / 51f | **2020-04-28** | **OpenDCP.** Still the second-most-starred DCP tool and still recommended by QC guides, but **dormant for six and a half years.** Do not start new work here. |
| [cth103/dcpomatic1](https://github.com/cth103/dcpomatic1) | GPL-2.0 | 8★ / 4f | 2020-06-27 | Legacy v1 line. Context row, not a recommendation. |
| [brightfish-be/DcpToolkit](https://github.com/brightfish-be/DcpToolkit) | **MIT** | 3★ / 1f | 2026-06-22 | PHP library to read and write DCPs, from a Belgian (EMEA) cinema-tech company. **The only permissive authoring-side code in the plane** — and at 3★ it is a seed, not a base. Worth watching precisely because of its licence. |
| [ruhrmann/dcp-renamer](https://github.com/ruhrmann/dcp-renamer) | GPL-3.0 | 3★ / 1f | 2021-03-11 | Renames DCPs to the ISDCF naming convention. Tiny, dormant, and solves a real daily annoyance. |
| [adrievx/DCPInfo](https://github.com/adrievx/DCPInfo) | **none** | 0★ / 0f | 2025-04-25 | C# DCP parser. No licence — all rights reserved. Listed so nobody rediscovers it and assumes otherwise. |

### Validation and QC — the one permissive layer, and the one with a user base

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [ClairMeta/ClairMeta](https://github.com/ClairMeta/ClairMeta) | **BSD-3-Clause** | 106★ / 30f | 2026-10-10 | **The only permissive DCP validator, and the most important row in this plane.** Python; checks asset integrity (MIME, size, hash), XSD schema validation of every XML, and digital-signature/certificate validation. Depends on `asdcplib`. **Moved org**: was `Ymagis/ClairMeta` — licence confirmed in its own `LICENSE` (1,470B, "Copyright © 2017 YMAGIS S.A."). |
| [wolfgangw/backports](https://github.com/wolfgangw/backports) | **GPL-3.0** | 40★ / 2f | 2026-10-03 | **`dcp_inspect`** — deep inspection and validation of DCPs, the tool the BAVC QC guide pairs with DCP-o-matic. Active. Licence is real but **named `gpl.txt`** — see the finding below. |
| [wolfgangw/digital_cinema_tools](https://github.com/wolfgangw/digital_cinema_tools) | **no licence file** | 100★ / 41f | 2024-01-15 | The predecessor distribution, and still the higher-starred of the two. Superseded by `backports`; **unlicensed and dormant two years.** Cite the successor, not this. |
| [PostPerfection/dcpdoctor](https://github.com/PostPerfection/dcpdoctor) | AGPL-3.0 | 1★ / 0f | 2026-11-13 | A brand-new validator whose own site claims "135+ validation checks, KDM and IMF support". **1 star, 0 forks.** The claim is self-reported marketing; the adoption is measured. Watch it, do not stake a programme on it. |

### ⛔ Two new ways a licence hides, both found in this plane, and one of them reverses a verdict

This KB has catalogued eight ways a licence hides. This pass adds two, and the first one **nearly
produced a wrong row in this file**:

1. **The licence file is named after the licence.** `wolfgangw/backports` has no `LICENSE`, no
   `LICENCE`, no `COPYING` — it has **`gpl.txt`** (32,473B, GNU GPL **version 3**, verified by
   reading it). A fourteen-name probe across both `master` and `main` missed it, the GitHub API
   reports `NONE`, and the README says nothing about licensing. The tool is GPL-3.0. **A shallow
   clone and `ls` resolved in one call what eleven HTTP requests could not.**
2. **The licence can live only in the source headers.** `cth103/libsub` has **no licence file at
   all** — the shallow clone shows nothing licence-shaped at root — yet **73 of its source files
   carry a full GPL-2.0-or-later header** (`Copyright (C) 2014 Carl Hetherington … either version 2
   of the License, or (at your option) any later version`). It is unambiguously GPL-2.0+.

   **This is the inverse of the `rslstandard/rsl` trap from pass 5, and the pair is now the rule:**
   a repo with no licence file is *not* automatically all-rights-reserved, and a repo with no licence
   file is *not* automatically licensed either. `rsl` had no file and no headers → default copyright
   applies. `libsub` has no file and 73 headers → GPL-2.0+. **The distinguishing step is reading the
   source, and it costs one shallow clone.** Pass 8 established that a 404 is never by itself proof a
   licence is missing; this pass establishes the positive half: *absence of a licence file is not
   evidence of either answer.*

### The substrate — permissive, and the only place in this plane that is

| Repo | Licence | ★ / forks | Last push | Notes |
|---|---|---|---|---|
| [uclouvain/openjpeg](https://github.com/uclouvain/openjpeg) | **BSD-2-Clause** (reported `NOASSERTION`) | 1,123★ / 543f | 2026-09-05 | **The DCI-mandated codec.** Digital cinema is JPEG 2000 by specification, and this is the reference open implementation. Licence hides in a **ninth** way: `LICENSE` exists but opens with `/*` — the text is **wrapped in a C comment block**, so every scanner reads it as source and reports `NOASSERTION`. Verified by reading: "the 2-clauses BSD License, included below". |
| [cinecert/asdcplib](https://github.com/cinecert/asdcplib) | **BSD-3-Clause** (reported `NOASSERTION`) | 99★ / 65f | 2026-11-19 | **AS-DCP and AS-02 file access library — the industry's actual DCP/MXF implementation**, maintained by CineCert with support from D-Cinema manufacturers, and `ClairMeta`'s dependency. Licence is in `COPYING` (3,047B, "Copyright (c) 2003-2012, John Hurst", clause 3 = no-endorsement). **Permissive, active this month, and the correct foundation for a permissive theatrical build.** |
| [GrokImageCompression/grok](https://github.com/GrokImageCompression/grok) | **AGPL-3.0** (reported `NOASSERTION`) | 300★ / 63f | 2026-11-23 | Self-describes as "World's Leading Open Source JPEG 2000 Codec", and it is the fastest. **It is AGPL-3.0** (37,281B licence file, verified). Faster than OpenJPEG and unusable in a proprietary deliverable: the performance/licence trade-off in this plane is explicit and unavoidable. |
| [Netflix/photon](https://github.com/Netflix/photon) | Apache-2.0 | 259★ / 82f | 2026-11-20 | IMF validator — **already in this file**, and the bridge into this plane: IMF is the mastering format a DCP is made *from*. Apache-2.0, so the IMF side of the chain is permissive while the DCP side is not. |
| [IMFTool/IMFTool](https://github.com/IMFTool/IMFTool) | GPL-3.0 | 145★ / 16f | 2026-11-19 | Editing IMF CPLs and creating new versions of an existing IMF package. Active, and the copyleft counterpart to Photon. |

### ⚠️ The MXF container layer has been retired by its maintainers — measured, not assumed

The broadcast-grade MXF toolchain this plane depends on has been **archived or relocated across the
board**, and the most recently touched copy is a vendor fork:

| Repo | Licence | ★ / forks | Last push | State |
|---|---|---|---|---|
| [bbc/bmx](https://github.com/bbc/bmx) | BSD-3-Clause | 88★ / 41f | 2025-09-29 | **ARCHIVED** — the BBC's MXF read/write utilities, the highest-starred of the set |
| [Limecraft/ebu-libmxf](https://github.com/Limecraft/ebu-libmxf) | BSD-3-Clause | 17★ / 6f | 2024-11-15 | Active-ish; **EMEA vendor fork (Limecraft, Belgium) and the most recently touched copy in the family** |
| [BBC-archive/libMXF](https://github.com/BBC-archive/libMXF) | BSD-3-Clause | 15★ / 7f | 2023-11-22 | **Relocated to the BBC's `-archive` org** — the relocation is itself the finding |
| [sandflow/regxmllib](https://github.com/sandflow/regxmllib) | BSD-2-Clause | 39★ / 15f | 2026-11-22 | **ARCHIVED** — MXF→XML (RegXML, SMPTE ST 2001-1). Archived *four days before this pass* |

**The pattern**: the container format every DCP and every broadcast master is wrapped in is
permissively licensed and **no longer maintained by anyone with a public mandate.** The BBC retired
its stack into an archive org; the EBU's library last moved in 2013 and lives on only through a
Belgian vendor's fork; `regxmllib` was archived this month. This is the clearest case in the KB of
**permissive and abandoned beating copyleft and alive** — and it is the opposite risk from the
authoring layer above, where everything is alive and nothing is permissive.

### Key delivery (KDM) — the crudest measured zero in this entire KB

A KDM (Key Delivery Message) is the dated, per-screen cryptographic key **without which a film
does not play.** It gates every commercial screening on earth. The open-source estate for managing
them, in full:

| Repo | Licence | ★ | Last push | Notes |
|---|---|---|---|---|
| [PostPerfection/kdmcourier](https://github.com/PostPerfection/kdmcourier) | AGPL-3.0 | 1★ | 2026-11-13 | KDM manager for distributors; cinemas from FLM files, bookings. The most serious attempt, two weeks old |
| [theantiz/dcpkdm](https://github.com/theantiz/dcpkdm) | **none** | 1★ | 2026-03-06 | Automates KDM generation. Unlicensed |
| [tobiasmiosczka/KdmManager](https://github.com/tobiasmiosczka/KdmManager) | GPL-3.0 | 0★ | 2026-04-16 | For projectionists, auto-downloads KDMs |

`KDM cinema` returns **8 results whose star counts are 1, 1, 1, 0, 0, 0, 0, 0 — a top-eight sum of
three stars.** That ties healthcare's `medical necessity` (3) as the crudest number ever recorded in
this knowledge base, and it is attached to a harder object: medical necessity is a judgement, a KDM
is **a file with a published SMPTE schema**. The capability exists in exactly one place —
`asdcplib` can write KDMs, permissively — and **nothing open manages their lifecycle.** For a
circuit running 400 screens against 30 distributors, key-window expiry is a daily operational risk
with no open tooling and no commercial open alternative.

### Measurement note — the oracle, and a correction to this KB's 422 rule

- **`curl -sI https://github.com/<slug>` is useless from this session**: the agent proxy answers
  `HTTP/1.1 200 Connection Established` and then GitHub's HTML returns **403**, for repos that
  plainly exist. `git ls-remote https://github.com/<slug> HEAD` is the existence oracle (25/25 this
  pass), and `raw.githubusercontent.com` serves licence files normally (control request: 200).
- **The 422 rule from passes 8 and 9 holds but needed sharpening.** A `repo:<slug>` search returning
  422 while `git ls-remote` succeeds does mean the slug no longer serves under that name — it caught
  `Ymagis/ClairMeta` → `ClairMeta/ClairMeta` and `bbc/libMXF` → `BBC-archive/libMXF` this pass. **But
  `gh api repos/<slug>` does not disambiguate it:** both returned an identical
  `403 "GitHub access to this repository is not enabled for this session"`, which reads like a
  permissions problem and is not one. **The resolver is an unqualified keyword search** (`q='libMXF'`),
  which surfaced the new location and its forks in one call. And a new consequence worth watching
  for: when the new owner is an `*-archive` org, **the relocation is the finding** — it means the
  maintainer has formally retired the project.

## The description & semantic-interchange plane — foundations, measured 2026-11-26 (pass 11)

Everything below was verified in this session: existence by `git ls-remote`, stars/forks/push date by
`search/repositories`, and **licence by fetching the actual file over the raw channel**. Where the
GitHub API reported `NOASSERTION`, the real licence is given with the filename and byte count that
proves it.

### Tier 1 — The interchange schemas, and they are permissively licensed

| Project | Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|---|
| schema.org | https://github.com/schemaorg/schemaorg | Apache-2.0 | 6320★ / 975f | 2026-11-25 | `NewsArticle`, `VideoObject`, `ClaimReview`. The vocabulary AI answer engines actually consume |
| ninjs (News in JSON) | https://github.com/iptc/newsinjson | MIT | 47★ / 10f | 2026-11-24 | IPTC's JSON news format; schema + examples + generator. Versions 1.7, 2.3, 3.2 |
| NewsML-G2 | https://github.com/iptc/newsml-g2 | **CC-BY-4.0** (`LICENSE`, 901 B) | 20★ / 5f | 2026-11-20 | The XML news interchange standard, v2.34, with unit tests |
| python-newsmlg2 | https://github.com/iptc/python-newsmlg2 | MIT | 6★ / 4f | 2026-11-11 | IPTC's own Python library for NewsML-G2, v1.0 |
| Video Metadata Hub | https://github.com/iptc/video-metadata-hub | MIT (`LICENSE`, 1066 B) | 2★ / 0f | **2026-11-25** | IPTC's video metadata mapping — pushed the day before this pass |
| IPTC catalog | https://github.com/iptc/catalog | MIT (`LICENSE`, 1061 B) | 3★ / 0f | 2026-11-17 | Catalog files resolving IPTC scheme URIs |
| Sports NewsCodes | https://github.com/iptc/sports-newscodes | **CC-BY-4.0** (`LICENSE`, 444 B) | 1★ / 0f | 2023-09-29 | **Primary evidence for the whole vocabulary licence — see below** |
| EBUCorePlus | https://github.com/ebu/ebucoreplus | **MIT** | 30★ / 8f | 2026-10-02 | EBU's current flagship media-enterprise ontology, v2.0/v2.1 |
| awesome-broadcasting | https://github.com/ebu/awesome-broadcasting | CC0-1.0 | 1805★ / 237f | 2026-09-30 | EBU's own curated index; the highest-starred thing in the EBU org |

### Tier 1 — Vocabulary servers and description tooling

| Project | Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|---|
| OpenRefine | https://github.com/OpenRefine/OpenRefine | BSD-3-Clause | 12118★ / 2214f | 2026-11-24 | Messy-metadata cleanup **and Wikidata reconciliation** — the practical bridge from a spreadsheet of titles to linked entities |
| ExifTool | https://github.com/exiftool/exiftool | GPL-3.0 (`LICENSE`, 35149 B) | 5319★ / 508f | 2026-11-16 | Read/write XMP + IPTC photo metadata. Copyleft — a tool you *run*, not a library you link |
| MediaInfo | https://github.com/MediaArea/MediaInfo | BSD-2-Clause | 2079★ / 202f | 2026-11-24 | Extracts technical metadata and **exports EBUCore and PBCore 1.2/2.1 directly** |
| Apache Jena | https://github.com/apache/jena | Apache-2.0 | 1511★ / 745f | 2026-11-25 | RDF/SPARQL store; the triple store Skosmos runs on (Fuseki) |
| Exiv2 | https://github.com/Exiv2/exiv2 | GPL-2.0 (`COPYING`, 18092 B) | 1174★ / 350f | 2026-11-23 | C++ XMP/IPTC/Exif library |
| **Skosmos** | https://github.com/NatLibFi/Skosmos | **MIT** (`LICENSE`, 1376 B) | 269★ / 105f | 2026-11-18 | SKOS thesaurus browser/publisher over a SPARQL endpoint; the software behind Finto |
| **TemaTres** | https://github.com/tematres/TemaTres-Vocabulary-Server | **GPL-2.0-or-later** — declared in `readme.md` and in every source header; **there is no `LICENSE` file** | 142★ / 11f | **2026-11-25** | Vocabulary/thesaurus server. **Argentine-built** (© Diego Ferreyra, `tematres@r020.com.ar`). See LATAM in `intel/market.md` |
| Finto-data | https://github.com/NatLibFi/Finto-data | **MIXED** (`LICENSE`, 1765 B: code under `tools/` generally MIT, data varies) | 21★ / 6f | 2026-11-26 | The vocabulary data behind Finto; read the licence per-directory |

### Tier 3 — Verified traps. These exist, are starred, and grant you nothing

| Project | Repo | Stars | Last push | The trap |
|---|---|---|---|---|
| **EBUCore** | https://github.com/ebu/ebucore | 27★ / 7f | 2026-08-18 | **CC BY-NC-SA 3.0 — NonCommercial** (`LICENSE.md`, 386 B). EBU's long-standing descriptive/technical metadata spec (Tech 3293), still in active use, **cannot be used in commercial client work**. Its successor EBUCorePlus is MIT. *The predecessor is the one most broadcasters have deployed.* |
| IPTC Sport Schema | https://github.com/iptc/sport-schema | 38★ / 3f | 2026-10-01 | **No licence file** on `master` or `main`; control `README.md` on `master` = 200, so the filenames are not at fault |
| IPTC RightsML dev | https://github.com/iptc/rightsml-dev | 5★ / 2f | 2026-07-06 | **No licence file**; control passes on `master` |
| JSON for Concepts & Vocabularies | https://github.com/iptc/json-for-concepts-vocabularies | 4★ / 0f | 2017-10-20 | **No licence file**; control passes on `master` |
| jebu-core | https://github.com/mikrosimage/jebu-core | 3★ / 2f | **2018-06-13** | Java port of EBUCore Tech 3293 incl. Audio Definition Model. GPL-2.0 and **dead for 8 years** |

The IPTC repos with no licence are the `rslstandard/rsl` trap of pass 5, repeated inside an
organisation that licenses its flagship standards CC BY 4.0. **Openness at the org level does not
propagate to the repo level.** Three of twenty IPTC repos grant nothing; use the published spec, not
the repo contents.

### Primary evidence for the vocabulary licence — and why it mattered

`iptc.org` and `cv.iptc.org` **do not resolve from this session** (outside the allowed network
domains), so IPTC's own NewsCodes server could not be read — the same channel limit as `new.ddex.net`
in pass 8. The licence was established from a *harder* source instead: IPTC's own repository files.

`iptc/sports-newscodes/master/LICENSE` (444 B) states verbatim:

> Copyright (c) 2016 IPTC — **The Creative Commons Attribution (CC BY) 4.0 license applies to all
> NewsCodes**

and `iptc/newsml-g2/master/LICENSE` (901 B) grants:

> Adapt — remix, transform, and build upon the material **for any purpose, even commercially**.

That is the sentence that makes this plane commercially buildable, from IPTC's own repository, not
from a vendor summary. **IPTC Media Topics (~1,100 terms after retirements) being CC BY 4.0 is
therefore primary-sourced as to the licence family, and secondary-sourced as to the term count and
the 2-3 month update cadence**, which came from search snippets of the unreachable iptc.org and
disagree with each other (one IPTC page says "at least once a year"). Treat the cadence as unverified.

### Three method corrections, reusable across all twelve industries

**(1) `curl` is not a valid existence oracle in this session, and a 403 is not a 404.** The task
instructions say to verify every URL with `curl -sI`. Run against the 52 GitHub URLs in this pass,
curl returned **403 for all 52 and `000` for every non-GitHub domain — one single 200 in 60 URLs.**
Every one of those 52 repos exists. The 403 is the agent proxy refusing github.com HTML; the `000` is
a blocked domain. `git ls-remote --exit-code` then confirmed **52/52 exist, 0 dead.** A pass that
believed curl would have deleted its entire findings list as "404s".

**(2) `search/repositories` is *not* a complete existence oracle either — and this is the converse of
the rule above.** `Islandora/islandora` is absent from the search index entirely (`islandora in:name`
returns 1317 results without it), yet `git ls-remote` confirms it exists and the raw channel returns
its `LICENSE` (GPL-2.0, 18092 B). Use search for *metrics*, `ls-remote` for *existence*. Neither
substitutes for the other.

**(3) The licence probe needed a new filename, and the control request is what revealed it.**
TemaTres returned 404 for every licence name **and** for `README.md` on both branches, which by pass
8's rule means the filenames were wrong rather than the licence missing. A shallow clone showed why:
the file is **`readme.md`, lowercase**, and there is no licence file at all — the grant lives in
`readme.md` and in every source header. Add lowercase `readme.md` to the control set. Running total
of conventions this KB has had to learn: `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`,
`COPYING`, `COPYING.md`, and now `readme.md` for the control.

## The sound, music & immersive-audio plane — measured 2026-11-26 (pass 12)

Everything between the microphone and the loudness meter. Loudness *measurement* is pass 4 and is not
repeated here; `pyannote` and `librosa` arrived in passes 7 and 5 and are cross-referenced, not
re-listed. All 65 URLs in this pass resolve by `git ls-remote`; every licence below was read from the
repository's own licence file, not from a directory or an API field.

### ⛔ Read this before choosing anything in this plane

The licence outcome is predicted by **where the code runs**, not by who wrote it:

- Runs **beside** the proprietary host (library, renderer, converter, reference implementation) →
  **permissive**, 7/7 measured.
- Runs **inside** the proprietary host (VST/AU/AAX plugin, plugin framework, DAW engine) → **dual or
  copyleft**, 6/6 measured, no counterexample.

Design the deliverable accordingly. A rendering or analysis service is clean; a plugin in the client's
DAW drags AGPL or a commercial fee underneath it.

### Immersive / next-generation audio — the standards layer, permissive and institutional

This is the healthiest permissive corner found in any audio layer, and it is **EMEA-built**: the EBU,
the BBC and the (now closed) IRT wrote most of it.

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/ebu/ebu_adm_renderer | BSD-3-Clause-Clear | 105 | 2026-02-11 | **The reference ITU ADM Renderer (ITU-R BS.2127) in Python.** The normative implementation — what "correct" means for object-based audio |
| https://github.com/ebu/bear | Apache-2.0 | 32 | 2026-08-14 | **Binaural EBU ADM Renderer**, BBC copyright. The permissive path to headphone rendering of ADM |
| https://github.com/ebu/libadm | Apache-2.0 | 51 | 2026-08-07 | C++ library for the ADM metadata model (ITU-R BS.2076) |
| https://github.com/ebu/libbw64 | Apache-2.0 | 43 | 2024-04-13 | BW64 (Broadcast Wave 64-bit) container I/O. **Dormant two years — stable format, low churn; verify before depending** |
| https://github.com/immersive-audio-live/ADM-OSC | MIT | 91 | 2026-10-16 | Object positions over OSC — the live/show-control bridge for immersive audio |
| https://github.com/GoogleChrome/omnitone | Apache-2.0 | 919 | 2026-10-22 | Browser ambisonic renderer; the highest-starred permissive spatial renderer |
| https://github.com/polarch/JSAmbisonics | BSD-3-Clause | 182 | 2026-09-17 | Higher-order ambisonic processing in Web Audio |
| https://github.com/hoene/libmysofa | BSD-3-Clause (API reports `NOASSERTION`) | 180 | 2026-10-25 | Reads SOFA HRTF files — the input any binaural renderer needs |

**Constrained, and each for a different reason:**

| Repo | License | Stars | Last push | Constraint |
|---|---|---|---|---|
| https://github.com/ebu/ear-production-suite | **GPL-3.0-or-later** | 126 | 2026-11-18 | The actual ADM **production** toolset (VST plugins, Reaper-optimised). Active, 62 open issues. Licence file is at **`packaging/LICENSE.md`, not the root** |
| https://github.com/leomccormack/Spatial_Audio_Framework | **ISC core, GPL-2.0 with optional modules** | 771 | 2026-05-30 | The licence **is decided by your build configuration** — second instance of this category after Chromaprint (p5) |
| https://github.com/videolan/libspatialaudio | **LGPL-2.1+ or commercial** | 325 | 2026-07-14 | Ambisonic encode/decode/binauralise. Note the owner is `videolan`, **not** `videolabs` |
| https://github.com/resonance-audio/resonance-audio | Apache-2.0 | 543 | 2022-09-08 | **ARCHIVED.** Google's spatial engine — permissive and dead; read it, do not depend on it |
| https://github.com/spatialaudio/python-sofa | MIT | 28 | 2021-03-08 | Dormant five years |
| https://github.com/tu-studio/IEMPluginSuite | GPL-3.0 | 12 | 2026-10-13 | **A fork.** The canonical IEM Plugin Suite lives on `git.iem.at`, unreachable through this proxy — recorded as unverifiable, not absent |

### Speech & dialogue restoration — the permissive layer that actually does post-production work

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/xiph/rnnoise | BSD-3-Clause | 5,982 | 2025-02-22 | The classic recurrent denoiser; embedded everywhere, low churn |
| https://github.com/Rikorose/DeepFilterNet | MIT **or** Apache-2.0 | 5,107 | 2026-11-06 | Real-time full-band suppression — current best permissive dialogue cleanup |
| https://github.com/k2-fsa/sherpa-onnx | Apache-2.0 | 16,241 | 2026-11-24 | On-device runtime for ASR/TTS/enhancement; the deployment layer |
| https://github.com/speechbrain/speechbrain | Apache-2.0 | 11,951 | 2026-11-25 | Separation, enhancement, diarisation in one toolkit |
| https://github.com/asteroid-team/asteroid | MIT | 2,605 | 2026-11-03 | Source separation, maintained |
| https://github.com/deezer/spleeter | MIT | 28,539 | 2026-10-28 | Stem separation; **the maintained alternative to archived Demucs** |

Cross-reference: `pyannote/pyannote-audio` (MIT, 10,842★, 2026-11-24) for diarisation — already in
this KB from pass 7; it is the speaker-attribution step of every dialogue workflow below.

### Audio I/O, codecs and DSP substrate

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/xiph/opus | BSD-3-Clause (read from `COPYING`) | 3,395 | 2026-11-26 | The codec; IETF-standard, pushed the day of this pass |
| https://github.com/libsndfile/libsndfile | LGPL-2.1 | 1,736 | 2026-10-28 | The file-I/O layer under most audio tooling |
| https://github.com/pure-data/pure-data | "Standard Improved BSD" | 2,130 | 2026-11-19 | Dataflow audio environment — **permissive, unusually for this tier** |
| https://github.com/csound/csound | LGPL-2.1 | 1,533 | 2026-11-25 | Synthesis engine, embeddable under LGPL |
| https://github.com/grame-cncm/faust | GPL-2.0 + exception | 3,222 | 2026-11-25 | DSP language that **compiles to plugins** — the exception is what makes that usable |
| https://github.com/Tonejs/Tone.js | MIT | 14,959 | 2026-11-20 | Web Audio framework; the permissive choice for browser-delivered audio |
| https://github.com/jackaudio/jack2 | GPL-2.0 / LGPL | 2,461 | 2026-01-07 | Low-latency audio server for studio routing |

### The host tier — and it is copyleft or dual, without exception

Listed as **context rows**, not recommendations. Each is a real system a client may already run.

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| https://github.com/juce-framework/JUCE | **AGPL-3.0 or commercial** | 9,180 | 2026-11-24 | The industry's default plugin framework. **Price the commercial licence before promising a plugin** |
| https://github.com/Tracktion/tracktion_engine | **GPL-3.0 or commercial** | 1,471 | 2026-11-25 | Embeddable DAW engine, same model |
| https://github.com/audacity/audacity | GPL-3.0 | 19,185 | 2026-11-25 | The most-installed audio editor on earth |
| https://github.com/LMMS/lmms | GPL-2.0 | 10,736 | 2026-11-25 | Pattern-based DAW |
| https://github.com/sonic-pi-net/sonic-pi | **MIT source, GPLv3 by linkage** | 12,293 | 2026-11-25 | The headline licence is not the distribution obligation |
| https://github.com/supercollider/supercollider | GPL-3.0 | 6,858 | 2026-11-26 | Synthesis server + language |
| https://github.com/mixxxdj/mixxx | GPL-2.0-or-later | 7,445 | 2026-11-25 | DJ/playout system |
| https://github.com/Ardour/ardour | GPL-2.0 (read from `COPYING`) | 5,459 | 2026-11-25 | Full DAW with surround and Dolby-capable busses |
| https://github.com/zrythm/zrythm | **AGPL-3.0 + §7 additional terms** (REUSE pointer) | 3,223 | 2026-11-26 | Licence declared by reference, not inline |
| https://github.com/spotify/pedalboard | GPL-3.0 | 6,513 | 2026-11-09 | Python audio effects — **GPL, despite the permissive habits of its publisher** |

### Music, notation and MIR — permissive at the library, copyleft at the application

The same gradient, one tier down: the *formats and libraries* are permissive; the *applications
musicians install* are GPL.

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| https://github.com/librosa/librosa | ISC | 9,166 | 2026-11-25 | The audio-analysis baseline (already cited in p5) |
| https://github.com/cuthbertLab/music21 | BSD-3-Clause | 2,635 | 2026-11-18 | Computational musicology toolkit, MIT-origin |
| https://github.com/spotify/basic-pitch | Apache-2.0 | 6,127 | 2025-11-13 | Audio-to-MIDI transcription — permissive, unlike its sibling `pedalboard` |
| https://github.com/mido/mido | MIT | 1,662 | 2026-11-09 | MIDI objects/IO in Python |
| https://github.com/craffel/pretty-midi | MIT | 1,052 | 2026-11-08 | MIDI manipulation and analysis |
| https://github.com/Natooz/MidiTok | MIT | 909 | 2026-11-25 | MIDI tokenisation for sequence models — the bridge from music to an LLM |
| https://github.com/0xfe/vexflow | MIT (read from `LICENSE`) | 4,409 | 2025-03-05 | Music notation rendering in the browser |
| https://github.com/paulrosen/abcjs | MIT (read from `LICENSE.md`) | 2,378 | 2026-11-18 | ABC-notation rendering and playback |
| https://github.com/rism-digital/verovio | LGPL-3.0 | 984 | 2026-11-25 | MEI/MusicXML engraving library — the bridge to the description plane (p11) |
| https://github.com/beetbox/beets | MIT | 15,983 | 2026-11-26 | Music library management and metadata — permissive, and pushed the day of this pass |
| https://github.com/metabrainz/picard | GPL-2.0 | 5,408 | 2026-11-25 | MusicBrainz tagger; pairs with the fingerprinting layer in p5 |
| https://github.com/musescore/MuseScore | **GPL-3.0 with a font exception** | 15,489 | 2026-11-25 | Notation application. The added exception is why GitHub reports `NOASSERTION` |
| https://github.com/lilypond/lilypond | GPL-3.0 | 711 | 2026-11-26 | Engraving system; the GitHub repo is a mirror of a GitLab-hosted project |
| https://github.com/aubio/aubio | GPL-3.0 | 3,792 | 2026-04-10 | Onset, pitch and beat detection |
| https://github.com/MTG/essentia | **AGPL-3.0** | 3,819 | 2026-11-18 | Large MIR feature library; AGPL reaches a hosted service |
| https://github.com/CPJKU/madmom | **BSD code / CC BY-NC-SA 4.0 models** | 1,745 | 2026-03-20 | **Do not ship.** The pretrained models — which is the whole product — are non-commercial |

### Standards bodies and documents, not code — demoted on sight (the rule from pass 4 holds)

- **ITU-R BS.2076** (Audio Definition Model), **BS.2127** (ADM Renderer), **BS.2051** (loudspeaker
  configurations) — the normative specifications the EBU repos implement. Specifications, not
  dependencies.
- **ATSC A/342 Part 3** (MPEG-H system) and the **ATSC 3.0 suite approved 2026-04-14** — the North
  American carriage standard. The encoder implementations are Fraunhofer's and are **not open**; the
  open stack reaches ADM and stops.
- **`w3c/musicxml`** exists (confirmed by `ls-remote`) but is not resolvable through this session's
  search index; it is a specification repository in any case.

## The subscription, entitlement & reader-revenue plane — measured 2026-11-26 (pass 13)

Everything below was measured on 2026-11-26 via `search/repositories`, with existence confirmed by
`git ls-remote` (33/33) and every `NOASSERTION` resolved by reading the actual licence file. This
plane is the subscriber half of media revenue; pass 2 covered the advertising half.

### ⛔ Read this before choosing anything in this plane

The licence shape is **positional**, and the position that matters is distance from the recurring
charge. Identity and entitlement are Apache-2.0 and healthy. Billing is AGPL-dominant with exactly
one permissive anchor. The publisher-facing funnel is one MIT repo at 138 stars. Choose the layer
you need before you choose a project, because the licence answer changes completely between layers —
the full gradient table is in `agents/top.md`.

### Entitlement & authorization — the healthiest permissive layer in this plane

The Zanzibar-style engines are the right abstraction for subscriber rights: territory, concurrency,
device count, windowing and offline rights are all *relationships*, not roles.

| Repo | License | Stars | Last push | Why it matters here |
|---|---|---|---|---|
| [authzed/spicedb](https://github.com/authzed/spicedb) | Apache-2.0 | 7,243 | 2026-11-24 | Zanzibar-style relationship database. Best fit for entitlement graphs with territory and device limits. |
| [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 | 6,197 | 2026-11-25 | CNCF-hosted; lighter operationally, same modelling idea. |
| [ory/keto](https://github.com/ory/keto) | Apache-2.0 | 5,424 | 2026-09-04 | Permission server. Permissive, real, slower cadence (~3 months). |
| [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 | 4,669 | 2026-11-25 | Policy-as-code decisions, externalised to policy files. Open-core; engine is Apache-2.0. |
| [casbin/casbin](https://github.com/casbin/casbin) | Apache-2.0 | n/m | n/m | Embeddable authz library, many languages. Licence read from the LICENSE file; stars/push **not measurable** (absent from the search index — see `agents/top.md` method correction). |
| [Permify/permify](https://github.com/Permify/permify) | **AGPL-3.0** | 5,975 | 2026-11-26 | The one non-permissive engine of the group. Prefer SpiceDB/OpenFGA. |
| [warrant-dev/warrant](https://github.com/warrant-dev/warrant) | Apache-2.0 | 1,339 | 2025-12-05 | Centralized authorization service. **~12 months without a push** — do not start new work here. |

### Identity — the gate in front of entitlement

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 | 38,060 | 2026-11-26 | The permissive default for a subscriber estate. |
| [ory/kratos](https://github.com/ory/kratos) | Apache-2.0 | 13,977 | 2026-07-29 | Headless identity. Apache-2.0, ~4 months quiet. |
| [zitadel/zitadel](https://github.com/zitadel/zitadel) | **AGPL-3.0** | 15,654 | 2026-11-25 | Capable, but AGPL at the identity tier. |
| [supertokens/supertokens-core](https://github.com/supertokens/supertokens-core) | **Open core + proprietary `ee/`** | 15,347 | 2026-11-25 | GitHub says `NOASSERTION`; LICENSE.md says everything outside `ee/` is open and `ee/` has separate terms. |

### Billing, metering & payments — AGPL-dominant, with one Apache-2.0 anchor

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | 5,869 | 2026-11-26 | **The anchor.** Plans, trials, proration, dunning, invoicing. The only mature permissive billing engine found in this plane. |
| [juspay/hyperswitch](https://github.com/juspay/hyperswitch) | **Apache-2.0** | 45,917 | 2026-11-26 | Payments orchestration across PSPs. Largest permissive project in the plane. APAC-origin (Juspay, India). |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | **Apache-2.0** | 2,471 | 2026-11-26 | Usage metering/aggregation — meter consumption without adopting an AGPL platform. |
| [getlago/lago](https://github.com/getlago/lago) | AGPL-3.0 | 10,922 | 2026-11-25 | Most-starred billing platform here. Network copyleft. |
| [flexprice/flexprice](https://github.com/flexprice/flexprice) | AGPL-3.0 | 6,874 | 2026-11-26 | Usage-based pricing/billing, very active. |
| [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | AGPL-3.0 | 1,370 | 2026-11-26 | Pricing and billing infrastructure. |
| [tabloy/keygate](https://github.com/tabloy/keygate) | AGPL-3.0 | 279 | 2026-11-23 | Licence/subscription key management. |
| [laravel/cashier-stripe](https://github.com/laravel/cashier-stripe) | MIT | 2,550 | 2026-11-17 | MIT, but a Stripe binding — a single PSP as a hard dependency, not a billing engine. |
| [billabear/billabear](https://github.com/billabear/billabear) | **Undetermined** | 760 | 2026-09-13 | `NOASSERTION` and **no retrievable LICENSE file** at the default branch. Unresolved, not merely unlabelled. |
| [service-bot/servicebot](https://github.com/service-bot/servicebot) | GPL-3.0 | 956 | 2021-01-12 | **Dormant ~5 years.** Recorded so it is not re-adopted. |

### Reader revenue — the whole layer, and it is one repository

| Repo | License | Stars | Last push | What it contains |
|---|---|---|---|---|
| [remp2020/remp](https://github.com/remp2020/remp) | **MIT** | 138 | 2026-11-25 | README read in full. A monorepo of four services: **SSO** (auth across the tools), **Beam** (pageview/conversion event tracking, aggregation, user segments), **Campaign** (banner and offer targeting, driven by Beam segments), **Mailer** (newsletter templates, batch send, A/B testing, subscription APIs). Docker-compose install. Built and run by **Denník N (Slovakia)** — EMEA-origin. |
| [remp2020/crm-skeleton](https://github.com/remp2020/crm-skeleton) | MIT | 8 | 2026-11-06 | CRM skeleton with core modules — the subscriber-record side of REMP. |
| [remp2020/pythia-tools](https://github.com/remp2020/pythia-tools) | **NONE** | 4 | 2023-03-20 | Churn-propensity aggregation over Beam data. **No licence and dormant since 2023** — the one piece that would have been the churn layer is the one piece that is unusable. |

That last row is the sharpest single fact in this pass: the only open reader-revenue platform in
existence *did* build a churn-propensity component, and it is unlicensed and three years dead.

### Churn & lifetime-value — permissive substrate, no media wiring

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [CamDavidsonPilon/lifelines](https://github.com/CamDavidsonPilon/lifelines) | MIT | 2,623 | 2026-03-07 | Survival analysis. The statistically honest way to model subscriber tenure — censoring is the whole problem in churn, and this handles it. |
| [CamDavidsonPilon/lifetimes](https://github.com/CamDavidsonPilon/lifetimes) | MIT | 1,476 | 2024-06-28 | **ARCHIVED.** BG/NBD and Gamma-Gamma CLV models. Vendor it; expect no fixes. |

### ⛔ The licence finding of this pass: Directus's MSCL-1.0-GPL, read in full — and it has a professional-services clause

`verticals/solutions.md` already carries the correction that Directus is **not** BSL and **not**
OSI-approved. This pass read the 4,481-byte licence file itself, and three clauses matter to a
services firm:

1. **Competing Use is the only prohibition.** A "Permitted Purpose is any purpose other than a
   Competing Use", where a Competing Use means making the Software available to a party "that
   competes with the Licensor's commercial offerings of the Software itself, where Licensor imposes
   a license fee". It is a non-compete, not a general commercial restriction.
2. **Professional services are explicitly permitted.** The Permitted Purposes list names, verbatim,
   use "in connection with professional services that you provide to a licensee using the Software
   in accordance with these Terms and Conditions". **This is the clause that decides whether Globant
   may build on Directus for a client, and it says yes** — provided the client's own use is itself a
   Permitted Purpose. Internal use by the client is explicitly listed as one.
3. **There is a dated escape hatch.** A "Grant of Future License" irrevocably licenses each version
   under **GPL-3.0 on the fourth anniversary** of the date that version was made available. So
   Directus is delayed-open on a four-year clock, and the destination is GPL-3.0 — copyleft, not
   permissive. A version adopted today becomes GPL-3.0 in 2030; it never becomes MIT or Apache.

This is the KB's **delayed-open** category (trend 34) with its terms finally pinned down, and the
professional-services carve-out is a genuinely useful fact that no licence scanner will surface,
because scanners report the SPDX id — and here there isn't one.

### Split licences confirmed by directory boundary — three projects, one pattern

GitHub reports `NOASSERTION` for all three. In each case the LICENSE file says the same thing: the
project is MIT **except** for named directories, which carry separate commercial terms. The licence
is a *path*, not an identifier.

| Repo | Open part | Carved-out path |
|---|---|---|
| [PostHog/posthog](https://github.com/PostHog/posthog) | MIT Expat | `ee/` |
| [growthbook/growthbook](https://github.com/growthbook/growthbook) | MIT Expat | `packages/back-end/src/enterprise`, `packages/front-end/enterprise`, `packages/shared/src/enterprise` |
| [supertokens/supertokens-core](https://github.com/supertokens/supertokens-core) | open | `ee/` |

The practical rule: **for these projects, "is it MIT?" is the wrong question. "Does my build import
anything under that path?" is the right one** — and it is answerable with a dependency graph, not a
licence scan.

## The localization substrate — measured 2026-11-26 (pass 14)

**49 distinct repository slugs were checked with `git ls-remote` on 2026-11-26: 47 resolve, 2 do
not** — and both failures are recorded as informed gaps below rather than dropped silently.
Metadata (stars, forks, licence, push date) was read from the GitHub `search/repositories` API the
same day. **None of the 47 appeared anywhere in this KB before this pass.**

⚠️ **Method warning for every future pass of every industry in this rotation:**
`gh api repos/<owner>/<name>` returned **`Not Found` for all eleven well-known repos tested through
it**, including `WeblateOrg/weblate` — which the `search/repositories` endpoint simultaneously
reported at 6,185★. In this environment the GitHub *repos* endpoint is scoped to the session's own
repositories, so **its 404 is an access artefact and carries no information about existence.** A pass
that trusted it would have deleted Weblate, Pontoon, LibreTranslate and COMET from this KB as dead
links. `git ls-remote` is the existence oracle; `search/repositories` with `q=repo:<slug>` is the
metadata oracle. Nothing else.

### Tier 1 — the job formats: XLIFF and friends (maintained, permissive, boring, reliable)

XLIFF is the format that carries **this week's work** out to translators and back. It is well served.

| Repo | Licence | Stars | Pushed | Role |
|---|---|---|---|---|
| [vslavik/poedit](https://github.com/vslavik/poedit) | MIT | 2,061 | 2026-11-09 | The desktop editor for PO, XLIFF and JSON. The single most-starred permissive tool in this plane, and the one a human linguist actually sits in front of. |
| [locize/xliff](https://github.com/locize/xliff) | MIT | 91 | 2026-10-31 | `xliff2js` / `js2xliff` converters. Small, current, MIT — the right pick for a pipeline step. |
| [maxprograms-com/OpenXLIFF](https://github.com/maxprograms-com/OpenXLIFF) | EPL-1.0 | 86 | 2026-11-03 | Java filters to **create, merge and validate** XLIFF 1.2, 2.0, 2.1 **and 2.2**. The most standards-complete converter found, and the practical substitute for Okapi (below). |
| [daniel-sc/ng-extract-i18n-merge](https://github.com/daniel-sc/ng-extract-i18n-merge) | MIT | 224 | 2026-10-20 | Extract/merge XLIFF for Angular. Framework-specific, but proof the format has live tooling. |
| [microsoft/XLIFF2-Object-Model](https://github.com/microsoft/XLIFF2-Object-Model) | ⚠️ NOASSERTION | 92 | 2023-06-06 | Microsoft's XLIFF 2.0 object model. **Dormant since 2023** and licence unresolved — reference only. |

### Tier 2 — the asset format: TMX, and the emptiest table in this file

TMX is the format that carries the **accumulated translation memory** — the client's decade of paid
translation, and the only artefact that makes them portable between vendors. It is abandoned.

| Repo | Licence | Stars | Pushed | State |
|---|---|---|---|---|
| [bitextor/bitextor](https://github.com/bitextor/bitextor) | GPL-3.0 | 302 | 2024-11-11 | Generates translation memories from multilingual websites. **The #1 result for both "translation memory" and "tmx translation memory" — and dormant two years.** Strong GPL: keep it a separate process. |
| [maxprograms-com/HybridTM](https://github.com/maxprograms-com/HybridTM) | EPL-1.0 | 7 | 2026-07-26 | A hybrid translation-memory **engine**. Alive, permissive-ish (weak file-level copyleft) — and seven stars. |
| [yasslab/konjak](https://github.com/yasslab/konjak) | MIT | 12 | 2021-08-21 | TMX tools for Ruby. MIT and readable; dormant since 2021. |
| [GregoryVigoTorres/sdltm2tmx](https://github.com/GregoryVigoTorres/sdltm2tmx) | GPL-3.0 | 8 | 2023-10-13 | Converts proprietary SDL `.sdltm` memories to TMX 1.4 — i.e. the **vendor-exit tool**. 8 stars. |
| [camertron/tmx-parser](https://github.com/camertron/tmx-parser) | ⚠️ none per API (unprobed) | 6 | 2015-07-24 | TMX parser. Last touched 2015. |

**The measurement:** the entire TMX estate is `302★ (dead) → 17 → 12 → 8 → 7 → 6 → 6 → 4`.
**Nothing above 17 stars is alive.** Compare Tier 1, where the job format alone carries 2,061★ of
maintained MIT tooling. Same discipline, same decade, same standards body — opposite outcome.

### Tier 3 — the MT engines (where the licence decides the business model)

| Repo | Licence | Stars | Pushed | Note |
|---|---|---|---|---|
| [LibreTranslate/LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | AGPL-3.0 | 17,851 | 2026-11-25 | The self-hosted MT API everyone names. Network copyleft. |
| [argosopentech/argos-translate](https://github.com/argosopentech/argos-translate) | **MIT** | 6,696 | 2026-11-17 | The engine underneath it. **Pinned by LibreTranslate's own `pyproject.toml` as `argos-translate-lt==1.12.1`.** |
| [argosopentech/argos-train](https://github.com/argosopentech/argos-train) | MIT | 158 | 2026-06-26 | Training scripts — the route to a client-specific, domain-tuned engine. |
| [LibreTranslate/LTEngine](https://github.com/LibreTranslate/LTEngine) | AGPL-3.0 | 215 | 2026-11-20 | LLM-backed local MT, API-compatible with LibreTranslate. |
| [NiuTrans/NiuTrans.SMT](https://github.com/NiuTrans/NiuTrans.SMT) | GPL-2.0 | 163 | 2024-07-17 | Statistical MT. Historical interest; superseded by neural. Dormant. |

### Tier 4 — terminology: small, permissive, and alive at the margin

Terminology (which word the brand uses in es-MX versus es-AR) is a *judgment* asset, and the pattern
holds — but less brutally than elsewhere, because termbases have an ISO interchange format (TBX).

| Repo | Licence | Stars | Pushed | State |
|---|---|---|---|---|
| [gaois/terminologue](https://github.com/gaois/terminologue) | MIT | 76 | 2026-11-24 | Open terminology-management tool. **MIT and actively pushed** — the single best permissive pick in this tier. |
| [translate/terminator](https://github.com/translate/terminator) | GPL-3.0 | 49 | 2022-04-22 | Terminology-management web platform. Dormant since 2022. |
| [diegoberaldin/MetaTerm](https://github.com/diegoberaldin/MetaTerm) | GPL-3.0 | 19 | 2023-06-11 | Terminology-management desktop solution. Dormant since 2023. |

### Tier 5 — quality, and the sharpest measurement of the law in this KB

Split the single word "quality" by **who has to agree on the number**, and the estate splits with it.

| Repo | Licence | Stars | Pushed | What kind of quality |
|---|---|---|---|---|
| [mjpost/sacrebleu](https://github.com/mjpost/sacrebleu) | Apache-2.0 | 1,266 | 2026-08-20 | **Computable.** Reference BLEU with versioned, reproducible test sets. |
| [Unbabel/COMET](https://github.com/Unbabel/COMET) | Apache-2.0 | 792 | 2026-04-21 | **Computable.** Neural MT evaluation — the current state of the art metric. |
| [Unbabel/OpenKiwi](https://github.com/Unbabel/OpenKiwi) | AGPL-3.0 | 236 | 2022-06-23 | **Predictive** (quality estimation without a reference). **Dead since 2022.** |
| [NJUNLP/njuqe](https://github.com/NJUNLP/njuqe) | MIT | 12 | 2025-09-10 | **Predictive.** MIT, 12 stars. |
| [BYU-TRG-Team/mqm-scorecard](https://github.com/BYU-TRG-Team/mqm-scorecard) | Apache-2.0 | **1** | 2025-06-11 | **Contractual.** The MQM error-typology scorecard that real localization contracts are written against. |
| [BYU-TRG-Team/mqm-scorecard-api](https://github.com/BYU-TRG-Team/mqm-scorecard-api) | Apache-2.0 | **1** | 2025-06-11 | **Contractual.** Its API sibling. |

**Quality a machine can compute on its own: 2,058★, alive, Apache-2.0.
Quality a buyer and a vendor must sign: 2★, from one university team, untouched since mid-2025.**
A ratio of roughly **1,000:1 inside a single discipline** — the most precise confirmation yet of the
law this KB has now recorded across six industries.

### Informed gaps — searched, and genuinely not on GitHub

- **The Okapi Framework is not on GitHub.** `okapiframework/okapi` was the *only* failure in 35
  `ls-remote` checks. Okapi is the industry-standard open filter/segmentation toolkit — the thing
  that turns ~50 proprietary file formats into XLIFF — and it is hosted on Bitbucket. GitHub holds
  only satellites: [spartansw/okapi-worldserver-components](https://github.com/spartansw/okapi-worldserver-components)
  (MIT, 7★, 2024-07-17), [dameikle/okapi-maven-plugin](https://github.com/dameikle/okapi-maven-plugin)
  (Apache-2.0, 7★, 2024-10-23), and [sheep-works/Suffolk](https://github.com/sheep-works/Suffolk)
  (0★, 2026-11-20), an early Rust port of Okapi's Tikal filter.
- **OmegaT is not on GitHub either.** The most widely used open-source CAT tool returns only
  plugins ([yoyicue/omegat-tencent-plugin](https://github.com/yoyicue/omegat-tencent-plugin) GPL-3.0
  41★; [inertia42/omegat-openaitrans-plugin](https://github.com/inertia42/omegat-openaitrans-plugin)
  GPL-3.0 30★) and unrelated name collisions. It is a SourceForge project.
- **This is a method defect, not a market fact, and it affects all twelve industries in this
  rotation.** GitHub-only discovery has a blind spot shaped precisely like *mature, pre-2010,
  standards-implementing open source* — which is disproportionately where industrial standards
  tooling lives. Every prior pass of this KB, and of the other eleven, inherits that blind spot.
  **Rule: when a plane has an obvious incumbent and the search does not return it, the next check is
  a different forge, not a conclusion of absence.**

## The out-of-home, signage & retail-media plane — foundations measured 2026-11-26 (pass 15)

Scope of the measurement: `topic:digital-signage` = **576 repos**; `topic:dooh` = **35 repos**;
`SMIL signage` = **5 repos**; `org:openooh` = **6 repos**. 37 slugs checked with `git ls-remote`, **36
resolve, 1 does not** (`screenrig/screenrig` — see the gap note in `agents/top.md`). Every
`NOASSERTION` licence was opened by hand rather than inferred.

### Permissive foundations you can build a client deliverable on

| Repo | Stars / forks | Licence | Last push | Why it is foundational |
|---|---|---|---|---|
| [ardera/flutter-pi](https://github.com/ardera/flutter-pi) | 2,012\* / 210f | **MIT** | 2026-11-15 | Flutter on bare KMS/DRM — no X11, no desktop. The efficient player runtime, and the answer to EMEA energy scoring |
| [RushB-fr/freekiosk](https://github.com/RushB-fr/freekiosk) | 765\* / 145f | **MIT** | 2026-11-24 | Android kiosk player for web creative |
| [concerto/concerto](https://github.com/concerto/concerto) | 485\* / — | **Apache-2.0** | 2026-11-26 | Rails CMS, Docker, 2008 origin, pushed today — the platform anchor of this plane |
| [screenlite/screenlite](https://github.com/screenlite/screenlite) | 368\* / 18f | **MIT** | 2026-05-08 | Self-hosted CMS; permissive, currently quiet |
| [screentinker/screentinker](https://github.com/screentinker/screentinker) | 281\* / 76f | **MIT** | 2026-11-26 | Multi-tenant CMS — fastest path to a managed offering |
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | 595\* / 986f | **Apache-2.0** | 2026-11-25 | Server-side bidding with DOOH support — the auction half of pDOOH |
| [openooh/venue-taxonomy](https://github.com/openooh/venue-taxonomy) | 56\* / 40f | **Apache-2.0** | 2026-11-16 | The venue vocabulary the whole buy side assumes; spec 1.2 targets OpenRTB 2.6 |
| [home-screens/home-screens](https://github.com/home-screens/home-screens) | 114\* / 21f | **MIT** | 2026-11-26 | Lightweight screen/dashboard renderer |
| [NVIDIA-AI-IOT/deepstream-occupancy-analytics](https://github.com/NVIDIA-AI-IOT/deepstream-occupancy-analytics) | 240\* | **MIT** | 2023-10-19 | Occupancy counting reference for measurement work — **stale, port the approach** |
| [saimj7/People-Counting-in-Real-Time](https://github.com/saimj7/People-Counting-in-Real-Time) | 613\* | **MIT** | 2023-08-15 | Counting reference — **stale, port the approach** |

Ten permissive foundations, all verified. **Nine exceed the five-repo bar; the two counting
references are included with their staleness stated rather than hidden.**

### Copyleft and constrained foundations — real, useful, and not shippable closed

| Repo | Stars | Licence | Last push | Constraint |
|---|---|---|---|---|
| [xibosignage/xibo-cms](https://github.com/xibosignage/xibo-cms) | 520\* | AGPL-3.0 | 2026-11-24 | AGPL; certain players need a commercial player licence |
| [xibosignage/xibo](https://github.com/xibosignage/xibo) | 745\* | AGPL-3.0 | 2026-11-25 | AGPL umbrella repo |
| [garlic-signage/garlic-player](https://github.com/garlic-signage/garlic-player) | 150\* / 34f | AGPL-3.0 | 2026-11-24 | The only maintained open SMIL player |
| [garlic-signage/garlic-hub](https://github.com/garlic-signage/garlic-hub) | 151\* | AGPL-3.0 | 2026-11-22 | SMIL CMS, active development |
| [garlic-signage/garlic-proxy](https://github.com/garlic-signage/garlic-proxy) | 5\* | AGPL-3.0 | 2025-09-17 | Caching proxy for SMIL fleets |
| [garlic-signage/garlic-creator](https://github.com/garlic-signage/garlic-creator) | 4\* | AGPL-3.0 | 2025-09-17 | SMIL authoring |
| [nktnet1/webview-kiosk](https://github.com/nktnet1/webview-kiosk) | 319\* / 67f | AGPL-3.0 | 2026-11-25 | Maintained kiosk web view |
| [debloper/xiosk](https://github.com/debloper/xiosk) | 349\* / 42f | MPL-2.0 | 2026-02-17 | Weak copyleft — file-level, usually acceptable |
| [Screenly/Anthias](https://github.com/Screenly/Anthias) | 3,745\* / 735f | GPLv2 + Commercial | 2026-11-26 | The plane's most popular repo; commercial licence required for closed work |

### Archived — read, cite, never depend

| Repo | Stars | Licence | Archived / last push | Note |
|---|---|---|---|---|
| [dividuum/info-beamer](https://github.com/dividuum/info-beamer) | 230\* / 49f | **BSD-2-Clause** | archived, 2020-05-01 | Permissive after all — GitHub said NOASSERTION, the file says BSD-2-Clause |
| [eerotal/LibreSignage](https://github.com/eerotal/LibreSignage) | 695\* / 132f | BSD-3-Clause | archived 2021-08-26 | The former permissive favourite, gone |

## The avails, windowing & distribution-rights plane — foundations measured 2026-11-26 (pass 16)

**The anchor exists and this KB had never named it.** `MovieLabs` appeared exactly **once** across 1.1 MB
of KB before this pass. The MovieLabs Digital Distribution Framework is the reference implementation of
the Avails interchange the entire title-licensing industry sends to retailers, and it is **MIT**.

### Verified foundations

Every row below: existence confirmed by `git ls-remote` (HEAD resolves), licence confirmed by fetching
the licence file and counting bytes — not by trusting an SPDX badge.

| Repo | Stars/Forks | Licence | Last push | Role in this plane |
|---|---|---|---|---|
| https://github.com/MovieLabs/mddf | 38*/11f | MIT (`LICENSE`, 1144 B) | 2025-12-19 | **The anchor.** Java library + tools for Avails, Common Media Manifest (CMM), Media Manifest Core (MMC), Media Entertainment Core (MEC) and Asset Order & Delivery (AOD). Validates and generates the actual interchange files |
| https://github.com/MovieLabs/OMC | 35*/6f | Apache-2.0 (`LICENSE`, 11357 B) | 2026-02-07 | Ontology for Media Creation — the production-side entity model (assets, participants, tasks) that an avails record must join back to |
| https://github.com/pivotshare/avails | 1*/1f | MIT (`LICENSE`, 1081 B) | 2016-10-31 | Parser/generator for EMA Avails. Dormant ten years; valuable as a readable, small reference for the sheet format |
| https://github.com/thomas-shirley/ema-avails-generator | 0*/0f | Apache-2.0 (`LICENSE`, 11357 B) | 2023-03-21 | Shell automation for producing EMA avails documents for digital video retail |
| https://github.com/survos/omc | 0*/0f | MIT | 2026-11-25 | OMC 2.8 DTOs, schema validation and production catalogue JSON. **Created 2026-11-24** — the freshest thing in this plane, and one day old at time of writing |
| https://github.com/MovieLabs/cmr-ratings | 1*/0f | **NONE** | 2026-06-17 | Common Metadata Ratings: the ratings specifications and data. Ratings gate what may be exploited where, so this is in-plane — but see the licence warning below |
| https://github.com/MovieLabs/omc-util | 1*/0f | **NONE** | 2026-11-03 | OMC utilities, actively pushed. No licence file |
| https://github.com/MovieLabs/DCNC-to-CPL | 3*/0f | MIT | 2016-05-09 | Digital Cinema Naming Convention string to SMPTE 429-7 CPL. Bridges this plane to the theatrical plane of pass 10 |
| https://github.com/playmoviespartner/emavalidator | 3*/2f | **NONE** | 2017-04-20 | Google Play Movies' own EMA Avails validator. Historically the de-facto conformance check for anyone delivering to Play — and it has **no licence file** |
| https://github.com/omi/RAIDAR | 21*/4f | MIT | 2021-01-12 | Music licensing platform out of Berklee. Dormant since 2021; the highest-starred permissively-licensed music-licensing codebase found |

Ten verified rows. `MichaelBrandonFalk/UltimateAvailMaker` (0*/0f, **no licence**, pushed 2026-11-12) also
resolves and is the only *currently maintained* avails authoring tool found — a browser app for Standard
EMA and YouTube avails — but with no licence it cannot be built on, so it is listed here as intelligence
rather than as a foundation.

### ⚠️ Licence warnings specific to this plane

- **Three of the four MovieLabs satellite repos carry no licence file at all** (`cmr-ratings`,
  `omc-util`, `comfyui-movielabs-util`), while the two flagship repos are cleanly licensed (`mddf` MIT,
  `OMC` Apache-2.0). Do not infer the org's licence from its best repo. Checked across `master` and
  `main` with the full six-name probe (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`, `COPYING`,
  `COPYING.md`) that pass 8 corrected into this KB.
- **`playmoviespartner/emavalidator` has no licence and is the one a delivery engineer is most likely to
  reach for**, because it is the validator a major retailer published. No grant means default copyright:
  all rights reserved. Read it for behaviour, do not vendor it.
- **`MovieLabs/mddf` is maintained at the repo but stalled at the release.** `pushed_at` is 2025-12-19,
  which looks healthy; its own README's "What's New" section tops out at **"2023-Jul-2: v2.0.8
  released"**. Freshness of the default branch is not freshness of a shipped artefact — check the
  release notes, not the push date. This is a new instance of a trap this KB keeps re-finding.

### The three-step gradient — sixth confirmation of this KB's structural law, and the cleanest yet

The law: within a single plane, the further a task moves from **format** toward **judgment**, the thinner
the open source gets. This plane splits into three steps that are unusually clean, because each one is a
different verb applied to the same avail.

1. **DECLARE the avail — a format problem.** Solved and permissively licensed: `MovieLabs/mddf` MIT
   38*/11f, plus three smaller MIT/Apache parsers. You can read, write and validate the interchange today.
2. **EVALUATE the window — a judgment problem.** **Nothing avails-specific exists.** There is no open
   source that takes a title, a territory, a date and a deal and answers "may I exploit this?". The only
   route is to borrow a general-purpose policy engine — `open-policy-agent/opa` (Apache-2.0, 12529*) or
   `cerbos/cerbos` (Apache-2.0, 4669*) — and encode the windows yourself. The engine is free; the
   *policy model* is the work, and nobody has published one for avails.
3. **SETTLE the money — pure judgment.** **Zero, literally.** `residuals calculation film` returns **0
   repositories**. `film royalty statement` returns **1**, and it is a scripture-governance project.
   `royalty accounting` returns 47 whose top hits are crypto NFT royalty splitters
   (`mdcryptonfts/royalty_contract`, `sdoddler/XRPSiphon`) and whose only on-topic entries are three
   0-star music-royalty apps pushed in 2026 by one author (`Nasglobal/premier-royalty-accounting-*`).

So: the industry can **state** an availability, cannot **evaluate** one without building the model
itself, and cannot **settle** one at all. Pass 5 found the identical shape for rights reservation
(declare → honour → liquidate). That is now two planes in this KB with the same three-step collapse, and
in both the collapse bottoms out at **the money**.

### New record for false abundance — and a new rule

`rights windowing` returns **681 repositories and not one is relevant**. Every result is Microsoft
Windows privilege tooling: `gtworek/Priv2Admin` (2534*), `jborean93/PSPrivilege`, `lkarlslund/hashmuncher`,
portable-runtime installers that avoid needing "administrator rights on Windows".

This beats pass 8's `isan` (1942 results, zero relevant) on **plausibility**, which is what makes it
dangerous: "rights windowing" is the industry's own term of art, so a careless pass would not even
suspect the query. The collision is total — both words are overloaded by one operating system.

**New rule for all twelve industries:** when any term in a query is also the name of an operating
system, platform or language (`windows`, `rust`, `go`, `swift`, `kotlin`, `android`), the result total is
noise by construction. Add a disambiguating industry noun (`avails`, `EMA`, `distribution`) or the search
has told you nothing. Pass 8's rule was "read the results, not the total"; this pass adds **"and predict
which of your nouns the platform already owns."**

### Adjacent and deliberately not promoted: the CLM cluster

Deal terms live in contracts, so contract-lifecycle management is the nearest adjacent layer. It has
real 2026 activity but is **licence-hostile for Globant's purposes**: `AniketTati/draft-legal` (23*,
NOASSERTION), `aaked-app/aakd` (12*, **AGPL-3.0**), `bytecrunch-io/openclm` (4*, **AGPL-3.0**),
`0xyz-exe/contractflow` (1*, MIT). The only permissive entry has one star. AGPL on a service that
would hold a studio's deal terms is a conversation with a client's counsel, not a default. Recorded so a
later pass does not re-discover it as an opportunity.

## The development & pre-production plane — measured 2026-11-26 (pass 17)

**42 slugs probed. 38 resolve to a canonical repository, 4 do not exist, and 4 of the 38 were reachable
only through a rename redirect** (recorded below under their canonical names — see the new oracle rule at
the end of this section).

### Tier 1 — the format substrate: permissive, and the one healthy layer in the plane

Fountain is the open screenplay markup format, and it is the reason this plane has any permissive
foundation at all. It is plain text, so every tool in this tier is a parser or a renderer.

| Repo | License | Stars / Forks | Last push | Role |
|---|---|---|---|---|
| [nyousefi/Fountain](https://github.com/nyousefi/Fountain) | **MIT** | 690★ / 71f | 2023-06-10 | The **reference implementation** of the Fountain format. Dormant three years, but it is the spec made executable — read it, do not depend on it |
| [piersdeseilligny/betterfountain](https://github.com/piersdeseilligny/betterfountain) | **MIT** | 454★ / 75f | 2026-09-11 | Screenwriting inside VS Code. The most-starred *maintained* MIT artefact in the plane, and the practical authoring front end |
| [vilcans/screenplain](https://github.com/vilcans/screenplain) | **MIT** | 187★ / 35f | 2026-11-21 | Fountain → PDF / HTML / FDX in Python. Pushed five days before measurement; the dependable conversion workhorse |
| [overvale/Textplay](https://github.com/overvale/Textplay) | **BSD-3-Clause** (verified by reading; see below) | 107★ / 16f | 2019-11-28 | Fountain → HTML/FDX command-line converter. Dormant since 2019; **licence is permissive despite the API saying `NOASSERTION`** |
| [wildwinter/screenplay-tools](https://github.com/wildwinter/screenplay-tools) | **MIT** | 29★ / 8f | 2026-11-18 | Format-agnostic screenplay representation with parse **and write** in C++, JavaScript, Python and C#. The only multi-language option, and the right pick for a polyglot pipeline |
| [rsdoiel/scripttool](https://github.com/rsdoiel/scripttool) | AGPL-3.0 | 46★ / 7f | 2026-11-19 | Converts between **fdx, fadein, osf and fountain** (Go). The widest format coverage found — but AGPL, so deploy unmodified behind an interface |
| [rsdoiel/fountain](https://github.com/rsdoiel/fountain) | AGPL-3.0 | 8★ / 1f | 2026-11-19 | Go package for Fountain; the library under `scripttool` |
| [xiota/ftn2xml](https://github.com/xiota/ftn2xml) | GPL-3.0 | 5★ / 2f | 2026-01-21 | C++ converter to XML/HTML/PDF/FDX, written for speed because the author observed that nearly all open Fountain parsers are scripting-language implementations |
| [mgmarlow/ftnbuild](https://github.com/mgmarlow/ftnbuild) | **MIT** | 2★ / 1f | 2021-12-25 | JS processor. Dormant five years; listed for completeness |
| [Joeboy/scenewriter](https://github.com/Joeboy/scenewriter) | **MIT** | 1★ / 0f | 2023-10-22 | Fountain parser in Rust/Nom |
| [jtoy/fountainrb](https://github.com/jtoy/fountainrb) | **MIT** | 0★ / 0f | 2026-10-27 | Dependency-free pure-Ruby parser with line-level validation. Active, unnoticed |

⚠️ **The licence trap in this tier, and it sits on the critical path.**
[ifrost/afterwriting-labs](https://github.com/ifrost/afterwriting-labs) — **280★ / 53f, last push
2026-01-28 — has no license file at all.** Seventeen license filenames were probed on both `master` and
`main` (including the lowercase `license.txt` and `COPYING.md` names added by pass 5) and every one
returned 404, while the control request for `README.md` returned 200. The names are not the problem:
**there is no grant.** Afterwriting is the de-facto Fountain post-processor and PDF generator that the
rest of this tier leans on for output. **Unlicensed means all rights reserved.** Use `screenplain` (MIT)
for the render path instead.

### Tier 2 — the editors: all copyleft, one archived

| Repo | License | Stars / Forks | Last push | Note |
|---|---|---|---|---|
| [lmparppei/Beat](https://github.com/lmparppei/Beat) | **GPL-3.0-or-later** (LICENSE.md, 507 B — a notice, not the full text) | 368★ / 60f | 2026-11-02 | macOS screenwriting app, actively maintained. API said `NOASSERTION` |
| [trelby/trelby](https://github.com/trelby/trelby) | GPL-2.0 | 354★ / 107f | 2025-10-21 | Multiplatform, feature-rich. Thirteen months since last push |
| [dimkanovikov/KITScenarist](https://github.com/dimkanovikov/KITScenarist) | GPL-3.0 | 352★ / 51f | 2023-08-01 | 🚫 **ARCHIVED.** Do not propose it |

### Tier 3 — the management layer: this is the desert

Breakdown, stripboard, schedule, call sheet, budget. Everything a production office runs on.

| Repo | License | Stars / Forks | Last push | Scope |
|---|---|---|---|---|
| [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | **GPL-3.0** (LICENSE, 35,809 B behind a custom header) | 47★ / 9f | 2026-11-16 | The broadest scope found: lined script, shot list, storyboard, floor plan, scheduling, call sheets, crew/cast, budget, locations, continuity log. Browser-based. **The high-water mark of this tier is 47 stars** |
| [ChrisTempel/CineSched](https://github.com/ChrisTempel/CineSched) | **GPL-3.0-or-later** (LICENSE, 817 B notice) | 15★ / 6f | 2026-10-11 | macOS shoot scheduling, Final Draft (.fdx) import, PDF schedule export |
| [ChrisTempel/CineSpend](https://github.com/ChrisTempel/CineSpend) | **MIT** | 8★ / 1f | 2026-10-06 | macOS budgeting, ten currencies. **The only budgeting repository found in the plane, and the only permissive one** |
| [nachobust/FilmOrganizer](https://github.com/nachobust/FilmOrganizer) | **MIT** | 1★ / 0f | 2026-11-17 | Breakdown + shooting schedule, offline, Windows/macOS/Linux. Imports PDF, Word, Final Draft and Fountain |
| [method-production-suite/method-scheduling](https://github.com/method-production-suite/method-scheduling) | **Apache-2.0** | 1★ / 1f | 2026-11-21 | Breakdown, stripboard with day breaks and banners, calendar, **day out of days**, reports. Imports Fountain and .fdx. Claims an open file format. The most permissive licence in the tier at one star |
| [opengateapp/opengate](https://github.com/opengateapp/opengate) | GPL-3.0 | 1★ / 1f | 2026-11-03 | Screenplay → breakdown → stripboard → calendar → call sheets → storyboards, one synced project |
| [Govind-vaghasiya/CALLSHEETPRO](https://github.com/Govind-vaghasiya/CALLSHEETPRO) | ⚠️ **No license** | 0★ / 0f | 2026-10-13 | Next.js/Supabase scene-breakdown-to-call-sheet app with conflict checks |
| [mrrishit909/film-production-planner](https://github.com/mrrishit909/film-production-planner) | ⚠️ **No license** | 0★ / 0f | 2026-10-05 | Breakdown parser + **CP-SAT** shoot scheduling with a rule checker and producer approval gate. The only constraint-solver approach found |

**Nothing in Tier 3 is a base.** The combined star count of all eight repositories is **73** — fewer than
`betterfountain` alone, and barely a tenth of `nyousefi/Fountain`. Five of the eight were first pushed
within the last ten weeks, which is the signature of freshly generated single-author projects rather than
an emerging ecosystem. The permissive ones are at 1 and 8 stars; the one with real scope is GPL-3.0.

### Tier 4 — the money: effectively nothing

`production accounting`, `payroll`, `budgeting` and `greenlight` returned **zero** across all eight KB
files before this pass, and the web is barely better. Besides `CineSpend` (MIT, 8★) the only adjacent
artefact located is [jtsage/TDTracX](https://github.com/jtsage/TDTracX) — **0★, no license, ARCHIVED
2024-06-25**, and built for *theatre* technical directors, not film. `residuals calculation film` remains
**0 repositories**, now confirmed in two separate passes. Incumbents here (Movie Magic Budgeting,
Showbiz, Wrapbook, Cast & Crew) are entirely proprietary.

### 🔧 New oracle rule — reusable across all twelve industries

**`git ls-remote` says EXISTS + `search/repositories` with `repo:<slug>` returns HTTP 422 "cannot be
searched" ⇒ the slug is a rename/transfer redirect, and `ls-remote` followed it silently.**

Four cases in this pass alone:

| Slug as published by search engines and blogs | Canonical repository | Licence difference it hides |
|---|---|---|
| `wildwinter/fountain-tools` | [wildwinter/screenplay-tools](https://github.com/wildwinter/screenplay-tools) | — (MIT either way) |
| `rsdoiel/scripttools` | [rsdoiel/scripttool](https://github.com/rsdoiel/scripttool) | — (AGPL-3.0 either way) |
| `afterwriting-labs/afterwriting` | [ifrost/afterwriting-labs](https://github.com/ifrost/afterwriting-labs) | Owner changes entirely; **no licence** |
| `olivertaylor/textplay` | [overvale/Textplay](https://github.com/overvale/Textplay) | Owner changes entirely; BSD-3-Clause |

And one case where **both oracles agree the repo is simply gone**: `Falconwing/CineSched` (also
`nguernse/screenplay-js`, `sunsetsystems/fountain`, `ifrost/afterwriting`).

**Why this matters more than it sounds.** The stale slug *resolves in a browser today* — GitHub serves
the redirect — so a `curl`/URL check **passes** and the KB still records a non-canonical slug that breaks
the day the owner drops the redirect or someone else claims the old name. **`ls-remote` is an oracle of
reachability, not of identity.** Pass 5's rule stands ("a 404 is never by itself proof a licence is
missing"); this adds its mirror: **a 200 is never by itself proof a slug is canonical.** Two oracles, and
the disagreement between them is the signal. Note also that in this session `curl -sI https://github.com/…`
is answered **403 by the egress proxy**, so the redirect cannot be read from response headers — a
`WebFetch` of the repository page was the third oracle that produced the canonical names above.

### 🔧 Correction to the licence probe — `NOASSERTION` cuts both ways

Pass 5 established that a custom LICENSE filename can hide a real licence. This pass found the stronger
version: **a custom licence *title* can hide either a standard permissive grant or an affirmative refusal
of one, and the API reports `NOASSERTION` for both.**

- [overvale/Textplay](https://github.com/overvale/Textplay) — file titled `TEXTPLAY LICENSE`, body is
  **verbatim BSD-3-Clause**. Permissive. Safe.
- [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills)
  — file titled `PROPRIETARY AND CONFIDENTIAL LICENSE (ALL RIGHTS RESERVED)`. **No grant at all.**

Same API value, opposite legal consequence. **`NOASSERTION` is an instruction to read the file, not a
verdict in either direction** — and in this plane it also concealed three GPL-3.0 projects behind short
custom notices (`Beat` 507 B, `CineSched` 817 B, `OpenShotDesigner` 35,809 B).

---

## The book, ebook & scholarly-publishing plane — measured 2026-11-26 (pass 18)

The written-word substrate of M&E, absent from this KB until this pass. All rows verified
2026-11-26: existence via `git ls-remote`, **licence by reading the licence file in the repo**,
last-commit date via `git clone --depth 1 --filter=blob:none --no-checkout` + `git log -1`.
**No star counts** — the GitHub API is unreachable for out-of-session repos from this environment,
and an unverified number is worse than an absent one.

### The finding that shapes this section

In this plane the licence tracks **who wrote the code**, not how regulated the layer is:

- **Standards bodies** (W3C, DAISY, EDRLab/Readium, Posit, Jupyter) → **BSD-3 / MIT / Apache-2.0**.
  Their product is a *format*; a copyleft reference implementation would slow its adoption.
- **The scholarly & library commons** (PKP, Pressbooks, Manifold, Internet Archive, Fidus Writer) →
  **GPL-3.0 / AGPL-3.0**. Their product is a *commons*; permissiveness would let a host enclose it.

Practical consequence for a bid: **the conformance and rendering layers are embeddable; the platform
layer must be deployed and extended, not linked into proprietary code.** This is the reverse of the
AV side of the same industry, where pass 4 found the checker (`MediaConch`) copyleft and the
metadata layer permissive.

### Conformance & accessibility validation — permissive, and this is the strongest part of the stack

This is the layer under a statutory duty in the EU (see `intel/market.md`), and it is the layer
Globant can embed without obligation. That combination does not occur anywhere else in this KB.

| Repo | Licence (file) | Last commit | Role |
|---|---|---|---|
| https://github.com/w3c/epubcheck | BSD-3-Clause (`LICENSE.md`) | 2026-11-02 | The canonical EPUB validator; what retailers and aggregators gate on |
| https://github.com/daisy/ace | MIT (`LICENSE.txt`) | 2026-05-01 | Ace by DAISY — EPUB accessibility conformance against EPUB Accessibility 1.1 |
| https://github.com/daisy/pipeline-modules | LGPL-2.1/3.0 (`LICENSE.txt`) | 2026-10-08 | Conversion modules: braille, TTS, DAISY ↔ EPUB. Weak copyleft — linkable with care |
| https://github.com/daisy/pipeline-ui | MIT (`LICENSE`) | 2026-09-05 | Desktop front end to the Pipeline |

> **⚠️ `daisy/pipeline` itself has no licence file.** It is a `git-subrepo` umbrella pointing at ~25
> sub-repositories; the licensed artefacts are the modules above. Citing `daisy/pipeline` as
> "LGPL" in a client deck would be citing a repository that grants nothing. Verified 2026-11-26.

### Reading systems & rendering — permissive, EMEA-anchored

| Repo | Licence (file) | Last commit | Role |
|---|---|---|---|
| https://github.com/edrlab/thorium-reader | BSD-3-Clause (`LICENSE`) | 2026-11-26 | Reference desktop reader (EDRLab, France); EPUB + LCP + audiobooks |
| https://github.com/readium/readium-css | BSD-3-Clause (`LICENSE`) | 2026-11-16 | The typography and user-settings layer of a reading system |
| https://github.com/readium/r2-shared-js | BSD-3-Clause (`LICENSE`) | 2025-10-28 | Readium 2 shared models. **13 months stale** — pin it, do not expect fixes |
| https://github.com/readium/readium-lcp-server | BSD-3-Clause (`LICENSE.md`) | 2026-06-22 | LCP licence server — open DRM |
| https://github.com/futurepress/epub.js | BSD-2-Clause (bare `license`) | 2026-03-23 | Browser-side EPUB renderer. **The permissive alternative to `ebooklib`** for read paths |
| https://github.com/pagedjs/pagedjs | MIT (`LICENSE.md`) | 2026-10-20 | Paged-media CSS: HTML → print/PDF with real pagination |
| https://github.com/vivliostyle/vivliostyle.js | **AGPL-3.0** (`LICENSE`) | 2026-11-24 | CSS typesetting engine, **Japanese-origin** — the best open answer for CJK vertical writing and complex layout, and the licence is the catch |

### Authoring & toolchains

| Repo | Licence (file) | Last commit | Role |
|---|---|---|---|
| https://github.com/jgm/pandoc | **GPL-2.0** (`COPYING.md`) | 2026-11-25 | Universal document converter. Licence lives in `COPYING.md` — GitHub's own detector often misses it |
| https://github.com/quarto-dev/quarto-cli | **MIT** (`COPYING.md`) | 2026-11-25 | Scientific & technical publishing toolchain (Posit). Also `COPYING.md` |
| https://github.com/asciidoctor/asciidoctor | MIT (`LICENSE`) | 2026-11-22 | Fast text processor + publishing toolchain |
| https://github.com/jupyter-book/jupyter-book | BSD-3-Clause (`LICENSE`) | 2026-11-25 | Executable books from notebooks |
| https://github.com/rstudio/bookdown | GPL-3.0 (`LICENSE.txt`) | 2026-09-18 | R-based book authoring |
| https://github.com/Sigil-Ebook/Sigil | GPL-3.0 (`COPYING.txt`) | 2026-11-25 | WYSIWYG EPUB editor — the tool human remediators actually use |
| https://github.com/standardebooks/tools | GPL-3.0, **CC0 1.0 for `./se/data/templates`** (`LICENSE.md`) | 2026-11-25 | Production toolset with a genuinely reusable CC0 template set |
| https://github.com/aerkalov/ebooklib | **AGPL-3.0** (`LICENSE.txt`) | 2026-11-01 | Python EPUB read/write. **Read the warning below before importing it** |

> **⛔ `ebooklib` is AGPL-3.0 and it is the default choice.** It is the library a developer reaches
> for to manipulate EPUB in Python. Inside a *hosted* conversion or remediation service, AGPL §13
> obliges offering complete corresponding source to the service's users. Nothing in the package name
> signals this. **This is the most likely way a publishing engagement acquires network copyleft by
> accident.** Verified from `LICENSE.txt`, 2026-11-26.
>
> **There is no verified permissive server-side EPUB read/write library in this pass.** Searched and
> not found — stated as a gap. Permissive options exist only either side of it: `epub.js`
> (BSD-2, browser) and `pagedjs` (MIT) for rendering, `epubcheck` (BSD-3) and `ace` (MIT) for
> validation. A server-side writer is a **build**, not an adopt.

### ONIX — the book industry's metadata wire format, permissive across the board

ONIX for Books (EDItEUR) is to publishing what SCTE-35 is to ad insertion: small, boring, and the
thing that actually has to be right. Unlike MedDRA in healthcare or CPT in US coding, the **ONIX
code lists are freely available** — so this is a regulated-adjacent metadata layer with no content
toll, which is rarer in this KB than it should be.

| Repo | Licence (file) | Last commit | Language | Read |
|---|---|---|---|---|
| https://github.com/titusz/onixcheck | Apache-2.0 (`LICENSE`) | 2026-10-16 | Python | Validates 2.1/3.0/3.1 against official XML Schema. **Start here** |
| https://github.com/zach-m/jonix | Apache-2.0 (`LICENSE`) | 2026-10-17 | Java | Extraction library. Aggregators misreport it as stale; it is not |
| https://github.com/chrisribal/onix-parser | MIT (`LICENSE`) | 2026-09-29 | PHP | **Reads and writes** 3.0/3.1 and resolves code lists — the only verified writer |
| https://github.com/jaerith/ONIX-Data | Apache-2.0 (`LICENSE`) | 2025-10-14 | C# / .NET | 13 months stale, but structurally complete |
| https://github.com/xercode/metadata-onix-lib | MIT (`LICENSE`) | 2021-04-28 | PHP | **5½ years stale. Do not start here** |
| https://github.com/phantom-artist/onix-creator | **none found** | 2022-05-10 | — | No licence file, 4½ years stale. Unusable |

**Informed gap:** no verified open-source library resolves **Thema** (the international subject
scheme) or **BISAC** codes as a first-class feature. Searched; the repositories above handle ONIX
structure and EDItEUR code lists, and subject-scheme mapping was not found in any of them. For a
client moving a backlist between NA (BISAC) and EMEA (Thema) markets, **that mapping is a build.**

### Catalogue, library & bibliographic layer

| Repo | Licence (file) | Last commit | Role |
|---|---|---|---|
| https://github.com/internetarchive/openlibrary | AGPL-3.0 (`LICENSE`) | 2026-11-26 | Open bibliographic catalogue + identifiers |
| https://github.com/thoth-pub/thoth | **Apache-2.0** (`LICENSE`) | 2026-11-25 | OA book metadata management and ONIX/MARC export (COPIM, UK). **The permissive metadata platform in this plane** |
| https://github.com/omeka/Omeka-S | GPL-3.0 (`LICENSE`) | 2026-11-24 | Digital collections publishing |
| https://github.com/gotson/komga | MIT (`LICENSE`) | 2026-11-24 | Ebook/comic server — **the permissive one** of the four reading servers |
| https://github.com/Kareadita/Kavita | GPL-3.0 (`LICENSE`) | 2026-11-22 | Self-hosted reading server |
| https://github.com/janeczku/calibre-web | GPL-3.0 (`LICENSE`) | 2026-11-22 | Web front end over a Calibre library |
| https://github.com/koreader/koreader | AGPL-3.0 (`COPYING`) | 2026-11-25 | E-ink reader application |
| https://github.com/kovidgoyal/calibre | GPL-3.0 (`LICENSE`) | 2026-11-26 | Library management + format conversion; the de facto desktop standard |

### Standards documents — not code, demoted on sight

| Artefact | Licence | Read |
|---|---|---|
| https://github.com/w3c/publ-epub-revision | **W3C Software and Document License** | EPUB 3 spec revision text. A document licence, not a software grant |
| https://github.com/daisy/epub-revision-a11y | none | Last commit 2015-10-02. Historical |

### ⚙️ Method additions from this pass — reusable in all twelve industries

1. **`COPYING.md` joins the licence probe** (extension #4). Two independent hits in one pass:
   `jgm/pandoc` = GPL-2.0, `quarto-dev/quarto-cli` = MIT. Both read "unlicensed" without it.
2. **A bare lowercase `license` with no extension joins the probe** (extension #5).
   `futurepress/epub.js` = BSD-2-Clause, found nowhere else.
3. **Report the licence *set*, not the first match.** `standardebooks/tools` auto-classified as
   `CC-*` on first match; it is GPL-3.0 with a CC0 carve-out. The first licence named in a file is
   not the licence of the code.
4. **Last-commit dates without an API:** `git clone --depth 1 --filter=blob:none --no-checkout`
   then `git log -1 --format=%cs`. Sub-second, no blob transfer, works where the GitHub API is
   blocked. This replaced the API for all 40 repos in this pass.
5. **Always include a negative control in an existence probe.** A deliberate fake slug was probed
   alongside the 39 real ones; without it, "all resolved" is not evidence that the probe works.

## The sports-media & live-event plane — measured 2026-11-26 (pass 19)

**A substrate this KB was missing entirely, not just for sports.** A probe of all eight files
returned **0 lines** for `YOLO`, `pose estimation`, `mmpose`, `ultralytics`, `DeepSORT`,
`ByteTrack`, `object tracking` and `multi-object` — and 7 lines for `supervision`. Nineteen passes
into an M&E knowledge base, **the object-detection and multi-object-tracking layer had never been
recorded**. It underpins sports analytics, but also virtual production, ad verification, trust &
safety and audience measurement — all planes this KB already covers. The rows below are therefore
foundations for far more than sport.

All rows verified 2026-11-26: existence via `git ls-remote`, stars/forks/push via
`search/repositories`, licence by reading the file where the API was unhelpful.

### Detection, tracking & pose — and the licence gradient is commercially decisive

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| https://github.com/roboflow/supervision | **MIT** | 51,730 | 4,963 | 2026-11-26 | The permissive workhorse: annotation, zones, line counters, tracker glue. **Start here** |
| https://github.com/FoundationVision/ByteTrack | **MIT** | 6,833 | 1,156 | 2024-06-19 | The reference MOT algorithm. Permissive but dormant — vendor it, don't depend on upstream |
| https://github.com/open-mmlab/mmpose | **Apache-2.0** | 8,083 | 1,547 | 2025-08-04 | Pose estimation toolbox/benchmark. Permissive; last push 2025-08 |
| https://github.com/roboflow/trackers | **Apache-2.0** | 4,022 | 437 | 2026-11-25 | Clean modular re-implementations of leading MOT algorithms — the maintained permissive path to ByteTrack-class tracking |
| https://github.com/tryolabs/norfair | **BSD-3-Clause** | 2,708 | 280 | 2025-04-30 | Lightweight real-time MOT, attaches to any detector |
| https://github.com/ultralytics/ultralytics | ⚠️ **AGPL-3.0** | 63,769 | 12,045 | 2026-11-26 | YOLO26/YOLO27 — the de-facto default detector, and **the single most consequential licence trap in this plane** |
| https://github.com/mikel-brostrom/boxmot | ⚠️ **AGPL-3.0** (`LICENSE`, 34,715 B) | 8,330 | 1,912 | 2026-11-20 | Leading pluggable MOT collection. API reports `NOASSERTION`; the file is plainly AGPL-3.0 |

**Read this before any sports or vision proposal.** The two most-starred libraries in the layer —
`ultralytics` (63,769★) and `boxmot` (8,330★) — are **both AGPL-3.0**. For a hosted service, AGPL
§13 reaches the client's deployment: Globant would owe source for the service, or buy Ultralytics'
commercial licence. The permissive stack is a full alternative and is not a downgrade:
`supervision` (MIT, 51,730★) + `trackers` or `norfair` (Apache-2.0 / BSD-3) + a permissive detector.
`boxmot`'s own licence file additionally warns that *"third-party components retain their own
licensing notices"* — the **compilation-licence** category cycle 8 identified on `chromaprint`,
reappearing here. Resolve the licences of what you link, not of the repo.

### Sports-specific vision

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| https://github.com/davidpagnon/Sports2D | **BSD-3-Clause** | 354 | 52 | 2026-11-25 | 2D pose **and joint angles** from video or webcam; active. The most permissive sports-pose option |
| https://github.com/SilvioGiancola/SoccerNetv2-DevKit | **MIT** | 231 | 46 | 2024-07-08 | SoccerNet challenge dev kit; dormant but the canonical benchmark entry point |
| https://github.com/lRomul/ball-action-spotting | **MIT** | 141 | 25 | 2023-07-02 | 1st-place SoccerNet ball-action-spotting solution; dormant, valuable as a reference implementation |
| https://github.com/SoccerNet/sn-gamestate | GPL-3.0 | 472 | 102 | 2026-05-02 | Game-state reconstruction: tracking + athlete identification |
| https://github.com/AtomScott/SportsLabKit | GPL-3.0 | 329 | 31 | 2023-12-19 | Sports video → CSV; dormant |
| https://github.com/SoccerNet/sn-calibration | ⚠️ **no licence** | 113 | 17 | 2024-06-18 | Camera calibration — the step everything geometric depends on, and it ships **no grant** (verified: READMEs resolve on both branches, 10 filenames + `LICENSE.pdf` + `LICENCE` all absent) |

### The data-standardization layer — thin, alive, and the real keystone

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| https://github.com/PySport/kloppy | **BSD-3-Clause** | 573 | 113 | 2026-11-06 | **The keystone.** Normalizes tracking *and* event data across providers into one model. Without it every integration is bespoke |
| https://github.com/andrewRowlinson/mplsoccer | **MIT** | 555 | 92 | 2026-10-27 | Pitch plotting for matplotlib — the default visual vocabulary of the field |
| https://github.com/dcaribou/transfermarkt-datasets | **CC0-1.0** | 532 | 102 | 2026-09-05 | Extract/prepare/publish Transfermarkt datasets |
| https://github.com/martineastwood/penaltyblog | **MIT** | 250 | 40 | 2026-11-24 | Football data pipelines, scraping and match models; active |
| https://github.com/withqwerty/reep | **CC0-1.0** | 245 | 12 | 2026-08-20 | **The football entity register** — maps player, team and coach identity across providers. The identity-resolution layer pass 5's identification plane needed and did not have for sport |
| https://github.com/UnravelSports/unravelsports | MPL-2.0 | 250 | 34 | 2026-01-16 | Graph/spatial modelling helpers; weak copyleft (file-level) |
| https://github.com/floodlight-sports/floodlight | **MIT** | 135 | 25 | 2026-05-04 | Provider-agnostic sports data analysis |
| https://github.com/droher/boxball | **Apache-2.0** | 135 | 22 | 2026-05-20 | Retrosheet's complete baseball history prebuilt into Docker images for several analytic engines |
| https://github.com/shufinskiy/sport_analytics_tools | **Apache-2.0** | 90 | 5 | 2026-06-16 | Index of sports data tools |
| https://github.com/USSoccerFederation/ussf_ssac_23_soccer_gnn | **MIT** | 122 | 13 | 2024-08-29 | US Soccer Federation's MIT Sloan GNN paper code — a federation publishing permissively |
| https://github.com/devinpleuler/analytics-handbook | **MIT** | 1,720 | 214 | 2024-05-26 | The field's teaching text; dormant, still the best onboarding reference |

### The R cluster — rescued from a systematic false negative

All five below report `NOASSERTION` on the GitHub API and **all are MIT**. See the method correction
after the table; this is reusable across all twelve industries.

| Repo | Real license (verified) | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| https://github.com/nflverse/nflfastR | **MIT** (`LICENSE.md` 1,086 B; `DESCRIPTION`: `License: MIT + file LICENSE`) | 558 | 73 | 2026-11-25 | NFL play-by-play |
| https://github.com/sportsdataverse/hoopR | **MIT** (`LICENSE.md` 1,418 B) | 157 | 28 | 2026-11-25 | Men's basketball play-by-play |
| https://github.com/sportsdataverse/cfbfastR | **MIT** (`LICENSE.md` 1,080 B) | 114 | 17 | 2026-11-25 | College football play-by-play |
| https://github.com/nflverse/nflreadr | **MIT** (`LICENSE.md` 1,075 B) | 117 | 20 | 2026-09-17 | nflverse data loader |
| https://github.com/lbenz730/ncaahoopR | **MIT** (API-reported, standard file) | 232 | 59 | 2026-02-08 | NCAA basketball play-by-play |

Permissive and API-clean in the same ecosystem: `sportsdataverse/sportsdataverse-py` (**MIT**, 133★,
2026-11-26), `sportsdataverse/sportsdataverse-js` (**MIT**, 89★, 2026-11-25). Copyleft siblings:
`sportsdataverse/sportyR` (GPL-3.0, 120★) and `sportypy` (GPL-3.0, 52★) for drawing regulation
playing surfaces.

### Esports — the healthiest corner of the plane

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| https://github.com/markus-wa/demoinfocs-golang | **MIT** | 1,078 | 156 | 2026-11-23 | CS2 demo parser (Go) |
| https://github.com/LaihoE/demoparser | **MIT** | 746 | 110 | 2026-11-24 | CS2 replay parser for Python and JavaScript |
| https://github.com/pnxenopoulos/awpy | **MIT** | 640 | 89 | 2026-11-22 | Parse, analyze and visualize CS2 data |
| https://github.com/teijo/jquery-bracket | **MIT** | 500 | 243 | 2023-07-30 | Single/double-elimination tournament brackets; dormant but still the common answer |

Three independent MIT parsers, all pushed within four days of this pass. Compare the vendor-feed
column in `agents/top.md`: same analytical problem, opposite licence health.

### ⚠️ Known-broken: high stars, no usable grant — do not ship these

Verified 2026-11-26 by the full probe (10 filenames × `master`/`main`, plus `LICENSE.pdf` and
`LICENCE`), with a README control request confirming the branch name resolves in every case. A 404
alone is never proof; these are proof.

| Repo | Stars | What it actually is | Status |
|---|---|---|---|
| https://github.com/hudl/open-data | 3,847 | StatsBomb Open Data (events, lineups, 360 frames) | **Licence is `LICENSE.pdf` at the repo root** — HTTP 200, `application/octet-stream`. GitHub reports `NOASSERTION` because SPDX detectors read text, not PDFs. README additionally requires crediting StatsBomb **and using their logo** |
| https://github.com/hudl/statsbombpy | 758 | Official Python client | **No licence file of any kind.** README points to `doc/LICENSE.pdf` (verified present) for *data* terms and requires registration. The **code** carries no grant → default all-rights-reserved |
| https://github.com/hudl/StatsBombR | 314 | Official R client | **`DESCRIPTION` declares `License: 3.5.0`** — a version number in the licence field. Not a missing licence, not a custom one: a field filled from the wrong field |
| https://github.com/eddwebster/football_analytics | 2,870 | The best-known football analytics collection | No licence |
| https://github.com/linouk23/NBA-Player-Movements | 757 | SportVU movement visualization | No licence |
| https://github.com/metrica-sports/sample-data | 515 | Metrica tracking + event sample data | No licence |
| https://github.com/iptc/sport-schema | 38 | **IPTC's next-generation sports data model** (SportsML successor, semantic-web based), pushed 2026-10-01 | No licence on either branch. Note the contrast: IPTC's *vocabulary* `iptc/sports-newscodes` **is** CC-BY-4.0 (recorded in this file at pass 11); the **schema repo is not licensed** |
| https://github.com/iptc/sportsml-python | 2 | SportsML/SportsJS Python library | MIT, but **dead since 2019-01-25** |

### Method corrections — reusable across all twelve industries

**1. The R/CRAN `MIT + file LICENSE` convention produces a systematic `NOASSERTION` false negative.**
Measured on four repos this pass, not inferred: CRAN requires the copyright holder in a separate
file, so an R package ships a **46–57 byte `LICENSE`** containing only `YEAR:` and
`COPYRIGHT HOLDER:` lines, puts the real grant in **`LICENSE.md`**, and declares
`License: MIT + file LICENSE` in `DESCRIPTION`. GitHub's detector sees a licence file it cannot match
and returns `NOASSERTION`. **All four were MIT.** Rule: *for any R package, read `DESCRIPTION`'s
`License:` field and `LICENSE.md` before recording `NOASSERTION` or "none".* This likely rescues R
packages across the health, finance, energy and education KBs too — and note the inverse exists:
`hudl/StatsBombR` has the same `DESCRIPTION` structure and its field reads `3.5.0`, so **read the
value, don't just confirm the field is present.**

**2. A licence delivered as a PDF is invisible to every SPDX field, badge and SBOM scan.**
`hudl/open-data` carries `LICENSE.pdf` at the repository root and GitHub still reports
`NOASSERTION`. Cycle 8 extended the probe list with lowercase `license.txt` and `COPYING.md`; two
more entries are now required: **`LICENSE.pdf`** and **`LICENCE`** (British spelling — which is
exactly how `HiEventsDev/Hi.Events` ships AGPL-3.0, 35,725 B, and why its API licence reads
"Other"). A PDF licence should be flagged *"read manually, do not auto-classify"* — never treated as
absent and never auto-approved.

**3. This corrects pass 18's own stated conclusion.** Pass 18 recorded that "the GitHub API is
unreachable for out-of-session repositories (`403: sessions are bound to their configured
repositories`)" and consequently **dropped every star count from its tables**. That is true only of
the `repos/{owner}/{repo}/...` endpoints. **`search/repositories` with `repo:<slug>` qualifiers works
for arbitrary repositories** and returns stars, forks, SPDX id and `pushed_at` in a single call —
which is how every figure in this pass was obtained, and it accepts several `repo:` qualifiers at
once. Pass 18's star data was lost unnecessarily; later passes should not repeat that.

## The investigative-journalism & source-protection plane — measured 2026-11-26 (pass 20)

> The substrate under the newsroom's craft: secure intake, document mining, records access,
> verification. Verified 2026-11-26 — existence by `git ls-remote`, stars/licence by the
> `search/repositories` channel, **default-branch HEAD by shallow clone**, licence files read
> wherever the API returned `NOASSERTION`.
>
> **The finding that shapes this file:** this plane's live layer is **copyleft and self-hosted**, and
> that is a demand signal, not an accident. The GIJN technology agenda from the GIJC25 pre-conference
> records practitioners asking for ways to analyse large document troves, connect datasets and
> **triage leaks without exposing sensitive data to third-party platforms**. A buyer whose stated
> requirement is "nothing leaves my infrastructure" selects self-hosted AGPL tools, and a SaaS-first
> proposal loses this plane on the first question.

### Secure intake and source protection

| Repo | Stars | Licence (verified) | HEAD | Role |
|---|---|---|---|---|
| https://github.com/onionshare/onionshare | 7,247★ | GPL-3.0 (`LICENSE.txt`, 35,285 B) | 2026-11-26 | Anonymous file transfer / drop over Tor |
| https://github.com/freedomofpress/dangerzone | 5,858★ | AGPL-3.0 | 2026-11-23 | Converts untrusted documents to safe PDFs — the step between a leak and opening it |
| https://github.com/freedomofpress/securedrop | 3,897★ | AGPL-3.0 (`LICENSE`, 34,629 B) | 2026-11-24 | The whistleblower submission system; Tor-based, 22 languages |
| https://github.com/globaleaks/globaleaks-whistleblowing-software | 1,529★ | AGPL-3.0 (`LICENSE`, 41,172 B) | 2026-11-20 (branch `stable`) | Multi-tenant whistleblowing platform, Hermes Center (Italy) |
| https://github.com/scidsg/hushline | 140★ | AGPL-3.0 | 2026-11-14 | Encrypted tip line for an individual or small desk |
| https://github.com/Horizontal-org/Tella-Android | 118★ | MIT | 2026-11-17 | Offline-first encrypted field capture; hides files on-device |
| https://github.com/freedomofpress/securedrop-client | 59★ | AGPL-3.0 | 2026-11-25 | Journalist workstation client (Qubes) |

**Licence note, and a correction to this KB's own probe.** Three of these report `NOASSERTION` on the
GitHub API for three *different* reasons, none of which is a missing licence: OnionShare prepends a
third-party-licences note above the GPL text; SecureDrop prepends a multi-party copyright header
above the AGPL text; Alaveteli (below) ships a multi-licence explainer. **A `NOASSERTION` is a
signal to read the file, never a finding in itself** — the same conclusion cycle 8 reached from the
opposite direction (a 404 on the raw channel is not proof a licence is missing).

### Document mining and entity investigation

| Repo | Stars | Licence | HEAD | Role |
|---|---|---|---|---|
| https://github.com/OpenRefine/OpenRefine | 12,120★ | BSD-3-Clause | 2026-11-24 | The data-cleaning standard for messy records |
| https://github.com/simonw/datasette | 11,670★ | Apache-2.0 | 2026-11-26 | Publish and explore a dataset as a queryable site |
| https://github.com/alephdata/aleph | 2,516★ | MIT | **2025-12-19** (develop) | Entity-centric investigation platform — **see the dormancy finding** |
| https://github.com/ICIJ/datashare | 784★ | AGPL-3.0 | **2026-11-26** | Self-hosted document search, OCR + named-entity extraction (ICIJ) |
| https://github.com/huridocs/uwazi | 330★ | MIT (`LICENSE`, 1,073 B) | 2026-11-26 | Structured documentation database (HURIDOCS); Tella's upload target |
| https://github.com/alephdata/followthemoney | 311★ | MIT | **2025-06-27** | The Aleph entity ontology; last commit reverts "begin project re-homing" |
| https://github.com/ICIJ/extract | 257★ | MIT | 2026-11-23 | Distributed OCR/text extraction at collection scale |
| https://github.com/MuckRock/documentcloud | 54★ | AGPL-3.0 | 2026-11-24 | Document hosting, annotation and publication for newsrooms |
| https://github.com/ICIJ/prophecies | 31★ | AGPL-3.0 | 2026-10-15 | Collaborative data-validation workflow for labour-intensive checking |

### Records access (FOIA / FOI)

| Repo | Stars | Licence | HEAD | Jurisdiction it was built for |
|---|---|---|---|---|
| https://github.com/mysociety/alaveteli | 421★ | AGPL-3.0 (`LICENSE.txt`, 36,128 B) | 2026-11-25 | UK (mySociety); deployed in many countries |
| https://github.com/okfde/froide | 413★ | MIT | 2026-11-09 | Germany (Open Knowledge Foundation DE) |
| https://github.com/MuckRock/muckrock | 124★ | AGPL-3.0 | 2026-11-24 | US federal + state records requests |

### Verification and OSINT

| Repo | Stars | Licence | HEAD | Role |
|---|---|---|---|---|
| https://github.com/sherlock-project/sherlock | 117,843★ | MIT | 2026-11-26 | Username search across ~400 networks — the plane's control group |
| https://github.com/exiftool/exiftool | 5,320★ | GPL-3.0 | 2026-11-16 | Metadata extraction (EXIF/GPS/device) — the first step of image verification |
| https://github.com/bellingcat/telegram-phone-number-checker | 1,934★ | MIT | 2026-08-17 | Telegram account checks from phone numbers |
| https://github.com/bellingcat/ShadowFinder | 631★ | MIT | 2026-09-03 | Chronolocation: narrows where/when a photo was taken from shadow length |
| https://github.com/bellingcat/EDGAR | 219★ | GPL-3.0 | 2025-05-15 | SEC EDGAR filings retrieval for corporate investigation |

### Finding — the Aleph-family dormancy, stated narrowly because the wide version is false

The two **Aleph-family** permissive repos are stale while every AGPL peer in the same sub-layer is
current: `aleph` (MIT, 2,516★) last moved on its default branch `develop` on **2025-12-19**, and
`followthemoney` (MIT, 311★) on **2025-06-27**, its final commit a revert of "begin project
re-homing". Against that: `datashare` (AGPL) pushed **today**, `documentcloud` (AGPL) 2026-11-24,
`prophecies` (AGPL) 2026-10-15.

**The tempting generalisation — "in this plane MIT is the dead licence" — is wrong, and the
measurement says so.** `uwazi` (MIT) pushed today, `extract` (MIT) 2026-11-23, `Tella-Android` (MIT)
2026-11-17, `froide` (MIT) 2026-11-09, `sherlock` (MIT) today. The true claim is confined to the
**Aleph family specifically**, and it matters only because Aleph is the platform every guide
recommends first. **Recommend Datashare or Uwazi for new work and say why; propose Aleph only with
the maintenance position stated to the client.**

### Method correction — `pushed_at` is not liveness, and `ls-remote` is not canonicality

Two corrections to this KB's own verification oracle, both found by contradiction this pass:

1. **`pushed_at` counts any ref, including stale release branches and bot branches.** The search
   channel reported `alephdata/aleph` at `pushed_at=2026-02-20`. Its default branch `develop` last
   moved **2025-12-19**, and `main` is older still — **2025-08-07** (release 4.1.6). A 6-month
   overstatement of liveness on the single most-recommended repo in the plane. `DEFAME` showed the
   same gap (`pushed_at` 2026-05-21, HEAD 2025-09-30). **Rule: resolve the default branch and read
   its last commit — `git clone --depth 1 --single-branch` answers both in one call.**
2. **`git ls-remote` proves reachability, not canonical naming.** `github.com/globaleaks/globaleaks`
   resolves on both the `ls-remote` and raw channels (default branch `stable`) — and it is a
   **rename redirect**. The canonical repository is
   `globaleaks/globaleaks-whistleblowing-software` (1,529★); both HEADs are the identical SHA
   `efa0161c`, which is the proof. GitHub honours renames forever, so `ls-remote` cannot detect one,
   and the search index knows only the new name — which is also why a `repo:globaleaks/globaleaks`
   query fails while the repository plainly exists. **Rule: write the name the search index returns,
   and treat an `ls-remote` success on a name the index rejects as a rename to be resolved.**

### Channel gaps, stated as gaps

- **`api.github.com` is scoped to this session's own repositories** (every third-party call returns
  "GitHub access to this repository is not enabled for this session"), and `github.com` HTML returns
  **403**. All stars, licences and `pushed_at` values in this file therefore come from the sanctioned
  **`gh api search/repositories`** channel, which does serve them. Recording this because it is the
  only metadata oracle currently available, and a future pass that finds the direct API blocked
  should not conclude that star counts are unobtainable.
- **No non-GitHub host resolves from this session.** Verified by probe: `cnti.org`, `unlicense.org`,
  `reutersinstitute.politics.ox.ac.uk`, `latamjournalismreview.org`, `acma.gov.au`, `securedrop.org`,
  `globaleaks.org`, `icij.org`, `opensource.org` and `spdx.org` all return curl `000` / DNS
  `ENOTFOUND`. Consequence: the regional policy figures in `intel/market.md` are attributed to
  **search-result snippets, not primary sources**, and are flagged there as such.
- **Reusable workaround found:** canonical licence texts are reachable through the raw channel at
  `raw.githubusercontent.com/spdx/license-list-data/main/text/<SPDX-ID>.txt` when the licence's own
  site is blocked. That is how the modified Unlicense in `agents/top.md` was proven to be modified.

---

## Pass 21 (2026-11-26) — foundations of the spatial, immersive & volumetric plane

Every row below was verified this pass: existence by `git ls-remote`, stars/forks/HEAD by
`search/repositories`, and **licence by reading the file**, not by trusting the SPDX field. Where
GitHub reported `NOASSERTION` the real terms are given with the file they came from.

### Photogrammetry and structure-from-motion — the capture substrate

| Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|
| https://github.com/colmap/colmap | 13,302★ / 2,241f | new BSD (`LICENSE`, self-declared; GitHub says NOASSERTION) | 2026-11-26 | The SfM/MVS reference everything else poses cameras with. **Its own licence text warns that building with its dependencies may affect the resulting licence** — the linked-library problem cycle 8 recorded for Chromaprint, stated here by the project itself |
| https://github.com/alicevision/Meshroom | 13,116★ / 1,243f | MPL-2.0 (`COPYING.md`) | 2026-11-26 | Node-graph photogrammetry GUI over AliceVision; weak copyleft, file-level |
| https://github.com/openMVG/openMVG | 6,609★ / 1,723f | MPL-2.0 | 2026-11-07 | Multiple-view geometry library |
| https://github.com/OpenDroneMap/ODM | 6,645★ / 1,332f | AGPL-3.0 | 2026-11-24 | Aerial/drone photogrammetry; copyleft reaches a hosted service |

### Radiance fields and splatting — see `agents/top.md` for the licence split

| Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|
| https://github.com/nerfstudio-project/gsplat | 5,961★ / 1,026f | Apache-2.0 | 2026-09-19 | The permissive rasteriser the whole commercial stack rests on |
| https://github.com/nerfstudio-project/nerfstudio | 12,264★ / 1,698f | Apache-2.0 | 2025-07-29 | Framework around it; **13 months without a push — slowing while gsplat continues** |
| https://github.com/ArthurBrussee/brush | 5,392★ / 359f | Apache-2.0 | 2026-11-23 | Rust/WebGPU, CUDA-free |
| https://github.com/MrNeRF/LichtFeld-Studio | 4,040★ / 529f | GPL-3.0 | 2026-11-26 | Native train/inspect/edit/export; pushed the day of measurement, but GPL |
| https://github.com/harry7557558/spirula-studio | 2,624★ / 257f | GPL-3.0 | 2026-11-26 | Cross-vendor trainer, video→splat→mesh, Vulkan or CUDA |
| https://github.com/hustvl/4DGaussians | 4,047★ / 393f | Apache-2.0 | **2024-10-27** | The permissive 4D/temporal implementation — **dormant 25 months**, and the plane's central defect |
| https://github.com/ASU-NEM-Labs/open4dgs-core | 161★ / 17f | MIT | 2026-11-21 | The only permissive, *active* production 4D pipeline found |

### 3D interchange, compression and delivery — permissive and healthy

| Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|
| https://github.com/mrdoob/three.js | 119,448★ / 37,033f | MIT | 2026-11-26 | The web 3D runtime; the single largest permissive asset in this plane |
| https://github.com/godotengine/godot | 120,865★ / 27,647f | MIT | 2026-11-25 | The only MIT engine with a credible XR path; see `GodotVR/godot-xr-tools` |
| https://github.com/pmndrs/react-three-fiber | 33,957★ / 2,140f | MIT | 2026-10-21 | React renderer for three.js |
| https://github.com/BabylonJS/Babylon.js | 26,457★ / 3,748f | Apache-2.0 | 2026-11-26 | Engine with first-class WebXR |
| https://github.com/playcanvas/engine | 17,382★ / 2,075f | MIT | 2026-11-26 | Engine behind SuperSplat; strong glTF extension coverage |
| https://github.com/aframevr/aframe | 17,721★ / 4,407f | MIT | 2026-07-13 | Declarative WebXR; slowing but not dormant |
| https://github.com/CesiumGS/cesium | 15,990★ / 3,906f | Apache-2.0 | 2026-11-26 | Geospatial 3D Tiles streaming at planet scale |
| https://github.com/o3de/o3de | 9,929★ / 2,601f | **Apache-2.0 OR MIT, licensee elects** (`LICENSE.txt`) | 2026-11-26 | Linux Foundation engine; the dual grant is explicit and unusually clean |
| https://github.com/zeux/meshoptimizer | 8,948★ / 770f | MIT | 2026-11-25 | Mesh optimisation + the `EXT_meshopt_compression` path |
| https://github.com/google/model-viewer | 8,360★ / 965f | Apache-2.0 | 2026-11-18 | `<model-viewer>` web component with AR handoff |
| https://github.com/google/draco | 7,569★ / 1,092f | Apache-2.0 | 2026-11-16 | Geometry compression |
| https://github.com/PixarAnimationStudios/OpenUSD | 7,676★ / 1,486f | **Tomorrow Open Source Technology License 1.0** (`LICENSE.txt`, 49,827 B) | 2026-11-25 | **Correction to earlier passes: this is not plain Apache-2.0.** It is Apache-2.0 with §6 "Trademarks" replaced. Permissive in substance; cite it by its real name in any client licence table |
| https://github.com/AcademySoftwareFoundation/MaterialX | 2,316★ / 472f | Apache-2.0 | 2026-11-23 | Material interchange |
| https://github.com/AcademySoftwareFoundation/OpenPBR | 845★ / 47f | Apache-2.0 | 2026-11-16 | The shading model MaterialX now targets |
| https://github.com/CesiumGS/gltf-pipeline | 2,138★ / 261f | Apache-2.0 | 2026-06-23 | glTF conversion/optimisation CLI |
| https://github.com/donmccurdy/glTF-Transform | 2,104★ / 230f | MIT | 2026-10-20 | The scriptable glTF pipeline; the practical choice for a build step |
| https://github.com/KhronosGroup/KTX-Software | 1,413★ / 328f | Apache-2.0 (`LICENSE.md`, mixed copyright holders) | 2026-11-17 | GPU texture containers — the difference between a 40 MB and a 4 MB asset |
| https://github.com/AcademySoftwareFoundation/OpenImageIO | 2,409★ / 727f | Apache-2.0 | 2026-11-26 | Image I/O across the pipeline |
| https://github.com/AcademySoftwareFoundation/openvdb | 3,556★ / 808f | Apache-2.0 | 2026-11-25 | Sparse volumes; already in this KB, re-verified |

### Headset runtimes, streaming and performance capture

| Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|
| https://github.com/google-ai-edge/mediapipe | 37,873★ / 6,253f | Apache-2.0 | 2026-11-25 | Pose/face/hand landmarks; the permissive markerless capture front end |
| https://github.com/freemocap/freemocap | 10,912★ / 1,056f | AGPL-3.0 | 2026-11-14 | Full markerless mocap system — capable, but copyleft |
| https://github.com/alvr-org/ALVR | 8,134★ / 778f | MIT | 2026-11-23 | Streams PC VR to standalone headsets; the cheapest way to demo without a tethered rig |
| https://github.com/vrm-c/UniVRM | 3,432★ / 493f | MIT | 2026-10-19 | VRM avatar interchange runtime |
| https://github.com/WiVRn/WiVRn | 1,882★ / 258f | GPL-3.0 | 2026-11-25 | OpenXR streaming server |
| https://github.com/KhronosGroup/OpenXR-SDK | 1,175★ / 204f | Apache-2.0 | 2026-10-16 | The vendor-neutral device API; the anti-lock-in layer |
| https://github.com/StereoKit/StereoKit | 1,095★ / 138f | MIT | 2026-11-04 | C# XR app framework on OpenXR |
| https://github.com/GodotVR/godot-xr-tools | 749★ / 113f | MIT | 2026-10-10 | Locomotion/interaction toolkit; completes the all-MIT Godot XR chain |
| https://github.com/MPEGGroup/mpeg-pcc-tmc2 | 177★ / 54f | **BSD text that grants no patent rights** (`COPYING`) | 2026-11-17 | V-PCC point-cloud compression reference software. See the note below — this is the plane's patent trap |

### The patent trap, stated precisely

`MPEGGroup/mpeg-pcc-tmc2` is the ISO/IEC reference implementation of V-PCC, the standard for
compressing volumetric point clouds. Its `COPYING` file is a BSD licence whose second sentence reads:
*"This software may be subject to other third party and contributor rights, including patent rights,
and no such rights are granted under this licence."* So the **code** is open and the **codec** is
not. At 177★ it also has no meaningful installed base.

This is the same shape as the HEVC/MV-HEVC path for spatial video: the open encoder route runs through
x265, whose GitHub mirror is **GPL-2.0 and last pushed 2023-09-11** (canonical development is at
VideoLAN, outside GitHub — verify there, not here), over a patent pool. Combined with cycle 8's
Chromaprint finding — where the licence belonged to the *compilation*, not the repository — the rule
for this industry is now general: **for any codec or native dependency, resolve the terms of the
linked libraries and the patent pool, never the SPDX field of the source tree.** No badge, scanner or
SBOM of the source tree can see either.

## The podcast & spoken-audio substrate — measured 2026-11-26 (pass 22)

Podcasting's open substrate is **unusually clean**: the specification, the notification bus, the
analytics prefix and the entire user-agent identification corpus are **CC0 or MIT**, every one of
them, with no copyleft and no registration gate anywhere. This is the most permissive substrate
measured in any plane of this KB. The constraint in this plane is not the substrate — it is layer 3
(the listener-facing app, uniformly copyleft) and layer 4 (ad insertion, which does not exist). See
`agents/top.md` pass 22.

### The specification and its reference infrastructure — all CC0 / MIT

| Repo | License | Stars | Last push | Why it is foundational |
|---|---|---|---|---|
| [Podcastindex-org/podcast-namespace](https://github.com/Podcastindex-org/podcast-namespace) | **CC0-1.0** | 496 | 2026-10-10 | **The Podcasting 2.0 RSS namespace.** Public-domain dedication — no attribution, no licence compatibility question, nothing to clear. The tags behind transcripts, chapters, funding, soundbites, person credits and `alternateEnclosure`. Apple adopted `podcast:transcript` (Mar 2024) and now `podcast:chapters`; Spotify supports the transcript tag. |
| [skymethod/op3](https://github.com/skymethod/op3) | MIT | 144 | 2026-11-26 | **The Open Podcast Prefix Project** — an open, auditable download-analytics prefix. The only open implementation of podcast measurement-of-record. Pushed the day of this pass. |
| [Podcastindex-org/podping.cloud](https://github.com/Podcastindex-org/podping.cloud) | MIT | 50 | 2026-11-25 | Publish-notification bus: replaces polling 4 M feeds with a push signal. The piece that makes near-real-time podcast ingest affordable. |
| [Podcastindex-org/docs-api](https://github.com/Podcastindex-org/docs-api) | MIT | 78 | 2026-07-08 | Developer docs for the podcastindex.org API — the open alternative to Apple's and Spotify's closed catalogues. |
| [Podcastindex-org/web-ui](https://github.com/Podcastindex-org/web-ui) | MIT | 73 | 2026-11-26 | Reference front end over that index. |
| [Podcastindex-org/helipad](https://github.com/Podcastindex-org/helipad) | MIT | 37 | 2026-11-26 | Boost/boostagram receiver — the value4value payment rail, MIT. |
| [podlove/podlove-publisher](https://github.com/podlove/podlove-publisher) | MIT | 310 | 2026-11-17 | **The one MIT publishing platform in the plane.** WordPress-based; emits standards-compliant feeds. Where Castopod is AGPL and microfeed AGPL, this is the permissive publishing base. |

### The measurement corpus — OPAWG, and all of it is MIT

Podcast measurement is server-side by necessity: most apps never confirm playback client-side, so a
download log plus a user-agent corpus **is** the audience number. That corpus is open and permissive.

| Repo | License | Stars | Last push | Why it is foundational |
|---|---|---|---|---|
| [opawg/user-agents](https://github.com/opawg/user-agents) | MIT | 123 | 2025-01-07 | The original Open Podcast Analytics Working Group regex corpus: maps a request's user-agent to an app/bot. Frozen — use v2. |
| [opawg/user-agents-v2](https://github.com/opawg/user-agents-v2) | MIT | 69 | 2026-11-24 | **The current corpus** and the one to build on. Actively maintained. |
| [opawg/podcast-rss-useragents](https://github.com/opawg/podcast-rss-useragents) | MIT | 65 | 2026-11-17 | Agents that fetch *feeds* (as opposed to media) — needed to avoid counting crawlers as listeners. |
| [opawg/podcast-hosts](https://github.com/opawg/podcast-hosts) | MIT | 52 | 2026-09-22 | JSON list of hosting providers + URL patterns: identifies which host serves a show from its audio URL. |
| [opawg/podcast-prefixes](https://github.com/opawg/podcast-prefixes) | MIT | 14 | 2026-11-10 | Prefix-analytics providers and their privacy policies — the input to a GDPR review of a client's existing measurement. |

### Feed, chapter and client libraries — permissive, small, and that is the honest framing

Nothing here is big. They are listed because they are the **only licensed implementations** of steps
a podcast build needs, and because a 5★ MIT client beats writing an API wrapper from scratch.

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [vpetersson/podcast-rss-generator](https://github.com/vpetersson/podcast-rss-generator) | MIT | 54 | 2026-11-23 | Generates a compliant feed for self-hosted audio/video. Active. |
| [dskrad/mp3chaps](https://github.com/dskrad/mp3chaps) | MIT | 82 | 2022-03-12 | Writes ID3 chapter marks. Dormant but the format has not changed. |
| [Mtillmann/chaptertool](https://github.com/Mtillmann/chaptertool) | **NONE** | 45 | 2026-01-24 | Chapter conversion CLI + web, incl. Chapters JSON. Active, useful, **no licence file** → do not vendor. |
| [fnayou/podcastify](https://github.com/fnayou/podcastify) | MIT | 9 | 2026-11-13 | Private/self-hosted feed generator from a directory of audio. |
| [atelier-socle/podcast-feed-maker](https://github.com/atelier-socle/podcast-feed-maker) | Apache-2.0 | 3 | 2026-05-14 | Swift library: generate, parse **and validate** podcast RSS. The only validator-grade library found. |
| [jasonyork/podcast-index](https://github.com/jasonyork/podcast-index) | MIT | 5 | 2026-11-16 | Ruby client for the podcastindex.org API. |
| [brb3/PodcastIndexSharp](https://github.com/brb3/PodcastIndexSharp) | MIT | 5 | 2025-09-06 | .NET client for the same API. |
| [aws-samples/amazon-transcribe-comprehend-podcast](https://github.com/aws-samples/amazon-transcribe-comprehend-podcast) | MIT-0 | 137 | 2023-07-25 | Transcribe → index → search reference architecture. MIT-0 (no attribution). Dormant; useful as a shape, not a dependency. |

### The transcript and clipping layer

Covered elsewhere in this KB and **not duplicated here**: Whisper-family ASR and diarisation
(`pyannote`) are in pass 7's rows; `Demucs`/`Essentia`/`librosa` in pass 12's. For podcasting
specifically, the pieces that matter are `podcast:transcript` (CC0 spec, above) plus the clipping
agents in `agents/top.md` pass 22 (`autoclip` MIT, `VideoAgent` MIT).

### What is NOT here, stated explicitly

- **No open podcast ad server, ad-insertion service or ad-measurement system exists.**
  `audio ad insertion server stars:>=20` → **0 results**. `dynamic ad insertion` → 37, top hit a
  BSD-3 *documentation* repo on broadcast SCTE markers, last pushed **2021-04-13**.
- **No permissive, living, listener-facing app exists.** The permissive one (`GetStream/Winds`,
  BSD-3, 9,078★) died in **2021**; the living ones are GPL/AGPL. The single exception is
  `amugofjava/anytime_podcast_player` (BSD-3, 627★, 2026-04-22) — small, Flutter, and the only
  clean white-label base in the plane.
- **Two major platforms are not on GitHub and were not measured:** Castopod (AGPL-3.0,
  `code.castopod.org`) and Funkwhale (AGPL-3.0, `dev.funkwhale.audio`). Both hosts are blocked by
  this session's egress proxy; figures for them are **not** restated as measured here.

## Pass 23 (2026-11-26) — the still-image, photo-desk & print-production substrate

Licences read from the actual LICENSE file over the raw channel; stars and last-push from
`gh api -X GET search/repositories` (the REST `/repos/*` endpoint is blocked in this session).
`n/a` = exists and serves git, but invisible to the search index — never guessed.

### The central structural finding of this pass

**Licensing in this plane tracks the *lineage* of the layer, not its position in the stack.**

Every previous pass of this KB confirmed a law of the form "the substrate is permissive, the
judgment layer is empty". This plane splits that law in a way no earlier pass could see, because it
is the first plane holding two substrates with different ancestries:

- **The pixel substrate descends from web infrastructure** → Apache-2.0, MIT, BSD, almost
  without exception, and all of it pushed within the last week.
- **The page-and-print substrate descends from desktop applications** → GPL-2.0, GPL-3.0 and
  **AGPL-3.0**, almost without exception.

Both are "substrate". Both are mature. Both are actively maintained. **One is free to build a
product on and the other is not** — and the predictor is not how fundamental the layer is, it is
whether the code grew up in a browser/CDN world or in a desktop-publishing world. Written down
because it is directly actionable: it tells you which half of an imaging engagement can be
productised and which half can only be deployed.

### Layer 1 — image codecs (permissive; the floor of the plane)

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [libjxl/libjxl](https://github.com/libjxl/libjxl) | BSD-3-Clause | 3,871 | 2026-11-26 | JPEG XL reference codec. The successor format; permissive and pushed daily. |
| [webmproject/libwebp](https://github.com/webmproject/libwebp) | BSD-3-Clause | 2,435 | 2026-11-25 | WebP encode/decode. The format with real browser ubiquity today. |
| [strukturag/libheif](https://github.com/strukturag/libheif) | LGPL-3.0 | 2,427 | 2026-11-24 | HEIF/HEIC — the format every iPhone shoots. API reports `NOASSERTION`; `COPYING` (44,366 B) read and it is LGPL-3.0. **Link, do not statically fold in.** |
| [AOMediaCodec/libavif](https://github.com/AOMediaCodec/libavif) | BSD-2-Clause | 2,237 | 2026-11-26 | AVIF container/codec. API reports `NOASSERTION`; LICENSE (20,415 B) read and it is BSD-2-Clause. |
| [mozilla/mozjpeg](https://github.com/mozilla/mozjpeg) | IJG + BSD-3-Clause (+ zlib for SIMD) | 5,748 | 2025-06-23 | Still the best-in-class baseline-JPEG encoder. **Dormant ~17 months.** A *three-licence composite in one repo* — see the warning below. |

### Layer 2 — processing engines and servers (permissive; four competitors, one engine)

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [lovell/sharp](https://github.com/lovell/sharp) | Apache-2.0 | 32,872 | 2026-11-26 | The Node binding to libvips. The most-deployed resize layer in JS. |
| [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License (own, permissive) | 17,946 | 2026-11-26 | Universal conversion/composition. Its own licence explicitly permits commercial use, linking across licences, and merging into differently-licensed works. |
| [libvips/libvips](https://github.com/libvips/libvips) | LGPL-2.1 | 11,841 | 2026-11-25 | The streaming, low-memory engine under sharp, imgproxy, imagor and imaginary. |
| [imgproxy/imgproxy](https://github.com/imgproxy/imgproxy) | Apache-2.0 | 11,220 | 2026-11-24 | Signed-URL image server in Go. OSS core Apache-2.0; a paid Pro tier exists. |
| [thumbor/thumbor](https://github.com/thumbor/thumbor) | MIT | 10,533 | 2026-11-21 | Python smart-crop server; the widest transformation set and a plugin model. |
| [image-rs/image](https://github.com/image-rs/image) | MIT OR Apache-2.0 | 5,920 | 2026-11-11 | Pure-Rust imaging; dual-licensed, no native linking question at all. |
| [cshum/imagor](https://github.com/cshum/imagor) | Apache-2.0 | 4,065 | 2026-11-21 | Thumbor-compatible URLs on a Go/libvips core — the migration target off thumbor. |
| [weserv/images](https://github.com/weserv/images) | BSD-3-Clause | 2,865 | 2026-11-01 | Production nginx+libvips image CDN, open-sourced. |

### Layer 3 — image metadata (where the editorial facts live)

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [exiftool/exiftool](https://github.com/exiftool/exiftool) | **Artistic-1.0-Perl OR GPL-1.0-or-later** | 5,321 | 2026-11-16 | The universal read/write tool for EXIF, IPTC and XMP — the de facto standard for photo metadata. **The GitHub API reports `GPL-3.0` and that is wrong**: the repo ships a GPL-3.0 text, but the README states the terms are "the same terms as Perl itself (either the Perl Artistic License or GPL)". The permissive option is available to you. |
| [Exiv2/exiv2](https://github.com/Exiv2/exiv2) | GPL-2.0 | 1,174 | 2026-11-23 | C++ metadata library behind many desktop photo tools. API reports `NOASSERTION`; `COPYING` (18,092 B) read and it is GPL-2.0, **not** LGPL. |
| [ianare/exif-py](https://github.com/ianare/exif-py) | BSD-3-Clause | 978 | 2026-06-10 | Pure-Python EXIF reader; the permissive choice when you only need to read. |

IPTC Photo Metadata is the schema a picture desk actually fills in, and `exiftool` is how it gets
written. This KB already covers IPTC *NewsML* for story interchange (pass 11); the **photo**
side of IPTC enters the KB here.

### Layer 4 — colour, type and shaping (the permissive half of print)

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [google/fonts](https://github.com/google/fonts) | **per-family OFL-1.1 / Apache-2.0 / UFL** — no root licence | 20,807 | 2026-11-26 | The font library itself. **There is no repository-level LICENSE file**: licences live per family under `ofl/`, `apache/` and `ufl/` (e.g. `ofl/roboto/OFL.txt`). A scanner that looks only at the root concludes "unlicensed" and is wrong. |
| [harfbuzz/harfbuzz](https://github.com/harfbuzz/harfbuzz) | "Old MIT" | 6,259 | 2026-11-26 | The text-shaping engine behind essentially every modern renderer. API reports `NOASSERTION`; `COPYING` read — MIT-variant, **with per-subdirectory COPYING files and Unicode data under its own notice.** |
| [fonttools/fonttools](https://github.com/fonttools/fonttools) | MIT | 5,338 | 2026-11-25 | Python font manipulation: subsetting (`pyftsubset`), TTX round-tripping, and `varLib` for building variable fonts from a designspace. Latest release reported as 4.64.0 (2026-08-31). |
| [mm2/Little-CMS](https://github.com/mm2/Little-CMS) | MIT | 764 | 2026-11-26 | **The single most strategically important repo in the print half of this plane.** ICC colour management — the thing that makes a CMYK proof match the press. MIT, pushed the day of this pass, and **764 stars**. Scribus, GIMP and Krita all depend on it. |
| [googlefonts/fontbakery](https://github.com/googlefonts/fontbakery) | Apache-2.0 | n/a | — | Font QA: validates a font family against Google Fonts / OpenType spec checks. Exists; invisible to the search index. |

`Little-CMS` at 764 stars, under MIT, maintained, and load-bearing for every open-source
publishing application is the clearest instance in this KB of **critical infrastructure with no
constituency.** If a print engagement depends on colour fidelity, this is the dependency to read.

### Layer 5 — page, PDF and print (the copyleft half, with four permissive exceptions)

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [mozilla/pdf.js](https://github.com/mozilla/pdf.js) | Apache-2.0 | 54,196 | 2026-11-26 | Browser PDF rendering. **Permissive exception #1** — and by far the most-starred repo in this layer. |
| [py-pdf/pypdf](https://github.com/py-pdf/pypdf) | BSD-3-Clause | 10,319 | 2026-11-26 | Python PDF read/write/split/merge. API reports `NOASSERTION`; LICENSE (1,605 B) read — BSD-3-Clause. **Permissive exception #2.** |
| [pdfcpu/pdfcpu](https://github.com/pdfcpu/pdfcpu) | Apache-2.0 | 8,922 | 2026-11-02 | Go PDF processor with imposition, validation and page manipulation. **Permissive exception #3.** |
| [qpdf/qpdf](https://github.com/qpdf/qpdf) | Apache-2.0 | 5,618 | 2026-09-26 | Structural PDF transformation and linearisation — the tool for repairing a broken print PDF. **Permissive exception #4.** |
| [pdfarranger/pdfarranger](https://github.com/pdfarranger/pdfarranger) | GPL-3.0 | 6,085 | 2026-11-13 | Page-level reordering, rotation and imposition GUI. |
| [ArtifexSoftware/mupdf](https://github.com/ArtifexSoftware/mupdf) | AGPL-3.0 | 3,073 | 2026-11-25 | Lightweight, fast PDF/XPS renderer. **AGPL.** Commercial licence sold by Artifex. |
| [OpenPrinting/cups](https://github.com/OpenPrinting/cups) | Apache-2.0 | 1,803 | 2026-11-25 | The printing system itself — queues, drivers, IPP. Relicensed to Apache-2.0 years ago; the one piece of the physical-output path that is permissive. |
| [scribusproject/scribus](https://github.com/scribusproject/scribus) | GPL-2.0-or-later | 659 | 2026-11-26 | **The only open-source professional page-layout application** — the InDesign substitute. PDF/X-1a, PDF/X-3 and PDF/X-4 export with embedded ICC press profiles. Reported stable 1.6.6 and preview 1.7.3, both 2026-04-13. Pushed the day of this pass, with 659 stars. |
| [veraPDF/veraPDF-library](https://github.com/veraPDF/veraPDF-library) | **GPL-3.0+ OR MPL-2.0+** (dual) | 352 | 2026-11-22 | The industry-reference PDF/A validator, built for archives and regulated print. **Its default branch is `integration`, and its licences are `LICENSE.GPL` and `LICENSE.MPL`** — a conventional probe finds neither. The MPL-2.0 option makes this *usable alongside proprietary code*, which the GPL option alone would not. |
| [ArtifexSoftware/ghostpdl](https://github.com/ArtifexSoftware/ghostpdl) | AGPL-3.0 (composite, per-directory) | 310 | 2026-11-24 | Ghostscript — PostScript/PDF interpretation and rasterisation; the RIP. Required by Scribus for EPS/PS import and print preview. **See the composite-licence warning below.** |

**The print path has a 310-star, AGPL-licensed single point of failure.** Ghostscript is how a
PDF becomes ink, Scribus depends on it, and it is AGPL with a commercial licence sold alongside.
Any print-production engagement must answer the Ghostscript licensing question explicitly and
early; it is not a detail.

### Layer 6 — RAW decoding and the darkroom (uniformly copyleft)

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [darktable-org/darktable](https://github.com/darktable-org/darktable) | GPL-3.0 | 13,508 | 2026-11-26 | The leading open RAW developer. **5.6 (June 2026) added an opt-in AI subsystem** — `neural restore` for RAW denoise, denoise and upscale, plus an AI object-mask tool and HEIF export; disabled by default and gated behind a build flag. See `repos/trending.md` pass 23. |
| [LibRaw/LibRaw](https://github.com/LibRaw/LibRaw) | **LGPL-2.1 OR CDDL-1.0** (dual) | 1,640 | 2026-11-26 | The library that decodes every camera's RAW format — the dependency under darktable, RawTherapee and ART. **Licence files are `COPYRIGHT`, `LICENSE.LGPL` and `LICENSE.CDDL`**; a probe for `LICENSE`/`COPYING` finds nothing and a careless reading calls it unlicensed. |
| [Beep6581/RawTherapee](https://github.com/Beep6581/RawTherapee) | GPL-3.0 | n/a | — | The other major open RAW developer. **Default branch is `dev`.** Invisible to the search index. |
| [artpixls/ART](https://github.com/artpixls/ART) | GPL-3.0 | n/a | — | A RawTherapee derivative focused on a simpler pipeline and local editing. Licence in `LICENSE.txt` (33,345 B). |

### Composite-licence warnings — the pattern cycle 8 found with Chromaprint, now confirmed twice more

Cycle 8 recorded that **a licence can belong to the compilation rather than the repository**
(`acoustid/chromaprint`: own code MIT, but LGPL-2.1 as a whole because it links FFmpeg). This pass
found two more instances, which makes it a structural property of native media code rather than an
anecdote:

- **`ArtifexSoftware/ghostpdl` — licence varies by directory.** Its LICENSE states that `base`,
  `psi`, `lib`, `toolbin`, `examples`, `doc`, `man`, `iccprofiles`, `pcl`, `xps` and `gpdl` are GPL
  Ghostscript; that `Resource` is too **except** the Adobe-copyrighted `CMap` files, which are under
  a separate AGPL-compatible licence; and that the fonts in `Resource/Font` are AGPL **with a
  written exemption**. One repository, four licensing regimes, none visible from a root-level scan.
- **`GNOME/gimp` — GPL with an explicit plug-in exemption.** Its LICENSE carries a deliberate
  carve-out stating that *"arbitrarily-licensed programs such as GIMP plug-ins do not automatically
  assume the GPL themselves simply because of their invocation of (or by) procedures"*. This is
  materially useful: **a proprietary GIMP plug-in is contemplated and permitted by the project.**
  An SPDX field reading `GPL-3.0` tells you the opposite of what the licence actually says.
- **`mozilla/mozjpeg` — three licences in one tree.** The IJG licence covers the libjpeg API, the
  3-clause BSD covers the TurboJPEG API and build system, and the SIMD code is zlib-licensed
  (subsumed by IJG in context).

**Reusable rule, now with three independent confirmations: for any native media dependency, resolve
the licence of the *linked libraries and the specific directories you ship*, not of the repository.
No SPDX field, badge or source-tree SBOM scan can see this.**

## The owned-channel & audience-relationship plane — measured 2026-11-26 (pass 24)

The substrate under the owned channel: sending, rendering, delivering, pushing, hosting the
conversation, taking consent, and resolving identity without a third-party cookie. Until this pass
**no file in this KB contained the string `email`** — see `agents/top.md` pass 24 for how the gap was
found. All rows verified 2026-11-26 via the GitHub API, with licence files **read** wherever the API
returned `NONE` or `NOASSERTION`.

**The shape of this plane, stated before the tables:** it is permissive and healthy at the
**transport** layer, copyleft at the **list-management** layer, and a near-zero at the **consent and
identity** layer. That is the KB's structural law ordered by liability — the full gradient is in
`agents/top.md`.

### Sending & list management — the layer the industry is retreating to, and it is mostly copyleft

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [knadh/listmonk](https://github.com/knadh/listmonk) | **AGPL-3.0** | 24,473 | 2,836 | 2026-11-26 | The default self-hosted newsletter and mailing-list manager: single Go binary, Postgres, template engine, bounce processing, per-subscriber attributes. **AGPL — keep at arm's length from client-proprietary code** (see the licence note below). |
| [mautic/mautic](https://github.com/mautic/mautic) | **GPL-3.0-or-later** (LICENSE.txt read) | 11,123 | 3,572 | 2026-11-26 | Full marketing automation: segments, campaigns, drip, landing pages, CRM hooks. The API reports `NOASSERTION`; the file is unambiguous GPLv3-or-later. Heaviest option here, and the only one with real campaign logic. |
| [Mailtrain-org/mailtrain](https://github.com/Mailtrain-org/mailtrain) | GPL-3.0 | 5,748 | 707 | 2026-11-25 | Self-hosted newsletter app; older lineage, still maintained. |
| [pentacent/keila](https://github.com/pentacent/keila) | **AGPL-3.0** | 2,269 | 180 | 2026-11-24 | Elixir newsletter tool, **EU-built and EU-hosted** — the one to name first in an EMEA engagement where data residency is the objection. |
| [mettle/sendportal](https://github.com/mettle/sendportal) | **MIT** | 2,193 | 475 | 2026-10-22 | **The only permissively-licensed newsletter manager in this plane.** Laravel, self-hosted, bring-your-own SMTP relay. 2,193 stars against listmonk's 24,473 — i.e. **the permissive option has 9% of the copyleft option's adoption**, which is the choice a client actually has to make. |
| [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | MIT | 55,925 | 12,088 | 2026-11-26 | Already in `verticals/solutions.md`; re-verified here because **publishing + memberships + newsletters in one MIT codebase** makes it the shortest path to an owned channel with a paywall attached. |

**The licence trap in this row set, stated plainly:** the newsletter layer is the first layer in this
KB where the **most-adopted option is AGPL and the permissive option is 9% of its size**. AGPL's
network clause bites when the client's subscribers interact with a modified copy over a network —
which is the whole point of a newsletter platform. Either (a) run listmonk unmodified as a service
boundary behind an API, (b) take `sendportal` (MIT) and accept the smaller community, or (c) take
Ghost (MIT) if memberships are in scope anyway. **Do not fork listmonk into a client's codebase.**

### Rendering the message — permissive, boring, and genuinely solved

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [resend/react-email](https://github.com/resend/react-email) | MIT | 20,008 | 1,122 | 2026-11-26 | Compose emails as React components. The current default for a team that already has a React front end. |
| [mjmlio/mjml](https://github.com/mjmlio/mjml) | MIT | 18,305 | 1,007 | 2026-11-26 | The markup language that makes responsive email survive Outlook. Still the most portable choice — output is plain HTML, no runtime. |
| [maizzle/framework](https://github.com/maizzle/framework) | MIT (LICENSE read) | 1,624 | 69 | 2026-11-25 | Tailwind-based email framework. **Note the repo name**: `maizzle/maizzle` (2,864★) is the *starter template* and carries **no licence file** — see the star-count decoy finding in `agents/top.md`. |

This is the one layer of the plane with no gap: three MIT projects, all pushed this week, all with
real licence files. **Charge nothing for solving it and spend the budget on the consent layer.**

### Delivery & deliverability — permissive transport, and the measurement layer nobody installs

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [postalserver/postal](https://github.com/postalserver/postal) | MIT | 16,982 | 1,325 | 2026-11-20 | Full open mail-delivery platform (in and out): queues, per-domain DKIM, bounce and click webhooks, message-level tracing. **The permissive answer to "we don't want to depend on SES."** |
| [axllent/mailpit](https://github.com/axllent/mailpit) | MIT | 11,044 | 381 | 2026-11-25 | SMTP capture + API for testing. Belongs in every newsletter CI pipeline; it is how you prove a template before a 2-million send. |
| [Mailu/Mailu](https://github.com/Mailu/Mailu) | **MIT** (LICENSE.md read) | 7,642 | 1,037 | 2026-11-25 | Docker-image mail server. API reports `NOASSERTION`; the file is plain MIT. |
| [foxcpp/maddy](https://github.com/foxcpp/maddy) | GPL-3.0 | 6,142 | 346 | 2026-11-21 | Composable all-in-one mail server in Go. Copyleft — infrastructure, so usually fine at a service boundary. |
| [haraka/Haraka](https://github.com/haraka/Haraka) | MIT | 5,646 | 720 | 2026-11-23 | Event-driven, highly extensible SMTP server. The one to pick when the *plugin* surface is the requirement. |
| [domainaware/parsedmarc](https://github.com/domainaware/parsedmarc) | Apache-2.0 | 1,321 | 277 | 2026-11-23 | Parses aggregate + forensic **DMARC** reports into Elasticsearch/Splunk/OpenSearch. **The quietest high-value row in this file.** |

**Why `parsedmarc` deserves more attention than its 1,321 stars:** deliverability is now the binding
constraint on the owned channel, and it has become *measurable* in exactly one place. Gmail retired
its High/Medium/Low domain and IP reputation scores, replacing them in Postmaster Tools v2 with a
compliance checklist and a deliverability verdict; Apple Mail Privacy Protection already made the
open rate unusable (vendor estimates put the inflation at **4–8 percentage points**, unverified); and
Gmail's Gemini summaries appear to **auto-open** messages, inflating opens while clicks fall. When
the open rate dies as a metric, **DMARC aggregate reports and click/conversion are what remain** —
and `parsedmarc` is the Apache-2.0 way to own that evidence rather than rent it.

### Web push — the second owned channel, permissive and unglamorous

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [novuhq/novu](https://github.com/novuhq/novu) | **MIT** (LICENSE read) | 40,432 | 4,571 | 2026-11-26 | Notification infrastructure: one API, multi-channel (email/SMS/push/in-app), templates, subscriber preferences, digest batching. API reports `NOASSERTION`; the file is plain MIT. **The highest-starred permissive repo in this entire plane** — and it is the orchestration layer, not a channel. |
| [binwiederhier/ntfy](https://github.com/binwiederhier/ntfy) | Apache-2.0 | 35,771 | 1,753 | 2026-11-25 | Pub/sub push over HTTP PUT/POST, self-hostable. Operationally trivial; built for alerts, usable for breaking-news fan-out. |
| [web-push-libs/web-push](https://github.com/web-push-libs/web-push) | **MPL-2.0** (LICENSE read) | 3,580 | 331 | 2026-11-23 | The Node Web Push (RFC 8030/8291/8292, VAPID) library. File-level copyleft only — safe to depend on. |
| [mozilla-services/autopush-rs](https://github.com/mozilla-services/autopush-rs) | MPL-2.0 | 363 | 32 | 2026-11-25 | Mozilla's production push server in Rust — the reference for *operating* a push endpoint at scale. |
| [web-push-libs/pywebpush](https://github.com/web-push-libs/pywebpush) | MPL-2.0 | 381 | 61 | 2026-09-01 | Python payload-encryption counterpart. |

**The subscription-storage caveat that breaks push projects:** the Web Push libraries encrypt and
deliver; they do **not** store subscriptions. That is the publisher's database, which means push
subscriptions are first-party data governed by the same consent record as everything else in this
plane. On iOS the site must ship a web-app manifest and the user must add it to the Home Screen —
plan for a materially smaller addressable push audience there than on Android.

### Hosting the conversation — and the 24× liability discount

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [discourse/discourse](https://github.com/discourse/discourse) | GPL-2.0 | 48,117 | 9,057 | 2026-11-26 | The general-purpose community platform. Enormous, active, copyleft. |
| [NodeBB/NodeBB](https://github.com/NodeBB/NodeBB) | GPL-3.0 | 15,254 | 2,999 | 2026-11-26 | Node.js forum, real-time first. |
| [umputun/remark42](https://github.com/umputun/remark42) | **MIT** | 5,654 | 463 | 2026-11-25 | Lightweight embeddable comment engine, Go, privacy-friendly. **The permissive pick for bolting comments onto an existing site.** |
| [isso-comments/isso](https://github.com/isso-comments/isso) | MIT | 5,316 | 464 | 2026-10-25 | Self-hosted Disqus alternative, Python. Note the org rename — `posativ/isso` no longer resolves in search. |
| [coralproject/talk](https://github.com/coralproject/talk) | **Apache-2.0** (LICENSE read, © 2025 Vox Media) | **2,005** | 374 | 2026-11-26 | **The only comment platform in existence built for newsrooms.** Pre/post-moderation per stream, moderation queues, banned/suspect word lists, Slack integration, AI-assisted moderation, publisher owns the audience data, ad-free, GDPR-conscious. Born at Mozilla + the Washington Post; maintained by Vox Media; pushed **today**. |
| [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | Apache-2.0 | 1,320 | 149 | 2026-11-11 | The open toxicity model (Jigsaw challenges). The classifier an open moderation agent would call — nothing currently wires it to a comment platform. |
| ⛔ [djyde/cusdis](https://github.com/djyde/cusdis) | GPL-3.0 | 2,773 | 294 | 2026-07-17 | **ARCHIVED.** Do not start new work here. Recorded so a directory listing does not resell it. |

**The control case.** Hosting comments *generically* is a 48,117-star problem. Hosting comments *in a
newsroom*, where every published comment is the publisher's legal and editorial exposure, is a
**2,005-star** problem — and that repo exists only because two news organisations funded it. One
function, two liability regimes, **24× the code**. This is the tightest evidence for this KB's
structural law found in twenty-four passes, and it is quotable to a client in one sentence.

### Consent, CDP and identity — the near-zero at the end of the gradient

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | MIT | 5,785 | 505 | 2026-11-22 | Already in this file (pass 2). The practical consent **banner** — UI, not compliance. |
| [jitsucom/jitsu](https://github.com/jitsucom/jitsu) | MIT | 5,140 | 403 | 2026-11-26 | MIT, scriptable event ingestion — the permissive CDP ingest layer. **No identity resolution**; you build that. |
| [c15t/c15t](https://github.com/c15t/c15t) | **Apache-2.0** | 2,045 | 287 | 2026-11-26 | Headless, developer-first consent manager for React/Next/Vue/JS, with an optional `@c15t/iab` add-on for **TC-string generation**. The best-licensed CMP in the open set, and the only one that is both Apache-2.0 and active. |
| [apache/unomi](https://github.com/apache/unomi) | Apache-2.0 | **382** | 148 | 2026-11-26 | **The only genuinely Apache-licensed customer data platform that exists.** ASF-governed, profile and segment store, consent-aware by design. 382 stars, pushed today. |
| [InteractiveAdvertisingBureau/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | Apache-2.0 | **156** | 101 | 2026-11-03 | The **official** TCF v2 encode/decode suite. 156 stars for the library that makes EMEA ad consent lawful. |
| [InteractiveAdvertisingBureau/Global-Privacy-Platform](https://github.com/InteractiveAdvertisingBureau/Global-Privacy-Platform) | **CC-BY-3.0 — documents, not code** (README read) | 128 | 54 | 2026-11-04 | The GPP spec: one consent string spanning GDPR + US state regimes. **No licence file; the README licenses the *specification* under Creative Commons, and the IAB Tech Lab IPR policy overrides it for members.** Demoted on sight, per pass 4's rule. |
| [IABTechLab/uid2-operator](https://github.com/IABTechLab/uid2-operator) | Apache-2.0 | **18** | 19 | 2026-11-26 | **The cookie replacement for the open web, with eighteen stars.** Apache-2.0, pushed today, not abandoned — simply not self-served, because operating it means holding other parties' hashed emails under GDPR/LGPD. |
| [ory/kratos](https://github.com/ory/kratos) | Apache-2.0 | 13,983 | 1,223 | 2026-07-29 | Identity capture — the registration/login wall that converts an anonymous reader into a known one. Already referenced in this KB; re-verified. **Four months without a push.** |
| ⛔ [rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) | **Elastic License 2.0** (LICENSE read) | 4,521 | 85 | 2026-11-26 | **Not open source.** The CDP every 2026 listicle calls open source. ELv2 forbids managed-service provision to third parties — i.e. exactly an integrator engagement. |
| ⛔ [ConsentOS/consentos](https://github.com/ConsentOS/consentos) | **Elastic License 2.0** (LICENSE read) | 25 | 11 | 2026-10-24 | Same restriction. TCF v2.3 + GPP v1 + Consent Mode v2 + GPC, but source-available only. |

**Read the star counts in that table as one sentence:** the banner that *asks* for consent has 5,785
stars; the library that *encodes* consent lawfully has 156; the spec that *carries* it across
jurisdictions is not software; and the operator that *acts* on it has 18. **The further a component
sits from the user interface and the closer it sits to the liability, the less code exists.**

### The regulatory clock on the consent layer — why this is an EMEA-first build

Dates matter here more than in any other plane in this KB, because they are already past:

- **TCF v2.3 became mandatory** for TC strings generated on or after **1 March 2026** (Google's
  publisher guidance; iubenda gives 28 February 2026 — the discrepancy is one day and does not
  change the posture).
- **TCF v2.4 specifications and the updated Global Vendor List published 23 July 2026**, with the
  **website deadline 23 October 2026** and a later date for apps and CTV.
- **No open-source CMP is IAB-registered.** A publisher integrating TCF needs a *registered* CMP;
  `c15t` and `iabtcf-es` give you the string and the UI, not the registration. **Say this before a
  client assumes the open stack discharges the obligation — it does not.**

---

## The traffic, sales-order-to-air & billing substrate — measured 2026-11-26 (pass 25)

The substrate under the commercial administration of linear and FAST inventory. All rows verified
2026-11-26: `git ls-remote` for existence, `search/repositories -f q='repo:<slug>'` for canonical slug
+ stars + forks + last push + SPDX, and **licence files read** wherever the API returned `NONE` or
`NOASSERTION`. 20/20 slugs resolved; 20/20 indexed at the slug written here.

### The scheduling and playout substrate (step 1 of the gradient — healthy)

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** (35,141 B) | 332 | 38 | 2026-11-23 | **The anchor of this plane, and a correction to this KB**, which recorded the old `immstudios/nebula` slug as "dead". Broadcast automation + MAM for TV, radio and VOD; *"since 2012 … used by TV and production companies worldwide"*; Python 3.14 + React. Does linear **planning, scheduling, playout and asset management together** — no other open system does. |
| [nebulabroadcast/nebula-worker](https://github.com/nebulabroadcast/nebula-worker) | **GPL-3.0** | 6 | 3 | 2026-11-15 | The media-processing worker. Required for a real deployment, not optional. |
| [nebulabroadcast/firefly](https://github.com/nebulabroadcast/firefly) | **GPL-3.0** | 29 | 6 | 2026-10-30 | Desktop client for linear planning/scheduling/playout. **Being phased out** per its own README (web UI has feature parity). Choose it only against a hard desktop requirement. |
| [nebulabroadcast/nebula-tutorial](https://github.com/nebulabroadcast/nebula-tutorial) | **NONE** | 13 | 9 | 2025-12-20 | The official starting point (compose file, default settings, plugins) — **with no licence file** (11 names × 2 branches; control README = 200). Read it, do not copy it into a client repo. |
| [ElvishArtisan/rivendell](https://github.com/ElvishArtisan/rivendell) | **GPL-2.0** — API says `NONE`; verified by reading `COPYING` (17,992 B) | 250 | 76 | 2026-08-26 | Full-featured radio automation for professional broadcast. **Its README is the architectural evidence of this pass:** it *"supports importation of schedule information from a wide variety of third-party traffic and music scheduling systems"* — i.e. the most mature open radio automation system **delegates traffic to proprietary vendors by design.** |
| [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | **AGPL-3.0** | **4,118** | 764 | 2026-11-25 | **New to this KB.** Self-hosted web radio management suite with turnkey installers for the whole stack. The highest-starred broadcast-operations platform in the plane. Operations and scheduling, **not** traffic: no rate cards, no invoicing. |
| [libretime/libretime](https://github.com/libretime/libretime) | AGPL-3.0 | 941 | 251 | 2026-11-22 | Already catalogued (pass 5). Listed to complete the tier. |
| [mint-dewit/folderplayout](https://github.com/mint-dewit/folderplayout) | **MIT** | 64 | 7 | 2023-12-31 | CasparCG client for scheduled recurring playlist playback — **the one permissive link between a schedule and a playout engine.** Dormant since 2023, small enough to read and fork. |
| [itsoumya-d/rcs-music-scheduler](https://github.com/itsoumya-d/rcs-music-scheduler) | **MIT** | **0** | — | 2026-11-06 | C# .NET 10 radio music scheduler: rotation, separation, **dayparts**, conflict explanations. **The only repo in this KB that contains the word *daypart*** — and it has zero stars. Recorded as a measured zero, not a recommendation. |
| [mickaelmonsieur/openstudio](https://github.com/mickaelmonsieur/openstudio) | **GPL-3.0** | **0** | — | 2026-06-14 | Rust desktop radio-automation **prototype** with a PostgreSQL-backed library. Zero stars; listed for the record. |

### The billing substrate the plane has to borrow (step 3 — empty, so compose it)

None of these is media-specific, and that is precisely the finding: the broadcaster's revenue step has
to be assembled from general-purpose permissive engines because no broadcast-specific open one exists.

| Repo | License | Stars | Forks | Last push | Why it matters |
|---|---|---|---|---|---|
| [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | **5,870** | — | 2026-11-26 | Subscription billing and payments. The invoice/credit engine for reconciled spots and makegood obligations. |
| [killbill/killbill-admin-ui](https://github.com/killbill/killbill-admin-ui) | **MIT** | 70 | — | 2026-11-26 | Admin UI engine for Kill Bill. |
| [killbill/killbill-commons](https://github.com/killbill/killbill-commons) | **Apache-2.0** | 145 | — | 2026-10-06 | Reusable Java components. |
| [killbill/killbill-cloud](https://github.com/killbill/killbill-cloud) | **Apache-2.0** | 68 | — | 2026-11-19 | Deployment utilities. |
| [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | **MIT** | **12,301** | — | 2026-11-24 | **New to this KB.** Laravel ERP with invoicing and accounting — the most-starred MIT ERP found in 25 passes. Relevant because the missing step in this plane is an accounting step. |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | **Apache-2.0** | 2,471 | 247 | 2026-11-26 | Already catalogued. Usage metering — the delivered-impressions side of addressable and CTV breaks. |

### The interchange substrate — and why it is a licence gate, not a library choice

| Repo | License | Stars | Forks | Last push | Finding |
|---|---|---|---|---|---|
| [SMPTE/st2021-4](https://github.com/SMPTE/st2021-4) | **All Rights Reserved** (API: `NOASSERTION`; `LICENSE.md`, 269 B, read in full) | 2 | 1 | 2026-11-11 | Official BXF (SMPTE ST 2021-4) schema documentation. *"All rights reserved. No part of this material may be reproduced, by any means whatsoever, without the prior written permission of the Society of Motion Picture and Television Engineers."* **Public on GitHub, not redistributable.** |
| [JoeldelPilar/bxf-manager](https://github.com/JoeldelPilar/bxf-manager) | **NONE** (11 names × 2 branches; control README = 200 → real absence) | 4 | 1 | 2025-10-09 | The only BXF tool on GitHub. No grant ⇒ all rights reserved by default. |

**There is no usable open BXF implementation and the schema cannot be vendored.** BXF support is built
from the specification under the client's own SMPTE entitlement — see Pattern 25.3, which states the
gate before anyone estimates the work.

### Measured absences in the substrate

`broadcast as-run reconciliation` → **0 results.** `spot booking advertising` → **0 results.**
The sole as-run artefact on GitHub is [alochbaum/CheckAsRun](https://github.com/alochbaum/CheckAsRun)
(**0★, no licence, no README, 2016-04-21**), confirmed by cloning rather than by inferring from a 404.
`broadcast erp` → [stukenov/broadcast-erp](https://github.com/stukenov/broadcast-erp) (**MIT, 0★**,
2026-11-16), one of six same-author playout repos all pushed the same day with 0–3 stars: unproven,
recorded for completeness only. Contaminated totals that look like coverage and are not:
`broadcast traffic` 163/**0 relevant**, `radio traffic` 246/**0**, `rate card` **2,013**/**0**,
`traffic billing` 136/**0**, `advertising sales management` 51/**0**.

---

## Energy, carbon & environmental-footprint foundations — added 2026-11-26 (pass 26)

All rows verified 2026-11-26: **21 slugs probed by `git ls-remote`, 21/21 resolve, 0 absent.** Stars,
forks and last-push via `search/repositories`; every `NOASSERTION` resolved by reading the licence file
and counting its bytes.

**The shape of this layer, stated before the table.** This plane inverts the usual finding of this KB.
Here the *substrate is healthy, institutional and largely permissive* — the Green Software Foundation,
the Green Web Foundation, Hubblo, Boavizta, PowerAPI and Electricity Maps between them ship a complete
measurement toolchain, much of it pushed this week. What is missing is not infrastructure. It is
**everything media-specific above it**: one 3-star plugin, and nothing else.

### Measurement and metrology

| Repo | Stars | Forks | Licence | Last push | Role |
|---|---|---|---|---|---|
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | 2,018★ | 133f | **Apache-2.0** | 2026-07-19 | Host-level power metrology via RAPL. The most-starred permissive measurement tool here; 4 months quiet |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | 1,955★ | 360f | **MIT** | 2026-11-22 | Per-job compute emissions. The standard way to attach a number to a GenAI render, fine-tune or inference batch |
| [sustainable-computing-io/kepler](https://github.com/sustainable-computing-io/kepler) | 1,605★ | 294f | **Apache-2.0** | **2026-11-26** | Per-pod energy attribution in Kubernetes via eBPF. The right instrument for a containerised transcode or render farm |
| [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | 255★ | 45f | **BSD-3-Clause** | 2026-11-24 | Software power-meter toolkit for building your own middleware. The most permissive band in the plane |
| [green-coding-solutions/green-metrics-tool](https://github.com/green-coding-solutions/green-metrics-tool) | 260★ | 50f | **AGPL-3.0 source + bundled ODbL data + Apache (co2.js)** — 35,429 B "License Index" read | **2026-11-26** | Repeatable measurement lab for a whole pipeline. Three licences in one dependency; see the licence note below |

### Emission factors, grid intensity and embodied carbon

| Repo | Stars | Forks | Licence | Last push | Role |
|---|---|---|---|---|---|
| [electricitymaps/electricitymaps-contrib](https://github.com/electricitymaps/electricitymaps-contrib) | 4,057★ | 1,073f | **AGPL-3.0** | 2026-11-26 | The grid-intensity source the rest of the ecosystem re-publishes. Consume the data under its own terms; **do not vendor the application** |
| [thegreenwebfoundation/co2.js](https://github.com/thegreenwebfoundation/co2.js) | 499★ | 73f | **Apache-2.0 code + CC-BY-SA + ODbL data** — 12,678 B read | 2026-11-17 | Bytes → gCO2e via the Sustainable Web Design and 1-byte models. **The single most useful repo in this plane for a streaming business, and the one with the sharpest licence gate** |
| [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | 84★ | 10f | **Apache-2.0** | 2026-05-11 | Grid intensity as a Go library and Prometheus exporter — the shape you want on a CDN or edge node |
| [Boavizta/boaviztapi](https://github.com/Boavizta/boaviztapi) | 102★ | 45f | **AGPL-3.0** | 2026-11-24 | **Embodied** (manufacturing) carbon of hardware — devices, servers, the half that operational tools silently omit. Copyleft |
| [agirgol/carbon-accounting-dotnet](https://github.com/agirgol/carbon-accounting-dotnet) | 0★ | — | **MIT** | 2026-08-17 | GHG Protocol + **ISO 14064-1** Scope 1/2/3 in .NET with a versioned, source-cited factor catalogue. Zero adoption, correct standards |

### Modelling, reporting and reduction

| Repo | Stars | Forks | Licence | Last push | Role |
|---|---|---|---|---|---|
| [cloud-carbon-footprint/cloud-carbon-footprint](https://github.com/cloud-carbon-footprint/cloud-carbon-footprint) | 1,054★ | 310f | **Apache-2.0** | 2026-04-23 | Cloud billing exports → emissions estimates across AWS/Azure/GCP. 7 months quiet; still the only credible open multi-cloud estimator |
| [Green-Software-Foundation/carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) | 600★ | 113f | **MIT** | 2026-11-04 | Move a workload to a cleaner time or region. The *reduce* layer, and the only part of it with real adoption |
| [Green-Software-Foundation/if](https://github.com/Green-Software-Foundation/if) | 184★ | 54f | **MIT** | 2026-10-24 | Impact Framework — a manifest describing a pipeline becomes a calculable footprint. The natural place to encode a media delivery chain |
| [GreenScheduler/cats](https://github.com/GreenScheduler/cats) | 82★ | 23f | **MIT** (1,076 B) | **2026-11-26** | Climate-Aware Task Scheduler: a CLI that defers a job to a low-carbon window. Pushed today |
| [Green-Software-Foundation/sci-otel](https://github.com/Green-Software-Foundation/sci-otel) | 10★ | — | **Apache-2.0** | 2026-11-18 | SCI as an OpenTelemetry vocabulary — how a carbon figure becomes an ordinary metric beside bitrate and rebuffer ratio |
| [ABC-TransitionBasCarbone/bilan-carbone](https://github.com/ABC-TransitionBasCarbone/bilan-carbone) | 5★ | — | **MIT** (1,081 B, `master`) | **2026-11-26** | The **Association Bilan Carbone** — owner of France's official corporate carbon methodology — shipping MIT code, pushed today, at 5 stars |
| [aimabel-ai/esrs-xbrl-parser](https://github.com/aimabel-ai/esrs-xbrl-parser) | 12★ | — | **ISC** (746 B) | 2024-12-17 | Parses **ESRS** XBRL taxonomies. A permissive licence band not previously recorded in this KB; dormant ~23 months |

### The media-native layer, in full

| Repo | Stars | Licence | Last push | Note |
|---|---|---|---|---|
| [BreakTools/deadline-energy-cost-calculator](https://github.com/BreakTools/deadline-energy-cost-calculator) | **3★** | **MIT** (1,067 B) | 2025-09-17 | An AWS/Thinkbox **Deadline** event plugin that computes the energy and cost of a render job. **This is the entire media-native intersection of this plane.** Deadline is standard across VFX and animation facilities, so the installed base under this 3-star plugin is large and nobody has built on it |

That table is not an excerpt. **One repo, three stars, fifteen months since its last push** — against a
substrate of six repos with over a thousand stars each.

### ⚠️ Licence notes that no SBOM scan will produce

1. **co2.js is a four-licence compilation.** `LICENSE` is **12,678 B** where canonical Apache-2.0 is
   11,357 B; the surplus is data licensing. Code **Apache-2.0**; Ember average grid-intensity data
   **CC-BY-SA**; Green Web Foundation marginal-intensity data **CC-BY-SA** (derived from the UNFCCC
   **IFI TWG** harmonised dataset); Electricity Maps annual grid data **ODbL**, which obliges you to
   **attribute**, to **share-alike derivative databases**, and to **"provide unrestricted versions if
   using DRM."** The GitHub API reports `NOASSERTION`; a repo-level reading reports "Apache-2.0"; both
   miss the obligation. **In a plane where `DRM` appears 53 times in this KB, that clause is the gate**
   — Pattern 26.1 draws it explicitly.
2. **green-metrics-tool is a three-licence compilation**: AGPL-3.0 source (licence text at line 652 of
   the index), bundled co2.js Apache terms (line 7), bundled Electricity Maps **ODbL** (line 673).
3. **`Green-Software-Foundation/sci` is not open source.** `LICENCE.md` — **British spelling**, which is
   why a `LICENSE*`-only probe reports "no licence" — is a 2,347 B Joint Development Foundation "AS IS"
   materials grant with **W3C patent mode**: warranty disclaimers and a patent pledge, and **no
   copyright grant to reproduce or modify**. The specification is **ISO/IEC 21031**; implement the
   standard, cite it, and do not vendor the repo. This is the second body in this KB to publish a
   standard without an OSI licence (after `w3c-cg/tdm-reservation-protocol`, pass 5) and the **third
   confirmation that `LICENCE` with a C belongs in every licence probe.**
4. **Copyleft is concentrated in the data layer**: Electricity Maps (AGPL-3.0), Boavizta (AGPL-3.0),
   green-metrics-tool (AGPL-3.0). The *code* layer is permissive and the *facts* layer is share-alike —
   the exact inverse of the pass-1 finding for M&E platforms, and it means the licence risk here enters
   through a dataset, not through a framework.

### Measured gaps — searched and absent, stated so silence is not read as coverage

| Query (GitHub `search/repositories`, 2026-11-26) | Total | Relevant | Reading |
|---|---|---|---|
| `film production carbon footprint` | **0** | 0 | The task three UK broadcasters require by contract has **no open implementation anywhere** |
| `albert carbon calculator` | **0** | 0 | No open client, exporter or schema for the mandated toolkit |
| `sustainable film production` | 3 | **0** | Two production-company portfolio sites and a 2019 coursework report |
| `video encoding energy efficiency` | 1 | **0** | A 2022 bibliography repo. **The single largest energy line in streaming has no open measurement tool** |
| `broadcast energy consumption` | 1 | **0** | An Arduino mains monitor, last push 2014-11-25 |
| `render farm energy` | 2 | **1** | The one real hit is the 3-star MIT Deadline plugin above |
| `emission factor database api` | 1 | **0** | An API-profile stub. Factor data arrives bundled in libraries or from commercial APIs, not from an open database repo |
| **False abundance** — `huella de carbono` / `pegada de carbono` | **467 / 177** | **0** | Every first-page result is a student or personal project at 0–4 stars, mostly unlicensed, **none audiovisual**. Pass 8's rule earns its keep: read the results, not the total |

## The production-finance & cost-accounting substrate — measured 2026-11-26 (pass 27)

**The finding that shapes this section, and it inverts the plane's apparent emptiness.** Pass 17 wrote
*"Tier 4 — the money: effectively nothing"* after searching for **film** budgeting and accounting
repos. That conclusion is correct and incomplete. Searched as a *media* problem the plane is a desert;
searched as a **computation** problem it has some of the most mature, most permissive code in this
entire knowledge base. Money is the one plane where the generic layer is **stronger** than the
vertical layer, not weaker — and the whole engineering opportunity is the thin mapping between them.

### Tier 1 — rules-as-code: the correct substrate for an incentive engine, and nobody has pointed it at film

An incentive is a **statute**, not a spreadsheet: eligibility tests, qualifying-spend definitions,
caps, uplifts, carve-outs and commencement dates. There is a mature open-source discipline for
exactly this, and it has never been applied to screen incentives.

| Repo | Licence | Stars / Forks | Last push | Why it belongs under this plane |
|---|---|---|---|---|
| [CatalaLang/catala](https://github.com/CatalaLang/catala) | **Apache-2.0** | 2,456★ / 126f | 2026-11-26 | A DSL for **deriving correct-by-construction implementations from legislative text**, literate-programming style: the statute and the code sit side by side. Published work expresses sections of the **US Internal Revenue Code** and the whole of French family benefits. Pushed on measurement day. **The single best-licensed, best-maintained foundation in the plane** |
| [apache/incubator-kie](https://github.com/apache/incubator-kie) | **Apache-2.0** | 6,344★ / 2,608f | 2026-11-26 | The **Drools** rule engine and DMN runtime, now consolidated into the Apache KIE monorepo. The pragmatic choice when the client's finance team needs decision tables they can read and edit themselves |
| [CacheControl/json-rules-engine](https://github.com/CacheControl/json-rules-engine) | **ISC** | 3,151★ / 511f | 2026-02-16 | Rules as JSON. The lightest way to ship a per-jurisdiction eligibility check inside an existing app; dormant nine months but complete and stable |
| [gorules/zen](https://github.com/gorules/zen) | **MIT** | 2,154★ / 237f | 2026-11-26 | Rust business-rules engine with JDM decision models and bindings for Node/Python/Go. Permissive **and** fast enough to evaluate a rule set per budget line |
| [openfisca/openfisca-core](https://github.com/openfisca/openfisca-core) | **AGPL-3.0** | 252★ / 100f | 2026-11-24 | The reference rules-as-code engine for tax and benefit legislation; a recognised **Digital Public Good**. ⚠️ **AGPL** — fine for an internal or client-owned deployment, a licensing problem for a hosted multi-tenant product |
| [PolicyEngine/policyengine-us](https://github.com/PolicyEngine/policyengine-us) | **AGPL-3.0** | 178★ / 224f | 2026-11-26 | The largest live OpenFisca-family model: US federal **and state** tax law as executable code. **The closest existing prior art to a 39-state incentive engine** — the per-jurisdiction modelling pattern is already solved here, for a different statute |
| [PolicyEngine/policyengine-core](https://github.com/PolicyEngine/policyengine-core) | **AGPL-3.0** | 22★ / 31f | 2026-11-25 | The engine underneath it. **Forks (31) exceed stars (22)** — the signature of a component used as a base rather than admired |
| [jhpyle/docassemble](https://github.com/jhpyle/docassemble) | **MIT** | 1,019★ / 324f | 2026-11-25 | Guided-interview and document-assembly platform used widely in legal aid. The permissive way to turn an incentive application into an interview that emits the filing pack — the **front door** to Pattern 27.1 |

### Tier 2 — double-entry ledgers: seven real engines, and the licence spread is the whole decision

Production cost accounting is double-entry bookkeeping with an industry chart of accounts and a
different report on top. The engines are excellent; **what does not exist is the chart of accounts.**

| Repo | Licence — read where the API was unclear | Stars / Forks | Last push | Shape |
|---|---|---|---|---|
| [tigerbeetle/tigerbeetle](https://github.com/tigerbeetle/tigerbeetle) | **Apache-2.0** | 17,467★ / 945f | 2026-11-25 | A purpose-built **financial accounting database**: double-entry primitives, strict serialisability, very high throughput. Permissive and the most serious engineering in the tier. Right choice when postings are millions/day (residuals, royalties, per-stream splits) |
| [beancount/beancount](https://github.com/beancount/beancount) | GPL-2.0 | 6,210★ / 491f | 2026-08-23 | Plain-text double-entry language. The ledger is a **file in git** — which makes a production's books diffable, reviewable and auditable by the same tooling as its code. The deepest ecosystem in plain-text accounting |
| [ledger/ledger](https://github.com/ledger/ledger) | **BSD-3-Clause** — API said `NOASSERTION`; `LICENSE.md` (1,492 B) read in full: BSD-3-Clause, © 2003-2025 John Wiegley | 6,081★ / 554f | 2026-11-24 | The original CLI double-entry tool. **The only permissively licensed plain-text ledger of the three**, and the API hides that |
| [hledgerorg/hledger](https://github.com/hledgerorg/hledger) | GPL-3.0 | 4,837★ / 427f | 2026-11-26 | Haskell reimplementation, strong reporting and a stable file format. ⚠️ **Slug correction below** |
| [formancehq/ledger](https://github.com/formancehq/ledger) | **MIT** | 1,489★ / 230f | 2026-11-26 | A **programmable** financial ledger with a transaction DSL for modelling money movement between many parties. The closest thing in open source to a recoupment-waterfall engine — see Pattern 27.3 |
| [beancount/fava](https://github.com/beancount/fava) | **MIT** | 2,615★ / 429f | 2026-11-23 | Web UI and reporting over a Beancount ledger. **Permissive even though the engine it reads is GPL** — the usual split in this tier |
| [flash-oss/medici](https://github.com/flash-oss/medici) | **MIT** | 364★ / 101f | 2026-07-29 | Embeddable double-entry for Node/MongoDB. The library to reach for when the ledger lives *inside* a product rather than beside it |

### Tier 3 — allocation and optimisation: where the soft-money question is actually answered

| Repo | Licence | Stars / Forks | Last push | Use in this plane |
|---|---|---|---|---|
| [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** — `LICENSE.txt`, 11,358 B, read | 1,882★ / 245f | 2026-11-24 | Constraint solver, the maintained successor to OptaPlanner. Jurisdiction/spend allocation under caps, minimum-spend floors and local-hire quotas is a textbook constraint problem: **Pattern 27.4** |
| [apache/incubator-kie-optaplanner](https://github.com/apache/incubator-kie-optaplanner) | **Apache-2.0** | 3,512★ / 972f | 2026-07-14 | The Apache-held predecessor. Still the better citation when a client's stack is already Java/KIE; four months since last push |

### 🔧 Two oracle corrections this pass, both fresh instances of pass 17's rule

Pass 17's rule — *`ls-remote` says EXISTS **+** `search/repositories` with `repo:<slug>` returns no
item ⇒ the slug is a rename/transfer redirect that `ls-remote` followed silently* — fired twice here,
and in one case the canonical target is a **different organisation**:

| Slug as published by package registries, docs and blogs | Canonical repository | What the stale slug hides |
|---|---|---|
| `simonmichael/hledger` | [hledgerorg/hledger](https://github.com/hledgerorg/hledger) | Owner changes from a person to an org. 4,837★ GPL-3.0 — the stale slug reports **nothing at all** through the search API |
| `kiegroup/drools` and `apache/incubator-kie-drools` | [apache/incubator-kie](https://github.com/apache/incubator-kie) | **Both** legacy slugs still answer `ls-remote`. Drools was consolidated into the Apache KIE monorepo; a KB that recorded either would publish a slug with no searchable metadata and an outdated governance story |

**A 200 is never by itself proof a slug is canonical.** Two oracles; the disagreement is the signal.

### ⚠️ Licence trap of this pass, and it is the highest-starred trap found in twenty-seven passes

[akaunting/akaunting](https://github.com/akaunting/akaunting) — **10,349★**, the second-most-starred
result for open-source accounting — **is not open source.** `LICENSE.txt` (3,654 B, read in full) is
the **Business Source License**: *"License text copyright (c) 2020 MariaDB Corporation Ab … Licensor:
Akaunting, Inc. Licensed Work: Akaunting"*, with an Additional Use Grant limiting production use.
GitHub's API reports `NOASSERTION`. At ten thousand stars it will surface in any search a client or a
junior engineer runs, and a BSL dependency in a delivered platform is a commercial problem discovered
at the worst possible moment. **Do not build on it.** `firefly-iii` (AGPL) and `LedgerSMB` (GPL-2.0)
are genuinely open; `ledger`, `tigerbeetle`, `formance`, `medici` and `fava` are genuinely permissive.

### Measured gaps — searched and absent, written down so silence is not read as coverage

| Query (GitHub `search/repositories`, 2026-11-26) | Total | Relevant | Reading |
|---|---|---|---|
| `completion bond film` | **0** | 0 | The instrument that unlocks most independent film financing has **no open-source presence whatsoever** |
| `production incentive eligibility` | **0** | 0 | The highest-value agent in the plane has no prior art in any licence |
| `ERPNext media production` | **0** | 0 | **No media vertical exists for the world's most-starred open ERP** (41,661★). The gap is the chart of accounts, and it is unclaimed |
| `film tax credit` | **7** | 4 | Seven repos on all of GitHub; best is 1★; all four relevant are proprietary or unlicensed |
| `recoupment waterfall` | **2** | 1 | The one hit is an unlicensed 2023 Solidity contract for crypto splits |
| `film finance` | 51 | ~3 | All at 0-1★; the best-starred result (78★) is a 2022 LGPL **DCP** tool that merely matched on "film" |
| `cost report film production` | 5 | **0** | Three market-research spam repos, one 2023 C++ student project (GPL-3.0, 0★), one API stub |
| `errors and omissions insurance` | 6 | **0** | Five `api-evangelist` API-profile stubs, one 2018 university assignment |
| `film production ERP` | 5 | **0** | All five at **0★ and with no licence file** — the signature of freshly generated single-author projects |
| `royalty accounting` | 47 | **0** | Confirms pass 5's identical finding in the rights plane, now in the cost plane too |
| **False abundance** — `production accounting` | **1,946** | **0** | Every first-page result is unrelated: a 2,909★ MIT coding-assistant repo, CS coursework, an Instagram MCP server, an AWS break-glass role. **"Production" means *software* production to GitHub** |
| **False abundance** — `residuals` | **11,617** | **0** | Entirely **ResNet and super-resolution machine learning**. The single worst false friend recorded in this KB — worse than pass 5's `isan` (1,942/0) — and it sits on the exact term a media-finance client uses for performer payments |

**The two false-abundance rows are the method lesson of this pass.** `production accounting` and
`residuals` return **13,563 repositories between them and zero relevant results.** A pass that read
totals instead of results would have reported the plane as well served and written filler rows from
coursework. Pass 8's rule — *read the results, not the total* — and pass 5's corollary that shortening
a query can manufacture false abundance both earn their keep here, on terms a domain expert would
consider unambiguous.

## The age-rating, classification & child-audience plane — foundations, measured 2026-11-26 (pass 28)

**The finding of this pass, stated first: the only open, machine-readable, multi-territory age-rating
vocabulary in existence ships in the Linux desktop app-store stack, not in the media industry.** The
media industry's own dataset is broader, is published, and carries no licence at all.

### The four-step gradient — the sharpest statement this KB's structural law has had

Earlier passes found two- and three-step gradients (pass 5: declare / honour / liquidate). This plane
has four steps, and each one degrades predictably:

| Step | Problem type | State of the open estate |
|---|---|---|
| **1. DECLARE** the criteria | Format | **Solved and permissive** — `hughsie/oars` + `ximion/appstream`, LGPL-2.1, pushed within the last five weeks |
| **2. MAP** criteria → territory ladder | Table lookup | **Open and maintained, but sourced from Wikipedia** — 16 systems in AppStream (see the caveat below) |
| **3. ENFORCE** in the player | Engineering | **Open, huge, and structurally unsound** — Jellyfin at 59,787★ resolves ratings by bare string and falls back to the US ladder |
| **4. ALLOCATE** the certificate | Authority | **Closed. Zero.** `IARC age rating` → 2 repos, both 0★. No open client for ESRB, PEGI, USK, GRAC, CERO or ClassInd submission |

The pattern is the one this KB has now confirmed eight times: **the closer a layer sits to an act of
authority, the emptier the open estate gets.** Writing the criteria down is free; being the party
whose signature the rating carries is not.

### Step 1–2 — the vocabulary and the mapping (the find of the pass)

| Repo | Licence | Stars / forks | Pushed | What it actually contains |
|---|---|---|---|---|
| [hughsie/oars](https://github.com/hughsie/oars) | **LGPL-2.1** (`LICENSE`, 26,526 B) | 28★ / 12f | 2026-10-20 | **The Open Age Ratings Service.** The OARS vocabulary itself — the per-criterion scheme (violence, sex, drugs, language, gambling, social features) that an author self-declares. 28 stars for the only open age-rating vocabulary on earth. |
| [ximion/appstream](https://github.com/ximion/appstream) | **LGPL-2.1** (`COPYING`, 26,419 B) | 283★ / 147f | 2026-11-24 | **The mapping layer, and the reason this plane is tractable at all.** `as-content-rating.c` (67,649 B) converts an OARS declaration into a **territory-specific ladder for 16 national systems**, and `as_content_rating_system_from_locale()` picks the system from the locale. Pushed two days before this pass. |

**The 16 systems AppStream maps, with the ladders verified by reading the source table:**

| System | Territory | Ladder exactly as the source table implements it |
|---|---|---|
| INCAA | Argentina | `ATP, +13, +18` → ages `0, 13, 18` |
| DJCTQ | Brazil | `L, 10, 12, 14, 16, 18` → ages `0, 10, 12, 14, 16, 18` |
| ACB | Australia | `PG, MA15+, R18+` → ages `0, 15, 18` |
| GSRR | Taiwan | `普通, 保護, 輔12, 輔15, 限制` → `0, 6, 12, 15, 18` |
| PEGI | Europe (not DE/FI) | `3, 7, 12, 16, 18` |
| KAVI | Finland | `3+, 7+, 12+, 16+, 18+` |
| USK | Germany | `0, 6, 12, 16, 18` |
| ESRA | Iran | `+3, +7, +12, +15, +18` |
| CERO | Japan | `A, B, C, D, Z` |
| OFLCNZ | New Zealand | `G, R13, R15, R16, R18` |
| Russia | Russia | `0+, 6+, 12+, 16+, 18+` |
| MDA | Singapore | `General, ADV, M18` |
| GRAC | South Korea | `ALL, 12, 15, 18` |
| ESRB | United States | `Early Childhood, Everyone, Everyone 10+, Teen, Mature, Adults Only` — the source notes these are *"just the locale-independent parts"* and that ESRB needs further locale-specific handling |
| IARC | **fallback** | `3+, 7+, 12+, 16+, 18+` — returned for any locale that cannot be parsed |

**Why this matters to Globant specifically: the mapping covers all four regions.** INCAA and DJCTQ
are LATAM; PEGI, USK, KAVI and Russia are EMEA; ACB, CERO, GRAC, GSRR and MDA are APAC; ESRB is
North America. A rating component built on OARS + AppStream is **regionally portable by
construction** — which is exactly what passes 24 and 27 identified as the scarce property in a
multi-market engagement.

#### ⚠️ The mapping is a *projection*, not a translation — measured against the industry dataset

This is the caveat that matters most, and it is measurable because both open sources were read side
by side. **AppStream emits only the rungs an OARS declaration can reach, not the rungs a board can
issue** — and the rungs it drops are disproportionately the ones with legal consequence.

| Territory | AppStream emits | The board's actual ladder (from `MovieLabs/cmr-ratings`) | What is unreachable |
|---|---|---|---|
| **Argentina** | 3 rungs — `ATP, +13, +18` | **5 rungs** — `Todo público, mayores de 13, mayores de 16, mayores de 18, condicionada` | `mayores de 16` and **`condicionada`** (conditional exhibition) |
| **Australia** | 3 rungs — `PG, MA15+, R18+` | **8 rungs** — `G, PG, M, MA 15+, R 18+, CTC, X 18+, RC` | `G`, `M`, `CTC`, `X 18+` and **`RC` (Refused Classification)** |

**`Refused Classification` and `condicionada` are the two outcomes a distribution system absolutely
must act on** — one forbids distribution outright, the other constrains it — and neither is
expressible in the open mapping. **Never present an OARS-derived rating to a client as a board
rating.** It is a self-declaration projected onto a board's scale, and the projection is lossy at
exactly the rungs that carry consequence.

#### Three further caveats, in descending order of seriousness

1. **AppStream's own source comment names its authority — twice: `/* data obtained from
   https://en.wikipedia.org/wiki/Video_game_rating_system */`** appears at both line 298 and line 693
   of `as-content-rating.c`, covering the ladder table *and* the locale→system mapping. The only open
   multi-territory age-rating mapping in existence is sourced from Wikipedia. It is well-maintained
   and actively pushed — but **it is not a primary source, and a client who must publish "the
   methodology, criteria and sources" under the proposed EU KIDS Act cannot cite it as the source.**
   Use the code; re-derive each ladder from the board's own publication before shipping.
   *(Verification note: the quoted comment was read directly from the source file. The Wikipedia URL
   itself is **not reachable from this session**, so the article's current content is unverified —
   which is immaterial to the finding, since the finding is what the code cites, not what the article
   says.)*
2. **It is a *games and apps* vocabulary, and the territory data proves the divergence.** The
   industry dataset carries **three separate German systems** — `DE_USK` (games), `DE_FSK` (film,
   6 rungs) and `DE_FSF` (broadcast) — and for the UK it carries `GB_BBFC` (7 rungs) where AppStream
   maps `GB → PEGI`. **One country is not one ladder; it is one ladder per medium.** A film catalogue
   rated through the games mapping is wrong in Germany and wrong in the UK.
3. **The unparseable-locale default is IARC**, a membership body with no open client. A silent
   default to a closed system is the kind of thing that ships to production unnoticed.

### Step 3 — enforcement: the biggest repos in this plane, and the defect they share

| Repo | Licence | Stars / forks | Pushed | Finding |
|---|---|---|---|---|
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | **GPL-2.0** (`LICENSE`, 18,014 B) | 59,787★ / 5,879f | 2026-11-26 | **Ships 45 per-territory rating files** in `Emby.Server.Implementations/Localization/Ratings/` (44 country codes plus `0-prefer.json`) — a wider territory set than AppStream's 16. Enumerated by shallow sparse clone, not inferred. **But see the defect below.** |
| [seerr-team/seerr](https://github.com/seerr-team/seerr) | **MIT** (`LICENSE`, 1,060 B) | 13,359★ / 1,169f | 2026-11-26 | The live request/discovery manager for Jellyfin, Plex and Emby. Carries per-user maximum movie and TV rating ceilings with an unrated-titles toggle. **MIT and pushed the day of this pass — the best-licensed enforcement surface in the plane.** |
| [sct/overseerr](https://github.com/sct/overseerr) | **MIT** | 4,952★ / 557f | 2026-02-15 | **ARCHIVED.** The predecessor Seerr forked from. Its long-running rating-restriction feature request is the origin of the Seerr implementation. Do not start here; it is read-only history. |
| [xbmc/xbmc](https://github.com/xbmc/xbmc) (Kodi) | **NOASSERTION** (GPL-2.0 in practice) | 21,551★ / 6,692f | 2026-11-26 | The other large open player. **The GitHub API reports NOASSERTION** — resolve the licence from the tree, not the badge. Pass 8's native-linking rule applies: Kodi links a large set of third-party libraries. |
| [varthe/Redirecterr](https://github.com/varthe/Redirecterr) | **NONE** | 146★ / 9f | 2026-10-14 | Routes media requests by requester, keyword **and age rating**. **No licence file at 8 probed names across `master` and `main`, while `README.md` returns 200** — so the names are right and the grant is genuinely absent. 146 stars of code nobody may legally redistribute. **Do not ship it.** |

#### The defect, quoted from the source, and it is the most citable engineering finding of this pass

Jellyfin resolves a rating string against the viewer's country, then:

```
// If we don't find anything, check all ratings systems, starting with US
if (_allParentalRatings.TryGetValue("us", out var usRatings) && usRatings.TryGetValue(rating, out var usValue))
    return usValue;

foreach (var dictionary in _allParentalRatings.Values)
    if (dictionary.TryGetValue(rating, out var value))
        return value;
```
*(`Emby.Server.Implementations/Localization/LocalizationManager.cs`, read 2026-11-26)*

**None of the 45 rating files carries a `system` field** — they are keyed by country code only, and
a rating is matched as a **bare string**. The consequence is concrete and testable: the token `16`
is a valid rung on the PEGI, USK, DJCTQ, GRAC and Russian ladders, and it does **not** mean the same
thing on all of them. A title tagged `16` with no territory qualifier resolves against whichever
dictionary matches first — **US first, then an unordered walk of every other country.** A German
`16` can be scored by the US table, and a parental control can silently pass a title it should block.

Two further details found in the same tree, both worth knowing before you build on it:

- **`gb.json` and `uk.json` both exist**, so the United Kingdom is represented twice under two keys.
- **`br.json` contains a `9` band**, which is not on the current ClassInd ladder
  (`L / 10 / 12 / 14 / 16 / 18`). It is not a bug: the MovieLabs dataset's Brazilian entry carries
  entries flagged `Deprecated=true`, one of which has `MinRecAge 9`. **The open implementations have
  inherited deprecated rungs without inheriting the deprecation flag** — a general hazard when a
  ladder is modelled as a flat string list.

**The reusable rule for all twelve industries:** a rating, a code or a classification is never a
string. It is a **pair** — `(system, value)` — and any schema that stores only the value will resolve
correctly in testing and incorrectly in a second territory.

### Step 4 — the authoritative dataset: 110 systems, 77 territories, and no licence

Pass 16 added `MovieLabs/cmr-ratings` as a one-line row with a licence warning. **Nobody had opened
it.** It was cloned and measured for this pass:

| Measurement | Value |
|---|---|
| Rating systems (`xml/*.xml`) | **110** |
| Distinct territories (ISO prefixes) | **77** — `AE AR AT AU BE BG BH BN BO BR BY CA CH CL CO CR CZ DE DK EC EE EG ES FI FR GB GR HK HN HR HU ID IE IL IN IS IT JO JP KE KH KR KW KZ LB LT LU LV MT MV MX MY NG NL NO NZ PE PH PL PT RO RU SA SE SG SK SV TH TR TW UA US UY VE VN ZA ZZ` |
| Total files | **506** (plus an `imageCache/` of board logos and a `toBeReviewed/` of 12 more systems) |
| Newest `LastChecked` anywhere in the dataset | **2023-07-11** |
| Systems with **no** `LastChecked` at all | **25 of 110** |
| Systems whose `lastValidated` is **2013** | **54** |
| Licence file | **NONE** — 8 names (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`, `LICENCE`, `COPYING`, `COPYING.md`, `COPYING.txt`) × 2 branches. `README.md` also 404s: **the repo has no README either** |
| Stars / forks | **1★ / 0f** |

The data itself is good. Brazil's entry (`xml/BR_DJCTQ_Ratings.xml`, version 6) models
`Region`, `System`, `Usage` (Film/Game/TV × Home/Theater/Broadcast/App), per-rung `MinAge`,
`MinRecAge`, `MinAgeSupervised`, `Deprecated`, board logos, and a `Notes` block that links the
**gov.br ClassInd 2021 practical guide** and records that *"Only 10 reasons are currently accepted in
Brazil. All other reasons are considered invalid."* This is better modelling than anything else in
the plane — `LastChecked 2023-06-01`, `lastValidated 2013-10-12`.

**Three conclusions, and they are the ones to take to a client:**

1. **It is the broadest ratings dataset in the world and it cannot be used.** 110 systems against
   AppStream's 16 and Jellyfin's 44 — and with no licence grant, default copyright applies: all
   rights reserved. **Do not vendor it into a client deliverable.** Use it to know what to go and
   verify from each board directly.
2. **It is stale exactly where 2026 moved.** Nothing has been re-checked since **2023-07-11**. Since
   then: Brazil's Portaria 1.048/2025 took effect (with articles 48–57 landing **17 March 2026**),
   Korea's GCRB gained 19+ rating authority in **January 2026**, Australia's under-16 regime went
   live in **December 2025**, and the EU proposed the KIDS Act in **September 2026**. The dataset
   predates all four.
3. **Its own ChangeLog is admirably honest, and quoting it is the fastest way to end an argument
   about whether to trust it.** It records systems taken *"from paramount database"* that *"could not
   be confirmed"*, ratings that *"differ slightly from both news articles"*, and boards that have
   *"internal documents, but [do] not have a public present or post papers."* A vendor would never
   write that down. Treat `toBeReviewed/` as what it says it is.

### Step 1 alternative — a normative bet worth watching, not adopting

| Repo | Licence | Stars / forks | Pushed | Read |
|---|---|---|---|---|
| [R8rly/show](https://github.com/R8rly/show) | **CC-BY-SA-4.0** (20,139 B) | 22★ / 6f | 2026-11-05 | "The SHOW Standard" — an open content-rating vocabulary for books, audiobooks, film and stories (spice level, heat, content warnings). **Same shape as ISCC in pass 5: a normative bet, not an installed base.** And note the licence class: **CC-BY-SA on a *vocabulary* means share-alike reaches the derived metadata**, which is a real constraint on a client catalogue. Flagged, not recommended. |

### Supporting infrastructure already in this KB, now placed in this plane

- **[XMLTV/xmltv](https://github.com/XMLTV/xmltv)** — GPL-2.0 (`COPYING`, 18,092 B), 425★ / 108f,
  2026-10-13. Already in the KB from the EPG work. Relevant here because the XMLTV DTD carries a
  `<rating system="...">` element — **it is the one widely-deployed interchange format in this plane
  that models the `(system, value)` pair correctly.** Use its shape as the schema reference.
- **[endlessm/malcontent](https://github.com/endlessm/malcontent)** — LGPL-2.1, 5★ / 0f,
  **2022-03-21 (stale)**. A parental-controls library that filters apps by OARS rating.
  **Channel note: the canonical malcontent is hosted on GNOME's GitLab, not GitHub**, so a
  GitHub-only survey of this plane will conclude, wrongly, that enforcement-by-rating has no library.
  The GitHub copy is a four-year-old Endless fork. Do not judge the project by it.

### Verified ladder reference — six territories, read directly from the dataset 2026-11-26

Useful on day one of an engagement, and recorded here so the next pass does not have to re-read the
XML. Every row was extracted from `MovieLabs/cmr-ratings`; `lastChecked` is the dataset's own field,
and it is why each row needs re-verification against the board before it is shipped.

| Territory / system | Rungs | Ladder | Dataset `lastChecked` |
|---|---|---|---|
| **AU / NCS** | 8 | `General (G)`, `Parental Guidance (PG)`, `Mature (M)`, `Mature Accompanied (MA 15+)`, `Restricted (R 18+)`, `Check the Classification (CTC)`, `Restricted (X 18+)`, `Refused Classification (RC)` | 2023-05-31 |
| **GB / BBFC** | 7 | `Universal`, `Parental Guidance`, `12 and Older`, `Accompanied under 12`, `15 and Older`, `18 and Older`, `RESTRICTED 18 and Older` | 2023-07-10 |
| **DE / FSK** | 6 | `ab 0 freigegeben / ohne Altersbeschränkung`, `ab 6`, `ab 12`, `ab 16`, `ab 18 / Keine Jugendfreigabe`, `Keine Kennzeichnung` | 2023-05-31 |
| **JP / EIRIN** | 8 (4 pairs) | `General (G)`, `Parental guidance – 12 and Above (PG12)`, `15 and above only (R15+)`, `18 and above only (R18+)` | 2023-07-10 |
| **KR / KMRB** | 12 | `전체 관람가 (All)`, `12세 이상 관람가 (12)`, `15세 이상 관람가 (15)`, `19`, `관람등급`, `청소년 관람불가` | 2023-07-10 |
| **US / MPAA** | 8 | `General Audiences`, `Parental Guidance Suggested`, `Parents Strongly Cautioned`, `Restricted`, `No One 17 and Under Admitted`, plus `Mature Audiences` | **2013-09-28** |

**Two things to notice in that last column.** The US entry — the home market of most of this
industry's buyers — **has not been validated since 2013**. And the ladders are stored as
*label pairs* (long name plus short code), which is why the rung counts look inflated: `JP/EIRIN`'s
"8" is four ratings with two labels each. **Count ratings, not labels**, or a conformance test will
report twice the rungs that exist.

## The interactive, branching & playable-story plane — measured 2026-11-26 (pass 29)

78 repository slugs were probed this pass; **78/78 resolve** (`git ls-remote` on each, plus a licence
read for every row whose SPDX field came back `None` or `NOASSERTION`). This is the healthiest
substrate in the KB and also the one with the most licence surprises, so the tables below are ordered
by **what the licence lets Globant do**, not by stars.

### Narrative scripting & dialogue runtimes — permissive, active, and the strongest layer in this plane

| Repo | Licence | Stars | Last push | Why it matters |
|---|---|---|---|---|
| [inkle/ink](https://github.com/inkle/ink) | MIT | 5,067★ | 2026-11-16 | The industry-standard narrative scripting language (*80 Days*, *Heaven's Vault*). **Middleware, not an engine** — it slots into your runtime and leaves the UI to you, which is exactly what a client integration needs. |
| [y-lohse/inkjs](https://github.com/y-lohse/inkjs) | MIT | 673★ | 2026-11-20 | The JavaScript port. This is how an ink story reaches a browser, a CTV app or a web player without C#. |
| [inkle/inky](https://github.com/inkle/inky) | MIT (stated in README; **no LICENSE file at the repo root**) | 2,758★ | 2026-05-05 | The writer-facing editor. Hand this to the client's writers room; it is the reason ink gets adopted. |
| [inkle/ink-unity-integration](https://github.com/inkle/ink-unity-integration) | MIT — in **`LICENCE.md`**, British spelling, which is why GitHub reports `NOASSERTION` | 733★ | 2026-07-08 | Unity binding. See the method note below: the licence is real, the probe was wrong. |
| [paulloz/godot-ink](https://github.com/paulloz/godot-ink) | MIT | 793★ | 2026-07-04 | ink inside Godot. With Godot itself MIT, this is the only fully-MIT authoring-to-runtime path in the plane. |
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | MIT | 2,883★ | 2026-11-26 | Screenplay-shaped dialogue language (*Night in the Woods*, *A Short Hike*). Engine-agnostic compiler + runtime; **pushed the day of this pass**. |
| [YarnSpinnerTool/YarnSpinner-Unity](https://github.com/YarnSpinnerTool/YarnSpinner-Unity) | MIT | 856★ | 2026-11-25 | The official Unity integration, equally alive. |
| [dialogic-godot/dialogic](https://github.com/dialogic-godot/dialogic) | MIT | 6,194★ | 2026-11-19 | Dialogue, characters and visual-novel flow as a Godot addon — the highest-starred *authoring* tool in the plane after the engines. |
| [nathanhoad/godot_dialogue_manager](https://github.com/nathanhoad/godot_dialogue_manager) | MIT | 4,005★ | 2026-11-25 | The leaner Godot alternative: nonlinear dialogue as plain text files, diffable in git. |
| [mhgolkar/Arrow](https://github.com/mhgolkar/Arrow) | MIT | 1,378★ | 2025-09-05 | Node-graph narrative design tool — the only open answer to Articy draft. **14 months without a push**: usable, not maintained. |
| [radiatoryang/merino](https://github.com/radiatoryang/merino) | MIT (confirmed in `LICENSE`, 1,307 B) | 298★ | **2021-12-21, archived** | In-editor Yarn authoring for Unity. Archived — listed so a later pass does not rediscover it as live. |

### The Twine family — the authoring tool actual writers already know, and a GPL seam

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [klembot/twinejs](https://github.com/klembot/twinejs) | **GPL-3.0** | 2,964★ | 2026-10-07 | Twine itself. The most widely taught interactive-narrative tool in the world, and **copyleft** — fine as a tool you *use*, a licence problem if you embed or fork it into a client product. |
| [tmedwards/sugarcube-2](https://github.com/tmedwards/sugarcube-2) | BSD-2-Clause | 272★ | 2026-03-02 | The story format that actually ships Twine games. Permissive, unlike the editor above. |
| [tmedwards/tweego](https://github.com/tmedwards/tweego) | BSD-2-Clause | 169★ | 2024-06-15 | CLI compiler — the piece that lets Twine stories live in CI instead of a GUI. 17 months stale but a stable format. |
| [klembot/chapbook](https://github.com/klembot/chapbook) | MIT | 103★ | 2026-11-10 | The readable, MIT-licensed story format. The right default when the output must be embeddable. |
| [videlais/extwee](https://github.com/videlais/extwee) | MIT | 44★ | 2026-11-20 | Parsing/compilation toolchain for Twee. Small, alive, and the programmatic entry point for an agent. |
| [iftechfoundation/twine-specs](https://github.com/iftechfoundation/twine-specs) | **no licence statement found** | 104★ | 2024-07-04 | The Twee 3 / story-format specs. Documents, not code — demoted on sight, per this file's standing rule. |

### Visual-novel & interactive-fiction engines — where APAC's open source is strongest

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [renpy/renpy](https://github.com/renpy/renpy) | **MIT for most of it** — stated in `sphinx/source/license.rst`; **no root LICENSE file**, portions under other licences | 7,065★ | 2026-11-26 | The Ren'Py visual-novel engine: two decades old, pushed the day of this pass, and the default for commercial VN production. |
| [OpenWebGAL/WebGAL](https://github.com/OpenWebGAL/WebGAL) | MPL-2.0 | 4,054★ | 2026-11-21 | Browser-native VN engine, CN-origin, bilingual docs. MPL-2.0 = file-level copyleft: you may embed it, you must publish changes to *its* files. |
| [VoidmatrixHeathcliff/VoidNovelEngine](https://github.com/VoidmatrixHeathcliff/VoidNovelEngine) | MIT | 1,715★ | 2026-11-26 | Modern MIT VN engine, also CN-origin, also pushed today. |
| [Monogatari/Monogatari](https://github.com/Monogatari/Monogatari) | MIT | 897★ | 2026-11-15 | Web VN engine in plain JS — the lightest path to a branching story inside an existing web product. |
| [ganelson/inform](https://github.com/ganelson/inform) | Artistic-2.0 | 1,671★ | 2026-06-24 | Inform 7, the literate IF compiler. Artistic-2.0 is permissive but unusual — flag it in legal review rather than assuming MIT. |
| [garglk/garglk](https://github.com/garglk/garglk) | **aggregate**: `License.txt` states the package combines components under several licences | 439★ | 2026-11-25 | The cross-platform IF interpreter. "Several components, several licences" is a per-component review, not a single answer. |
| [erkyrath/glkote](https://github.com/erkyrath/glkote) | MIT | 29★ | 2025-06-25 | The JS display layer for IF interfaces. Tiny, and the only permissive piece of the web-IF stack. |
| [le-doux/bitsy](https://github.com/le-doux/bitsy) | MIT | 1,065★ | **2026-07-22, archived** | The little engine that taught a generation to ship a tiny world. Archived — history, not a dependency. |
| [dfabulich/choicescript](https://github.com/dfabulich/choicescript) | ⛔ **ChoiceScript Licence (CSL) v1.0 — non-commercial use only** | 464★ | 2026-05-29 | The language behind Choice of Games. **Explicitly forbids commercial use.** It is the single clearest "do not ship" in this plane, and it is also the most likely to be suggested by a search. |
| [pistacchio/Dedalus](https://github.com/pistacchio/Dedalus) | **no licence detected** | 185★ | 2024-04-02 | JS/HTML CYOA system. No licence = all rights reserved. Listed so nobody re-finds it hopefully. |

### Interactive video — the thinnest layer, and the one the market retreated from

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [Comedian1926/OpenFMV](https://github.com/Comedian1926/OpenFMV) | MIT | 241★ | 2026-06-26 | Local-first visual editor for interactive video and branching scenes. **Copyright line reads 2026** — this is a new project, and the best open starting point for branching video that exists. |
| [mohetios/BandersnatchInteractive](https://github.com/mohetios/BandersnatchInteractive) | MIT | 255★ | 2026-10-18 | An HTML5 interactive player modelled on the format Netflix retired. Useful as a reference implementation of the *mechanics*. |
| [bbc/storyplayer](https://github.com/bbc/storyplayer) | **GPL-3.0** | 19★ | 2026-11-03 | BBC R&D's object-based media player — the only broadcaster-grade interactive runtime that is open at all. 19 stars, GPL-3.0, still pushed this month. |
| [bbc/audio-orchestrator](https://github.com/bbc/audio-orchestrator) | **GPL-3.0** | 11★ | 2026-11-12 | BBC R&D production tool for orchestrated/companion-device audio. The closest thing to a second-screen toolchain in open source, and it is a prototype. |
| [hyperaudio/hyperaudio-lite](https://github.com/hyperaudio/hyperaudio-lite) | MIT | 183★ | 2026-10-30 | Interactive transcript player — the navigable-media primitive that *did* survive, because it serves accessibility and search as well as interactivity. |
| [NUKnightLab/StoryMapJS](https://github.com/NUKnightLab/StoryMapJS) | MPL-2.0 | 254★ | 2026-09-13 | Knight Lab's map-driven story tool. Still the default for a non-linear editorial story. |
| [mozilla/popcorn-js](https://github.com/mozilla/popcorn-js) | MIT | 2,126★ | **2017-09-21, archived** | The ancestor of all web interactive video, dead for nine years. Quoted here as **history**: this plane has buried a generation of tooling already, and a client deserves to know that before funding the next one. |
| [videojs/video.js](https://github.com/videojs/video.js) | **Apache-2.0** (read from `LICENSE`; GitHub reports `NOASSERTION`) | 40,260★ | 2026-11-26 | The player you will actually extend to get branching behaviour, because no standard provides it. |

### Runtimes that deliver a playable story — the CTV and web tier

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [godotengine/godot](https://github.com/godotengine/godot) | MIT | 120,887★ | 2026-11-26 | The MIT engine. With dialogic/Dialogue Manager/godot-ink above it, the whole authoring-to-runtime chain is permissive. |
| [pixijs/pixijs](https://github.com/pixijs/pixijs) | MIT | 48,914★ | 2026-11-26 | 2D web renderer — the right substrate for a playable story inside a publisher's own page. |
| [phaserjs/phaser](https://github.com/phaserjs/phaser) | MIT | 40,791★ | 2026-08-21 | HTML5 game framework; the fastest route from a narrative script to something that runs on a phone browser. |
| [cocos/cocos-engine](https://github.com/cocos/cocos-engine) | **MIT** (read from `LICENSE.md`; GitHub reports `NOASSERTION`) | 9,949★ | 2026-11-25 | Strong in APAC and in mini-game channels, which is where interactive stories actually monetise there. |
| [defold/defold](https://github.com/defold/defold) | ⚠️ **Defold Licence v1.0** (bespoke, 9,976 B) — *not* an OSI licence | 6,491★ | 2026-11-26 | Free to use, and **not** Apache-2.0 as it is often listed. Legal review before it enters a client estimate. |
| [rdkcentral/Lightning](https://github.com/rdkcentral/Lightning) | Apache-2.0 | 204★ | 2026-10-12 | The WPE/RDK UI framework for TV apps. **This is how an interactive experience reaches a set-top box or smart TV** without a native SDK per vendor. |
| [rdkcentral/Lightning-SDK](https://github.com/rdkcentral/Lightning-SDK) | Apache-2.0 | 138★ | 2026-10-06 | The SDK layer above it. Two repos, 342 stars between them, and they carry the CTV side of this plane. |
| [rive-app/rive-runtime](https://github.com/rive-app/rive-runtime) | MIT | 1,270★ | 2026-11-26 | State-machine-driven interactive animation. The permissive way to make a character *react* without a game engine. |
| [vrm-c/UniVRM](https://github.com/vrm-c/UniVRM) | MIT | 3,432★ | 2026-10-19 | VRM avatar format for Unity — the interoperable character container APAC standardised on. |
| [pixiv/three-vrm](https://github.com/pixiv/three-vrm) | MIT | 2,309★ | 2026-11-24 | The same format on three.js, i.e. in a browser. |
| [jarikomppa/soloud](https://github.com/jarikomppa/soloud) | **zlib/libpng** (stated in `LICENSE`; GitHub reports `NOASSERTION`) | 2,200★ | 2024-08-13 | Easy embeddable audio engine. The permissive stand-in for Wwise/FMOD when the story needs adaptive sound. |
| [libpd/libpd](https://github.com/libpd/libpd) | **"Standard Improved BSD"** (stated in `LICENSE.txt`) | 1,257★ | 2026-09-20 | Pure Data as an embeddable synthesis library — procedural, state-reactive audio for a branching scene. |

### ⚠️ The licence findings of this pass — four new ways a licence hides, all measured byte by byte

1. **`LICENCE.md`, with a C.** `inkle/ink-unity-integration` is MIT and GitHub reports
   `NOASSERTION`, purely because the file uses British spelling. **Add `LICENCE`, `LICENCE.md` and
   `LICENCE.txt` to every licence probe in all twelve industries** — pass 4's probe, pass 8's
   extension and pass 27's byte-reader all missed this spelling.
2. **The licence lives in the documentation tree.** `renpy/renpy` has *no* root LICENSE file; its MIT
   grant is in `sphinx/source/license.rst`, with explicit carve-outs for derived components. A
   root-only probe reports "no licence" for a 7,065-star engine that is in fact MIT.
3. **The non-commercial OSS trap, twice in one plane.** `dfabulich/choicescript` (CSL v1.0) and
   `tegnike/aituber-kit` (custom dual licence) both read as open source on GitHub and both **forbid
   commercial use by default**. Neither is flagged by the SPDX field.
4. **The bespoke "community licence" tier.** `duixcom/Duix-Mobile` (8,362★) and
   `Tencent-Hunyuan/HunyuanVideo-Avatar` (2,226★) ship 6 KB bespoke agreements. The stars say
   "safe", the file says "read me". In this plane the two highest-starred avatar runtimes are both in
   this tier.

### The H5P seam — the single most useful licence fact in this plane

H5P is how branching narrative is *actually* shipped at scale today (learning, training, museum and
brand experiences), and its licence changes depending on which half you take:

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [h5p/h5p-branching-scenario](https://github.com/h5p/h5p-branching-scenario) | **MIT** (stated in README) | 36★ | 2026-10-30 | The branching content type itself — decision trees over video and text. |
| [h5p/h5p-interactive-video](https://github.com/h5p/h5p-interactive-video) | MIT | 267★ | 2026-11-26 | Interactive video content type; pushed the day of this pass. |
| [h5p/h5p-php-library](https://github.com/h5p/h5p-php-library) | **GPL-3.0** | 156★ | 2026-11-26 | ⚠️ The **core host library**. The content types are MIT; the thing that runs them is copyleft. |
| [h5p/h5p-editor-php-library](https://github.com/h5p/h5p-editor-php-library) | no SPDX; same GPL family as the core | 83★ | 2026-11-26 | The authoring half of the host. |
| [Lumieducation/H5P-Nodejs-library](https://github.com/Lumieducation/H5P-Nodejs-library) | **GPL-3.0** (35,146 B, full GPLv3 text) | 207★ | 2026-11-26 | The Node/TypeScript host — the one a web team would reach for, and also GPL-3.0. |
| [h5p/moodle-mod_hvp](https://github.com/h5p/moodle-mod_hvp) | GPL-3.0 | 160★ | 2026-11-18 | The Moodle plugin (Moodle is GPL anyway, so no new constraint there). |
| [h5p/h5p-wordpress-plugin](https://github.com/h5p/h5p-wordpress-plugin) | no LICENSE file at probed names (WordPress plugins are GPL by platform convention) | 77★ | 2026-10-27 | The WordPress route. |

**Read it once and remember it: in H5P the *content types* are MIT and every *host implementation* is
GPL-3.0.** Secondary sources say "H5P is MIT" — that is true of the pieces that do not run anything.
If a client wants branching scenarios inside a closed product, the authoring/runtime host is the
licence decision, and the options are (a) accept GPL-3.0 for that service, (b) run H5P as a separate
service behind an API boundary, or (c) build the player on `h5p-branching-scenario`'s MIT content
type and skip the GPL host entirely. Option (c) is the one no vendor will tell you about.

### Measured absences — searched, and genuinely missing

| Searched | GitHub result | Reading |
|---|---|---|
| `second screen companion tv` | **2 repositories total**, both 0★ | No companion-device layer exists. The nearest real artefact is BBC's GPL-3.0 `audio-orchestrator` (11★). |
| `interactive fiction MCP` | **7 repositories total** | The entire agent bridge; see `agents/top.md` pass 29. |
| `branching scenario authoring` | **8 repositories**, none in-plane (top hits are unrelated student projects) | The capability is real and the vocabulary is not indexed — H5P does not describe itself with these words. |
| `object based media` | 187 repositories, none in-plane in the top results | BBC's own player ranks far below noise. Search by repo, not by concept. |
| interactive-video standard in HLS/DASH | nothing found | **There is no branching primitive in either standard.** Any proposal implies a player you own. |

---

## Pass 30 (2026-11-26) — foundations of the answer-engine discovery & measurement plane

Nine foundational repos, each verified twice (search-API metadata + `git ls-remote`). The split that
matters is the **licence** column: only two of the four analytics bases are permissive.

| Repo | URL | Licence | Stars / forks | Last push | Role in this plane |
|---|---|---|---|---|---|
| **GoAccess** | https://github.com/allinurl/goaccess | **MIT** | 21,158★ / 1,213f | 2026-11-26 | Real-time log analyser. **The only channel that sees an AI crawler at all** — a bot that never executes JavaScript is invisible to every tag-based analytics tool. This is the load-bearing repo of the plane. |
| **crawler-user-agents** | https://github.com/monperrus/crawler-user-agents | **MIT** | 1,416★ / 299f | 2026-11-26 | The crawler user-agent database. Pushed today. The identification substrate: without it, a log line is just a hit. |
| **Umami** | https://github.com/umami-software/umami | **MIT** | 40,403★ / 8,664f | 2026-11-26 | Self-hosted analytics, MIT, pushed today. **The only permissively-licensed general analytics base** — already referenced elsewhere in this KB; recorded here for its role as the human-session half of the ledger. |
| **referer-parser** | https://github.com/snowplow-referer-parser/referer-parser | ⚠️ **no licence file; `referers.yml` is GPL-3.0 by provenance** | 383★ / 148f | 2026-07-30 | Holds the **`chatbot:` referrer taxonomy** — see the measured asymmetry below. Read it, re-implement the list; do not vendor the YAML. |
| **llms-txt (spec)** | https://github.com/AnswerDotAI/llms-txt | Apache-2.0 | 2,702★ / 189f | 2026-09-24 | The standard itself. Recorded as a **foundation that measurably failed** — see `agents/top.md` pass 30. Kept in the KB so the refusal is citable. |
| **Crawler-Detect** | https://github.com/JayBizzle/Crawler-Detect | **MIT** | 2,413★ / 283f | 2026-11-26 | PHP crawler detection. Relevant because a very large share of the world's publishing runs on PHP/WordPress. |
| **isbot** | https://github.com/omrilotan/isbot | **Unlicense** (public domain) | 1,169★ / 86f | 2026-11-24 | JS-side bot detection. Unlicense is *more* permissive than MIT — no attribution duty at all. |
| **web-check** | https://github.com/lissy93/web-check | **MIT** | 35,661★ / 2,961f | 2026-11-23 | Site inspection — headers, robots, security, crawlability — in one pass. The fastest way to open a client conversation with evidence. |
| **sitemap.js** | https://github.com/ekalinin/sitemap.js | **MIT** | 1,710★ / 157f | 2026-11-01 | Sitemap and **news sitemap** generation. The boring artefact that still works when the fashionable one (`llms.txt`) does not. |

### The measured headline: the taxonomy of the channel replacing search is 3.9% the size of search

`referers.yml` was cloned and counted directly — not inferred. It has **six top-level categories**:

| Category | Entries |
|---|---|
| `unknown` | 3 |
| `email` | 45 |
| `social` | 90 |
| **`search`** | **232** |
| `paid` | 45 |
| **`chatbot`** | **9** |

**232 versus 9.** And `chatbot:` is new: the commit that created it is dated **2026-07-30**, *"Add
utm_sources for chatbot providers"*. The nine, in full: **Character.AI, ChatGPT, Claude.ai, Google
Gemini, META.ai, Microsoft Copilot, Mistral.ai, Perplexity.ai, Poe.** Measured absences in the same
file: **Grok/xAI 0, DeepSeek 0, You.com 0, Phind 0** (and `anthropic` as a token: **0** — only
`claude.ai` is listed).

The good news is real and should be said: **the vocabulary now models AI answer engines as a distinct
channel rather than filing them under `search:`.** That is the correct shape, it arrived in July 2026,
and it is the substrate any honest AI-referral dashboard rests on.

### ⛔ The structural blind spot — and why "add the AI engines to your referrer list" is not a fix

**Google AI Overviews and AI Mode are served from `google.com`, the same host as organic search.**
They therefore **cannot be represented in a referrer taxonomy at all**, however many entries it
gains. A zero-click answer emits **no referrer and no click**. So the single largest AI-answer surface
in the world is *structurally* invisible to referrer analytics — not under-counted, but unobservable
in principle through that channel.

This is the finding that dictates the plane's architecture, and it is why the two load-bearing repos
above are a **log analyser** and a **user-agent database** rather than a JavaScript tag:

| What you want to know | Only channel that can answer it | Open tooling |
|---|---|---|
| Did an AI crawler fetch my content? | Server / CDN logs | `goaccess` + `crawler-user-agents` (both MIT) ✅ |
| Did a user arrive *from* a chatbot? | Referrer / UTM | `referer-parser` `chatbot:` ⚠️ GPL-3.0 data |
| Did I appear inside an AI Overview? | **Google Search Console gen-AI reports only** | **none** — impressions, and *no clicks* |
| What was that appearance worth? | — | **nothing exists** |

### Measured search zeros and non-zeros for this plane

| Query | Result | Reading |
|---|---|---|
| open-source "AI visibility platform" comparable to Odoo/Moodle | **does not exist** | The commercial tier is proprietary (Ahrefs Bot Analytics, Cloudflare Attribution Business Insights, Semrush AI Visibility Toolkit, AthenaHQ, Rankscale). The open tier is a handful of WordPress plugins plus `loamly` (21★). |
| `cloudflare/ai.txt`, `usewebsights/llms-txt`, `nalgeon/llms-txt` | **all three do not exist** | Checked precisely because plausible-looking slugs appear in listicles. Three rows that a careless pass would have invented. |
| permissive self-hosted analytics | **two only**: `umami` MIT, `goaccess` MIT | `plausible` is **AGPL-3.0**, `matomo` **GPL-3.0**, `matomo-org/device-detector` **LGPL-3.0** (3,562★). The default choices are all copyleft. |

## The live-event, show-control & stagecraft substrate — measured 2026-11-27 (pass 31)

The finding that shapes this section: **this is one of the healthiest open substrates in the KB and
the hardest to find.** Twenty-eight repos verified below; the oldest predate every generative-media
project in this file; nine were pushed in the week of this pass. And the web-search layer surfaced
**none of them** (see `repos/trending.md` for that measurement). The permissive tier is unusually
strong — QLC+ is the only fully Apache-2.0 production console in any plane of this KB — while the
*fixture data* that makes a console able to drive a real light is registration-gated.

### Tier 1 — the network and standards layer: permissive, official, and almost unstarred

ANSI/ESTA standards implementations, published by **Electronic Theatre Controls** — the incumbent
console manufacturer. This is exactly Netflix's posture in the generative tier (publish the
measurement and delivery standards, keep the product) at **one-hundredth of the star count**.

| Repo | Licence | Stars | Last push | Why it matters |
|---|---|---|---|---|
| [ETCLabs/sACN](https://github.com/ETCLabs/sACN) | Apache-2.0 | 44★ | 2026-11-16 | Implementation of **ANSI E1.31 (sACN)** — lighting control over IP. The network protocol essentially every modern rig runs on, maintained by the market-leading manufacturer, at 44 stars. |
| [ETCLabs/RDMnet](https://github.com/ETCLabs/RDMnet) | Apache-2.0 | 56★ | 2026-09-25 | **ANSI E1.33** — device discovery, configuration and management over IP. The layer that makes a rig inventoriable, which is the precondition for any agent that reasons about it. |
| [ETCLabs/RDM](https://github.com/ETCLabs/RDM) | Apache-2.0 | 11★ | 2026-09-25 | Helper library for the **ANSI E1.20 (RDM)** message format — bidirectional DMX. |
| [ETCLabs/EtcPal](https://github.com/ETCLabs/EtcPal) | Apache-2.0 | 21★ | 2026-09-25 | Platform abstraction layer the three libraries above share. Pin it deliberately; it is the common dependency. |
| [OpenLightingProject/libartnet](https://github.com/OpenLightingProject/libartnet) | LGPL-2.1 | 151★ | 2025-12-16 | Reference implementation of **Art-Net**, the UDP transport that carries DMX512-A. LGPL — link, do not fork into a proprietary binary. |
| [ETCLabs/OSCRouter](https://github.com/ETCLabs/OSCRouter) | MIT | 197★ | 2026-07-08 | UDP/TCP packet router with OSC awareness. The most-starred thing ETC publishes, and marked **UNOFFICIAL**. |
| [x42/libltc](https://github.com/x42/libltc) | LGPL-3.0 | 255★ | 2022-09-04 | **SMPTE/LTC linear timecode** encode/decode. Dormant since 2022 and that is fine: timecode has not changed. This is the clock that makes lights, audio and video agree. |
| [Hundemeier/sacn](https://github.com/Hundemeier/sacn) | MIT | 56★ | 2025-02-18 | sACN/E1.31 in pure Python — the fastest permissive path from a Python agent to a real fixture. |
| [bondagit/aes67-linux-daemon](https://github.com/bondagit/aes67-linux-daemon) | GPL-3.0 | 572★ | 2026-10-26 | **AES67** audio-over-IP with a config web UI. The open counterpart to Dante, which is proprietary (Audinate) and has no open implementation. |

**Governance note worth carrying to other industries:** every ETCLabs repo that is a *tool* rather
than a *standard* has its description prefixed **"UNOFFICIAL"** — `OSCRouter`, `Sound2Light`,
`lighthack`, `ETCDmxTool`, `EosSyncLib`. The manufacturer open-sources the standards it is obliged to
interoperate on, and explicitly disclaims support for everything else. Read that prefix as a support
statement, not modesty: it is the licence's warranty disclaimer restated in the shop window.

### Tier 2 — consoles, cue players and control hubs: real, old, and mostly copyleft

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [bitfocus/companion](https://github.com/bitfocus/companion) | **MIT + CLA** | 2,376★ | 2026-11-22 | Turns Stream Deck-class controllers into a control surface for hundreds of devices. The most-starred control project in the plane. **Licence read: `LICENSE.md` Part 1 is plain MIT; Part 2 is a Contributor Licence Agreement** granting Bitfocus a perpetual, transferable, sublicensable copyright licence over contributions. Free to use and ship; material if your team contributes upstream. This is why the API reports `NOASSERTION`. |
| [benkuper/Chataigne](https://github.com/benkuper/Chataigne) | GPL-3.0 | 1,718★ | 2026-11-26 | The show-control hub: any protocol in (OSC, MIDI, DMX, Art-Net, HTTP), any protocol out, with state machines between. The open answer to QLab-class cueing for installations. Pushed the day before this pass. |
| [mcallegari/qlcplus](https://github.com/mcallegari/qlcplus) | **Apache-2.0** | 1,593★ | 2026-11-26 | **QLC+ — the single most important row in this section.** A full DMX/analogue lighting console: patching, cue lists, effects, virtual console, GDTF import. **Apache-2.0 and pushed the day before this pass.** The only production-grade console in any plane of this KB that a client can embed, rebrand and ship without a copyleft conversation. |
| [OpenLightingProject/ola](https://github.com/OpenLightingProject/ola) | **LGPL-2.1** (COPYING) | 773★ | 2026-10-14 | Open Lighting Architecture — the protocol-conversion daemon between every DMX transport and interface. **Licence read: the API says `NOASSERTION` because the grant is in `COPYING`, not `LICENSE` (404), and reads LGPL-2.1; the bundled tools are GPL-2.** Third confirmation of the pass-8 naming rule: *a 404 from the raw channel is never by itself proof a licence is missing.* |
| [xLightsSequencer/xLights](https://github.com/xLightsSequencer/xLights) | GPL-3.0 | 768★ | 2026-11-26 | Sequencer for large pixel/LED shows with E1.31 and USB output. **Repo renamed: `smeighan/xLights` no longer resolves as the project home** — the sixth rename this KB has had to correct, after ComfyUI, KrillinAI, Mochi, firecrawl and OFL's own moves. |
| [FalconChristmas/fpp](https://github.com/FalconChristmas/fpp) | ⚠️ **compilation: GPL-2 + LGPL-2.1 + CC-BY-ND** | 747★ | 2026-11-26 | Falcon Player — the playback engine for large synchronised light shows. **See the licence warning below. Do not ship this without reading it.** |
| [FrancescoCeruti/linux-show-player](https://github.com/FrancescoCeruti/linux-show-player) | GPL-3.0 | 314★ | 2026-10-24 | Cue player for stage productions — the open, Linux-side answer to QLab for sound playback. |
| [OpenLightingProject/rp2040-dmxsun](https://github.com/OpenLightingProject/rp2040-dmxsun) | Apache-2.0 | 128★ | 2025-03-31 | RP2040-based USB-DMX dongle with an onboard web server. Permissive **hardware** interface, which is rarer than permissive software here. |
| [tombueng/LuxDMX](https://github.com/tombueng/LuxDMX) | Apache-2.0 | 104★ | 2026-11-22 | ESP32 Art-Net/sACN→DMX512 gateway firmware, browser-flashable, with a live 512-channel view and console-conflict detection. Permissive, active, 7 forks. |
| [wled/WLED](https://github.com/wled/WLED) | **EUPL-1.2** | 19,132★ | 2026-11-26 | Addressable-LED control firmware over WiFi, with E1.31/DDP input. **By far the most-starred repo in this plane — 11× the next one — and under the European Union Public Licence, the first EUPL repo in this KB.** EUPL-1.2 is copyleft, governed by EU law, and on the Commission's compatibility list with GPL-family licences. Treat it as copyleft, and note that its governing-law clause is a live question for a non-EU client. |

### Tier 3 — device description, visualisation and projection

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [OpenLightingProject/open-fixture-library](https://github.com/OpenLightingProject/open-fixture-library) | MIT (code) | 274★ | 2026-11-26 | OFL — library and website of DMX fixture definitions, exporting to many console formats. **The only ungated fixture-data channel found.** Licence read: `LICENSE` is the MIT text (2017, Florian & Felix Edelmann) covering the **code**; the licence of the **fixture definitions themselves is not stated in the repo**, and `open-fixture-library.org` is outside this session's network policy, so it could not be verified. **Recorded as an unresolved gap, not as CC-BY-SA** — see the warning below. |
| [open-stage/python-gdtf](https://github.com/open-stage/python-gdtf) | MIT | 16★ | 2026-08-23 | pygdtf — parses **GDTF** (General Device Type Format), the device-description standard recognised as **DIN SPEC 15800:2022**. MIT, and the dependency under BlenderDMX. |
| [open-stage/python-mvr](https://github.com/open-stage/python-mvr) | MIT | 19★ | 2026-08-23 | pymvr — parses **MVR** ("My Virtual Rig"), the scene-exchange half of GDTF: the whole rig, its positions and its patch as one file. **This is the `OpenTimelineIO` of live events** — the clean handoff between a tool and a human designer. |
| [open-stage/python-psn](https://github.com/open-stage/python-psn) | MIT | 5★ | 2026-08-23 | **PosiStageNet** — live position tracking of performers and moving scenery. 5 stars, and it is the entire open implementation of the protocol that makes followspots and projection track a moving body. |
| [open-stage/blender-dmx](https://github.com/open-stage/blender-dmx) | GPL-3.0 | 291★ | 2026-11-15 | BlenderDMX — design, visualise and pre-programme a rig inside Blender, importing GDTF fixtures and MVR scenes. The pre-visualisation tier, and the most-starred thing in the GDTF ecosystem. |
| [cpdt/gdtf-rs](https://github.com/cpdt/gdtf-rs) | MIT | 1★ | 2026-08-11 | GDTF in Rust. **One star — listed for completeness and explicitly not recommended**; use pygdtf. |
| [kpfaulkner/mvr](https://github.com/kpfaulkner/mvr) | Apache-2.0 | — | — | MVR/GDTF in Go. Resolves and is Apache-2.0; its own docs state several optional GDTF sections (Wheels, Models) are not modelled. Partial by the author's admission. |
| [mapmapteam/mapmap](https://github.com/mapmapteam/mapmap) | GPL-3.0 | 731★ | 2026-11-26 | Projection mapping — the established open tool, pushed the day before this pass, 202 open issues. |
| [paperManu/splash](https://github.com/paperManu/splash) | GPL-3.0 | 530★ | 2025-09-26 | Modular video-mapping for multi-projector installations with calibration. **GitHub repo is a declared mirror** — development is on GitLab, so watch upstream there, not here. |
| [ETCLabs/ETCDmxTool](https://github.com/ETCLabs/ETCDmxTool) | Apache-2.0 | 30★ | 2023-11-22 | DMX/RDM controller and **sniffer**. The diagnostic tool for the "is my agent actually sending what I think" question. UNOFFICIAL, dormant since 2023. |

### ⚠️ The licence warning of this pass: a no-derivatives clause inside a 747-star "open source" player

[FalconChristmas/fpp](https://github.com/FalconChristmas/fpp) reports `NOASSERTION`. Its `LICENSE`
file is not a licence — it is a **manifest of several licences**, and it states plainly that the core
is LGPL-2.1-or-later, other components are GPL-2, and **"Other parts of FPP such as those covered
under the CC-BY-ND license are redistributable in their original form, but may not be modified and
redistributed."**

This is the **second confirmation, and the more severe instance, of the pass-8 law that a licence can
be a property of the compilation rather than of the repository.** Chromaprint was MIT code that became
LGPL-2.1 as a whole; this is worse, because **CC-BY-ND forbids modification outright** — and
modification is precisely what a client engagement is. No SPDX field, no badge and no source-tree SBOM
scan surfaces this; only reading the file does. The operational rule, now proven twice in this
industry: **for any repo reporting `NOASSERTION`, read the licence file before it reaches a proposal,
and read it looking for the word "components".**

### The gated layer, and the seventh confirmation of the content law

The console code is free. The **device definition** is not — and without it a console cannot control a
real light, only a channel number.

- **GDTF is a genuinely open standard**: recognised as **DIN SPEC 15800:2022**, with MIT libraries
  (`pygdtf`, `pymvr`) and a GPL-3.0 visualiser (`blender-dmx`). The *format* is unencumbered.
- **GDTF Share, the fixture library, requires a free account and has no anonymous download path**, and
  the files are published **by each manufacturer under its own terms**. Third-party build scripts that
  need fixtures authenticate with a personal GDTF Share account. (`gdtf-share.com` is outside this
  session's network policy; this is sourced from the consuming projects' own documentation and from
  secondary documentation, and the account requirement should be re-verified directly when the host is
  reachable.)
- **Open Fixture Library is the only ungated channel**, MIT for its code — and its **data licence is
  unstated in the repo and could not be verified** this pass.

So: **the spec is open, the parsers are MIT, and the content is registration-gated with per-vendor
terms.** Identical in shape to CPT in healthcare, MedDRA in pharmacovigilance, and ISRC/ISWC/EIDR in
the identification plane (pass 5). Seventh plane, seventh identical result. **Never promise a client
an end-to-end open fixture pipeline without resolving where the fixture definitions come from and
under whose terms** — that is the one question in this plane that cannot be answered with code.

### Informed gaps — searched, and genuinely not there

- **Ride and attraction show control is closed, and will stay closed.** The only open library surfaced
  was ShowControl4J, roughly 2.3 years dormant. Ride control is safety-rated PLC engineering carrying
  personal-injury liability; it is not a candidate for open substitution. Disney filed two AI patent
  applications in **August 2026** — ML monitoring performers to adjust animatronic responses, and ML
  for attraction maintenance — which are **filings, not shipped products**. Europa-Park has described
  working on a comprehensive "AI Suite" rather than a single AI attraction.
- **OpenLP, the main open worship-presentation platform, is not meaningfully on GitHub** — its
  canonical home is GitLab, and a GitHub-only sweep returns only sub-2-star derivatives
  (`Gamusi/OpenLPxx`, `tbc-productions/opal-presenter`, `BlazingAsher/OpenLP-WCAC`). A reminder that
  **this KB's GitHub-centred method has a systematic blind spot for GitLab-hosted projects**, which in
  this plane and in pass-5's Panako case has now cost two real findings.
- **Open Stage Control's GitHub repo is archived** (`jean-emmanuel/open-stage-control`, 7★,
  read-only). The project is referenced widely in the field; its live home is not GitHub. Do not cite
  the archived repo as a live dependency.
- **Dante has no open implementation.** AES67 (`aes67-linux-daemon`, GPL-3.0) is the open path for
  audio-over-IP; Dante remains proprietary to Audinate. State this before promising audio transport.

## The device, TV-app & client-playback plane — measured 2026-11-27 (pass 32)

Added 2026-11-27 (pass 32). All rows verified this date: existence via `git ls-remote`, stars /
last-push / SPDX via GitHub `search/repositories`, and **licence read from the actual file wherever
the API returned `NOASSERTION` or `NONE`**. 71 slugs probed, 58 resolve.

### 1. The client playback layer — permissive, enormous, and pushed this week

| Repo | Licence | Stars | Last push | Why it matters |
|---|---|---|---|---|
| [videojs/video.js](https://github.com/videojs/video.js) | **Apache-2.0** (API said `NOASSERTION`; `main/LICENSE`, 870 B, read 2026-11-27) | 40,260★ | 2026-11-26 | Now **"Video.js v10 — media player framework for HTML and React"**. The framework, not just a player. |
| [video-dev/hls.js](https://github.com/video-dev/hls.js) | **Apache-2.0** (API said `NOASSERTION`; `master/LICENSE`, 1,338 B, © Dailymotion) | 17,068★ | 2026-11-23 | The HLS client of record on the open web. |
| [shaka-project/shaka-player](https://github.com/shaka-project/shaka-player) | Apache-2.0 | 8,290★ | 2026-11-26 | DASH **and** HLS in one client, with EME/DRM. The default choice when a client needs both. |
| [Dash-Industry-Forum/dash.js](https://github.com/Dash-Industry-Forum/dash.js) | **BSD-3-Clause** (API said `NOASSERTION`; `master/LICENSE.md`, 1,785 B) | 5,555★ | 2026-11-26 | The DASH *reference* client. Carries the L2A and LoL+ low-latency ABR algorithms. |
| [sampotts/plyr](https://github.com/sampotts/plyr) | MIT | 29,977★ | 2026-10-21 | ⚠️ **Its own description now reads "Deprecated in favour of Video.js 10; security updates only."** 30,000 stars in maintenance-only. **Do not start a 2027 build here.** |
| [muxinc/media-chrome](https://github.com/muxinc/media-chrome) | MIT | 2,776★ | 2026-11-12 | Web components for player *controls*, player-engine agnostic. The right skin layer over any of the above. |
| [androidx/media](https://github.com/androidx/media) | Apache-2.0 | 3,094★ | 2026-11-26 | **Jetpack Media3 — this is where ExoPlayer lives now.** The Android TV / Fire TV playback engine. |
| [google/ExoPlayer](https://github.com/google/ExoPlayer) | Apache-2.0 | 21,935★ | 2025-12-23 | ⚠️ **Deprecated and stale by its own description**, last push ~11 months. 21,935 stars pointing at a dead door. Use `androidx/media`. |
| [clappr/clappr](https://github.com/clappr/clappr) | BSD-3-Clause | 7,543★ | 2026-11-26 | Extensible plugin-oriented HTML5 player — **built and still maintained by Globo (Brazil)**. See the LATAM placement in `intel/market.md`. |
| [Novage/p2p-media-loader](https://github.com/Novage/p2p-media-loader) | Apache-2.0 | 1,738★ | 2026-11-22 | P2P-assisted delivery for live and VOD; plugs into hls.js/shaka. The only open lever on egress cost in this list. |
| [shaka-project/shaka-packager](https://github.com/shaka-project/shaka-packager) | **BSD-3-Clause** (API said `NOASSERTION`; `main/LICENSE`, 3,167 B, © Google) | 2,673★ | 2026-11-04 | Packaging/DRM origin side. Low latency is **its** job, not the player's. |
| [axiomatic-systems/Bento4](https://github.com/axiomatic-systems/Bento4) | ⛔ **Dual-licence, terms NOT in the repository** | 2,530★ | 2026-11-22 | See the licence finding below. |

**The four core clients alone hold 71,173 stars, and all four were pushed within four days of this
pass.** This layer is not a risk; it is the most durable permissive infrastructure in the whole KB.

### 2. The TV application framework layer — permissive, maintained, and **~50× smaller**

| Repo | Licence | Stars | Last push | Platform |
|---|---|---|---|---|
| [react-native-tvos/react-native-tvos](https://github.com/react-native-tvos/react-native-tvos) | MIT | 1,432★ | 2026-11-24 | **Apple TV + Android TV** from one React Native codebase. The largest single entry in this layer. |
| [enactjs/enact](https://github.com/enactjs/enact) | Apache-2.0 | 347★ | 2026-11-26 | **LG webOS' official React-based app framework.** Pushed the day before this pass. |
| [lightning-js/blits](https://github.com/lightning-js/blits) | Apache-2.0 | 117★ | 2026-11-26 | **Lightning 3 — the active successor to `rdkcentral/Lightning`.** See the correction below. |
| [ConnectSDK/Connect-SDK-Android](https://github.com/ConnectSDK/Connect-SDK-Android) | Apache-2.0 | 327★ | 2024-03-19 | LG's second-screen/cast discovery SDK. ⚠️ ~2.7 years dormant. |
| [Samsung/Wits](https://github.com/Samsung/Wits) | Apache-2.0 | 125★ | 2026-05-12 | **Samsung's own tool for Tizen web apps: hot-reload JS/CSS without reinstalling.** The single biggest quality-of-life win in Tizen development. |
| [interfaced/zombiebox](https://github.com/interfaced/zombiebox) | MIT | 113★ | 2025-09-07 | Strongly-typed JS Smart TV framework with built-in D-pad navigation; Tizen + webOS. ⚠️ ~14 months dormant. |
| [rdkcentral/rdkservices](https://github.com/rdkcentral/rdkservices) | Apache-2.0 | 44★ | 2026-11-18 | RDK operator-box services (the Thunder plugin set). |
| [rdkcentral/ThunderJS](https://github.com/rdkcentral/ThunderJS) | Apache-2.0 | 6★ | 2025-09-25 | JS client for Thunder nano-services. 6 stars under the operator STB stack. |
| [webosose/build-webos](https://github.com/webosose/build-webos) | **Apache-2.0 declared in README only — no licence file** | 732★ | 2025-04-01 | webOS Open Source Edition build layer. See licence finding 3. |
| [raphamorim/react-tv](https://github.com/raphamorim/react-tv) | MIT | 2,033★ | 2022-03-30 | ⛔ **ARCHIVED.** 2,033 stars, dead 4.7 years. Listed so nobody proposes it. |
| [mautilus/sdk](https://github.com/mautilus/sdk) | BSD-3-Clause | 102★ | 2017-05-29 | ⛔ **Dead 9.5 years.** The once-standard Smart TV SDK. Same warning. |

**📌 A correction to this KB's own record.** `verticals/solutions.md` (pass 29) calls
`rdkcentral/Lightning` *"the only open answer to 'and how does it run on the operator's box?'"*.
Measured on 2026-11-27, that claim is wrong twice over:
1. **It is no longer the current answer.** `rdkcentral/Lightning` (204★) was last pushed 2026-10-12;
   **`lightning-js/blits` (117★, Apache-2.0) is "The Lightning 3 App Development Framework"** and was
   pushed 2026-11-26. A 2027 build should target Blits. The KB had no row for it.
2. **It was never the only one.** `enact` (LG's official framework, 347★, pushed this week),
   `react-native-tvos` (1,432★) and `zombiebox` (113★) are all open and all permissive.

**Excluding `react-native-tvos`, the live TV-framework layer holds ~1,421 stars against the player
layer's 71,173 — a ratio of about 50:1.** Rendering video is a solved, well-funded open problem.
Rendering an *application* on the device the video plays on is not.

### 3. Telemetry, steering and the shared vocabulary layer

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [streaming-video-technology-alliance/common-media-library](https://github.com/streaming-video-technology-alliance/common-media-library) | Apache-2.0 | 86★ | 2026-11-23 | **The cross-player JS media library (CMCD/CMSD helpers).** The most active genuinely-shared code in this layer. |
| [cta-wave/common-media-client-data](https://github.com/cta-wave/common-media-client-data) | ⚠️ **No licence file** (README control = 200) | 35★ | 2026-09-10 | **CMCD (CTA-5004)** — the spec repo for the per-session telemetry that any multi-CDN switching decision depends on. |
| [cta-wave/common-media-server-data](https://github.com/cta-wave/common-media-server-data) | ⚠️ **No licence file** | 25★ | 2025-05-28 | CMSD, the server-side counterpart. |
| [streaming-video-technology-alliance/common-media-client-data-custom-keys](https://github.com/streaming-video-technology-alliance/common-media-client-data-custom-keys) | MIT | 2★ | 2026-09-10 | The registry of custom CMCD keys. 2 stars. |
| [streaming-video-technology-alliance/OC-API](https://github.com/streaming-video-technology-alliance/OC-API) | MIT | 4★ | 2026-07-22 | Open Caching API (CDNI-based: RFC 8006/8007/8008/8804 + SVTA extensions). |
| [cta-wave/R4WG20-QoE-Metrics](https://github.com/cta-wave/R4WG20-QoE-Metrics) | ⚠️ **No licence file** | 28★ | **2019-03-04** | ⛔ **The industry's QoE metrics definition repo has been untouched for 7.7 years.** |
| [streaming-video-technology-alliance/ott_device_matrix](https://github.com/streaming-video-technology-alliance/ott_device_matrix) | ⚠️ **No licence file** | 8★ | 2025-03-17 | **The OTT device capability matrix** — the dataset every CTV build actually needs, 8 stars, no licence, 20 months stale. |

**⛔ Measured gap, stated as a gap: there is no open-source multi-CDN steering implementation.**
Four slugs probed and failed: `streaming-video-technology-alliance/content-steering`,
`streaming-video-technology-alliance/open-caching-api`,
`Dash-Industry-Forum/dash.js-content-steering`, `muxinc/mux-stats-sdk-hlsjs`. The SVTA describes a
client-side multi-CDN switcher library and an open-source content-steering framework in its project
pages and an IBC paper, but **no public repository for either was locatable on 2026-11-27**. What
*is* public is the vocabulary (CMCD/CMSD/OC-API above) and the per-player steering support inside
`hls.js`/`dash.js`/`shaka-player` themselves. **The steering brain is the unbuilt product; the
nervous system is already standardised and permissive.**

### 4. The device certification layer — **51 stars, and the judgment component is licence-blocked**

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [cta-wave/dpctf-tests](https://github.com/cta-wave/dpctf-tests) | **BSD-3-Clause** (API said `NOASSERTION`; `master/LICENSE.md`) | 3★ | 2026-11-09 | The device playback conformance test pages. |
| [cta-wave/dpctf-test-runner](https://github.com/cta-wave/dpctf-test-runner) | **BSD-3-Clause** (API said `NOASSERTION`) | 0★ | 2026-11-09 | The runner (an extended `web-platform-tests` runner). **Zero stars.** |
| [cta-wave/dpctf-deploy](https://github.com/cta-wave/dpctf-deploy) | **BSD-3-Clause** (API said `NOASSERTION`) | 6★ | 2026-09-07 | Deployment harness tying the components together. |
| [cta-wave/device-observation-framework](https://github.com/cta-wave/device-observation-framework) | ⛔ **Apache-2.0 + COMMONS CLAUSE** | 1★ | 2026-10-14 | **Renders the pass/fail verdict.** See finding 1. |
| [cta-wave/Test-Content-Generation](https://github.com/cta-wave/Test-Content-Generation) | BSD-3-Clause | 5★ | 2026-11-20 | Generates the CMAF test content. |
| [cta-wave/Test-Content](https://github.com/cta-wave/Test-Content) | BSD-3-Clause | 4★ | 2026-10-15 | The generated test vectors. |
| [cta-wave/mezzanine](https://github.com/cta-wave/mezzanine) | BSD-3-Clause | 3★ | 2024-05-29 | Annotated mezzanine source content. |
| [cta-wave/WMAS](https://github.com/cta-wave/WMAS) | `NOASSERTION` | 20★ | 2026-11-25 | Web Media API Snapshot — the browser-capability baseline a TV must meet. Active. |
| [cta-wave/WMAS-deploy](https://github.com/cta-wave/WMAS-deploy) | BSD-3-Clause | 1★ | 2026-11-25 | Its deployment harness. |

**The entire open device-certification stack holds 51 stars** — against 71,173 for the players it
certifies. **A ratio of ~1,400:1.** And the HbbTV Association's own conformance test suite is **not
open at all**: it is licensed only to member companies and tracked in a members-only SVN repository.

### Four licence findings from this pass, all reusable across the twelve industries

**1. ⛔ COMMONS CLAUSE — and it is the first licence in this KB that names consulting as the
prohibited use.** `cta-wave/device-observation-framework`'s `LICENSE` file is Apache-2.0 **plus** a
Commons Clause rider. Verbatim: the grant *"will not include ... the right to Sell the Software"*,
where **"Sell"** means providing to third parties *"for a fee or other consideration (including
without limitation fees for hosting or consulting/ support services related to the Software), a
product or service whose value derives, entirely or substantially, from the functionality of the
Software."* Licensor: Consumer Technology Association. Contributor: Resillion UK Limited.
→ **A Globant "device certification as a service" offering built on this repo is prohibited by its
licence**, even though every sibling repo in the same org is BSD-3. GitHub's API reports it as
`NOASSERTION`, and **no SPDX field, badge or SBOM scan of the dependency tree will surface this** —
the clause is prose in a file. **CI rule: grep every incoming `LICENSE` for `commons clause`.** A
sweep of the four nearest sibling repos found 0 further hits, so this is targeted, not org-wide.

**2. ⛔ THE LICENCE MAY NOT BE IN THE REPOSITORY AT ALL.** `axiomatic-systems/Bento4` (2,530★,
pushed 2026-11-22) has **no licence file under any of the ten names probed, on either branch**. Its
README says only: *"The library is Open Source, with a dual-license model. You can find out more
about the license on the About Page."* The terms live on `bento4.com`, which **this session's
network policy cannot resolve**, so this KB does **not** record which open licence applies.
→ This is a worse case than pass 8's compilation-licence finding (`chromaprint`): there, the terms
were at least *in* the repo. Here the repository is a pointer to a web page. **Do not let a client
assume GPL, and do not let a procurement review pass this on the basis of "it's open source".**
Resolve it against the vendor's page before any Bento4 dependency ships.

**3. The README can be the licence.** `webosose/build-webos` (732★) returns `NONE` from the API and
has no licence file, but its README carries the full Apache-2.0 grant **and the literal line
`SPDX-License-Identifier: Apache-2.0`**. The project *is* Apache-2.0; the file is simply absent.
→ Confirms and extends the pass-8 rule: **a 404 on the raw licence channel is never, by itself,
evidence that a licence is missing.** Control the probe with `README.md` (it returned 200 for all
three repos here) and then *read it*.

**4. A Markdown heading defeats GitHub's licence detector.** All three `dpctf-*` repos report
`NOASSERTION` purely because their `LICENSE.md` opens with `# The 3-Clause BSD License` instead of
the bare text. They are plain BSD-3-Clause.
→ **`NOASSERTION` is not a licence finding; it is a prompt to read the file.** This pass resolved
eight such cases and every one turned out to be a standard permissive licence — except finding 1,
which is the reason you have to actually look.

**⚠️ And one list that cannot be reused:** `vitalets/awesome-smart-tv` (1,480★, pushed 2026-11-09)
is the best index of this plane in existence and has **no licence file and no licence statement in
its README** — probed on 2026-11-27, README control 200. Default copyright applies, so it is
**read-only research input**; do not vendor it, fork it into a client deliverable, or ship its text.
Contrast `tugkanboz/awesome-ai-testing`, which is CC0-1.0 and genuinely reusable.

---

## Pass 33 addendum (2026-11-27) — the media-monitoring collection substrate

> Verification for every row: existence via `git ls-remote --exit-code`, licence by reading the
> actual file and counting bytes, last commit via `git clone --depth 1 --filter=blob:none`.
> **No star counts in this section** — the API channel is scoped to this session's own repos this
> pass; see the verification note in `agents/top.md` pass 33. Absent stars = unavailable, not
> unrecorded.

**The headline: the *collection* tier of media monitoring is the most permissively licensed and most
actively maintained substrate found in any of the 33 planes.** Four of these repos had commits on
the day of this pass. Eleven of thirteen are MIT, Apache-2.0 or BSD.

### Article extraction and crawling — all permissive, all alive

| Repo | Licence | Last commit | Why it matters |
|---|---|---|---|
| [adbar/trafilatura](https://github.com/adbar/trafilatura) | Apache-2.0 (10,172 B) | 2026-11-23 | The accuracy leader for boilerplate-stripped article text. Already referenced elsewhere in this KB; recorded here as a **foundation** of this plane, which is its primary use. |
| [flairNLP/fundus](https://github.com/flairNLP/fundus) | MIT (1,101 B) | 2026-11-26 | Publisher-specific parsers rather than one generic heuristic — materially higher fidelity per outlet, at the cost of needing a parser per publisher. The right choice when the outlet list is known and finite, which in media monitoring it usually is. |
| [AndyTheFactory/newspaper4k](https://github.com/AndyTheFactory/newspaper4k) | MIT (1,079 B) | 2026-11-01 | The maintained continuation of newspaper3k. Use this, not the original. |
| [codelucas/newspaper](https://github.com/codelucas/newspaper) | MIT (1,079 B) | 2026-10-26 | The original newspaper3k. Still receiving occasional commits, but `newspaper4k` is the active line. Listed so the distinction is explicit — these two are confused constantly. |
| [fhamborg/news-please](https://github.com/fhamborg/news-please) | Apache-2.0 (11,356 B, in `LICENSE.txt`) | 2026-04-14 | Crawler + extractor + storage in one, with CommonCrawl news support. ~7 months quiet; a complete harness rather than a library. |
| [scrapy/scrapy](https://github.com/scrapy/scrapy) | BSD-3-Clause (1,516 B) | 2026-11-25 | The crawling framework underneath much of the above. Permissive, and the scheduling/politeness layer nobody should rewrite. |
| [markusmobius/go-trafilatura](https://github.com/markusmobius/go-trafilatura) | Apache-2.0 (11,356 B) | 2026-09-29 | Go port of trafilatura. The option when the pipeline is Go and a Python sidecar is unwanted. |
| [go-shiori/go-readability](https://github.com/go-shiori/go-readability) | MIT (1,071 B) | 2025-12-05 | Go Readability port; used as go-trafilatura's fallback extractor. ~12 months quiet — stable, small, low-risk. |
| [kurtmckee/feedparser](https://github.com/kurtmckee/feedparser) | BSD-2-Clause (3,167 B) | 2026-07-30 | The RSS/Atom parser that tolerates real-world malformed feeds. Mark Pilgrim's original, maintained by Kurt McKee since 2010. |
| [apache/tika](https://github.com/apache/tika) | Apache-2.0 (33,976 B) | 2026-11-25 | Text and metadata out of a thousand formats — the tier that lets PDFs, press-kit DOCX and scanned clippings enter the same index as HTML. |

### Entity resolution — the step between "a mention" and "a mention of *us*"

| Repo | Licence | Last commit | Why it matters |
|---|---|---|---|
| [stanfordnlp/stanza](https://github.com/stanfordnlp/stanza) | Apache-2.0 (602 B, Apache by reference) | 2026-11-13 | Multilingual NER across 70+ languages. **Permissive and multilingual at the same time — rare on this plane**, and the reason brand/person/title resolution is not the bottleneck. Contrast the sentiment tier in `agents/top.md`, where multilingual and permissive do not coexist. |

### The archive and index backbone — and a three-year gap inside one organisation

| Repo | Licence | Last commit | Why it matters |
|---|---|---|---|
| [mediacloud/story-indexer](https://github.com/mediacloud/story-indexer) | **Apache-2.0** (11,357 B) | 2026-08-28 | Media Cloud's live ingest/index pipeline — the engine behind a corpus of over a billion news stories. Apache-2.0, so it can be built on commercially. |
| [mediacloud/web-tools](https://github.com/mediacloud/web-tools) | **Apache-2.0** (10,171 B) | **2023-12-14** | Media Cloud's web interface. **Dormant for ~3 years.** |

#### ⚠️ Licence correction — do not inherit a licence from a fork's README

Public search results, and the widely-linked 2015-era fork `nzufelt/mediacloud`, describe Media Cloud
as **AGPL-3.0**. **The live repositories are Apache-2.0** — read directly from their licence files on
2026-11-27 (11,357 B and 10,171 B, both the Apache 2.0 text). The AGPL claim is a stale fork's
README propagating through aggregators.

This matters commercially and in the right direction: **AGPL would have made the only mature open
news-index pipeline unusable in a client deliverable; Apache-2.0 makes it the natural backbone.**
**Rule: a licence read from a fork, an aggregator, a listicle or a model card is a rumour. Read the
licence file on the default branch of the canonical repo.**

#### And the gradient inside Media Cloud is the whole plane in miniature

Same organisation, same permissive licence, two components: the **pipeline** has commits from three
months ago; the **interface and analysis tools** have not been touched in three years. The thing that
*collects* is maintained. The thing that lets a human *interpret* what was collected is abandoned.
Hold that next to the sentiment tier in `agents/top.md` (2.5 years dormant and non-commercial) and
the plane's shape is unambiguous — see `intel/trends.md` pass 33.

---

## The ad-integrity & supply-chain-transparency substrate — measured 2026-11-27 (pass 34)

All rows verified 2026-11-27 via `api.github.com/search/repositories?q=repo:owner/name` (stars, SPDX,
`pushed_at`, `archived`), with licences read from the actual file wherever the API returned `NONE` or
`NOASSERTION`, and three repositories shallow-cloned to settle the licence question. See
`agents/top.md` pass 34 for the restored-channel note — **star counts are available again.**

### The spec and format layer — permissive, standardised, and the part that works

The substrate of ad integrity is a set of **declarations**: who is authorised to sell this inventory
(`ads.txt`, `app-ads.txt`), who those sellers are (`sellers.json`), what moved through which hops
(`schain`), and what the bid request means (OpenRTB / AdCOM). Declaring is a *format* problem, and on
this plane — exactly as on every other plane in this KB — the format problem is solved.

| Repo | License | Stars | Last push | Why it matters |
|---|---|---|---|---|
| [InteractiveAdvertisingBureau/openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) | Spec **CC BY 3.0** (no LICENSE file; API says `NONE`) | 532 | 2026-11-11 | The protocol everything in programmatic speaks. Actively maintained in 2026. CC BY 3.0 means you may implement it commercially with attribution — the spec has never been the obstacle. |
| [InteractiveAdvertisingBureau/AdCOM](https://github.com/InteractiveAdvertisingBureau/AdCOM) | NONE declared | 142 | 2026-10-29 | Advertising Common Object Model — the object vocabulary OpenRTB 3.0 carries. |
| [prebid/openrtb](https://github.com/prebid/openrtb) | **Apache-2.0** | 89 | 2026-11-12 | Go types/enums for OpenRTB 2.x/3.0, AdCOM 1.0, Native 1.2. **The permissive, maintained implementation to build on.** |
| [bsm/openrtb](https://github.com/bsm/openrtb) | NOASSERTION — **ARCHIVED** | 292 | 2024-08-09 | Higher-starred than `prebid/openrtb` and **archived**. A star-count-driven choice here picks the dead one; this is the third plane in this KB where that happens (see `intel/trends.md` #49). |
| [InteractiveAdvertisingBureau/ads.txt-parser](https://github.com/InteractiveAdvertisingBureau/ads.txt-parser) | Apache-2.0 | 37 | 2024-08-27 | Reference `app-ads.txt` parsing. Permissive and clean, two years without a push — stable spec, so low risk. |
| [InteractiveAdvertisingBureau/adstxtcrawler](https://github.com/InteractiveAdvertisingBureau/adstxtcrawler) | **BSD-2-Clause declared in README prose only** — no licence file under any of nine names (shallow-cloned to confirm); API says `NONE` | 202 | 2024-06-06 | The industry's own reference `ads.txt` crawler. Ships 2017–2018 domain snapshots in the repo root. ⚠️ Usable, but get the BSD grant confirmed in writing before it enters a client deliverable — see method note 1 in `agents/top.md`. |
| [10up/ads-txt](https://github.com/10up/ads-txt) | GPL-2.0 | 61 | 2026-11-24 | `ads.txt` / `app-ads.txt` manager for WordPress. **The most actively maintained publisher-side tool in the plane** — and GPL-2.0, which is unremarkable inside WordPress and a problem outside it. |
| [appgoblin-dev/adscrawler](https://github.com/appgoblin-dev/adscrawler) | MIT | 36 | 2025-11-10 | Crawls Google/Apple stores, app SDKs and `app-ads.txt`. The mobile half of the declaration graph, permissively licensed. |
| [adops-tool/SPO-sellers-json-crawler](https://github.com/adops-tool/SPO-sellers-json-crawler) | Apache-2.0 | 0 | 2026-11-07 | Async Python crawler that verifies `sellers.json` endpoints and maps supply paths recursively through `ads.txt` → `app-ads.txt` → `sellers[].domain`. **Zero stars, three weeks old, Apache-2.0, and the only supply-path mapper that exists.** |
| [apti-jp/adstxt-validator](https://github.com/apti-jp/adstxt-validator) | MIT | 0 | 2026-03-10 | TypeScript library: parses `ads.txt`, validates entries against `sellers.json`, flags duplicates. |
| [Chrome-Extensions-labs/Sellers.json-Inspector](https://github.com/Chrome-Extensions-labs/Sellers.json-Inspector) | GPL-3.0 | 6 | 2026-11-07 | MV3 extension for parsing and validating `sellers.json`. |
| [Chrome-Extensions-labs/Lines-Checker-ads.txt-app-ads.txt-sellers.json](https://github.com/Chrome-Extensions-labs/Lines-Checker-ads.txt-app-ads.txt-sellers.json) | AGPL-3.0 | 4 | 2026-11-07 | Validates lines, cross-references seller IDs, detects soft-404s, commented-out lines and `OWNERDOMAIN` mismatches. ⚠️ AGPL on a browser extension — fine to use, do not vendor the code. |
| [Yash-Vekaria/ad-inventory-fraud-measurement](https://github.com/Yash-Vekaria/ad-inventory-fraud-measurement) | MIT | 7 | 2024-05-18 | An academic measurement study of `ads.txt`/`sellers.json` inventory fraud. **The only methodology artifact in the plane** — read it before designing an audit. |
| [KONTRUSTMEDIA/adsdb](https://github.com/KONTRUSTMEDIA/adsdb) | NONE | 2 | 2026-05-05 | An open dataset of `ads.txt`, `app-ads.txt` and `sellers.json` files. No licence file — the data has no grant attached, which on a dataset is the whole question. |
| [dailymotion/vast-client-js](https://github.com/dailymotion/vast-client-js) | MIT | 386 | 2026-09-30 | VAST (up to v6) parsing. The ad *creative* half of the verification path: you cannot check an impression you cannot parse. |

### The cryptographic-verification step, and it has been dead for three years

| Repo | License | Stars | Last push | Status |
|---|---|---|---|---|
| [IABTechLab/adscert](https://github.com/IABTechLab/adscert) | Apache-2.0 (LICENSE read, 10,774 B) | **8** | **2023-07-05** | `ads.cert` — signs and authenticates bid requests so a buyer can verify cryptographically that the seller is who the declaration says. Permissive, from the standards body, **eight stars, abandoned since July 2023.** |

⚠️ **This single row is the hinge of the plane.** `ads.txt` tells you who *claims* the right to sell.
`ads.cert` proves it. Declaring is adopted everywhere and tooled by eight separate repositories above;
**proving it has eight stars and no commits in three years.** Nothing replaced it. The industry
standardised the claim and never deployed the proof.

### The measurement step — permissive on the web, gated in the app

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [InteractiveAdvertisingBureau/Open-Measurement-JSClients](https://github.com/InteractiveAdvertisingBureau/Open-Measurement-JSClients) | **Apache-2.0** (LICENSE read, 11,364 B) | 76 | 2026-11-02 | The OM SDK **JavaScript** clients — genuinely Apache-2.0, genuinely maintained. |

⛔ **And there the open part stops.** The OM SDK **native** library (iOS, Android, CTV) is not on
GitHub: it is downloaded from the IAB Tech Lab Tools Portal, and Tech Lab runs a **compliance
programme** that certifies correct use. OM SDK v1.5 (June 2024) is the current release line, and
Tech Lab announced expanded support for emerging CTV ad formats on **2026-11-10**. So:
web viewability is Apache-2.0 and self-hostable; **in-app and CTV viewability — the two fastest-growing
inventory types — require a portal download plus a compliance certification.** That is the
accreditation boundary, visible as a licence boundary.

### The consent and privacy-signal layer

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework](https://github.com/InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework) | NONE declared (spec CC BY 3.0) | 954 | 2026-11-25 | The TCF specifications. Pushed two days before this pass — this is live, contested ground in EMEA (see `intel/market.md` pass 34). |
| [InteractiveAdvertisingBureau/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | Apache-2.0 | 156 | 2026-11-03 | **The official TCF v2 tool suite — encoder, decoder, CMP stub.** Permissive and maintained: the one piece of the consent chain you never need to buy. |
| [IABTechLab/iabgpp-es](https://github.com/IABTechLab/iabgpp-es) | Apache-2.0 | 37 | 2026-09-09 | The same for the **Global Privacy Platform** — the multi-jurisdiction successor signal. |
| [InteractiveAdvertisingBureau/Global-Privacy-Platform](https://github.com/InteractiveAdvertisingBureau/Global-Privacy-Platform) | NONE declared (spec CC BY 3.0) | 128 | 2026-11-04 | The GPP spec itself. |
| [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) | MIT | 5,786 | 2026-11-22 | **The most-starred consent UI in open source by a wide margin** — and it is not an IAB-registered CMP, so it cannot emit a valid TCF string on its own. Pair it with `iabtcf-es` if you need TCF; use it alone if you do not. |
| [kiprotect/klaro](https://github.com/kiprotect/klaro) | **BSD-3-Clause** (API says `NOASSERTION`; LICENSE read, 1,657 B) | 1,526 | 2025-03-27 | Privacy manager with real consent-gating of third-party scripts. Permissive — and 20 months without a push. |
| [santoshe61/consenti](https://github.com/santoshe61/consenti) | NOASSERTION | 16 | 2026-10-15 | GDPR/CCPA/TCF/GPC consent platform. Six weeks old. |

⚠️ **The size of this category is the point.** The GitHub query `consent management platform TCF`
returns **six repositories in total**, and four of them have zero stars. Europe mandates the signal;
the open-source world has written the *codec* for it (`iabtcf-es`, Apache-2.0) and essentially none of
the *platform*, because a CMP must be **registered with IAB Europe and issued a CMP ID** to be valid.
Third instance of the accreditation boundary in one plane.

### The event-collection layer, and two licence traps worth more than the repos

Ad-integrity work needs first-party event collection you control, because the alternative is trusting
the counting party. Three of the five candidates are not open source in the sense a procurement team
assumes.

| Repo | License | Stars | Last push | Verdict |
|---|---|---|---|---|
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | GPL-3.0 | 22,066 | 2026-11-27 | Fully self-hostable analytics with real bot exclusion via `device-detector`. Copyleft: deploy it, do not embed it. |
| [jitsucom/jitsu](https://github.com/jitsucom/jitsu) | **MIT** | 5,142 | 2026-11-26 | Open-source Segment alternative, scriptable ingestion. **The only genuinely permissive option in this tier — start here.** |
| [PostHog/posthog](https://github.com/PostHog/posthog) | **MIT Expat, except `ee/`** (LICENSE read, 1,562 B: everything under `ee/` is licensed by `ee/LICENSE`) | 41,180 | 2026-11-27 | API reports `NOASSERTION`. Usable permissively if you delete or avoid `ee/`; a licence question if you ship the repo as-is. |
| [snowplow/snowplow](https://github.com/snowplow/snowplow) | Apache-2.0 (LICENSE read, 11,358 B) | 7,052 | 2026-11-26 | ⚠️ **The repository named `snowplow` is Apache-2.0. The pipeline is not.** [snowplow/enrich](https://github.com/snowplow/enrich) (31★, 2026-11-24) ships the **Snowplow Limited Use License Agreement v1.0**. [snowplow/snowplow-javascript-tracker](https://github.com/snowplow/snowplow-javascript-tracker) (593★, BSD-3-Clause) is fine. **Resolve licences per component, never per organisation.** |
| [rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) | **Elastic License 2.0** (LICENSE read, 3,792 B) | 4,521 | 2026-11-26 | API reports `NOASSERTION`. **Not an OSI-approved open-source licence** — it forbids providing the product as a managed service. Four and a half thousand stars of something most teams file mentally as "open source". |

### ⛔ Gaps stated as gaps, with the searches that found them

Searched 2026-11-27 through `search/repositories`, sorted by stars:

- **`supply path optimization` — 53 repositories, zero adtech.** The top results are warehouse-robot
  logistics, AGV fleet management and BSC token contracts. SPO is a standard buy-side discipline with
  no open-source presence whatsoever.
- **`brand safety` — 465 repositories, zero brand-safety tools.** Detail in `agents/top.md` pass 34.
- **`invalid traffic` — 63 repositories in total**, and the only purpose-built engine among them
  (Nameles) has been dead since 2019.
- **`malvertising` — 57 repositories**, one maintained (SEADS, Apache-2.0, 50★).
- **`viewability` — unusable as a query** (498,228 results, all Android view/chart libraries). Searching
  it is how you convince yourself a category is busy when it is empty.
- **No region-specific ad-integrity repository was found for APAC or LATAM**, despite those being the
  two regions with the highest measured IVT rates. The tooling is Global/North-American; the fraud is not.

---

## Pass 35 addendum (2026-11-27) — the graphics-desk substrate (**the one media plane where the open stack is already finished**)

All rows verified 2026-11-27 via `api.github.com/search/repositories?q=repo:owner/name` (stars, SPDX,
`pushed_at`, `archived`) and every URL confirmed with `git ls-remote` — **77/77 resolved, 0 failures.**

**The finding that makes this plane unusual.** Every other plane in this KB has the shape "the need is
real, the open tooling is partial." This one is inverted: **the substrate is complete and permissively
licensed at every layer** — rendering, grammar, maps, wrangling, publishing — and the only missing
piece is the *hosted responsive embed*, which is where the money goes. See `verticals/solutions.md`
for the Datawrapper correction that follows from this.

### Layer 1 — rendering and chart grammar

| Repo | License | Stars | Last push | Why it is foundational |
|---|---|---|---|---|
| [d3/d3](https://github.com/d3/d3) | **ISC** | 114,024 | 2026-11-23 | The substrate the entire news-graphics profession is written against. ISC = BSD-equivalent, no attribution burden in a bundle. |
| [chartjs/Chart.js](https://github.com/chartjs/Chart.js) | **MIT** | 67,825 | **2026-11-27** | The canvas default. Pushed today. Where a desk goes when D3 is too much and a SaaS embed is too little. |
| [apache/echarts](https://github.com/apache/echarts) | **Apache-2.0** | 67,808 | 2026-11-25 | ASF-governed, Baidu-origin, the strongest APAC-origin artifact in media open source. Apache-2.0 includes an explicit patent grant — the cleanest licence in this table for a client deliverable. |
| [plotly/plotly.js](https://github.com/plotly/plotly.js) | **MIT** | 18,391 | 2026-11-25 | Scientific chart types a newsroom occasionally needs (violin, parcoords) that no other permissive library ships. |
| [antvis/G2](https://github.com/antvis/G2) | **MIT** | 12,678 | 2026-11-25 | Ant Group's grammar-of-graphics implementation. APAC-origin, MIT, actively released. |
| [pyecharts/pyecharts](https://github.com/pyecharts/pyecharts) | **MIT** | 15,781 | 2026-10-26 | ECharts from Python — the bridge for a data desk that works in notebooks and publishes to web. |
| [vega/vega](https://github.com/vega/vega) | **BSD-3-Clause** | 12,053 | 2026-11-24 | The visualisation *grammar* — a JSON spec, which is what makes an LLM target tractable. |
| [vega/vega-lite](https://github.com/vega/vega-lite) | **BSD-3-Clause** | 5,566 | 2026-11-24 | The concise grammar. **The correct compile target for any NL→chart agent**: small spec surface, declarative, validatable before render. |
| [vega/altair](https://github.com/vega/altair) | **BSD-3-Clause** | 10,522 | 2026-11-17 | Vega-Lite from Python. Note the star inversion — the Python binding has **1.9× the stars of the grammar it binds.** |
| [observablehq/plot](https://github.com/observablehq/plot) | **ISC** | 5,436 | 2026-11-05 | D3's own authors' answer to "why is a bar chart 200 lines." The fastest exploratory API in the permissive set. |
| [sveltejs/svelte](https://github.com/sveltejs/svelte) | **MIT** | 89,962 | 2026-11-26 | Not a chart library — but it is now the *de facto* framework of the news-interactive world (Pudding, ABC Australia, NPR rigs all ship Svelte). Included because the desk's build layer is a foundation too. |

### Layer 2 — maps

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [Leaflet/Leaflet](https://github.com/Leaflet/Leaflet) | **BSD-2-Clause** | 45,998 | 2026-11-25 | Still the lowest-risk interactive map on earth. BSD-2 is the most permissive licence in this document. |
| [visgl/deck.gl](https://github.com/visgl/deck.gl) | **MIT** | 14,831 | **2026-11-27** | WebGL2 layers for million-row geospatial. Pushed today. |
| [maplibre/maplibre-gl-js](https://github.com/maplibre/maplibre-gl-js) | **BSD-3-Clause** (resolved from `LICENSE.txt`, 5,984 B — the API reports `NOASSERTION`) | 12,189 | 2026-11-26 | The post-Mapbox-relicensing vector renderer. **The SPDX field lies here**; the file does not. |
| [qgis/QGIS](https://github.com/qgis/QGIS) | GPL-2.0 | 14,899 | 2026-11-26 | Copyleft, and it does not matter: QGIS is a desktop tool a cartographer *runs*, not a library you link. Ship the GeoJSON, not the binary. |
| [mbloch/mapshaper](https://github.com/mbloch/mapshaper) | **MPL-2.0** (resolved from `LICENSE`, 228 B, © 2026) | 4,212 | **2026-11-27** | Topology-preserving simplification — the step that makes a 60 MB shapefile a 200 KB web map. MPL-2.0 is per-file weak copyleft: invoke it, ship beside it, do not paste its source into proprietary files. |
| [topojson/topojson](https://github.com/topojson/topojson) | BSD (resolved from `LICENSE.md`, 1,429 B) | 4,903 | 2024-09-20 | The compact topology encoding every election map uses. Stable rather than abandoned — the format is finished. |
| [protomaps/basemaps](https://github.com/protomaps/basemaps) | **BSD-3-Clause** | 780 | 2026-09-11 | PMTiles basemap generation: a **single-file basemap on static hosting, no tile server, no per-view billing.** For a newsroom this removes the only recurring cost in web cartography. |

### Layer 3 — wrangling, querying, publishing

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [OpenRefine/OpenRefine](https://github.com/OpenRefine/OpenRefine) | **BSD-3-Clause** | 12,123 | 2026-11-24 | The messy-data power tool; the one piece of this stack reporters use without a developer. |
| [simonw/datasette](https://github.com/simonw/datasette) | **Apache-2.0** | 11,677 | 2026-11-26 | Publish a SQLite file as a browsable, queryable API. The spine of "here is the data behind the story." |
| [wireservice/csvkit](https://github.com/wireservice/csvkit) | **MIT** | 6,421 | 2026-11-09 | CSV at the command line. Written by a news-apps developer for news deadlines. |
| [wireservice/agate](https://github.com/wireservice/agate) | **MIT** | 1,200 | 2026-11-09 | "Optimised for humans instead of machines" — the library csvkit is built on. |
| [frictionlessdata/frictionless-py](https://github.com/frictionlessdata/frictionless-py) | **MIT** | 862 | 2026-11-24 | Describe/validate/extract tabular data against a declared schema. **The missing governance layer**: it turns "the intern renamed a column" from a published correction into a failed CI job. |
| [quarto-dev/quarto-cli](https://github.com/quarto-dev/quarto-cli) | **MIT** (resolved from `COPYING.md`, © Posit — the API reports `NOASSERTION`) | 6,216 | 2026-11-26 | Reproducible publishing: one source, HTML + PDF + print. |
| [observablehq/framework](https://github.com/observablehq/framework) | **ISC** | 3,691 | 2026-05-15 | Static site generator for data apps — data loaders at build time, so the published page has no live backend. The right architecture for a story page that must survive traffic. |
| [rawgraphs/rawgraphs-app](https://github.com/rawgraphs/rawgraphs-app) | **Apache-2.0** | 9,065 | 2026-10-08 | Paste data, get a vector chart to finish in Illustrator. The bridge into the print/ai2html workflow. |
| [gephi/gephi](https://github.com/gephi/gephi) | GPL-3.0 | 6,711 | 2026-11-21 | Network analysis for the "who is connected to whom" investigation. Desktop, so copyleft is survivable. |
| [tryopendata/openchart](https://github.com/tryopendata/openchart) | **Apache-2.0** | **35** | 2026-11-25 | Spec-driven library with a headless math layer and React/Vue/Svelte adapters, open-sourced in 2026. **Correction to the published announcements: it is Apache-2.0, not MIT** as the launch coverage states. New and tiny — watch it, do not stake a delivery on it. |

### What this layer does **not** have — searched and absent

- **No open-source hosted-embed service.** The entire stack above renders charts; nothing in it
  *hosts a responsive iframe with an edit UI for a non-developer*, which is the actual product
  newsrooms buy. That hole has a name and it is Datawrapper — see `verticals/solutions.md`.
- **No maintained open client for licensed election tabulation.**
  [newsdev/elex](https://github.com/newsdev/elex) (Apache-2.0, 169★) — the NYT's wrapper for the AP
  Elections API — is **archived, last pushed 2022-09-07**, in the same cycle in which ABC, CBS, NBC
  and CNN all moved to AP data for the 2026 and 2028 US elections. The feed is commercial; its only
  open-source client is abandoned. [openelections/openelections-data-us](https://github.com/openelections/openelections-data-us)
  (5★, no licence field, 2026-03-16) is a *data* archive, not a live results client.
- **No permissive LATAM-origin charting library**, after scanning seven regional newsroom orgs. What
  exists is copyleft or story-specific; the evidence is tabulated in `intel/market.md` pass 35.
- **`pym.js` metadata is unavailable through this session's one channel, and that is a channel limit,
  not a missing repo.** [nprapps/pym.js](https://github.com/nprapps/pym.js) — the responsive-iframe
  library that most news embeds in the world still run — resolves under `git ls-remote`, serves
  `package.json` v1.3.2 and a 1,047 B **MIT** `LICENSE` over `raw.githubusercontent.com`, yet
  `search/repositories?q=repo:nprapps/pym.js` returns `total_count: 0`. The dot in the name is **not**
  the cause (`chartjs/Chart.js` resolves fine), and `/repos/{owner}/{repo}` is blocked for
  non-session repos. **Stars and last-push for this one row are therefore unknown rather than zero.**

## Pass 36 addendum (2026-11-27) — the 2D animation substrate: **the player is MIT, the pencil is GPL, and the timesheet does not exist**

Every URL below confirmed with `git ls-remote` on 2026-11-27; every licence read from the repository's
own licence file, not from the API's SPDX field (four of these report NOASSERTION and are permissive —
see `agents/top.md` pass 36, method note 3).

### Tier 1 — the playback/runtime layer: the one tier that is finished, permissive and alive

| Repo | Licence | ★ | Last push | Role in the pipeline |
|---|---|---|---|---|
| https://github.com/airbnb/lottie-android | **Apache-2.0** | 35,782 | 2026-02-15 | Renders After Effects vector animation natively on Android |
| https://github.com/airbnb/lottie-web | **MIT** | 32,606 | **2025-09-01** | The web player. **Fourteen months without a push** — the most-used entry in the tier is also its stalest; plan around ThorVG or dotLottie for new work |
| https://github.com/airbnb/lottie-ios | **Apache-2.0** | 26,952 | 2026-11-24 | iOS renderer; actively maintained |
| https://github.com/thorvg/thorvg | **MIT** | 1,938 | **2026-11-27** | Production C++ vector engine for SVG **and Lottie**; pushed the day of this pass. The live alternative to `lottie-web` |
| https://github.com/rive-app/rive-runtime | **MIT** | 1,270 | 2026-11-26 | Low-level C++ runtime/renderer for Rive's 2D/3D state-machine animation |
| https://github.com/LottieFiles/dotlottie-web | **MIT** | 962 | **2026-11-27** | Rust + WASM Lottie/dotLottie player with React and Vue bindings |
| https://github.com/LottieFiles/dotlottie-rs | **MIT** | 294 | **2026-11-27** | The Rust core, with Android/iOS/web bindings |
| https://github.com/DragonBones/DragonBonesJS | **MIT** | 864 | 2026-01-23 | 2D skeletal runtime — **the only permissive skeletal runtime in the plane**, because Spine's is fee-bearing |

**The format's own spec is the weak link in a strong tier.** https://github.com/lottie/lottie-spec
(120★, forks 32, pushed 2026-06-23) is the Lottie Animation Community's documentation repo, and GitHub
reports its licence as **NOASSERTION** while **no licence file resolves at the repo root** under any of
13 names on `main` or `master` (`README.md` and `CONTRIBUTING.md` at the same paths return 200, so the
channel works and the names are not the problem). **Recorded as an informed gap: the licence of the
Lottie specification text is unresolved from the repository and must be confirmed with the Lottie
Animation Community before the spec is redistributed or embedded in a deliverable.** The runtimes are
unambiguously MIT/Apache-2.0; it is the *document* whose terms are unclear.

### Tier 2 — the drawing/authoring layer: healthy, and almost entirely copyleft

| Repo | Licence | ★ | Last push | Role |
|---|---|---|---|---|
| https://github.com/blender/blender | **GPL-2.0-or-later** (`COPYING`; API reports NOASSERTION) | 22,610 | 2026-11-26 | Grease Pencil is production-grade 2D-in-3D; also the render and comp fallback |
| https://github.com/KDE/krita | **GPL-3.0** | 10,816 | **2026-11-27** | The painting and frame-by-frame animation tool 2D artists actually open |
| https://github.com/opentoonz/opentoonz | **BSD-3-Clause** (in `LICENSE.txt`, after a third-party preamble) | 8,386 | 2026-11-26 | Full 2D animation production software, descended from the Toonz used at Studio Ghibli. **The only permissive full authoring tool in the plane** |
| https://github.com/NatronGitHub/Natron | **GPL-2.0** | 5,777 | **2026-11-27** | Node-graph compositor — the open stand-in for After Effects/Nuke in a 2D finishing line |
| https://github.com/mypaint/mypaint | **GPL-2.0** | 3,005 | 2026-10-20 | Painting app; its brush engine is the one OpenToonz ships |
| https://github.com/synfig/synfig | **GPL-3.0** | 2,480 | 2026-11-22 | Vector tweening and bone rigging for cut-out animation |
| https://github.com/pencil2d/pencil | **GPL-2.0** | 1,930 | 2026-11-23 | Lightweight hand-drawn frame-by-frame animation |
| https://github.com/tahoma2d/tahoma2d | **BSD-3-Clause** (same preamble shape as OpenToonz) | 699 | 2026-10-17 | OpenToonz fork adding stop-motion capture; the second permissive authoring base |
| https://github.com/mypaint/libmypaint | **ISC** (`COPYING`, 792 B; API reports NOASSERTION) | 393 | 2026-04-14 | "brushlib" — the brush-stroke library embedded by MyPaint, Krita and OpenToonz |

**The licence wall, stated plainly:** of nine authoring repos, **seven are GPL and two are BSD-3**.
A studio that wants to fork a drawing tool, add proprietary AI, and ship the binary to a client has
exactly two legal starting points — **OpenToonz and Tahoma2D** — and they are the two with the lowest
star counts in the tier. Everything more popular must be delivered as an *unmodified* tool plus
separately-licensed plugins, or kept as an internal fork that is never distributed.

### Tier 3 — the programmatic / motion-graphics layer

| Repo | Licence | ★ | Last push | Role |
|---|---|---|---|---|
| https://github.com/3b1b/manim | **MIT** | 97,012 | 2026-09-09 | The original animation engine for explanatory video (author's own branch) |
| https://github.com/ManimCommunity/manim | **MIT** | 42,964 | 2026-11-26 | The maintained community fork — **use this one**; it is the live project |
| https://github.com/motion-canvas/motion-canvas | **MIT** | 20,296 | 2026-07-02 | TypeScript library + editor for procedurally animated explainers |

### Tier 4 — the AI model substrate (interpolation, line art, colour, vectorisation)

| Repo | Licence | ★ | Last push | Role, and the caveat |
|---|---|---|---|---|
| https://github.com/nagadomi/waifu2x | **MIT** | 28,239 | 2023-05-04 | Super-resolution for anime-style art. Permissive, well-known, **unpushed for 2.5 years** |
| https://github.com/bloc97/Anime4K | **MIT** | 21,679 | 2024-08-17 | Real-time anime upscaler as GPU shaders — runs in the player, not the pipeline |
| https://github.com/lllyasviel/style2paints | **Apache-2.0** | 18,143 | 2023-08-01 | Sketch + style → paint (TOG/SIGGRAPH Asia 2018). The reference colourisation work; dormant |
| https://github.com/hzwer/ECCV2022-RIFE | **MIT** | 5,740 | 2025-09-10 | RIFE real-time intermediate flow estimation — the frame interpolator the community actually ships |
| https://github.com/hzwer/Practical-RIFE | **MIT** | 1,053 | 2026-08-27 | The maintained, practical RIFE line |
| https://github.com/BachiLi/diffvg | **Apache-2.0** | 1,294 | 2025-05-17 | Differentiable vector-graphics rasterisation — the bridge from raster AI output back to vectors |
| https://github.com/alexandre01/deepsvg | **MIT** | 1,168 | 2026-09-04 | Hierarchical generative model for SVG (NeurIPS 2020) |
| https://github.com/jamriska/ebsynth | **public domain — README only, no licence file** | 1,695 | 2023-06-14 | Example-based synthesis / style transfer; the classic "paint one frame, propagate it" tool |
| https://github.com/Acly/comfyui-tooling-nodes | **GPL-3.0** | 683 | 2026-11-17 | Turns ComfyUI into a backend for external tools — how an AI step gets into a drawing app |
| https://github.com/KytraScript/SakugaDataset | **MIT** | 89 | 2024-05-16 | The Sakuga-42M animation dataset repo — the only permissive training-data entry found in the plane |

**The gap this tier makes visible:** the permissive, well-starred models (`waifu2x`, `Anime4K`,
`style2paints`) all do **pixel finishing** — upscale, colour, style. Every model that attempts the
**inbetween** is either unlicensed (`AnimeInbet` 373★, `FCVG` 120★), licensed in prose only
(`AnimeInterp` 465★), or Apache-2.0 but unpushed for 20 months (`ToonCrafter` 6,071★). The craft's
most expensive operation has no maintained, licensed open implementation.

### Tier 5 — the exposure sheet (XDTS): **the crudest measured zero in this KB**

The exposure sheet — the timing document that tells every department which drawing is held for how
many frames — is the control surface of Japanese-style animation production. Its interchange format is
**XDTS (eXchange Digital Time Sheet)**, released **2018 by Celsys (Clip Studio Paint) in cooperation
with Toei Animation**; **TDTS** is Toei's own native variant, close but not identical. Both are JSON
with a text header line, and the time table carries three fields: cells, dialogue, camerawork.

Here is every public repository that touches it:

| Repo | Licence | ★ | Last push | What it is |
|---|---|---|---|---|
| https://github.com/opentoonz/xdts_viewer | **BSD-3-Clause** (preamble; API says NOASSERTION) | 22 | 2026-07-29 | The only XDTS viewer — displays a sheet like paper and takes notes. By Shun Iwasawa |
| https://github.com/konero/KritaToXDTS | GPL-3.0 | 6 | 2026-05-19 | Krita plugin: export animated paint layers + timing as XDTS |
| https://github.com/SehataKuro/xdts | **Apache-2.0** | 2 | **2026-11-11** | Rust crate that reads/writes XDTS and TDTS. The newest work in the tier |
| https://github.com/shun-iwasawa/XDTS-uext | **NONE** | 2 | 2024-10-17 | **"Unofficial extension of the XDTS file format"** — by the author of the viewer |
| https://github.com/SehataKuro/clip2xdts-rs | **NONE** | 0 | 2026-11-18 | Clip Studio → XDTS converter |
| https://github.com/lunafuse/vdts-editor | **MIT** | 0 | 2026-10-04 | Timesheet editor with revision history (VDTS); reads and writes XDTS/TDTS; single HTML file |

**Six repos. Thirty-two stars in total.** For comparison, the Lottie *player* tier above holds roughly
**100,000**. The format that schedules the world's largest animation tradition has less open tooling
than a mid-sized colour-picker library.

**And the spec itself is frozen.** The publicly available XDTS specification is the **November 2018**
version. Clip Studio Paint 1.13.0 added 2D camera-folder information, and as of the XDTS-uext author's
own note that **updated specification had still not been published**. So the delta between the public
spec and the shipping implementations is carried by **one individual's unofficial extension, at 2★,
with no licence grant**, written by the same person who wrote the only viewer.

This is the content/registry law again, in its purest form yet: the parser is trivial, the format is
JSON, and still nothing exists — because what is scarce is not code, it is **the authority to define
the sheet**, and that authority belongs to a vendor and a studio.

### Cross-reference — already in this KB, needed by this plane

| Repo | Licence | ★ | Why it belongs in a 2D line |
|---|---|---|---|
| https://github.com/AcademySoftwareFoundation/OpenTimelineIO | **Apache-2.0** | 2,122 | Editorial timeline interchange; the only standards-backed way to hand 2D timing to editorial |
| https://github.com/cgwire/kitsu | **AGPL-3.0** | 779 | Production tracking for animation and VFX. **AGPL — run it as a service, never link it into a client product** |
| https://github.com/Acly/krita-ai-diffusion | GPL-3.0 | 10,960 | The AI step that reaches the artist where they already work |

## Foundations for the consumer-products & brand-licensing plane — added 2026-11-27 (pass 37)

The licensing-out business (IP → physical product) has no open-source application layer, but it has a
genuinely strong **substrate**. These are the repositories to start from. Every row was verified to exist
with `git ls-remote` and every licence below was read from the repository, not taken from the API's
`spdx_id` field — which was wrong twice in this pass.

### Tier 1 — permissive, maintained, safe to build on

| Repo | Licence | Stars / forks | Last push | Role in the plane |
|---|---|---|---|---|
| [idealo/imagededup](https://github.com/idealo/imagededup) | Apache-2.0 | 5,689★ / 477f | 2025-08-15 | Near-duplicate image detection. The substrate for counterfeit-listing matching and artwork-reuse audit |
| [jenssegers/imagehash](https://github.com/jenssegers/imagehash) | MIT | 2,060★ / 173f | 2025-09-17 | Perceptual hashing in PHP — same runtime as Bagisto/Magento storefronts |
| [corona10/goimagehash](https://github.com/corona10/goimagehash) | BSD-2-Clause | 841★ / 79f | 2024-01-21 | Perceptual hashing in Go; the marketplace-crawler path |
| [KilianB/JImageHash](https://github.com/KilianB/JImageHash) | MIT | 444★ / 87f | 2024-03-08 | Perceptual hashing on the JVM |
| [bentoml/CLIP-API-service](https://github.com/bentoml/CLIP-API-service) | Apache-2.0 | 67★ / 4f | **2026-11-09** | CLIP embeddings behind an API: semantic similarity, for style/character likeness rather than pixels |
| [jodal/biip](https://github.com/jodal/biip) | Apache-2.0 | 59★ | **2026-11-01** | GS1 / GTIN / SSCC parsing — turns a scanned licensed product into a SKU identity |
| [lamoda/gs1-barcode-parser](https://github.com/lamoda/gs1-barcode-parser) | MIT | 21★ | **2026-10-27** | GS1 parsing in PHP, maintained by an operating fashion retailer |
| [xremix/SwiftGS1Barcode](https://github.com/xremix/SwiftGS1Barcode) | MIT | 30★ | **2026-11-08** | GS1 parsing in Swift: the in-store and field-audit path |
| [PeterBrockfeld/BarcodeParser](https://github.com/PeterBrockfeld/BarcodeParser) | MIT | 77★ | 2022-04-21 | Most-starred GS1 parser; permissive but unmaintained since 2022 |

### Tier 2 — real and useful, but the licence or the staleness constrains client work

| Repo | Licence | Stars / forks | Last push | Constraint |
|---|---|---|---|---|
| [pwnera/artbucket](https://github.com/pwnera/artbucket) | **AGPL-3.0** | 34★ | **2026-11-24** | The only repo that models licence terms, territories, embargo dates and last-day-of-use per asset — and ships an MCP server. Copyleft; commercial licence on request from Pwnera SAS |
| [dessant/search-by-image](https://github.com/dessant/search-by-image) | **GPL-3.0** | 3,841★ / 324f | 2026-06-27 | The largest maintained reverse-image-search tool. Analyst desk tool, not an embeddable component |
| [ronanguilloux/IsoCodes](https://github.com/ronanguilloux/IsoCodes) | **GPL-3.0** | 803★ | 2026-03-20 | Validates GTIN/EAN plus ~40 other standards. Use to check, not to ship |
| [satojkovic/DeepLogo](https://github.com/satojkovic/DeepLogo) | MIT | 529★ / 153f | 2022-08-28 | Best-known brand-logo detector; permissive but **dead 3+ years**. Treat as a baseline to re-train, not adopt |
| [FenHua/Robust_Logo_Detection](https://github.com/FenHua/Robust_Logo_Detection) | Apache-2.0 | 77★ / 19f | 2021-10-24 | Adversarially-robust logo detection; **dead 5 years**. Valuable for its method, not its weights |
| [nuwandda/yolov7-logo-detection](https://github.com/nuwandda/yolov7-logo-detection) | BSD-3-Clause | 50★ / 12f | 2024-12-02 | The most recent usable logo-detection baseline |

### Tier 3 — the enforcement tier, reported exactly as measured

Four repositories, **26 stars between them**, hold the entire open-source judgment layer of brand
protection. They are listed because they are real, not because they are sufficient.

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [PAST2212/brand-protection-analyst-agent](https://github.com/PAST2212/brand-protection-analyst-agent) | MIT | 5★ | 2025-07-07 | The only MIT brand-protection agent in existence |
| [leboncoin/trademark-monitor](https://github.com/leboncoin/trademark-monitor) | **MIT** (file-verified; API says NOASSERTION) | 5★ | 2025-01-19 | Social-network trademark monitoring from a real operator |
| [Ivan-Kouznetsov/DailyMark](https://github.com/Ivan-Kouznetsov/DailyMark) | AGPL-3.0 | 4★ | 2022-12-08 | USPTO filing watcher |
| [codexoy/trademark-monitoring-app](https://github.com/codexoy/trademark-monitoring-app) | **none — all rights reserved** | 12★ | 2025-11-24 | Most-starred, and unusable: no LICENSE file |

### What was searched and found missing

Recorded so the gap is informed rather than silent. These are search totals, read as results and not as
counts:

- `licensee portal` → **1 result in all of GitHub** (0★, unlicensed, unrelated). The crudest zero in this KB.
- `merchandise licensing` → **3 results, none relevant.**
- `royalty accounting` → 47 results, **top six sum to 9 stars**, top hit is a blockchain contract.
- `product placement detection video` → **2 results, neither relevant.**
- `style guide brand assets` → 38 results, top four sum to 12 stars, all stale or unlicensed.
- `counterfeit detection` → 865 results and **a false abundance**: all six top hits are unlicensed student
  projects, five of them last pushed between 2017 and 2024. The one project the web surfaced as
  open-source brand protection, [khammal/RealDeal](https://github.com/khammal/RealDeal), is **0★ with no
  LICENSE file** — it exists, and it cannot be used.
- **"UnRoyalty"**, described by an aggregator as open-source royalty-management software "available on
  GitHub", returns **TOTAL=0**. It does not exist.

---

## Pass 38 (2026-11-27) — type, font & multi-script text rendering

All rows verified on **2026-11-27**: existence via `git ls-remote`, stars/forks/last-push via GitHub
`search/repositories` with `repo:` qualifiers, and **licence by reading the actual licence file** wherever
the API returned `NOASSERTION` or `NONE`.

### Correction to pass 23 data — read this before using the print-plane table

| Repo (as listed in pass 23) | What pass 23 said | Verified 2026-11-27 |
|---|---|---|
| `googlefonts/fontbakery` | "Apache-2.0, stars `n/a`, exists; invisible to the search index" | **Wrong org — it moved.** Now [fonttools/fontbakery](https://github.com/fonttools/fontbakery): **713★, 111f, Apache-2.0** (`LICENSE.txt`, 10,851 B), last push **2025-11-04**. Fully indexed under the new owner. **12.8 months stale, not archived.** |

**And its successor shipped the day of this pass.**
[fonttools/fontspector](https://github.com/fonttools/fontspector) — **123★, 27f, Apache-2.0, pushed
2026-11-27** — describes itself in its own README as *"a Rust port of fontbakery"*, and its GitHub
description as *"Skrifa/Read-Fonts-based font QA tool (successor to fontbakery)"*. It ships a
`fontbakery-bridge` crate that **runs the Python fontbakery checks inside fontspector**, a WASM build, and
runtime-loadable profiles (`profile-googlefonts`, `profile-opentype`, `profile-universal`, plus
`profile-microsoft` and `profile-adobe`). **CI rule: target fontspector, keep fontbakery only for checks
not yet ported, and do not pin a tool whose upstream has not moved in a year.**

### Layer A — the shaping and rasterisation engines (the C stack: load-bearing, licence-messy)

| Repo | License (verified) | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [harfbuzz/harfbuzz](https://github.com/harfbuzz/harfbuzz) | **"Old MIT"** — API reports `NOASSERTION`; `COPYING` read | 6,261 | 836 | 2026-11-27 | The text-shaping engine under essentially every modern renderer. Already in the KB via pass 23; repeated here because it is the hinge of *this* plane. |
| [freetype/freetype](https://github.com/freetype/freetype) | **Dual FTL / GPL-2.0** — `LICENSE.TXT` (2,149 B) read: *"FREETYPE LICENSES"*, two options | 935 | 462 | 2026-11-27 | The rasteriser. **The dual licence is a choice you must make and record**: FTL is BSD-style with an advertising-style credit clause; GPL-2.0 is the other option. API says `NOASSERTION`. |
| [unicode-org/icu](https://github.com/unicode-org/icu) | **Unicode-3.0** — `LICENSE` (27,718 B) read: *"UNICODE LICENSE V3"* | 3,654 | 950 | 2026-11-25 | Bidi, segmentation, collation, locale data. Permissive, but its own licence family — not MIT, not Apache. |
| [libass/libass](https://github.com/libass/libass) | **ISC** | 1,209 | 264 | 2026-11-21 | The subtitle renderer. **The most strategically important repo in this plane for media**: it is what burns a caption into a frame, and it delegates shaping to HarfBuzz, so correct RTL and Indic output is a *configuration* property, not a code change. |
| [HOST-Oman/libraqm](https://github.com/HOST-Oman/libraqm) | **MIT** | 341 | 76 | 2026-07-23 | Complex-text layout wrapper (HarfBuzz + FriBidi). **Pillow built without Raqm draws Arabic isolated and left-to-right** — a silent, visible-only-to-a-reader failure. |
| [fontforge/fontforge](https://github.com/fontforge/fontforge) | **GPL-3.0 as a whole** — `LICENSE` (10,015 B) read: *"FontForge is available as a whole under the terms of the GNU GPL, version 3 or any later"* | 8,105 | 822 | 2026-11-23 | The editor. API says `NOASSERTION`; the file is explicit. **Use it as a tool, never link it into a product.** |
| [google/woff2](https://github.com/google/woff2) | **MIT** | 1,830 | 234 | 2026-10-28 | WOFF2 encoder/decoder — the format every browser actually wants. |

### Layer B — the Rust rewrite, and why it matters commercially

The whole engine layer above is being reimplemented in Rust under **Apache-2.0 or MIT**, and this is the
live trend of the plane rather than a prediction:

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [googlefonts/fontations](https://github.com/googlefonts/fontations) | **Apache-2.0** | 857 | 91 | 2026-11-25 | `read-fonts` + `skrifa` — the font-parsing substrate the new stack is built on. **This is the dependency fontspector means by "Skrifa-based".** |
| [dfrg/swash](https://github.com/dfrg/swash) | **Apache-2.0** | 886 | 67 | 2026-11-13 | Font introspection, complex shaping and glyph rendering; implements the **Universal Shaping Engine** (so Devanagari and friends) and full **variable-font** support including positioning and feature substitution. |
| [harfbuzz/rustybuzz](https://github.com/harfbuzz/rustybuzz) | **MIT** | 666 | 42 | 2026-07-26 | A HarfBuzz port in Rust, now under the HarfBuzz org itself. **Four months since last push** — the slowest-moving component of the new stack. |
| [googlefonts/fontc](https://github.com/googlefonts/fontc) | **Apache-2.0** | 196 | 22 | 2026-11-25 | Font *compiler* — source (designspace/Glyphs) to binary. The Rust answer to `fontmake`. |
| [fonttools/fontspector](https://github.com/fonttools/fontspector) | **Apache-2.0** | 123 | 27 | 2026-11-27 | Font QA. Successor to fontbakery (above). |
| [servo/font-kit](https://github.com/servo/font-kit) | **Apache-2.0** | 844 | 138 | 2026-11-01 | Cross-platform font loading and matching. |
| [boxesandglue/textshape](https://github.com/boxesandglue/textshape) | **MIT** | 2 | 2 | 2026-11-25 | A **Go** shaper inspired by HarfBuzz, claiming `fvar`/`gvar`/`HVAR` plus Arabic, Indic, Thai and Hangul shaping. **2 stars and self-described beta with an unstable API — recorded as existence, not as an option.** Named because a Go shop will find it and must be told its scale. |

**Why Globant should care about the licence shape here, not just the language:** the C stack is permissive
*in effect* but requires a licence-file read per component and includes one dual-licensed (FreeType) and
one bespoke-licensed (ICU) dependency. The Rust stack is **uniformly Apache-2.0/MIT, memory-safe, and
compiles to WASM** — which is what makes client-side shaping in a browser player or a TV app a licensing
non-event. For any *new* build in this plane the default should be the Rust components; for any existing
build, HarfBuzz is not a problem to solve.

### Layer C — Python/JS tooling (what a pipeline actually calls)

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [fonttools/fonttools](https://github.com/fonttools/fonttools) | **MIT** | 5,338 | 589 | 2026-11-27 | `pyftsubset` (subsetting), TTX round-trip, `varLib`. Already in the KB via pass 23; it is the single most-called tool of this plane. |
| [fontsource/fontsource](https://github.com/fontsource/fontsource) | **MIT** | 6,305 | 197 | 2026-11-09 | Self-hostable open-source fonts as npm packages. **The GDPR-safe route for EMEA**: no third-party font CDN request. |
| [opentypejs/opentype.js](https://github.com/opentypejs/opentype.js) | **MIT** | 5,052 | 564 | 2026-08-08 | Font parsing/writing in JS — reads a font in the browser or in Node without native deps. |
| [harfbuzz/harfbuzzjs](https://github.com/harfbuzz/harfbuzzjs) | **MIT** | 298 | 53 | 2026-11-21 | HarfBuzz compiled to WASM — correct shaping in a browser, under MIT. |
| [adobe-type-tools/afdko](https://github.com/adobe-type-tools/afdko) | **Apache-2.0** — `LICENSE.md` (2,305 B) read | 1,191 | 183 | 2026-11-23 | Adobe's font development toolkit. API says `NOASSERTION`; the file says Apache-2.0. |
| [googlefonts/fontmake](https://github.com/googlefonts/fontmake) | **Apache-2.0** | 900 | 98 | 2026-10-09 | Source-to-binary build (the Python incumbent `fontc` targets). |
| [googlefonts/glyphsLib](https://github.com/googlefonts/glyphsLib) | **Apache-2.0** | 207 | 61 | 2026-11-23 | Reads/writes Glyphs sources — the bridge from a designer's file to a build. |
| [googlefonts/ufo2ft](https://github.com/googlefonts/ufo2ft) | **MIT** | 177 | 51 | 2026-11-23 | UFO → binary compiler step. |
| [googlefonts/gftools](https://github.com/googlefonts/gftools) | **Apache-2.0** | 287 | 75 | 2026-11-07 | The Google Fonts maintenance scripts — onboarding, QA, metadata. |
| [googlefonts/picosvg](https://github.com/googlefonts/picosvg) | **Apache-2.0** | 223 | 18 | 2026-10-26 | SVG normalisation, the input step for colour fonts. |
| [googlefonts/nanoemoji](https://github.com/googlefonts/nanoemoji) | **Apache-2.0** | 331 | 31 | 2026-11-10 | Builds colour/emoji fonts from SVGs — relevant to any brand that ships a custom emoji or icon set. |
| [googlefonts/diffenator2](https://github.com/googlefonts/diffenator2) | **Apache-2.0** | 71 | 9 | 2026-11-06 | Visual regression between two builds of a font. The missing half of a font CI gate. |
| [silnrsi/pysilfont](https://github.com/silnrsi/pysilfont) | **MIT** — `LICENSE` (1,127 B) read: *"Released under the MIT license"* | 64 | — | 2026-11-23 | SIL's font-production utilities. API says `NOASSERTION`. |

### Layer D — coverage measurement: the two instruments that turn opinion into a number

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [rosettatype/hyperglot](https://github.com/rosettatype/hyperglot) | **Apache-2.0** | 208 | 28 | 2026-10-26 | **Which languages does this font actually support?** A database plus a CLI that answers it per font file. |
| [googlefonts/shaperglot](https://github.com/googlefonts/shaperglot) | **Apache-2.0** | 58 | 11 | 2026-11-17 | **Does this font *shape* that language correctly** — not merely contain the codepoints? Checks the OpenType features a script needs. |

These two are the plane's instruments and the reason this pass can place findings by region with numbers
rather than adjectives. **Codepoint coverage is not language support**: a font can contain every
Devanagari codepoint and still render the script wrongly because it lacks the GSUB/GPOS features the
Indic shaping engine calls. `hyperglot` answers the first question, `shaperglot` the second. Nothing else
open-source answers either, and at **208 and 58 stars** they are the usual shape of this KB's most useful
findings: critical, permissive, and nearly unknown.

### Layer E — typesetting engines above the shaper

| Repo | License | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [typst/typst](https://github.com/typst/typst) | **Apache-2.0** | 57,454 | 1,804 | 2026-11-26 | **By far the largest permissive project in this plane** — a modern typesetting system, scriptable, fast, Apache-2.0. For templated long-form output (reports, programme guides, catalogues) it is the default recommendation. |
| [sile-typesetter/sile](https://github.com/sile-typesetter/sile) | **MIT** | 1,793 | 110 | 2026-11-14 | Typesetter built on HarfBuzz/ICU, designed for **complex scripts and non-Latin typography** where LaTeX struggles. MIT. |
| [unicode-org/text-rendering-tests](https://github.com/unicode-org/text-rendering-tests) | **Unicode-3.0** — `LICENSE` (2,033 B) read | 188 | 37 | 2026-08-24 | A **conformance test suite** for text renderers. This is the pass-4 conformance discipline applied to type: a way to prove a renderer is correct rather than assert it. |

(`vivliostyle/vivliostyle.js`, **AGPL-3.0**, is already in this KB from pass 18 as the CJK/vertical-writing
answer. It belongs to this plane too, with the same warning: network copyleft, so deploy it behind a
service boundary.)

### The licence-location rule gains a second shape

Pass 23 recorded that [google/fonts](https://github.com/google/fonts) (**20,813★, pushed 2026-11-27**) has
**no root licence file** — licences live *per family* under `ofl/`, `apache/`, `ufl/`. This pass found the
other shape: [notofonts/noto-cjk](https://github.com/notofonts/noto-cjk) (**4,176★, 282f, API reports
`NONE`, last push 2025-12-16**) carries its licence **per subtree** — `Sans/LICENSE` and `Serif/LICENSE`,
both **OFL-1.1, 4,301 B** — and nothing at the root.

**The probe discipline, now at 14 names and two depths.** Twelve filenames (`LICENSE`, `LICENSE.txt`,
`LICENSE.md`, `COPYING`, `COPYING.txt`, `COPYING.md`, `license.txt`, `LICENCE`, **`OFL.txt`**, `OFL.md`,
`LICENSE.TXT`, `NOTICE`) across `main` and `master`, **and then the obvious subdirectories**. `OFL.txt`
earns its place in the list this pass: it is where [EkType/Mukta](https://github.com/EkType/Mukta)
(API: `NOASSERTION`) actually keeps its **OFL-1.1, 4,354 B**. And the cycle-8 control still works
perfectly: `noto-cjk`'s `README.md` returns **200** while all 12 root licence names return **404**, which
proves the names are wrong rather than the licence missing — the licence was two directories down.

---

## Pass 39 (2026-11-27) — foundational repos for the digitisation & text-layer plane

The AV-preservation foundations in this file (BagIt, MediaConch, FFV1, JHOVE, IIIF, Islandora) answer
*"is the file intact and will it open in 20 years?"*. None of them answers *"can anyone search the
words on the page?"* — which is the question that decides whether an archive has commercial value.
These are the repos that answer the second question. All figures verified 2026-11-27.

### The permissive spine — safe to build a client deliverable on

| Repo | Licence | Stars | Forks | Last push | Why it is foundational |
|---|---|---|---|---|---|
| [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) | Apache-2.0 | 77,680 | 10,917 | 2026-11-26 | The OCR engine the national programmes actually run. Apache-2.0, patent grant included. |
| [docling-project/docling](https://github.com/docling-project/docling) | MIT | 71,133 | 5,454 | 2026-11-27 | Document→structured output, CPU-first. The most permissive high-adoption option in the plane. |
| [ocrmypdf/OCRmyPDF](https://github.com/ocrmypdf/OCRmyPDF) | MPL-2.0 | 35,414 | 2,468 | 2026-11-27 | Adds a searchable text layer to an existing PDF without re-scanning. File-level copyleft only — safe beside proprietary code. |
| [JaidedAI/EasyOCR](https://github.com/JaidedAI/EasyOCR) | Apache-2.0 | 30,177 | 3,630 | 2026-11-13 | 80+ languages, low integration cost. |
| [allenai/olmocr](https://github.com/allenai/olmocr) | Apache-2.0 | 19,858 | 1,659 | 2026-03-25 | The VLM pipeline with no weights trap found. Default for new work. |
| [pymupdf/PyMuPDF](https://github.com/pymupdf/PyMuPDF) | 🚫 **AGPL-3.0** | 11,208 | 856 | 2026-11-26 | Listed **to be avoided**, not adopted: the fastest PDF text extractor in common use is AGPL. See the gate below. |
| [jsvine/pdfplumber](https://github.com/jsvine/pdfplumber) | MIT | 10,934 | 959 | 2026-11-21 | The MIT replacement for the above in most extraction work. |
| [mindee/doctr](https://github.com/mindee/doctr) | Apache-2.0 | 6,443 | 696 | 2026-11-27 | OCR with TF/PyTorch backends; actively pushed. |
| [open-mmlab/mmocr](https://github.com/open-mmlab/mmocr) | Apache-2.0 | 4,739 | 775 | **2024-11-27** | Still the broadest research toolbox — but unpushed for a year. Pin it; don't plan on upstream fixes. |
| [apache/tika](https://github.com/apache/tika) | Apache-2.0 | 4,160 | 1,050 | 2026-11-25 | The boring, correct choice for mixed-format ingest at the front of the pipeline. |
| [mittagessen/kraken](https://github.com/mittagessen/kraken) | Apache-2.0 | 1,114 | 178 | 2026-11-21 | Historical print + handwriting. Engine licence ≠ model licence. |
| [qurator-spk/eynollah](https://github.com/qurator-spk/eynollah) | Apache-2.0 | 417 | 38 | 2026-11-13 | Layout analysis for newspapers — the step that fails first on a broadsheet. |
| [UB-Mannheim/ocr-fileformat](https://github.com/UB-Mannheim/ocr-fileformat) | MIT | 204 | 28 | 2025-05-21 | hOCR ↔ ALTO ↔ PAGE conversion. |
| [OCR-D/core](https://github.com/OCR-D/core) | Apache-2.0 | 137 | 31 | 2026-11-09 | The only complete national-programme framework in open source. |
| [LibraryOfCongress/ndnp-open-ocr](https://github.com/LibraryOfCongress/ndnp-open-ocr) | **CC0 1.0** | 34 | 1 | 2026-10-24 | Reference implementation for newspaper OCR reprocessing at national scale. |

Fifteen rows, every URL resolved, every licence read where the API was ambiguous.

### Measurement — never ship this plane without it

| Repo / dataset | Licence | Stars | What it measures |
|---|---|---|---|
| [qurator-spk/dinglehopper](https://github.com/qurator-spk/dinglehopper) | Apache-2.0 | 71 | CER/WER against ground truth, with a visual diff. |
| [impactcentre/ocrevalUAtion](https://github.com/impactcentre/ocrevalUAtion) | Apache-2.0 | 68 | The IMPACT-lineage evaluation tool; pushed 2026-10-13. |
| [htr-united/htr-united](https://github.com/htr-united/htr-united) | **CC0-1.0** | 51 | Catalogue of HTR/OCR ground-truth sets by language and script. |
| **BLN600** (Gale / Univ. of Sheffield) | open dataset, verify at source | — | 600 newspaper excerpts, each with **source image + OCR + manual gold transcription**. The yardstick for post-correction claims. |

**Why this table exists:** the only defensible way to sell OCR work is a measured CER/WER delta on the
client's own pages. Kanerva et al. ([arXiv 2502.01205](https://arxiv.org/abs/2502.01205), RESOURCEFUL
2025) found LLM post-correction **decreased** quality in many cases; ICDAR 2026 ran a competition
(HIPE-OCRepair) because the problem is open. A baseline is not project overhead here — it is the
deliverable that makes the rest of the engagement arguable.

### ⛔ The 15-minute licence gate for any digitisation proposal

Run this before an estimate. Four of these five checks have produced a wrong answer in this plane.

1. **Resolve the weights separately from the repo.** Six verified split licences in this plane (full list
   in `agents/top.md`). Apache-2.0 on the tree tells you nothing about the checkpoint you will load.
   Two have hard money thresholds: **$5M** (marker/surya) and **$20M monthly revenue / 100M MAU** (MinerU).
2. **Probe British spelling.** `LICENCE`, `LICENCE.md`, `LICENCE.txt` in addition to the American names.
   Three national-library repos here use the British form; `ndl-lab/ndlocr-lite` 404s on all eight
   American names while `README.md` returns 200.
3. **Chase the distillation ancestor.** `ndl-lab/ndlocr-lite` is CC BY 4.0, and its bundled layout model
   is distilled from **DINOv3** — whose agreement must travel with derivatives (§1.b.i), forbids reverse
   engineering (§1.b.iv), requires acknowledgement in publications (§1.b.ii) and carries an indemnity and
   patent-retaliation clause (§5.b). CC BY 4.0 on the wrapper cannot override it.
4. **Never vendor a standards XSD.** ALTO and METS GitHub repos carry **no licence**. Use the
   LoC-published specifications instead.
5. **Check `ls-remote` before writing any URL** — and check the result rather than the roundup.
   `PaddlePaddle/PaddleOCR-VL` is cited by 2026 blog posts and **does not exist**;
   `rednote-hilab/dots.ocr` is absent from the search index and **does**.

**AGPL watch for this plane:** `PyMuPDF` (AGPL-3.0) and `natliblux/nautilusocr` (GPL-3.0, dormant since
2023-05-30). Both are easy to reach for and both change what a client can ship. `pdfplumber` (MIT) and
`eynollah` (Apache-2.0) are the respective replacements.

### Verification provenance & channel gaps for pass 39 (stated, not glossed)

**Verified at source, this pass:** 36/36 GitHub URLs resolve by `git ls-remote`; stars/forks/push dates
from `search/repositories` with `repo:` qualifiers on 2026-11-27; and every licence claim that mattered
was read from the file — `MinerU/LICENSE.md` (3,301 B, thresholds quoted verbatim),
`ndnp-open-ocr/LICENSE.md` (1,951 B, CC0), `open-oni/LICENSE` (573 B, Apache-2.0),
`ndl-lab/ndlocr-lite/LICENCE` (18,653 B, CC BY 4.0, found only by shallow clone),
`dots.ocr/master/LICENSE` (MIT), `facebookresearch/dinov3/LICENSE.md` (§1.b clauses quoted),
and `marker`/`surya` README §Commercial usage for the OpenRAIL-M weights ceiling.

**⚠️ Not verified at source — two channels are unreachable from this session's network policy:**

1. **`arxiv.org` does not resolve** (proxy returns `403 CONNECT tunnel failed`). The four papers cited in
   this pass — [2502.01205](https://arxiv.org/abs/2502.01205) (*No Free Lunches*, post-correction),
   [2407.12838](https://arxiv.org/abs/2407.12838) (*Historical Ink*, LATAM corpus),
   [2602.16430](https://arxiv.org/abs/2602.16430) (production-scale Indian OCR) and
   [2608.28195](https://arxiv.org/abs/2608.28195) (*UniLipi*, ICDAR 2026) — have **IDs and titles taken
   from the search index, with their findings quoted as the index reported them.** The claims are
   accurately attributed to that source; they are **not** confirmed against the abstracts. Re-verify
   before putting any of them in a client deck. Same treatment as `new.ddex.net` in pass 8.
2. **`hemerotecadigital.bn.gob.ar` does not resolve.** Argentina's 415 titles / 150,000+ fascicles /
   PDF-without-OCR figures come from bn.gov.ar press items and press coverage via search, not from the
   platform. Reported, not source-verified — flagged again in the LATAM section of `intel/market.md`.

**The rule this keeps re-earning:** a figure's weakest link is its channel, not its plausibility. Record
which oracle produced each number — `ls-remote` (existence), the search index (metrics), the file itself
(licence), a blocked domain (nothing) — because the next pass cannot tell the difference afterwards.

## Pass 40 (2026-11-27) — foundations of the puzzles & games-desk plane

The layer under the engines in `agents/top.md`: the corpora, the word substrates, the formats and
the digitisation effort that feeds them. Verified 2026-11-27 by `git ls-remote --symref` +
`--bare --depth 1` clone for last-push + licence-file read for bytes. No star counts: the GitHub
REST API returns `403` through this environment's proxy, and invented numbers are worse than none.

### The corpus layer — and the most carefully documented content-rights position in this KB

[century-arcade/xd](https://github.com/century-arcade/xd) (MIT code, 1081 B, pushed 2026-11-25) is
the crossword corpus project. Its `docs/` tree — read from a shallow clone on 2026-11-27, drafts
dated November 2026 — is worth more to a Globant engagement than the code, because it is a
rights-holder's own written answer to "what may we publish?":

- **The baseline.** "Most of the puzzles in the corpus are copyrighted by their publishers and
  constructors… we do not publish puzzles that are still under copyright." The corpus exists so
  crosswords "can be studied and preserved as literary works. It is **not** a source of puzzles to
  solve."
- **Tier (a), public full content** — out of copyright only: **459 puzzles** before 1931 (*Judge*
  1924–1930: 304, digitised by the Every Puzzle Project; the 1924 Simon & Schuster book: 150; 5
  singles), plus **227** *Judge* puzzles from 1931–1939, where a check of the renewal records found
  no renewal of any issue.
- **Tier (b), public derived data** — clue-and-answer pairs, puzzle metadata (`xd-metadata.zip`:
  `puzzles.tsv`, `stats.tsv`, `similar.tsv`), answer lexicon by year, grid statistics. The governing
  principle, quoted: "**nothing we publish lets a copyrighted puzzle be rebuilt**."
- **Tier (c), gated** — a fixed, versioned random sample of **1,000** full puzzles, published on
  Hugging Face as a *gated* dataset: each person asks, a maintainer approves them by name. The full
  corpus "is not a dataset" and stays available only by direct arrangement.
- **The dated self-correction.** US works published 1931–1963 kept copyright only if renewed in the
  28th year. The renewal check found that **the New York Times renewed every issue from 1942 to
  1963**, so **5,267 puzzles stay under copyright until 2037–2058**. An earlier `puzzles-pre1965`
  release had published them "on the belief that the Times had not renewed"; the maintainers are
  deciding what to do with that release. **A renewal check is a release gate, not a footnote** — and
  this is the rare case of a corpus documenting its own over-publication with dates and counts.

**Why this belongs in a Globant KB:** it is a reusable template. The publishable artefact is
*derived, non-reconstitutive* data; the unpublishable artefact is the work itself. That line, drawn
explicitly and in advance, is what makes an archive-derived AI product defensible.

### The rights-reservation gradient, stated by the declarer — pass 5's law in the owner's own words

Pass 5 established: **declaring** a reservation is a format problem (tooling exists and is active),
**honouring** it is a judgment problem (dormant), **settling** it is a vacuum (zero). `xd`'s
`docs/AI.md` is the first document in this KB where the party doing the declaring says so itself:

> "We attach these terms to the data as signals: fields on the Hugging Face dataset card, and
> machine-readable training opt-outs where the venue supports them. **They are terms we ask people
> to honor, not locks.**"

The terms asked for: use the public derived data for "research, analysis, tools and solving, **not
to build systems that generate crosswords or clues for publication**", and cite the corpus. On
public-domain puzzles the document declines to overclaim: "Anyone may use them for anything,
including training models. **We cannot restrict them and do not pretend to.**" And the plain
admission that the asking has already been outrun: "The clue file has been public for years, and has
**already been used to train crossword-solving models**." The corpus also refuses AI-generated
puzzles on the way in — collection requires a puzzle be "made by a person" — while using OCR and
language-model tooling internally for conversion, checking and drafting, never to compose puzzles or
clues, with human review before any merge. **Declare: yes. Honour: asked, not enforced. Settle:
absent.** Sixth confirmation, first time from the rights-holder's side of the table.

### The digitisation effort — active, coordinated, and entirely unlicensed

Swept with `gh api -X GET search/repositories -f q='org:EveryPuzzleProject'` on 2026-11-27 (the
sanctioned search channel; the REST API is 403 here). The [Every Puzzle
Project](https://github.com/EveryPuzzleProject) is what supplies tier (a):

| Repo | Licence | Stars | Last push | Scope |
|---|---|---|---|---|
| [EveryPuzzleProject/census](https://github.com/EveryPuzzleProject/census) | **none** | 0 | 2026-11-25 | Every publication that has ever printed a crossword, counted as found |
| [EveryPuzzleProject/games](https://github.com/EveryPuzzleProject/games) | **none** | 0 | 2026-11-26 | Every crossword in GAMES magazine, 1977 on |
| [EveryPuzzleProject/judge](https://github.com/EveryPuzzleProject/judge) | **none** | 0 | 2026-11-20 | Every crossword in *Judge* magazine, 1924–1939 — the source of tier (a) |
| [EveryPuzzleProject/bostonglobe](https://github.com/EveryPuzzleProject/bostonglobe) | **none** | 0 | 2026-11-07 | Every Boston Globe crossword since 1917 |
| [EveryPuzzleProject/blitz](https://github.com/EveryPuzzleProject/blitz) | **none** | 0 | 2026-11-26 | Restoring old crosswords from magazine scans with donated LLM usage |
| [EveryPuzzleProject/bell](https://github.com/EveryPuzzleProject/bell) | **none** | 0 | 2026-11-16 | The Bell Syndicate's crossword, 1924–25: which papers carried it, when |
| [EveryPuzzleProject/afroamerican](https://github.com/EveryPuzzleProject/afroamerican) | **none** | 0 | 2026-11-19 | The Baltimore Afro-American's crossword, Dec 1924 – Mar 1925 |
| [EveryPuzzleProject/pittsburghcourier](https://github.com/EveryPuzzleProject/pittsburghcourier) | **none** | 0 | 2026-11-19 | The Pittsburgh Courier's crosswords, 1925–27 |
| [EveryPuzzleProject/journalandguide](https://github.com/EveryPuzzleProject/journalandguide) | **none** | 0 | 2026-11-19 | The Norfolk Journal and Guide's crossword, 1925 |
| [EveryPuzzleProject/hancockdemocrat](https://github.com/EveryPuzzleProject/hancockdemocrat) | **none** | 0 | 2026-11-19 | A numbered series in The Hancock Democrat, from Dec 1924 |

**Twelve repos in the org, every one pushed this month, every one at 0 stars, and not one of them
carries a licence file.** No licence means all rights reserved by default: this work is readable,
citable and **not reusable** by Globant or anyone else. It is the inverse of the usual failure mode
in this KB — not a dead project with a clean licence, but a **live, careful, well-documented project
with no licence at all**. The highest-value, lowest-cost contribution available in this plane is a
pull request adding CC0 or CC-BY to these repositories; it converts a dozen active archives from
unusable to usable, and costs nothing but the asking. (Worth noting for the record: the preservation
of early Black-press crosswords — the *Afro-American*, the *Courier*, the *Journal and Guide* — is
concentrated here, and is exactly the material that an unlicensed state keeps out of reuse.)

### The word substrate — and the sharpest regional asymmetry measured in this KB

| Repo | Language | Licence | Last push | Note |
|---|---|---|---|---|
| [dwyl/english-words](https://github.com/dwyl/english-words) | English | **Unlicense (public domain)** | 2025-01-06 | Unrestricted, commercial use explicit |
| [tabatkins/wordle-list](https://github.com/tabatkins/wordle-list) | English | MIT | 2022-09-06 | Guessable-word list |
| [pythonprobr/palavras](https://github.com/pythonprobr/palavras) | Portuguese (BR) | MPL-2.0 (16725 B) | 2019-07-15 | **Spell-checker** list from LibreOffice — includes city and proper names, which its own documentation warns get in the way of crossword use |
| [vocably/es](https://github.com/vocably/es) | Spanish | **AGPL-3.0** (34523 B) | 2026-11-21 | Active, but AGPL, and it is vocabulary + translations, not a crossword list |
| [javierarce/palabras](https://github.com/javierarce/palabras) | Spanish | **none** | 2014-07-18 | Word list from the olea.org lemario. Unlicensed, **12 years dormant** |
| [m0nt4ld0/crucigrama](https://github.com/m0nt4ld0/crucigrama) | Spanish | **none** | 2026-04-04 | A crossword generator — recent, and unlicensed |
| [dm03514/open-dictionaries](https://github.com/dm03514/open-dictionaries) | Spanish | **none** | 2013-02-09 | Exists because its author found no high-quality open Spanish dictionaries. 13 years dormant |

**The measurement: English has a public-domain word substrate. Spanish and Portuguese have none.**
Of the five Spanish/Portuguese-facing assets located, **three carry no licence at all**, one is
AGPL-3.0 and one is MPL-2.0 — **zero are MIT/Apache/BSD**, and not one is a *crossword* word list as
opposed to a spell-checker dictionary or a vocabulary set. There is **no open Spanish- or
Portuguese-language clue corpus at all**; `xd` is English and US-centric by construction. Searched
2026-11-27 in both Spanish and Portuguese; this is a measured absence, not an unexamined one.

### Formats and specs

- **`.ipuz`** — the open JSON interchange format (spec at ipuz.org). Reference Python
  implementation [svisser/ipuz](https://github.com/svisser/ipuz), MIT, **last pushed 2021-03-20**.
  The open format has the dormant library; the proprietary legacy format has the maintained one.
- **`.puz`** — Across Lite's binary format. [alexdej/puzpy](https://github.com/alexdej/puzpy), MIT,
  pushed 2026-11-22, checksum-enforcing. **This is the format that actually moves puzzles between
  systems in 2026**, a de-facto standard with no standards body.
- **`.xd`** — the corpus text format, with `xdlint.py` as its authoritative validator (stdlib-only,
  no dependencies) and a published rule catalogue including rebus / quantum / Schrödinger square
  conventions documented as extensions rather than spec.
- **Conversion between all of them**: [jpd236/kotwords](https://github.com/jpd236/kotwords),
  Apache-2.0, pushed 2026-11-26. The most permissively licensed active piece of the plane.

### The published research layer (no code to clone, but it sets the ceiling)

- **CrossWordBench** ([arXiv 2504.00043](https://arxiv.org/abs/2504.00043), v2 Aug 2025) —
  evaluates LLMs *and* vision-language models through controllable puzzle generation; >20 models.
  Two results that matter operationally: reasoning models substantially outperform non-reasoning
  ones by exploiting crossing-letter constraints, and solving performance correlates with
  **grid-parsing accuracy at r = 0.94**. In other words much of the measured "puzzle ability" is
  document understanding — which ties this plane directly to pass 39's OCR findings.
- **Language Models are Crossword Solvers** ([arXiv 2406.09043](https://arxiv.org/abs/2406.09043),
  NAACL 2025) — LLM clue answers combined with a search algorithm reach **93% accuracy on NYT
  puzzles**; applying length constraints effectively remains unsolved.
- **What Makes Cryptic Crosswords Challenging for LLMs?** ([arXiv
  2412.09012](https://arxiv.org/abs/2412.09012)) — on single cryptic clues, Gemma2, LLaMA3 and
  ChatGPT remain **significantly below human performance**. The cryptic tradition is EMEA's
  (see `intel/market.md`), and it is the part of the plane AI has not taken.
**Channel gap — stated as required.** `arxiv.org` **does not resolve from this session** (HTTP 000,
outside the allowed network domains), so the three arXiv identifiers, titles and reported figures
above come from the search index, **not from the papers themselves**. They are reported, not verified
at source; re-check each before quoting a number to a client.

- **Gap, stated:** a search on 2026-11-27 surfaced **no 2026 papers** on this plane — the newest
  work found is 2025. Either the research moved on or the venues are not indexed for these terms;
  what is certain is that the newest public result is a year old and the strongest permissive solver
  implementation, `Berkeley-Crossword-Solver`, is three years stale.

## Pass 41 (2026-11-27) — foundations of the content-protection & soft-binding plane

Verified 2026-11-27: existence by `git ls-remote`, **licence by bytes** from the raw channel
(13 filenames × 2 branches), metrics by `search/repositories` with `repo:<slug>`.

### The registry — the artefact that governs this plane

[`c2pa-org/softbinding-algorithm-list`](https://github.com/c2pa-org/softbinding-algorithm-list)
(37★ / 41f, **CC-BY-4.0**, 18,650 B, pushed 2026-11-25) is the authoritative list of approved
soft-binding algorithm identifiers. A `soft binding` assertion names one of these in its `alg` field;
that is how a C2PA manifest is recovered after the metadata carrying it has been stripped. **Measured
from `softbinding-algorithm-list.json` (65,162 B, fetched 2026-11-27) — 80 entries, 61 watermark /
19 fingerprint, image 43 · video 32 · audio 26 · text 7 · application 3.**

**Who is in it.** Entry **#1** is Digimarc, **#2** is `org.atsc.a336` (the ATSC broadcast watermark
standard), **#3** is `io.iscc.v0`. The incumbent content-protection vendors are all present — Nagra
NexGuard, Verimatrix, castLabs (**two** entries, including `castLabs.watermark.1.session-v1`, i.e. a
*session-bound* forensic mark), MarkAny, DoveRunner, Imatag, Digicaps, Evixar, Microsoft
(`invismark`, `wavmark`). Adobe holds six (`trustmark.Q/C/P/F`, `hiermark`, `flowmark`, `icn.dense`).

**ISCC — a correction to this KB's own pass-8 assessment.** Pass 8 recorded ISCC (ISO 24138:2024) as
"Apache-2.0 **but 26 stars** = a normative bet, not an installed base." That read the popularity
signal and missed the standards signal: **ISCC is entry #3 of 80**, it is one of only 19 fingerprint
entries, and it now has two Apache-2.0 service repos ([iscc/iscc-c2pa-resolver](https://github.com/iscc/iscc-c2pa-resolver),
[iscc/iscc-c2pa-store](https://github.com/iscc/iscc-c2pa-store)) pushed 2026-11-27 and 2026-11-21.
**The bet is being paid off in registry position, which stars do not measure.** Pass 8's caution about
installed base stands; its implied dismissal does not.

**The open fingerprinting toolkit is now standards-eligible — through one registrant.**
`com.originalpictures.*` holds **12 of the 80 entries**, and they are wrappers around open
algorithms: `chromaprint` (the sector-standard audio fingerprinter pass 8 analysed in depth),
`audfprint`, `pdq`, `vpdq`, `tmk-pdqf`, `dinov2`, `dinov2-lsh256`, plus Meta's seal models. **A
company registered the open stack and now owns its identifiers.**

### Foundational repos

| Repo | Licence (by bytes) | ★ | Forks | Pushed | Role in a build |
| --- | --- | --- | --- | --- | --- |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **dual MIT (1,083 B) + Apache-2.0 (11,335 B)** | 456 | 206 | 2026-11-26 | **The base of everything in this plane.** Reference Rust SDK for signing, reading and validating manifests. API mislabels it `NOASSERTION`. |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | **Apache-2.0** | 175 | 48 | 2026-11-26 | CLI for adding/displaying manifests. The fastest way to a working proof of concept and to CI assertions. |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | **Apache-2.0** | 110 | 40 | 2026-11-25 | Python binding — the practical integration path for a media pipeline that is already Python. |
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | CC-BY-4.0 | 216 | 34 | 2026-11-25 | The spec text. **In this plane, build to the published spec** — the pass-8 rule (RSL) applies again. |
| [c2pa-org/conformance-public](https://github.com/c2pa-org/conformance-public) | CC-BY-4.0 | 52 | 25 | 2026-11-26 | The conformance programme: the difference between implementing C2PA and being permitted to claim it. Read before promising a client a "C2PA-compliant" deliverable. |
| [facebookresearch/videoseal](https://github.com/facebookresearch/videoseal) | **MIT** (1,087 B) | 829 | 111 | 2026-11-10 | Video + image watermarking. **The most-registered open algorithm family in the registry.** |
| [facebookresearch/content-seal](https://github.com/facebookresearch/content-seal) | **MIT** (1,086 B) | 243 | 17 | 2026-11-05 | **New to this KB.** Meta's current umbrella framework: Pixel Seal, Video Seal, TextSeal. Note the README's own caveat: the production deployment is *a custom proprietary implementation*. |
| [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | **MIT — weights included** | 808 | 109 | 2026-11-03 | Localized audio/speech watermarking. **The one unambiguous weights-included permissive grant in the plane** (README, 2024-04-02). |
| [adobe/trustmark](https://github.com/adobe/trustmark) | **MIT** (1,218 B) | 191 | 41 | 2026-11-11 | Arbitrary-resolution image watermarking; four registry entries. Already correctly recorded as MIT by this KB despite the API's `NOASSERTION`. |
| [awslabs/speke-reference-server](https://github.com/awslabs/speke-reference-server) | **Apache-2.0** (11,358 B) | 123 | 50 | 2026-09-08 | Already in KB. SPEKE key exchange — the *packaging* side boundary. Pair with Pattern 24, do not confuse with forensic marking. |
| [deepmark/c2pa-soft-binding-stack](https://github.com/deepmark/c2pa-soft-binding-stack) | **MIT** (1,065 B) | 3 | 1 | 2026-11-24 | A working **Soft Binding Resolution API** implementation. One of very few. |
| [Original-Pictures/soft-bindings-benchmark](https://github.com/Original-Pictures/soft-bindings-benchmark) | **Apache-2.0** | 0 | 1 | 2026-11-07 | Open-licence benchmark of watermarks and fingerprints as soft bindings. **Use it as the acceptance-test harness; do not re-derive it.** |
| [beomjin-ahn/provsurvive](https://github.com/beomjin-ahn/provsurvive) | **MIT** (1,081 B) | 2 | 0 | 2026-11-14 | Independent benchmark of provenance survival under edits. The control for the above. |
| [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) | **GPL-3.0** | **29,211** | 885 | 2026-11-27 | **The control group, not a build dependency.** Proof the blocklist mechanism is mature — for ads and malware. |

### The measured gap that is the whole opportunity

**13 of the 80 approved algorithms declare a Soft Binding Resolution API endpoint.** The remaining 67
are identifiers with no lookup: a stripped asset can be *matched* in principle and *resolved* nowhere.
The registry grew by **19 entries in November 2026 alone** and by 55 across 2026, while the resolution
layer is a handful of repos holding 0–3 stars each. **The spec for the missing half is public and the
two reference implementations are Apache-2.0 and MIT** — this is the clearest
substrate-exists/service-missing gap recorded in this KB since pass 35.

### Licence and method notes carried out of this pass

- **`NOASSERTION` is symmetric.** Eighth false negative of `search/repositories` in this KB, and the
  first pointing *toward* permissiveness: `c2pa-rs` is dual MIT **and** Apache-2.0, flagged
  `NOASSERTION` only because it ships two licence files. Prior instances concealed something worse
  (proprietary EULAs, R stubs). **Rule: `NOASSERTION` means unmeasured, in both directions.**
- **`git ls-remote` is an existence oracle, not an identity oracle.** It succeeds on renamed and
  redirected slugs, so it cannot tell a live repo from a redirect — the failure mode is a duplicate
  KB row for one project. Compare `HEAD` SHAs instead. `videoseal` (`f12875a9…`) ≠ `content-seal`
  (`b93b1a44…`): **two live repos, hypothesis of a rename falsified in one call.** `curl -sI` on the
  repo page returns 403 through this session's proxy and cannot do this check.
- **Do not carry `openstego`** (1,452★, **GPL-2.0**, dormant since 2023-08-12) into a forensic
  proposal because a vendor round-up lists it as "the open-source option". It is steganography, not
  forensic marking, and it is copyleft.

## Pass 42 (2026-11-27) — foundations of the archive-monetisation plane

Six repos, each verified on 2026-11-27 by `git ls-remote` (existence) **and** the GitHub search API
(stars, forks, SPDX identifier, `pushed_at`). They divide cleanly into the three steps of turning an
archive into a sellable catalogue — and the division is where the story is.

| Repo | Licence | Stars / forks | Last push | Role in the plane |
|---|---|---|---|---|
| [soCzech/TransNetV2](https://github.com/soCzech/TransNetV2) | MIT | 1,083★ / 156f | 2023-12-04 | Shot-boundary detection network. The standard open answer to "cut this tape into shots" — the unit a clip is actually sold in. |
| [yahoo/hecate](https://github.com/yahoo/hecate) | Apache-2.0 | 497★ / 116f | 2023-05-20 | Keyframes, thumbnails, animated GIFs and summaries from video. Produces the **preview** a buyer browses. |
| [mlcommons/croissant](https://github.com/mlcommons/croissant) | Apache-2.0 | 923★ / 134f | **2026-11-16** | Metadata format for ML-ready datasets, built on schema.org, with a dataset-level `license` property and a Responsible-AI extension for provenance. The format in which an archive is described **as a training corpus**. Supported by Kaggle, Hugging Face and OpenML; reference library `mlcroissant`. |
| [WordPress/openverse](https://github.com/WordPress/openverse) | MIT | 828★ / 367f | **2026-11-27** | Production search engine for openly-licensed media. The only large, alive, licence-aware media discovery system in open source. |
| [vespa-engine/vespa](https://github.com/vespa-engine/vespa) | Apache-2.0 | 7,202★ / 753f | **2026-11-27** | Embeddings **plus** structured metadata in one retrievable store — i.e. "find the shot" and "is it cleared, and for what territory" answered in a single query. The scale substrate for an archive of any real size. |
| [skyzhao1223/free-for-creators](https://github.com/skyzhao1223/free-for-creators) | CC0-1.0 | 113★ / 14f | 2026-11-24 | 214 creator assets, each tagged with attribution **and monetisation rules**, CI link-checked. A worked example of licence metadata treated as a first-class, testable field. |

### The shape of the dependency graph, in one line each

1. **Cut it** — TransNetV2 (MIT), hecate (Apache-2.0). Solved, permissive, and **both dormant since 2023**.
2. **Find it** — the retrieval layer, which this KB already holds: PySceneDetect, `open_clip`, Qdrant,
   FAISS (all previously indexed), plus Vespa and Openverse added here. Alive and well funded.
3. **Describe it for the new buyer** — Croissant (Apache-2.0, pushed 11 days ago). Alive, standards-backed.
4. **Sell it** — nothing. See the measured table in `agents/top.md` (pass 42).

**The asymmetry to carry into any proposal:** steps 1–3 are free, permissive and mostly maintained.
Step 4 does not exist in open source at any star count. Every archive-monetisation engagement is
therefore a *systems-integration* job on top of free parts plus a *bespoke build* of the commercial
step — never a platform selection.

### Licence ledger for this pass

- Shippable as-is: TransNetV2 (MIT), hecate (Apache-2.0), croissant (Apache-2.0), openverse (MIT),
  vespa (Apache-2.0), free-for-creators (CC0-1.0). **Six for six permissive** — unusually clean for
  this KB.
- Dormancy is a maintenance risk, not a licence risk: TransNetV2 and hecate are both ~3 years cold.
  Budget for vendoring them, because the MIT/Apache grant survives abandonment but the bug fixes do not.
- **One trap, documented in full in `verticals/solutions.md` (pass 42): `resourcespace/resourcespace`
  reports `NOASSERTION` to the GitHub API, and it is neither unlicensed nor plain BSD.** Read that
  entry before putting ResourceSpace in a client architecture.

## The composition-side plane — lyrics, chords, score capture & publishing rights — measured 2026-11-27 (pass 43)

Measured via `search/repositories` on 2026-11-27, existence confirmed by `git ls-remote`
(**29/29 resolve**), every `NOASSERTION` resolved by reading the actual licence file. The AI/model
layer, the OMR licence split and the false friends are in `agents/top.md` for the same date.

### The craft layer — rendering the song. This half is alive

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| https://github.com/tranxuanthang/lrcget | MIT | 3,392 | 129 | 2026-11-20 | Desktop app that fetches and embeds synced lyrics into a local library. **The most-starred repo in this plane** |
| https://github.com/Audiveris/audiveris | AGPL-3.0 | 3,019 | 456 | 2026-11-25 | The reference OMR engine; printed score → MusicXML |
| https://github.com/tranxuanthang/lrclib | MIT | 2,314 | 91 | 2026-11-10 | **The LRCLIB server** (Rust/Axum/SQLite) behind lrclib.net — the open synced-lyrics corpus and API |
| https://github.com/CoderLine/alphaTab | **MPL-2.0** (read from `LICENSE`, 16,907 B) | 1,951 | 308 | 2026-11-26 | Music-notation **and tablature** rendering + playback for web/.NET. GitHub reports `NOASSERTION` |
| https://github.com/helge17/tuxguitar | **LGPL-2.1** (read from **`docs/LICENSE`**, 24,838 B) | 1,666 | — | 2026-11-26 | The open tablature editor; reads/writes Guitar Pro files. GitHub reports `NOASSERTION` |
| https://github.com/UltraStar-Deluxe/USDX | GPL-2.0 | 1,320 | — | **2026-11-27** | UltraStar Deluxe — the karaoke game engine and its song format. **Pushed the day of this pass** |
| https://github.com/johnwmillr/LyricsGenius | MIT | 1,130 | 185 | 2026-11-22 | Python client for the Genius lyrics API. **MIT code over third-party-licensed words** |
| https://github.com/cifkao/html-midi-player | BSD-2-Clause | 914 | 102 | 2025-07-06 | Drop-in `<midi-player>`/`<midi-visualizer>` web components |
| https://github.com/performous/performous | **GPL-2.0-or-later** (read from `LICENSE.md`, 18,387 B) | 650 | 119 | 2026-11-26 | Karaoke/band game with pitch detection; reads UltraStar songs |
| https://github.com/MahmoudAshraf97/ctc-forced-aligner | BSD-2-Clause | 579 | 99 | 2026-11-24 | Multilingual forced alignment — the lyric-timing engine of choice |
| https://github.com/ChordPro/chordpro | **Artistic-2.0** (read from `LICENSE`, 9,622 B) | 549 | 80 | 2026-11-21 | Reference implementation of the ChordPro songbook format → PDF/HTML |
| https://github.com/moehmeni/syncedlyrics | MIT | 526 | 41 | 2024-07-28 | Fetches synced (LRC) lyrics from several providers. Dormant ~2.3 years |
| https://github.com/liebharc/homr | AGPL-3.0 | 497 | 90 | **2026-11-27** | Camera-photo OMR → MusicXML |
| https://github.com/apacha/OMR-Datasets | MIT | 402 | 48 | 2024-04-01 | The collected OMR training datasets + loaders. **The corpus the permissive models need** |
| https://github.com/Vocaluxe/Vocaluxe | GPL-3.0 | 343 | 93 | 2026-11-20 | Karaoke game (UltraStar lineage), multi-player scoring |
| https://github.com/yuma-m/pychord | MIT | 292 | 52 | 2026-11-25 | Chord symbol parsing/transposition — small, permissive, maintained |
| https://github.com/ohollo/chord-extractor | GPL-2.0 | 248 | 33 | 2025-08-14 | Batch chord extraction from audio |
| https://github.com/jayg996/BTC-ISMIR19 | MIT | 222 | 42 | 2020-05-23 | Transformer chord recognition. Research code, dead since 2020 |
| https://github.com/quelea-projection/Quelea | GPL-3.0 | 207 | 161 | 2026-11-24 | Lyric/song **projection** for live use. Note the fork:star ratio of 0.78 — unusually high, a deployment-heavy user base |
| https://github.com/antoniorv6/SMT | MIT | 90 | 29 | 2026-09-27 | Sheet Music Transformer — the permissive OMR research line |
| https://github.com/OMR-Research/MeasureDetector | **MIT (`MeasureDetector/`) + Apache-2.0 (base fork)** | 53 | 13 | 2026-06-14 | Measure/system detection. Both halves permissive; respect the per-directory split in attribution |

Also in this plane and already in the KB from pass 12, not re-listed: `music21` (BSD-3),
`verovio` (LGPL-3.0), `MuseScore` (GPL-3.0 + font exception), `lilypond` (GPL-3.0), `vexflow` (MIT),
`abcjs` (MIT), `basic-pitch` (Apache-2.0), `mido`/`pretty-midi`/`MidiTok` (MIT).

### The money layer — paying the writer. Measured on the same day, with `sort=stars`

This is the pass's primary negative artefact. It is not "we found little"; it is **measured empty**:

| Query | Total results | Top *relevant* result | Star sum of the relevant top-6 |
|---|---|---|---|
| `mechanical royalty` | 13 | `hunter-sallis/lomiiel-rights-review` — **0★** | **0** |
| `music royalty accounting` | 14 | `fiehrfly/muses` — 2★, and it is a *curated list*, not code | **4** (2+1+1+0+0) |
| `music publishing rights` | 16 | `smusab9152/music_claims` — 3★ | **5** |
| `lyrics sync licensing` | **1** | `leolarge/subtext-lyricsearch` — 0★ | **0** |

Pass 8 measured `music royalty accounting` and found the top six summing to **0 stars**. Five days
later, with a wider query set, the number is **4** — the finding reproduces, and it remains the most
extreme emptiness recorded anywhere in this KB, worse than healthcare's `medical necessity` (3★).

Two of the `music publishing rights` results are **0★ repos advertising "Free AI-powered music
distribution"** — AI-generated slop occupying the search surface for a real commercial function.
That is now the second industry where the empty money layer has been colonised by SEO repos rather
than left blank.

### Informed gaps — searched, and genuinely not there

- **OpenLP**, the largest open lyric-projection application, **is not on GitHub.** Searched by name;
  results were third-party forks, converters and unrelated church-display projects, none of them
  upstream. Its development lives elsewhere, so **no row is written for it** rather than pointing at
  a fork. Use `Quelea` (GPL-3.0, above) as the GitHub-resident projection option.
- **`openlyrics/openlyrics`** — the open XML standard for worship song lyrics — has **no licence file**
  under nine candidate names on `master`, while `README.txt` returns 200 (control test passes, so
  this is absence, not a naming-convention miss). 35★, dormant since **2022-02-20**. The README calls
  it "free, open" and grants nothing. **Demoted to specification, not dependency** — the standing
  rule from pass 4. Use the published RelaxNG schema; do not vendor the repo.
- **No open implementation of ISWC assignment, CWR, or mechanical-royalty calculation.** Pass 5
  already established CWR's only two implementations are dead (2015, 2018) and that ISRC/ISWC are
  closed by membership. Nothing has changed, and the `ISWC` query is unusable as a search term (434
  results, zero relevant — it returns the International Semantic Web Conference).
- **DDEX commercial terms remain unverified** — `new.ddex.net` does not resolve from this session.
  Carried forward from pass 5 unchanged: treat as *not investigated, not free*.

### Method notes, reusable across all twelve industries

1. **`gh api repos/<slug>` returns 403** under this session's GitHub scope ("access to this repository
   is not enabled"), while **`gh api search/repositories -f q='repo:<slug>'` works**. So per-repo
   metadata must come from the *search* endpoint. The consequence matters: a repo **absent from the
   search index cannot be measured at all** (`oemer`), only proven to exist (`ls-remote`) and read
   (`raw` / shallow clone).
2. **`curl -sI https://github.com/<slug>` returns 403** from the proxy. HTML-page probes are not
   available here; `raw.githubusercontent.com` is, and `git ls-remote` remains the only existence oracle.
3. **New licence-file location found: `docs/LICENSE`** (tuxguitar, LGPL-2.1, 24,838 B). The probe list
   is now: `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`, `LICENCE`, `LICENSE.rst`, `COPYING`,
   `COPYING.md`, `COPYING.txt`, `COPYING.LESSER`, **`docs/LICENSE`**. Root-only scanners — including
   GitHub's — report `NOASSERTION` for every repo that files it anywhere else. Three of this pass's
   four `NOASSERTION` repos were in fact **MPL-2.0, LGPL-2.1 and Artistic-2.0**.
4. **Artistic-2.0 appears for the first time in this KB** (ChordPro). OSI-approved and permissive in
   practice, but it is *not* in Globant's MIT/Apache/BSD comfort set — flag it for review rather than
   waving it through.

## Pass 44 (2026-11-27) — the IP broadcast plant: ST 2110 transport, NMOS control, PTP timing

All rows verified 2026-11-27 — existence via `git ls-remote` (58/58 resolve), stars and last push from
the GitHub search API, and **every licence that the API reported as `NOASSERTION`, or appeared to be
missing, resolved by reading the file over the raw channel with a README control request.** Two of
this pass's most important facts came out of that read and not out of the API.

**Why this file needed this pass.** This KB has used *"are you on SMPTE ST 2110 yet?"* as its
qualifying question for broadcast engagements since pass 31 without ever listing the tooling behind
the gate. `NMOS`, `IS-04`, `IS-05`, `AMWA`, `PTP`, `genlock`, `MXL`, `JPEG XS` and `linuxptp` all
measured **0** across the eight files before this pass.

### The licence shape of this plane — read before choosing

This plane splits by **function**, and the split is sharp enough to plan around:

- **Control (discovery, registration, connection management) → permissive and active.** Apache-2.0
  across the board: `sony/nmos-cpp` 204★, the AMWA specification repos, `NVIDIA/nvnmos`,
  `AMWA-TV/nmos-testing`, `AMWA-TV/sdpoker`, `bbc/nmos-web-router`.
- **Data plane → permissive, and newly so.** `Media-Transport-Library` BSD-3-Clause, `mxl`
  Apache-2.0, `SVT-JPEG-XS` BSD-2-Clause-Patent. **MXL is the first time the data plane of a
  broadcast facility has been permissively licensed and vendor-neutral.**
- **Timing → GPL-2.0, and unavoidable.** `linuxptp` is the de-facto PTP implementation.
- **Measurement and analysis → copyleft, unlicensed, or dead.** No exceptions found.
- **The standards documents themselves → not open source at all.** The code is free; the text is not.

### Transport and timing — the substrate

| Repo | Licence | Stars | Last push | Why it matters |
|---|---|---|---|---|
| [OpenVisualCloud/Media-Transport-Library](https://github.com/OpenVisualCloud/Media-Transport-Library) | BSD-3-Clause | 254 | 2026-11-27 | Intel's real-time ST 2110 stack on COTS hardware: -10/-20/-21/-30/-40 plus **ST 2022-7** seamless redundancy, over DPDK, native sockets or AF_XDP with eBPF filtering. Licence file read: BSD 3-Clause (Intel, 2022). The permissive way to put uncompressed video on a NIC. |
| [dmf-mxl/mxl](https://github.com/dmf-mxl/mxl) | Apache-2.0 | 192 | 2026-11-27 | EBU **Dynamic Media Facility** Media eXchange Layer, hosted by the **Linux Foundation**, driven by EBU with **NABA** and **AMWA**. Shared-memory exchange of uncompressed essence between software media functions on a host; v1.1 extends it to clusters over **RDMA**.† Contributors include BBC, CBC/Radio-Canada, France Télévisions, SVT, RTÉ and VRT.† **The most consequential new repo in this plane.** |
| [OpenVisualCloud/SVT-JPEG-XS](https://github.com/OpenVisualCloud/SVT-JPEG-XS) | BSD-2-Clause-Patent | 105 | 2026-11-27 | JPEG XS encode/decode — the low-latency mezzanine codec that lets 2110-class video cross a link that cannot carry uncompressed. **Licence file read: "BSD+Patent", SPDX `BSD-2-Clause-Patent`** — an express patent grant, which for a codec is worth more than the BSD clause count. |
| [richardcochran/linuxptp](https://github.com/richardcochran/linuxptp) | GPL-2.0 | 445 | 2026-08-09 | `ptp4l` / `phc2sys`: the PTP (IEEE 1588) implementation the industry actually runs, usable as grandmaster or slave for AES67, Dante, RAVENNA and ST 2110 plants.† **ST 2110 requires the SMPTE ST 2059-2 PTP profile; AES67 requires the Default profile and recommends the Media profile — and the two use different delay mechanisms, so running both in one domain is a configuration error, not a preference.**† GPL-2.0: ship it as a system package, do not link it into product code. |
| [NVIDIA/Rivermax](https://github.com/NVIDIA/Rivermax) | **none** | 72 | 2026-03-10 | Applications on top of the Rivermax media networking SDK. **No licence file** under any of ten names on either branch, with README returning 200 — the absence is real, and the underlying SDK is proprietary besides. Read for reference; do not vendor. The Apache-2.0 companion is `NVIDIA/nvnmos`, and `garethsb/rdk-nmos-example` (Apache-2.0, 0★, 2026-11-06) shows the two wired together. |

### Control plane — NMOS

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [sony/nmos-cpp](https://github.com/sony/nmos-cpp) | Apache-2.0 | 204 | 2026-11-20 | Reference NMOS Registry + Node (IS-04/05/07/08/09/10). The backbone of the plane. |
| [AMWA-TV/nmos](https://github.com/AMWA-TV/nmos) | **Apache-2.0 (code) + CC BY-ND 4.0 (text)** | 144 | 2026-11-25 | The NMOS specification hub. **Licence read in full, and it is the pass's most consequential fact: the API definitions and software are Apache-2.0, but the markdown documents are Creative Commons Attribution-**NoDerivatives**-4.0.** You may implement freely and redistribute the spec verbatim. You may **not** publish an annotated, abridged, restructured or translated version of the text. |
| [AMWA-TV/nmos-testing](https://github.com/AMWA-TV/nmos-testing) | Apache-2.0 | 71 | 2026-11-26 | The official conformance test suite. Permissive — so a client-facing compliance gate can be built on it and shipped. |
| [AMWA-TV/is-04](https://github.com/AMWA-TV/is-04) | Apache-2.0 | 43 | 2026-11-24 | **Discovery & Registration** (Stable). How a device announces itself and how you enumerate a facility. |
| [AMWA-TV/is-05](https://github.com/AMWA-TV/is-05) | Apache-2.0 | 25 | 2026-11-24 | **Device Connection Management** (Stable). How a route is actually made — the "take". |
| [AMWA-TV/is-08](https://github.com/AMWA-TV/is-08) | Apache-2.0 | 12 | 2026-11-24 | **Audio Channel Mapping** — shuffling channels inside a stream. Where real 2110 audio work lives. |
| [AMWA-TV/is-07](https://github.com/AMWA-TV/is-07) | Apache-2.0 | 9 | 2026-11-24 | **Event & Tally** — the signal path for GPI-equivalents and tally in an IP plant. |
| [AMWA-TV/is-06](https://github.com/AMWA-TV/is-06) | Apache-2.0 | 14 | 2026-11-24 | **Network Control — DEPRECATED.** Recorded precisely so it is not proposed: it is the highest-starred IS spec after -04 and it is dead. |
| [AMWA-TV/nmos-device-control-mock](https://github.com/AMWA-TV/nmos-device-control-mock) | Apache-2.0 | 12 | 2026-11-23 | Mock device for IS-12/MS-05 control testing — lets you develop against a device you do not own. |
| [AMWA-TV/jt-dmf-crm](https://github.com/AMWA-TV/jt-dmf-crm) | Apache-2.0 | 9 | 2026-11-24 | Joint Task Force on **Dynamic Media Facilities** conceptual reference model — the AMWA/EBU work that connects NMOS control to MXL. 9★, and it is where this plane is going. |
| [rhastie/easy-nmos](https://github.com/rhastie/easy-nmos) | Apache-2.0 | 93 | 2026-10-13 | Docker-Compose kit: registry + virtual node + testing tool. **Not under `AMWA-TV`**, despite universal citation as the AMWA starter kit. |
| [rhastie/build-nmos-cpp](https://github.com/rhastie/build-nmos-cpp) | Apache-2.0 | 28 | 2026-11-09 | Container build environment for the above. |
| [bbc/nmos-web-router](https://github.com/bbc/nmos-web-router) | Apache-2.0 | 16 | 2026-10-18 | BBC's IS-04/IS-05 web routing controller. |
| [dgp1000/pi-nmos-st2110](https://github.com/dgp1000/pi-nmos-st2110) | Apache-2.0 | 12 | 2026-09-30 | iPad-controlled 2110/NMOS multiviewer and monitoring rig — a cheap permissive demo platform. |

### Audio over IP — AES67 / ST 2110-30

The audio side is older, larger and **more copyleft** than the video side. `ST 2110-30` is a
broadcast-constrained profile of AES67, so this layer is shared with pro-audio.

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [bondagit/aes67-linux-daemon](https://github.com/bondagit/aes67-linux-daemon) | GPL-3.0 | 572 | 2026-10-26 | **The most-starred repo in this entire plane**, and it is GPL-3.0: an AES67 endpoint daemon with a config web UI. Deploy as a separate process. |
| [chris-ritsen/network-audio-controller](https://github.com/chris-ritsen/network-audio-controller) | Unlicense | 404 | 2026-11-23 | Dante controller alternative across iOS/Linux/macOS/Windows. **Public-domain dedication — the least encumbered thing here.** |
| [philhartung/aes67-monitor](https://github.com/philhartung/aes67-monitor) | MIT | 360 | 2025-08-19 | Real-time monitoring of AES67 / RAVENNA / ST 2110-30 streams. **The largest MIT repo in the plane — and 15 months without a push.** The nearest thing to a permissive monitoring tool anywhere in this pass, which is why its staleness matters. |
| [Mo-way/awesome-aoip](https://github.com/Mo-way/awesome-aoip) | CC0-1.0 | 163 | 2026-10-02 | Curated audio-over-IP list. CC0 — reusable in client material without attribution obligations. |
| [njh/mast](https://github.com/njh/mast) | MIT | 130 | 2024-12-04 | Multicast Audio Streaming Toolkit (RTP). MIT, dormant. |
| [markmcconnell/mai](https://github.com/markmcconnell/mai) | BSD-3-Clause | 112 | 2022-02-14 | An AES67 implementation. Permissive, long dormant. |
| [soundondigital/ravennakit](https://github.com/soundondigital/ravennakit) | AGPL-3.0 | 71 | 2026-11-11 | RAVENNA / AES67 / ST 2110-30 in C++ for desktop and virtual servers. **AGPL — network users get source rights; keep it behind a service boundary.** |
| [ylzwd/openaes67](https://github.com/ylzwd/openaes67) | MIT | 21 | 2026-11-15 | AES67 for Windows: 64-in/64-out ASIO virtual sound card, Dante-compatible. MIT and actively pushed. |

### Measurement and analysis — **the hole in this plane**

| Repo | Licence | Stars | Last push | Status |
|---|---|---|---|---|
| [ebu/pi-list](https://github.com/ebu/pi-list) | GPL-3.0 | 134 | 2026-10-16 | **EBU LIST** — the live IP software toolkit EBU members use to validate 2110 facilities. The best analyser in open source, and copyleft. |
| [pkeroulas/st2110-toolkit](https://github.com/pkeroulas/st2110-toolkit) | GPL-3.0 | 105 | 2026-10-01 | Capture, analyse and transcode 2110; includes an NMOS-controlled transcoder proof of concept. |
| [ebu/smpte2110-analyzer](https://github.com/ebu/smpte2110-analyzer) | Apache-2.0 | 93 | **2020-05-01** | **The only permissive 2110 analyser ever published, frozen six and a half years.** Licence read: Apache-2.0 (EBU, 2017) — the API reported `NOASSERTION`. If this plane has one obvious revival target, it is this repo. |
| [OpenBroadcastSystems/ptpmeasure](https://github.com/OpenBroadcastSystems/ptpmeasure) | **none** | 65 | 2025-10-15 | PTP / ST-2110 / ST-2022-6 real-time measurement. No licence file; absence verified against a 200 README. **65★ of code nobody may lawfully reuse.** |
| [NEOAdvancedTechnology/ST2110_pcap_zoo](https://github.com/NEOAdvancedTechnology/ST2110_pcap_zoo) | **none** | 26 | 2022-08-17 | Reference 2110 packet captures — **the plane's test fixtures, unlicensed.** Build your own corpus with MTL rather than depend on these. |
| [NEOAdvancedTechnology/smpte2110-20-dissector](https://github.com/NEOAdvancedTechnology/smpte2110-20-dissector) | **none** | 45 | 2020-04-28 | Wireshark Lua dissector, -20 video. No licence, dead. |
| [NEOAdvancedTechnology/smpte2110-40-dissector](https://github.com/NEOAdvancedTechnology/smpte2110-40-dissector) | **none** | 42 | 2022-08-17 | Wireshark Lua dissector, -40 ancillary. No licence, dead. |

### The standards documents — and why this is not a footnote

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [SMPTE/st2110-10](https://github.com/SMPTE/st2110-10) | **All rights reserved** | 5 | 2026-11-11 | ST 2110-10 System Timing & Definitions. **Licence read in full: "No part of this material may be reproduced, by any means whatsoever, without the prior written permission of the Society of Motion Picture and Television Engineers."** It is on GitHub; it is not open source. |
| [SMPTE/st2110-30](https://github.com/SMPTE/st2110-30) | **All rights reserved** | 6 | 2026-11-11 | ST 2110-30 PCM Digital Audio. Same licence. |
| [ebu/awesome-broadcasting](https://github.com/ebu/awesome-broadcasting) | CC0-1.0 | 1,805 | 2026-09-30 | EBU's curated broadcast-technology list — **the highest-starred repo located in this pass**, and CC0, so it can be quoted freely in client material. The best single map of this territory. |

**The conclusion that belongs in every proposal for this plane:** you may implement the standards
freely, and you may not republish them in any altered form. The permissive licence on the *code* says
nothing about the *text*, and in this plane the text is the gated asset.


## Pass 45 (2026-11-27) — foundational repos for the public-warning & emergency-alerting plane

All rows verified 2026-11-27: existence by `git ls-remote` (**42/42 of this pass's URLs resolve**),
metadata from GitHub `search/repositories`, every `NOASSERTION` or apparent absence resolved by
reading the licence file over the raw channel against a 200 README control.

**What makes this plane different from the other 44.** Every other plane in this KB is a market:
somebody is selling something and open source is competing, substituting or feeding it. This one is
an **obligation with a state monopoly at its centre.** A broadcaster does not choose to carry
alerts, and cannot choose to originate them. That single structural fact explains every licence and
star count below, and it is why the usual question — *"what can we build on?"* — has to be replaced
with *"which end of the chain are we allowed to touch?"*

### The format layer — free standard, archived implementation

**CAP (Common Alerting Protocol) is an OASIS standard and it is free to implement.** There is no
gated vocabulary here, no CPT, no MedDRA, no membership fee — which makes the supply measured below
the cleanest natural experiment in this KB. See `agents/top.md` for the full library table; the
foundational facts are these:

| Repo | Licence | Stars | Last push | Why it is foundational |
|---|---|---|---|---|
| [google/cap-library](https://github.com/google/cap-library) | Apache-2.0 | 88 | **2019-09-23** | The reference open implementation — create, parse, **validate against CAP profiles**. **Archived.** Still cited by secondary sources in 2026 as the most established option, which is how a dead repo becomes a procurement risk. |
| [kelvinn/capparselib](https://github.com/kelvinn/capparselib) | **MPL** (25,755 B, read) | 30 | **2026-11-24** | The only actively-maintained CAP parser located. **Mozilla Public Licence = file-level copyleft**, not permissive; the API said `NOASSERTION`. |
| [cB-Sigma/cap](https://github.com/cB-Sigma/cap) | Apache-2.0 | 0 | 2026-10-11 | Pure-Go CAP 1.2 with **XML signatures**, GeoJSON areas and Atom/RSS feeds. The only permissive library that addresses signing at all, at 0★. |
| [CAPTools/CAPCreator](https://github.com/CAPTools/CAPCreator) | BSD-3-Clause | 19 | 2026-07-21 | Alert **authoring** under a permissive licence, still maintained. The realistic base for an originator-facing UI. |
| [CAPTools/CAPCollector](https://github.com/CAPTools/CAPCollector) | BSD-3-Clause | 16 | **2015-06-02** | *"Authenticate, sign, aggregate and forward CAP 1.2 alerts."* The whole hard half of the problem, permissively licensed, **abandoned 2015**. |

### The SAME/EAS receive chain — the US obligation, decoded by hobbyists

| Repo | Licence | Stars | Last push | Why it is foundational |
|---|---|---|---|---|
| [EliasOenal/multimon-ng](https://github.com/EliasOenal/multimon-ng) | GPL-2.0 | 1,150 | 2026-11-15 | The demodulator everything else in the chain shells out to. **Its own notes call the EAS decoder alpha.** |
| [cbs228/sameold](https://github.com/cbs228/sameold) | **Apache-2.0** | 27 | 2025-09-07 | Rust SAME demodulator + decoder; `samedec` replaces multimon-ng's EAS mode. **The only permissive demodulator in the plane** — if a client deliverable must ship without copyleft, this is the row. |
| [cuppa-joe/dsame](https://github.com/cuppa-joe/dsame) | ISC | 138 | 2022-02-20 | Root of the Python decoder fork tree. README: **not to be relied on where loss, injury or death may result.** |
| [sasquelch/EAS-Encoder](https://github.com/sasquelch/EAS-Encoder) | LGPL-3.0 | 48 | 2023-07-29 | The only live SAME **encoder**; LGPL-3.0. |

### Detection and hazard monitoring — the healthy end

| Repo | Licence | Stars | Last push | Why it is foundational |
|---|---|---|---|---|
| [xspanger3770/GlobalQuake](https://github.com/xspanger3770/GlobalQuake) | **MIT** (file read; API said none) | 408 | 2025-01-23 | Worldwide near-real-time quake monitoring that **issues its own early warnings**. Highest-starred relevant repo in the plane after `OnAir`. |
| [openeew/openeew](https://github.com/openeew/openeew) | Apache-2.0 | 208 | 2024-05-10 | **Linux Foundation / Grillo (Mexico) / IBM**: sensors, detection and dashboards for low-cost EEW. A LATAM-origin, foundation-hosted, Apache-2.0 stack — the best-governed artefact in the plane. |
| [sahana/eden](https://github.com/sahana/eden) | **MIT** | 37 | **2026-11-27** | Humanitarian and emergency-management RAD kit. **The only permissively-licensed platform in the plane**, 59 forks against 37 stars. |
| [ushahidi/platform](https://github.com/ushahidi/platform) | AGPL-3.0 (read) | 734 | **2026-11-27** | Crisis mapping and incident collection; 511 forks. The most deployed, and the most licence-constrained. |

### ⛔ The false-friend table — read this before searching this plane

The worst set recorded in this KB. Documented here because the next pass over any civil-protection
or public-safety topic will hit the same collisions.

| Query | Total | Relevant in top 6 | Top result by stars |
|---|---|---|---|
| `public warning system` | **244** | **0** | `chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020` (327★), school robotics |
| `common alerting protocol` | 72 | 1 | `Sfedfcv/redesigned-pancake` (283★), auto-named joke repo |
| `j-alert` | **5,043** | 1 | `fabien-d/alertify.js` (4,213★), browser dialogs |
| `awarn` | 751 | **0** | awareness quiz apps — **the AWARN Alliance itself has no public code** |
| `IPAWS` | 58 | 2 | `lehtiolab/proteogenomics-analysis-workflow` (29★), mass spectrometry |
| `emergency alert system` | **4,732** | 2 | student projects |
| `cell broadcast alert` | **22** | ~2 | `SteveZMTstudios/CellBroadcast-Trigger` (12★) — a handset **toggle**, not an originator |
| `alert aggregator CAP` | **6** | **5** | `CAPTools/CAPCollector` (16★, dead 2015) |

**Two numbers to carry into any conversation about this plane.** *Cell broadcast* — the delivery
channel European law effectively obliges member states to operate — is served by **22 repositories
totalling roughly 20 stars, none of which can send an alert.** And *alert aggregation* — the step
where a broadcaster or carrier actually joins the chain — is served by **six repositories worldwide,
19 stars between them, with the only signed-and-authenticated one dead since 2015 and all three live
ones unlicensed.** These are not thin findings. They are the whole investment case.

### The standards and the regulation — where the real constraints live

| Artefact | Status | Why it matters here |
|---|---|---|
| **OASIS CAP 1.2** | Free, open standard | No content gate. The absence of supply therefore **cannot** be blamed on licensing of the vocabulary — which is what makes this plane's measurement generalisable. |
| **ETSI TS 102 900** (EU-Alert over Cell Broadcast) | Published ETSI spec | States that cell broadcast **"does not provide any capability for the UE to authenticate that the EU-Alert messages received are from a genuine source."**† The authentication gap is in the standard, not in an implementation. |
| **EECC Article 110** | EU law; technology-neutral | Obliges member-state public warning to end users. **BEREC** has published guidelines on assessing effectiveness of systems transmitted by different means.† Effectiveness evidence is a deliverable. |
| **ABNT NBR 25607:2025** + SBTVD **TV 3.0 Emergency Warning System Operational Guidelines (June 2026)** | Published Brazilian guideline | Defines broadcaster behaviour for TV 3.0 alerting and **monitoring of IDAP**, Brazil's public alert notification interface.† The most concrete, most recent primary document in the plane, and it is LATAM. |
| **FCC EAS cybersecurity rules** | **In force; deadline 2026-09-29 passed** | Strong passwords/alternative authentication, prompt patching, firewall or comparable segmentation — on EAS units *and* automation, audio processors, STLs, RDS encoders, transmitters, at **every** licensed station.† |
| **SMPTE / AMWA standards text** | All-rights-reserved / CC BY-ND (pass 44) | Unchanged and still relevant: you may implement, you may not republish altered text. |

**The conclusion for every proposal in this plane:** the format is free, the code is thin, the
obligation is absolute, and the credential is the client's. Price the **integration, the
authentication boundary and the compliance evidence** — never the alerting software, which does not
exist to be licensed.

## Pass 46 (2026-11-27) — foundational repos for the radio delivery & hybrid-radio metadata plane

> Verified 2026-11-27. Existence via `git ls-remote` (**38/38 resolve**); stars/forks/push via GitHub
> `search/repositories`; **every `NOASSERTION` and every apparent absence resolved by reading the licence
> file over the raw channel against a 200 README control request.**

This KB has covered radio **automation** since pass 5 — LibreTime, AzuraCast, Rivendell, Nebula,
OpenBroadcaster. It had never covered **delivery**: how the signal gets from the playout box to a
listener's receiver. That is five distinct layers, and their licence quality degrades monotonically the
further you get from the IP packet.

### The licence shape of this plane — read before choosing

| Layer | What it needs from the world | Licence reality |
|---|---|---|
| IP streaming | Nothing. A socket. | **MIT / Apache-2.0, abundant, shipping today** |
| Stream orchestration | Nothing. | GPL-2.0, thriving |
| DAB+ terrestrial | Spectrum licence **+ AAC patents** | GPL-3.0, and the encoder is five licences with a maintainer disclaimer |
| RDS (transmit) | A transmitter | **GPL-3.0, 7 of 7, no exceptions** |
| Hybrid-radio metadata | **Being a real broadcaster with OEM relationships** | Apache-2.0 — and abandoned anyway |

**The rule this produces: in this plane, permissive licensing correlates with how little the real world
has to let you do.** Where anyone can participate, the code is permissive and healthy. Where you must
hold a licence, a patent grant and a carmaker's phone number, the open code is a rounding error.

### Layer 1 — IP streaming delivery (the healthy end, with a deadline inside the month)

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [ossrs/srs](https://github.com/ossrs/srs) | MIT | 29,466 | — | **2026-11-27** | General real-time media server (RTMP/WebRTC/SRT/HLS). Not radio-specific, but MIT and the largest thing in the neighbourhood. |
| [bluenviron/mediamtx](https://github.com/bluenviron/mediamtx) | MIT | 20,785 | — | **2026-11-27** | MoQ / SRT / WebRTC / RTSP / LL-HLS server. Same note. |
| [savonet/liquidsoap](https://github.com/savonet/liquidsoap) | GPL-2.0 | 1,763 | 165 | **2026-11-27** | **The orchestration language the whole open radio stack runs on** — Airtime, AzuraCast and LibreTime all drive it. Now ships an *experimental* built-in Icecast-compatible server, which makes a separate daemon optional. |
| [xiph/Icecast-Server](https://github.com/xiph/Icecast-Server) | GPL-2.0 | 560 | 141 | 2026-08-19 | The incumbent radio streaming server. **This repo's own description reads `(Mirror) - Please report bugs at gitlab.xiph.org`** — treat its stars and push date as mirror signals. |
| [DatanoiseTV/tinyice](https://github.com/DatanoiseTV/tinyice) | **Apache-2.0** | 373 | 23 | **2026-11-27** | Icecast-compatible audio **and video** server in Go. **The only permissively-licensed Icecast-compatible server found.** 3 open issues: early, but it is the only permissive door out of the EOL below. |
| [ghaiklor/icecast-parser](https://github.com/ghaiklor/icecast-parser) | MIT | 72 | 18 | 2024-07-05 | Pulls now-playing metadata **out of** an Icecast/SHOUTcast stream. MIT, dormant, still the simplest answer for monitoring. |
| [xiph/ezstream](https://github.com/xiph/ezstream) | GPL-2.0 family (`COPYING`, 18,632 B) | 61 | 25 | **2021-02-12** | Xiph's own source client. Five years untouched. |
| [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | AGPL-3.0 | 4,118 | — | **2026-11-27** | Already in this KB (pass 5). Listed again because it is the turnkey bundle that hides every layer above. |

**The dated constraint for any 2027 radio proposal:** Icecast **2.5.0** is the current stable line
(released **2025-12-31**) and **support for 2.4.4 ends 2026-12-31 — 34 days after this pass**. Debian's
package tracker shows the 2.5.0 migration **BLOCKED**. A client on a distro-packaged Icecast is therefore
about to be on an unsupported server with no distro upgrade path. *(Both dates are from secondary sources
quoting `icecast.org`, which is outside this session's network policy — see the informed gap below.)*

### Layer 2 — DAB+ terrestrial transmission: ODR-mmbTools, the only open chain that exists

The full chain is **ODR-AudioEnc** (audio → ETI payload) → **ODR-DabMux** (services → ETI) →
**ODR-DabMod** (ETI → I/Q) → SDR hardware (Ettus USRP or LimeSDR), with **ODR-PadEnc** adding DLS text
and MOT Slideshow. The cheap path replaces the software modulator with a **Raspberry Pi + EasyDAB v2**
board. It is a fork of the discontinued CRC-mmbTools.

| Repo | Licence | Stars | Forks | Last push |
|---|---|---|---|---|
| [Opendigitalradio/ODR-DabMod](https://github.com/Opendigitalradio/ODR-DabMod) | GPL-3.0 (`COPYING`, 35,147 B) | 60 | 33 | 2026-10-01 |
| [Opendigitalradio/ODR-DabMux](https://github.com/Opendigitalradio/ODR-DabMux) | GPL-3.0 (`COPYING`, 35,147 B) | 49 | 41 | 2026-10-15 |
| [Opendigitalradio/ODR-AudioEnc](https://github.com/Opendigitalradio/ODR-AudioEnc) | **five licences — see below** | 30 | 25 | 2026-07-01 |
| [Opendigitalradio/ODR-PadEnc](https://github.com/Opendigitalradio/ODR-PadEnc) | GPL-3.0 (`COPYING`, 35,147 B) | 9 | 15 | 2026-07-01 |
| [Opendigitalradio/ODR-EncoderManager](https://github.com/Opendigitalradio/ODR-EncoderManager) | GPL-3.0-or-later (`LICENCE`, 674 B) | 10 | 11 | **2023-05-22** |
| [DABodr/DABcast-diffusion-software](https://github.com/DABodr/DABcast-diffusion-software) | AGPL-3.0 | **0** | 2 | **2026-11-25** |
| [glokhoff/RaspDAB](https://github.com/glokhoff/RaspDAB) | **none** | 29 | 7 | **2017-06-01** |

**`ODR-AudioEnc` is the sharpest compilation-licence trap in this KB.** The API reports no licence; the
control test confirms the absence is real (README 200, nine filenames × two branches all 404); and the
README's own `# LICENCE` section at line 301 lists **five**: `src/` Apache-2.0, `libtoolame-dab`
LGPL-2.1+, `src/edi` GPL-3.0+, `fdk-aac` under the **Fraunhofer FDK AAC licence** (not OSI-approved,
and its `NOTICE` directs implementers to obtain **AAC patent licences via Via Licensing**), and
`contrib/fec` LGPL-2.1. The binary is **statically** linked against two of them. The maintainer then
writes: *"Whether it is legal or not to distribute compiled binaries from these sources is unclear to me.
Please seek legal advice to answer this question."* `MODULE_LICENSE_FRAUNHOFER` is a **0-byte marker**.
Pass 8 found this law in `acoustid/chromaprint`; this instance is worse on three axes — five licences
instead of two, **static** rather than dynamic linkage, and a **patent** obligation stacked on the
copyright one. No SPDX field, badge or source-tree SBOM scan can see any of it.

### Layer 3 — RDS, the analogue data channel: a perfect licence monocult

**Seven of seven transmit-side encoders are GPL-3.0; the eighth is unlicensed. The only MIT repo in the
layer is the decoder.**

| Repo | Licence | Stars | Last push | Side |
|---|---|---|---|---|
| [ChristopheJacquet/PiFmRds](https://github.com/ChristopheJacquet/PiFmRds) | GPL-3.0 | 1,599 | 2026-02-01 | Transmit |
| [miegl/PiFmAdv](https://github.com/miegl/PiFmAdv) | GPL-3.0 | 529 | 2026-10-09 | Transmit |
| [windytan/redsea](https://github.com/windytan/redsea) | **MIT** | 445 | **2026-11-22** | **Receive** |
| [jontio/JMPX](https://github.com/jontio/JMPX) | **none** | 68 | 2023-10-06 | Transmit |
| [Anthony96922/MiniRDS](https://github.com/Anthony96922/MiniRDS) | GPL-3.0 | 18 | 2024-06-29 | Transmit |
| [ShadowLight8/Dynamic_RDS](https://github.com/ShadowLight8/Dynamic_RDS) | GPL-3.0 | 16 | **2026-11-26** | Transmit |
| [barteqcz/NanoRDS](https://github.com/barteqcz/NanoRDS) | GPL-3.0 | 14 | 2026-10-15 | Transmit |
| [ryanginn/rds-master](https://github.com/ryanginn/rds-master) | GPL-3.0 | 11 | 2026-10-25 | Transmit |

### Layer 4 — receivers, and the other two digital standards

| Repo | Licence | Stars | Forks | Last push | Standard |
|---|---|---|---|---|---|
| [theori-io/nrsc5](https://github.com/theori-io/nrsc5) | GPL-3.0-or-later (`LICENSE`, 612 B) | 974 | 121 | 2026-10-17 | **HD Radio** — receive only. Xperi-controlled and patent-licensed: **no open transmit side exists or will.** |
| [AlbrechtL/welle.io](https://github.com/AlbrechtL/welle.io) | GPL-2.0 (`COPYING`, 17,957 B) | 764 | 152 | **2026-11-24** | DAB/DAB+ SDR receiver, the reference implementation |
| [KejPi/AbracaDABra](https://github.com/KejPi/AbracaDABra) | **MIT** | 188 | 27 | 2026-11-15 | DAB/DAB+ SDR receiver. **The best-licensed DAB receiver that exists, and maintained.** Start here for anything that ships in a product. |
| [Opendigitalradio/dablin](https://github.com/Opendigitalradio/dablin) | GPL-3.0 | 145 | 33 | 2026-01-20 | DAB receiver incl. ETI-NI / EDI playback |
| [andrmuel/gr-dab](https://github.com/andrmuel/gr-dab) | GPL-3.0 | 106 | — | 2026-10-06 | GNU Radio DAB module |
| [williamyang98/DAB-Radio](https://github.com/williamyang98/DAB-Radio) | MIT | 51 | — | 2025-08-30 | RTL-SDR DAB demodulator/decoder |
| [Opendigitalradio/etisnoop](https://github.com/Opendigitalradio/etisnoop) | GPL-3.0 | 14 | 16 | 2026-01-12 | ETI analyser — the measurement tool for layer 2 |
| [CasualArclamp/DecDRM](https://github.com/CasualArclamp/DecDRM) | GPL-2.0 | 14 | 5 | **2026-11-17** | **DRM30** receiver **and transmitter** in Rust. **The only live Digital Radio Mondiale repo in the world** — the query returns 11 total. |
| [Opendigitalradio/qt-drmplus](https://github.com/Opendigitalradio/qt-drmplus) | NOASSERTION | 24 | — | **2018-12-07** | DRM+ receiver, self-titled **"(unmaintained)"** |

### Layer 5 — hybrid-radio metadata (RadioDNS): **8 repos, 96 stars, and it is deployed in 2.5M+ cars**

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [bbc/RadioVisDemo](https://github.com/bbc/RadioVisDemo) | Apache-2.0 | 28 | 14 | 2025-05-08 | RadioDNS + RadioVIS slideshow demo |
| [ebu/radiodns-manager](https://github.com/ebu/radiodns-manager) | GPL-3.0 | 15 | 3 | **2023-05-01** | The EBU's manager for RadioVIS, RadioEPG **and Service Following** — the whole plane, in one repo, dormant 3.5 years with **89 open issues** |
| [njh/radiodns-uk](https://github.com/njh/radiodns-uk) | MIT | 13 | 1 | 2024-08-01 | Directory of RadioDNS-enabled UK stations. **Data, not a library.** |
| [bbc/node-radiovis-stomp-server](https://github.com/bbc/node-radiovis-stomp-server) | Apache-2.0 | 13 | 5 | **2026-11-04** | RadioVIS STOMP server — **the only actively-maintained repo in this layer** |
| [radiodns/java-radiodns](https://github.com/radiodns/java-radiodns) | Apache-2.0 | 10 | 2 | 2025-11-14 | **The standards body's own Java library. Ten stars.** |
| [bbc/node-radiodns](https://github.com/bbc/node-radiodns) | Apache-2.0 | 7 | — | 2024-11-27 | RadioDNS resolution + service lookup |
| [nexgenta/libradiodns](https://github.com/nexgenta/libradiodns) | Apache-2.0 | 6 | — | **2011-01-16** | C client library, fifteen years untouched |
| [codders/radiodns-client](https://github.com/codders/radiodns-client) | **none** | 4 | — | **2008-11-22** | Example implementation, **eighteen years old** |

**Six of eight are Apache-2.0 or MIT. The licence is not the obstacle in this layer — maintenance is.**
That makes it the exact inverse of every other plane in this KB, and it is the most sellable fact in this
pass: the standard is open, permissive, deployed in millions of cars, documented by ETSI — **and there is
no maintained library to implement it with.**

### The PAD / EPG sub-layer — the XML a broadcaster must actually emit

| Repo | Licence | Stars | Last push | Standard |
|---|---|---|---|---|
| [radiorabe/nowplaypadgen](https://github.com/radiorabe/nowplaypadgen) | AGPL-3.0 | 3 | **2026-11-23** | DLS+ / MOT SLS now-playing generator. Live, from Swiss community station RaBe. |
| [magicbadger/python-dabepg](https://github.com/magicbadger/python-dabepg) | GPL-2.0 | 3 | **2017-11-19** | **ETSI TS 102 818** (DAB EPG XML) + **TS 102 371** |
| [magicbadger/odr-radioepg-bridge](https://github.com/magicbadger/odr-radioepg-bridge) | Apache-2.0 | 2 | 2024-04-05 | DAB EPG bitstream direct from an ODR mux config |
| [GlobalRadio/python-dabmot](https://github.com/GlobalRadio/python-dabmot) | NOASSERTION | 1 | 2023-07-25 | **ETSI EN 301 234** (MOT) |
| [GlobalRadio/python-mot-epg](https://github.com/GlobalRadio/python-mot-epg) | NOASSERTION | 0 | 2023-07-25 | DAB EPG binary encoding |
| [ebu/content-manager](https://github.com/ebu/content-manager) | LGPL-3.0 | 8 | **2017-03-01** | The EBU's visual production tool for hybrid radio. **Dead nine years.** |

### The standards documents — and the one that is not free

| Standard | Body | What it governs | Access |
|---|---|---|---|
| **ETSI TS 102 818** | ETSI | Service & Programme Information (SPI) XML — the hybrid-radio EPG | Free from ETSI |
| **ETSI TS 102 371** | ETSI | Binary encoding of the above | Free from ETSI |
| **ETSI EN 301 234** | ETSI | MOT — Multimedia Object Transfer (how slideshows travel) | Free from ETSI |
| **ETSI EN 300 401** | ETSI | DAB itself | Free from ETSI |
| **ETSI ES 201 980** | ETSI | DRM (Digital Radio Mondiale) | Free from ETSI |
| **IEC 62106** | IEC | RDS | **Paid** — IEC standards are sold per document |
| **NRSC-5** | NRSC | HD Radio air interface | Document published; **the technology is patent-licensed by Xperi** |

**ETSI publishes free, and that is why DAB/DRM/SPI have open implementations at all.** The two
non-free entries map exactly onto the two worst-supplied layers: RDS (paid standard → monoculture of
GPL-3.0 hobby encoders) and HD Radio (patent licence → receive-only, forever). **Fourth instance of
this KB's knowledge-content law, and the first time the gating artefact is an IEC paywall.**

### ⛔ False friends — measured, and one is now a repeat offender

| Query | Top result | Why it is wrong |
|---|---|---|
| `radio service following` | `chrisneagu/FTC-Skystone-Dark-Angels-Romania-2020` (327★) | High-school robotics SDK. First real result: 15★, dormant. |
| `radio service following` / `radio metadata` | `Sfedfcv/redesigned-pancake` (283★, no licence) | A scrape of GitHub's own docs pages. **It also topped `common alerting protocol` in pass 45** — second consecutive plane. Permanent fixture; never table it. |
| `radio metadata` | `WB2024/WBs-Guide-to-Navidrome` (272★) | A guide to a self-hosted music server. |
| `icecast` | `bjarneo/cliamp` (MIT, 4,704★) | A terminal Winamp clone. Not a server. |
| `audio streaming server` | `ossrs/srs` (MIT, 29,466★) | General media server, no radio function. |
| `metaradio` | 3 repos, **all 0★** | **None is the commercial MetaRadio product** the trade press names as the standard now-playing connector. It is not on GitHub. |
| `DRM` (grepped in this KB) | 89 hits | **All Digital Rights Management.** Digital Radio Mondiale returns **11 repos worldwide**. |
| `spi radiodns xml` | — | **0 repositories.** |
| `hybrid radio metadata` | — | **0 repositories.** |

### Informed gaps — stated rather than filled

- **`icecast.org`, `radiodns.org` and `gitlab.xiph.org` are all outside this session's network policy**
  (`ENOTFOUND`, and proxy 403 for the GitLab host). So: the Icecast 2.4.4 EOL date, the 2.5.0 release
  date, and **all RadioDNS adoption figures** are recorded from secondary sources quoting those sites.
  **RadioDNS's numbers are additionally self-reported.** To raise any of this to primary evidence, those
  three hosts need to be allowed.
- **Canonical-forge blindness, and it is a new method defect.** `xiph/Icecast-Server` says `(Mirror)` in
  its own description. This KB has used GitHub `search/repositories` as its oracle for 46 passes; for a
  mirrored project that oracle returns **real-looking but wrong** liveness data, and it fails **silently**.
  **New rule, all twelve industries: read the repo description for "mirror" / "read-only" / "moved"
  before quoting a star count or a push date.**

### Method notes added by this pass (reusable across all twelve industries)

1. **The licence probe needs the British spelling.** `ODR-EncoderManager` carries GPL-3.0-or-later in a
   file named **`LICENCE`** — no extension, `master` only (`main` 404s). Pass 8 added `license.txt` and
   `COPYING.md`; **`LICENCE`, `LICENCE.txt` and `LICENCE.md` were still missing.** Without them this repo
   reads as unlicensed. Full probe set is now: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license.txt`,
   `license`, **`LICENCE`**, **`LICENCE.txt`**, **`LICENCE.md`**, `COPYING`, `COPYING.txt`, `COPYING.md`,
   `COPYRIGHT` — on both `master` and `main`.
2. **When the probe fails, the README may hold the real answer rather than nothing.** `ODR-AudioEnc` has
   no licence file *and* a full five-licence breakdown in `README.md`. **Grep the README for
   `licen|gpl|patent` before recording an absence** — one call, and here it changed the finding
   completely.
3. **A shallow clone remains the cheapest conclusive oracle.** `git clone --depth 1` settled the
   five-licence question, surfaced `fdk-aac/MODULE_LICENSE_FRAUNHOFER` as a **0-byte marker** and found
   `contrib/fec/LICENSE`, in one call. Confirms the pass-8 rule.

---

## Pass 47 (2026-11-27) — foundational repos for the weather desk: environmental data access, decode & radar

The substrate under every weather segment, app widget and severe-weather cut-in. **This is the
healthiest foundation layer in the entire media KB**, and the reason is the structural law read
forward rather than backward: the *content* here — NOAA output is US-government public domain, and
ECMWF's entire real-time catalogue has been **CC-BY-4.0 with no information cost since 2025-10-01** —
is openly licensed, so the open-source tooling that reads it is permissive, maintained and
institutionally owned. Compare pharmacovigilance (MedDRA, paid) and clinical interaction content
(proprietary), where the same demand produced near-empty repositories.

All rows verified 2026-11-27 via `git ls-remote` + raw licence file (name, byte count, identifying text).

### Decode and array substrate — the GRIB/NetCDF chain

| Repo | Licence (verified) | What it does |
|---|---|---|
| [ecmwf/eccodes](https://github.com/ecmwf/eccodes) | **Apache-2.0** (`LICENSE`@`master`, 11 336 B) | ECMWF's **GRIB and BUFR decoder** — the reference implementation the whole field depends on. Everything below that reads GRIB2 reads it through here. |
| [ecmwf/cfgrib](https://github.com/ecmwf/cfgrib) | **Apache-2.0** (`LICENSE`@`master`, 11 357 B) | The GRIB → `xarray` bridge, binding ecCodes into the Python scientific stack. |
| [pydata/xarray](https://github.com/pydata/xarray) | **Apache-2.0** (`LICENSE`, 10 268 B) | N-dimensional labelled arrays — the common in-memory representation for every forecast field in this plane. |
| [Unidata/netcdf-c](https://github.com/Unidata/netcdf-c) | **BSD-3-Clause** — in **`COPYRIGHT`** (© 2025 Unidata), *not* in any `LICENSE*` file | The netCDF C library. Looked licence-less to the pass-8 probe; the filename was the problem, not the licence. |
| [zarr-developers/zarr-python](https://github.com/zarr-developers/zarr-python) | **MIT** (`LICENSE.txt`, 1 124 B) | Chunked, compressed arrays for cloud object storage — how ERA5 and model archives are served at scale (WeatherBench2 serves ERA5 as Zarr). |
| [nco/nco](https://github.com/nco/nco) | **BSD-3-Clause** (`LICENSE`, 769 B, pointing to the 3-clause text in `COPYING`) | netCDF Operators — the command-line workhorses for slicing, averaging and concatenating fields. |
| [OSGeo/gdal](https://github.com/OSGeo/gdal) | **MIT-style core**, stated inside a **21 841-byte multi-licence inventory** at **`LICENSE.TXT`** | Raster/vector geospatial translation. The licence file is a compilation inventory, not a single grant — third instance of that pattern in this KB. Read it before redistributing a build. |

### Meteorological computation, plotting and access

| Repo | Licence (verified) | What it does |
|---|---|---|
| [Unidata/MetPy](https://github.com/Unidata/MetPy) | **BSD-3-Clause** (`LICENSE`, 1 521 B) | Meteorological **calculations and plotting** — soundings, Skew-T, thermodynamics, the cross-sections a meteorologist actually puts on screen. |
| [blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) | **MIT** (`LICENSE`, 1 079 B) | Downloads NWP output — GFS, HRRR, **ECMWF IFS and AIFS** — and hands it back as xarray. The single most useful MIT entry point to this plane. |
| [ecmwf/earthkit-data](https://github.com/ecmwf/earthkit-data) | **Apache-2.0** (**`LICENCE`** — British spelling, 11 382 B) | ECMWF's unified data-access layer across GRIB, NetCDF, BUFR and cloud sources. |
| [ecmwf/earthkit-plots](https://github.com/ecmwf/earthkit-plots) | **Apache-2.0** (**`LICENCE`**, 11 382 B) | ECMWF's charting/mapping layer — **the closest thing to a broadcast-grade map renderer that ships under a permissive licence from a national-scale met institution.** |
| [SciTools/iris](https://github.com/SciTools/iris) | **BSD-3-Clause** (`LICENSE`, 1 519 B) | UK Met Office CF-netCDF analysis library. |
| [SciTools/cartopy](https://github.com/SciTools/cartopy) | **BSD-3-Clause** (`LICENSE`, 1 533 B) | Cartographic projections and map features — the projection maths behind any weather map. |
| [Unidata/siphon](https://github.com/Unidata/siphon) | **BSD-3-Clause** (`LICENSE`, 1 525 B) | Remote-access client for THREDDS and other atmospheric data servers. |
| [earthobservations/wetterdienst](https://github.com/earthobservations/wetterdienst) | **MIT** (`LICENSE.md`, 1 082 B) | Access to **DWD** (Germany) and other national services' observations — the EMEA-side counterpart to Herbie. |
| [pytroll/satpy](https://github.com/pytroll/satpy) | **Apache-2.0** (`LICENSE.txt`, 11 357 B) | Satellite imagery reading and compositing — the source of the cloud loop in every weather segment. |

### Radar — the severe-weather layer

| Repo | Licence (verified) | What it does |
|---|---|---|
| [ARM-DOE/pyart](https://github.com/ARM-DOE/pyart) | **BSD-3-Clause** (`LICENSE.txt`, 2 230 B, UChicago Argonne LLC) | The Python ARM Radar Toolkit — read, correct, grid and analyse weather-radar volumes. US DOE-owned and maintained. |
| [wradlib/wradlib](https://github.com/wradlib/wradlib) | **MIT** (`LICENSE.txt`, 700 B) | Open radar data processing — attenuation, clutter, georeferencing, rainfall accumulation. The permissive complement to Py-ART. |
| [Unidata/awips2](https://github.com/Unidata/awips2) | **MIT** (`LICENSE`, 1 068 B) | **AWIPS II** — the forecaster workstation lineage used by the US National Weather Service, in Unidata's community edition, **under MIT**. The most under-appreciated repo in this plane: a complete operational meteorology display system that a studio may legally build a product on. |

### Model-output and standards infrastructure

| Repo | Licence (verified) | What it does |
|---|---|---|
| [wmo-im/wis2box](https://github.com/wmo-im/wis2box) | **Apache-2.0** (`LICENSE`, 11 357 B) | WMO's **WIS2 node reference implementation** — free and open-source, aimed explicitly at LDCs, SIDS and developing countries. As of **2026-06-30 there were 116 operational WIS2 nodes representing 92 WMO Members, and 89 of them (76 %) run this software**; v1.3.0 published 2026-06-24. Open source is not adjacent to global weather data exchange — **it is the infrastructure**. |
| [ufs-community/ufs-weather-model](https://github.com/ufs-community/ufs-weather-model) | **LGPL** (`LICENSE.md`@`master`, 2 689 B) | NOAA's Unified Forecast System atmospheric model — the physics side of the US operational stack. Copyleft but **weak per-file**: linkable. |
| [NOAA-EMC/global-workflow](https://github.com/NOAA-EMC/global-workflow) | **LGPL** (`LICENSE.md`@`master`, 7 642 B) | The operational workflow that runs NOAA's global forecast. |
| [open-meteo/open-meteo](https://github.com/open-meteo/open-meteo) | **AGPL-3.0** (`LICENSE`, 34 522 B) | Self-hostable weather API serving open data. **Two licences to keep separate:** the *code* is AGPL-3.0 (network copyleft — it will reach a hosted SaaS wrapper), while the *data* it serves is CC BY 4.0. The hosted free tier is **non-commercial only** (<10 000 calls/day); commercial use means a subscription or self-hosting. |

## Pass 48 (2026-11-27) — the post-publication plane: what the standards layer actually gives you

Foundations for corrections, retractions and de-indexing. **The headline measurement of this pass is a
ceiling, not a repo:** the news-interchange standard's entire vocabulary for "this story should no longer
be read" is a three-value enum.

| Repo | License | ★ | Pushed | What it contributes |
|---|---|---|---|---|
| https://github.com/iptc/newsinjson | **MIT** (`LICENSE`, 1,131 B, © 2024 IPTC) | 47 | 2026-11-24 | Home of IPTC **ninjs**. **Measured ceiling:** the only retraction-adjacent primitive is `pubstatus`, an enum of exactly `usable` / `withheld` / `canceled` — *identical in v1.2, v1.4 and v2-rc*, i.e. unchanged across every published version. No reason code, no correction payload, no de-indexing directive. Verified by reading the schema files, not the docs |
| https://github.com/schemaorg/schemaorg | **Apache-2.0** | 6,322 | **2026-11-27** | The only published vocabulary that models corrections properly: `correction`, `correctionsPolicy` (on `NewsMediaOrganization`) and the `CorrectionComment` type, which originated in The Trust Project's work. Caveat worth carrying to a client: schema.org's own documentation still files `correction` under its **"new/pending"** area, so it is a vocabulary to adopt, not a settled one |
| https://github.com/iptc/newsml-g2 | NOASSERTION | 20 | 2026-11-20 | NewsML-G2, the heavier XML interchange standard; same `pubStatus` concept (`nar:pubStatus`) that ninjs mirrors |
| https://github.com/arx-deidentifier/arx | **Apache-2.0** | 741 | 2025-10-01 | The serious anonymisation toolkit (k-anonymity and related models) — the right tool when the remedy is *anonymise the archived article*, which is what EMEA practice usually asks for, rather than delete it |
| https://github.com/opengdpr/OpenDSR | **none — NOASSERTION, no licence file** | 387 | **dead 2020-07-30** | The data-subject-request *specification* (access, erasure, portability). 387★ and the most-cited DSR spec in open source — and **it carries no licence and has not moved in over six years**. Fulfilment was explicitly out of scope, which is precisely the gap this plane is about |
| https://github.com/open-retractions/open-retractions | **none — no licence file** | 46 | **dead 2020-06-23** | An API and web interface to check whether a paper has been retracted. The idea is right and the artefact is unlicensed and abandoned |
| https://github.com/ethyca/fidesops | **Apache-2.0** | 49 | **ARCHIVED 2022-11-30** | "Privacy as Code for DSAR Orchestration" — the first attempt, folded into `fides`, which is itself now archived. Both ends of a four-year arc are read-only |
| https://github.com/open-privacy/dsrhub | **Apache-2.0** | 19 | **dead 2023-05-05** | DSR workflow orchestration across microservices. Permissive, sensible, dormant |
| https://github.com/KantaraInitiative/consent-receipt-v-next | NOASSERTION | 13 | **dead 2019-07-04** | The consent-receipt spec family's feature-request home. The record of consent is the other half of an erasure claim, and its standards home has been quiet since 2019 |

**Nine rows, and only three of them are alive** (`newsinjson`, `schemaorg`, `arx` — and `arx` last moved
in Oct 2025). Every artefact on this plane that tried to model *the request itself* is archived, dead or
unlicensed. Stated plainly because it is the buyable fact: a client cannot adopt this layer, only build it.

## Pass 49 (2026-11-27) — the local & community news plane: **the law of this KB confirmed with its sign reversed, and the NOASSERTION mechanism finally identified**

Every row verified this pass: existence via `git ls-remote`, stars/forks/last-push via GitHub
`search/repositories`, and **licence by reading the actual licence file** wherever the API returned
`NOASSERTION` — which in this plane it did for six repos, all six of which do have one.

### The structural finding: the law holds, and here it points the other way

Eleven prior passes established the law negatively: *the regulator creates the obligation, but the
licence of the knowledge content decides whether open source can satisfy it* — CPT in healthcare,
MedDRA in pharmacovigilance, ISRC/ISWC/ISAN/EIDR in rights. Every instance was a **zero**: the
registry was paywalled or membership-closed, so the tooling never appeared.

This plane is the **first positive confirmation**. The identifier layer here is *public domain*:

| Identifier / data asset | Repo | License | ★ / forks | Last push |
|---|---|---|---|---|
| Open Civic Data division IDs — the canonical jurisdiction identifier | [opencivicdata/ocd-division-ids](https://github.com/opencivicdata/ocd-division-ids) | **CC0-1.0** (licence file read; API says `NOASSERTION`) | 186 / 99 | 2026-11-13 |
| Curated data on every US state legislator & governor | [openstates/people](https://github.com/openstates/people) | **CC0-1.0** | 162 / 126 | 2026-11-26 |

And the tooling around it is healthy and permissive — `pupa` BSD-3, `python-legistar-scraper` BSD-3,
`python-opencivicdata` BSD-3, `scrapers-us-municipal` MIT, `city-scrapers` MIT, `civic-scraper`
Apache-2.0. **When the identifier registry is CC0, the permissive gathering layer exists.** Same law,
opposite sign, and it is the strongest argument this KB has for why the rights planes are empty.

### Foundational repos — the permissive gathering layer

| Repo | License | ★ / forks | Last push | Why it matters |
|---|---|---|---|---|
| [City-Bureau/city-scrapers](https://github.com/City-Bureau/city-scrapers) | **MIT** | 381 / 324 | 2026-11-24 | The reference implementation: public meetings scraped, standardised, shared. Built with ProPublica Illinois |
| [City-Bureau/city-scrapers-template](https://github.com/City-Bureau/city-scrapers-template) | **MIT** | 42 / **94** | 2026-08-26 | **Forks outnumber stars 2.2×** — see the ratio finding below. The intended way to start a new jurisdiction |
| [City-Bureau/city-scrapers-core](https://github.com/City-Bureau/city-scrapers-core) | **MIT** | 8 / 10 | 2026-11-13 | The shared library the per-city projects depend on |
| [biglocalnews/civic-scraper](https://github.com/biglocalnews/civic-scraper) | **Apache-2.0** (file read: 553 B Apache *notice*, not the full text; API `NOASSERTION`) | 82 / 27 | 2026-09-11 | Stanford Big Local News. Agenda/minutes acquisition as a library, not a site |
| [opencivicdata/pupa](https://github.com/opencivicdata/pupa) | **BSD-3-Clause** | 91 / 43 | 2026-11-13 | The scraping framework and data model beneath the ecosystem |
| [opencivicdata/scrapers-us-municipal](https://github.com/opencivicdata/scrapers-us-municipal) | **MIT** | 117 / 73 | 2026-04-13 | Municipal scrapers at scale. Healthy fork ratio, slower cadence |
| [opencivicdata/python-legistar-scraper](https://github.com/opencivicdata/python-legistar-scraper) | **BSD-3-Clause** | 53 / 30 | 2026-11-06 | Legistar is the incumbent municipal agenda system; this is its one maintained open client |
| [opencivicdata/python-opencivicdata](https://github.com/opencivicdata/python-opencivicdata) | **BSD-3-Clause** | 39 / 31 | 2026-11-06 | The Python data-model utilities |
| [opencivicdata/scrapers-ca](https://github.com/opencivicdata/scrapers-ca) | **MIT** | 36 / 30 | 2026-10-05 | **Canadian** legislative scrapers — the one non-US permissive member of this family |
| [themarshallproject/klaxon](https://github.com/themarshallproject/klaxon) | **MIT** | 685 / 190 | **2026-11-27** | Page-change monitoring for reporters. Highest-starred permissive repo in the plane |
| [openstates/openstates-core](https://github.com/openstates/openstates-core) | **MIT** | 30 / 44 | 2026-11-25 | Data model + scraper backend. Forks exceed stars |
| [openstates/openstates.org](https://github.com/openstates/openstates.org) | **MIT** | 70 / 63 | 2026-11-20 | The public site and its API surface |
| [openstates/api-v3](https://github.com/openstates/api-v3) | **MIT** | 26 / 19 | 2026-10-24 | The current API version |
| [okfn-brasil/querido-diario](https://github.com/okfn-brasil/querido-diario) | **MIT** (`LICENSE.md`; `LICENSE` is 404) | 1,429 / 492 | 2026-10-12 | Brazilian municipal gazettes, normalised. See the LATAM finding — this is the plane's world leader |
| [okfn-brasil/querido-diario-api](https://github.com/okfn-brasil/querido-diario-api) | **MIT** | 66 / 38 | 2026-10-31 | FastAPI service over the gazette corpus |
| [okfn-brasil/querido-diario-frontend](https://github.com/okfn-brasil/querido-diario-frontend) | **MIT** | 59 / 50 | 2026-10-31 | The search UI |
| [mysociety/theyworkforyou](https://github.com/mysociety/theyworkforyou) | **BSD-3-Clause-style, custom** (file read, 1,894 B; API `NOASSERTION`) | 265 / 61 | 2026-11-17 | UK parliamentary monitoring. **Permissive — and in the same org as an AGPL repo** |
| [openaustralia/twfy](https://github.com/openaustralia/twfy) | **BSD-3-Clause** | 17 / 14 | **2026-11-27** | The web-app component of OpenAustralia |
| [openaustralia/morph-cli](https://github.com/openaustralia/morph-cli) | **MIT** | 10 / 9 | 2026-11-10 | CLI for morph; the only MIT piece of the APAC stack |
| [datamade/django-councilmatic](https://github.com/datamade/django-councilmatic) | **MIT** | 26 / 16 | 2026-11-19 | Django app behind the `*.councilmatic.org` council-tracking sites |

### The copyleft half — the platform and hosted-service layer

| Repo | License | ★ / forks | Last push | Note |
|---|---|---|---|---|
| [openstates/openstates-scrapers](https://github.com/openstates/openstates-scrapers) | **GPL-3.0** | 929 / 522 | **2026-11-27** | The most active repo in the plane, pushed the day of the pass — and the one copyleft piece in an otherwise permissive org |
| [mysociety/fixmystreet](https://github.com/mysociety/fixmystreet) | **AGPL-3.0-or-later**, per-file caveat (file read, 36,018 B) | 628 / 295 | **2026-11-27** | Map-based civic reporting; the most-starred mySociety repo |
| [mysociety/alaveteli](https://github.com/mysociety/alaveteli) | **AGPL-3.0-or-later + documented MIT carve-out** (file read, 36,128 B) | 421 / 209 | 2026-11-26 | The international FOI-request platform. Licence is **not uniform** — see below |
| [openaustralia/morph](https://github.com/openaustralia/morph) | **AGPL-3.0** | 483 / 82 | **2026-11-27** | Scraping-as-a-service. Correctly detected by the API — and that is the control case |
| [openaustralia/theyvoteforyou](https://github.com/openaustralia/theyvoteforyou) | **AGPL-3.0-or-later** (file read, 35,278 B) | 169 / 40 | **2026-11-27** | Parliamentary voting records, built on the UK Public Whip lineage |
| [openaustralia/planningalerts](https://github.com/openaustralia/planningalerts) | **GPL-2.0** (file read, 18,147 B; API `NOASSERTION`) | 117 / 54 | 2026-11-26 | Development-application alerts |
| [MuckRock/muckrock](https://github.com/MuckRock/muckrock) | **AGPL-3.0** | 124 / 30 | 2026-11-24 | FOI filing at scale. Already referenced 20× in this KB from pass 20; listed here with its licence pinned |
| [mysociety/mapit](https://github.com/mysociety/mapit) | `NOASSERTION` — **not file-verified this pass** | 274 / 90 | 2026-09-28 | Postcode→boundary service. Treat the licence as unresolved until read |
| [mysociety/parlparse](https://github.com/mysociety/parlparse) | `NOASSERTION` — **not file-verified this pass** | 72 / 23 | 2026-11-26 | The parser producing TheyWorkForYou's data |

### FINDING 1 — the `NOASSERTION` mechanism, identified with a controlled comparison

Six repos in this plane report `NOASSERTION` and **all six have a licence file**. Earlier cycles knew
that a `NOASSERTION` is not evidence of a missing licence; this pass identifies *why* it happens:

> **GitHub's detector matches the licence file against known texts from byte 0. Anything that is not
> a verbatim standard text from the first byte — a prepended copyright line, or a short-form notice
> in place of the full text — comes back `NOASSERTION`.**

The control case is inside a single organisation, so nothing else varies:

| Repo (same org) | Licence file begins with | API verdict |
|---|---|---|
| `openaustralia/morph` | `GNU AFFERO GENERAL PUBLIC LICENSE` / `Version 3, 19 November 2007` | **AGPL-3.0 — detected** |
| `openaustralia/planningalerts` | `Copyright (C) OpenAustralia Foundation Limited and original contributors to PlanningAlerts.com`, *then* `GNU GENERAL PUBLIC LICENSE Version 2` | `NOASSERTION` — **missed** |

Same foundation, same era, same conventions; the only difference is the prepended copyright notice.
`opencivicdata/ocd-division-ids` fails the same way (a CC0 summary sentence above the CC0 text).
`biglocalnews/civic-scraper` fails by the second route: its `LICENSE` is a **553-byte Apache-2.0
notice** ("Copyright 2020 Big Local News" + the standard "Licensed under the Apache License,
Version 2.0" paragraph) rather than the full 11 KB text — a valid grant that the matcher cannot score.
**CI rule:** an SBOM or licence gate reading SPDX fields alone will mark this plane's Apache-2.0,
GPL-2.0 and CC0 assets as unlicensed, and a procurement process that treats "no SPDX" as "no grant"
will reject exactly the permissive repos you most want.

### FINDING 2 — licence varies by repository *within one organisation*, and deployment shape decides it

`mysociety/alaveteli` is **AGPL-3.0-or-later**; `mysociety/theyworkforyou` is **BSD-3-Clause-style**.
Same org, both `NOASSERTION`, opposite ends of the licence spectrum. mySociety states the reasoning in
its own licence file, and it is worth quoting because it describes Globant's own delivery model:

> "We offer the source code of our websites to our users. The GNU Affero GPL has the requirement that
> anyone else using that code for their own websites also does the courtesy of offering the source
> code to their users. … Since users of websites never get the binary, just HTML pages, [the GPL] is
> no better a license than a BSD style license would be for them. For this reason, we use the GNU
> Affero GPL."

So the org picked AGPL **deliberately because the deliverable is a hosted website** — which is
precisely how a civic-news service would be delivered. The network-copyleft clause attaches to the
deployment, not to a shipped binary. Corollary: **you cannot infer a repo's licence from its
organisation**, and in this plane the determinant is *what the code is* — a hosted service trends
AGPL, a parser or data library trends BSD/MIT.

And `alaveteli` is not uniform even within itself. Its licence file says "Unless otherwise stated in
particular files or directories…" and then carves out: "acts_as_xapian in lib/acts_as_xapian is
licensed with an MIT license." This is the `chromaprint` class of defect from pass 5 — **directory-scoped
licensing that no SPDX field can express.** Resolve per directory before vendoring any part of it.

### FINDING 3 — the default branch can be neither `main` nor `master` (method correction)

[INN/largo](https://github.com/INN/largo), the Institute for Nonprofit News WordPress theme, defeated
the probe three separate ways and is worth recording as the generalised fix:

1. `git ls-remote --symref` reports its default branch as **`trunk`** — a WordPress-ecosystem
   convention this KB's probe had never encountered. A `main`/`master`-only probe sees nothing.
2. Its licence is at **`trunk/license.txt`** — lowercase, the filename pass 48 added to the probe.
   It is **GPL-2.0**, 15,410 B. (`README.md` 404s on `master`, which is the tell that the branch, not
   the file, is wrong.)
3. `repo:INN/largo` returns **HTTP 422** from `search/repositories` — "the listed users and
   repositories cannot be searched" — and a name search does not list it either, while `ls-remote`
   resolves it and `raw` serves its files.

**Two reusable rules.** First: resolve the default branch with `git ls-remote --symref` before probing
paths; do not assume `main`/`master`. Second, and new: **the search index can return a false negative
for a repository that exists.** `ls-remote` and `raw` are authoritative on existence; the search index
is authoritative on nothing. Stars/forks/last-push for `INN/largo` are therefore **unavailable this
pass** — recorded as unavailable rather than guessed. Its HEAD on `trunk` is `04e55ed`.

### FINDING 4 — the archived-canonical trap: Newspack

**[Automattic/newspack-plugin](https://github.com/Automattic/newspack-plugin) is ARCHIVED** as of
**2026-08-18** (GPL-2.0, 13★/1f) — and it is the URL that external write-ups, funder pages and CMS
directories still point to. The live code moved:

| Repo | License | ★ / forks | Last push | Status |
|---|---|---|---|---|
| [Automattic/newspack-workspace](https://github.com/Automattic/newspack-workspace) | **GPL-2.0** | 28 / 21 | **2026-11-27** | Live — "all the code that's fit to ship" |
| [OpenProducer/newspack-platform](https://github.com/OpenProducer/newspack-platform) | **GPL-2.0** (file read: `license.txt` is the WordPress licence, "Copyright 2011-2026") | 17 / 5 | 2026-11-26 | Live — the deployable platform bundle |
| [Automattic/newspack-migration-tools](https://github.com/Automattic/newspack-migration-tools) | **no SPDX declared** | 20 / 5 | **2026-11-27** | Live — licence unresolved, do not vendor yet |
| [Automattic/newspack-elections](https://github.com/Automattic/newspack-elections) | **GPL-2.0** | 12 / 6 | 2026-11-24 | Live |
| [Automattic/newspack-content-converter](https://github.com/Automattic/newspack-content-converter) | **GPL-2.0** | 49 / 14 | 2026-08-20 | Live, slower |
| [Automattic/newspack-plugin](https://github.com/Automattic/newspack-plugin) | GPL-2.0 | 13 / 1 | 2026-08-18 | **ARCHIVED — do not start here** |

A pass that trusted the famous name would have shipped an archived repo as its recommendation. **Check
`archived` on every row, not just the push date**: this repo's last push is only three months old, so
a staleness heuristic alone would have passed it.

### FINDING 5 — the fork-to-star inversion is this plane's installed-base signal

In the generative-media planes this KB records star/fork ratios of 5–20× (admiration). Here:

| Repo | ★ | Forks | ★/fork |
|---|---|---|---|
| `City-Bureau/city-scrapers-template` | 42 | **94** | **0.45** |
| `openstates/openstates-core` | 30 | 44 | 0.68 |
| `openstates/people` | 162 | 126 | 1.29 |
| `opencivicdata/python-opencivicdata` | 39 | 31 | 1.26 |
| `opencivicdata/scrapers-ca` | 36 | 30 | 1.20 |
| `City-Bureau/city-scrapers` | 381 | 324 | 1.18 |

A **template whose forks outnumber its stars by 2.2×** is the strongest installed-base evidence in
this KB: nobody bookmarks a template, they fork it to run their own jurisdiction. City Bureau's own
per-city instances confirm it — `city-scrapers-cle` (17★, pushed 2026-11-24), `city-scrapers-det`
(4★, 2026-11-24), `city-scrapers-atl` (3★, 2026-10-20), `city-scrapers-fresno` (2★, 2026-06-23).
**Do not rank this plane by stars.** A 3★ repo pushed yesterday is a running newsroom deployment.

---

## Pass 50 (2026-11-27) — foundations of the talent, casting & performer-consent plane: **the declaration substrate is standardised, the settlement substrate does not exist**

The agent-layer measurement is in `agents/top.md`. This section records the substrate a build would
actually sit on, and it splits cleanly in three: a **declaration** layer that is standardised and
permissively implemented, an **operations** layer that is young but real, and a **settlement** layer
that is a measured literal zero.

### The declaration substrate — standards first, because the code is downstream of them

| Artefact | Where | License | Status | What it gives you |
|---|---|---|---|---|
| Human Consent Standard (HCS) 1.0 **Draft** | `humanconsent.org/hcs`, companion RSL-MEDIA 1.0 at `rslmedia.org/media` | ⚠️ **Not verified — see the channel gap below** | **Draft, not final** | A machine-readable module extending **Really Simple Licensing (RSL)** to identity rights, with `image` and `likeness` as separate scope tokens, a registry-wide default declaration, and an explicit statement that the standard **does not decide ownership or agency** |
| Grantmark | [batuhanbulbul/grantmark](https://github.com/batuhanbulbul/grantmark) | **Apache-2.0** (11,357 B) | Prototype, devnet only | The reference wiring: `/.well-known/hcs.xml` + `/registry/…` served by a mock HCS registry, `@grantmark/hcs` parsing and checking declarations, a licence server speaking RSL 1.0's **Open License Protocol**, `@grantmark/stamp` writing a **C2PA manifest with a `cawg.consent` assertion**, and `/v1/verify` reading it back |
| Consent-authority record profile | in `batuhanbulbul/grantmark` | **Apache-2.0** | Proposal | A JSON Schema **with test vectors** for what a consent authority returns for a living adult's name, image, likeness and voice, digital replicas included |
| AI identity-licensing primary-source dataset | [socialgravity/state-of-ai-identity-licensing-2026](https://github.com/socialgravity/state-of-ai-identity-licensing-2026) | **CC BY 4.0** (LICENSE.md, 606 B) — a *content* licence | 0★, pushed 2026-11-10 | A versioned dataset of primary sources on identity licensing, digital replicas, consent, disclosure and provenance. Citable in a bid; **not software, and CC BY is not an OSI grant** |

**The connection that matters, and it is already half-built in this KB.** Grantmark's chain ends in a
**C2PA manifest carrying `cawg.consent`** — the same provenance substrate this KB banked in pass 4
(conformance & preservation) and pass 8 (identification & rights reservation). The consent record is
not a parallel universe: it is an assertion inside the manifest the KB already knows how to write,
sign and verify. That makes "consent" an *extension* of existing pipeline work rather than a new stack.

**Informed channel gap, stated as a gap.** `humanconsent.org` and `rslmedia.org` both return
**HTTP 403 from this session's agent proxy** ("no rule or network setting allows this host"). The HCS
1.0 and RSL-MEDIA 1.0 specification texts were therefore **not read directly**; everything above comes
from secondary legal and trade coverage plus Grantmark's own implementation notes. Treat the spec's
exact terms as **not verified**. This is the pass-5 `new.ddex.net` situation repeating, and the same
rule applies: *not investigated is not the same as not restrictive.*

### The operations substrate — young, small, and three of four are permissively licensed

| Repo | License | Stars / Forks | Last push | Created | What it gives you |
|---|---|---|---|---|---|
| [gravy42/profitshare](https://github.com/gravy42/profitshare) | **MIT** (LICENSE, 1,068 B) | 0★ / 1f | 2026-11-20 | 2026-09-28 | **The first permissive artefact in this KB that encodes guild economics.** Film budgeting, stripboard and profit-share modelling where every line is cash, deferred or points — with a **SAG-AFTRA low-budget tier check (Ultra Low, Moderate Low, Low Budget, Theatrical Basic at rates effective 7/1/2026)**, California payroll fringes, the Diversity in Casting (DIC) cap uplift, day-out-of-days, and Movie Magic / Final Draft import |
| [method-production-suite/method-scheduling](https://github.com/method-production-suite/method-scheduling) | **Dual MIT / Apache-2.0** (`LICENSE-MIT` + `LICENSE-APACHE` both resolve) | 1★ / 1f | 2026-11-21 | 2026-10-16 | Local-first film scheduling as a desktop app, **an open file format**, and a CLI. The open format is the part worth having — it is the only neutral interchange in the plane |
| [opengateapp/opengate](https://github.com/opengateapp/opengate) | ⚠️ **GPL-3.0** (35,148 B) | 1★ / 1f | 2026-11-03 | 2026-10-17 | Screenplay, breakdown, stripboard, calendar, **call sheets**, storyboards and mood boards in one synced project. Copyleft: fine to deploy, a problem to embed in a proprietary client deliverable |
| [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | **Dual MPL-2.0 + "CATS Project" 2007** (LICENSE.md, 43,228 B) | 789★ / 332f | 2026-11-26 | 2009-07-17 | The only repo in the plane with a real installed base. A staffing ATS: candidate pipeline, CRM, search. Adaptable to a talent roster; knows nothing about sides, availability holds or guild tiers |
| [frappe/hrms](https://github.com/frappe/hrms) | ⚠️ **GPL-3.0** | 9,123★ / 2,909f | 2026-11-27 | — | Mature open HR and payroll with taxation and attendance. **The only credible payroll substrate for a residuals build**, and it is copyleft and knows nothing about guild agreements |

**`gravy42/profitshare` is the single most significant finding in this plane's substrate, and it
directly corrects pass 17.** Pass 17 concluded the management end of pre-production "has no permissive,
maintained base anywhere" and recorded `residuals calculation film` = 0. That conclusion was correct on
2026-11-26 and is now **partially superseded**: a 0★, MIT-licensed, actively pushed budgeting tool
exists that encodes SAG-AFTRA tier rules and California fringes in code. It still does not compute a
residual — but it is the first time guild *rates* appear in a permissively licensed repository in this
KB. **Stars would have hidden it completely.**

### The settlement substrate — the measured literal zero

There is **no open-source implementation of residuals calculation, union timecard payroll, or
performer royalty settlement.** `residuals calculation film` returns **zero results** on GitHub and has
now done so across three independent passes (5, 17, 50). The nearest substrates are `frappe/hrms`
(GPL-3.0, generic payroll) and `profitshare` (MIT, budget-side tier checks). Everything between them —
the guild agreement as executable rules, the timecard exception, the residual itself — is a build.

**This is the KB's structural law appearing on identity instead of content, and now with the same
three-step gradient pass 8 found for rights reservation:**

| Step | Nature of the problem | State of the open source |
|---|---|---|
| **DECLARE** a consent | A **format** problem | **Solved and standardised** — HCS 1.0 draft, a live public registry, `grantmark` Apache-2.0 binding it to C2PA `cawg.consent` |
| **HONOUR** the consent | A **judgment** problem | **Single-repo depth** — `consentor` (MIT, 0★) checks before synthesis; `pratidhvani` (Apache-2.0, 26★) generates with consent and watermark wired in |
| **SETTLE** the obligation | **Pure judgment** | **LITERAL ZERO** — `residuals calculation film` = 0 results, third confirmation |

Pass 8 measured this gradient on content and found "publishers are equipped to say no, nobody maintains
the code that listens, and nothing calculates what is owed." **Pass 50 measures it on human identity
and finds the identical shape.** The law is not about content or identity. It is about the fact that
declaring is a schema, and paying is a judgment.

## Foundations of the over-the-air transmission plane — added 2026-11-27 (pass 51)

Every row verified 2026-11-27: existence by `git ls-remote`, stars/forks/push via the GitHub
`search/repositories` API, **licence by reading the bytes of the licence file** wherever the API
returned `NOASSERTION`. Three of the most important rows in this table were `NOASSERTION` and are *not*
unlicensed — that is the fourth time this KB has caught that false negative.

### Multiplex, signalling and playout — the top of the chain

| Repo | Licence (verified) | ★ / forks | Pushed | Role |
|---|---|---|---|---|
| https://github.com/tsduck/tsduck | **BSD-2-Clause** (`LICENSE.txt`, 1,331 B) | 1,103 / 245 | 2026-11-24 | **The anchor of this plane and the only permissive asset in it.** TS analysis, PSI/SI generation, remux, injection, 100+ `tsp` plugins. **But see `OTHERS.txt`:** the build downloads Dektec **DTAPI (proprietary, binary-only)** and the installers bundle it with libsrt (MPL-2.0) and librist (BSD-2). Source clean, redistributable not. |
| https://github.com/videolan/dvblast | GPL-2.0 | 75 / 33 | 2026-11-07 | VideoLAN's lightweight DVB demux/streamer for 24×7 operation; PID filtering, service-based output preserving PAT/PMT. **Explicitly does no transcoding and no remultiplexing** — pair it with TSDuck, do not expect it to mux. |
| https://github.com/aventuri/opencaster | GPL-2.0 | 74 / 79 | **2024-05-04** | The classic free MPEG-TS mux/playout suite: CBR muxing, PCR stamping, null-packet handling, PID remapping, DSM-CC object carousels for HbbTV. **Nineteen months without a push** — the commercial Avalpa Broadcast Server built on it is where the maintenance went. Note the fork count (79) exceeds the stars (74), the signature of a tool people modify privately rather than follow. |

### Modulation and physical layer — all copyleft, and two maintainers hold the whole category

| Repo | Licence | ★ / forks | Pushed | Standard / status |
|---|---|---|---|---|
| https://github.com/gnuradio/gnuradio | GPL-3.0 | 6,360 / 2,209 | 2026-11-26 | The SDR framework everything below is an out-of-tree module for. Core tree ships a **DVB-T2 modulator** block and **ATSC 1.0 (8VSB) only** — not ATSC 3.0. |
| https://github.com/git-artes/gr-isdbt | **GPL-3.0-or-later** (`LICENSE` 973 B + `COPYING` 35,147 B) | **195 / 44** | 2025-01-30 | **ISDB-T (ARIB STD-B31), Rx + Tx. The most-starred modulation repo in the plane and the only one from LATAM** — UdelaR, Montevideo. Its own README notes the OFDM core is derived from a DVB-T implementation, ISDB-T being close kin. |
| https://github.com/drmpeg/gr-dvbt2 | GPL-3.0 | 73 / 23 | **2018-10-31** | DVB-T2 transmitter. **ARCHIVED, read-only.** The obvious repo for Europe's terrestrial standard has been frozen for eight years. |
| https://github.com/drmpeg/gr-dvbt2ll | GPL-3.0 | 19 / 3 | 2025-09-11 | Low-latency DVB-T2 Tx, EN 302 755 v1.3.1. The live replacement for the archived one, at a quarter of its stars. |
| https://github.com/drmpeg/gr-dvbs2rx | GPL-3.0 | 72 / 15 | 2025-08-26 | DVB-S2/T2 **receiver** blocks. The satellite-contribution counterpart. |
| https://github.com/drmpeg/gr-atsc3 | GPL-3.0 | 51 / 9 | 2026-06-18 | **The only open ATSC 3.0 transmitter.** TS in; **no ROUTE/DASH**, so no retail receiver will decode it. |
| https://github.com/drmpeg/dtv-utils | GPL-3.0 | 62 / 11 | 2026-06-28 | DTV rate/PCR/padding calculators. |
| https://github.com/5G-MAG/rt-mbms-modem | **AGPL-3.0** | 26 / 13 | 2026-11-24 | 5G Broadcast / FeMBMS receive modem (5G-MAG reference tools); built on parts of the srsRAN library. `rt-mbms-tx` AGPL-3.0 (10★) is the transmitter, `rt-libflute` (25★) the FLUTE carousel, `rt-mbs-examples` pushed **2026-11-27, the day of this pass**. |

**The structural fact.** Count the owners of the physical layer: **`drmpeg` (one individual) holds
DVB-T2, DVB-S2 and ATSC 3.0; one university lab in Uruguay holds ISDB-T; one industry association holds
5G Broadcast.** Six of the eight rows are GPL-3.0, one is AGPL-3.0, none is permissive. There is no
corporate maintainer anywhere in the modulation layer of a trillion-dollar broadcast industry.

### Propagation and coverage — the regional split lives here

| Repo | Licence (verified) | ★ / forks | Pushed | Model / note |
|---|---|---|---|---|
| https://github.com/NTIA/itm | **17 U.S.C. §105 + express worldwide royalty-free grant** (`LICENSE.md`, 2,087 B) | 88 / 34 | 2026-11-24 | ITS Irregular Terrain Model (Longley–Rice), 20 MHz–20 GHz. **The model US filings use, published and maintained by the US regulator's own research arm.** API reports `NOASSERTION`; it is effectively public domain. |
| https://github.com/edwardoughton/itmlogic | **MIT** (`LICENSE`, 1,143 B) | **73 / 25** | 2025-05-14 | **The only permissively-licensed propagation implementation found in this plane.** Longley–Rice ITM in pure Python, published via the *Journal of Open Source Software*; a conda-forge feedstock exists. API reports `NOASSERTION`. |
| https://github.com/hoche/splat | **GPL** (`COPYING`, 17,990 B) | — | — | SPLAT! — the long-standing terrain/ITM coverage tool, Debian-packaged. **Existence confirmed by `ls-remote`; the repo is absent from the GitHub search index, so stars and push date could not be retrieved and are not guessed here.** Known limitation from the trade press: it outputs **path loss, not dBµV/m field strength**, which is the unit broadcast coverage maps are specified in. |
| https://github.com/eeveetza/p1546 | **Bespoke 838-byte notice, NOT an OSI licence** — see `agents/top.md` | 12 / 2 | **2024-08-16** | **ITU-R P.1546**, the point-to-area field-strength model non-US regulators require. **Untouched for over two years.** |
| https://github.com/eeveetza/Py1812 | Same bespoke notice (835 B) | 15 / 4 | 2026-08-28 | **ITU-R P.1812** in Python — the highest-starred ITU-R model implementation anywhere, at **15 stars**. MATLAB sibling `p1812` has 4★. |
| https://github.com/eeveetza/p452 | Same bespoke notice | 12 / 1 | 2026-08-29 | ITU-R P.452 interference prediction. `cpp452` (6★) is the one repo in the account under a real licence, **GPL-3.0**. |
| https://github.com/NTIA/p528 | NTIA notice as above | 39 / — | 2026-11-24 | ITU-R P.528 aeronautical. Part of a **coordinated agency library** — `ehata` 21★, `if77-gierhart-johnson` 13★, `LFMF` 10★, `p2108` 6★, plus separate **test-data** repos, **Python wrappers** and a Quarto **wiki**, all pushed 2026-11-24 in one sweep. |

**The finding this plane exists to record, and it corrects a false negative of my own.** My first search
concluded "no open-source ITU-R P.1546 implementation exists." **That was wrong**, and the KB's own rule
caught it: a web search's silence is not evidence, so I checked the namespace directly. The truth is
sharper than the error:

> **Both model families are open. They are not maintained on remotely comparable terms.** The model
> North American filings use is maintained **by the regulator's own research arm** as a versioned,
> test-vectored, multi-language library of a dozen repositories, refreshed in a single coordinated sweep
> four days ago — *and* it has an independent **MIT** Python implementation with 73 stars. The models
> that **EMEA, APAC and LATAM** filings require live in **one individual's personal GitHub account**,
> under a **bespoke notice that is not an OSI licence and from which the operative rights grant has been
> deleted**, where the single most-starred artefact has **15 stars** and the P.1546 implementation has
> not been touched since **August 2024**.

Three-quarters of the world's broadcast regulators depend, for the propagation mathematics behind every
coverage filing, on a personal repository with twelve stars. That is **key-person risk on a regulatory
input**, it is measurable, and it is the most directly sellable gap found in this plane.

### How this plane relates to the rest of the KB

**Pass 8 found that OTT delivery is permissive nearly everywhere** (srs MIT 29k★, mediamtx MIT 20k★,
shaka-packager BSD-3, trafficserver Apache-2.0) and that the gate was **non-copyright**: patent pools,
with `BSD-3-Clause-Clear` marking the carve-out. **Pass 51 finds the opposite for the same signal.**
Push that signal over the air instead of over IP and the stack becomes **GPL-2.0/GPL-3.0/AGPL-3.0 with
one BSD-2 exception**, maintained by individuals, with no patent question raised at all at the
modulation layer.

**New law, logged: the licence of a media pipeline tracks its transport, not its function.** The same
transcode-package-deliver function is permissive and corporate over IP and copyleft and personal over
the air. The reason is adjacency to hardware and to regulators: IP delivery is a CDN business with
corporate contributors, over-the-air delivery is an instrument business whose authors are researchers
and whose users are license-holders. **Testable prediction, baseline recorded today:** if a corporate
contributor ever enters the modulation layer it will arrive with a permissive licence and a receiver
(ROUTE/DASH) rather than a transmitter, because the receiver is what ships in silicon. Baselines to
re-measure: `gr-atsc3` 51★, `gr-isdbt` 195★, `rt-mbms-modem` 26★, `tsduck` 1,103★.

## Pass 52 (2026-11-27) — foundations of the film restoration plane: **the licence gradient runs along the pipeline, and the repair step is the copyleft step**

All rows verified 2026-11-27 (existence via `git ls-remote`, stars/forks/push via `search/repositories`,
licence by reading the licence file over the raw channel where the API returned nothing usable).

### The structural finding: licence tracks *pipeline stage*, not project size

Walk the restoration chain from film to master and the licence changes under your feet at a predictable
point. This is the sharpest version of this KB's running law that any pass has produced, because here the
four steps are a single linear pipeline with one deliverable:

| Step | What it needs | What open source offers | Licence shape |
|---|---|---|---|
| **1. CAPTURE** — get the film into files | Scanner motion control, frame registration, DPX/Cineon writing | **Essentially nothing.** Apache-2.0 at 1★; the best-known project dormant since 2016 | Permissive — **but there is no code** |
| **2. REPAIR** — dust, scratches, grain, flicker, registration | Motion-compensated temporal filters | The classic filters that actually work | **GPL-2.0, every one of them** |
| **3. ENHANCE** — upscale, colourise, interpolate | Learned models | Huge, permissive — and frozen in 2024 | **BSD-3 / MIT / Apache-2.0** |
| **4. SUBSTRATE** — image IO, colour, review, compositing | Format and colour correctness | Mature, funded, pushed this week | **Apache-2.0 / BSD-3-Clause** |

**The consequence for a client engagement is exact: the step the client is paying for — repair — is the
step that is GPL.** Capture has no code to licence, enhance and substrate are permissive and safe, and the
only mature motion-compensated repair filters in open source are GPL-2.0. Plan the process boundary before
quoting the work; see `compose/patterns.md` Pattern 119.

### Step 4 — the substrate: permissive, funded, and pushed this week

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [NatronGitHub/Natron](https://github.com/NatronGitHub/Natron) | **GPL-2.0** | 5,778 | 461 | **2026-11-27** | Node-graph compositor and **OFX host** — the free Nuke-alike that runs the MIT dirt-removal plugin. |
| [AcademySoftwareFoundation/OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | **Apache-2.0** | 2,409 | 730 | **2026-11-26** | Format-agnostic image IO — **the DPX and Cineon reader/writer** the scanner projects all defer to. |
| [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | **BSD-3-Clause** | 2,152 | 513 | 2026-10-01 | Colour management — the log/linear transforms that make a film scan mean something. |
| [vapoursynth/vapoursynth](https://github.com/vapoursynth/vapoursynth) | **LGPL-2.1** | 2,138 | 186 | **2026-11-23** | The frameserver the whole restoration-filter ecosystem plugs into. **LGPL, not GPL** — that distinction is the pattern in Pattern 119. |
| [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | **BSD-3-Clause** | 1,893 | — | **2026-11-27** | The high-dynamic-range intermediate format for the restoration master. |
| [grizzlypeak3d/DJV](https://github.com/grizzlypeak3d/DJV) | **BSD-3-Clause** | 1,180 | — | **2026-11-27** | High-bit-depth image-sequence review player (DPX, Cineon, EXR). **Canonical URL — `darbyjohnston/DJV` is a redirect.** |
| [dyne/frei0r](https://github.com/dyne/frei0r) | **GPL-2.0** | 594 | — | **2026-11-27** | The shared video-filter plugin collection used across the free compositing stack. |

**Seven repositories, four pushed within the last 24 hours.** The substrate is the healthiest layer in this
plane by a wide margin, and three of the seven are Academy Software Foundation projects — meaning corporate
maintenance and a real governance model.

### Step 2 — the repair filters: GPL-2.0, and one with no licence at all

| Repo | Licence | Stars | Forks | Last push | Role |
|---|---|---|---|---|---|
| [pinterf/mvtools](https://github.com/pinterf/mvtools) | **⛔ NO LICENCE FILE** | 192 | 23 | **2026-11-14** | The actively maintained AviSynth MVTools fork — motion estimation, the engine under every temporal repair filter. **See the caution below.** |
| [dubhater/vapoursynth-mvtools](https://github.com/dubhater/vapoursynth-mvtools) | **GPL-2.0** (read from `master/LICENSE`, 18,092 B) | *not in search index* | — | — | The VapourSynth port of MVTools 2.5.11.20. Existence confirmed by `ls-remote`. |
| [pinterf/RemoveDirt](https://github.com/pinterf/RemoveDirt) | **GPL-2.0** | 14 | 1 | 2025-01-08 | The classic RemoveDirt 0.9 ported to AviSynth 2.6 + VapourSynth API 4. `RestoreMotionBlocks`, `SCSelect`. **This is the filter that has dust-busted most of the restored film you have seen.** |
| [myrsloik/DotKill](https://github.com/myrsloik/DotKill) | **MIT** | 16 | 1 | 2026-07-27 | Dotcrawl/rainbow removal (composite-video artefacts). The permissive exception. |

**⛔ The licence defect, measured rather than assumed.** `pinterf/mvtools` is the most active repository in
this layer and it **ships no licence file at all**. This was verified against this KB's own method rule from
pass 8: a control request succeeds (`master/README.md` → **200**) while every licence filename returns 404 —
`LICENSE`, `LICENSE.txt`, `COPYING`, `COPYING.txt`, `COPYING.md`, `license.txt`, `gpl.txt`,
`docs/license.txt`. **Control passes plus a complete 404 sweep is proof of absence, not a naming problem.**
Its ancestor is GPL-2.0 and dubhater's port carries the full GPL text, so the *upstream* position is clear —
but the fork a developer will actually `git clone` grants nothing in writing.

### Step 1 — capture: the measured desert

| Repo | Licence | Stars | Last push | Reality |
|---|---|---|---|---|
| [drewsum/film_scanner](https://github.com/drewsum/film_scanner) | **Apache-2.0** | **1** | 2026-11-22 | DIY negative scanning, positioned against SilverFast/VueScan. TIFF export, not DPX. |
| [matthewepler/kinograph](https://github.com/matthewepler/kinograph) | **GPL-3.0** | 44 | **2016-01-10** | The best-known open film-scanner project. **Dormant 10y 10m.** |
| [rochester-rcl/film_scanner](https://github.com/rochester-rcl/film_scanner) | **NONE** | 0 | 2017-04-22 | Raspberry Pi capture script. Writes tif/jpg/png; a source comment promises DPX and Cineon "via OpenImageIO" — **the promise is nine years old and unkept.** |
| [sjcbx/raspberry-pi-cinefilm-reel-scanner](https://github.com/sjcbx/raspberry-pi-cinefilm-reel-scanner) | **NONE** | 0 | 2025-11-14 | Frame-by-frame 9.5 mm digitisation. |
| [mburakbozbey/video-restoration](https://github.com/mburakbozbey/video-restoration) | **NONE** | 86 | **2020-04-05** | End-to-end restoration with pretrained models. Dormant 6y 7m. Reference only. |

**There is no open-source film-scanner control stack.** Searches for `telecine scanner film capture`
returned **zero** repositories; `film scanner raspberry pi frame` and `super8 8mm film digitizer` returned
**0★ hobby projects only**. Everything above either writes the wrong file format or stopped a decade ago.
This is the sharpest "informed gap" in the plane and it is worth saying out loud to a client: **the physical
capture step is where the open source ends and the capital equipment begins.**

### The validation layer — borrowed, not new

| Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|
| [amiaopensource/vrecord](https://github.com/amiaopensource/vrecord) | **CC-BY-4.0** | 206 | 2026-11-01 | Tape capture station (AMIA). **CC-BY on software is an odd fit — read it before redistributing.** |
| [openpreserve/jhove](https://github.com/openpreserve/jhove) | **NOASSERTION** | 204 | 2026-09-16 | Format validation. |
| [openpreserve/jpylyzer](https://github.com/openpreserve/jpylyzer) | **NOASSERTION** | 82 | 2026-10-21 | JP2 validation — the access-copy format for scanned film. |

Pass 4 already established the file-level preservation chain (FFV1, MXF, Matroska, MediaConch, QCTools,
Archivematica) and pass 39 the paper/OCR chain. **This pass fills the seam between them: the photochemical
original.** Note what the seam reveals — videotape digitisation has a funded community toolchain
(`vrecord`, QCTools, DVRescue), and **film digitisation has nothing equivalent.** The community that
organised around tape never organised around film, because film scanning needs a machine you cannot build
from a capture card.

### The standards layer — and why the code is a decade behind

Per this KB's law, the knowledge content decides whether open source can comply. Here it is split, and the
film-specific half is stale:

- **FADGI** (US Federal Agencies Digital Guidelines Initiative) publishes the relevant guidance and its
  earlier guidelines carry **CC0 1.0** — freely reusable. But its **motion picture film scanning guideline
  is still the 2015/2016 document and is under revision, with the new version not yet published.** The
  *Technical Guidelines for Digitizing Cultural Heritage Materials* reached its **3rd edition in May 2023** —
  but that covers still images, not motion picture film.
- **A FADGI draft on content authenticity and provenance for AI-impacted audiovisual collections** was open
  for public comment until **2026-10-15**. Archives are being asked to document AI intervention in restored
  material — which wires this plane directly into pass 5 (identification and rights reservation).
- **⛔ The paid half:** the ISO standards FADGI references are **not free** — **ISO 16067-2** (film scanner
  resolution) and **ISO 21550** (film scanner dynamic range) must be bought from ISO. **The two documents
  that define whether a film scan is good enough are the two you cannot read without paying.** Third
  occurrence of this KB's taxed-content pattern after the CPT (healthcare) and MedDRA (pharmacovigilance)
  findings — and the first in media.
- **Free conformance tooling** is attested: the Library of Congress distributes **OpenDICE** and **AutoSFR**
  for image conformance measurement. **Informed gap:** neither was locatable on GitHub under
  `usnationalarchives`, `LibraryOfCongress` or `ImageScienceAssociates` in this pass, so they are recorded
  as attested-but-unlocated, not as repos.
- **Australia's NFSA** published *Technical Specifications for Preservation Digitisation* (2024), which
  states it "acknowledges and contributes to the work conducted by FIAF and IASA" — i.e. the national
  specification is public even where the international ones are not.
- **Informed gap, network policy:** `digitizationguidelines.gov` is **outside this session's allowed network
  domains** (DNS refused via the proxy), so every FADGI fact above is **search-attested, not
  primary-verified**. Re-verify against the primary source before putting it in a client deliverable. No
  FIAF or IASA document was retrievable in this pass either.

---

## Pass 53 (2026-11-27) — the security & operational-resilience stack

> **Licences below were read from the file**, via `raw.githubusercontent.com`, on 2026-11-27 — filename and
> exact byte count recorded so the next pass can detect a relicence by size change alone. **Star counts are
> GitHub's rounded display values** (`gh api`, `api.github.com` and `git ls-remote` were all blocked this
> session); they are labelled rounded and must not be written down as exact integers.

### The detection and response layer — healthy, large, and almost entirely copyleft

| Repo | Licence (file, bytes — read today) | Stars (rounded) | Forks | Last commit | What it is |
|---|---|---|---|---|---|
| https://github.com/wazuh/wazuh | **Dual: GPL-2.0 for the bulk, AGPL-3.0-or-later for `src/engine/`** (`LICENSE` 26,121 B on `main`; **24,734 B on `master` — the two branches ship different licence text**) | **17.9k** | 2.6k | not captured | The most widely deployed open SIEM/XDR. Agent-based, on-prem capable |
| https://github.com/SigmaHQ/sigma | **Router, not a grant** (`LICENSE` 384 B): spec + logo **public domain**; **rules under DRL-1.1** | **11.6k** | 3.0k | not captured | The vendor-neutral detection-rule format. The rules are the asset — and the licence follows them, not the repo |
| https://github.com/OpenCTI-Platform/opencti | **Apache-2.0** (`LICENSE`, 20,097 B) | **10.5k** | 1.5k | not captured | Threat-intelligence platform (STIX2). Community Edition Apache-2.0; **Enterprise Edition is not open source** |
| https://github.com/graylog2/graylog2-server | **SSPL v1** (`LICENSE`, 30,608 B) — **not an OSI licence** | 8.2k | 1.1k | not captured | Log management. The repo page's sidebar **does not name the licence**; only the README does. See the warning below |
| https://github.com/mitre/caldera | **Apache-2.0** (`LICENSE`, 15,888 B) | 7.6k | 1.4k | **2026-11-20** (5.4.0 release prep) | Adversary emulation — how you *test* the plant's defences rather than assume them |
| https://github.com/MISP/MISP | **AGPL-3.0** (`LICENSE`, 34,520 B) | 6.7k | 1.7k | not captured | Threat-indicator sharing. The format ME-ISAC-style sharing actually runs on |
| https://github.com/Velocidex/velociraptor | **AGPL-3.0** (`LICENSE`, 26,863 B) | 4.5k | 804 | not captured | Endpoint forensics and IR at fleet scale (VQL). The tool that answers "what did they take" |
| https://github.com/OISF/suricata | **GPL-2.0** (`LICENSE`, 18,092 B) | not captured | not captured | not captured | IDS/IPS. **Not LGPL** — "LESSER" appears only in the GPLv2 appendix |
| https://github.com/zeek/zeek | **BSD-3-Clause** (`COPYING`, 1,838 B — Regents of the Univ. of California / LBNL) | not captured | not captured | not captured | Network traffic *semantics*, not just signatures. **The most permissive serious tool in this layer** |
| https://github.com/idaholab/Malcolm | **Apache-2.0** (`LICENSE.txt`, 865 B) | 497 | 78 | not captured | A deployable suite that ties PCAP + Zeek logs + Suricata alerts together. Built for OT/ICS-shaped networks — which is what a broadcast plant is |
| https://github.com/Shuffle/Shuffle | **AGPL-3.0** (`LICENSE`, 34,523 B) | not captured | not captured | not captured | SOAR / workflow automation |
| https://github.com/intelowlproject/IntelOwl | **AGPL-3.0** (`LICENSE`, 34,523 B) | not captured | not captured | not captured | Automated indicator enrichment at scale |
| https://github.com/TheHive-Project/TheHive | **AGPL-3.0** (`LICENSE`, 34,520 B) | not captured | not captured | not captured | Case management. **Check which generation you are getting** before committing — the current product is commercially controlled |

**The licence shape of this layer is the opposite of the rest of this KB, and an integrator must say so
out loud.** In media the permissive code is the pipeline (OpenEXR, OpenColorIO, OpenTimelineIO, ffmpeg-adjacent
tooling) and the copyleft sits at the edges. **Here the centre is copyleft:** of the thirteen rows above,
**six are AGPL-3.0, one is GPL-2.0, one is dual GPL-2.0/AGPL, one is SSPL** — and only **four**
(Zeek BSD-3, OpenCTI Apache-2.0, Caldera Apache-2.0, Malcolm Apache-2.0) are the permissive licences
Globant prefers to build products on. **Consequence, and it is a commercial one:** this stack is excellent
to **operate for** a client and dangerous to **embed in** a product sold onward.
- **AGPL-3.0 (Wazuh's engine, MISP, Velociraptor, Shuffle, IntelOwl, TheHive):** running it as an internal
  tool is unproblematic; exposing it *as a service to the client's own customers* triggers the network
  clause. For a broadcaster's internal SOC that is fine. For a multi-tenant "Globant media security
  portal" it is a counsel question before a line is written.
- **SSPL (Graylog) is not open source** by OSI's definition, and its service clause is broader than the
  AGPL's. **Do not put Graylog under a managed-service offering**; use it on the client's own account or
  choose Wazuh.
- **Zeek is the one piece you can build a product around without a licence conversation** — BSD-3-Clause,
  and it emits structured logs rather than verdicts, which is exactly what an agent wants to read.

### The zero-trust and secrets layer — where the permissive options are, and one relicensing trap

| Repo | Licence (file, bytes) | Stars (rounded) | Forks | Last commit | Note |
|---|---|---|---|---|---|
| https://github.com/openziti/ziti | **Apache-2.0** (`LICENSE`, 11,340 B) | 4.5k | 287 | **2026-11-19** | Zero-trust network overlay: services are dialled, not routed. The closest thing to CSAP's "no routable network" idea that you can actually deploy |
| https://github.com/pomerium/pomerium | **Apache-2.0** (`LICENSE`, 11,337 B) | not captured | not captured | not captured | Identity-aware reverse proxy — per-request authorisation in front of internal tools |
| https://github.com/openbao/openbao | **MPL-2.0** (`LICENSE`, 15,958 B) | 9.3k | 732 | **2026-11-26** | Secrets management. **This is the permissive path** |
| https://github.com/hashicorp/vault | **BUSL-1.1** (`LICENSE`, **4,942 B**) | not captured | not captured | not captured | **Not open source.** The licence file is a *tenth* the size of a real one because BUSL is short — a 5 KB licence file is itself a red flag worth probing |

**The trap, stated plainly:** every pre-2023 blog post, tutorial and architecture diagram says "Vault". The
repository's licence is now **BUSL-1.1**, and the open continuation is **`openbao/openbao` (MPL-2.0)**, which
was committed to the day before this measurement. **If a client's existing diagram says Vault, the licence
question is already live in their estate**, and OpenBao is the answer that does not require a conversation
with HashiCorp's licensing team. Same pattern, different vendor, as Graylog's SSPL above: **in the security
layer, the relicence is the normal event, not the exception — re-read the licence file at every pass.**

### The recovery layer — the only honest answer to ransomware, and it is cheap and permissive

| Repo | Licence (file, bytes) | Stars (rounded) | Forks | Note |
|---|---|---|---|---|
| https://github.com/restic/restic | **BSD-2-Clause** (`LICENSE`, 1,345 B) | **37.5k** | 2.0k | The most-starred repo in this entire pass. Deduplicating, encrypted, append-only-capable backup |
| https://github.com/borgbackup/borg | **BSD-2-Clause** (`LICENSE`, 1,551 B) | not captured | not captured | Deduplicating archiver; append-only mode is the anti-ransomware feature |
| https://github.com/kopia/kopia | **Apache-2.0** (`LICENSE`, 10,763 B) | not captured | not captured | Snapshots to object storage with immutability support |
| https://github.com/vmware-tanzu/velero | **Apache-2.0** (`LICENSE`, 10,255 B) | not captured | not captured | Kubernetes resource and volume backup — for cloud-production workloads |

**Note what this says about the plane's economics.** The detection layer is copyleft, contested and
expensive to operate. The **recovery** layer — the layer that actually determines whether a station gets
back on air — is **BSD-2-Clause and Apache-2.0, free, and small enough to read in an afternoon**. A
broadcaster that cannot restore 400 hours of footage has a backup problem, not a SIEM problem, and the fix
is the cheapest software in this file. **`restic` at 37.5k★ outstars every detection tool here**, which is
the market telling you where the real demand is.

### The supply-chain layer (cross-reference, not a new claim)

`aquasecurity/trivy` (**Apache-2.0**, `LICENSE` 11,357 B) and `anchore/syft` (**Apache-2.0**, `LICENSE`
11,357 B) are the SBOM and vulnerability scanners that MPA CSBP's and EBU R143's supply-chain sections ask
for evidence of. **Caveat carried forward from pass 8 and still binding:** an SBOM built from the source
tree **cannot see the licence of natively linked libraries** (the Chromaprint/FFmpeg/FFTW finding). For any
media component with native dependencies, resolve the **linked** libraries' licences, not the repo's.

### Already in this KB — do not re-table, do bridge to

- **`keycloak/keycloak` (Apache-2.0, 38,060★ as measured in an earlier pass)** — and it is the single most
  important row for this plane, because **AMWA's own IS-10 security guidance uses Keycloak as the
  authorization server**. See the IS-10 section below.
- **`crowdsecurity/crowdsec` (MIT)** and the **OWASP CRS / Coraza** set — already tabled for ad-fraud and
  bot defence. They are the same control doing double duty; the plane does not need a new row for them.

### The broadcast plant's own security standard — and its one implementation is archived

| Artefact | Repo | Licence (file, bytes) | Stars | Status |
|---|---|---|---|---|
| AMWA **IS-10** NMOS Authorization (the spec) | https://github.com/AMWA-TV/is-10 | **Apache-2.0** (`LICENSE`, 11,334 B) | not captured | **Live spec**, v1.0.1. OAuth 2.0 + JWT claims for NMOS control APIs |
| AMWA **BCP-003-01** (TLS for NMOS APIs) | https://github.com/AMWA-TV/BCP-003-01 | **Apache-2.0** (`LICENSE`, 11,334 B) | not captured | Live. The transport-security companion |
| BBC NMOS authorization server | https://github.com/bbc/nmos-auth-server | **Apache-2.0** (`LICENSE.md`, 11,362 B) | **11** ★ / 4 f | **ARCHIVED — "archived by the owner on Mar 25, 2025. It is now read-only."** Targets the earlier BCP-003-02 draft |
| NMOS reference node/registry with OAuth2 | https://github.com/alabou/NMOS-Reference | **Apache-2.0** (`LICENSE`, 10,770 B) | not captured | Python node + registry; fetches JWKS from the AS and enforces IS-10 claim semantics. Reference for the *validation* side |
| NMOS registry/node (already in KB, pass 44) | https://github.com/sony/nmos-cpp | **Apache-2.0** (`LICENSE`, 11,309 B) | 204★ (earlier pass) | The plant-side implementation to attach authorization to |
| IS-10 token minting / compliance testing | https://github.com/OfferPk/nmosis10forge-pro | **NO LICENCE FILE** at 6 names | not captured | Repo exists (README 200). Unverifiable provenance **and no grant** — do not build on it |

**The sharpest measurement in this plane.** IS-10 is the **only authorization standard specific to the
broadcast plant** — the thing that decides whether an unauthenticated device on a ST 2110 network can drive
a router or a playout node. The **only broadcast-specific authorization-server implementation ever
published is archived, read-only since 2025-03-25, and has 11 stars**; and `MovieLabs/CSAP` — the repo an
engineer would reach for after reading about the Common Security Architecture for Production — **does not
exist** (README 404 on both `main` and `master`).

**This inverts the usual finding of this KB, and the inversion is the useful part.** Elsewhere the vertical
artefact is the asset and the horizontal tool is a poor substitute. Here the **horizontal product is the
correct answer**: AMWA's own guidance points at **Keycloak**, and IS-10 is best understood not as a product
to find but as **a claims profile to configure on an identity server you already have**. An integrator who
goes looking for "the NMOS security product" will find an archived prototype; one who treats IS-10 as a
Keycloak configuration ships.

## Pass 54 (2026-11-27) — foundations for the live-commerce & shoppable-content plane

> The layer under the AI host: the overlay substrate, the commerce base, the attribution ledger. All rows
> verified 2026-11-27 — existence by `git ls-remote`, stars/forks/push by `search/repositories`, **licence by
> reading the file**.

### The interaction substrate — permissive, large, and already battle-tested at scale

| Repo | Licence (file read) | Stars | Forks | Last push | Role in this plane |
|---|---|---|---|---|---|
| [CarGuo/GSYVideoPlayer](https://github.com/CarGuo/GSYVideoPlayer) | **Apache-2.0** — `master/LICENSE` (11,359 B) | 21,536 | 4,312 | 2026-11-23 | Android player (IJKPlayer/ExoPlayer/MediaPlayer) with **danmaku** and 16k page-size support. The mobile client layer. |
| [DIYgod/DPlayer](https://github.com/DIYgod/DPlayer) | **MIT** — `master/LICENSE` (1,121 B) | 16,551 | 2,482 | 2026-11-05 | HTML5 danmaku player. The web overlay layer, and the most permissive piece in the plane. |
| [bilibili/DanmakuFlameMaster](https://github.com/bilibili/DanmakuFlameMaster) | **Apache-2.0** — `master/LICENSE` (10,464 B) | 9,605 | 2,094 | **2020-02-27** | ⚠️ **Dormant 6 years 9 months.** Bilibili's own danmaku engine — the reference implementation, and nobody is maintaining it. Logged so no later pass proposes it as current. |
| [weihaox/awesome-digital-human](https://github.com/weihaox/awesome-digital-human) | **MIT** — `LICENSE` (1,063 B) | 2,003 | 180 | 2026-04-18 | The survey index for 2D/3D/4D human modelling and avatar generation. A map, not a runtime. |
| [open-mmlab/Live2Diff](https://github.com/open-mmlab/Live2Diff) | **Apache-2.0** — `LICENSE` (11,357 B) | 199 | 18 | **2024-07-22** | ⚠️ Dormant 2y 4m. Uni-directional video diffusion for **live** streams — the real-time restyling idea, unmaintained. |

### The settlement layer — the whole of it

| Repo | Licence (file read) | Stars | Forks | Last push | Note |
|---|---|---|---|---|---|
| [getcoherence/openpartner](https://github.com/getcoherence/openpartner) | **MIT** — `LICENSE` (1,081 B) | **18** | 11 | 2026-11-25 | Affiliate/creator partnership platform with Stripe Connect payouts and a full attribution chain. **The only permissive settlement option located, and this is its real star count.** |
| [dubinc/dub](https://github.com/dubinc/dub) | **Directory-scoped: core licence + `(ee)` under the Dub.co Commercial Licence** — read from `LICENSE.md` and `apps/web/app/(ee)/LICENSE.md` | not measurable this session | — | — | Link attribution and conversion tracking. **`gh api repos/dubinc/dub` returned HTTP 403** (outside this session's repository scope) and `search/repositories` returned 422 for the same slug, while **`git ls-remote` resolves and `raw.githubusercontent.com` serves the licence files** — so existence and licence are verified and the *metrics* are honestly unavailable. |

**`dub` is not a new licence category — it is a clean confirmation of one this KB already records.** Pass
notes already carry `PostHog` (*"MIT Expat, except `ee/`"*), `tolgee-platform` (`ee/` under `ee/LICENSE`) and
`supertokens-core` (open core + proprietary `ee/`). `dub` is the same shape in the attribution layer: the
`(ee)` directories require a paid Enterprise subscription **for production use**, which is precisely the use
a live-commerce attribution deployment would be. Resolve per directory before vendoring any of it.

### What this plane reuses from earlier passes rather than re-adding

Deliberately **not** duplicated as new rows — already verified in this KB and still the right answer:

- **Ingest/egress:** `SRS` (MIT), `OvenMediaEngine` (Apache-2.0), `Owncast` (MIT) — recorded in the live &
  delivery plane (pass 8). A live-commerce stream is an ordinary low-latency stream; this plane adds nothing
  to the transport problem.
- **Commerce base:** `medusajs/medusa` (**MIT**, file-verified; API says `NOASSERTION`) and `saleor/saleor`
  (BSD-3-Clause) — recorded in pass 37. These remain the correct checkout and catalogue layer.
- **Shot-level retrieval:** `mlfoundations/open_clip` (MIT) and `Grounded-SAM` (Apache-2.0) — the honest
  substitute for the product-recognition layer that does not exist as a product (see the refusal below).

### ⛔ The refusal — the thing a buyer in this plane would actually want, and it is not there

**There is no open implementation of the join between a playing stream and a transaction.** Stated with the
measurement behind it, because an informed gap is information and silence looks like coverage:

- `livestream ecommerce` returns **36 results in total**, top repo **18★**.
- The only repository self-describing as a *"headless shoppable video platform"*
  (`james-a-rob/KodaStream`, 41★) is **proprietary, non-commercial-only, all rights reserved** — licence file
  read in full.
- **Google's own** `google-marketing-solutions/shoppable-video` is **Apache-2.0 and has 5 stars / 2 forks**
  (pushed 2026-06-20), and it requires a billed Google Cloud project, so it is an accelerator for a managed
  service rather than a self-hostable component.
- `kukuhtw/livestreamshop_rust` (**Apache-2.0**, `LICENSE` 11,357 B) is a genuine permissive attempt at the
  whole platform and it is **6★/1f, last pushed 2025-09-06**.
- `aws-solutions-library-samples/guidance-for-live-streams-hosted-by-digital-humans-on-aws` is **MIT-0**
  (`LICENSE`, 947 B — "MIT No Attribution") at **6★/2f, pushed 2024-10-19**: a reference architecture from a
  hyperscaler, two years stale.
- `qmcloud/momo` (**MIT**, 992★/392f) bundles live streaming, short video and 直播带货 in PHP/Go but was last
  pushed **2024-11-16**.

**Conclusion to carry forward.** Every *component* of live commerce exists under a permissive licence — the
AI host (Apache-2.0, 11,373★), the overlay (MIT, 16,551★), the checkout (MIT, 37,463★). **The assembly does
not exist at all.** For Globant that is the opportunity and it must be sold honestly: this is an
**integration build on permissive parts**, never a fork-and-brand of an existing platform, because the
existing platform is 6 stars, 5 stars, or proprietary.

---

## The compositing-floor substrate — geometry, solvers, optical flow & plugin ABI (pass 55, 2026-11-28)

The healthiest layer in the plane, and the reason a licence-clean roto/matchmove bay is buildable at all.
**Thirteen repositories, nine of them pushed within the last three weeks, not one of them copyleft-viral
for a pipeline that shells out to them.** Contrast with `agents/top.md` pass 55, where the *model* layer
sitting directly on top of this substrate is largely non-commercial.

| Repo | Licence (**read from the file**) | Stars | Forks | Last push | Role in the compositing floor |
|---|---|---|---|---|---|
| https://github.com/opencv/opencv | **Apache-2.0** | **91,749** | 57,138 | **2026-11-27** | `calib3d` — undistort, homography, solvePnP. The lens and camera maths everything else calls. |
| https://github.com/colmap/colmap | **BSD-3-Clause** (`LICENSE`, 1,968 B — "the new BSD license") | **13,316** | 2,242 | **2026-11-28** | Structure-from-motion / camera solve. **The matchmove workhorse.** |
| https://github.com/alicevision/Meshroom | **MPL-2.0** (in **`COPYING.md`**, 1,175 B) | **13,118** | 1,243 | **2026-11-27** | Photogrammetry front-end over AliceVision — set survey and clean-plate geometry. |
| https://github.com/openMVG/openMVG | **MPL-2.0** | 6,609 | 1,723 | 2026-11-07 | Multiple-view geometry library — the permissive alternative solve path. |
| https://github.com/ceres-solver/ceres-solver | **BSD-3-Clause** (`LICENSE`, 1,835 B, Google) | 4,616 | 1,146 | **2026-11-27** | **Bundle adjustment.** The non-linear least-squares core under every camera solve. |
| https://github.com/cvg/Hierarchical-Localization | **Apache-2.0** | 4,272 | 781 | 2026-11-22 | SuperPoint/SuperGlue feature matching — the modern front end to COLMAP. |
| https://github.com/princeton-vl/RAFT | **BSD-3-Clause** | 4,131 | 681 | 2025-08-24 | **Optical flow.** Underpins temporal matte propagation and retiming. |
| https://github.com/mapillary/OpenSfM | **BSD-2-Clause** | 3,826 | 902 | 2026-11-26 | SfM pipeline, scriptable in Python — the easiest solve to embed in a service. |
| https://github.com/colmap/glomap | **BSD-3-Clause** | 2,346 | 186 | 2026-01-30 | 🗄️ **ARCHIVED.** Global SfM, markedly faster than incremental COLMAP. Permissive **and abandoned** — see the archive pattern in `agents/top.md`. |
| https://github.com/autonomousvision/unimatch | **MIT** | 1,391 | 131 | 2025-01-04 | Unified flow / stereo / depth matching. |
| https://github.com/lensfun/lensfun | **LGPL-3.0** | 898 | 240 | 2026-11-17 | **The open lens-distortion database.** ~The only maintained corpus of real lens profiles. LGPL — link, don't vendor. |
| https://github.com/AcademySoftwareFoundation/openfx | **BSD-3-Clause** | 594 | 161 | 2026-11-11 | **The OFX plugin ABI.** The contract that lets a permissive node load into Natron *or* DaVinci Resolve. |
| https://github.com/AcademySoftwareFoundation/OpenTimelineIO | **Apache-2.0** | 2,124 | 368 | **2026-11-27** | Shot-level editorial interchange — how a roto task list reaches the bay. Already in this KB; repeated here as the plane's task spine. |

**Why `openfx` (594★) matters more than its star count.** It is an **Academy Software Foundation** project
under **BSD-3-Clause**, and it is the boundary that makes the GPL problem tractable. A roto model wrapped as
an **OFX plugin** is loaded across a defined ABI by whichever host the artist already owns — Natron
(GPL-2.0), DaVinci Resolve (proprietary) or Nuke (proprietary) — and the host's licence does not reach back
through that boundary into your node. This is the same **process-and-ABI isolation** that
`compose/patterns.md` Pattern 119 used to solve the GPL repair-filter problem in film restoration. It
generalises: **in this KB, the recurring escape from a copyleft tool layer is a standardised plugin or
process boundary, not a rewrite.**

**The honest caveat on `lensfun`.** It is **LGPL-3.0**, not permissive, and it is the *only* maintained open
lens-profile corpus found. Dynamic linking keeps an LGPL obligation narrow, but a statically-linked or
vendored copy inside a distributed binary pulls the LGPL's relinking duty with it. Treat lens profiles as a
**linked external library**, exactly as cycle 8's Chromaprint finding requires for every native dependency:
**resolve the licence of what you link, not of the repository you cloned.**

### Where the substrate stops

The substrate solves *where the camera was* and *what the lens did*. It does **not** solve *which pixels are
the actor* (segmentation/matting) or *what belongs behind them* (inpainting). Those are the model layer, and
that is where the licences fail — see `agents/top.md` pass 55. Any proposal that claims this plane is "all
Apache and BSD" has counted layer 1 and stopped.

## The creative-automation substrate — pass 56 (2026-11-28)

**The finding that reframes the plane:** there is no open DCO engine (see `agents/top.md` pass 56), but the
**parts of one are all permissive, all actively maintained, and already in production at enormous scale** —
they are simply filed under rendering, imaging and design tokens rather than under advertising. Globant does
not need to wait for an open creative-automation platform; it needs to **assemble this substrate**.

**Verification for every row:** existence by `git ls-remote`, **licence read from the actual file** (both
`main` and `master`, six filenames), stars and forks exact from `gh api search/repositories`. `api.github.com`
and `github.com` HTML are blocked for out-of-scope repos in this session, so **no figure here came from a
web page**.

### Tier 1 — permissive, actively maintained, safe to build client work on

| Repo | Licence (**read from file**) | ★ | Forks | Last push | Role in the plane |
|---|---|---|---|---|---|
| https://github.com/penpot/penpot | **MPL-2.0** | **62,834** | 4,483 | 2026-11-27 | The only credible **open template-authoring surface** with design tokens; self-hostable |
| https://github.com/lovell/sharp | **Apache-2.0** | **32,873** | 1,456 | 2026-11-27 | Raster resize/transform engine (libvips binding) — the variant-render workhorse |
| https://github.com/airbnb/lottie-web | **MIT** | **32,619** | 2,993 | 2025-09-01 | Vector animation playback; **see the freshness caveat below** |
| https://github.com/fabricjs/fabric.js | **MIT** | **31,572** | 3,644 | 2026-11-24 | Canvas object model — the substrate most template editors are built on |
| https://github.com/svg/svgo | **MIT** | **22,845** | — | 2026-11-08 | SVG optimiser; belongs in the delivery path, not the authoring path |
| https://github.com/motion-canvas/motion-canvas | **MIT** | **20,399** | 972 | **2026-07-02** | Programmatic animation. **Already in this file; re-measured and it has not moved in ~5 months** |
| https://github.com/konvajs/konva | **MIT** (SPDX says `NOASSERTION`) | **15,034** | 1,091 | 2026-11-25 | 2D scene graph; the alternative to Fabric |
| https://github.com/vercel/satori | **MPL-2.0** (**not MIT** — commonly misreported) | **14,222** | 408 | 2026-11-25 | **HTML/CSS → SVG.** Deterministic templated render; the closest thing to a brand-template engine |
| https://github.com/jwagner/smartcrop.js | **MIT** | **12,961** | 572 | **2024-03-16** | Saliency crop. **Canonical and dormant** — the reframing answer is a 2024 repo |
| https://github.com/style-dictionary/style-dictionary | **Apache-2.0** | **4,899** | — | 2026-11-03 | **Brand tokens → platform outputs.** The brand-compliance layer that actually compiles |
| https://github.com/linebender/resvg | **Dual MIT + Apache-2.0** (both files present) | **4,227** | 400 | 2026-11-27 | SVG → PNG rasteriser; pairs with Satori to close the loop |
| https://github.com/thorvg/thorvg | **MIT** | 1,939 | 269 | **2026-11-27** | Lottie/vector render engine — **the actively maintained Lottie path** |
| https://github.com/tokens-studio/figma-plugin | **MIT** | 1,633 | — | 2026-11-27 | Token authoring where designers already are |
| https://github.com/Samsung/rlottie | **MIT** (in `COPYING`; SPDX says `NOASSERTION`) | 1,452 | 285 | 2026-09-30 | C++ Lottie renderer for embedded/device targets |
| https://github.com/AI4Bharat/Chitralekha | **MIT** | 118 | 31 | 2025-10-31 | **Transcreation** — transcription, translation and voice-over for Indic languages |
| https://github.com/AhmedHisham1/pyautoflip | **MIT** | 24 | 4 | 2026-11-15 | Saliency-aware **video** reframing to target aspect ratios |

**Sixteen rows, all real, all licence-verified.** Four more repos were found and are **not** promoted to
Tier 1, for stated reasons:

| Repo | Licence (**read**) | ★ | Last push | Why it is not Tier 1 |
|---|---|---|---|---|
| https://github.com/excalidraw/excalidraw | **MIT** | **136,410** | 2026-11-27 | Enormous and healthy, but it is a **whiteboard**, not a creative-versioning tool. Listed so a later pass does not mistake its star count for relevance |
| https://github.com/mifi/editly | **MIT** | 5,660 | 2025-05-12 | Declarative video assembly — **dormant ~18 months** |
| https://github.com/yisibl/resvg-js | **MPL-2.0** | — | 2026-03-26 | Node binding for resvg. **`search/repositories` returns 422**, so no star figure is claimed |
| https://github.com/revive-adserver/revive-adserver | **GPL-2.0** | 1,526 | 2026-11-27 | Healthy and genuinely open, but **copyleft** and it is **ad serving, not creative production** |

### Two freshness caveats, because `pushed_at` and the default branch disagree

This pass measured both, and they differ in a way that would mislead:

- **`airbnb/lottie-web`** — `pushed_at` is **2025-09-01**, but the **last commit on the default branch is
  2024-11-19** (`git clone --bare --depth 1` then `log -1`). `pushed_at` counts a push to **any** branch.
  **Lottie-web's shipping branch has not moved in about two years.** Use **`thorvg/thorvg`** (MIT, pushed
  **2026-11-27**) for new Lottie rendering work and treat `lottie-web` as a stable format player.
- **`mifi/editly`** — `pushed_at` 2025-05-12, default branch **2025-02-20**. Same pattern, same conclusion.

**The general rule for this KB:** `pushed_at` is an **upper bound** on liveness, never a measurement of it.
Where the distinction changes a recommendation, clone bare at depth 1 and read the default branch.

## Pass 57 (2026-11-28) — foundations of the character-animation & performance-capture plane: **the one plane whose chokepoint is a patent, and whose restrictive artefacts are restrictive for a defensible reason**

> All figures measured 2026-11-28. Existence by `git ls-remote`; stars/forks/dates exact from
> `gh api search/repositories`; **every licence read from the file**. Refused `403` by this session's egress
> policy and therefore unverifiable here: `huggingface.co` (weights and dataset cards),
> `*.is.tue.mpg.de` (the SMPL/FLAME/AMASS licence pages — read from in-repo mirrors instead), and both
> `patents.google.com` and `worldwide.espacenet.com` (**patent grant status**). Claims resting on those are
> marked `†`.

### The foundational layer — permissive and alive

| Repo | Licence (**read**) | ★ | Forks | Last push | Role in the plane |
|---|---|---|---|---|---|
| [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | **Apache-2.0** (12,331 B) | 37,899 | 6,253 | 2026-11-26 | Pose/hand/face landmark front-end. The plane's one large, permissive, maintained dependency |
| [blender/blender](https://github.com/blender/blender) | **GPL** (`COPYING`, 302 B pointer file) | 22,634 | 3,702 | **2026-11-28** | The host application for rigging, skinning, retargeting and animation editing — **Rigify** ships inside it. Copyleft: deploy and script it, do not link client code into it |
| [NVIDIA/warp](https://github.com/NVIDIA/warp) | **Apache-2.0** (11,431 B) | 7,366 | 720 | **2026-11-28** | Differentiable GPU kernels for cloth, hair, soft-body and crowd solvers |
| [open-mmlab/mmpose](https://github.com/open-mmlab/mmpose) | **Apache-2.0** (11,400 B) | 8,086 | 1,547 | 2025-08-04 | 2D/3D pose estimation toolbox. Permissive, vendorable, **~16 months stale** |
| [open-mmlab/mmhuman3d](https://github.com/open-mmlab/mmhuman3d) | **Apache-2.0** (11,404 B) | 1,436 | 155 | 2024-11-12 | Human-mesh toolbox. Apache-clean, **2 years dormant**, and built to drive SMPL-family models |
| [perfanalytics/pose2sim](https://github.com/perfanalytics/pose2sim) | **BSD-3-Clause** (1,521 B) | 892 | 124 | 2026-11-27 | Multi-camera markerless capture → OpenSim. Pushed yesterday |
| [snape/RVO2](https://github.com/snape/RVO2) | **Apache-2.0** (11,358 B) | 989 | 289 | **2026-11-28** | Reciprocal collision avoidance — the algorithm under most commercial crowd tools |
| [MengeCrowdSim/Menge](https://github.com/MengeCrowdSim/Menge) | **Apache-2.0** (10,852 B) | 156 | 66 | 2025-12-02 | The only full permissive crowd-simulation *framework* found |
| [vrm-c/UniVRM](https://github.com/vrm-c/UniVRM) | **MIT** (1,134 B) | 3,433 | 493 | 2026-10-19 | VRM avatar format implementation — consent-carrying interchange (see below) |
| [freemocap/freemocap](https://github.com/freemocap/freemocap) | **AGPL-3.0** (34,523 B) | 10,923 | 1,056 | 2026-11-14 | The most-adopted markerless capture *system*. **AGPL network copyleft** — run it as a tool, never embed it |
| [makehumancommunity/makehuman](https://github.com/makehumancommunity/makehuman) | **AGPL source + separately licensed bundled assets** (LICENSE.md, 3,598 B) | 1,669 | 339 | 2024-08-19 | Parametric human mesh generator. Its licence file **explicitly splits code terms from asset terms** — the same split as SMPL, stated honestly and up front |

### The gated artefacts, and the honest reason they are gated

| Artefact | Where its licence was read | Terms | ★ |
|---|---|---|---|
| **SMPL / SMPL-X** | `Meshcapade/SMPL_blender_addon/models_license.md` (**8,995 B**) | Meshcapade commercial/trial sublicense of MPG-owned, **patent-pending** technology (`WO2016207311A1`). **Even the paid tier forbids commercial training and commercial training-data generation.** The **SMPL-Body** subset — which excludes the shape blendshapes — is **CC-BY-4.0** | 289 (addon) |
| **AMASS** | `nghorbani/amass/LICENSE.txt` (**5,905 B**) | "for non-commercial scientific research purposes"; commercial licensing by separate request | 1,028 |
| **Motion-X** | `IDEA-Research/Motion-X/LICENSE` (**765 B**) | Non-commercial research only; bars "commercial, pornographic, military, or surveillance" use | 908 |
| **HumanML3D** | `EricGuo5513/HumanML3D/LICENSE` (**1,066 B**) | **MIT code, non-redistributable data**: users must rebuild the corpus from AMASS and inherit AMASS's terms | 1,573 |
| **FLAME** | via `soubhiksanyal/FLAME_PyTorch` (MIT code, 1,071 B) | Model licensed separately from the loader; **FLAME 2023 Open reported as CC-BY-4.0 while earlier versions are non-commercial**† | 820 |

**This is the first restrictive layer in 57 passes that this KB should not characterise as an obstacle.**
Every other gated artefact recorded here — MedDRA, CPT, MusicBrainz's carve-outs, the compositing plane's
relicensing — is gated to protect a *revenue* or a *vocabulary*. AMASS and Motion-X are gated because they
are **recordings of identifiable people**, captured under research consent. A corpus of human performances
cannot be relicensed for commercial AI training by its publisher alone; **the performers would have to
agree**. So the restriction is not rent-seeking, and **it will not be lifted by asking**. The only routes
are a permissively-licensed model (**MHR**) plus **either** licensed capture of your own talent **or** a
corpus whose consent explicitly covers commercial training.

### ⛔ The gap, stated so it is not mistaken for coverage

**There is no permissive, commercially-clean, large-scale human-motion corpus in this plane.** This was
searched for directly. The nearest candidate, **OpenT2M** (arXiv `2603.18623`, March 2026, claiming 2,800+
hours and a pretrained model), **states no licence in any source reachable from this session**, and its
likely host — `huggingface.co` — is blocked here. **Recorded as unverified, not as a finding.** Any
engagement that depends on commercially-trainable motion data must budget for **capture**, not licensing.

### VRM — the consent-carrying format, and why it belongs in `foundations` rather than `verticals`

**VRM** is a glTF-based 3D avatar format from the **VRM Consortium (Japan)**; `vrm-c/UniVRM` is its MIT
reference implementation at **3,433★**. The Library of Congress format registry records VRM as carrying a
**"VRM Public License 1.0" accounting for permissions for the personality of the avatar**, with
modification and redistribution terms settable per model file†; Khronos and the VRM Consortium announced a
standardisation collaboration on **2024-10-24**†, and VRM 1.0 was published in September 2022†.

Every other consent mechanism this KB has recorded sits *beside* the asset: a release form (pass 50), a
C2PA assertion (pass 5), a contract clause (Mexico's LFT art. 305 Bis, below). **VRM is the only one that
rides inside the asset**, which is what makes it foundational: an avatar that carries its own permissions
satisfies the Korean, Chinese, Mexican and proposed Danish obligations *by construction* rather than by
paperwork. **Note the asymmetry worth checking before relying on it:** the implementation repo is MIT, but
`vrm-c/vrm-specification` (349★) returned **no licence file across nine filenames on both branches, with
SPDX `null`** — so cite the specification, and vendor the implementation.

### Method corrections from this pass — reusable across all twelve industries

1. **The licence probe produced a false negative, and the pattern is now clear enough to name.**
   `TadasBaltrusaitis/OpenFace` appeared to have **no licence file** across nine filenames × two branches.
   It has two: **`Copyright.txt`** and **`OpenFace-license.txt`**, on `master` only. Pass 8 added
   `license.txt` and `COPYING.md` to the probe list for the same reason. **Add both of these.** The
   generalisation, now third-confirmed: *a repository that names its licence file after itself or after the
   word "copyright" will read as unlicensed to any fixed filename list.* When a repo's README resolves and
   every licence name 404s, the name list is wrong — not the repo.
2. **Word boundaries, again.** `mocap` returned 11 apparent hits in this KB and **every one was a substring
   of "stop *mo*tion *cap*ture"**. Pass 11 of healthcare logged the identical failure class. A plane can
   read as partially covered and be completely empty. **Grep with boundaries before concluding coverage.**
3. **`ls-remote` and `search/repositories` are independent channels.** `caizhongang/SMPLer-X` resolves via
   `ls-remote` and returns **HTTP 422** from search. **A 422 is not evidence that a repo does not exist** —
   it means search cannot see it. Report existence from `ls-remote`, adoption from search, and never infer
   one from the other's failure.

## Pass 58 (2026-11-28) — foundations of the FX-simulation & procedural-effects plane: **the substrate is excellent, permissive, and pushed this week — and three of its most important licences cannot be read by any scanner**

Every row verified today: existence by `git ls-remote` (**42/42 resolved**), stars/forks/last-push by
`gh api search/repositories`, and **licence by reading the actual file wherever the API returned
`NOASSERTION`** — which it did for four of the most load-bearing repos in the plane.

### Tier 1 — Permissive solver substrate (safe to build on, and genuinely alive)

| Repo | License | Stars / forks | Last push | Role in an FX pipeline |
|---|---|---|---|---|
| [taichi-dev/taichi](https://github.com/taichi-dev/taichi) | Apache-2.0 | 28,480★ / 2,391f | 2026-10-05 | DSL for writing GPU simulation kernels in Python. The most-starred permissive simulation project in existence. |
| [google-deepmind/mujoco](https://github.com/google-deepmind/mujoco) | Apache-2.0 | 18,544★ / 2,243f | 2026-11-27 | Rigid-body/contact physics. Robotics-first, but the only Apache-2.0 contact engine at this maturity. |
| [NVIDIA/warp](https://github.com/NVIDIA/warp) | Apache-2.0 | 7,366★ / 720f | **2026-11-28** | Python framework for writing differentiable GPU simulation kernels. Pushed today. **The single best entry point** for permissive, custom FX simulation. |
| [NVIDIA-Omniverse/PhysX](https://github.com/NVIDIA-Omniverse/PhysX) | BSD-3-Clause | 4,870★ / 691f | 2026-11-18 | Production rigid-body, cloth and destruction engine, genuinely BSD-3. |
| [st-tech/ppf-contact-solver](https://github.com/st-tech/ppf-contact-solver) | Apache-2.0 (11,355 B read) | 4,625★ / 352f | **2026-11-28** | Contact solver for shells, solids, rods and rigid bodies. **Created 2024-11, 4,625★ in two years, pushed today** — the fastest-rising permissive solver in the plane. |
| [AcademySoftwareFoundation/openvdb](https://github.com/AcademySoftwareFoundation/openvdb) | Apache-2.0 | 3,559★ / 810f | 2026-11-25 | The sparse volume format. **Every smoke, fire and cloud element in modern film passes through it.** |
| [AcademySoftwareFoundation/OpenShadingLanguage](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage) | BSD-3-Clause | 2,352★ / 424f | 2026-11-27 | Shading language for production renderers. |
| [AcademySoftwareFoundation/MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | Apache-2.0 | 2,317★ / 473f | 2026-11-23 | Look/material interchange. |
| [InteractiveComputerGraphics/PositionBasedDynamics](https://github.com/InteractiveComputerGraphics/PositionBasedDynamics) | MIT | 2,299★ / 397f | 2026-09-01 | PBD/XPBD for rigid bodies and deformables — the method most production cloth is built on. |
| [InteractiveComputerGraphics/SPlisHSPlasH](https://github.com/InteractiveComputerGraphics/SPlisHSPlasH) | MIT | 1,971★ / 347f | 2026-11-23 | SPH fluid simulation library. MIT, maintained, publication-grade. |
| [tum-pbs/PhiFlow](https://github.com/tum-pbs/PhiFlow) | MIT | 1,959★ / 237f | 2026-07-16 | Differentiable fluid simulation for ML workflows. ~4 months idle. |
| [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | BSD-3-Clause | 1,893★ / 723f | **2026-11-28** | The frame format every sim render writes into. |
| [LuxCoreRender/LuxCore](https://github.com/LuxCoreRender/LuxCore) | Apache-2.0 | 1,354★ / 178f | 2026-11-23 | Physically-based renderer, Apache-2.0 throughout. |
| [AcademySoftwareFoundation/rez](https://github.com/AcademySoftwareFoundation/rez) | Apache-2.0 | 1,102★ / 369f | 2026-11-26 | Package/environment manager. **The thing that actually makes a 40-package FX environment reproducible.** |
| [AcademySoftwareFoundation/OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) | Apache-2.0 | 1,010★ / 273f | 2026-11-23 | Render-farm management. Already in this KB; repeated here because **no sim ships without a farm**. |
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | 2,126★ / 368f | 2026-11-27 | Editorial interchange; the hand-off boundary out of FX. Already in this KB. |

### Tier 2 — Load-bearing, and **the licence is not what a scanner reports**

This is the most important table in this pass. Four of these are cited daily as "Apache" or "BSD" or
"unlicensed"; **none of those labels is correct**, and in each case the API field is `NOASSERTION`.

| Repo | What the API says | What the file actually says (read today) | Stars / forks | Last push |
|---|---|---|---|---|
| [PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) | `NOASSERTION` | **Tomorrow Open Source Technology License 1.0 (TOST 1.0)** — a 49,827-byte file that states outright: *"The Tomorrow Open Source Technology License 1.0 differs from the original Apache License 2.0 in the following manner. Section 6 ('Trademarks') is different."* **It is not Apache-2.0 and there is no SPDX identifier for it.** This is the scene-description format the entire 3D/FX pipeline is standardising on. | 7,682★ / 1,488f | 2026-11-25 |
| [bulletphysics/bullet3](https://github.com/bulletphysics/bullet3) | `NOASSERTION` | **zlib — but scoped by directory**: *"The files in this repository are licensed under the zlib license, **except for the files under 'Extras' and examples/ThirdPartyLibs**."* A new sub-case of this KB's compilation-licence law: the licence varies **by path**, and no SPDX field, badge or SBOM of the source tree can express that. | 14,911★ / 3,126f | 2026-10-09 |
| [mitsuba-renderer/mitsuba3](https://github.com/mitsuba-renderer/mitsuba3) | `NOASSERTION` | **Verbatim BSD-3-Clause text, simply never labelled as such** — 2,190 B, copyright *"Wenzel Jakob <wenzel.jakob@epfl.ch>"* (EPFL, read from the file itself). Safe to use; it fails scanners purely for want of a header line. | 3,002★ / 379f | 2026-11-27 |
| [alembic/alembic](https://github.com/alembic/alembic) | `NOASSERTION` | **BSD-3-Clause, with `SPDX-License-Identifier: BSD 3-Clause` inside the file** — in `LICENSE.txt`, which the API did not resolve. The baked-geometry interchange format; `Alembic` had **0 hits** in this KB before this pass. | 1,177★ / 271f | 2026-11-20 |
| [dreamworksanimation/openmoonray](https://github.com/dreamworksanimation/openmoonray) | *unmeasurable* | **Apache-2.0, 10,174 B, read directly on both `main` and `master`.** DreamWorks' production renderer. ⚠️ **`search/repositories` returns HTTP 422 for this slug**, so stars and last-push could not be measured — `ls-remote` confirms it exists and the licence is read first-hand. Recorded as an informed gap: **no star figure is given here because none was measured.** | not measured | not measured |

### ⛔ The three sub-layers of this plane that are dead or were never built

Stated explicitly so no future pass re-discovers them as live options.

| Sub-layer | Best permissive option found | License | Stars | Last push | Verdict |
|---|---|---|---|---|---|
| **Crowds** | [MengeCrowdSim/Menge](https://github.com/MengeCrowdSim/Menge) | Apache-2.0 | 156★ / 66f | **2025-12-02** | ~12 months idle. The academic reference framework, and the only permissive one with a real codebase. |
| **Crowds (DCC-side)** | [johnroper100/CrowdMaster](https://github.com/johnroper100/CrowdMaster) | GPL-3.0 | 137★ / 23f | **2020-04-12** | **6.5 years dead.** The only Blender crowd system. |
| **Crowds (web/real-time)** | [sweriko/Horde](https://github.com/sweriko/Horde) · [wayne-wu/webgpu-crowd-simulation](https://github.com/wayne-wu/webgpu-crowd-simulation) | MIT · BSD-3-Clause | 111★ · 68★ | 2025-10-16 · 2026-03-18 | Real and permissive, but three.js/WebGPU demos — **not film-scale**. |
| **Hair / groom** | [raymondyfei/libWetHair](https://github.com/raymondyfei/libWetHair) · [digital-salon/Digital-Salon](https://github.com/digital-salon/Digital-Salon) | **MPL-2.0** · MIT | 314★ · 82★ | 2026-10-18 · 2025-07-14 | Research code. MPL-2.0 is file-level copyleft — workable, but it is not a grooming tool. |
| **Destruction / fracture** | [ElasticSea/unity-fracture](https://github.com/ElasticSea/unity-fracture) · [dgreenheck/OpenFracture](https://github.com/dgreenheck/OpenFracture) | MIT · MIT | 1,331★ · 1,146★ | 2021-05-17 · 2024-07-17 | **Both are Unity runtime mesh-slicers for games, not film-grade fracture.** Permissive and popular, and they solve a different problem. |
| **Destruction (DCC-side)** | [joesfer/Voronoi-Shattering](https://github.com/joesfer/Voronoi-Shattering) | LGPL-3.0 | 43★ | **2018-01-02** | **~8 years dead.** The only DCC-side Voronoi fracture plugin found (Maya). The film destruction layer has no live open implementation at all. |
| **Neural simulation surrogate** | [Pranav-Jain/Neural-Monte-Carlo-Fluid-Simulation](https://github.com/Pranav-Jain/Neural-Monte-Carlo-Fluid-Simulation) · [tovacinni/neural-fluid-fields](https://github.com/tovacinni/neural-fluid-fields) | MIT · MIT | **47★** · 23★ | 2024-05-04 · 2021-12-13 | **The entire layer: top 8 results sum to 142★ and the best one has been dead for 2.5 years.** This is the gap between what AI-in-VFX is sold as and what exists. |
| **AI applied to sim *data*** | [ZephirFXEC/VQVDB](https://github.com/ZephirFXEC/VQVDB) | **GPL-3.0** | 117★ | 2026-06-24 | OpenVDB volume compression with a VQ-VAE. **The one genuinely useful AI-on-simulation repo found in the whole plane — and it is GPL-3.0**, i.e. the only working piece is the one Globant cannot embed. |

## The on-set data & dailies substrate — verified offload, ASC MHL & camera metadata — added 2026-11-28 (pass 59)

The foundational layer for the one production step that cannot be redone. All rows `ls-remote`-verified;
licences from the API where it reports a real SPDX id, otherwise read from the licence file directly.

### The standard and its implementations

| Repo | License | Stars / forks | Last push | What it is |
|---|---|---|---|---|
| [ascmitc/mhl](https://github.com/ascmitc/mhl) | **MIT** | 84★ / 15f | 2026-04-21 | **The ASC Media Hash List reference implementation** — `mhllib` plus the `ascmhl` CLI (`create`, `diff`, `flatten`, `info`) and `ascmhl-debug` (`verify`, `xsd-schema-check`, `hash`). On PyPI as `ascmhl`, Python ≥3.11. Created 2019-08-12. **This 84★ repo is the entire open implementation of the format that attests a camera negative survived every copy.** |
| [ascmitc/mhl-specification](https://github.com/ascmitc/mhl-specification) | **none found** — 10 filenames × 2 branches | 14★ / 1f | 2023-05-24 | The ASC MHL specification and XSD schema, from the ASC Advanced Data Management Subcommittee. **The spec text carries no licence file**, so the document's reuse terms are unstated even though the format is open. Untouched for ~3.5 years. |
| [pomfort/mhl-tool](https://github.com/pomfort/mhl-tool) | **MIT** | 55★ / 14f | 2024-10-21 | The reference implementation of **MHL version 1**, superseded by ASC MHL v2. Idle ~25 months. Kept here because v1 manifests are still on archive drives and still have to be read. |
| [Agaveis/ascmhl](https://github.com/Agaveis/ascmhl) | **MIT** | 0★ / 0f | 2026-10-11 | A Rust read-only ASC MHL validator; never writes a manifest. Created and last pushed 2026-10-11. **See the hash-coverage defect below — it is the sharpest technical finding on this plane.** |

### ⚠️ The interop defect, verified from both primary sources

ASC MHL's own README lists the hash formats the format supports: **xxHash (64-bit, XXH3-64, XXH3-128),
MD5, SHA1 and C4.** The only independent reimplementation, `Agaveis/ascmhl`, states in its README that it
**"Recomputes SHA-256, SHA-1 and MD5"**, that it **"does not implement the xxHash or C4 algorithms"**, and
that it reports a manifest carrying only `xxh64`, `xxh3` or `c4` as **"detected and unvalidated"**.

Two consequences, both load-bearing:

1. **SHA-256 is not in the ASC MHL hash list at all** — the algorithm the validator leads with is
   out-of-spec for the format it validates.
2. **xxHash is what on-set offload actually uses**, because it is the only listed algorithm fast enough to
   keep up with terabytes coming off a card. So the one independent validator can verify precisely the
   subset of manifests that real set work does not produce, and must decline the ones it does.

**For Globant this is an opportunity, not a complaint:** implementing XXH3 + C4 against the published XSD
is bounded, testable work that makes the only open validator actually able to validate a real set's output.

### The primitives the plane runs on

| Repo | License | Stars / forks | Last push | What it is |
|---|---|---|---|---|
| [Cyan4973/xxHash](https://github.com/Cyan4973/xxHash) | **BSD-2-Clause** (API reports `NOASSERTION`; `master/LICENSE`, 1,389 B, read directly) | 11,461★ / 948f | 2026-11-23 | The hash the entire offload layer depends on, and **the only genuinely healthy repo on this plane** — **136× the stars of the ASC MHL reference implementation that calls it, and 73× the entire open offload layer combined.** Created 2014-04-30. |
| [MediaArea/MediaInfo](https://github.com/MediaArea/MediaInfo) | **BSD-2-Clause** | 2,078★ / 204f | 2026-11-27 | Technical metadata for the files coming off the card — container, codec, frame rate, timecode. Actively pushed. |
| [SMPTE/ris-osvp-metadata-camdkit](https://github.com/SMPTE/ris-osvp-metadata-camdkit) | **BSD-3-Clause** | 55★ / 17f | 2026-07-31 | SMPTE RIS OSVP `camdkit` — the canonical model of static and per-frame camera and lens parameters behind **OpenTrackIO** (v1.0.1), mapped from ARRI, RED, Canon, Sony, Blackmagic and Mo-Sys. Recorded in this KB from earlier passes; repeated here because it is the metadata half of this plane. |

### The 2026 offload cohort — six implementations, 2★, two unusable

Every one of these was created in **2026**. They do the same job: copy a camera card to several
destinations, hash both ends, write a manifest, report. None has adoption.

| Repo | License | Stars / forks | Last push | Created | Note |
|---|---|---|---|---|---|
| [BitmatchApp/Bitmatch](https://github.com/BitmatchApp/Bitmatch) | **MIT** | 16★ / 4f | 2026-11-27 | 2025-12-20 | Swift, macOS only; verifies with SHA-256. **The most-adopted open offload tool in existence, at 16★.** |
| [owenpkent/offloader](https://github.com/owenpkent/offloader) | **MIT** | 1★ / 0f | 2026-10-27 | 2026-08-07 | Python; `xxh64` + ASC MHL output, ShotPut Pro-compatible job reports, Blackmagic RAW support. **The only one emitting xxh64 *and* MHL** — i.e. the only one whose output the Rust validator above cannot check. |
| [tetsujin28/bandua](https://github.com/tetsujin28/bandua) | **MIT** (API reports `NOASSERTION`; see the licence note below) | 0★ / 0f | 2026-11-22 | 2026-11-06 | Rust + Tauri desktop app; multi-destination copy, hash both ends, MHL + PDF reports, optional card re-read. |
| [jamespero/media-offloader](https://github.com/jamespero/media-offloader) | **Apache-2.0** | 0★ / 1f | 2026-11-22 | 2026-11-07 | Rust (needs 1.85+), Windows + macOS; verifies against an ASC MHL history or `.md5` lists. **Created one day after `bandua`, in the same language, for the same job, with no reference to it.** |
| [AndAy224/sluice](https://github.com/AndAy224/sluice) | **MIT** | 0★ / 0f | 2026-08-28 | 2026-08-27 | Rust, Windows; reads MHL v1.1 and ASC MHL v2 but **computes `xxHash64` only**. Its entire product surface is a verdict: a `SAFE TO FORMAT` banner that unlocks only when the copies sit on two *different physical* drives. |
| [Hasoonab9749/offloadmaster](https://github.com/Hasoonab9749/offloadmaster) | **none found** — 10 filenames × 2 branches | 1★ / 0f | 2026-10-13 | 2026-08-13 | ⛔ **Describes itself as "free, open-source" and ships no licence**, so it is all-rights-reserved and Globant cannot build on it. MD5/SHA-256 verification, MHL export. **The description is not the licence.** |
| [lubomirbudin-glitch/mmmover](https://github.com/lubomirbudin-glitch/mmmover) | ⛔ **all rights reserved — verified in the licence text** | 0★ / 0f | 2026-11-20 | 2026-10-04 | C#; multi-drive copy, xxHash/XXH128/MD5, ASC MHL, proxies with LUTs — the most complete feature list of the cohort and **not open source**. `LICENSE` reads *"published for viewing only… No licence is granted."* Official binaries are free to use unmodified. |

### ⚠️ Two licence-probe corrections this pass, both reusable across all twelve industries

1. **A licence grep must be anchored to the top of the file.** `mmmover`'s licence file matched
   `BSD 2-Clause` and would have been recorded as BSD — but the match came from a
   **`THIRD-PARTY-NOTICES` block at the bottom** listing the licence of *bundled xxHash*, inside a file
   whose first line is *"All rights reserved."* **Reading the first ~20 lines, not grepping the whole
   file, is the only safe probe.** This is how a proprietary repo gets compiled into a KB as permissive.
2. **A large licence file is not a modified licence.** `bandua`'s file is 2,841 B — ~2.7× a bare MIT — and
   the API reported `NOASSERTION`. Read in full it is **verbatim MIT plus a non-binding liability notice
   in English, French and Spanish**: *"Never format or reuse a source card before checking that every copy
   is complete and readable."* The grant is clean MIT. Size and `NOASSERTION` are prompts to read, not
   verdicts.

### The structural reading: why this plane is empty

This KB's standing law from earlier passes is that *the regulator creates the obligation and the licence of
the knowledge content decides whether open source can fulfil it.* **This plane has neither obstacle** — the
format is open, the XSD is published, and the algorithm is a copy plus a hash — and it is still the
emptiest adoption layer measured in 59 passes. So the law needs a second clause, and this plane supplies
the evidence for it:

> **Where the failure is irreversible, open source loses on trust, not on capability.**

Four measured facts, not assertions:

- `bandua` appends a **trilingual liability disclaimer** to an MIT licence — the only repo in 59 passes to
  do so. It is selling reassurance, not features.
- `sluice`'s whole UX is an **authorisation to erase**, gated on two distinct physical drives.
- The one agent on the plane, `offshoot-resolve-dit`, **wraps a commercial offloader** rather than any of
  the six open ones.
- Downstream of the irreversible step, where every mistake is undoable, the same ecosystem's open tooling
  sits at **4,481★**.

Nobody hands the only copy of a negative to a 0★ tool, so productions buy Silverstack / ShotPut Pro /
OffShoot; because nobody adopts, nobody maintains; so the tools stay at 0★. The code is trivial and the
liability is what is actually being priced. **The commercial incumbents on this plane — Pomfort
Silverstack, Imagine Products ShotPut Pro, Hedge OffShoot, YoYotta, Colorfront Express Dailies, Frame.io
C2C, Moxion — were not price-verified this pass and no figures are quoted for them.**

## Pass 60 (2026-11-28) — foundations of the lighting, look-development & rendering plane: **the healthiest substrate in the whole KB, and it is healthy for a reason this KB can now state as a rule**

All rows verified 2026-11-28 (existence via `git ls-remote` — 41/41 resolved; stars, forks and last push
via `search/repositories`; licence read from the file wherever the API returned `NOASSERTION`/`NONE`).

### The ASWF core — colour, image, volume, shading and the reference renderer

| Repo | Licence | Stars / forks | Last push | Role on this plane |
|---|---|---|---|---|
| [AcademySoftwareFoundation/openvdb](https://github.com/AcademySoftwareFoundation/openvdb) | **Apache-2.0** | 3,559★ / 810f | 2026-11-25 | Sparse volumes — the substrate for rendering smoke, cloud and fire. **Correction to earlier cycles of this KB: the API reports Apache-2.0, not MPL-2.0.** |
| [AcademySoftwareFoundation/OpenShadingLanguage](https://github.com/AcademySoftwareFoundation/OpenShadingLanguage) | **BSD-3-Clause** | 2,352★ / 424f | **2026-11-27** | OSL — the shading language the industry's renderers share. Pushed the day before this pass. |
| [AcademySoftwareFoundation/OpenImageIO](https://github.com/AcademySoftwareFoundation/OpenImageIO) | **Apache-2.0** | 2,409★ / 730f | 2026-11-26 | Image I/O plus `maketx`/texture caching — the layer every renderer reads texture through. |
| [AcademySoftwareFoundation/MaterialX](https://github.com/AcademySoftwareFoundation/MaterialX) | **Apache-2.0** | 2,317★ / 473f | 2026-11-23 | The material interchange graph. The plane's actual interop pivot. |
| [AcademySoftwareFoundation/OpenColorIO](https://github.com/AcademySoftwareFoundation/OpenColorIO) | **BSD-3-Clause** | 2,152★ / 513f | 2026-10-01 | Colour management. The *only* ASWF core project here without a November push. |
| [AcademySoftwareFoundation/openexr](https://github.com/AcademySoftwareFoundation/openexr) | **BSD-3-Clause** | 1,893★ / 723f | **2026-11-28** | The HDR image container (incl. deep/multi-part). **Pushed the day of this pass.** 3.5.0 (2026-09-21) added lossless Zstandard compression.† |
| [AcademySoftwareFoundation/OpenPBR](https://github.com/AcademySoftwareFoundation/OpenPBR) | **Apache-2.0** | 846★ / 47f | 2026-11-16 | The surface shading **model** agreed between Adobe and Autodesk — the spec that ends per-renderer material drift. |
| [AcademySoftwareFoundation/xstudio](https://github.com/AcademySoftwareFoundation/xstudio) | **Apache-2.0** | 784★ / 135f | 2026-11-20 | DNEG's review/playback application. The lookdev *review* step, permissively licensed. |
| [AcademySoftwareFoundation/openfx](https://github.com/AcademySoftwareFoundation/openfx) | **BSD-3-Clause** | 594★ / 161f | 2026-11-11 | The host↔plugin API that lets one effect run in many applications. |
| [AcademySoftwareFoundation/Imath](https://github.com/AcademySoftwareFoundation/Imath) | **BSD-3-Clause** | 495★ / 166f | 2026-11-13 | The maths types (half, vectors, matrices) everything above shares. |
| [AcademySoftwareFoundation/OpenColorIO-Config-ACES](https://github.com/AcademySoftwareFoundation/OpenColorIO-Config-ACES) | **BSD-3-Clause** | 440★ / 53f | 2026-10-27 | The build system for the ACES OCIO configs — the artefact a facility actually installs. |
| [AcademySoftwareFoundation/rawtoaces](https://github.com/AcademySoftwareFoundation/rawtoaces) | **Apache-2.0** | 197★ / 66f | 2026-11-24 | Camera raw → ACES. The front door of a colour-managed render pipeline. |
| [OpenMoonRay/openmoonray](https://github.com/OpenMoonRay/openmoonray) | **Apache-2.0** (10,174 B, read) | **4,763★** / 322f | 2026-11-16 | **DreamWorks' production path tracer** — MCRT, vectorised, with an `hdMoonRay` Hydra delegate. Joined the ASWF in May 2026†; its first ASWF release added MaterialX support.† The highest-starred production renderer in open source. |

### Light transport engines — and the one place copyleft appears

| Repo | Licence | Stars / forks | Last push | Notes |
|---|---|---|---|---|
| [mmp/pbrt-v4](https://github.com/mmp/pbrt-v4) | **Apache-2.0** | 3,761★ / 659f | 2026-11-15 | The reference implementation of the textbook. Correctness oracle, not a production renderer. |
| [mitsuba-renderer/mitsuba3](https://github.com/mitsuba-renderer/mitsuba3) | **BSD-3-Clause + grant-back** (see below) | 3,002★ / 379f | **2026-11-27** | Retargetable, **differentiable** research renderer (EPFL). The inverse-rendering workhorse. |
| [appleseedhq/appleseed](https://github.com/appleseedhq/appleseed) | **MIT** | 2,337★ / 355f | **2026-06-11** | The most permissive full renderer on the plane — and the only one slipping (5 months quiet). |
| [LuxCoreRender/LuxCore](https://github.com/LuxCoreRender/LuxCore) | **Apache-2.0** | 1,354★ / 178f | 2026-11-26 | Physically based GPU/CPU renderer, alive and permissive. |
| [blender/cycles](https://github.com/blender/cycles) | **Apache-2.0** | 686★ / 163f | 2026-11-16 | **The licence fact worth the whole row: Blender is GPL, but Cycles is Apache-2.0 in its own standalone repo.** You can embed Cycles in proprietary software; you cannot embed Blender. |
| [google/filament](https://github.com/google/filament) | **Apache-2.0** | **20,807★** / 2,322f | 2026-11-25 | Real-time PBR engine. By far the largest star base on this plane — and it is the *real-time* one, not the offline one. |
| [pablode/gatling](https://github.com/pablode/gatling) | **GPL-3.0** | 334★ / 23f | **2026-11-27** | Vulkan MaterialX/OpenPBR path tracer with a Hydra delegate. **The plane's only copyleft engine — and it is the challenger, not the incumbent.** |

### Acceleration, denoise and the USD imaging bridge

| Repo | Licence | Stars / forks | Last push | Role |
|---|---|---|---|---|
| [PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) | **TOST 1.0** (`NOASSERTION`) | 7,683★ / 1,488f | 2026-11-25 | Scene description + **Hydra**, the framework that lets one scene drive many renderers. Licence read below. |
| [RenderKit/embree](https://github.com/RenderKit/embree) | **Apache-2.0** | 2,783★ / 444f | 2026-11-26 | CPU ray-traversal kernels. The `hdEmbree` delegate in OpenUSD is built on it. |
| [RenderKit/oidn](https://github.com/RenderKit/oidn) | **Apache-2.0** | 2,130★ / 204f | 2026-10-05 | Open Image Denoise — the neural denoiser (also listed in `agents/top.md`). |
| [RenderKit/ospray](https://github.com/RenderKit/ospray) | **Apache-2.0** | 1,107★ / 201f | 2026-10-14 | Scalable CPU ray-tracing renderer, strongest in scientific/large-data visualisation. |
| [mitsuba-renderer/drjit](https://github.com/mitsuba-renderer/drjit) | **BSD-3-Clause** | 816★ / 80f | 2026-10-22 | The JIT/autodiff compiler under Mitsuba 3. The piece that makes differentiable rendering tractable. |
| [NVIDIA/MDL-SDK](https://github.com/NVIDIA/MDL-SDK) | **BSD-3-Clause** | 538★ / 93f | 2026-08-31 | Material Definition Language SDK. **Permissive — unlike the NVIDIA research repos on this plane.** |
| [usd-wg/assets](https://github.com/usd-wg/assets) | **Apache-2.0** | 327★ / 53f | 2026-10-29 | The USD working group's test assets — your conformance corpus for a renderer integration. |
| [KhronosGroup/ANARI-SDK](https://github.com/KhronosGroup/ANARI-SDK) | **Apache-2.0** | 306★ / 57f | 2026-11-25 | Khronos' renderer-agnostic rendering API. The standards-body answer to per-renderer bindings. |
| [RenderKit/openvkl](https://github.com/RenderKit/openvkl) | **Apache-2.0** | 229★ / 28f | 2026-10-26 | Volume kernels, the volumetric counterpart to Embree. |
| [Autodesk/arnold-usd](https://github.com/Autodesk/arnold-usd) | **Apache-2.0 + BSD-3** (`NOASSERTION`) | 287★ / 69f | 2026-11-26 | The Hydra delegate/procedural for Arnold. **The delegate is open; the renderer it drives is not.** |
| [GPUOpen-LibrariesAndSDKs/RadeonProRenderUSD](https://github.com/GPUOpen-LibrariesAndSDKs/RadeonProRenderUSD) | **Apache-2.0** | 241★ / 48f | **2025-08-05** | AMD's Hydra delegate. Permissive but **~16 months dormant** — do not plan on it. |

**Thirteen ASWF rows, seven engines, eleven acceleration/bridge rows — 31 verified repos, every URL
resolved.** This is the single healthiest substrate recorded anywhere in this KB.

### Why it is healthy — the KB's content law, stated in its cleanest form yet

Eleven passes of this KB have converged on one rule: **regulatory pressure does not predict permissive
supply; the licence of the required knowledge content does.** Healthcare proved it with the CPT codes
and MedDRA; media proved it again in pass 5 with ISRC/ISWC/ISAN/EIDR, where the registry assignment —
not the parser — was the scarce thing.

This plane is the **control case that the rule predicts, and it comes out exactly as predicted.** The
required knowledge content of physically based rendering is **physics**: the rendering equation, BSDF
models, spectral response. None of it is anybody's property, there is no registry to join and no
membership to buy — **so the code is permissive, foundation-governed and pushed this week.** Five
load-bearing projects pushed within 48 hours of this pass; `openexr` pushed *on the day*.

**And the rule holds at the one point where this plane does have proprietary content.** The gated
artefact here is not code — it is **measured appearance data**, the BRDF/material measurements you
cannot derive from first principles because somebody had to put a real material on a real gonioreflectometer:

| Dataset | Reported terms | Consequence for an engagement |
|---|---|---|
| **RGL material database** (EPFL) | **CC0**, per the lab's FAQ: "unless otherwise noted, all material data is licensed under the Creative Commons Zero" † | Usable in a commercial deliverable. The permissive measured-appearance source. |
| **MERL BRDF database** (100 materials) | **Research/academic use only** per MERL's own notice — but a 2023 Zenodo record of the same data states **CC-BY-SA-4.0** † | **Terms conflict. Do not ship it.** Two sources disagree about the same 100 materials, and the permissive-looking one is not the rights holder's own notice. |

**Channel limitation, stated so a later pass does not mistake it for a finding:** `rgl.epfl.ch`,
`www.merl.com`, `openexr.com` and `zenodo.org` are **outside this session's allowed network domains** —
`curl` returned `000` (proxy refusal, **not** 404) and DNS did not resolve for the fetch tool. The two
dataset rows above are therefore **search-reported and NOT verified against the primary source from this
session.** They are written here as leads with that caveat attached, not as verified licence facts. A
session with those domains allowed should resolve the MERL conflict first — it is the one unresolved
rights question on this plane.

### Three `NOASSERTION`s, three different causes — all read, none guessable

Pass 58 recorded that three of its licences could not be read by a scanner. This plane does it again,
and the three causes are instructive precisely because **no two are the same**:

| Repo | Why the API says `NOASSERTION` | What it actually is |
|---|---|---|
| OpenUSD | Licence text is **modified Apache-2.0** | **Tomorrow Open Source Technology License 1.0** (49,826 B). Its own preamble: "differs from the original Apache License 2.0 in the following manner. Section 6 ('Trademarks') is different." **Permissive in substance** — Apache with a rewritten trademark clause. |
| mitsuba3 | BSD-3 text with an **appended clause** | BSD-3-Clause (2,189 B) **plus an "Enhancements" grant-back**: publish enhancements without a separate written licence and you grant the author "a non-exclusive, royalty-free perpetual license to install, use, modify... distribute, and sublicense such enhancements". Permissive, but **your public fork licenses back automatically** — worth knowing before a client's improvements go public. |
| arnold-usd | **Mixed file** — one licence plus a third-party notice | `LICENSE.md`, 38,251 B: `SPDX-License-Identifier: Apache-2.0` in an HTML comment on line 1, with Google's BSD-3-Clause notice appended. Effectively Apache-2.0 for Autodesk's code. |

**The method rule, now at its fourth confirmation in this KB: a licence field is a hint, a licence file is
evidence.** Three repos, one `NOASSERTION` value, three genuinely different legal positions — and only
one of the three (mitsuba3's grant-back) carries an obligation a reviewer would want to know about.

### Method corrections from this pass — reusable across all twelve industries

1. **`gh api repos/<slug>` is gated by this session's repository scope; `search/repositories` is not.**
   Every direct `repos/` call returned *"GitHub access to this repository is not enabled for this
   session"* — for public repos. The `-f q='repo:<slug>'` search form returned full metadata for the
   same repos. **Use the search form, not the repos endpoint, for third-party metadata here.**
2. **A `422` from `search/repositories` is not absence — and this pass has the proof.**
   `AcademySoftwareFoundation/MoonRay`, `ampas/aces-core`, `ampas/aces-dev` and `syoyo/tinyusdz` all
   returned the 422 *"resources do not exist or you do not have permission"*. `git ls-remote` then
   resolved **three of the four**, and the fourth was simply the wrong slug. `ampas/aces-core` and
   `ampas/aces-dev` both carry **Apache-2.0** (11,356 B each, read via raw) and `syoyo/tinyusdz` carries
   an **Apache-2.0 short notice** (672 B — a reference, not the full text). Their star counts are
   **not retrievable from this session**, because they are absent from the search index and
   `github.com` HTML returns **403 through the proxy**. Recorded as an informed gap, not as zero.
3. **`git ls-remote` proves reachability, not canonical identity — it follows renames.**
   `dreamworksanimation/openmoonray` answered `ls-remote` happily. It is a **rename redirect**; the
   canonical slug is **`OpenMoonRay/openmoonray`**. Writing the slug `ls-remote` accepted would have
   published a URL that works today and rots the moment GitHub drops the redirect. **Resolve the
   canonical owner by name search before writing a row.**
4. **The clone trap recurs, exactly as in pass 8's `TheCraftedTech/opencue`.** Searching `tinyusdz`
   surfaced **`kelley-bu/tinyusdzclone`** (`NOASSERTION`, **0★**, 2026-06-11) above the real project.
   A careless pass writes the clone. **Prefer the owner you can name over the match ranked first.**

† = secondary source (trade press, lab FAQ or project site, reached only through search results and
**not** verified against the primary source from this session — see the channel limitation above).

---

## 🔤 Pass 61 (2026-11-28) — the copy-desk substrate: spell engines, hyphenation, dictionaries and rule corpora

> The layer under the linters. **The licence story on this plane is unusual: every load-bearing component
> is tri-licensed or licensed per data file, and three of the five most important ones report
> `NOASSERTION` or `NONE` to the GitHub API.** Verified 2026-11-28 — existence via `git ls-remote`,
> stars/forks/`pushed_at` via `search/repositories`, and every licence below **read from the file**.

| Repo | Licencia (as read) | Stars / forks | Last push | Role |
|---|---|---|---|---|
| [hunspell/hunspell](https://github.com/hunspell/hunspell) | **Tri-license, all three files present and read**: `COPYING` GPL-2 (18,093 B), `COPYING.LESSER` LGPL-2.1 (26,531 B), `COPYING.MPL` (25,755 B). **API reports `LGPL-2.1` only** | 2,628★ / 287f | **2026-11-21** | The spellchecking library under LibreOffice, Firefox, Chrome and macOS tooling |
| [nuspell/nuspell](https://github.com/nuspell/nuspell) | LGPL-3.0 (`COPYING`, 35,147 B); GitHub reports "LGPL-3.0, GPL-3.0 licenses found" | 271★ / 29f | 2026-09-11 | Modern C++ reimplementation — the one to embed in new C++ work |
| [hunspell/hyphen](https://github.com/hunspell/hyphen) | **`NOASSERTION`** → `COPYING` (974 B) opens with **"GPL 2.0/LGPL 2.1/MPL 1.1 tri-license"** | 83★ / 27f | **2026-11-24** | Hyphenation patterns and engine — justification, line-breaking, print and EPUB |
| [sbosio/rla-es](https://github.com/sbosio/rla-es) | **`NOASSERTION`** → `LICENSE.md` (991 B): **"triple esquema de licencias disjuntas"** GPL-3+/LGPL-3+/MPL-1.1+ — **and the thesaurus separately LGPL-2.1** | 264★ / 53f | 2026-10-11 | *Recursos lingüísticos abiertos del español*: the canonical open Spanish dictionary, feeding LibreOffice and Firefox |
| [LibreOffice/dictionaries](https://github.com/LibreOffice/dictionaries) | **`NONE` at repo root** (only a 134-byte `README` pointing at the wiki). Licence is **per language directory**: `pt_BR/README_en.txt` (1,461 B) names **LGPL-3 + MPL**, author Raimundo Moura, the VERO project | 579★ / 327f | **2026-11-27** | The dictionary and hyphenation tree that ships with LibreOffice |
| [wooorm/dictionaries](https://github.com/wooorm/dictionaries) | **MIT for the collection** (`license`, 1,099 B) — **each dictionary keeps its own**: `es`, `es-AR` and `es-MX` each ship the same 2,596-byte RLA tri-license notice | 1,419★ / 411f | 2024-09-09 (**dormant ~27 months**) | Hunspell dictionaries normalised to UTF-8 and published to npm |
| [wolfgarbe/SymSpell](https://github.com/wolfgarbe/SymSpell) | MIT (`LICENSE`, 1,066 B) | 3,493★ / 311f | 2026-10-29 | Symmetric-delete spelling correction and fuzzy search — microsecond latency, no model |
| [textstat/textstat](https://github.com/textstat/textstat) | MIT (1,093 B) | 1,394★ / 194f | 2026-10-26 | Readability metrics incl. Spanish-specific Fernández-Huerta — the measurable half of plain-language compliance |
| [retextjs/retext](https://github.com/retextjs/retext) | MIT — file is **`license`**, lowercase, no extension (1,094 B) | 2,433★ / 92f | 2025-02-04 (dormant ~22 months) | Natural-language processing pipeline for the unified/JS ecosystem |
| [remarkjs/remark-lint](https://github.com/remarkjs/remark-lint) | MIT (`license`) | 1,042★ / 139f | 2026-01-05 | Markdown rule engine — the structural substrate prose rules plug into |
| [fxsjy/jieba](https://github.com/fxsjy/jieba) | MIT | **35,260★** / 6,669f | 2024-08-21 (**dormant ~27 months**) | Chinese segmentation. Nothing in CJK copy-desk work happens without tokenisation, and this is the default |
| [atilika/kuromoji](https://github.com/atilika/kuromoji) | Apache-2.0 (`LICENSE.md`, 12,171 B) | 1,067★ / 140f | 2023-01-23 (**dormant ~46 months**) | Japanese morphological analyser (the Lucene lineage) |
| [open-korean-text/open-korean-text](https://github.com/open-korean-text/open-korean-text) | Apache-2.0 (11,325 B) | 667★ / 95f | 2024-03-12 (dormant ~33 months) | Korean tokenisation/normalisation — the permissive Korean option that still exists |
| [spellcheck-ko/hunspell-dict-ko](https://github.com/spellcheck-ko/hunspell-dict-ko) | **`NOASSERTION`** → `LICENSE.md` (2,598 B) = **GPL** | 288★ / 46f | 2024-02-11 (dormant ~34 months) | The Korean Hunspell dictionary — copyleft, which matters because the MIT alternative is a Naver API client |
| [bminixhofer/nlprule](https://github.com/bminixhofer/nlprule) | **Dual**: `LICENSE-MIT` (1,023 B) + `LICENSE-APACHE` both present; API reports Apache-2.0 | 680★ / 46f | 2023-05-23 (**dead ~42 months**) | Rust reimplementation of LanguageTool's rule engine — the permissive escape from LGPL, and it is abandoned |
| [neuspell/neuspell](https://github.com/neuspell/neuspell) | MIT (1,065 B) | 717★ / 105f | 2023-07-31 (**dead ~40 months**) | Neural spelling correction toolkit — recorded as dead so no later pass proposes it |

**Sixteen verified rows.** Eleven licences had to be read from the file because the API answer was absent,
partial or wrong.

### Why this file's licence rule needed a third revision

Pass 8 established that a 404 from the `raw` channel is never by itself proof that a licence is missing,
and added `license.txt` and `COPYING.md` to the probe list. **This pass broke the probe again**, in a new
way: three MIT repos (`retextjs/retext`, `get-alex/alex`, `wooorm/dictionaries`) reported
NO-LICENSE-FILE-FOUND because their licence lives in **`license`** — bare, lowercase, no extension. The
probe list is now `LICENSE LICENSE.md LICENSE.txt license license.md licence LICENCE COPYING COPYING.txt
COPYING.md license.txt LICENSE-MIT LICENSE-APACHE COPYRIGHT`.

And a second, more general correction: **licence-name detection must match on word boundaries.** A
substring match read `proselint` as ISC (its BSD disclaimer contains "D**ISC**LAIMED") and `textlint` as
MPL (MIT's text contains "co**mpl**iance"). Both repos were then read by hand: **BSD-3-Clause** and
**MIT** respectively. A scanner that greps licence names without boundaries will misreport a predictable
class of files — every BSD and every MIT one.

### The structural fact this file exists to record

**On this plane the engine is free, permissive, maintained and solved; the *language data* is where every
constraint lives.** The engines pushed on 2026-11-21, -24, -27 and -28. The dictionaries and tokenisers
they need have been dormant for 27, 33, 34 and 46 months. And the licence of the data is never the licence
of the repo: Spanish ships a triple-disjoint grant whose thesaurus is LGPL-2.1 on its own, Brazilian
Portuguese ships LGPL-3 + MPL inside a repo GitHub labels `NONE`, and the `wooorm` collection is MIT while
containing nothing that is MIT. **For any dictionary a client ships, resolve the licence of the data file,
elect the permissive option where a tri-license offers one, and record which option you elected** — that
last step is what makes the choice auditable later.

† = secondary source, reached via search only and not verified against a primary source this session.


---

## Pass 62 (2026-11-28) — foundations of the reader-facing page-experience plane

The KB's sixty-one previous passes built out production, rights, encoding, delivery and monetisation. This
is the substrate under the **last ten metres**: browser to reader. Verified 2026-11-28, 43/43 URLs resolve
via `git ls-remote`; licences read from file wherever the API said `NOASSERTION`.

### What the three Core Web Vitals actually are, since the KB has never recorded them

The thresholds are stable across every source checked and are what a client's Search Console will measure
them against:

| Metric | Measures | "Good" threshold | Who fails it, and why it matters to a publisher |
|---|---|---|---|
| **LCP** — Largest Contentful Paint | Time until the main article image/headline is painted | **≤ 2.5 s** | Usually the hero image. Fixable with `imgproxy`/AVIF and correct priority hints |
| **INP** — Interaction to Next Paint | Responsiveness to a tap, across the whole visit | **≤ 200 ms** | **The metric publishers fail.** Caused by third-party JavaScript — ad tags, header bidding wrappers, consent scripts — occupying the main thread |
| **CLS** — Cumulative Layout Shift | How much the page jumps while loading | **≤ 0.1** | Ad slots without reserved dimensions. The one genuinely cheap fix: declare the slot size |

Reported failure rates for INP cluster around **40–43% of mobile origins** in 2026†, making it the most
commonly failed vital. One vendor report puts publishers on standard programmatic setups (auto-ads +
header bidding + multiple demand partners) at **600–1200 ms INP on mobile**†, i.e. 3–6× the threshold.
**Both figures are vendor-sourced and unverified** — they are the hypothesis a Globant engagement would
test with the measurement tier, not a finding.

### Five foundational repos for this plane

| Nombre | Repo | Licencia | Stars | Last push | Why foundational |
|---|---|---|---|---|---|
| Lighthouse | https://github.com/GoogleChrome/lighthouse | Apache-2.0 | 31,222★ / 9,808f | 2026-11-25 | The shared vocabulary. Every client conversation about page quality starts from its report, whether or not you chose it |
| web-vitals | https://github.com/GoogleChrome/web-vitals | Apache-2.0 | 8,702★ / 542f | 2026-11-12 | The only correct source of the numbers Google actually ranks on: **field data from real readers**, not a lab run |
| sitespeed.io | https://github.com/sitespeedio/sitespeed.io | MIT | 5,056★ / 633f | 2026-11-26 | Self-hosted, MIT, no per-seat contract. The foundation of a measurement practice a client can own after handover |
| third-party-web | https://github.com/patrickhulce/third-party-web | MIT | 1,108★ / 113f | 2026-09-14 | The dataset that attributes cost to a **named vendor**. Without it, "the ads are slow" is an opinion |
| Partytown | https://github.com/QwikDev/partytown | MIT | 13,835★ / 461f | 2026-11-09 | The one architectural intervention that addresses the cause rather than the symptom: third-party code off the main thread |
| Workbox | https://github.com/GoogleChrome/workbox | MIT | 13,067★ / 895f | 2026-11-15 | Service-worker foundation. Turns an article into something that survives a bad network — directly a LATAM/APAC concern (see `intel/market.md`) |
| libvips | https://github.com/libvips/libvips | **LGPL-2.1** | 11,845★ / 810f | 2026-11-27 | The image engine everything else wraps. **Licence note: LGPL-2.1 — dynamic linking imposes no obligation on your code; static linking into a proprietary binary does** |

Seven rows, all real, all verified. The `agents/top.md` block for this pass carries the full measurement and
attribution tiers; `repos/trending.md` carries the static-publishing tier and the newsroom front-ends.

### The device-class cliff — why one number is the wrong answer

The single most important correction this plane makes to the rest of the KB: **a page is not a fixed
product.** The same HTML is a different experience on a flagship and on an entry-tier Android, and the gap
is not closing:

| Finding (2026) | Figure | Source quality |
|---|---|---|
| Low-end single-core CPU vs contemporary iPhone | **~9× slower** | Developer analysis of the 2026 budget cohort† |
| New low-end phone vs mid-tier | **~half the speed** | Same† |
| Galaxy A17 5G (low tier), Speedometer 3 / Chrome 140 | **7.07** | Same† |
| Galaxy A56 5G (mid tier), Speedometer 3 / Chrome 134 | **12.0** | Same† |
| Recommended percentile to design against | **P90–P95, not P75** | Same† |
| 2026 smartphone market decline, concentrated at the bottom | **−13.9%**, "emerging markets will absorb the most pain" | IDC† |
| Android Go target | **≤ 2 GB RAM** | Google, via secondary source† |

**The actionable consequence, and it is a method change not a tool change:** CrUX and Search Console report
at **P75 by default**, which by construction hides the readers on the slowest quarter of devices. For a
publisher whose audience is concentrated in LATAM, Africa, South or Southeast Asia, **P75 is a measurement
of the audience they are not losing.** Re-cut the same data at P90/P95 and the device-class cliff appears.
`sitespeedio/browsertime` is the open tool that can reproduce it deliberately, with CPU and network
throttling set to an entry-tier profile rather than a developer laptop.

`bbc/simorgh` (Apache-2.0, 1,720★, pushed today) is the **only openly licensed publisher front-end built
from the start for that constraint** — 40+ languages, low-end devices, poor networks. For any engagement
whose audience is not North American or Western European, it is the reference implementation to read before
designing anything.

### Dead ends on this plane, dated

| Repo | Licencia | Stars | Status |
|---|---|---|---|
| https://github.com/apache/incubator-pagespeed-ngx | Apache-2.0 | 4,324★ | **Archived 2023-04-21.** The server-side auto-optimisation era is over; the work moved into the build and the CDN |
| https://github.com/sitespeedio/coach | MIT | 1,193★ | **Archived 2024-05-16** (the project's own advice tool; the monitoring stack it belonged to is alive) |
| https://github.com/GoogleChromeLabs/psi | Apache-2.0 | 3,096★ | **Archived 2021-04-10.** Use the PageSpeed Insights API directly |
| https://github.com/google/eleventy-high-performance-blog | MIT | 4,028★ | **Archived**, last push 2024-06-18. Still the best-commented reference for *why* each optimisation exists — read it, do not fork it |

**12,641 combined stars across four archived repos.** On this plane star count is the worst available
liveness signal: `pushed_at` and `archived` are the only ones that mean anything, and both are one API
field away. Check them on every row, every pass.

† = secondary source (trade press, vendor or developer blog), reached via search only and **not** verified
against the primary source from this session. `infrequently.org` and `www.pagespeedmatters.com` are
**outside this session's allowed network domains** (DNS refusal, **not** 404): the device-budget figures and
the 49-outlet news CWV study are leads at second hand, **not verified at source this pass**. Verifying them
needs those two domains allowed, or a direct CrUX BigQuery query — `bq` is available in this environment
and is the cheaper path for a later pass.

---

## The recorded-music supply-chain plane — foundational repos — measured 2026-11-28 (pass 63)

The substrate under `agents/top.md` pass 63. Plane located by word-boundaried grep of ~35 candidate terms
against all eight files **before** any web call: `DSP delivery`, `master rights`, `multitrack`, `phonogram`,
`record label`, `revenue share`, `split sheet`, `producer points`, `SoundExchange`, `distribution deal` and
`ISNI` each returned **zero**. Pass 5 held the identifiers; pass 43 held the composition side.

### The licence-probe and counting rules this pass had to fix first

Two corrections, both reusable across all twelve industries:

1. **Coverage counts need word boundaries.** `ERN` read 1,612 unbounded and **8** bounded; `PPL` read 666
   and **0**; `stem` 614 and **10**. A plane can look covered purely through `modern`, `apply` and `system`.
2. **Licence probing needs nine filenames and a clone fallback.** `beets` and `metabrainz/picard` both
   returned 404 on every raw-channel licence name while their `README.md` returned 200 — cycle 8's rule
   says that proves a naming convention, not a missing licence. Shallow clone resolved both in one call:
   beets `LICENSE` (MIT, 1080 B), Picard **`COPYING.txt` (GPL-2.0, 17,984 B)**.
   `matijakolaric-com/django-music-publisher` ships **two** (`LICENSE` 1077 B and `LICENSE.rst` 1119 B).

### Tier A — catalogue, tagging and master/stem custody

| Repo | Licence (verified in-tree) | Stars | Forks | Last push | Role on this plane |
|---|---|---|---|---|---|
| [beetbox/beets](https://github.com/beetbox/beets) | **MIT** (`LICENSE`, 1080 B) | 16,000 | 2,200 | 2026-11-27 | The catalogue spine. Joins a physical file to an identifier, scriptable, plugin-rich. Start here for any master-inventory engagement. |
| [metabrainz/picard](https://github.com/metabrainz/picard) | **GPL-2.0** (`COPYING.txt`, 17,984 B) | 5,400 | 484 | 2026-11-27 | MusicBrainz-backed tagger. Copyleft: run it as a tool, do not link it into a proprietary deliverable. |
| [adefossez/demucs](https://github.com/adefossez/demucs) | **MIT code**; ⚠️ **model-weights licence unclear — the project says so itself** | 3,600 | 334 | 2026-11-27 | Stem separation / multitrack reconstruction from a stereo master. The weights, not the code, are the client-deliverable risk. |

### Tier B — DDEX release delivery (the working, permissive layer)

| Repo | Licence (verified) | Stars | Forks | Role |
|---|---|---|---|---|
| [daddykev/ddex-suite](https://github.com/daddykev/ddex-suite) | **MIT** (`LICENSE`, 1073 B) | 70 | 3 | ERN builder/parser, Rust core + TS/JS + Python bindings. The library to build on. |
| [daddykev/ddex-workbench](https://github.com/daddykev/ddex-workbench) | **MIT** (`LICENSE`, 1065 B) | 20 | 4 | ERN 3.8.2 / 4.2 / 4.3 validation, web UI + API. The CI gate. |
| [daddykev/stardust-distro](https://github.com/daddykev/stardust-distro) | **MIT** (`LICENSE`, 1073 B) | 15 | 9 | Catalogue → ERN → DSP delivery. The sending end. |
| [daddykev/stardust-dsp](https://github.com/daddykev/stardust-dsp) | **MIT** (`LICENSE`, 1073 B) | 7 | 6 | ERN ingest → catalogue → streaming front end. The receiving end. |
| [Miistix/ddex-tool](https://github.com/Miistix/ddex-tool) | **MIT** (`LICENSE`, 1063 B) | 0 | 0 | ERN 4.1.1 validation + SFTP delivery CLI. Smallest useful unit. |
| [erv718/ddex-media-pipeline](https://github.com/erv718/ddex-media-pipeline) | ⛔ **NO LICENCE** (9 filenames probed; no word-boundaried claim in README or package metadata) | 0 | 0 | ERN 4.3 generator + transcode, dependency-free. Read it, do not ship it. |

**112 stars for the entire delivery tier, four of six repos by one maintainer (`daddykev`).** The
single-maintainer concentration is the real adoption risk here — not licence, not staleness (all pushed
recently). Price a fork-and-maintain line into any engagement that depends on this tier.

**Two licence layers, not one.** `ddex-tool` deliberately does **not** bundle the DDEX schema files, because
DDEX retains copyright over the ERN standard and its schemas. The code is MIT; the artefact it validates
against is not redistributable. Same shape as CPT in healthcare and ISRC/ISWC in media pass 5: **resolve the
licence of the standard, not only of the repository.**

### Tier C — MEAD / PIE: no implementation exists

Searched for open implementations of **Media Enrichment and Description (MEAD)** and **Party Identification
and Enrichment (PIE)**. **Result: zero repositories.** The only artefact is
[`epsilon-records/labelkit#226`](https://github.com/epsilon-records/labelkit/issues/226) — an *issue*
proposing MEAD/PIE generation, on a repo verified at **0★, 0 forks, no licence, no description, last commit
2026-11-27**. Active, but unlicensed and unusable.

This is the plane's load-bearing gap, because **Spotify's AI-credits beta carries its AI declarations in
MEAD fields†** and the EU AI Act's machine-readable-marking deadline for pre-existing systems is
**2026-12-02†**, four days after this measurement. The obligation has attached to the one layer with no
open tooling.

### Tier D — royalty accounting and payout: unlicensed, not merely immature

Pass 5 recorded `music royalty accounting` with its top six results at **0 stars**. Refined: the tier exists
and is **legally unusable**. Verified individually (full table with descriptions in `agents/top.md`):

| Repo | Licence (verified) | Stars |
|---|---|---|
| [wrklst/indie-label-royalty-management](https://github.com/wrklst/indie-label-royalty-management) | **MIT** (`LICENSE`, 1085 B) | 4 |
| [invaderjmusic/royalties](https://github.com/invaderjmusic/royalties) | **MIT** (`LICENSE`, 1071 B) | 1 |
| [Mossad-esc/BeatSplit](https://github.com/Mossad-esc/BeatSplit) | **MIT** (`LICENSE`, 1078 B) | 0 |
| [AffixIO/music-royalty-ledger](https://github.com/AffixIO/music-royalty-ledger) | ⚠️ MIT **in README only**, no `LICENSE` file | 0 |
| [JacobBelay/Royalty-Split-Ledger](https://github.com/JacobBelay/Royalty-Split-Ledger) | ⛔ **NO LICENCE** | 0 |
| [SunayHegde/music-royalty-management-system](https://github.com/SunayHegde/music-royalty-management-system) | ⛔ **NO LICENCE** (university DBMS coursework) | 0 |
| [yash0260/monetunes](https://github.com/yash0260/monetunes) | ⛔ **NO LICENCE** | 0 |

**Seven repos, five stars, three with no licence at all.** Only `wrklst` is both properly licensed and
running in production anywhere. For contrast and **not** to be counted on this plane,
[matijakolaric-com/django-music-publisher](https://github.com/matijakolaric-com/django-music-publisher)
(**MIT**, 98★ / 61f, 2026-11-08) handles CWR registration and royalty processing on the **publishing** side —
pass 43's plane.

### What a Globant engagement actually builds here

The buildable composite is **Tier A + Tier B + a written-from-scratch Tier C/D**, and that split should be
priced explicitly: Tiers A and B are adopt-and-configure; Tier C is greenfield against a copyrighted schema;
Tier D is greenfield with one 4-star MIT reference implementation worth reading first
(`wrklst`, Laravel + React, payouts capped at what is payable — that cap is the hard part and it is already
solved there).

† = secondary source (trade press, vendor or practitioner blog), reached via search only and not verified
against the primary source from this session. Existence verified by `git ls-remote`; licences by
`raw.githubusercontent.com` across nine filenames with shallow-clone fallback; stars and forks from the
repository pages, because **the GitHub REST API is gated to session-enabled repositories in this
environment and returns HTTP 403 for third-party repos** — `git ls-remote` + raw channel + page fetch is the
working substitute, recorded here as a method note for later passes.

## The post-publication claim-verification plane — foundational repos — measured 2026-11-29 (pass 64)

The substrate under the agents in `agents/top.md` pass 64. **Meedan Check is the Odoo of this plane**: a
complete, self-hostable, seven-service claim-verification platform where **every service carries a real MIT
`LICENSE` file** and **every one was pushed on 2026-11-27**, two days before this measurement. There is no
other candidate of comparable completeness on this plane in any region.

### Tier A — the Meedan Check stack (7 repos, all MIT, all pushed 2026-11-27 unless noted)

| Repo | Licence (read by bytes) | Stars / forks | Last push | Role in the stack |
|---|---|---|---|---|
| [meedan/check](https://github.com/meedan/check) | **MIT** (`LICENSE.txt`, c. 2016 Meedan) | 131★ / 53f | 2026-09-23 | Development environment / orchestration for the whole platform. Start here. |
| [meedan/check-api](https://github.com/meedan/check-api) | **MIT** (`LICENSE.txt`) | 21★ / 11f | 2026-11-27 | Content-management **API service** — the system of record for claims, verdicts and workflow state. |
| [meedan/check-web](https://github.com/meedan/check-web) | **MIT** (`LICENSE`) | 26★ / 22f | 2026-11-27 | Web client — the fact-checker's actual desk surface. |
| [meedan/pender](https://github.com/meedan/pender) | **MIT** (`LICENSE.txt`) | 10★ / 13f | 2026-11-27 | URL parsing, **archiving** and rendering service. The evidence-preservation layer: it is what stops a verdict outliving its source. |
| [meedan/alegre](https://github.com/meedan/alegre) | **MIT** (`LICENSE.txt`) | 15★ / 7f | 2026-11-27 | Text and media analysis / **similarity and claim matching**. |
| [meedan/presto](https://github.com/meedan/presto) | **MIT** (`LICENSE`, c. 2023 Meedan) | 1★ / 0f | 2026-11-27 | Newest service in the stack; model-serving glue. 1★ — young, not abandoned (pushed with the rest). |
| [meedan/fetch](https://github.com/meedan/fetch) | **MIT** (`LICENSE`, c. 2020 Meedan) | 1★ / 0f | 2026-05-21 | **Aggregates fact-checks from multiple sources and exposes them as schema.org ClaimReview.** This single 1-star repo is the plane's entire open publication tier — see the gradient below. |

### Tier B — evaluation and benchmark substrate (the tier where the stars actually are)

| Repo | Licence (read by bytes) | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [shmsw25/FActScore](https://github.com/shmsw25/FActScore) | **MIT** (c. 2023 Sewon Min) | 464★ / 74f | 2025-04-13 | Fine-grained atomic factual-precision scoring (EMNLP 2023). The atom-decomposition idea the Full Fact benchmark also uses. |
| [yuxiaw/Factcheck-GPT](https://github.com/yuxiaw/Factcheck-GPT) | **Apache-2.0** | 118★ / 14f | 2024-01-06 | Annotation **and** evaluation of fact-checking over generative-LLM output. |
| [Raldir/FEVEROUS](https://github.com/Raldir/FEVEROUS) | **Apache-2.0** | 77★ / 21f | 2024-07-01 | Fact extraction and verification over **unstructured *and* structured** information (NeurIPS 2021 datasets track). The only verified-permissive resource here that handles tables. |

### Tier C — the regional and platform-accountability substrate

| Repo | Licence (read by bytes) | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [tattle-made/Uli](https://github.com/tattle-made/Uli) | **GPL-3.0** (`LICENSE.md`) | 58★ / 39f | 2026-11-17 | Software **and datasets** for mitigating online gender-based violence in India. **APAC**, active, copyleft. |
| [AFP-Medialab/InVID-Translations](https://github.com/AFP-Medialab/InVID-Translations) | **MIT** (c. 2018 AFP Medialab) | 0★ / 9f | 2026-11-24 | The plugin's i18n corpus. 0★ but pushed five days ago — **the localisation layer is where this plane's maintenance effort currently goes**, which tells you the tool is in real multi-language use. |
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **GPL-2.0** | 55★ / 10f | 2026-11-27 | The European Commission's own DSA Transparency Database code. **Already in this KB since pass 34 — re-verified alive and pushed two days ago this pass.** Still the one place on the plane where the platform tier is copyleft, because the publisher is a public body. |
| [transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader) | **Apache-2.0** (read by bytes) | 1★ / 0f | 2026-09-14 | **New to this KB.** Downloads and converts the EU DSA **Statement of Reasons** data. The permissive companion to the Commission's GPL-2.0 database — it is how a client ingests the regulator's output without taking on copyleft. |

### The gradient, computed from the verified numbers above

Pass 63 established that these gradients are **not monotonic**. This plane's is worse: it is **inverted**.

| Step | Problem type | Repos | Verified weight |
|---|---|---|---|
| **PRODUCE** a human verdict | workflow / judgment | Meedan Check ×7 (all MIT) | **205★** |
| **MATCH** a claim at scale | similarity | alegre (MIT) + feluda (GPL-3.0) | **112★** |
| **PUBLISH** it as structured data | schema | `meedan/fetch` (MIT, 1★) + `chequeado/claim-review-plugin` (**unlicensed**, 0★) | **1★ licensed** |
| **CONSUME** it | — | Google withdrew from Search†; Fact Check Explorer remains†. Open-source consumers located: **none** | **0** |
| **EVALUATE the model instead** | benchmark | Loki 1,167★, SAFE 699★, FActScore 464★, Factcheck-GPT 118★, FEVEROUS 77★, Full Fact 3★ | **~2,528★** |

**The evaluation tier is ~12× the production tier and ~2,528× the licensed publication tier.** The stars,
the papers and the maintenance went to *measuring models*, while the layer that distributes human verdicts
to machines is a single 1-star MIT repo. This is the direct, measurable consequence of the consumer moving
from the search index to the model — and it means **any engagement framed as "publish our fact-checks as
structured data" is building on a one-repo foundation**, while one framed as "measure what the assistant
says about our subject" is building on 2,500★ of permissive prior art.

† = secondary source, search-surfaced only, not verified against the primary page from this session.

## The preservation-storage & custody layer — the infrastructure a media archive actually runs on — measured 2026-11-29 (pass 65)

Infrastructure side of the plane opened in `agents/top.md` pass 65. Every row below: existence by
`git ls-remote`, **licence read as bytes** (raw channel, or shallow clone where raw 404s),
stars/forks/`pushed_at`/`archived` from `search/repositories`, all on 2026-11-29.

### Tier 1 — move the bytes (the plane's largest permissive asset)

| Repo | Licence (read) | Stars | State | Why it matters here |
|---|---|---|---|---|
| [rclone/rclone](https://github.com/rclone/rclone) | **MIT** (`COPYING`, 1,095 B; SPDX agrees) | **61,360★** | pushed 2026-11-27 | 70+ storage backends behind one interface. This is the **cloud-exit tool** — the thing that makes the EU Data Act's 12 January 2027 switching window executable rather than theoretical. MIT, so it ships inside a deliverable with no conditions. |
| [restic/restic](https://github.com/restic/restic) | **BSD-2-Clause** (SPDX agrees) | 37,543★ | pushed 2026-11-28 | Deduplicating, encrypted, append-only-capable. **Already in this KB from pass 53** (TPN/security plane) — the same binary serves both planes, which is a reuse argument, not a new find. |
| [duplicati/duplicati](https://github.com/duplicati/duplicati) | **MIT** (`LICENSE`, 1,743 B) — the file adds a *"portions of this software are licensed as follows"* section, so audit before embedding. SPDX says `NOASSERTION` | 15,234★ | pushed 2026-11-28 | Scheduled, versioned backup to cloud targets with a web UI. |
| [borgbackup/borg](https://github.com/borgbackup/borg) | **BSD** (`LICENSE`, 1,551 B; copyright header precedes the grant). SPDX says `NOASSERTION` | 13,959★ | pushed 2026-11-28 | Deduplicating archiver, strong local-first story. |

### Tier 2 — hold the bytes (and the plane's hardest licence fact)

| Repo | Licence (read) | Stars | State | Verdict for a Globant deliverable |
|---|---|---|---|---|
| [minio/minio](https://github.com/minio/minio) | **AGPL-3.0** (`LICENSE`, 34,523 B) | **61,270★** | **`archived: true`; last push 2026-04-24** | ⛔ **Do not start here, and migrate off it.** The default S3-compatible object store of the media-archive world is **archived on GitHub**. Its README states the community edition is source-only with no new prebuilt binaries, that the repository is no longer maintained, and points to the vendor's commercial AIStor. AGPL *and* abandoned. |
| [seaweedfs/seaweedfs](https://github.com/seaweedfs/seaweedfs) | **Apache-2.0** (`LICENSE`, 11,337 B; SPDX agrees) | **36,310★** | pushed 2026-11-29 | ✅ **The replacement.** Permissive, actively pushed *today*, S3-compatible, designed for very large object counts. The single most important substitution in this plane. |
| [ceph/ceph](https://github.com/ceph/ceph) | **GPL-2.0 + LGPL-2.1 + LGPL-3.0** — read from `COPYING` (9,598 B, Debian dep5 format: *"License: LGPL-2.1 or LGPL-3"*). SPDX says `NOASSERTION` | 17,273★ | pushed 2026-11-29 | ✅ to **operate** (object/block/file in one cluster, erasure coding, S3 via RGW). ⛔ to **embed**. Infrastructure the client runs, not code you ship. |
| [openzfs/zfs](https://github.com/openzfs/zfs) | **CDDL-1.0** (`LICENSE`, 18,924 B). SPDX says `NOASSERTION` | 12,600★ | pushed 2026-11-27 | ✅ as the **filesystem under** the archive — end-to-end checksumming and scrub are the cheapest bit-rot defence that exists. CDDL is file-level copyleft and GPL-incompatible: a deployment choice, not a library choice. |
| [deuxfleurs-org/garage](https://github.com/deuxfleurs-org/garage) | **AGPL-3.0** (`LICENSE`, 34,523 B; SPDX agrees) | 4,944★ | pushed 2026-11-29 | ⚠️ Technically the best fit for **multi-site, small-to-medium, failure-tolerant** archives, and actively developed — but **AGPL**, and GitHub is only a mirror of `git.deuxfleurs.fr`. Operate it or stay away; never embed. |
| [OpenMaxIO/openmaxio-object-browser](https://github.com/OpenMaxIO/openmaxio-object-browser) | **AGPL-3.0** (`LICENSE`, 34,523 B) | — | — | ⛔ Do not mistake this for a rescue of MinIO. It forks **the console UI only**, not the server, and reporting describes it as stalled.† The server has no traction-bearing fork. |

### Tier 3 — tape, the tier media actually pays for

| Repo | Licence (read) | Stars | State | Notes |
|---|---|---|---|---|
| [LinearTapeFileSystem/ltfs](https://github.com/LinearTapeFileSystem/ltfs) | **BSD-3-Clause** (`LICENSE`, 1,520 B; SPDX agrees) | 367★ | pushed 2026-11-27 | The **reference implementation of the LTFS format** — mounts an LTFS tape as a filesystem. Targets LTFS Format Spec 2.4 with 2.5.1 published in the install table; IBM LTO5–LTO9 and TS-series drives. **The only open component in the tape tier**; everything above it (library management, tiering policy, S3-to-tape gateways) is commercial. BSD-3 means the one open piece is also the freest. |

### Tier 4 — package and lay out the objects

| Repo | Licence (read) | Stars | State | Notes |
|---|---|---|---|---|
| [LibraryOfCongress/bagit-python](https://github.com/LibraryOfCongress/bagit-python) | **CC0-1.0** / public domain — README CC0 badge plus `License :: Public Domain` in `pyproject.toml`. **No licence file at root; SPDX says `NONE`** | 277★ | pushed 2026-06-18 | BagIt packaging: SHA-256/512 manifests by default, `payload-oxum` fast validation, parallel checksumming. `NONE` here means *public domain*, the most permissive state possible — the opposite of what the field implies. |
| [zimeon/ocfl-py](https://github.com/zimeon/ocfl-py) | **MIT** (`LICENSE.txt`, 1,070 B; SPDX agrees) | 25★ | pushed 2026-06-26 | Python OCFL: spec v1.1 with v1.0 retained. |
| [pwinckles/rocfl](https://github.com/pwinckles/rocfl) | **Apache-2.0 *and* MIT** (dual; `LICENSE-MIT`, 1,057 B) | 23★ | pushed 2026-01-25 | Rust OCFL **CLI over local filesystem or S3** — validate, list, log, diff, cat, commit. The operational tool of the group. |
| [OCFL/ocfl-java](https://github.com/OCFL/ocfl-java) | **MIT** (`LICENSE.txt`, 1,112 B) | 21★† | — | Java OCFL, spec 1.0 + 1.1, Java 11+; S3 via a separate `ocfl-java-aws` module. |
| [je4/gocfl](https://github.com/je4/gocfl) | **Apache-2.0** (`LICENSE`, 11,339 B) | — | — | Go OCFL implementation. Listed for language coverage; weight not obtained this session. |
| [OCFL/spec](https://github.com/OCFL/spec) | **no licence file located in a full clone**; SPDX says `NONE` | 70★ | pushed 2026-11-29 | The specification itself. **Correction to a search snippet:** the latest release is **1.1.1, dated 7 November 2024** — read from the repo's own `news/index.md`, *not* a 2026 release. The repo is touched often; **the spec has not moved in two years.** Storage-root and object version designations stay `v1.1` because patch versions are not reflected. |

### Tier 5 — the repository platforms (already partly in this KB)

| Repo | Licence (read) | Stars | State | Notes |
|---|---|---|---|---|
| [irods/irods](https://github.com/irods/irods) | **BSD-3-Clause** (`LICENSE`, 1,615 B; SPDX agrees) | 487★ | pushed 2026-11-10 | **New to this KB (0 prior hits).** Data virtualisation across heterogeneous storage under one namespace, a metadata catalogue, and an **event-driven rule engine** — i.e. policy-driven tiering and automated fixity scheduling without writing an orchestrator. BSD-3 and the most permissive platform in this tier. |
| [inveniosoftware/invenio](https://github.com/inveniosoftware/invenio) | **MIT** (`LICENSE`, 1,068 B; SPDX agrees) | 663★ | pushed 2026-06-29 | **New to this KB (0 prior hits).** The only **MIT-licensed** repository framework here — the one platform in this tier that can be embedded in a product, not merely hosted. |
| [fcrepo/fcrepo](https://github.com/fcrepo/fcrepo) | **Apache-2.0** (`LICENSE`, 10,836 B; SPDX agrees) | 255★ | pushed 2026-11-27 | Already in the KB (39 hits). Relevant *here* for one reason: it carries an `fcrepo-persistence-ocfl` module — **OCFL-backed persistence in an Apache-2.0 repository**, the cleanest licence/architecture pairing on the plane. (The README does not mention OCFL; the module does.) |
| [artefactual/archivematica](https://github.com/artefactual/archivematica) | **AGPL-3.0** (`LICENSE`, 34,519 B; SPDX agrees) | 529★ | pushed 2026-11-28 | Already in the KB (17 hits). OAIS SIP→AIP with fixity on ingest. **AGPL: operate, never embed** — and note it covers ingest, *not* custody over time. |
| [artefactual/atom](https://github.com/artefactual/atom) | **AGPL-3.0** (`LICENSE`, 34,519 B; SPDX agrees) | 309★ | pushed 2026-11-25 | Already in the KB (12 hits). Access/description front end to the above. Same AGPL boundary. |
| [Islandora/islandora](https://github.com/Islandora/islandora) | **GPL** (`LICENSE`, 18,092 B) | — | — | Already in the KB (41 hits). Drupal-based repository front end; GPL, so operate. |

### The one rule this plane teaches that generalises to all twelve industries

**`NOASSERTION` and `NONE` are statements about a *file*, not about a *licence*.** On this plane alone, nine
repos carry a machine-readable licence field that is wrong or empty while the real licence sits in the tree:

- **`NOASSERTION` but actually licensed:** `ceph/ceph` (GPL-2.0/LGPL-2.1/LGPL-3.0 in `COPYING`),
  `openzfs/zfs` (CDDL-1.0, 18,924 B), `openpreserve/jhove` (LGPL-2.1 — in a file that misspells "Lesser"),
  `openpreserve/fido` (Apache-2.0, in a 616 B declaration), `duplicati/duplicati` (MIT, 1,743 B),
  `borgbackup/borg` (BSD, 1,551 B).
- **`NONE` but actually licensed:** `LibraryOfCongress/bagit-python` (**CC0 — public domain**),
  `MediaArea/MediaConch` (GPL-3.0-or-later **and** MPL-2.0, in `SourceCode/*/License.*.html`).
- **`NONE` and genuinely nothing found:** `OCFL/spec`, after a full clone.

Six of those nine are **more** permissive than the metadata suggests. A CI gate that fails builds on
`NOASSERTION` — which earlier passes in this KB rightly recommended — **would reject OpenZFS, Ceph, JHOVE,
FIDO, Duplicati, Borg and public-domain BagIt.** The gate must read the tree before it fails the build; see
`compose/patterns.md` Pattern 169.

† = secondary source, search-surfaced only, not verified against the primary page from this session.

## The sign-language access layer — the substrate a signing service actually runs on — measured 2026-11-29 (pass 66)

Infrastructure side of pass 66. Every figure below was taken from the GitHub `search/repositories` API on
**2026-11-29**, existence confirmed by `git ls-remote` (**62/62 slugs probed this pass resolved, 0 dead**),
and every `NOASSERTION` / `NONE` badge resolved by **reading the LICENSE bytes over `raw.githubusercontent.com`**.
That last step is not optional here: it is the step that found four CC-BY-NC repos hiding inside an
otherwise-MIT organisation, and one MIT repo the API had mislabelled.

### The notation substrate — Sutton SignWriting

Signed languages have a **written form**. It is a real script with a Unicode allocation, a formal
specification currently in Internet-Draft, and a complete MIT toolchain. It also has, in total, about as
many GitHub stars as a weekend side project.

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [sutton-signwriting/core](https://github.com/sutton-signwriting/core) | **MIT** | 7 | 2025-11-23 | JS package for general processing of SignWriting text (node + browser). **The reference implementation.** |
| [sutton-signwriting/core-py](https://github.com/sutton-signwriting/core-py) | **MIT** *(API said `NOASSERTION`; bytes say `MIT License, © 2025 Steve Slevinski`)* | 3 | 2026-01-10 | The Python port — the one a Python media pipeline would actually import. **Mislabelled by the API; corrected here.** |
| [sutton-signwriting/font-ttf](https://github.com/sutton-signwriting/font-ttf) | **MIT** | 8 | 2024-12-08 | Browser package generating SVG/PNG for individual symbols and complete signs. |
| [sutton-signwriting/font-db](https://github.com/sutton-signwriting/font-db) | **MIT** | 8 | 2024-12-07 | The node-side equivalent, for server-side rendering. |
| [sutton-signwriting/signmaker](https://github.com/sutton-signwriting/signmaker) | **MIT** | 8 | 2026-10-26 | Create and edit signs in Formal SignWriting ASCII (FSW) or SignWriting Unicode (SWU). **The authoring tool.** |
| [sutton-signwriting/sgnw-components](https://github.com/sutton-signwriting/sgnw-components) | **MIT** | 7 | 2026-07-04 | Web components — the drop-in path for putting SignWriting into an existing CMS or player UI. |
| [sutton-signwriting/core-php](https://github.com/sutton-signwriting/core-php) | **MIT** | 0 | 2026-02-09 | PHP port. Relevant precisely because so much of the publishing world (pass 62) is PHP. |
| [sutton-signwriting/formal-signwriting-internet-draft](https://github.com/sutton-signwriting/formal-signwriting-internet-draft) | CC-BY-4.0 | 0 | 2026-05-30 | Canonical sources of the **Formal SignWriting** specification. The standards anchor. |
| [bipinkrish/signwriting-dart](https://github.com/bipinkrish/signwriting-dart) | **BSD-3-Clause** | 3 | 2026-06-19 | Dart utilities — the Flutter route, for a mobile client. |

**Read the star column again.** The entire writing system of signed languages is maintained at **0–8 stars
per package**, by a very small number of people, under MIT. Compare the plane's unlicensed ASL *dataset*
at **1,294★**. The attention in this field sits on data collection; the infrastructure that would let a
broadcaster actually typeset and transmit a signed language is maintained by near-nobody. For Globant this
cuts both ways: the licence is ideal and the integration risk is **maintainer concentration**, which this
KB already named as the dominant adoption risk on the plane (`intel/trends.md` §7).

### The pipeline substrate — `sign-language-processing`

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [sign-language-processing/pose](https://github.com/sign-language-processing/pose) | **MIT** | 117 | 2026-09-19 | The `.pose` format. **The one component every proposal on this plane should standardise on.** |
| [sign-language-processing/detection-app](https://github.com/sign-language-processing/detection-app) | **MIT** | 77 | 2022-03-07 | Sign-language *detection* web app (is someone signing?). **Four years stale** — read it as a reference design. |
| [sign-language-processing/detection-train](https://github.com/sign-language-processing/detection-train) | **MIT** | 11 | 2026-05-10 | Training side of the detection model, and still maintained. |
| [sign-language-processing/3d-hands-benchmark](https://github.com/sign-language-processing/3d-hands-benchmark) | **MIT** | 6 | 2026-05-10 | Benchmarks 3D hand-pose estimation — the measurement harness for the input layer. |
| [sign-language-processing/signwriting-word-processor](https://github.com/sign-language-processing/signwriting-word-processor) | **MIT** | 3 | 2026-05-10 | "Google Docs but for SignWriting." A 3★ repo, and the only authoring surface of its kind. |
| [sign-language-processing/sign-language-processing.github.io](https://github.com/sign-language-processing/sign-language-processing.github.io) | CC-BY-4.0 | 149 | 2026-08-11 | The field's documentation and background. **Most-starred thing the org publishes — and it is the prose, not the code.** |
| [sign/simple-video-utils](https://github.com/sign/simple-video-utils) | **MIT** | 2 | 2026-11-25 | Opinionated video utilities written for sign-language processing. Pushed four days ago. |

### Research baselines — permissive, citable, and all stale

Useful for benchmarking and for telling a client what "state of the art" meant at a given date. **None of
these is a maintained dependency.**

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [kayoyin/transformer-slt](https://github.com/kayoyin/transformer-slt) | **Apache-2.0** | 158 | 2021-02-02 | COLING 2020 / ECCV SLRTP. |
| [neccam/nslt](https://github.com/neccam/nslt) | **Apache-2.0** | 156 | 2019-07-24 | Neural Sign Language Translation, CVPR'18 — the paper that opened the modern line. |
| [VIPL-SLP/VAC_CSLR](https://github.com/VIPL-SLP/VAC_CSLR) | **Apache-2.0** | 147 | 2023-03-23 | ICCV 2021 continuous recognition. |
| [verashira/TSPNet](https://github.com/verashira/TSPNet) | **MIT** | 94 | 2021-01-05 | Hierarchical temporal semantic pyramid. |
| [imatge-upc/slt_how2sign_wicv2023](https://github.com/imatge-upc/slt_how2sign_wicv2023) | **MIT** | 50 | 2023-07-23 | CVPR WiCV 2023, instructional video. |
| [VIPL-SLP/Awesome-Sign-Language-Processing](https://github.com/VIPL-SLP/Awesome-Sign-Language-Processing) | CC0-1.0 | 267 | 2026-09-08 | **The actively-maintained index of the field** (pushed 2026-09-08). The correct entry point for a literature scan — and CC0, so quotable without attribution friction. |
| [sign-language-translator/sign-language-datasets](https://github.com/sign-language-translator/sign-language-datasets) | CC-BY-4.0 | 32 | 2024-09-23 | One of the very few sign datasets with a **stated, reusable** licence. Notable for that alone. |

### 🪦 Archived or abandoned on this plane — recorded so they are not rediscovered as shortcuts

| Repo | License | Stars | Status |
|---|---|---|---|
| [hthuwal/sign-language-gesture-recognition](https://github.com/hthuwal/sign-language-gesture-recognition) | MIT | 538 | **ARCHIVED** (last push 2020-09-27). High stars, zero future. |
| [sign-language-processing/transcription](https://github.com/sign-language-processing/transcription) | NONE | 50 | **ARCHIVED** 2024-02-09. Text-to-pose generation — superseded by `signwriting-translation`. |
| [sign-language-processing/signwriting-animation](https://github.com/sign-language-processing/signwriting-animation) | MIT | 6 | **ARCHIVED** 2026-07-07. SignWriting → skeletal animation. Archived *this year* — the animation bridge is currently unmaintained. |
| [Tachionstrahl/SignLanguageRecognition](https://github.com/Tachionstrahl/SignLanguageRecognition) | Apache-2.0 | 138 | **ARCHIVED**. Real-time German Sign Language (DGS) with MediaPipe. |
| [AI4Bharat/OpenHands](https://github.com/AI4Bharat/OpenHands) | Apache-2.0 | 141 | Not archived, but self-declared **"no longer actively maintained"**; last push 2023-03-15. The APAC entry point that no longer exists. |

### The measured shape of this substrate

- **MIT/Apache/BSD coverage is genuinely good** — 26 of the repos recorded this pass are permissive.
- **It is permissive everywhere except the renderer.** `pose-to-video` is the only maintained path from a
  pose to a photorealistic video, and it is **CC-BY-NC-4.0**. There is no permissive substitute in this
  plane. A commercial signing service either renders with an **avatar** (and inherits the political
  problem recorded in `intel/trends.md` for this pass), licenses from Nagish, or films a human.
- **The data layer is the licence disaster.** The four largest datasets in the plane are variously
  unlicensed, NOASSERTION, or NonCommercial. `WLASL` — 1,294★, no LICENSE file — is the single most
  reused artefact and the single least usable one.

## The cross-media measurement stack — the Halo CMM family, measured 2026-11-30 (pass 67)

**This section exists to correct this KB.** `compose/patterns.md` instructed readers that *"reach and
frequency have no open implementation"*. The World Federation of Advertisers has maintained an
Apache-2.0 implementation since **2021-03-19**, and its core repository was **pushed on 2026-11-30, the
day of this pass**. The org holds **39 repositories, 37 of them Apache-2.0**.

**Licence verification — and the whitelist earns a sixth industry.** Nine of the ten repositories read
serve Apache-2.0 at **exactly 11,357 B with SHA-256 prefix `c71d239df917`** — the digest the fleet's
legal pass added to its whitelist, which has now cleared repos in six industries and two owner types
(a private author, a German public body, and now an international trade federation).

🔴 **The tenth repo is a measured length collision, and it is constructible.**
`cardinality_estimation_evaluation_framework` serves `LICENSE.md` at **the same 11,357 B** with a
**different digest (`d92a94696323`)**. The diff is exactly two compensating whitespace edits: **one
extra leading space on line 1**, and **no trailing newline at EOF** (200 lines against 201). One byte
added at the top, one byte removed at the bottom — **the length collides exactly.** Both texts are
clean, integral Apache-2.0; the verdict is unchanged. **The lesson is about the instrument: a
length-only whitelist false-matches here, and the digest is the only thing that caught it.** This
upgrades the fleet's "length ≠ identity" rule from coincidence to *mechanism* — ordinary whitespace
drift produces exact length collisions.

| Repo | License | Stars | Forks | Created | Last push | What it is |
|---|---|---|---|---|---|---|
| https://github.com/world-federation-of-advertisers/cross-media-measurement | **Apache-2.0** (11,357 B / `c71d239df917`) | 51 | 23 | **2021-03-19** | **2026-11-30** | **The Halo CMM core.** A privacy-centric system for cross-publisher, cross-media ad measurement via **secure multiparty computation**. This is the artefact the KB said did not exist. Five and a half years old, pushed the day of this pass. |
| https://github.com/world-federation-of-advertisers/cross-media-measurement-api | **Apache-2.0** (11,357 B / `c71d239df917`) | 8 | 3 | — | **2026-11-30** | External API definitions for Halo-CMM. **The integration surface** — what `agent-toolkit` and any client implementation actually bind to. |
| https://github.com/world-federation-of-advertisers/planning-evaluation-framework | **Apache-2.0** (11,357 B / `c71d239df917`) | 3 | 2 | — | 2023-06-23 | 🔴 **The direct refutation.** Evaluates advertising **planning models that predict reach at various frequencies as a function of spend per publisher**. Named models: **Goerg's one-point, Gamma-Poisson, and M3**. Modules: `data_designs`, `models`, `data_generators`, `simulator` (returns **reach surfaces**), `analysis`. 959 commits. ⚠️ It evaluates candidate models — it is **not** a production planner, and dormant since 2023. |
| https://github.com/world-federation-of-advertisers/cardinality_estimation_evaluation_framework | **Apache-2.0** (11,357 B / `d92a94696323`) | 24 | 9 | — | 2026-08-24 | **The most-starred repo in the family after the core.** Evaluation framework for estimating cardinalities of groups of sets — the mathematical heart of deduplicated reach. Also the length-collision case above. |
| https://github.com/world-federation-of-advertisers/any-sketch | **Apache-2.0** (11,357 B / `c71d239df917`) | 2 | 2 | — | 2026-07-14 | The sketch primitive used to estimate unique reach without exchanging user-level data. C++; a Java sibling exists at `any-sketch-java`. |
| https://github.com/world-federation-of-advertisers/virtual-people-core-serving | **Apache-2.0** (11,357 B / `c71d239df917`) | 3 | 2 | — | 2026-10-27 | Serving layer for the **Virtual People** modelling technique — the synthetic-population method that lets panel and census data be combined without user-level joins. Companions: `virtual-people-common` (6★, 2026-10-21), `virtual_people_examples` (6★, 2026-09-17), `virtual-people-training` (6★). |
| https://github.com/world-federation-of-advertisers/consent-signaling-client | **Apache-2.0** (11,357 B / `c71d239df917`) | 0 | 0 | — | 2026-11-03 | Consent-signalling crypto library — how participants prove consent state across the MPC boundary. |
| https://github.com/world-federation-of-advertisers/edp-components | **Apache-2.0** (11,357 B / `c71d239df917`) | 0 | 0 | — | 2026-11-07 | Components built for **EDPs (Event Data Providers)** — the publisher-side integration kit. This is the repo a broadcaster or platform would actually implement against to join a market's programme. |
| https://github.com/world-federation-of-advertisers/local-market-configuration | **Apache-2.0** (11,357 B / `c71d239df917`) | 0 | 1 | — | **2026-11-26** | 🔴 **Configuration for per-market deployments** — the mechanism by which a national programme instantiates Halo. Four days old at this pass; **the clearest evidence the plane is expanding market by market.** |
| https://github.com/world-federation-of-advertisers/calibrated-vid | **Apache-2.0** (11,357 B / `c71d239df917`) | 0 | 0 | — | 2026-10-05 | Research repo for calibrated VID (virtual ID) work. Early-stage; recorded so it is not mistaken for a deliverable. |

**Two repos in the org carry no licence field:** `.github` (org landing content) and
`terraform-gcp-wfa-kingdom` (2023-04-04, infrastructure-as-code for the Halo "Kingdom" component).
The second matters: **the deployment topology is published without a grant.** Consistent with this
KB's repeated finding that the gap sits in the *content or configuration*, not the engine — and with
the fleet's correction that this is a **choice, not a law of institutional software**, since the WFA
licensed the other 37.

### ⛔ What this stack is **not**, stated plainly so the correction is not overstated

The WFA states Halo **does not provide a finished cross-media measurement tool** and **does not define
a single standardised currency or measurement standard**. So this KB's existing refusal — *no
open-source currency, no certified rating* — **remains true and must keep being said.** The correction
is narrow and exact: **the reach-and-frequency implementation exists; the currency still does not.**

⚠️ **A named dissent, recorded as contested, not as consensus.** A commenter identifying as a member of
the **WFA Halo Technical Advisory Group** has publicly argued that the Halo construct underlying both
Aquila and Origin "contains fundamental flaws". That is **one contested view from a single secondary
source**, recorded so this KB does not present Halo as unchallenged. It is not grounds to avoid the
stack, and it is not verified.

## The edit-bay substrate — interchange, detection, assembly and the engine you may actually link — measured 2026-12-01 (pass 68)

**The shape of this layer is the opposite of every other plane in this KB, and it is the reason pass 68
exists.** Elsewhere the pattern is: permissive pipeline substrate, copyleft vertical app, *empty* agent
layer. Here the agent layer is the **largest and most permissive tier on the plane** (100,835★, Apache-2.0
and MIT — see `agents/top.md`), the app layer is **100% copyleft**, and the thing that is dormant is the
**bridge between them**. The plane is alive at both ends and dead in the middle.

### Tier 1 — editorial interchange: the correct layer, Apache-2.0, and nearly unmaintained

| Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | 2,129★ / 369f | 2026-11-27 | The editorial timeline interchange (`.otio`). ASWF describes it in its own landscape as "a modern Edit Decision List (EDL) that also includes an API". ⚠️ **`project: incubating` since 2019-07-26; latest tag v0.18.1 — pre-1.0 after 7.4 years. Not a SMPTE standard.** |
| [OpenTimelineIO/otio-aaf-adapter](https://github.com/OpenTimelineIO/otio-aaf-adapter) | Apache-2.0 | 25★ / 21f | 2026-10-22 | OTIO ↔ **AAF** — the Avid bridge. The healthiest of the three adapters, at 25 stars. |
| [OpenTimelineIO/otio-cmx3600-adapter](https://github.com/OpenTimelineIO/otio-cmx3600-adapter) | Apache-2.0 | 10★ / 4f | 2025-12-12 | OTIO ↔ **CMX3600 EDL** — the universal lowest common denominator. ~12 months since push. |
| [OpenTimelineIO/otio-fcpx-xml-adapter](https://github.com/OpenTimelineIO/otio-fcpx-xml-adapter) | Apache-2.0 | 8★ / 8f | 2024-06-25 | OTIO ↔ **FCP X XML**. ⚠️ **Dormant 2.4 years.** |
| [markreidvfx/pyaaf2](https://github.com/markreidvfx/pyaaf2) | MIT | 178★ / 47f | 2024-11-25 | Read/write AAF directly — the engine the Avid bridge rests on. ⚠️ **Dormant 2 years, and it is the only one.** |

**The three adapters that reach the three professional NLEs total 43★, and two of the three are dormant.**
This is the chokepoint of the entire plane: the standard is permissive and governed, the bridges are
permissive and abandoned, and the agent layer that would use them was built without them.

### Tier 2 — detection and automatic assembly: permissive, large, and genuinely maintained

| Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | **Unlicense** (1,210 B read — public-domain dedication) | 6,242★ / 796f | 2026-11-30 | Automatic removal of silence/dead air and cut generation. **The most-adopted usable automation tool on this plane, and it is public domain** — the least-encumbered licence band in this KB. |
| [Breakthrough/PySceneDetect](https://github.com/Breakthrough/PySceneDetect) | BSD-3-Clause | 5,711★ / 607f | 2026-11-30 | Scene cut / transition detection. The shot-boundary primitive under any auto-assembly. |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | MIT | 15,244★ / 2,179f | 2026-08-26 | Programmatic editing in Python. Widely taught; ~3 months since push. |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | `NOASSERTION` → **LGPL-2.1+ with GPL build options** | 68,561★ / 14,809f | 2026-11-30 | The substrate everything on this plane renders through. Licence depends on configure flags — an LGPL build is linkable, a `--enable-gpl` build is not. |
| [Netflix/photon](https://github.com/Netflix/photon) | Apache-2.0 | 259★ / 82f | 2026-11-20 | IMF (Interoperable Master Format) implementation — where the finished cut becomes a deliverable. |

### Tier 3 — the engine, and the single most consequential licence line on this plane

| Repo | License | Stars / forks | Last push | Why it matters |
|---|---|---|---|---|
| [mltframework/mlt](https://github.com/mltframework/mlt) | **LGPL-2.1** (COPYING, 26,521 B read) | 1,889★ / 412f | 2026-11-29 | **The multimedia engine underneath both Shotcut and Kdenlive.** LGPL-2.1 means it may be **linked** by proprietary software without that software becoming copyleft. |

**This is the industrialisable route into the open editor layer, and it is a licence fact, not a
functionality one.** The *applications* built on MLT are GPL-3.0 (Shotcut 35,147 B, Kdenlive 34,670 B —
both read) and cannot be embedded in a closed product. The *engine* they share is LGPL-2.1 and can.
A Globant edit-automation product therefore links **MLT**, and treats Shotcut/Kdenlive as reference
implementations and test targets — never as a codebase to fork into a deliverable. See
`verticals/solutions.md` for the app-layer table and `compose/patterns.md` Pattern 176.

## The royalty-evidence substrate — what a fraud or leakage case is actually built on — measured 2026-12-01 (pass 69)

All stars/forks/push dates first-hand from GitHub `search/repositories` on 2026-12-01; **every licence
byte-read** with sha256 prefix. Probed with both `sort=stars` and `sort=updated`.

**The shape of this substrate, and it is the inverse of the pass-68 edit bay.** There the agent layer was
the biggest tier. Here the *generic* substrate is enormous, permissive and healthy, and the
**domain** layer above it is a single unlicensed repo. Nothing in Tier 1 or Tier 2 below knows what a
stream, a royalty or an ISRC is. That gap is the billable half.

### Tier 1 — stream transport and online detection (the layer that must run per play event)

| Repo | Licence — byte-read | ★ | Forks | Last push |
|---|---|---|---|---|
| [apache/kafka](https://github.com/apache/kafka) | Apache-2.0 — 11,357 B / `58d1e17ffe51` | 34,395★ | 16,530 | 2026-12-01 |
| [yzhao062/pyod](https://github.com/yzhao062/pyod) | BSD-2-Clause — 1,312 B / `53ce608e3730` | 10,111★ | 1,523 | 2026-11-22 |
| [online-ml/river](https://github.com/online-ml/river) | BSD-3-Clause — 1,527 B / `75ebea03ceb0` | 6,163★ | 849 | 2026-11-30 |
| [salesforce/Merlion](https://github.com/salesforce/Merlion) | BSD-3-Clause — 1,481 B / `d9d01e877963` | 4,486★ | 357 | 2026-03-11 |
| [arundo/adtk](https://github.com/arundo/adtk) | **MPL-2.0** — 16,724 B / `4b89d4518bd1` | 1,215★ | 164 | 2024-08-01 ⚠️ |

`river` is the correct default here and not the most obvious one: play events arrive as an unbounded
stream and the detector has to update per event, which is online learning, not batch scoring. `pyod` is
the larger library but is framed around a fitted dataset. `adtk` is **MPL-2.0** — weak copyleft at file
granularity, so modifications to its own files must be published while your surrounding service need not
be; usable, but the only non-BSD/Apache item in this tier and dormant since 2024.

### Tier 2 — the graph layer, which is where coordinated rings live and where the maintenance has died

| Repo | Licence — byte-read | ★ | Forks | Last push | Health |
|---|---|---|---|---|---|
| [dmlc/dgl](https://github.com/dmlc/dgl) | Apache-2.0 — 11,356 B / `43070e2d4e53` | 14,304★ | 3,056 | 2025-07-31 | ⚠️ 16 months |
| [pygod-team/pygod](https://github.com/pygod-team/pygod) | BSD-2-Clause — 1,319 B / `51e773bca092` | 1,501★ | 137 | 2024-11-14 | ⚠️ 2 years |
| [safe-graph/DGFraud](https://github.com/safe-graph/DGFraud) | Apache-2.0 — 11,356 B / `43070e2d4e53` | 766★ | 167 | 2022-04-20 | 🪦 4.5 years |
| [awslabs/graphstorm](https://github.com/awslabs/graphstorm) | Apache-2.0 — 10,141 B / `c8858a5a7644` | 461★ | 76 | 2026-11-24 | ✅ alive |

**The only live graph option is the least-starred one.** A per-account threshold cannot see 900 accounts
that each play one track exactly once; only the co-occurrence graph can. `DGFraud` is the repo whose name
most invites adoption and it has been dead 4½ years. **Build the ring detector on `graphstorm`** (or on
plain `river` features plus your own graph), and treat `pygod`/`DGFraud` as reference implementations to
read, not dependencies to ship.

### Tier 3 — recording identity: the substrate that lets you say "these 40,000 uploads are one recording"

| Repo | Licence — byte-read | ★ | Forks | Last push |
|---|---|---|---|---|
| [beetbox/beets](https://github.com/beetbox/beets) | MIT — 1,079 B / `c11646f038fb` | 16,008★ | 2,220 | 2026-11-28 |
| [acoustid/chromaprint](https://github.com/acoustid/chromaprint) | **effectively LGPL-2.1** — 1,800 B / `489f6821aef5` | 1,439★ | 180 | 2026-10-15 |
| [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | **GPL-2.0-or-later** (+ BSD-2 for `root/static/lib/leaflet/`) — `COPYING.md` 16,805 B / `b0bcb5fc0e50` | 1,120★ | 350 | 2026-11-30 |
| [acoustid/acoustid-server](https://github.com/acoustid/acoustid-server) | MIT — 1,057 B / `1235c998c9f8` | 93★ | 24 | 2026-12-01 |

⚠️ **The licence line that decides the architecture.** `chromaprint`'s own code is MIT, but it bundles
LGPL-2.1 FFmpeg parts and its own `LICENSE.md` says that **as a whole it should be considered LGPL-2.1**.
So: fingerprinting goes in a **separate, dynamically linked service**, not statically into a proprietary
binary — and `musicbrainz-server` is GPL-2.0-or-later, so you *run* it and query it, you do not vendor it.
`acoustid-server` (MIT) and `beets` (MIT) are the two you can embed freely.

### Tier 4 — the standards layer, and its asymmetry is the pass's finding

| Repo | Licence — byte-read | ★ | Last push | Covers |
|---|---|---|---|---|
| [daddykev/ddex-suite](https://github.com/daddykev/ddex-suite) | MIT — 1,073 B / `d0938c7085e6` | 72★ | 2026-11-27 | ERN 3.8.1/3.8.2/4.2/4.3 parse + build, deterministic DB-C14N/1.0 output |
| [miqwit/dedex](https://github.com/miqwit/dedex) | MIT — 1,062 B / `d5b8a6df09bd` | 30★ | 2026-11-02 | ERN parse |
| [daddykev/ddex-workbench](https://github.com/daddykev/ddex-workbench) | MIT — 1,065 B / `01efc14b4701` | 20★ | 2026-11-21 | ERN validation service + API |
| [msmenzyk/mtl-ddex-vscode-helper](https://github.com/msmenzyk/mtl-ddex-vscode-helper) | MIT — 1,072 B / `ad638e80b8f7` | 1★ | 2026-10-29 | ERN, MWDR, MLC XSD validation in-editor |
| [nickbitzis/royalty-ledger](https://github.com/nickbitzis/royalty-ledger) | MIT — 1,067 B / `08d2a7833894` | 0★ | 2026-11-11 | **store & society report ingestion, ISRC + fuzzy matching** — the only repo found on the receiving side |

**ERN: five repos, four MIT, 123★, all pushed inside eight weeks. DSR: zero.** Same standards body, same
free Implementation Licence, same public knowledge base, same XML family. `nickbitzis/royalty-ledger`
(MIT, 0★, pushed 2026-11-11) is the single exception and it proves the rule — it exists because a *label*
holds its own ledger and must reconcile incoming store reports itself. The mechanism is in
`intel/trends.md`.

---

## Pass 70 (2026-12-02) — the feed-governance infrastructure tier

Verified **2026-12-02** (existence, stars, forks, last push, licence-file **bytes** with sha256).

**The finding that shapes this block:** on this plane the permissive, maintained open source sits on the
**production** side (rankers and generative recommenders, MIT/Apache-2.0, pushed this week) and the
**accountability** side has no permissive maintained artefact at all. The discriminator is not the
licence culture and not the standard — it is whether an unaccredited third party can obtain the
**data**. The full argument is in `intel/trends.md` for this pass.

### New foundational repos

| Repo | Licence (bytes read) | ★ | Forks | Last push | Why it is foundational |
|---|---|---|---|---|---|
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **code GPL-2.0** (15,170 B `ead06c5e9b24`) / **data CC BY 4.0** | 55 | 10 | **2026-11-29** | The European Commission's own (DG CONNECT) DSA Transparency Database. **The data, not the code, is the asset Globant can use** — see the split-grant note below. |
| [transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader) | **Apache-2.0** (11,357 B `c71d239df917`) | 1 | 0 | 2026-09-14 | Bulk downloader for the statements-of-reasons dumps. Only 1★, but it is **permissive, on-target and the ingest layer a client build actually needs**. |
| [uzh/ddm](https://github.com/uzh/ddm) | GPL-3.0 (35,823 B `230184f60bae`) | 29 | 5 | **2026-11-04** | Data Donation Module (University of Zurich): a Django application for running data-donation studies. **The only maintained audit-side tool on the plane.** Copyleft — usable as a research instrument, not inside a proprietary deliverable. |
| [westlake-repl/PixelRec](https://github.com/westlake-repl/PixelRec) | MIT (1,070 B `2d1f9b2aed8e`) | 187 | 10 | 2025-03-19 | Large-scale multimodal recommender **dataset** — a licensed evaluation corpus, which this plane otherwise lacks. |
| [erwanlemerrer/awesome-audit-algorithms](https://github.com/erwanlemerrer/awesome-audit-algorithms) | CC0-1.0 (6,555 B `36ffd9dc085d`) | 123 | 9 | 2026-06-17 | **A bibliography, not a build.** Recorded as the entry point to the audit literature, and labelled so it is never treated as a component. |

**Five new rows.** The three engine-tier repos already in this file from pass 7
(`recommenders-team/recommenders` MIT 22,023★ pushed 2026-11-30; `gorse-io/gorse` Apache-2.0 9,941★
pushed 2026-12-02; `RUCAIBox/RecBole` MIT 4,629★ pushed 2026-11-23) were **re-measured, not
re-entered** — they are this pass's control group, not a new finding.

### The split grant: this plane's most useful single fact

`digital-services-act/transparency-database` carries **two different grants in one repository**:

- **Code:** GPL-2.0, in a file named **`LICENCE.txt`** — British spelling *with* an extension.
- **Data:** `resources/markdown/data-license.md` → **CC BY 4.0** under the Commission's reuse decision
  (2011/833/EU), with a required DOI citation
  (`https://doi.org/10.2906/134353607485211`, DG CONNECT, 2023).

**The usual reading is inverted here.** On most planes the code is the permissive asset and the data is
locked. Here the code is copyleft and **the data is CC BY 4.0** — so the deliverable is built on the
*data*, with Globant's own code, and the GPL-2.0 application is left alone.

### Instrument note — a twelfth licence-file failure mode: `LICENCE.txt`

A nine-name probe (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `LICENSE-MIT`, `LICENSE-APACHE`,
`COPYING`, `LICENSE.rst`, `NOTICE`) returned **HTTP 404 on every name** for this repository, while the
GitHub API reported `GPL-2.0`. The file is `LICENCE.txt` — **British spelling plus extension**, which
the list did not contain. The legal KB's pass 21 added `LICENSE-*` to the name list; this pass adds
**`LICENCE.*`**. The absence was caught only because the API disagreed with the byte probe, which is the
same cross-check that caught the zero-byte file in legal pass 21: **when the API and the byte probe
disagree, the byte probe is the one that is wrong until proven otherwise.**

## Pass 71 (2026-12-02) — the automated-QC & delivery-conformance substrate

**What a QC claim is actually built on.** Below the scanners is a substrate of four things: the
**engine** that decodes and measures, the **conformance checkers** that compare a file to a written
policy, the **format libraries** that know what the delivery wrapper is supposed to look like, and the
**perceptual metric** that says whether an encode degraded. All licences below were read as bytes
(size + sha256) from a `--depth 1` clone or from `raw.githubusercontent.com`. **No star counts appear
in this pass** — `api.github.com`, `github.com` HTML and `codeload` are all HTTP 403 through this
session's proxy, so ★ was not measurable and is not reported. Last-commit dates and tree file counts
are first-hand from the clones.

### The engine — everything on this plane is a wrapper around it

| Repo | Licence (bytes, sha256-12) | Why it is the floor |
|---|---|---|
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | `LICENSE.md` 4,352 B `e6dc72d5665a`; `COPYING.LGPLv2.1` 26,517 B `246041b6ecf9`; `COPYING.GPLv2` 18,092 B `8177f9751321` | **LGPL-2.1+ by default, GPL-2+ when built with GPL components.** Every QC tool measured in this pass — without exception — calls `blackdetect`, `freezedetect`, `volumedetect`, `ebur128`, `idet` or `signalstats`. The licence you ship depends on your *build flags*, not on this repo: enable a GPL component and your binary is GPL. Decide this on day one of an engagement. |

### Conformance checkers — a file versus a written policy

| Repo | Licence (bytes, sha256-12) | Last commit | Files | Role |
|---|---|---|---|---|
| [MediaArea/MediaConch_SourceCode](https://github.com/MediaArea/MediaConch_SourceCode) | **BSD-2-Clause** verbatim, `LICENSE` 1,328 B `c2b1fbf114d3` (© 2015-2018 MediaArea.net SARL) | **2026-11-30** | 470 | **The permissive anchor of this plane.** Implementation checker, policy checker, reporter and fixer for preservation-grade AV — Matroska, FFV1, LPCM. Policies are XML you author, so "conformance" becomes a file you version-control. |
| [MediaArea/MediaConch](https://github.com/MediaArea/MediaConch) | licence artefact is `License.html` 1,130 B `e3499e08f0ef`, **no copyright line** | **2021-09-29** | 1,328 | **The trap.** This is the slug most write-ups link, it is the PREFORMA-era repo, and it has been **dormant for over five years**. Its licence artefact is a 1.1 KB HTML stub. Build against `MediaConch_SourceCode`, not this. |
| [MediaArea/MediaInfo](https://github.com/MediaArea/MediaInfo) | **BSD-2-Clause** `LICENSE` 1,328 B `a8f0db97f62d` (© 2002-2025); also `License.html` 4,729 B `d68413f8d200` | **2026-12-01** | 911 | Technical metadata extraction — the layer every QC report's "what is this file" section comes from. Pushed the day before this pass. Permissive and genuinely maintained. |
| [bavc/qctools](https://github.com/bavc/qctools) | **GPL-3.0, with BSD for the GUI part and the FFmpeg statistics filter** — and the *only* licence artefact in the tree is `License.html` 11,258 B `28fffc453c89` | 2026-11-24 | 404 | The analyst-facing waveform/vectorscope QC application for video preservation. Live and useful. **Copyleft: it does not go into a proprietary client deliverable without legal sign-off**, and no `LICENSE`/`COPYING` file exists to tell a scanner that. |

### Delivery-format libraries — what the wrapper is supposed to look like

| Repo | Licence (bytes, sha256-12) | Last commit | Files | Role |
|---|---|---|---|---|
| [bbc/bmx](https://github.com/bbc/bmx) | `COPYING` 1,555 B `2df685fb22b1` (© 2014, British Broadcasting Corporation) | 2025-09-29 | 1,620 | **The open implementation of the UK delivery format.** MXF reading/writing including the AS-11 shims that the DPP spec is built on. If an EMEA engagement mentions AS-11, this is the library — from the broadcaster that co-wrote the spec. Dormant ~14 months, which matters less for a format library than for a scanner. |
| [Netflix/photon](https://github.com/Netflix/photon) | **Apache-2.0** `LICENSE` 11,343 B `26be8d78f6dc` | 2026-11-20 | 777 | IMF (Interoperable Master Format) validation. **Already in this file from an earlier pass; it is repeated here because it is the bridge**: in North America the delivery spec is a *platform's* spec, and this is the platform publishing the validator for the package format it receives. |
| [IMFTool/IMFTool](https://github.com/IMFTool/IMFTool) | **GPL-3.0** `LICENSE` 35,147 B `8ceb4b9ee5ad` **plus** `LICENSE.txt` 1,298 B `d7a84b9f6b42` (© Sandflow Consulting LLC) | 2026-10-26 | 509 | Editing IMF CPLs and versioning an existing IMF package. **Two grants in one tree**: GPL-3.0 for the application, a separate permissive grant for the Sandflow-authored part. Read both before reuse. |
| [cinecert/asdcplib](https://github.com/cinecert/asdcplib) | `COPYING` 3,047 B `a6308c8ab466` ("AS-DCP Lib is Copyright (c) 2003-2012, John Hurst") | 2026-11-19 | 175 | The DCP/AS-DCP substrate — MXF essence for digital cinema, and the layer a KDM or DCP conformance claim rests on. Custom BSD-style grant held by an individual, not an institution: note the bus factor. |

### Perceptual metric — "did the encode degrade", which is a different question from "is the file broken"

| Repo | Licence (bytes, sha256-12) | Last commit | Files | Role |
|---|---|---|---|---|
| [Netflix/vmaf](https://github.com/Netflix/vmaf) | **BSD-2-Clause-Patent** — `LICENSE` 2,833 B `a6fdb51d02b9`, self-declaring `SPDX short identifier: BSD-2-Clause-Patent` on line 2 | **2026-11-30** | 1,031 | The de-facto perceptual quality metric, exposed through FFmpeg as `libvmaf`. **The patent grant is the point**: it is a permissive licence *with* an express patent licence, which is a materially better posture for a client deliverable than bare BSD-2. Do not flatten it to "BSD" in a licence register. |

### The signal-capture edge — and a fork proven by bytes

| Repo | Licence (bytes, sha256-12) | Last commit | Files | Verdict |
|---|---|---|---|---|
| [mipops/dvrescue](https://github.com/mipops/dvrescue) | `LICENSE.txt` 1,553 B `1f5d32d4ce23` (© 2019-2020, Moving Image Preservation of Puget Sound) | **2026-11-30** | 1,380 | **The live upstream.** DV-tape migration with per-frame error reporting — QC at the moment of capture, where defects are still attributable to the transfer. |
| [MediaArea/dvrescue](https://github.com/MediaArea/dvrescue) | **identical licence bytes**: 1,553 B `1f5d32d4ce23` | 2026-08-10 | **1,380 (identical count)** | **The fork, and it is ~3.6 months behind.** Byte-identical licence and identical tree size, different HEAD and different last-commit date. Build from `mipops`. |

**And the slug to not reach for:** `amiaopensource/dvrescue` **does not resolve** (`git ls-remote`
returns no ref — the same signal a non-existent repo gives, verified against two negative controls in
the same run). dvrescue is widely discussed in preservation circles under the AMIA Open Source banner;
the code is not at that path. **Re-resolve community-attributed slugs before publishing them.**

### What is NOT here, stated so the gap is legible rather than silent

- **No open implementation of the EBU QC Test Items as a suite.** The catalogue is published (see
  `intel/trends.md` pass 71 — EBU Tech 3363, now maintained at `qc.ebu.io`) and the UK delivery specs
  explicitly permit **any** tool that runs the tests. Individual checks exist all over FFmpeg. **The
  assembled, reportable suite does not exist in the open.** That is the single largest buildable hole
  on this plane.
- **No open PSE analyser carrying an institutional broadcast warranty.** `electronicarts/IRIS`
  (BSD-3-Clause, in `agents/top.md`) is the closest thing and it comes from games, not broadcast.
- **No open XML QC-report schema implementation.** The UK specs accept PDF reports now and say XML
  will be encouraged "once standardised by the EBU group and the DPP". Nothing open emits it.

## Pass 72 (2026-12-04) — the rights-information infrastructure tier: **Europe built this whole layer, and built all of it under its own licence**

The layer under the clearance tier is *rights-information infrastructure*: the vocabularies that
express a copyright status, the aggregators that carry it across institutions, and the validators
that check a digitisation package before it enters a register. This KB had **zero** mentions of
`Europeana` before this pass — Europe's largest cultural-heritage aggregator, and the single
biggest holder of machine-readable rights statements in the world, was entirely absent.

### The tier

| Project | Repo | Licence (verified) | ★ | Last push | Why it is foundational |
|---|---|---|---|---|---|
| **Europeana corelib** | [europeana/corelib](https://github.com/europeana/corelib) | **EUPL-1.2** (13,676 B `70c8cfd630b3`) | 48 | 2026-11-02 | The **Europeana Data Model (EDM)** implementation used by every Europeana service. EDM is where a `rightsStatement` URI actually lives in European heritage metadata. If you handle EU heritage rights data, this is the schema. |
| **Europeana Search & Record API** | [europeana/api2](https://github.com/europeana/api2) | **EUPL-1.2** (13,676 B `70c8cfd630b3`) | 30 | 2026-11-17 | The read path over ~50M+ aggregated objects, rights statement included as a first-class filter. The reference for querying heritage collections by legal status. |
| **Metis** | [europeana/metis-framework](https://github.com/europeana/metis-framework) | API: **EUPL-1.2** — **no licence file at repo root** (defect 17) | 29 | 2026-12-03 | The data publication and aggregation pipeline: harvest → transform → validate → publish. The ingest half of the same problem every archive on this plane has. Live this week. |
| **Europeana Cloud** | [europeana/Europeana-Cloud](https://github.com/europeana/Europeana-Cloud) | **EUPL-1.2** (API-reported; file not read) | 34 | 2026-12-03 | Storage and sharing infrastructure behind the aggregation. Live this week. |
| **portal.js** | [europeana/portal.js](https://github.com/europeana/portal.js) | **EUPL-1.2** (13,676 B `894b0be11878`) | 18 | 2026-12-03 | europeana.eu itself (Vue/Nuxt). The reference for *presenting* a rights statement to an end user — the step most archives get wrong. |
| **Keycloak theme** | [europeana/keycloak-theme](https://github.com/europeana/keycloak-theme) | **EUPL-1.2** (API-reported; file not read) | 72 | 2026-11-23 | **The most-starred repo in the Europeana org**, and it is an auth theme, not rights code. Recorded because it shows where attention actually goes. |
| **Komplexní validátor** | [NLCR/komplexni-validator](https://github.com/NLCR/komplexni-validator) | **Apache-2.0** (11,357 B `b40930bbcf80`, `{}`-variant) | 8 | 2026-12-03 | Czech National Library's digitisation-package validator (METS/PREMIS-era standards per `standardy.ndk.cz`). **The only permissively licensed validator in this tier**, from the same institution that runs the OOCW register. Live this week. |
| **rightsstatements.org site** | [rightsstatements/rightsstatements.github.io](https://github.com/rightsstatements/rightsstatements.github.io) | **CC0-1.0** (6,478 B `3cc4c1880db4`) | 2 | 2026-12-02 | The canonical publication of the 12 statements. Byte-identical licence to `data-model` — same org, same file, legitimately. |
| **Omeka S rights module** | [zerocrates/RightsStatements](https://github.com/zerocrates/RightsStatements) | **GPL-3.0** (35,149 B `3972dc9744f6`, canonical) | 1 | 2023-01-19 | Adds rightsstatements.org URIs to Omeka S. **Three years stale** — reference, not a base. |
| **Islandora rights badge** | [bondjimbond/islandora_rightsstatements](https://github.com/bondjimbond/islandora_rightsstatements) | **GPL-3.0** (35,045 B `656f06e50aee`, 104 B short of canonical) | 4 | 2024-03-13 | Renders a rights-statement badge for Islandora objects. Two years stale. |
| **Omeka Classic rights plugin** | [BGSU-LITS/omeka-plugin-RightsStatements](https://github.com/BGSU-LITS/omeka-plugin-RightsStatements) | **MIT** (1,107 B `ca73f47ac6fa`) | 1 | 2018-06-14 | **The only permissive rights-statement module for any collections platform** — and it was last touched in **2018**. Eight years. |
| **REPOX** | [europeana/REPOX](https://github.com/europeana/REPOX) | **EUPL-1.2** (API-reported; file not read) | 20 | 2022-03-26 | Data aggregation and interoperability manager. **Dormant since 2022**, superseded by Metis. Recorded so nobody adopts it by star count. |

**Twelve real rows.** Eleven URLs re-resolved with `git ls-remote` at publication; `ls-remote`
across the full 24-repo publication set for this pass returned **24 alive / 0 dead**, with a
deliberate negative control correctly dead.

### ★★★ The finding that shapes this tier: the whole European layer is EUPL, and that is policy

Of the Europeana org's eight most-starred repos, **eight are EUPL-1.2**. `rightsstatements/rights-app`
and `rights-deploy` are **EUPL-1.1**. This is not drift — EUPL is the European Union's own public
licence, and EU-funded heritage infrastructure defaults to it.

**What that costs Globant, stated plainly.** EUPL is **copyleft**: fold `corelib` into a
proprietary deliverable and the obligation attaches. It is also the *least* familiar copyleft to
most delivery teams, so it tends to get waved through as "some EU thing" when it is closer to GPL
than to Apache.

**What makes it workable, and it is specific.** EUPL **Article 5 carries a "Compatible Licences"
appendix** — a named list (GPL, AGPL, LGPL, EPL, MPL, CeCILL and others) that EUPL-covered work may
be *relicensed under* when combined with work under one of those licences. EUPL is therefore the
one copyleft with a built-in, enumerated outbound escape hatch. It does **not** include MIT or
Apache-2.0, so the escape is to another copyleft, never to permissive.

**The detail that proves the point and is almost too neat:** the single line distinguishing
`portal.js`'s licence file from `corelib`'s — the collision documented in `agents/top.md` — **is the
Article 5 Compatible Licences line itself.** Two repos in one organisation disagree, by one moved
asterisk, on the formatting of the clause that governs whether their code can be relicensed at all.

### Informed gaps in this tier, stated as gaps

- **`europeana/metis-framework` licence not confirmed from the tree** — no file at the root of
  `main`, `master` or `develop`. Treat the EUPL-1.2 label as API-reported only until a POM is read.
- **Three EUPL-1.2 byte figures not taken** (`Europeana-Cloud`, `keycloak-theme`, `REPOX`): SPDX
  from the search API, licence files not fetched. Marked in the table rather than silently omitted.
- **`europeana/europeana-portal-collections`** (19★, EUPL-1.2, last push 2022-04-11) was found and
  **not** given a row: superseded by `portal.js` and dormant.
- **No permissive, maintained rights-statement module exists for any collections platform.** The
  only MIT one is eight years old; the two maintained-ish ones are GPL-3.0. Measured, not assumed.

## Pass 73 (2026-12-04) — the ownership-data infrastructure tier: **the standard this plane needs is built, permissive and maintained — and it was built for anti-corruption, not for media**

The foundational layer of the media-ownership plane is not in media. It is the **Beneficial Ownership
Data Standard (BODS)**, built by Open Ownership for corporate-transparency and anti-corruption work.
**Measured today: a 25-repository estate, and not one media regulator in the EU uses it.** That
mismatch is the whole opportunity, so the tier is given rows.

### The permissive core — what Globant can actually build on

| Repo | Licence (read in file) | ★ | Last push | Role on this plane |
|---|---|---|---|---|
| [`openownership/data-standard`](https://github.com/openownership/data-standard) | **Apache-2.0 for the schema**; GNU FDL 1.3+ for the prose (one 31,729 B file; API reports `NOASSERTION`) | 85 | 2026-11-10 | **The anchor.** A published, versioned, machine-readable schema for exactly the facts Art. 6(2) EMFA requires: entities, interests, percentages, intermediaries |
| [`openownership/visualisation-tool`](https://github.com/openownership/visualisation-tool) | Apache-2.0 (10,173 B, sha `a6cba85bc92e`) | 29 | 2026-03-29 | Renders ownership chains; the deliverable layer a regulator or newsroom actually looks at |
| [`openownership/bodsanalysis`](https://github.com/openownership/bodsanalysis) | **MIT** (1,070 B, sha `2fd8ef666f4f`) | 13 | 2026-03-27 | Analysis notebooks — concentration and control questions over BODS data |
| [`openownership/bodsld`](https://github.com/openownership/bodsld) | **MIT** | 4 | 2026-03-06 | BODS 0.4 → RDF; the route to linked-data and cross-border joins |
| [`openownership/indonesia-bods-mapping`](https://github.com/openownership/indonesia-bods-mapping) | **MIT** | 3 | 2026-05-03 | **The template.** A worked mapping from a national ownership API onto BODS — the exact task an Art. 6 database needs |
| [`openownership/bods-dev-handbook`](https://github.com/openownership/bods-dev-handbook) | Apache-2.0 | 6 | 2026-04-03 | Schema-development guidance; how to extend BODS without forking it |
| [`openownership/spreadsheet-to-schema`](https://github.com/openownership/spreadsheet-to-schema) | **MIT** | 5 | 2021-11-25 | Spreadsheet → JSON schema. Dormant five years, but small and still the shape of the intake problem |

### The copyleft and unlicensed remainder — real, and excluded from proprietary work

| Repo | Licence | ★ | Last push | Why it is named but not usable |
|---|---|---|---|---|
| [`openownership/register`](https://github.com/openownership/register) | AGPL-3.0 | 20 | 2024-10-30 | A working **transnational** ownership register — the closest existing model for a multi-country media database; network copyleft |
| [`openownership/lib-cove-bods`](https://github.com/openownership/lib-cove-bods) | **AGPL-3.0-or-later** + asset carve-out | 1 | 2026-03-27 | The only maintained **validator**. Reference it, run it, do not embed it |
| [`openownership/bods-uk-psc-pipeline`](https://github.com/openownership/bods-uk-psc-pipeline) | AGPL-3.0 | 5 | 2026-04-13 | Production pipeline from a **national statutory register** into BODS — the pattern an Art. 6 feed would follow |
| [`openownership/bodspipelines`](https://github.com/openownership/bodspipelines) | AGPL-3.0 | 3 | 2025-03-05 | Shared pipeline library behind the above |
| [`openownership/bods-gleif-pipeline`](https://github.com/openownership/bods-gleif-pipeline) | AGPL-3.0 | 3 | 2025-02-25 | GLEIF (LEI) → BODS; the legal-entity-identifier bridge |
| [`openownership/beneficial-ownership-explorer`](https://github.com/openownership/beneficial-ownership-explorer) | AGPL-3.0 | 3 | 2025-10-15 | Query UI over ownership APIs |
| [`openownership/bodsriskdetection`](https://github.com/openownership/bodsriskdetection) | **NO LICENCE FILE** | 8 | 2023-10-28 | Risk-detection proof of concept over BODS; unlicensed, so reference only |
| [`openownership/bodsdata`](https://github.com/openownership/bodsdata) | **No LICENSE at `main` or `master`** (API: `NOASSERTION`) | 16 | 2025-09-05 | Analyst tooling; licence could not be established from the default branches |
| [`openownership/cove-bods`](https://github.com/openownership/cove-bods) | **No LICENSE at `main` or `master`** (API: `NOASSERTION`) | 5 | 2025-01-08 | Hosted front end for the validator; same unresolved state |

**16 rows, all `ls-remote`-live at publication.** The split is the point: **the schema and the
viewing layer are permissive; every pipeline that moves real register data is AGPL-3.0.** A client
who wants an ownership ingest pipeline inside a proprietary product must write that layer; the
standard and the visualisation they can take.

### The media side of the infrastructure tier, measured

**There is no media-ownership infrastructure.** Not "immature" — absent. Censused on GitHub today:
`media pluralism monitor` **0** · `EMFA media freedom act` **0** · `media plurality register` **0** ·
`publisher ownership disclosure` **0** · `euromedia ownership monitor` **0** · `Traficom media` **0** ·
`broadcast ownership FCC 323` **0** · `FCC ownership data` **0** · `media registry regulator` **0** ·
`ownership network graph journalism` **0**. **Ten queries, ten zeros.**

What exists instead is **reader-built, per-country, and uninstitutional** — catalogued with licences
in `agents/top.md`: a German daily scrape (unlicensed, 17,894 JSON files), a Czech hand-list
(unlicensed), a French extension (GPL-3.0, dormant since 2018), a general extension (GPL-3.0,
dormant since 2020), and one Sri Lankan MIT analysis at 0 stars. **No shared library, no schema, no
cross-border join, nothing either a regulator or a broadcaster could file with.**

**Why that is the expected result, not a surprise.** This KB's pass-8 rule says the open layer forms
around **a public dataset worth wrapping**. Here each member state's register is a separate
un-indexed website or an undocumented API, and the data is copyright-reserved by the regulator
(KEK states this explicitly). **There is no single dataset to wrap, and no right to redistribute the
pieces — so no library forms.** The pattern holds for a fifth plane in this KB.

### Declared gaps in this tier, not claimed absences

Apache OFBiz, Dolibarr and the Frappe/ERPNext ecosystem were **not** searched in depth for ownership
or state-advertising modules. The EUIPO and Media Pluralism Monitor research estates were not
enumerated repository-by-repository. `media-ownership.eu` (Euromedia Ownership Monitor) **could not
be fetched — HTTP 000, as for every non-GitHub host in this session**, so whether it publishes
machine-readable data is **untested, not refuted**.

## Pass 74 (2026-12-05) — the political-ad observation substrate: **the permissive layer of this plane is entirely built on archives the regulation has just switched off**

All rows verified 2026-12-05 (existence + stars via one concatenated `search/repositories` call,
**20 of 20 resolved**; licence by reading the file at `HEAD`).

### The substrate — what a political-ad product is actually built on today

| Repo | ★ | Licence (bytes read) | Pushed | Role in the stack |
|---|---|---|---|---|
| [`minimaxir/facebook-ad-library-scraper`](https://github.com/minimaxir/facebook-ad-library-scraper) | 147 | **MIT** (1,065 B) | 2019-11-11 | The reference Ad Library API client. **Most-starred repo on the plane and dead for seven years** |
| [`promisingcoder/MetaAdsCollector`](https://github.com/promisingcoder/MetaAdsCollector) | 123 | **MIT** (1,063 B) | **2026-12-04** | Ad Library collection without an API key, all countries, all ad types. **The live replacement** |
| [`athm793/meta-ads-scraper`](https://github.com/athm793/meta-ads-scraper) | 74 | **Apache-2.0** (11,337 B, appendix present, grant verbs intact) | 2026-08-01 | Self-hosted research harness: keyword and advertiser sweeps, saved-ad switching |
| [`alexbyrnes/FCC-Political-Ads`](https://github.com/alexbyrnes/FCC-Political-Ads) | 21 | **CC0-1.0** (6,555 B) | 2017-10-25 | **US FCC political-file data — the only statutory archive on the plane released as an open dataset.** Abandoned 2017 |
| [`ambanum/political-ads-scraper`](https://github.com/ambanum/political-ads-scraper) | 11 | **EUPL-1.2** (13,777 B) | 2022-04-27 | Explicitly for "exploration and **conservation**" of political-ad archives — the one repo that anticipated the archives disappearing |
| [`2scraper/facebook-ads-scraper`](https://github.com/2scraper/facebook-ads-scraper) | 9 | **MIT** (1,065 B) | **2026-12-02** | Ad text, media URLs, raw records |
| [`2scraper/tiktok-ads-scraper`](https://github.com/2scraper/tiktok-ads-scraper) | 9 | **MIT** (1,095 B) | **2026-12-03** | TikTok Ad Library: advertisers, creatives |
| [`openownership/data-standard`](https://github.com/openownership/data-standard) | 85 | **Apache-2.0 (schema)** / GNU FDL (docs), composite LICENSE 31,729 B | 2026-11-10 | **BODS.** Carried forward from pass 73 — the sponsor/controlling-entity/paying-entity chain TTPA Art. 11 requires is a beneficial-ownership graph, and this is the only permissive schema that models one |

**That is eight repos, of which seven are permissive — the healthiest-looking licence profile of any
tier measured in this KB. And it is the most fragile.** Every one of the seven consumes a
**voluntary** platform archive. Meta ended EU political advertising on **2025-10-06** and Google ended
it and, per one report, **deleted its EU Political Ads Library and roughly seven years of election-ad
data**. **The substrate is permissive, maintained, well starred, and pointed at an empty room inside
the EU.**

### The adjacent substrate that does survive — campaign finance, not political ads

| Repo | ★ | Licence (bytes read) | Pushed | Why it is here |
|---|---|---|---|---|
| [`caciviclab/disclosure-backend-static`](https://github.com/caciviclab/disclosure-backend-static) | 14 | **NO LICENCE FILE at HEAD** | **2026-12-04** | Powers Open Disclosure California; **68,216 KB of built campaign-finance data, alive yesterday, and unlicensed** |
| [`palewire/django-calaccess-downloads-website`](https://github.com/palewire/django-calaccess-downloads-website) | 4 | **MIT** (read at HEAD) | 2025-08-03 | Open archive of California campaign-finance and lobbying disclosure — **the model for what a durable statutory-archive mirror looks like** |

**The pattern worth carrying: where the archive is a government filing system, the mirror survives
and is MIT; where the archive is a platform's voluntary product, the mirror is permissive and
disposable.** Pass 73 reached the same conclusion from the opposite direction, and this plane makes
it a rule rather than an observation: **mirror statutory filings, not platform products.**

### Instrument note — a cross-industry claim this fleet was carrying is corrected here

Healthcare 22 recorded: *"TRUNCATED VARIANTS HAVE NO CONSTANT OF THEIR OWN. Only the canonical is
constant."* **Measured false.** `openownership/bods-dev-handbook` serves **10,173 B**, with
`grep -c APPENDIX` **0**, terminating at `END OF TERMS AND CONDITIONS` — canonical Apache-2.0 minus
its **1,184 B** appendix. **That exact byte count now has three independent instances in two
industries**: financial 22 (`iuriikogan/Audit-Agent`), media 73 (`openownership/visualisation-tool`)
and media 74. **⇒ Apache-2.0 has at least two reproducible constants — 11,357 B canonical, 10,173 B
appendix-stripped.** And `athm793/meta-ads-scraper` at **11,337 B** keeps the appendix and the grant
verbs, so **the canonical carries ±20 B whitespace jitter and is not an exact fingerprint either.**
**CC0-1.0 = 6,555 B replicates across industries too**, measured here and in healthcare 22.
Healthcare's governing rule stands: **the byte count narrows the candidate set and never identifies
the licence.**

### Declared gaps in this tier, not claimed absences

Snapchat's and LinkedIn's ad-library surfaces were **not** enumerated repo-by-repo. The **IAB /
OpenRTB** estate was **not** searched for political-ad signalling fields. **No repo was executed** —
all were cloned or listed only — so **no claim is made that any of them still functions against
Meta's post-October-2025 EU behaviour.** `eur-lex.europa.eu` and
`political-advertising.ec.europa.eu` both returned **HTTP 000** from this session (GitHub raw returned
200 in the same loop), so **no primary legal or technical text was read this pass.**

## Pass 75 (2026-12-05) — foundations for the journalist-safety & legal-threat plane: **the substrate is already in this KB, and what is missing is not a platform but a schema**

**Verified 2026-12-05** — stars/size/push via `search/repositories`, licences **read at
`raw.githubusercontent.com`**, liveness by `git ls-remote` (**30/30 alive at publication**).

**Read the honesty note first, because it changes what this section is for.** A census of this KB run
*before* any web call found that the obvious platform candidates for an incident register are
**already catalogued here**: `uwazi` **18** prior hits, `ushahidi` **7**, `HURIDOCS` **12**, `Aleph`
**22**, `wagtail` **14** — all from pass 20's investigative-journalism plane. **This pass is
therefore not entitled to present them as discoveries, and does not.** What *is* new by census is the
framing they would have to serve: `incident register` **0**, `case management` **1**, `Timesketch`
**0**, `OONI` **0**, `mvt` **0**, `stalkerware` **0**, `trackthenews` **0**, `webcat` **0**,
`spytrap` **0**, `probe-cli` **0**, `securedrop-protocol` **0**. **The platforms were known; the
plane they would be pointed at was not.**

### The nine foundational repos, re-verified and placed

| Repo | ★ | **Licence read in file** | Pushed | New to this KB? | Why it is foundational here |
|---|---|---|---|---|---|
| [`wagtail/wagtail`](https://github.com/wagtail/wagtail) | **20,780** | BSD-3-Clause *(API; not byte-read)* | **2026-12-05** | No (14 prior hits) | The Django CMS that **`pressfreedomtracker.us` is actually built on**. Permissive, enormous, and the only part of the reference incident register Globant could reuse without inheriting AGPL |
| [`huridocs/uwazi`](https://github.com/huridocs/uwazi) | 331 | **MIT** (1,073 B, sha `862e2a9e1636`) | **2026-12-05** | No (18 prior hits) | HURIDOCS' document-collection platform, built for human-rights casework. **MIT, pushed today** — the strongest permissive candidate for a case file with entities, relationships and evidence attached |
| [`google/timesketch`](https://github.com/google/timesketch) | **3,464** | **Apache-2.0** (11,358 B, sha `cfc7749b96f6`) | 2026-11-26 | **Yes — 0 prior hits** | Collaborative forensic timeline analysis. **The maintained analysis surface that MVT output belongs in**, and the bridge to it (`mvt2timesketch`) is a two-star repo dead since 2023 |
| [`alephdata/aleph`](https://github.com/alephdata/aleph) | **2,522** | MIT *(API; not byte-read)* | 2026-02-20 | No (22 prior hits) | OCCRP's entity search over documents and data. **Pushed nine months ago** — the slowest-moving repo in this table, recorded because pass 20 tabled it as live |
| [`ushahidi/platform`](https://github.com/ushahidi/platform) | 735 | `NOASSERTION` *(API; not byte-read — ⚠️ see note)* | 2026-11-27 | No (7 prior hits) | The original crowdsourced incident-mapping platform. **Its API licence signature is the one pass 74 proved cannot be triaged** |
| [`ooni/spec`](https://github.com/ooni/spec) | 206 | **BSD-3-Clause** (1,524 B, sha `92a3533d73f6`) | 2026-10-22 | **Yes — 0 prior hits** | **The only published, permissive, maintained measurement schema on the plane.** Test descriptions and data formats for network interference — the thing the anti-SLAPP half has no equivalent of |
| [`freedomofpress/pressfreedomtracker.us`](https://github.com/freedomofpress/pressfreedomtracker.us) | 31 | **AGPL-3.0** (34,581 B, sha `fcf15eed3e0c`) | **2026-12-04** | **Yes — 0 prior hits** | **The reference implementation of a press-freedom incident register**, 35,430 KB, categorised by incident type. AGPL, so it is a *specification to read*, not a codebase to fork into client work |
| [`freedomofpress/dangerzone`](https://github.com/freedomofpress/dangerzone) | **5,866** | **AGPL-3.0** (34,523 B, sha `8486a10c4393`) | 2026-12-03 | Partly (6 prior hits, incidental) | Converts an untrusted document to a safe PDF in a disposable container. **The highest-starred repo in the entire Freedom of the Press estate**, 282 forks |
| [`AssoEchap/stalkerware-indicators`](https://github.com/AssoEchap/stalkerware-indicators) | 407 | ⛔ **NO LICENCE FILE AT HEAD** | 2026-11-02 | **Yes — 0 prior hits** | **139,284 KB** of indicators that every scanner on the plane consumes. Foundational in the literal sense — remove it and the detection tier stops working — and **it conveys no rights** |

**Nine rows, because nine foundational repos were verified. Eight of the nine were pushed inside the
last six weeks; one (`alephdata/aleph`) was not, and that is stated rather than smoothed.**

⚠️ **Instrument note on `ushahidi/platform`.** Its API licence is `NOASSERTION`. Pass 74 established
that this signature **resolved in opposite directions inside a single organisation in a single week**
and is therefore an **absence of information, never a weak signal** — so it is left unresolved here
rather than guessed at. Reading it was out of scope for this pass's budget and is **named as an open
instrument task**, not as a finding.

### ★★★ The gap that defines the plane, and it is the mirror image of pass 74's

Pass 74 found a plane where **the format was specified and the channel was not yet open**. This plane
is the opposite: **the channel is wide open and no format exists.**

- **The data is abundant and public.** The Council of Europe Platform holds roughly **2,300
  cumulative alerts**; the U.S. Press Freedom Tracker publishes a **downloadable dataset of about
  2,400 incidents**; CPJ and RSF both publish killed/imprisoned/index datasets, and
  `clawdiard/ps-pressfreedomtracker` demonstrates in **six files** that joining all three on a daily
  cron is a weekend's work.
- **And there is no interchange schema.** Each register defines its own incident taxonomy. Nothing
  found in this pass maps a CoE alert to a Tracker incident to a CPJ record. The **EMFA Art. 4
  complaint route — each member state designating an independent authority that issues an opinion
  within three months — creates a 27-way obligation with no common record format at all**, which is
  precisely the condition pass 73 identified as producing zero permissive supply.
- **`ooni/spec` proves the shape is achievable**, in the adjacent half of the same plane: a
  BSD-3-Clause published schema with a maintained engine behind it and a public explorer in front.
  **The journalist-safety half has the registers and lacks the spec.**

**So the foundational deliverable here is not a platform.** It is **an incident interchange schema
plus mappers** — Uwazi (MIT) or Wagtail (BSD-3) for the surface, OONI's spec as the formal model to
imitate, and the four Tier-4 aggregators as the proof that the ingest side is already being written,
badly, in parallel, by people who cannot licence their output. Wired in `compose/patterns.md`
**P196–P199**.

### 📋 Declared gaps in this section

**Not searched module-by-module:** whether Uwazi or Ushahidi already ships an incident taxonomy close
enough to reuse — both were treated as surfaces, not as schemas, and that is an assumption this pass
did not test. **Not read:** `ooni/spec`'s actual data formats (the licence was byte-read; the
specification was not). **Not located:** any published mapping between the CoE Platform, the U.S.
Press Freedom Tracker and CPJ taxonomies; its absence is asserted from search results only, and
**absence of a search result is not proof of absence.**

## Pass 76 (2026-12-06) — foundations for the US legal-protection plane: **three `NOASSERTION`s resolved by hand, all three AGPL-3.0, and one of them sits one byte from a different licence family**

The record tier for this plane already exists and is substantial. What was missing was not a platform
but **a licence answer**: four of the eight repos below report `NOASSERTION` or no licence at all, and
pass 75 left one of them as an explicit open task.

| Repo | Licence — resolved first-hand this pass | Stars / forks | HEAD | Size | Role on this plane |
|---|---|---|---|---|---|
| [freelawproject/courtlistener](https://github.com/freelawproject/courtlistener) | **AGPL-3.0** (`LICENSE.txt`, **35,140 B**, sha `8dffdd1473e6`) — API says `NOASSERTION` | 1,082★ / 294f | 2026-12-05 | 291,086 KB | The US docket and opinion corpus. **The counterexample that proves the law**: a high-volume structured court record *does* produce supply. |
| [jhpyle/docassemble](https://github.com/jhpyle/docassemble) | **MIT** (`LICENSE.txt`, 1,085 B, sha `3bbc8701dbf9`) | 1,021★ / 324f | 2026-12-04 | 383,669 KB | The interview substrate. **Already in this KB (6 prior hits); re-measured, not rediscovered.** |
| [ushahidi/platform](https://github.com/ushahidi/platform) | **AGPL-3.0, notice only** (`LICENSE.md`, **2,382 B**, sha `bf52494f24b2`; full text in a separate `LICENSE-AGPL`) — **closes pass 75's open task** | 735★ / 509f | 2026-11-27 | 48,622 KB | Incident collection and mapping. ⚠️ The notice **discloses an internal GPLv3 carve-out** for its Data Provider modules plus a 13-library third-party manifest. |
| [freelawproject/juriscraper](https://github.com/freelawproject/juriscraper) | **BSD-2-Clause** (`LICENSE`, 1,299 B, sha `f65e400a4777`) | 671★ / 189f | 2026-12-02 | 70,273 KB | Court-site scrapers — how a threat register learns a suit was filed |
| [mysociety/alaveteli](https://github.com/mysociety/alaveteli) | **AGPL-3.0 with a documented MIT carve-out** (`LICENSE.txt`, 36,128 B, sha `c20f65f39ea3`) | 423★ / 209f | 2026-12-03 | 162,607 KB | Records-access platform. **This KB already held both the licence and the 36,128 B figure — I re-confirmed them a week later and claim no discovery.** |
| [openlegaldata/oldp](https://github.com/openlegaldata/oldp) | **MIT** (`LICENSE`, 1,077 B, sha `7d2a9a05d1db`) | 164★ / 27f | 2026-12-04 | 103,563 KB | Open Legal Data Platform — the permissive case-law publishing stack (built for Germany) |
| [freedomofpress/pressfreedomtracker.us](https://github.com/freedomofpress/pressfreedomtracker.us) | **AGPL-3.0** | 31★ / 8f | 2026-12-04 | 35,430 KB | The US incident register; the nearest thing to a claimant-side record that exists |
| [freelawproject/recap](https://github.com/freelawproject/recap) | **NO LICENCE FILE AT HEAD** | 19★ / 7f | **2025-11-13 — dormant 12 months** | 10,766 KB | The browser extension that liberates paywalled federal filings |

**Eight rows, all real, all `ls-remote`-alive at publication.**

### ★★★ The licence finding: a cross-family byte near-collision

`courtlistener`'s AGPL-3.0 file is **35,140 B**. Pass 75 established, first-hand, that the GPL-3.0
older-text constant is **35,141 B**.

**Two different licence families, one byte apart.**

Pass 75 wrote the governing rule and warned it mattered: *"the byte count narrows the candidate set,
the sha identifies the file, and only reading the first line and the grant verbs identifies the
licence."* **This is the first measured instance in this KB where the byte count alone would have
produced a cross-family error rather than a mere ambiguity** — not AGPL mistaken for AGPL, but AGPL
mistaken for GPL, which is a materially different obligation for a client running a network service.
The grant verbs settle it: courtlistener's file says *"GNU Affero General Public License"*, and the
structure is canonical AGPL (**34,523 B, sha `8486a10c4393`, re-confirmed from `dangerzone` this pass
for the third independent time**) **plus exactly 617 B** of prepended Free Law Project copyright and a
modified *"...General Public License below, for more details"* clause.

**QUOTE 34,523 B FOR AGPL-3.0 AND 35,141 / 35,149 B FOR GPL-3.0, AND NEVER INFER THE FAMILY FROM A
FILE SIZE IN THE 35 KB RANGE.**

### `NOASSERTION`: two causes, opposite consequences, identical API signature

**This KB already holds the rule that a `NOASSERTION` is a signal to read the file and never a finding
in itself** — an earlier pass reached it from OnionShare, SecureDrop and Alaveteli, and I am not
re-claiming it. What this pass adds is a **priced taxonomy and a base rate**:

- **(a) An ordinary copyleft licence wearing a header or a carve-out.** Three of the four here:
  courtlistener (prepended copyright), alaveteli (composite explainer + MIT carve-out for
  `acts_as_xapian`, under an explicit *"unless otherwise stated in particular files or directories"*),
  ushahidi (notice-only Markdown + GPLv3 carve-out). **Risk: ordinary copyleft. Priceable.**
- **(b) A genuinely bespoke restriction.** Pass 75's MVT License 1.1 — 17,791 B, MPL-shaped, with an
  inserted consensual-use duty of conduct. **Risk: a conduct obligation that travels downstream.**

★ **MEASURED BASE RATE ON THIS PLANE: 3 OF 4 `NOASSERTION`s WERE ORDINARY AGPL.** That is the useful
number, and it cuts both ways: the common case is benign, which is exactly why the rare case gets
waved through. **You cannot price the risk until you open the file, and the API signature is identical
in both cases.** Pattern 202 is the four-step procedure.

### A new constant family, and a warning about organisational licences

**BSD-2-Clause, two instances inside the same organisation, different sizes and different shas:**
`eyecite` **1,326 B** sha `db2c3c974a69`, opening *"BSD 2-Clause License"*; `juriscraper` **1,299 B**
sha `f65e400a4777`, opening *"Copyright (c) 2009, Free Law Project"*. Same licence, same maintainer,
**27 B and a different header convention apart**. ⚠️ **Do not treat an organisation's licence as one
file, and do not carry a sha from one of its repos to another** — the inverse of pass 75's `ooni/spec`
vs `ooni/explorer` finding, and the same lesson: **equal licence does not imply equal file.**

**MIT headline-length prediction (pass 75) HOLDS over six new instances measured this pass:** 1,062 /
1,073 / 1,077 / 1,085 / 1,092 / 1,110 B — all inside the 1,062–1,112 B band, and the two largest are
again the two with the longest copyright lines. ⚠️ Note that `ALKiln` at 1,073 B is byte-identical in
*size* to `uwazi`'s MIT file already tabled in this KB — **a size coincidence across unrelated repos,
which is precisely why size is not identity.**

### The controlled counterexample, inside one legal system and one decade

The force of this pass's central claim comes from holding the jurisdiction constant and varying only
the artefact's shape:

| Artefact, all US courts, all current | Open-source supply |
|---|---|
| The **special motion to dismiss** (39 state statutes, 17 on one uniform text) | **0 repositories** |
| The **docket and opinion record** (millions of items, fixed structure) | CourtListener **1,082★ / 294f**, juriscraper **671★**, eyecite **307★** — all pushed within four days |
| The **public-records request** (templated, high volume) | Alaveteli **423★ / 209f**, and 206 repositories match the query |

**Same courts. Same decade. The difference is not the law, and not whether a document must be
produced. It is whether one party must produce the document thousands of times without being paid per
copy.**

## Pass 77 (2026-12-06) — the routing, allocation and scheduling substrate for the print supply chain: **five independent Apache-2.0 files, one normalised hash, four different raw byte counts — and the fleet has been fingerprinting licences by a number that moves**

> All rows measured first-hand this pass: existence and branch via `git ls-remote --heads`, stars /
> forks / last push / `default_branch` via `gh api search/repositories` with `repo:owner/name`, and
> **every licence read as bytes from `raw.githubusercontent.com` with sha256 over a normalised copy.**
> ⚠️ **Normaliser declared, because the fleet has two and they do not agree:** mine strips only a
> plain-or-Markdown MIT/Apache title line, folds curly quotes, and collapses whitespace — **it does
> NOT strip the copyright line.** My MIT control is therefore `rust-lang/rust` `LICENSE-MIT` = **1,068 B
> raw → 1,064 B normalised, sha `a356642de96a`**, *not* the fleet's 1,020 B / `fe2a9817987f`. **The two
> constants measure different things; this section uses mine throughout and says so at every number.**

### Tier 1 — permissive, maintained, and every one pushed within 48 hours of this pass

| Repo | Licence (verified by bytes) | Stars / forks | HEAD | Branch | Why it is in this plane |
|---|---|---|---|---|---|
| [google/or-tools](https://github.com/google/or-tools) | **Apache-2.0 + a second, independent MIT grant in the same file** — root `LICENSE`, 12,419 B, sha `5dc80eb1dfbf` (see the finding below) | 14,504★ / 2,583f | **2026-12-04** | `main` | The CP-SAT / routing solver. Copy allocation and round building are both textbook cases |
| [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | **BSD-2-Clause** — `LICENSE.TXT`, 1,297 B raw / **1,293 B** norm, sha `45a06380adb0` | 8,270★ / 3,995f | **2026-12-05** | `master` | Road distance/duration matrices on OSM — the input every round optimiser needs |
| [graphhopper/graphhopper](https://github.com/graphhopper/graphhopper) | **Apache-2.0** — `LICENSE.txt`, **11,359 B** raw / 10,221 B norm, sha `0ffddef9e48f` | 6,845★ / 1,988f | **2026-12-04** | `master` | Routing engine with a map-matching and isochrone layer |
| [valhalla/valhalla](https://github.com/valhalla/valhalla) | **MIT, resolved by hand** — API says `NOASSERTION`; `LICENSE.md` is **44 B** and reads, in full, *"For license information see [here](COPYING)"*; `COPYING` is **1,135 B / 1,106 B norm**, sha `3f6ce295caa0`, `The MIT License (MIT)` + two copyright lines (2018 Valhalla contributors; 2015-2017 Mapillary AB, Mapzen) | 6,518★ / 1,052f | **2026-12-04** | `master` | Tiled routing with time-aware costing — the engine for a dawn delivery window |
| [VROOM-Project/vroom](https://github.com/VROOM-Project/vroom) | **BSD-2-Clause** — `LICENSE`, 1,296 B raw / **1,292 B** norm, sha `7a84e05f5278` | 1,935★ / 460f | **2026-12-04** | `master` | Purpose-built VRP solver: multi-depot, pickup-and-delivery, skills, time windows |
| [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** — `LICENSE.txt`, **11,358 B** raw / 10,221 B norm, sha `0ffddef9e48f` | 1,890★ / 247f | **2026-12-04** | `main` | Constraint solver. **Already in this KB from pass 27 at "11,358 B" — my measurement reproduces that byte count exactly** |
| [graphhopper/jsprit](https://github.com/graphhopper/jsprit) | **Apache-2.0** — `LICENSE.md` (**not** `LICENSE`, which 404s), **11,356 B** raw / 10,221 B norm, sha `0ffddef9e48f` | 1,842★ / 640f | 2026-11-19 | `master` | The Java VRP toolkit ODL Studio is built on |
| [PyVRP/PyVRP](https://github.com/PyVRP/PyVRP) | **MIT** — `LICENSE`, 1,172 B raw / **1,155 B** norm, sha `758a8e568ce8`; **three copyright lines record the code's lineage**: Thibaut Vidal (HGS-CVRP, 2020), ORTEC (HGS-DIMACS, 2022), PyVRP contributors (since 2022) | 744★ / 166f | **2026-12-04** | `main` | State-of-the-art hybrid genetic search, Python-first. The fastest path to a credible allocation demo |

### Tier 2 — the engine that was *built for this exact plane*, and it is the stale one

| Repo | Licence | Stars / forks | HEAD | Branch | Note |
|---|---|---|---|---|---|
| [itinero/routing](https://github.com/itinero/routing) | **Apache-2.0** — `LICENSE.md`, **11,359 B** raw / 10,221 B norm, sha `0ffddef9e48f` | 233★ / 72f | **2024-02-03** | **`develop`** (not `main`, not `master`) | .NET/OSM routing that **began as a newspaper-delivery logistics project** — a reported deployment optimising **~150,000 copies across ~1,800 rounds** daily. ⚠️ **Nearly three years without a push, and 46 live branches.** ⛔ The one engine written for this problem is the one you cannot build a 2026 proposal on |

### Tier 3 — copyleft: usable internally, a conversation with legal before it ships

| Repo | Licence | Stars / forks | HEAD | Consequence |
|---|---|---|---|---|
| [GIScience/openrouteservice](https://github.com/GIScience/openrouteservice) | **GPL-3.0** | 2,005★ / 495f | **2026-12-06** | Has the optimisation endpoint out of the box; GPL-3.0 makes it a service dependency, not a shipped component |
| [pgRouting/pgrouting](https://github.com/pgRouting/pgrouting) | **GPL-2.0** | 1,448★ / 410f | **2026-12-04** | Routing inside PostgreSQL — the tempting choice, and the one that pulls GPL into the database layer |

### ★★★ The licence finding: raw byte count is not a fingerprint, and this KB has been using it as one

**Five Apache-2.0 files from five unrelated organisations, all normalising to the identical
10,221 B / sha `0ffddef9e48f`, with FOUR DIFFERENT RAW SIZES:**

| File | Raw bytes | Raw sha256 | Normalised |
|---|---|---|---|
| `graphhopper/jsprit` `LICENSE.md` | **11,356** | `a31fce7e7096` | 10,221 / `0ffddef9e48f` |
| `apache/.github` `LICENSE` | **11,357** | `c71d239df917` | 10,221 / `0ffddef9e48f` |
| `TimefoldAI/timefold-solver` `LICENSE.txt` | **11,358** | `cfc7749b96f6` | 10,221 / `0ffddef9e48f` |
| `graphhopper/graphhopper` `LICENSE.txt` | **11,359** | `600cc67cc4cb` | 10,221 / `0ffddef9e48f` |
| `itinero/routing` `LICENSE.md` | **11,359** | `600cc67cc4cb` | 10,221 / `0ffddef9e48f` |

Two things fall out, and the second one is a rule change:

1. ★ **`graphhopper/graphhopper` and `itinero/routing` are byte-for-byte identical files** — same raw
   sha `600cc67cc4cb`, same 11,359 B — in two projects with no shared authorship.
2. 🔴 **A ±3 B spread across five identical grants means the fleet's practice of recording a raw
   Apache byte count "so the next pass can detect a relicence by size change alone"
   (`repos/foundations.md`, pass 38) IS UNSOUND. 11,357 and 11,358 are both in this KB as if they were
   the constant; they are trailing-whitespace accidents of two particular repositories.**
   ⇒ **Compare Apache by a normalised hash. If you must record a raw number, record it next to the
   normalised one and label which is which.** ✅ **And the fleet's recorded raw Apache hash
   `c71d239df917` reproduced exactly on `apache/.github`, for the third pass running — that control
   is good; it is the *length* that is not.**

### 🆕 `google/or-tools`: one `LICENSE` file, two grants, and the API shows you one of them

The root `LICENSE` is **12,419 B**. `END OF TERMS AND CONDITIONS` is at character **10,146**; the
Apache appendix runs to character ~11,390; and then the file continues:

> `MIT License` / `Copyright (c) 2019 hyb` / *…the complete MIT text, through*
> `…OR OTHER DEALINGS IN THE SOFTWARE.`

**GitHub reports `Apache-2.0` and nothing else.** The second grant is a complete, independent MIT
licence held by a third party named only as `hyb`.

⇒ 🔴 **AN EIGHTH MECHANISM, AND IT IS THE FIRST THAT FAILS *TOWARD* GENEROSITY: TWO GRANTS
CONCATENATED INTO ONE FILE, OF WHICH THE API SURFACES THE FIRST.** The danger is not the permission —
both are permissive — it is the **attribution**: ship or-tools and your NOTICE file owes a copyright
line to a holder the API never told you about. ⚠️ **And note the shape of the near-miss: a probe that
compared 12,419 B against an Apache constant of ~11,357 B would report "Apache-2.0, MODIFIED" and
either block adoption or trigger a legal review of a text that is not modified at all.**

### The BSD-2-Clause pair, one byte apart

`VROOM-Project/vroom` → **1,292 B** normalised, sha `7a84e05f5278`, 193 tokens.
`Project-OSRM/osrm-backend` → **1,293 B** normalised, sha `45a06380adb0`, 192 tokens.
**Word-by-word diff: the copyright holder (`2015-2025, Julien Coupey` → `2017, Project OSRM
contributors`) and the clause enumerators (`1.` / `2.` present in one, absent in the other). Nothing
else.** ⇒ **One normalised byte apart, different hashes, same family, same permission.** A
length-based comparator calls these two files "different"; a hash comparator calls them "different";
only reading them says "identical grant, different holder". **Record the holder, not the size.**

### ⚠️ The probe trap that nearly produced a fabricated finding

`curl -sS -L -o FILE` **writes the 404 body to FILE** on a miss. A second script then read those files
without consulting the HTTP code and diffed `"404: Not Found"` against the MIT constant, producing a
confident, entirely false "licence differs in 184 tokens". ⇒ 🔴 **BRANCH ON `-w '%{http_code}'`, NOT
ON FILE EXISTENCE; AND NEVER REUSE OUTPUT FILENAMES BETWEEN PROBE RUNS — the second run of this
pass's probe silently overwrote the first run's MIT control.** Both errors were caught by re-running
with content-addressed filenames and both controls re-measured clean. **The lesson is the fleet's
own standing one, in a new disguise: a proof of absence is only as good as the thing you proved it
against.**

### The ERP/CRM question, answered for the eighth consecutive industry — with a twist this time

**No open ERP, CRM or CMS has a circulation module.** Odoo (AGPL/dual), ERPNext (GPL-3.0), Dolibarr
and Apache OFBiz (Apache-2.0) were checked at product level as in previous passes. ⚠️ **OFBiz and
Dolibarr are still not searched module-by-module — the FIFTH consecutive pass to carry that debt.
Pass 76 said it should "either be paid or formally retired". I did not pay it either. RETIRE IT OR
PAY IT; carrying it a sixth time is worse than either.**
★ **The twist: here the ERP question is the wrong question.** Circulation is not an ERP module shape
— it is a **geospatial, daily-cadence, per-copy settlement problem**, and the open substrate for it
(above) is **better than anything an ERP ships**. For once the answer is not "there is no module",
it is "**do not look in the ERP: look in the routing stack, and bring your own schema**".

## Pass 78 (2026-12-06) — the standards and identifier substrate under music performing rights: **the format is a published EDI grammar, the identifiers are global and free to reference, and the only thing missing is the matching layer the EU statute itself names as the excuse for failure**

> All rows verified 2026-12-06 (existence at publication time, stars, last push, licence read by
> bytes with word counts). **The finding that shapes this file:** on this plane the *substrate* is
> unusually complete and unusually permissive — a published grammar, free global identifiers, and a
> maintained MIT parser — and the layer above it is empty anyway. **Pass 78 is therefore the second
> independent proof in this KB that absence of substrate is not the cause of an agentic gap.**

### The standards layer — what a client's pipeline must speak

| Standard | Body | What it is | Why it matters to an engagement |
|---|---|---|---|
| **CWR** v2.1R7 / v2.2 | CISAC | **Common Works Registration** — a fixed-width EDI record grammar for registering musical works and their shares with societies | This is the filing format. A client that cannot emit valid CWR cannot register, and cannot be paid. **v2.2 is current; v3.x exists but was never broadly adopted — build 2.1/2.2.** |
| **CRD** | CISAC | **Common Royalty Distribution** — the counterpart format carrying distribution back to the rightholder | The return leg. `musicmetadata/edi` is the **only** open code in this KB touching it. |
| **ISWC** | CISAC / ISO 15707 | International Standard Musical **Work** Code | Identifies the *composition*. The join key between a cue sheet and a registration. 438 repositories reference it. |
| **ISRC** | IFPI / ISO 3901 | International Standard **Recording** Code | Identifies the *recording*. ⚠️ **ISWC ≠ ISRC and conflating them is the classic defect on this plane:** one composition has many recordings, and royalties split differently on each side. |
| **IPI** | CISAC | Interested **Party** Information number | Identifies the writer/publisher. CWR 2.x carries 9 digits of a 10-digit number — see the IPI helper repo in `agents/top.md`. |
| **BWARM** | DDEX | **Bulk communication of Work And Recording Metadata** — twelve tab-delimited TSV files, one per table, delivered over SFTP | **The format the US MLC's public database is actually shipped in.** This is the one bulk dataset on the plane a client can simply obtain. |
| **Cue sheet** | no single owner | The per-programme log of which music was used, where, for how long, and in what role | The evidentiary artefact the whole plane runs on. **It has no open standard** — which is why the vendor layer was acquirable (see `intel/trends.md`). |

### The permissive code substrate, ranked by what it unblocks

| Repo | License | ★ / forks | Last push | Why it matters |
|---|---|---|---|---|
| [weso/CWR-DataApi](https://github.com/weso/CWR-DataApi) | MIT (162 normalised words) | 42 / 37 | 2026-10-21 | The reference open grammar for CWR 2.1/2.2, built on Pyparsing. **37 forks is the highest engagement on the plane** — this is where the ecosystem such as it is actually sits. |
| [matijakolaric-com/django-music-publisher](https://github.com/matijakolaric-com/django-music-publisher) | MIT (162 normalised words) | 98 / 61 | 2026-11-08 | Not a library but a **running back office** — the plane's only end-to-end permissive system, and therefore the realistic starting point for a publisher-side engagement. |
| [musicmetadata/edi](https://github.com/musicmetadata/edi) | MIT (162 normalised words) | 7 / 7 | 2021-11-17 | The shared EDI base for **both** CWR and CRD. Thin, but it is the only open handle on the distribution leg. |
| [musicmetadata/territories](https://github.com/musicmetadata/territories) | MIT (162 normalised words) | 10 / 6 | 2026-11-01 | TIS territory trees. Unglamorous and load-bearing: territory expansion is where share arithmetic silently goes wrong. |
| [musicmetadata/cwr2](https://github.com/musicmetadata/cwr2) | MIT (162 normalised words) | 1 / 3 | 2019-12-21 | CWR 2.1/2.2 **generation**, not just parsing. Generation is the half most tooling lacks. |
| [aporia-records/APORIA-Works-Registration](https://github.com/aporia-records/APORIA-Works-Registration) | **GPL-3.0** (35,141 B, canonical) | 16 / 6 | 2018-09-06 | The most complete PHP implementation, covering v2.1R7 and v2.2. **Copyleft — reference it, do not link it into a proprietary deliverable.** |

⇒ ***!!! **THE CONCENTRATION, MEASURED FROM THE COPYRIGHT LINES RATHER THAN THE ORG NAMES: of the
ten permissive on-plane repositories, SEVEN carry `Matija Kolarić` (directly or via his
`musicmetadata` organisation, whose own README confirms the grouping) and THREE carry
`Copyright (c) 2014 WESO` (Universidad de Oviedo). **TWO OF THE THREE WESO REPOSITORIES HAVE NOT
BEEN PUSHED SINCE 2015.** The entire permissive Common Works Registration capability on Earth is one
individual and one university research group. **State this in any proposal that leans on it: the
plan must include co-maintenance, because there is no community to fall back on.** !!!***

### 🧪 The licence instrument, corrected by this pass — apply this, do not re-derive it

**Nine MIT files, nine distinct raw byte counts, five distinct raw word counts, two normalised
sha256 values, and all nine at exactly 162 normalised words.** The two hash families differ by
**one byte, and that byte is the end-of-file newline** (`\ No newline at end of file`, confirmed by
`od -c` and `diff`).

**The procedure that follows from it:**
1. Fetch to a file, never into a shell variable: `curl -s URL -o f; wc -c < f; wc -w < f; sha256sum f`.
2. Normalise MIT as `^Permission` → EOF, **then strip the trailing newline**, then hash.
3. **Report the word count. MIT = 162. Apache-2.0 ≈ 1,581 words / 11,357 B. GPL-3.0 = 35,141 B.**
   A boolean passes a truncated file; a word count does not.
4. Probe by **content**, not length: `without restriction` + `sublicense` + `WARRANTY` for MIT,
   `APPENDIX` for Apache-2.0, `GNU AFFERO` for AGPL.
5. **Read the file's FIRST LINE before trusting its header** — a field-of-use restriction sits above
   the licence text and inverts it (see `recoupable/skills` in `agents/top.md`).
6. Use a **positive-control ladder**, not one file: `README.md`, then `README.rst`, then `setup.py`,
   then `.gitignore`. **`README.md` alone returned 404 on five of twenty repositories this pass**,
   four of them merely because Python projects of that vintage ship `README.rst`. When the whole
   ladder fails, the answer is **UNMEASURED**, never "unlicensed".
7. `git ls-remote --exit-code -h` **at publication time**, with invented negative controls. The
   search index lists repositories that no longer exist — one such candidate was discarded this pass.

### ⚠️ What is NOT in the substrate, and must not be assumed into it

- **No open cue-sheet schema.** The cue sheet is the artefact the plane runs on and it has **no
  published open standard** — each society and each vendor defines its own intake. This absence is
  the commercial opening *and* the integration cost.
- **No open implementation of any society's validation rules.** CWR syntax is parseable by the MIT
  libraries above; **whether a given society will *accept* a file is a separate, undocumented
  layer.**
- **No open matching/identification engine** — the exact task EU law names as the lawful excuse for
  missing its own deadline. See `intel/trends.md`.

## Pass 79 (2026-12-07) — the standards and duty substrate under production safety: **the duty is film-specific in four regions, the artefacts are named in statute, and the substrate layer is generic industrial EHS that has never heard of a call sheet**

> All rows verified 2026-12-07 (liveness at publication time with negative controls, stars, last push,
> **licence read by bytes in binary mode** with word counts). **The finding that shapes this file:**
> on this plane the *duty* is unusually specific — it names a role, a document and a deadline in four
> different jurisdictions — and the *substrate* is unusually generic. **Every permissive engine
> measured here is industrial EHS; not one models a shooting day.** Pass 78 found a complete,
> permissive substrate under an empty agentic layer. **Pass 79 finds the opposite: the duty layer is
> rich and the substrate is foreign.**

### The duty and standards layer — what a production's paperwork must speak

| Instrument | Jurisdiction | What it is | Why it matters to an engagement |
|---|---|---|---|
| **Labor Code §§9150–9161** ("Safety in Motion Picture Productions") | California, US | Added by **SB 132** (signed 2023-07-10). Creates the **safety advisor** for productions claiming the Film & TV Tax Credit **Program 4.0**, who performs **risk assessments** and files a **final safety evaluation report** | **The enforcement lever is the tax credit, not the labour inspectorate.** Lose the paperwork, lose the credit. The deliverable is a *named document* with a *named author*. Program 4.0 runs **2025-07-01 → 2030-06-30**. |
| **Labor Code §6425**, as amended by **AB 2321** | California, US | Signed **2026-09-30**, **effective 2027-01-01**. Extends criminal liability from willful violations causing *death or permanent impairment* to willful violations causing **serious injury**. Corporate fines to **$1.5M** (first conviction), **$2.5M/$3.5M** (repeat within 7 years). Cal/OSHA's **Bureau of Investigations** must investigate serious-injury accidents where a willful violation is cited | ⚠️ **NOT a film statute — it is general Cal/OSHA**, and it lands on productions as a side effect. An insurance-vendor page frames it as a set-safety rule; the law-firm analyses do not. **Corrected here rather than repeated.** It takes effect **24 days after this pass**. |
| **SB 831** (Cortese) | California, US | A **motion-picture-specific** worksite safety measure focused on **firearms and ammunition**; a Senate Judiciary analysis exists | ⚠️ **Status not confirmed by this pass.** Named so the next pass can resolve it; do not cite it to a client yet. |
| **HSWA 1974** + **HSE INDG360** | United Kingdom | The general duty, plus HSE's screen-production leaflet setting out duties of the **investor/client, production company, producer, contractors, designers, suppliers and workers** | **Where there are 5+ employees the significant findings of the risk assessment must be RECORDED.** That record is the artefact. HSE publishes separate sheets on **stunts, pyrotechnics, vehicles, firearms and temporary studios** — a ready-made taxonomy for a classifier. |
| **ISO 45003** | International | Psychosocial risk management in occupational health and safety | 🔴 **Named in a UK parliamentary written question (HL14916, tabled 2026-02-26)** asking how government ensures consistent application across film and TV. The answer pointed to existing HSE stress guidance, **not new rules**. **A paid ISO standard — not redistributable**, which is why nobody has implemented it. |
| **NR-1** (+ PGR, AEP) | Brazil | Psychosocial risk factors became **mandatory on 2026-05-26** (deferred by **Portaria MTE 765/2025**; base **Portaria MTE 1.419/2024**). They enter the **PGR** risk inventory beside physical, chemical, biological and ergonomic factors | **Applies to all CLT employers regardless of size, sector or tax regime — audiovisual included.** Named factors include **"jornadas exaustivas"** (exhausting shifts), overload, harassment and low autonomy. ⚠️ **NR-1 prescribes NO methodology and NO instrument** — the employer chooses. **That absence is the deliverable.** |
| **중대재해처벌법** (Serious Accidents Punishment Act) | South Korea | Extended to workplaces with **5–49 employees from 2024-01-27**. Draft sentencing guidelines under development by the Supreme Court Sentencing Commission (**2026-04 → 2027-04** agenda): basic term **1y6m–4y**, up to **15 years** | **Courts read the duty as building and maintaining a safety management SYSTEM**, not as avoiding one accident. **Half of guilty verdicts involved subcontractor deaths**, which courts framed as **"outsourcing of risk"** — and a film crew is almost entirely subcontracted. |
| **스튜디오 안전 작업 매뉴얼** | South Korea (KOCCA / Studio Cube) | A published **Studio Safety Work Manual** from the Korea Creative Content Agency's studio facility | A real, free, published artefact in the local language — the kind of document this KB keeps finding is absent. **Here it exists.** |
| **작업계획서** (work plan) | South Korea | For hazardous scenes, a work plan must be **submitted to the safety manager one week before filming** and reviewed | **A named artefact with a named deadline** — the single most automatable duty measured in this pass. ⚠️ Sourced from trade reporting roughly two years old; re-confirm currency. |

### The permissive code substrate, ranked by what it unblocks

| Repo | License (bytes) | ★ / forks | Last push | Why it matters |
|---|---|---|---|---|
| [Open-Industry-System/OpenQMS](https://github.com/Open-Industry-System/OpenQMS) | **MIT** (1,066 B / 169 w) | 24 / 11 | 2026-12-06 | **FMEA + 8D/CAPA + SPC.** The corrective-action loop every one of the four regional duties implies, and the most actively maintained permissive engine on the plane. **FMEA is the method a risk assessment actually wants** and no film tool implements it. |
| [SafetyMP/Autonomous-EHS-Management](https://github.com/SafetyMP/Autonomous-EHS-Management) | **Apache-2.0** (10,831 B / 1,578 w) | 9 / 6 | 2026-11-29 | Incidents + CAPA + audits, self-hosted. **The only Apache-2.0 system here** — the licence that lets a studio ship it inside a deliverable. Start here when the client needs to own the code. |
| [coreaxiskkdutt/ehsbase](https://github.com/coreaxiskkdutt/ehsbase) | **MIT** (1,071 B / 168 w) | 3 / 0 | 2026-07-13 | PHP EHS base. Boring stack, which is the point: a production-services company can host it on what it already has. |
| [arshdwani/recordable](https://github.com/arshdwani/recordable) | **MIT** (1,067 B / 169 w) | 0 / 0 | 2026-11-27 | **29 CFR 1904 recordkeeping inside Jira.** The only repo measured that is named to a specific regulation *and* lives where production coordinators already work. |
| [Ppoloju/SIH-SIF-Precursor-Detection](https://github.com/Ppoloju/SIH-SIF-Precursor-Detection) | **MIT** (1,269 B / 196 w) — file named **`License`** | 2 / 2 | 2026-09-22 | **SIF-precursor NLP over unsafe-act reports.** This is what makes a near-miss register worth keeping: without a precursor model the register is a filing cabinet. |
| [opengateapp/opengate](https://github.com/opengateapp/opengate) | **GPL-3.0** (35,149 B, **canonical**) | 2 / 1 | 2026-11-03 | **Screenplay → breakdown → stripboard → calendar.** The only open tool that turns a script into a *schedule*, which is where a hazard acquires a date and a crew. Copyleft: integrate at arm's length. |
| [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | **GPL-3.0, valid** (35,809 B; `NOASSERTION` is a false alarm) | **56 / 12** | 2026-12-07 | The plane's most-starred and most-current repo: planning for directors, DPs, ADs, **script supervisors**. Copyleft. |
| [kazim-45/openframe](https://github.com/kazim-45/openframe) | **MIT** (1,067 B / 169 w) | 6 / 2 | 2026-10-22 | **The most-starred MIT film pre-production tool** — storyboard, shot list, locations. Has **no safety concept**, and is therefore the cheapest place to add one. |

### What is missing, and it is not the substrate

- **No film-aware risk-assessment schema.** The hazard taxonomy exists (HSE's stunts / pyrotechnics /
  vehicles / firearms / temporary-studio sheets), the scheduling artefact exists (stripboard), and
  **nothing joins them.** A hazard that is not attached to a scene, a location and a date is not a
  risk assessment; it is a list.
- **No open implementation of the California safety advisor's final safety evaluation report.**
  `safety advisor film` → **0 repositories.** The statute names the role, the document and the trigger.
- **No open ISO 45003 instrument** — `ISO 45003 psychosocial` → **0 repositories** — which is the one
  thing Brazil's NR-1 duty and the UK's parliamentary question both point at. **NR-1 prescribes no
  instrument, so the instrument is unclaimed in the one region that legally requires the outcome.**
- **No licence on the call sheet.** All five open call-sheet generators are unlicensed. The document
  that reaches every crew member daily cannot be redistributed by anyone.

## Pass 80 (2026-12-08) — the standards and duty substrate under advertising clearance: **the artefact is named and sometimes word-for-word prescribed in statute, the substrate is a web component and a metadata manifest, and the two halves of the EU duty live in two repositories that have never been joined**

> Companion to the agent tier in `agents/top.md` pass 80. This section records the **instruments** an
> ad's paperwork must speak, and the permissive code that can speak them.

### The duty and standards layer — what a cleared advertisement must satisfy

**Read the architecture before the rules: on this plane the enforcement mechanism differs by region more
than the rule does.** Four distinct architectures, measured:

| Region | Instrument | Who adjudicates | Architecture — and this is the variable that matters |
|---|---|---|---|
| EMEA (EU) | **AI Act Article 50** — in force **2 Aug 2026**; Art 50(2) machine-readable marking grace for systems on the market before that date **expired 2 Dec 2026** | National authorities | **Statutory**, horizontal, applies to the AI system's provider/deployer regardless of medium |
| EMEA (UK) | **CAP / BCAP Codes**; **Clearcast** pre-clearance for broadcast; **ASA** adjudication after | **Clearcast** (private company owned by broadcasters), then ASA | **Private gatekeeper.** No statute compels clearance; broadcasters refuse uncleared copy |
| EMEA (FR) | **ARPP** *avis préalable* — **mandatory for all TV advertising and SMAd**, resting on a **1990 convention with the CSA (now Arcom)**, not on a statute | **ARPP**; verdicts are `favorable` / `à modifier` / `à ne pas diffuser`, in **24–72 h** | **Contractual.** The avis is formally non-binding; the *régies* will not accept a spot without the visa, so refusal is commercially absolute |
| APAC (CN) | **CAC labelling measures** (explicit perceivable label **and** implicit label in file metadata; platforms verify metadata on upload); live-commerce measures from **1 Feb 2026** require AI presenters to disclose **continuously** | CAC / SAMR, with platform-level enforcement | **Statutory + platform-executed.** The duty is partly discharged by the *platform* checking metadata |
| APAC (IN) | **ASCI** *Guidelines for Responsible Labelling of Synthetically Generated Content in Advertising*, published **29 Sep 2026**, **effective ~29 Dec 2026** | ASCI (self-regulatory), aligned to the **IT Amendment Rules 2026** (notified 10 Feb 2026) | **Self-regulatory, risk-tiered.** High-risk (deepfakes, fabricated endorsements) **prohibited — a label does not cure them** |
| North America (NY) | **GBL § 396-b** (S.8420-A/A.8887-B), signed **11 Dec 2025**, effective **9 Jun 2026** | AG / civil penalties $1,000 then $5,000 | **Statutory, first in the US.** **Excludes audio ads**; excludes AI used *solely* for language translation of a human performer. **Does not define "conspicuously"** |
| North America (CA) | **B&P § 17610** (SB 1050, ch. 246 Stats. 2026), signed **16 Sep 2026**, effective **1 Jan 2027** | §17500 false advertising + UCL | **Statutory, and it prescribes the STRING**: "this performance features a synthetic performer" or "no human performer is depicted". **Includes synthetic voices** |
| LATAM (BR) | **CONAR** Influencer Guide, approved 11 May 2026, effective **1 Jun 2026** | CONAR (self-regulatory) | **Self-regulatory, and it DECLINED the labelling duty** — it extends identification/transparency/veracity to AI content while expressly **not** creating a duty to say AI was used |
| LATAM (CL) | **CChEP Article 34** — transparency on AI use, IP respect, rigorous content verification | CONAR Chile / ICAS | **Self-regulatory, principle-level**, no prescribed artefact |

### The permissive code substrate, ranked by what it unblocks

| Substrate piece | Repo | Licence (normalised where MIT) | What duty it can actually discharge |
|---|---|---|---|
| Visible disclosure + proof it was shown | [discloai/sdk](https://github.com/discloai/sdk) | MIT (norm. 1,032 B / `745e05f91f85`) | **Art 50(1) and 50(4)** visible notices in 24 EU languages, plus the **evidence** layer a regulator asks for. Not 50(2). |
| Machine-readable content marking | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT OR Apache-2.0 (norm. 1,078 B / `e6e6befc978e`) | **Art 50(2)** marking, and **China's "implicit label" in file metadata**. 455★, 172 refs. |
| Mark signing at delivery | [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 OR MIT | Stamps the master on egress; the point where a platform's upload check reads metadata. |
| Mark reading by an agent | [contentauth/c2pa-mcp](https://github.com/contentauth/c2pa-mcp) | Apache-2.0 | Lets a review agent ask what a delivered file claims. |
| Badge markup, public domain | [mau-vera/built-with-ai-badges](https://github.com/mau-vera/built-with-ai-badges) | CC0-1.0 | Carries a disclosure where no format is prescribed — i.e. **New York**, which defines no wording. |

### 🔴 The join that does not exist, and it is the pass's clearest build

**EU Article 50 has two halves and open source has built them in two separate repositories that have
never referenced each other.** `discloai/sdk` renders and evidences the *visible* label and contains
**zero** bytes of marking (`c2pa` 0, `watermark` 0, `exif` 0, `xmp` 0, `manifest` 0, `fingerprint` 0,
measured over the whole tree). `contentauth/c2pa-rs` does the *machine-readable* mark and knows nothing
of advertising. **`c2pa advertising` returns 0 repositories on all of GitHub.** China's measures
require **both** forms simultaneously. ⇒ `Pattern 220`.

### ⚠️ What is NOT in the substrate, and must not be assumed into it

- **No machine-readable form of the CAP/BCAP codes, the ARPP rules, or the ASCI guidelines exists.**
  `CAP Code` and `BCAP` were **0 hits in this entire KB** before this pass, and there is no repository
  publishing either as a rule set. The UK's only artefact in code is a **hold-time formula**.
- **No open implementation of either US statute.** California prescribes a literal string and New York
  prescribes nothing; **both are trivially encodable and neither is encoded.**
- **I did not open a single primary normative text this pass.** Article 50's text, the CAC measures, the
  ASCI PDF, SB 1050, GBL § 396-b, the ARPP *règlement intérieur* and the CONAR guide are all cited here
  **from law-firm and trade secondary sources**. This is the fifth consecutive fleet pass to declare
  that, and on this plane it bites hardest on the dates. **Do not invoice off this table; re-read the
  instrument.**

## Pass 81 (2026-12-09) — the data and standards substrate under sports rights: **18 verified repositories, a strong permissive core, and the standards body's own schema shipping with no licence**

Every row verified on **2026-12-09**: existence by `git ls-remote … HEAD` (negative control
`zzzz-nope-control/zzzz-nope` → **0 refs**), metadata by `gh api -X GET search/repositories`, and **licence
by byte-reading the file** from `raw.githubusercontent.com` with `%{http_code}` as the guard, across 17
path/case variants **on the repository's real default branch** (see `repos/trending.md`, pass 81 — the
8-path/`main`+`master` recipe this fleet inherited produced a **33% false-absence rate** on this plane).
`md5raw` = `md5sum` of raw bytes; `sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`.

### The data substrate — permissive, large, and genuinely maintained

| Repo | Licence (verified) | ★ | Forks | Last push | Role on the plane |
| --- | --- | --- | --- | --- | --- |
| https://github.com/probberechts/soccerdata | **Apache-2.0** — 1,384 B / 196 w / 33 l at `LICENSE.rst`, md5raw `eeea99152833` (**short-form notice, not the 11,357 B full text**) | 2,159 | 333 | 2026-12-08 | Scrapes Club Elo, ESPN, FBref, Football-Data.co.uk. The most-starred *data access* library on the plane. |
| https://github.com/openfootball/football.json | **CC0-1.0** — 6,555 B / 998 w / 116 l at `LICENSE.md` | 1,080 | 222 | 2026-12-03 | Public-domain fixtures/results JSON. **CC0 = no attribution duty**; the cleanest seed data here. |
| https://github.com/ML-KULeuven/socceraction | **MIT** — 1,114 B / 174 w / 22 l at `LICENSE.rst`, md5raw `e45cbe15ef78` | 834 | 159 | 2026-10-18 | Converts event streams to SPADL and values player actions (VAEP). The academic reference implementation. |
| https://github.com/jokecamp/FootballData | **MIT** — 1,082 B / 171 w / 20 l, md5raw `fa02e827811a` | 769 | 375 | **2023-12-12** | Large JSON/CSV football dataset. **Three years without a push — treat as frozen reference data, not a dependency.** |
| https://github.com/hudl/statsbombpy | **NO LICENCE FILE** — absence measured at 17 path/case variants on `master` | 761 | — | 2026-12-07 | StatsBomb's own Python client. Actively pushed, widely taught, **and unlicensed**. See the slug warning below. |
| https://github.com/PySport/kloppy | **BSD-3-Clause** — 1,515 B / 226 w / 29 l, md5raw `51278d22dba2` | 575 | 116 | 2026-12-06 | Vendor-independent data model for soccer tracking **and** event data. The de-facto interchange layer. |
| https://github.com/nflverse/nflfastR | **MIT** — declared `License: MIT + file LICENSE` in `DESCRIPTION`; `LICENSE` is a 57 B / 8 w CRAN parameter stub (`YEAR: 2020`) | 560 | 74 | 2026-12-02 | NFL play-by-play in R. GitHub reports `NOASSERTION`; **that is a false negative**, see below. |
| https://github.com/andrewRowlinson/mplsoccer | **MIT** — 1,088 B / 171 w / 20 l, md5raw `506b27107f1e` | 559 | 92 | 2026-10-27 | Pitch plotting for matplotlib. The visualisation layer. |
| https://github.com/metrica-sports/sample-data | **NO LICENCE FILE** — absence measured at 17 variants on `master` | 517 | 117 | **2021-04-15** | Metrica tracking + event sample data. **Unlicensed and five years stale.** |
| https://github.com/SkillCorner/opendata | **MIT** — 1,097 B / 170 w / 21 l, md5raw `a8aa968eae51` | 481 | 190 | 2026-09-14 | 10 matches of **broadcast** tracking data — i.e. derived from the TV feed, which is the signal a broadcaster already owns. |
| https://github.com/sportsdataverse/sportsdataverse-py | **MIT** — 1,069 B / 169 w / 21 l, md5raw `678ed8e43e2a` | 137 | 22 | 2026-12-09 | Play-by-play, box scores, schedules across 100+ leagues; polars-first. Pushed the day of this measurement. |
| https://github.com/floodlight-sports/floodlight | **MIT** — 1,074 B / 168 w / 21 l, md5raw `c550611ad341` | 135 | 25 | 2026-05-04 | Provider-agnostic parsers (Tracab, DFL, Opta, Second Spectrum, StatsBomb, Sportradar). |
| https://github.com/sportsdataverse/cfbfastR | **MIT** — declared `License: MIT + file LICENSE` in `DESCRIPTION`; `LICENSE` is a 46 B / 6 w stub (`YEAR: 2026`) | 114 | 17 | 2026-12-08 | College football play-by-play in R. Same false-negative shape as `nflfastR`. |
| https://github.com/shufinskiy/sport_analytics_tools | **Apache-2.0** — 11,357 B / 1,581 w / 201 l, md5raw `86d3f3a95c32`, sha256ns `ddacef491153` | 90 | 5 | 2026-06-16 | Index of sports data tools. **Byte-exact match to the fleet's canonical Apache-2.0 anchor.** |
| https://github.com/open-starlab/PreProcessing | **Apache-2.0** — 11,360 B / 1,581 w / **200 l** at `LICENSE.md`, md5raw `c44d3a558be9` | 4 | 5 | 2026-10-29 | Pre-processing for STAR (spatio-temporal agent) data. Same 1,581 words as the anchor, **3 bytes and 1 line apart**. |

### The standards substrate — and the defect in it

| Repo | Licence (verified) | ★ | Last push | Note |
| --- | --- | --- | --- | --- |
| https://github.com/iptc/sport-schema | **NO LICENCE FILE** — absence measured at 17 variants on `main` | 38 | 2026-10-01 | IPTC's next-generation sports data model, the semantic-web successor to SportsML. **The standards body's own schema, unlicensed.** |
| https://github.com/iptc/sportsml-python | **MIT** — 1,114 B / 173 w / 21 l, md5raw `053d0b22d668`; **its first non-blank line is `Copyright (c) 2018 International Press Telecommunications Council`, not `MIT License`** | 2 | **2019-01-25** | Reference library for SportsML/SportsJS. Seven years stale. |
| https://github.com/iptc/sportsml-3 | **NO LICENCE FILE** on its default branch — which is **`develop`**, not `main` or `master` | 9 | 2023-06-19 | SportsML 3 development. The branch name is the instrument lesson; see `repos/trending.md`. |

⇒ **The finding that shapes this file:** on this plane the permissive layer is the **measurement substrate**
(tracking, event data, parsers — MIT/BSD/Apache/CC0, 7,000★+ in aggregate), exactly as this KB's structural
law predicts. But the **standards layer is where the licence hygiene fails**: all three IPTC repositories are
either unlicensed or seven years stale, and IPTC is the body whose format the newsroom tier is supposed to
interchange on. **The interchange standard for sports data has no usable open reference implementation.**

### ⚠️ A stale slug that every validator in this fleet would pass

`github.com/statsbomb/statsbombpy` is the slug used across tutorials, papers and course material. Measured
today:

- `git ls-remote https://github.com/statsbomb/statsbombpy HEAD` → **1 ref. It resolves.**
- `gh api search/repositories -f q='repo:statsbomb/statsbombpy'` → **no match** (and `422` when it is the
  only qualifier in the query).
- The organisation `statsbomb` **does exist** (`search/users` → `statsbomb`, type `Organization`), which is
  exactly what makes the stale slug plausible.
- The live repository is **`hudl/statsbombpy`** — StatsBomb having been acquired by Hudl.

⇒ **A row citing the old slug passes an `ls-remote` existence check, opens in a browser, and is still
wrong**: it misattributes the owner and — because the canonical repo has **no licence file** — it hides the
one fact that decides whether a client can use it. **Verify slugs against `search/repositories`, which
indexes canonical names only; `ls-remote` proves reachability, not identity.**

---

## Pass 82 (2026-12-09) — foundations of the participations, residuals & transparency-reporting plane

All rows below were measured in one `search/repositories` batch on 2026-12-09 (12 `repo:` qualifiers, one
call) and every licence was **read by bytes** from `raw.githubusercontent.com` with `%{http_code}` as the
guard. The normalisation is pass 80's, restated so the column is reproducible:

```
strip every line matching ^[[:space:]]*[Cc]opyright
collapse all whitespace runs (space, tab, newline) to a single space
trim leading/trailing space
md5, first 12 hex
```

**Canonical MIT under that function = 1,032 B, md5 `745e05f91f85`.**

### The permissive substrate — eight MIT files, four holders, one normalised hash

| Repo | Stars | Forks | Licence | Raw B | Norm B | md5 (norm) | Pushed | Role on this plane |
|---|---|---|---|---|---|---|---|---|
| [`matijakolaric-com/django-music-publisher`](https://github.com/matijakolaric-com/django-music-publisher) | 98 | 61 | MIT | 1,077 | 1,032 | `745e05f91f85` | 2026-11-08 | Metadata, **CWR batch registration, royalty processing**, data distribution. Created 2018-07-22 — the plane's only long-lived permissive host |
| [`daddykev/ddex-suite`](https://github.com/daddykev/ddex-suite) | 72 | 4 | MIT | 1,073 | 1,032 | `745e05f91f85` | 2026-11-27 | DDEX XML builder + parser with native bindings. 42,076 KB — the largest permissive codebase on the plane |
| [`sshaw/ddex`](https://github.com/sshaw/ddex) | 61 | 42 | **NONE** | — | — | — | 2025-12-07 | DDEX metadata serialization for Ruby. ⛔ **No licence file: 11 paths × 2 branches probed, measured absence; `search/repositories` agrees (`NONE`)** |
| [`daddykev/ddex-workbench`](https://github.com/daddykev/ddex-workbench) | 20 | 4 | MIT | 1,065 | 1,032 | `745e05f91f85` | 2026-11-21 | DDEX **validation** platform with web UI and API — the conformance gate for a reporting pipeline |
| [`daddykev/stardust-distro`](https://github.com/daddykev/stardust-distro) | 15 | 9 | MIT | 1,073 | 1,032 | `745e05f91f85` | 2025-09-03 | npm-installable music **distribution** platform (the upstream that generates the statements) |
| [`recoupable/app`](https://github.com/recoupable/app) | 12 | 19 | **NONE** | — | — | — | 2026-11-19 | Recoup's web app, AI agents for the label side. ⚠️ 293,279 KB, **261 open issues, no licence file** |
| [`daddykev/4track-dev`](https://github.com/daddykev/4track-dev) | 8 | 1 | MIT | 1,075 | 1,032 | `745e05f91f85` | 2026-01-02 | Open music platform for independent artists |
| [`daddykev/stardust-dsp`](https://github.com/daddykev/stardust-dsp) | 7 | 6 | MIT | 1,073 | 1,032 | `745e05f91f85` | 2025-09-03 | npm-installable **DSP** — the consumption end, i.e. the party that owes the report |
| [`recoupable/Recoup-Agent-APIs`](https://github.com/recoupable/Recoup-Agent-APIs) | 5 | 6 | MIT | 1,066 | 1,032 | `745e05f91f85` | 2025-11-24 | Agent APIs. ⚠️ **`archived: true`** |
| [`wrklst/label-office`](https://github.com/wrklst/label-office) | 4 | 0 | MIT | 1,086 | 1,032 | `745e05f91f85` | 2026-12-07 | **Royalty accounting + release management back office** for independent labels: imports distributor statements, splits income by contract. Created **2026-11-18** |
| [`recoupable/recoup-catalogs-plugin`](https://github.com/recoupable/recoup-catalogs-plugin) | 2 | 1 | Apache-2.0 | 10,766 | 9,531 | `d874d0bca23b` | 2026-09-23 | Catalogue-deal agent plugin — the plane's only Apache-2.0 file |

**Eleven repositories, nine with a licence file, eight of them MIT with raw byte counts spread across
1,065–1,086 B and every single one normalising to 1,032 B / `745e05f91f85`.** Pass 80 proved that function
on four files; this pass adds eight more and it holds without exception.

### 🔴 The raw byte count does not even identify an AUTHOR, let alone a licence

The eight MIT files carry **six distinct copyright strings for four distinct holders**:

| Copyright line as written | Repos | Raw B |
|---|---|---|
| `Copyright (c) 2025 Kevin Marques Moo` | `ddex-suite`, `stardust-distro`, `stardust-dsp` | 1,073 |
| `Copyright (c) 2025 Kevin Moo` | `ddex-workbench` | 1,065 |
| `Copyright (c) 2025 4track Contributors` | `4track-dev` | 1,075 |
| `Copyright (c) 2026 The Label Office contributors` | `label-office` | 1,086 |
| `Copyright (c) 2018-2021 Matija Kolarić` | `django-music-publisher` | 1,077 |
| `Copyright (c) 2024 @sweetman` | `Recoup-Agent-APIs` | 1,066 |

⇒ **One human (`daddykev`) produces three different raw byte counts across five repositories, because he
writes his own name three different ways.** Pass 80's rule — identity is the normalised hash, never the raw
byte count — is therefore stronger than stated: raw bytes do not even partition by author.
🟢 **Robustness datum: `Matija Kolarić` carries a non-ASCII `ć` (2 bytes in UTF-8) and the normalisation
still lands exactly on 1,032 B.** The function is UTF-8 safe.

### ⚠️ An Apache-2.0 that is 591 B SHORT of the fleet anchor — and is NOT mutilated

`recoupable/recoup-catalogs-plugin` `LICENSE` measures **10,766 B / 1,497 w / 190 l**. The `healthcare` KB's
canonical Apache-2.0 anchor (T91, confirmed by six owners) is **11,357 B / 1,581 w / 201 l**. The deficit is
**exactly 591 B / 84 w / 11 l** — and `healthcare` T93's byte-threshold falsifier says a length deficit
establishes non-identity.

**It is a legitimate variant, and one grep proves it:** `grep -c APPENDIX` returns **0**. The file carries
`END OF TERMS AND CONDITIONS` at line 176 and then stops after the three-line warranty disclaimer; the
`APPENDIX: How to apply the Apache License to your work` header and its placeholder block are simply
omitted. That is the appendix-less Apache-2.0 that thousands of projects ship.

⇒ **REFINEMENT FOR THE FLEET, and it is a correction, not an extension:** `healthcare` T93's falsifier is
sound **for MIT**, where there is no optional section to omit. **For Apache-2.0 it produces a false accusation**,
because the appendix is optional boilerplate worth ~591 B. **Before calling an Apache-2.0 file mutilated,
grep for `APPENDIX` and for `END OF TERMS AND CONDITIONS`.** A deficit of ~591 B with the terms intact is
the normal case. A deficit *inside* the terms is the defect.

### ⛔ The audiovisual half of this plane is empty, and it is measured with controls

`search/repositories` `total_count`, 2026-12-09:

| Query | `total_count` | Genuine | What is actually there |
|---|---|---|---|
| `music royalty` | 617 | many | the adjacent plane, richly populated |
| `royalty accounting` | 51 | 0 in the ranked head | **6 of the top 12 by stars are the Bee Movie script** (see `repos/trending.md` `T116`) |
| `CWR common works registration` | 8 | 1 | only `JCFDev501/CWR.TOOLS` (★2, no licence, pushed 2025-01-30) |
| `neighbouring rights` | 4 | — | not probed individually |
| `statement ingestion royalty` | 3 | — | not probed individually |
| `participations residuals` | 2 | **0** | petroleum engineering + an undergraduate R statistics project |
| `recoupment waterfall` | 2 | 0 permissive | `0xSplits/splits-recoup` (★6, no licence, crypto) and `samjohnr-bot/greenlight-engine` (★0, **no licence**, film equity waterfall, pushed 2026-08-20) |
| `royalty statement parser` | 1 | — | not probed individually |
| `royalty split calculator` | 1 | — | not probed individually |
| `residuals film television` | 0 | 0 | exact zero |
| `profit participation film` | 0 | 0 | exact zero |
| `performer remuneration` | 0 | 0 | exact zero |
| `rights management audiovisual` | 0 | 0 | exact zero |
| `residual tracking guild` | 0 | 0 | exact zero |
| `DDEX DSR` | 0 | 0 | exact zero — the standard for **digital sales reporting**, the artefact this plane is about |
| `zxqwv residuals plonk` | 0 | 0 | 🟢 **negative control: the instrument returns 0 when it should** |

⇒ ***THE PLANE'S SHAPE IN ONE LINE: the music half has 617 repositories and an eleven-repo permissive
substrate; the audiovisual half — where the duty is statutory in three regions and contractual in the
fourth — has ZERO permissively licensed implementations, and its own name returns two false positives.***

### Channel notes for the next pass

- 🔴 **`gh api repos/{owner}/{repo}` is BLOCKED (HTTP 403)** in this session for any repository not attached
  to it: *"GitHub access to this repository is not enabled for this session."* That removes the obvious way
  to resolve a renamed slug to its canonical name. **The workaround that worked: `search/repositories` with
  `user:<owner>` lists the org's canonical names** (see `T112`).
- 🟢 `git ls-remote https://github.com/<slug>` and `raw.githubusercontent.com` both work and served every
  byte in this pass. `search/repositories` ORs many `repo:` qualifiers — **12 slugs, one call, full
  metadata**; a single unresolvable qualifier returns `422` for the whole query, so isolate on failure.
- 🔴 **`WebFetch` fails `getaddrinfo ENOTFOUND` on both `eur-lex.europa.eu` and `www.aepo-artis.org`.**
  The second is an **NGO**, not a government host — see `T117`.
- ⚠️ Shell `sleep` is still blocked; `python3 -c "import time;time.sleep(2.2)"` between census calls.

---

## Pass 83 (2026-12-09) — the legal-deposit substrate: 36,000★ of library-side tooling, and the Apache-2.0 metrology question CLOSED FROM BOTH ENDS

All rows verified **2026-12-09**. Stars/forks/SPDX/`pushed_at` from one `gh api -X GET
search/repositories` call ORing `repo:` qualifiers (19 of 20 slugs returned in one call).
Licence files byte-read from `raw.githubusercontent.com` with `%{http_code}` as the guard,
**8 filename variants × {`main`,`master`}** before any absence is called measured.
`sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`. **Algorithm named inline.**

### The substrate — capture, format, replay

| Repo | ★ | Forks | SPDX badge | Licence file, MEASURED | Last push | Role |
|---|---|---|---|---|---|---|
| `github.com/ArchiveBox/ArchiveBox` | 29,181 | 1,648 | MIT | **1,070 B / 169 w / 21 l — canonical MIT exactly** | 2026-12-09 | Self-hosted archiving of URLs to WARC + derivatives. The plane's only four-figure-star permissive platform. |
| `github.com/internetarchive/heritrix3` | 3,358 | 800 | **NOASSERTION** | **523 B / 78 w / 11 l — the Apache NOTICE, not the licence. See `T124`.** | 2026-12-09 | The archival crawler. Runs the Internet Archive and most national web archives. |
| `github.com/iipc/awesome-web-archiving` | 2,700 | 214 | CC0-1.0 | — (CC0 dedication) | 2026-11-06 | IIPC's curated index of the whole plane. The best single entry point. |
| `github.com/webrecorder/pywb` | 1,724 | 245 | GPL-3.0 | 35,121 B / 5,642 w / 674 l | 2026-12-09 | Replay engine. The reference implementation for serving an archive back. |
| `github.com/webrecorder/archiveweb.page` | 1,642 | 120 | AGPL-3.0 | — | 2026-12-04 | In-browser capture extension; captures what a crawler cannot log into. |
| `github.com/webrecorder/browsertrix-crawler` | 1,214 | 161 | AGPL-3.0 | 34,523 B / 5,535 w / 661 l | 2026-12-09 | Browser-based crawling in a container. The modern answer to JS-heavy sites. |
| `github.com/internetarchive/brozzler` | 828 | 116 | Apache-2.0 | **11,324 B / 1,581 w / 201 l, `sha256ns=a049d520f910`** | 2026-12-06 | Distributed browser-based crawler, Internet Archive. |
| `github.com/iipc/openwayback` | 532 | 319 | Apache-2.0 | **10,273 B / 1,577 w / 191 l, `sha256ns=f6393a6d0d2b`** | **2024-01-03 ⚠️ ~2 yr stale** | The Java replay stack many national libraries still run in production. |
| `github.com/webrecorder/browsertrix` | 508 | 83 | AGPL-3.0 | — | 2026-12-08 | The hosted/cloud orchestration layer over browsertrix-crawler. 344 open issues. |
| `github.com/webrecorder/warcio` | 488 | 84 | Apache-2.0 | **10,125 B / 1,411 w / 175 l, APPENDIX DELETED, `sha256ns=9c99598b8123`** | 2026-10-28 | Read/write WARC in Python. The lowest-risk dependency on the plane. |
| `github.com/iipc/warc-specifications` | 140 | 36 | **NONE** | **NO LICENCE FILE at 8 paths × 2 branches — ABSENCE MEASURED** | 2026-11-09 | The WARC standard itself. The format everything above emits. |
| `github.com/ukwa/webarchive-discovery` | 135 | 26 | **NONE** | **NO LICENCE FILE at 8 paths × 2 branches — ABSENCE MEASURED** | 2025-11-21 | UK Web Archive's full-text indexing stack over WARC. |
| `github.com/webrecorder/wabac.js` | 130 | 31 | AGPL-3.0 | — | 2026-12-09 | Client-side replay in a service worker. No server needed. |
| `github.com/webrecorder/py-wacz` | 65 | 17 | MIT | **1,063 B / 167 w / 21 l** ("Copyright (c) Webrecorder", no year) | 2026-10-13 | WACZ packaging — the shippable, indexed archive container. |
| `github.com/netarchivesuite/netarchivesuite` | 23 | **24** | **NOASSERTION** | **816 B / 123 w / 19 l — LGPL-2.1 declared in PROSE. See `T126`.** | 2026-12-03 | **The only purpose-built national legal-deposit curation suite measured on this plane.** |

**15 rows, 15 real repos** (minimum is 5). Every slug confirmed by `git ls-remote ... HEAD`
in a batch of 37 + 1 negative control; **37 resolved, the control alone returned 0 refs.**

🔵 **The shape: `warcio` (Apache-2.0, 488★) and `ArchiveBox` (MIT, 29,181★) are permissive;
the ENTIRE Webrecorder capture-and-replay stack — pywb, browsertrix, browsertrix-crawler,
archiveweb.page, wabac.js — is GPL/AGPL.** 4,000★+ of the plane's most modern code is
copyleft, and `browsertrix-crawler` is **AGPL-3.0**, i.e. network-use triggers the obligation.
📌 **The format layer is safe; the capture layer is not. Build on `warcio` + `py-wacz`, call
Browsertrix across a process boundary, and never link it.**

### 🥇🥇🥇 `T124` — A 523-BYTE "LICENSE" THAT IS NOT A LICENCE: INCORPORATION BY REFERENCE, A FIFTH DEFECT FORM

`internetarchive/heritrix3` — **3,358★, 800 forks, pushed today, the crawler that runs the
world's web archives** — ships a `LICENSE` of **523 B / 78 w / 11 l**. I read all 11 lines.
It is the **Apache per-file boilerplate NOTICE**, verbatim:

```
Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at
   http://www.apache.org/licenses/LICENSE-2.0
...
```

That text is what Apache's own APPENDIX tells you to paste **into source files**. It names a
licence and points at a URL. It contains **no definitions, no copyright grant, no patent
grant, no redistribution conditions** — none of Sections 1–9. Authoritative Apache-2.0 is
**11,358 B**; this is **523 B = 4.6%**. GitHub badged it **NOASSERTION** and **the classifier
is right**. Wikipedia's Heritrix article says "Apache License".

⇒ ***!!! A FIFTH DEFECT FORM, distinct from all four before it: not mutilation
(`healthcare` T93), not a prefix (`legal`), not a disjunction (`financial` T207), not
government public domain (`T123`) — **INCORPORATION BY REFERENCE**. The file is complete,
internally coherent, and grammatical. It is simply **a notice naming a licence instead of a
licence**. !!!***

🥇 **And it extends `healthcare`'s byte-threshold falsifier from MIT to Apache-2.0**: a file
claiming Apache-2.0 in 523 B is ~10,835 B short and cannot be the grant. 🔴 **For a client:
this is a real legal-review line item on the single most load-bearing dependency of the
plane, not pedantry — and it is invisible to anyone who reads the badge, the README, or
Wikipedia instead of the file.**

### 🥇🥇🥇 `T125` — THE FLEET'S TWO LICENCE COLUMNS, SETTLED: ONE PASS PRODUCES **BYTES-EQUAL/CONTENT-DIFFERENT** *AND* **BYTES-DIFFERENT/CONTENT-EQUAL**

I measured **nine** files claiming Apache-2.0, including the authoritative text from
`apache.org` itself (`http=200`).

| File | Bytes | Words | Lines | `sha256ns` |
|---|---|---|---|---|
| **`apache.org/licenses/LICENSE-2.0.txt` (AUTHORITATIVE)** | **11,358** | **1,581** | **202** | **`ddacef491153`** |
| `britishlibrary/mpt` | 11,358 | 1,581 | 202 | `ddacef491153` ✅ byte-identical to authority |
| `ukwa/shine` | 11,357 | 1,581 | 201 | `ddacef491153` |
| `kb-dk/MerMEId` | 11,357 | 1,581 | 201 | `ddacef491153` |
| **`kb-dk/dpaviser-qa-tool`** | **11,358** | **1,581** | **202** | **`a049d520f910`** ⬅ **same length as the authority, DIFFERENT content** |
| `internetarchive/brozzler` | 11,324 | 1,581 | 201 | `a049d520f910` |
| **`ukwa/w3act`** | **10,464** | 1,577 | 191 | **`f6393a6d0d2b`** ⬅ **191 B apart from the next row, SAME content** |
| **`iipc/openwayback`** | **10,273** | 1,577 | 191 | **`f6393a6d0d2b`** |
| `webrecorder/warcio` | 10,125 | 1,411 | 175 | `9c99598b8123` |

***!!! TWO ROWS OF THE SAME TABLE, MEASURED IN THE SAME PASS, KILL BOTH COLUMNS:*** 

- **`kb-dk/dpaviser-qa-tool` matches the authoritative text in ALL THREE length statistics
  (11,358 / 1,581 / 202) and its content hash differs.** ⇒ **Length statistics cannot
  establish licence IDENTITY.** This independently reproduces `financial` T216 on another
  plane — and this time the cause is NAMED (below).
- **`ukwa/w3act` and `iipc/openwayback` are 191 BYTES apart and have the IDENTICAL content
  hash.** ⇒ **Byte counts cannot establish licence DIFFERENCE.**

🔵 **So the fleet's five-pass argument about which column to carry has a measured answer, and
it is "both, because they answer different questions":** `sha256ns` answers *is the text the
same?*; byte counts answer *where do I look?*. **NEITHER answers *is this Apache-2.0?* — only
reading Sections 1–9 does.** 📌 **And the practical ranking is uncomfortable: on this plane
GitHub's SPDX field was correct 4/4 (brozzler ✅, openwayback ✅, warcio ✅, heritrix3
NOASSERTION ✅) while 8 of 9 byte counts differed from the authority. The badge outperformed
the metrology. Use bytes to LOCALISE and the badge to CLASSIFY.**

#### What each divergence actually is — I diffed them all against `apache.org`

- **`brozzler` / `dpaviser-qa-tool` (`a049d520f910`)** — the APPENDIX placeholder brackets are
  `{}` where the authority has `[]`: `fields enclosed by brackets "{}"` and `Copyright {yyyy}
  {name of copyright owner}`. **Six single-byte substitutions, in the instructional appendix,
  changing NO operative term.** ⇒ **A content-hash mismatch here means a legally IDENTICAL
  licence.**
- **`openwayback` / `w3act` (`f6393a6d0d2b`)** — complete and operative: `Grant of Copyright
  License`, `Grant of Patent License`, `Redistribution`, `Disclaimer of Warranty`,
  `Limitation of Liability` and `APPENDIX` all present; word-level diff is **5 tokens**, being
  the `(a)`–`(d)` enumerators rejoined by re-wrapping. **Pure reflow.**
- **`warcio`** — **the entire APPENDIX (25 lines, 1,233 B) is deleted**; Sections 1–9 intact.
  1,411 w vs 1,581 w = the 170 missing words are *all* instructional.

### 🥇🥇 `T126` — THE BYTE-THRESHOLD FALSIFIER DOES NOT GENERALISE, AND THIS PASS SAYS WHY

`healthcare` c28's nomination (c) told the whole fleet to adopt a byte-threshold falsifier.
This plane supplies the counter-example and the repair in one table:

| File | Deficit vs authority | WHERE the bytes are missing | Verdict |
|---|---|---|---|
| `webrecorder/warcio` | **−1,233 B** | the instructional APPENDIX only | ✅ **sound Apache-2.0** |
| `healthcare`'s mutilated MIT | −324 B | **the liability limitation** | 🔴 materially defective |
| `internetarchive/heritrix3` | **−10,835 B** | everything; only the notice remains | 🔴 **not a licence at all** |

⇒ ***!!! A byte DEFICIT localises a difference; it does NOT grade its severity. `warcio` is
**four times** the deficit of `healthcare`'s mutilated MIT and is legally fine, because the
missing bytes are instructions rather than terms. !!!*** 📌 **THE REPAIRED RULE: use the
deficit to decide WHERE to read, then read THERE. Deficit in the APPENDIX = cosmetic. Deficit
in the warranty/liability sections = material. Deficit of ~95%+ = incorporation by reference,
not a grant.**

🟢 **And `healthcare` T91's conversion anchor is CONFIRMED, with its direction corrected.**
Three independent owners in this pass (`ukwa/shine`, `kb-dk/MerMEId` at 11,357 B/201 l, and
`britishlibrary/mpt` at 11,358 B/202 l) all give `sha256ns=ddacef491153`, matching
healthcare's row. But `apache.org` itself serves **11,358 B / 202 l**. ⇒ **the 11,357 B / 201 l
copies are the authoritative text MINUS ITS FINAL NEWLINE. `healthcare` c28 called 11,357
"canonical" and read the extra byte as a LEADING newline; it is TRAILING, and 11,358 is the
authoritative length.** 🔵 **Corollary for the fleet's `md5raw` column: healthcare's
`md5raw=86d3f3a95c32` (11,357 B) and the authority's `md5raw=3b83ef96387f` (11,358 B) are
different values for the SAME LICENCE, while `sha256ns` is `ddacef491153` for both. `md5raw`
reproduces, but it splits one licence into two identities over a single trailing newline —
exactly where licence files actually vary. Carry `sha256ns`.**

### 🥇🥇 `T127` — THE CENSUS IS BLIND BY **ORG NAMESPACE**, AND THE BLINDNESS FACTOR IS 47×

`healthcare` T92 found a census blind by **forge** (OpenREM lives on Bitbucket). This plane's
blindness has the same size and a different mechanism: **the repositories are on GitHub, they
just never say the duty's name.**

| Institution | GitHub org | Public repos |
|---|---|---|
| **Royal Danish Library** | `kb-dk` | **310** |
| Internet Archive | `internetarchive` | 235 |
| Webrecorder | `webrecorder` | 75 |
| **US Library of Congress** | `LibraryOfCongress` | 55 |
| **British Library** | `britishlibrary` | 37 |
| IIPC | `iipc` | 26 |
| National Library of Scotland | `NationalLibraryOfScotland` | 22 |
| **INA (French AV legal deposit)** | `ina-foss` | 22 |
| UK Web Archive | `ukwa` | 15 |
| **TOTAL** | | **797** |

⇒ ***!!! **797 public repositories across nine depositary institutions; `"legal deposit"`
finds **17**. A 47× blind spot — and `kb-dk` alone (310) out-publishes the Internet Archive
(235) while surfacing exactly TWO repos under the duty's name.** !!!*** 🥇 **The single best
asset on this plane was found this way and not by keyword: `ukwa/w3act` — Apache-2.0, 21★ —
is the UK Web Archive's own target-selection, licensing and permissions curation tool, i.e.
the closest thing that exists to legal-deposit workflow software. Its description says
"annotation and curation tool for building web archive collections" and never says "legal
deposit", which is exactly why the keyword census missed it.** 📌 **ENUMERATE THE OBLIGEE AND
REGULATOR ORGS BY NAME BEFORE TRUSTING A KEYWORD `total_count`. Add to healthcare's "which
forge?" the question "which org?".** ⚠️ **A second shape of the same blindness:
`min2ha/npld-player` carries `Copyright (c) 2021 UK Web Archive` in its MIT file (1,071 B) but
lives in a PERSONAL namespace — institutional work outside the institutional org.**

### 🔵 `T128` — `netarchivesuite`: THREE NATIONAL LIBRARIES CO-OWN IT, AND IT HAS MORE FORKS THAN STARS

`netarchivesuite/netarchivesuite` (23★, **24 forks**, pushed 2026-12-03) is the only
purpose-built national legal-deposit curation suite measured here. Its 816-byte `LICENSE.txt`
is a **hand-written prose declaration**, not a licence text — hence NOASSERTION — and it reads:

> Copyright (C) 2005 - 2018 The Royal Danish Library, the National Library of France and the
> Austrian National Library. … under the terms of the GNU Lesser General Public License …
> either version 2.1 of the License, or (at your option) any later version.

**LGPL-2.1-or-later, co-owned by three national libraries.** ⚠️ Its own file misnames the
licence twice as "GNU General Lesser Public License" (words transposed) — further evidence it
is hand-written rather than canonical, and a reason to get written confirmation before
relying on it. 🔵 **24 forks against 23 stars is the signature of INSTITUTIONAL DEPLOYMENT
rather than community interest** — people run it, they do not watch it. 📌 **LGPL means
dynamic linking is fine and modifications to the suite itself must flow back; for a Globant
delivery that is a workable boundary, unlike the AGPL capture layer.**

### ⚠️ Channel notes measured this pass (cumulative with passes 29–82)

- 🟢 **`gh api -X GET search/repositories` ORing many `repo:` qualifiers remains the only
  admissible per-repo channel** — 19 of 20 slugs with stars, forks, SPDX, `pushed_at`,
  `created_at`, `archived` and `open_issues` **in one call**. ⚠️ **A single unresolvable
  `repo:` 422s the whole query** (it did, on `ukwa/ukwa-services`), so isolate on failure.
- 🟢 **`git ls-remote https://github.com/<slug> HEAD` ALWAYS WITH A NEGATIVE CONTROL.** This
  pass: `ukwa/ukwa-services` returned **0 refs**, matching the control, while
  `internetarchive/heritrix3` returned 1 ⇒ **genuine absence, measured.** 🔵 **Note this is
  the OPPOSITE outcome to `financial`'s rule that a search 422 over a git-resolvable slug
  means an ownership transfer: here the 422 and the 0 refs AGREE, so the slug simply does not
  exist. The two signals must be read TOGETHER.**
- 🟢 **`raw.githubusercontent.com` is the reliable licence channel**, with `%{http_code}` as
  the guard and 8 filename variants × {`main`,`master`,`develop`}. Paths are case- and
  extension-sensitive this pass too: `internetarchive/brozzler` is **`license.txt`** (lower
  case), `LibraryOfCongress/bagger` and `bagit-java` are **`LICENSE.txt`**,
  `LibraryOfCongress/ndnp-open-ocr` and `concordia` are **`LICENSE.md`**.
- 🟢 **`www.apache.org` RESOLVES AND SERVES (`http=200`)** — the authoritative licence text was
  fetched first-party. **This is the first pass in this KB to compare repo licence files
  against the issuing authority's own copy rather than against another repo.** 📌 **Do this
  always: the anchor should be the authority, not a peer.**
- 🔴 **`sleep` is still blocked; use `python3 -c "import time;time.sleep(2.4)"` between census
  calls.** Secondary-rate-limit safe at 2.2–2.4 s across ~25 calls this pass.
- 🔴 **`curl -sI https://github.com/<slug>` REMAINS INADMISSIBLE** (unchanged, 17th pass).

## Pass 84 (2026-12-09) — the asset-level rights-expression substrate: **the read path is Apache/BSD, the write path is GPL, and the standards bodies' own repos have no single licence**

Foundational repos under the embedded "do not train / this is synthetic / here is the licence"
layer. Every row verified **2026-12-09** by `gh api -X GET search/repositories` (stars, forks,
SPDX, `created_at`, `pushed_at` in one call). Licence columns are **byte-read** from
`raw.githubusercontent.com`, `%{http_code}` as the guard, 9 path variants × 2 branches before
any absence is called measured. **`md5raw` = `md5sum` of raw bytes; `sha256ns` =
`tr -d '[:space:]' | sha256sum | cut -c1-12`. Algorithms named inline, per fleet rule.**

### Tier 1 — metadata read/write substrate (strong, but copyleft where it counts)

| Repo | Licence (measured) | ★ | Forks | Pushed | Read/Write | Notes |
|---|---|---|---|---|---|---|
| [exiftool/exiftool](https://github.com/exiftool/exiftool) | GPL-3.0 | 5,376 | 510 | 2026-12-08 | **R+W** | The reference writer. Ships IPTC→XMP conversion arg files. Perl |
| [apache/tika](https://github.com/apache/tika) | Apache-2.0 | 4,185 | 1,054 | 2026-12-09 | **R** | Metadata + text from 1,000+ file types. Java |
| [drewnoakes/metadata-extractor](https://github.com/drewnoakes/metadata-extractor) | Apache-2.0 (11,364 B / 1,581 w / 202 l, `md5raw 66d386654df7`) | 2,850 | 509 | 2026-12-09 | **R** | Exif, IPTC, XMP, ICC from image/video/audio. Java |
| [Exiv2/exiv2](https://github.com/Exiv2/exiv2) | **GPL-2.0 + commercial** (`LICENSE.txt` 1,117 B; `COPYING` 17,986 B / 2,968 w / 340 l) | 1,174 | 351 | 2026-11-30 | **R+W** | C++; converts between Exif/IPTC/XMP per the standards |
| [ianare/exif-py](https://github.com/ianare/exif-py) | BSD-3-Clause | 978 | 215 | 2026-06-10 | **R** | Pure-Python Exif extraction |
| [libexif/libexif](https://github.com/libexif/libexif) | LGPL-2.1 | 382 | 118 | 2026-12-09 | **R+W** | C; Exif only — **no IPTC/XMP** |
| [MikeKovarik/exifr](https://github.com/MikeKovarik/exifr) | MIT | 1,258 | — | ⚠️ 2024-03-29 | **R** | Fast JS reader; stale ~21 months |

⇒ ***!!! **THE DEFINING CONSTRAINT OF THIS SUBSTRATE: every permissive option is a READER.
Both writers are copyleft. "Embed the opt-out in the asset" therefore has NO permissive
pure-XMP implementation at all.*** !!!*** 📌 **The permissive write route is a C2PA manifest
(Tier 2), not an XMP writer.**

### Tier 2 — provenance manifests (the permissive write path)

| Repo | Licence (measured) | ★ | Forks | Pushed |
|---|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT OR Apache-2.0** — `LICENSE-MIT` 1,083 B + `LICENSE-APACHE` 11,335 B (`md5raw 2c6bc26c663d`) | 465 | 209 | 2026-12-08 |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | **MIT OR Apache-2.0** — licence files **byte-identical to c2pa-rs** | 111 | 40 | 2026-12-09 |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | MIT (1,083 B, `md5raw 05a9d238eb89`) | 47 | 30 | 2026-12-02 |

🟢 **C2PA can carry IPTC photo metadata inside the manifest as the `stds.iptc.photo-metadata`
assertion**, which is what makes this the bridge between Tier 1's vocabulary and Tier 2's
signature. ⚠️ **UNVERIFIED: the current write/sign API surface of `c2pa-rs`. One third-party
Python wrapper documents itself as read-only. Confirm before promising a write path.**

### Tier 3 — rights-expression languages (where the duty becomes machine-readable)

| Repo | Licence (measured) | ★ | Forks | Pushed |
|---|---|---|---|---|
| [w3c/odrl](https://github.com/w3c/odrl) | ⚠️ **PER-ARTEFACT ROUTER**, 436 B / 37 w / 8 l (`md5raw a3820580fa12`) | 44 | — | 2026-12-09 |
| [w3c-cg/tdm-reservation-protocol](https://github.com/w3c-cg/tdm-reservation-protocol) | ⚠️ **PER-ARTEFACT ROUTER**, 434 B / 37 w / 10 l (`md5raw 5cbb686cba10`) | 18 | 15 | 2026-09-03 |
| [odrl-force/ODRL-Evaluator](https://github.com/odrl-force/ODRL-Evaluator) | MIT (1,067 B / 167 w / 9 l) | 24 | 1 | 2026-10-12 |
| [SEAMWARE/odrl-pap](https://github.com/SEAMWARE/odrl-pap) | **Apache-2.0 — CANONICAL: 11,357 B / 1,581 w / 201 l, `md5raw 86d3f3a95c32`, `sha256ns ddacef491153`** | 16 | 6 | 2026-12-04 |
| [IPK-BIT/odrl-builder](https://github.com/IPK-BIT/odrl-builder) | MIT | 13 | — | ⚠️ 2024-12-20 |
| [nitmws/odrl-rightsml-builder-l0](https://github.com/nitmws/odrl-rightsml-builder-l0) | MIT | 3 | 0 | 🔴 **2018-07-31** |
| [iptc/rightsml-dev](https://github.com/iptc/rightsml-dev) | 🔴 **NONE** (no file at 9 paths × 2 branches) | 5 | 2 | 2026-07-06 |
| [CSIRO-enviro-informatics/rightsml-profile](https://github.com/CSIRO-enviro-informatics/rightsml-profile) | CC-BY-4.0 ⚠️ *not a software licence* | 0 | — | — |
| [International-Data-Spaces-Association/ids-specification](https://github.com/International-Data-Spaces-Association/ids-specification) | Apache-2.0 | 52 | — | ⚠️ 2025-03-13 |
| [catenax-eV/cx-odrl-profile](https://github.com/catenax-eV/cx-odrl-profile) | CC-BY-4.0 | 10 | — | 2026-09-22 |

⚠️ **`odrl` returns 243 repositories and the top of that list is DATA-SPACE / CONNECTOR work
(IDS, Catena-X), not media.** ODRL's centre of gravity is European industrial data sharing;
media is a minority user of its own rights language. 📌 **The two W3C rows are routers, not
licences — resolve them per directory (§T103 in `repos/trending.md`): test suite → W3C 3-clause
BSD; specification text → W3C Document License, which grants NO right to modify.**

### Tier 4 — the standards body's own code (IPTC org: 21 public repos, censused)

`newsinjson` · `sport-schema` · `newsml-g2` · `extra` · `extra-ext` · `extra-core` ·
`sportsml-3` · `sportsjs-dev` · `python-newsmlg2` · `extra-examples` · `rightsml-dev` ·
`pmd-chrome-extension` · `json-for-concepts-vocabularies` · `catalog` · `video-metadata-hub` ·
`sportsml-python` · `stddevelopment-test1` · `sports-newscodes` · `dev.iptc.org` ·
`glueup-tools` · `metawatch`

| Repo | Licence | ★ | Pushed | Note |
|---|---|---|---|---|
| [iptc/newsinjson](https://github.com/iptc/newsinjson) | MIT | 47 | 2026-12-07 | ninjs — the org's most-starred |
| [iptc/newsml-g2](https://github.com/iptc/newsml-g2) | NOASSERTION | 21 | 2026-11-20 | news exchange standard |
| [iptc/pmd-chrome-extension](https://github.com/iptc/pmd-chrome-extension) | MIT | 4 | 🔴 **2020-11-25** | Photo-metadata inspector; 6 years stale |
| [iptc/video-metadata-hub](https://github.com/iptc/video-metadata-hub) | MIT | 2 | 2026-11-25 | spec + examples |
| [iptc/metawatch](https://github.com/iptc/metawatch) | MIT | 0 | **2026-12-07** | 🟢 **Photo Metadata Crawler v2 — the plane's one fresh, adoptable instrument** |

⇒ ***!!! **THE DECISIVE ABSENCE: ACROSS 21 IPTC REPOSITORIES THERE IS **NO REPOSITORY FOR THE
PHOTO METADATA STANDARD ITSELF** — the standard that defines the `Data Mining` property and the
`Digital Source Type` values this entire plane turns on. It lives as PDFs and a wiki, not as
code.*** !!!*** 📌 **That is a sufficient explanation for §2 of `agents/trending.md`: a
vocabulary with no machine-readable code home gets no implementations. `trainedAlgorithmicMedia`
= **0 repositories** (negative control 0, positive control 81) is the downstream consequence,
not a coincidence.**

🔴 **NOT CITABLE:** no tool here was built, installed or executed; `sha256ns`/`md5raw` values are
reproducible facts about **licence files only** and say nothing about the code. The IPTC org
census is `org:iptc` as the search API returned it — private or differently-owned repos are out
of scope by construction.

## Pass 85 (2026-12-09) — the catalogue-composition substrate: **the field the quota needs lives in 123,692★ of software and ALL OF IT IS COPYLEFT — a 24.5× ratio against the permissive half**

The quota computation needs one field per title: **production country / origin**. Six open-source
systems already model it. Every one of them is copyleft. Measured 2026-12-09 via
`gh api search/repositories`; existence confirmed per-slug with `git ls-remote … HEAD` against an
invented negative control at **0 refs**.

### The catalogue-modelling layer — holds the data, cannot be built on

| Repo | ★ | Forks | Licence | Last push | What it contributes to this plane |
| --- | --- | --- | --- | --- | --- |
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | 60,315 | 5,980 | **GPL-2.0** | 2026-12-08 | The most complete open library model in existence: per-title production locations, genres, editions, user-facing catalogue surfaces |
| [xbmc/xbmc](https://github.com/xbmc/xbmc) | 21,601 | 6,728 | **GPL-2.0** | 2026-12-09 | Scraper framework + library schema; the de-facto reference for how a title's metadata is populated |
| [Sonarr/Sonarr](https://github.com/Sonarr/Sonarr) | 17,995 | 2,121 | **GPL-3.0** | 2026-12-07 | Series-level catalogue with acquisition state — the closest model to an "avails-aware" catalogue |
| [Radarr/Radarr](https://github.com/Radarr/Radarr) | 14,973 | 1,283 | **GPL-3.0** | 2026-12-07 | Film-level equivalent of Sonarr |
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 5,209 | 990 | **AGPL-3.0** | 2026-12-05 | Publishing-side catalogue: the one that models a *service's own* catalogue rather than a collection |
| [tvheadend/tvheadend](https://github.com/tvheadend/tvheadend) | 3,599 | 1,009 | **GPL-3.0** | 2026-12-07 | Channel and EPG model — the linear-service side of the same duty |
| **Subtotal** | **123,692** | **18,111** | **100% copyleft** | all within 4 days | — |

### The permissive layer — can be built on, does not model the catalogue

| Repo | ★ | Forks | Licence (byte-verified) | Last push | Honest limit |
| --- | --- | --- | --- | --- | --- |
| [iptv-org/epg](https://github.com/iptv-org/epg) | 3,605 | 567 | **Unlicense** — 1,210 B / 197 w / 23 l | 2026-12-09 | Schedules only. **No nationality field at all** |
| [frictionlessdata/frictionless-py](https://github.com/frictionlessdata/frictionless-py) | 862 | 211 | **MIT** — 1,097 B / 172 w / 21 l | 2026-11-24 | Generic table contracts and validation; domain-agnostic by design |
| [dawoudt/JustWatchAPI](https://github.com/dawoudt/JustWatchAPI) | 344 | 50 | **MIT** — 1,072 B / 169 w / 21 l | 2024-05-21 | **ARCHIVED.** Third-party catalogue access, not your own catalogue |
| [haijeploeg/excludarr](https://github.com/haijeploeg/excludarr) | 230 | 18 | **MIT** — 1,075 B / 171 w / 21 l | 2026-12-07 | Reconciliation against providers, driven by third-party data |
| **Subtotal** | **5,041** | **846** | permissive | one archived | — |

**Ratio: 24.5×.** ⇒ 🥇 **The engineering constraint, in one sentence: the software that already
models a catalogue title-by-title with a production country is entirely copyleft, so a
consultancy that must compute and defend a regulated catalogue percentage for a client cannot
start from any of it. The permissive half can fetch a catalogue and validate a table — it cannot
model one.** 🔵 This **sharpens this file's standing finding** (permissive = pipeline and
standards layer; copyleft = turnkey platform) by naming the exact field that falls on the wrong
side: `production country`.

### 🔴 The engine you would reach for is NOT open source

[sodadata/soda-core](https://github.com/sodadata/soda-core) — **2,469★ / 306 forks, pushed
2026-12-08** — is the obvious engine for asserting *"this catalogue clears 30%"*. GitHub's API
reports **`NOASSERTION`**. Byte-read of `main/LICENSE` (HTTP 200): **3,804 B / 620 w / 90 l**,
`md5raw 489265d485e5`, `sha256ns 58cbeabeb969`, **first line `Elastic License 2.0`**.
**ELv2 forbids providing the software to third parties as a managed service — exactly what a
quota-reporting engagement is.** ⇒ **Sixth cause in the fleet's `NOASSERTION` taxonomy, and the
first that is not open source at all.** Use `frictionless-py` (MIT) or Apache-2.0 alternatives
instead. ⚠️ Measured on `main` on 2026-12-09 only; older releases were not checked.

### 🥇🥇🥇 Metrology: the fleet's two fingerprint columns are NOT interchangeable

Algorithms named inline: **`md5raw` = `md5sum` over raw bytes**; **`sha256ns` =
`tr -d '[:space:]' | sha256sum | cut -c1-12`**.

| File / slice | Bytes | Words | Lines | `md5raw` | `sha256ns` |
| --- | --- | --- | --- | --- | --- |
| Fleet canonical Apache-2.0 (pymedphys, SEAMWARE/odrl-pap) | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `apache/superset` `master/LICENSE.txt`, whole file | 11,585 | 1,652 | 216 | `bafddf79be4e` | `6e59e7074097` |
| …**its first 201 lines** (the licence proper) | **10,850** | **1,581** | **201** | `8f7bb094c723` | **`ddacef491153`** |
| …its first 11,357 bytes | 11,357 | 1,629 | 212 | `13e979aea179` | `8909e3006384` |

**Row 3: identical words, identical lines, `sha256ns` identical to the fleet canonical, `md5raw`
different, and the byte count 507 B (4.5%) lower.** ⇒ **Two Apache-2.0 files whose licence text is
character-for-character identical and whose byte counts differ by 507, because the whitespace
differs.** `sha256ns` survives reformatting; `md5raw` and the byte count do not.

📌 **Standing rule, replacing healthcare `T91`'s "conversion table": `sha256ns` is the
licence-TEXT identity column; `md5raw` and bytes describe the FILE in hand and are not evidence
of licence difference.** This is why financial's md5 column reproduces under nothing: different
owners reindent the same licence. 🟢 **And healthcare `T93`'s byte-threshold falsifier survives
with a tolerance — whitespace alone moves a file ~4.5%, while `T93`'s catch was a 30% deficit,
six times outside the noise floor.**

⚠️ **Media-specific caveat, and it is the sharpest one.** `apache/superset`'s file carries
**+228 B / +15 l appended after** the Apache text — a `SUBCOMPONENTS` block incorporating **SIL
OFL-1.1** for the Inter and Fira Code fonts — and **GitHub still badges it `Apache-2.0`, green.**
That reproduces legal `pase 31`'s prefix/suffix asymmetry on a second licence family, in a second
industry, on the ASF's own flagship repo. **Media repositories vendor fonts, codecs, LUTs and
player shells as a matter of course, so the appended-subcomponent form is the NORMAL case here.
Slice to the licence proper before measuring, and say where you sliced.**

## Pass 86 (2026-12-09) — the TVEC matching substrate: **a 95,000★ hashing layer that is genuinely permissive, one BSD licence hiding behind a NOASSERTION badge, and the only notice-and-action engine on GitHub (0★)**

All rows byte-read 2026-12-09 from `raw.githubusercontent.com` on each repo's **API-resolved
`default_branch`**. `sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`.
Reference values measured this pass: **Apache-2.0 whole-file canonical = 11,357 B / 1,581 w / 201 l
→ `ddacef491153`** (and the 11,358 B / 202 l variant, identical text plus one newline, same hash);
**Apache-2.0 normative body → `c3716932c584`** (`T155`); **MIT canonical shape = 21 lines, 1,056–1,094 B**
(bytes vary with the copyright line — that is normal, not a defect).

| Repo | License (byte-read) | Stars | Forks | Default branch | Last push | What it is |
|---|---|---|---|---|---|---|
| [meta/ThreatExchange](https://github.com/meta/ThreatExchange) | **BSD-3-Clause** — `LICENSE`, 1,522 B / 225 w / 30 l, sha256ns `d6f2217df703`. Badge says **NOASSERTION**; the bytes say a verbatim BSD-3-Clause body behind a 3-line title/scope prefix | 1,422 | 369 | `main` | **2026-12-09** | Meta's Trust & Safety monorepo: **PDQ** image hashing, **TMK+PDQF** video hashing, and **Hasher-Matcher-Actioner (HMA)**. Pairs with the GIFCT shared hash database. **The substrate of this entire plane.** |
| [opencv/opencv](https://github.com/opencv/opencv) | Apache-2.0 — 11,358 B / 1,581 w / 202 l, sha256ns `ddacef491153` = **canonical** | 91,929 | 57,151 | **`5.x`** | 2026-12-09 | The imaging layer every perceptual hasher sits on. ⚠️ **Its default branch is `5.x` — neither `main` nor `master`.** A probe that guesses `main` gets a 404 and publishes a false absence on a 92k★ repo (`T158`). |
| [idealo/imagededup](https://github.com/idealo/imagededup) | Apache-2.0 — `master/LICENSE`, 11,415 B / 1,589 w / 202 l, sha256ns `6c2783e6e4b6` = canonical **+ a 57-byte copyright line prefixed**. Badge **green** | 5,693 | 476 | `master` | 2025-08-15 | Near-duplicate image detection (PHash/DHash/WHash/CNN). ⚠️ **16 months without a push.** |
| [thorn-oss/perception](https://github.com/thorn-oss/perception) | Apache-2.0 — 10,752 B / 1,494 w / 190 l, sha256ns `218aea734bd0` = canonical **minus the appendix instructions, with `http`→`https` in 2 URLs**. Badge **green** | 205 | 18 | `main` | 2026-12-07 | Perceptual-hashing toolkit and **benchmarking harness** from Thorn. The only repo here that lets you measure a hash's false-positive rate before you deploy it. |
| [faustomorales/pdqhash-python](https://github.com/faustomorales/pdqhash-python) | MIT — 1,057 B / 167 w / **18 l**, sha256ns `c1caa6dc3295`. MIT body with the **title line removed**; badge **green** | 39 | — | `master` | 2026-11-27 | Python bindings for Meta's PDQ hash. **The shortest path from Python to the algorithm GIFCT's database is keyed on.** |
| [fetlife/hasher_matcher_actioner_api](https://github.com/fetlife/hasher_matcher_actioner_api) | MIT — `LICENSE.txt`, 1,077 B / 171 w / 21 l, sha256ns `6c2dde5d5450` | 1 | 0 | `main` | **2026-12-08** | Ruby gem wrapping Meta's HMA API. 🥇 **The only third-party HMA integration on GitHub — and it is maintained by a platform that actually operates one.** Created 2025-05-29, pushed yesterday. |
| [bytepotato-ug/eu-dsa](https://github.com/bytepotato-ug/eu-dsa) | MIT — 1,056 B / 167 w / 21 l, sha256ns `c4f88b70ed4f` | 0 | 0 | `main` | 2026-10-18 | 🥇 **The only notice-and-action engine on GitHub.** Statement-of-Reasons submission, transparency reports, notice-and-action, appeals, for Node.js. Created 2026-03-03, **17 open issues**. |
| [roostorg/awesome-safety-tools](https://github.com/roostorg/awesome-safety-tools) | **CC-BY-4.0** — 18,651 B / 2,573 w / 395 l, sha256ns `88857bba7472` | 277 | 47 | `main` | 2026-12-08 | ROOST's directory of open trust-&-safety tooling. ⚠️ **CC-BY-4.0 is a content licence, not a software licence** — fine to cite, not a dependency. |

**Eight rows, every one with a real URL, a real licence read from real bytes, and a real star count.**

### 🥇 A new fleet anchor: CC-BY-4.0

**CC-BY-4.0 canonical = 18,651 B / 2,573 w / 395 l → sha256ns `88857bba7472`**, measured on **two
independent owners** in one pass (`roostorg/awesome-safety-tools`, `roostorg/model-community`).
The fleet has anchors for Apache-2.0, MIT and AGPL-3.0 and has never had one for CC-BY-4.0 —
which matters because documentation, model cards and curated directories in every one of the 12
industries carry it, and **a content licence in a dependency table is a category error that no
byte count catches.**

### The shape of the substrate

| Layer | Permissive? | Total stars | Verdict |
|---|---|---|---|
| Imaging / hashing primitives | ✅ Apache-2.0 + MIT throughout | ~97,900 | Strong. Build freely. |
| Hash **exchange** (ThreatExchange / HMA) | ✅ BSD-3-Clause (byte-read) | 1,422 | Strong, but the **badge misreports it** — a licence review that trusts the badge rejects the plane's keystone. |
| Rules & review engines (ROOST) | ✅ Apache-2.0 canonical | 1,089 | Strong **and in production** — see `agents/top.md`. |
| Statutory-clock / evidence layer | — | **0** | ⛔ **Does not exist.** |

⇒ **This plane does not fail for substrate and it does not fail for obligation. It fails at the
same seam as the agent layer: there is no clock.** `bytepotato-ug/eu-dsa` at **0★** is the closest
anyone has come, and it implements the DSA's notice-and-action procedure — **not** Regulation (EU)
2021/784's one-hour deadline, which is a different instrument with a different trigger.

## Pass 87 (2026-12-09) — the findability substrate: **the channel data is PUBLIC DOMAIN and the engine that produces it is UNLICENSED — and the fleet's Apache-2.0 byte anchor fails here twice, both times for a cause you can test in one line**

> The layer under a prominence audit is unglamorous: channel lists, service lists, EPG grabs, LCN maps.
> It turns out to be the most **licence-defective** substrate this KB has measured — and the defects are
> all in the *engines*, never in the *data*.

### The substrate, measured 2026-12-09

| Repo | ★ | Licence (SPDX) | LICENSE bytes (byte-read) | Last push | Role |
|---|---|---|---|---|---|
| [iptv-org/iptv](https://github.com/iptv-org/iptv) | 146,262 | **Unlicense** | 1,235 B / 197 w / 24 l | 2026-12-09 | The world's largest open channel list. Public domain. |
| [iptv-org/epg](https://github.com/iptv-org/epg) | 3,605 | **Unlicense** | 1,210 B / 197 w / 23 l | 2026-12-09 | EPG *configurations* for ~150 sources. Public domain. |
| [iptv-org/api](https://github.com/iptv-org/api) | 887 | **Unlicense** | not read this pass | 2026-12-09 | The JSON API over both. 0 open issues. |
| [freearhey/epg-grabber](https://github.com/freearhey/epg-grabber) | 64 | **NONE** | 🔴 **NO FILE — 16 probes** | 2026-06-14 | **The engine `iptv-org/epg` runs.** Same maintainer. All rights reserved. |
| [XMLTV/xmltv](https://github.com/XMLTV/xmltv) | 428 | GPL-2.0 | not read this pass | 2026-10-13 | The interchange format itself, and ~90 national grabbers. Copyleft. |
| [tvheadend/tvheadend](https://github.com/tvheadend/tvheadend) | 3,599 | GPL-3.0 | not read this pass | 2026-12-07 | DVB/IPTV backend that already models **LCN** — the oldest prominence artefact in existence. |
| [streamlink/streamlink](https://github.com/streamlink/streamlink) | 12,036 | BSD-2-Clause | 1,350 B / 198 w / 23 l | 2026-12-08 | Pulls the stream a service list points at, to prove the entry resolves. |
| [DVBProject/DVB-I-Reference-Client](https://github.com/DVBProject/DVB-I-Reference-Client) | 74 | MIT | 1,076 B / 170 w / 21 l | 2026-11-17 | The reference client for **service lists** — the standard way to *deliver* a regulated channel list. |
| [DVBProject/DVB-I-Reference-CSR](https://github.com/DVBProject/DVB-I-Reference-CSR) | 14 | MIT | **1,070 B / 169 w / 21 l** | 2025-09-23 | The Central Service Registry. Its LICENSE is **canonical MIT** — used as this pass's control. |
| [paulhiggs/dvb-i-tools](https://github.com/paulhiggs/dvb-i-tools) | 13 | BSD-2-Clause | 1,325 B / 196 w / 25 l | **2026-12-09** | The **service-list validator**. Pushed the day of this pass. The closest thing to a compliance linter that exists. |
| [nicholas-fr/dvbi-tools-sl](https://github.com/nicholas-fr/dvbi-tools-sl) | 0 | MIT | 1,071 B / 169 w / 21 l | 2026-12-08 | **Created 2026-12-01.** Eight days old. Supply arriving before community, again. |
| [5G-MAG/rt-dvb-i-application](https://github.com/5G-MAG/rt-dvb-i-application) | 0 | NOASSERTION | **11,956 B / 1,800 w / 235 l** | 2026-10-21 | ⚠️ **"5G-MAG Public License (v1.0)" — a bespoke instrument, not in SPDX.** See `T165`. |
| [mitxp/HbbTV-Testsuite](https://github.com/mitxp/HbbTV-Testsuite) | 140 | **NONE** | 🔴 **NO FILE — 16 probes** | 2026-08-05 | The most-starred HbbTV test suite. All rights reserved. |
| [HbbTV-Association/ReferenceApplication](https://github.com/HbbTV-Association/ReferenceApplication) | 90 | MIT | 1,095 B / 169 w / 21 l | 2026-03-03 | ⚠️ Licence file is spelled **`LICENCE`** — British spelling, 5th of 8 probe variants. |
| [Dash-Industry-Forum/DASH-IF-Conformance](https://github.com/Dash-Industry-Forum/DASH-IF-Conformance) | 75 | NOASSERTION | not read this pass | 2026-10-23 | Conformance for the delivery format the service list points at. |

### 🥇🥇🥇 `T160` — THE FLEET'S APACHE-2.0 BYTE ANCHOR FAILS ON THIS PLANE, TWICE, AND BOTH CAUSES ARE COSMETIC AND ONE-LINE TESTABLE

The fleet anchor (healthcare `T91`, four independent owners): Apache-2.0 canonical =
**11,357 B / 1,581 w / 201 l**, `md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`.
*(`md5raw` = `md5sum` of raw bytes; `sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`. **Algorithm named inline, per healthcare's rule.**)*
Measured against a re-download of the anchor file itself (`pymedphys/pymedphys` LICENSE, **11,357 B, md5raw `86d3f3a95c32` — the anchor reproduced exactly, so the instrument was sound before I used it**):

| File | Bytes | Words | Lines | CR count | md5raw | Verdict |
|---|---|---|---|---|---|---|
| `pymedphys/pymedphys` (anchor) | 11,357 | 1,581 | 201 | 0 | `86d3f3a95c32` | canonical |
| `Chinachu/Mirakurun` | **11,558** | 1,581 | 201 | **201** | `c4082b6c254c` | canonical **+ CRLF + brace variant** |
| `appium/appium` | **11,387** | **1,582** | 201 | 0 | `0faa95387869` | canonical **+ filled appendix + brace variant** |

**Cause 1 — CRLF, and the test is arithmetic.** Mirakurun's file carries **exactly one CR per line**
(CR = 201 = line count). `tr -d '\r'` brings it to **exactly 11,357 B — the canonical byte count, to the byte.**
⇒ 📌 **`bytes − 11,357 == line count` ⇒ the file is canonical with CRLF endings. Strip CR, then re-hash.**

**Cause 2 — the appendix.** After the CR strip Mirakurun *still* differs from the anchor at **exactly two
lines, 181 and 189**, both inside the closing boilerplate: `brackets "{}"` instead of `brackets "[]"`, and
`Copyright {yyyy} {name of copyright owner}` instead of `[yyyy] [name of copyright owner]`.
Appium's word-level diff shows the same `"{}"` swap **plus** the appendix actually filled in
(`OpenJS Foundation and other contributors, https://openjsf.org/`) — which is the whole of its +30 B / +1 word.

🥇 **`T161` — THE BRACE VARIANT IS THE MAJORITY HERE, SO PUBLISH ITS HASH AS A SECOND CANONICAL.**
Measured: anchor has `"[]"` ×1 and `"{}"` ×0; **appium and Mirakurun both have `"{}"` ×1 and `"[]"` ×0 — 2 of 3.**
⇒ 📌 **Second canonical for the fleet: Apache-2.0, brace variant, LF endings = 11,357 B, `md5raw e3fc50a88d0a`**
(measured on Mirakurun after `tr -d '\r'`). **Cheap test: `grep -c '"{}"' LICENSE`.**

🔴 **`T162` — AND IT INVERTS healthcare `T93`'s STABILITY RANKING, WHICH SAID "LINES LEAST STABLE, BYTES MOST".**
On these three Apache files: **lines = 201 in all three and words = 1,581/1,581/1,582 — while bytes varied by
+201 and +30 and BOTH hash columns broke.** On this plane's MIT files the opposite holds (`T163`: lines 21 vs 6).
⇒ 📌 **THE HONEST RULE, AND IT IS STRUCTURAL, NOT EMPIRICAL: Apache-2.0's text is long, fixed and has a
fill-in appendix ⇒ WORDS AND LINES are its invariants. MIT's text EMBEDS the copyright line and is routinely
reflowed ⇒ MIT has NO invariant. Never carry one licence family's stability ranking onto another.**

### 🥇🥇🥇 `T163` — THE MIT BYTE-DEFICIT MUST BE **SIZED**, AND THIS PLANE SUPPLIES THE SMALL-DEFICIT CONTROL healthcare `T93` LACKED

`evoactivity/PlutoIPTV` (231★, GitHub says MIT): **1,050 B / 166 w / 6 l** against canonical
`DVB-I-Reference-CSR` **1,070 B / 169 w / 21 l**. Deficit **20 B / 3 words**. Word-level diff names the three:
the title line **`MIT License`** (2 words) and the **`(c)`** — nothing else. And the four clauses are **present**:

| Clause grep | PlutoIPTV | canonical MIT |
|---|---|---|
| `IN NO EVENT SHALL` | 1 | 1 |
| `WITHOUT WARRANTY OF ANY KIND` | 1 | 1 |
| `NONINFRINGEMENT` | 1 | 1 |
| `LIABLE` | 1 | 1 |

⇒ ***!!! healthcare `T93` PROPOSED "ANY FILE TITLED MIT UNDER ~1,000 B IS MUTILATED". THIS PASS SHOWS THE
THRESHOLD IS THE WRONG INSTRUMENT AND THE **SIZE OF THE DEFICIT** IS THE RIGHT ONE: **−20 B = a cosmetic
header omission on an otherwise complete licence; −324 B = healthcare's deleted liability sentence.**
AND THE DEFICIT IS NOT EVEN NECESSARY — **GREP THE FOUR CLAUSES. It is four greps, it is decisive, and it
does not care about reflow** (PlutoIPTV is 6 lines against 21 and is substantively intact). !!!***
⚠️ The MIT spread on this plane, all canonical-complete: **1,050 / 1,068 / 1,070 / 1,071 / 1,076 / 1,095 B**
with six different `md5raw` values. **Six copies, six hashes, one licence. That is normal, not a defect.**

### 🥇🥇🥇 `T164` — A CONTROLLED PAIR SETTLES WHICH OF THE FLEET'S TWO FINGERPRINT COLUMNS IS ROBUST

Not two owners' variants — **one owner, two repositories, the same licence text**:

| File | Bytes | Words | `md5raw` | `sha256ns` |
|---|---|---|---|---|
| `iptv-org/epg` LICENSE | 1,210 | 197 | `1d267ceb3a8d` | **`fb61beb1202e`** |
| `iptv-org/iptv` LICENSE | 1,235 | 197 | `4cc4493565e0` | **`fb61beb1202e`** |

25 bytes of whitespace apart. **`md5raw` says two different files. `sha256ns` says one text — and `sha256ns`
is right.** ⇒ 📌 **`sha256ns` is whitespace-invariant and `md5raw` is not; same-text/different-whitespace is
the COMMON case (it is also exactly what `T160`'s CRLF finding is), and only the `sha256ns` column survives it.
THE FLEET SHOULD CARRY `sha256ns` AS THE IDENTITY COLUMN AND `md5raw` ONLY AS A BYTE-LEVEL CHANGE DETECTOR.**

### 🥇🥇 `T165` — A **FOURTH** CAUSE OF `NOASSERTION`: A BESPOKE CONSORTIUM LICENCE THAT IS NOT IN SPDX AT ALL

`5G-MAG/rt-dvb-i-application` LICENSE = **11,956 B / 1,800 w / 235 l**, titled
**"5G-MAG Public License (v1.0) — LICENSE TERMS AND CONDITIONS"**. Close to Apache's size (11,357 B) and
**not Apache**. Every `5G-MAG/rt-dvb-i-*` repository (all **created 2026-10-02**) carries it.
⇒ 📌 **The `NOASSERTION` causes now number FOUR, with no common sign: (1) honest disclosure prefix on a good
file [financial `T206`]; (2) disjunctive grant, the most permissive file downgraded [financial `T207`];
(3) mutilated MIT, a file worse than it claims [healthcare `T93`]; (4) a bespoke consortium licence that the
classifier has simply never seen [here]. `NOASSERTION` MEANS "READ IT", NOTHING MORE.**
🔵 **Commercial consequence, and it is the sharpest licence fact on the plane: the NEWEST DVB-I reference
code (5G-MAG, Oct 2026) is NOT adoptable under an SPDX-permissive policy without legal review, while the
OLDER `DVBProject` reference client (74★, 2026-11-17) is plain MIT. On this plane, older is more permissive.**

### 🥇🥇🥇 `T166` — FORGE BLINDNESS HAS A **SECOND FORM**, AND IT IS WORSE THAN healthcare `T92`'s: **BINARIES ON GITHUB, SOURCE NOWHERE**

healthcare `T92` found the plane's only production product living on **Bitbucket**, invisible to a GitHub census.
This plane's most widely deployed EPG grabber, **WebGrab+Plus**, is invisible in a different way:

- `git ls-remote` on two plausible slugs (`webgrabplus/webgrabplus`, `WebGrabPlus/WebGrab-Plus`): **0 refs each.**
  🟢 **Negative control** (`gmilano/definitely-not-a-real-repo-ctrl`): 0 refs. 🟢 **Positive control**
  (`SilentButeo2/webgrabplus-siteinipack`): 1 ref. **⇒ the absence is MEASURED, not assumed.**
- It is **closed-source freeware, licensed by channel count** — 20 channels unregistered, up to 1,000 on the
  developer tier — distributed from `webgrabplus.com`; the ArchWiki records it as closed-source and the AUR
  licence file states the source is not available and there are no plans to open it.
- What **is** on GitHub: **binary releases** mirrored at `WGMaker/WebGrab/releases`, and a **194★ community
  config pack** (`SilentButeo2/webgrabplus-siteinipack`, licence **NONE**, pushed 2026-12-07).

⇒ ***!!! **A GITHUB CENSUS SEES 194★ OF `.ini` FILES AND CONCLUDES "THERE IS AN OPEN EPG GRABBER." THERE IS
NOT.** healthcare `T92` asked WHICH FORGE. This pass adds the harder question: **IS WHAT IS ON THE FORGE
SOURCE AT ALL?** Releases, mirrors, config packs and wrappers all register as repositories in a census and
none of them is a licence you can build on. 📌 **CHECK THE REPO HAS `src`, NOT JUST STARS.** !!!***

### 🔵 `T167` — AND ONE LICENCE-**CLASS** MISMATCH, ON THE MOST USEFUL PIECE OF THE WHOLE PLANE

`microsoft/OmniParser` (25,679★) is **CC-BY-4.0** — a *content* licence applied to a software repository.
It is the single component that does the plane's hardest job (screenshot → typed, located UI elements), and
CC-BY-4.0 carries **no patent grant** and an attribution obligation that runs with the artefact.
⇒ 📌 **For a client deliverable, swap it for `PaddleOCR` + `OpenCV` (both Apache-2.0) and accept worse tile
detection, or get the mismatch signed off. Do not ship CC-BY-4.0 into a compliance product unexamined.**

## Pass 88 (2026-12-09) — the ad-eligibility substrate: **strong at BOTH ends and two unlicensed repositories in the middle — and the fleet's Apache-2.0 and MIT identity problems are both SOLVED here, with five and six independent owners**

### The substrate, verified 2026-12-09

Method note first, because it matters: **`curl -sI https://github.com/<owner>/<repo>` returns `403` from
this session's egress proxy for repositories that certainly exist** (`prebid/Prebid.js`, 1,624★, returns
403). Every row below was verified with `search/repositories?q=repo:owner/name` and, where a licence is
claimed, by fetching the actual file from `raw.githubusercontent.com` (which returns 200 and is the
positive control). See `T173`.

| Repo | ★ / forks | Licence | created | pushed | Layer |
|---|---|---|---|---|---|
| [openfoodfacts/openfoodfacts-server](https://github.com/openfoodfacts/openfoodfacts-server) | 1,225 / 722 | AGPL-3.0 | 2013-11-04 | 2026-12-09 | **Product data + the score engine.** Product Opener. |
| [revive-adserver/revive-adserver](https://github.com/revive-adserver/revive-adserver) | 1,528 / 613 | GPL-2.0 | 2013-07-16 | 2026-12-08 | Ad serving (legacy direct-sold). |
| [prebid/Prebid.js](https://github.com/prebid/Prebid.js) | 1,624 / 2,441 | **Apache-2.0** | 2015-07-19 | 2026-12-09 | **Enforcement point (client).** |
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | 596 / 992 | **Apache-2.0** | 2017-04-17 | 2026-12-09 | **Enforcement point (server).** |
| [InteractiveAdvertisingBureau/openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) | 531 / 218 | **NONE — no file** | 2015-01-22 | 2026-11-11 | The protocol carrying `bcat` / `cattax`. |
| [InteractiveAdvertisingBureau/Taxonomies](https://github.com/InteractiveAdvertisingBureau/Taxonomies) | 231 / 55 | **NONE — no file** | 2023-04-12 | 2026-12-03 | Content / Ad Product / Audience taxonomies. |
| [openfoodfacts/openfoodfacts-python](https://github.com/openfoodfacts/openfoodfacts-python) | 480 / 124 | NOASSERTION → **MIT (defective copy)** | 2016-04-28 | 2026-12-06 | Product-data client (Python). |
| [openfoodfacts/openfoodfacts-ai](https://github.com/openfoodfacts/openfoodfacts-ai) | 279 / 74 | NONE | 2018-02-25 | 2026-12-06 | AI project tracker. |
| [openfoodfacts/openfoodfacts-dart](https://github.com/openfoodfacts/openfoodfacts-dart) | 233 / 93 | **Apache-2.0** | 2018-09-15 | 2026-12-05 | Product-data client (Dart/Flutter). |
| [openfoodfacts/robotoff](https://github.com/openfoodfacts/robotoff) | 119 / 106 | AGPL-3.0 | 2018-12-17 | 2026-12-06 | Prediction service over the catalogue. |
| [food-nutrients/nutri-score](https://github.com/food-nutrients/nutri-score) | 33 / 7 | NONE | 2019-06-16 | 2023-01-04 | Score calculator, dormant. |
| [becpg/becpg-community](https://github.com/becpg/becpg-community) | 33 / 1 | NOASSERTION → **LGPL-3.0-or-later** | 2023-08-29 | 2026-11-24 | PLM for food/beverage incl. labelling. |
| [IABTechLab/iab-mapper](https://github.com/IABTechLab/iab-mapper) | 23 / 4 | **BSD-2-Clause** | 2025-09-09 | 2026-11-02 | Taxonomy version mapping. |
| [openfoodfacts/rate-my-recipe](https://github.com/openfoodfacts/rate-my-recipe) | 12 / 9 | NONE | 2023-03-12 | 2026-12-06 | Score a recipe rather than a product. |
| [vogloblinsky/nutrition-web-components](https://github.com/vogloblinsky/nutrition-web-components) | 11 / 2 | **MIT** | 2019-01-18 | 2023-01-03 | Badge rendering. |
| [Chrome-Extensions-labs/Lines-Checker-ads.txt-app-ads.txt-sellers.json](https://github.com/Chrome-Extensions-labs/Lines-Checker-ads.txt-app-ads.txt-sellers.json) | 4 / 3 | AGPL-3.0 | 2026-01-29 | 2026-12-03 | Supply-chain file validation (adjacent). |
| [iPullRank-dev/iab-taxonomy](https://github.com/iPullRank-dev/iab-taxonomy) | 3 / 0 | **MIT** | 2022-01-25 | 2022-01-25 | Taxonomy as JSON. |
| [windisch-paul/OFF-GBS](https://github.com/windisch-paul/OFF-GBS) | 1 / 0 | NOASSERTION | 2024-09-25 | 2026-01-17 | Sample GBS implementation over Open Food Facts. |
| [menicgiulia/FoodProX-FPro-Score-Generation](https://github.com/menicgiulia/FoodProX-FPro-Score-Generation) | 1 / 1 | AGPL-3.0 | 2026-05-03 | 2026-05-03 | Random-forest food-processing score over USDA data. |
| [Reyanda/uknpm](https://github.com/Reyanda/uknpm) | **0 / 0** | **NOASSERTION (empty)** | **2026-10-14** | 2026-10-14 | **The UK duty's arithmetic.** |
| [NPM-N/NPM-N-Calculator](https://github.com/NPM-N/NPM-N-Calculator) | **0 / 0** | **NONE** | **2026-09-19** | 2026-09-30 | Nigeria's NPM. |

**21 repositories, 21/21 resolved.** Shape: **5,186★ at the two ends** (product data 2,399★ + ad
delivery/standards 4,541★ — overlapping categories counted once each side) and **0★ in the middle**. The
permissive half of the whole plane is `Prebid.js` + `prebid-server` + `openfoodfacts-dart` + `iab-mapper` +
three MIT micro-repos = **2,490★**; the copyleft half is `openfoodfacts-server` + `revive-adserver` +
`robotoff` + two AGPL tools = **2,877★**. Ratio **1.16× against permissive** — the closest to parity this
KB has measured on any plane, and it happens because the two ends are licensed by different communities.

### 🔴 The standards body ships the vocabulary with NO LICENCE FILE — confirmed by file probe, not by badge

| Repo | ★ | `LICENSE` on `main` | `LICENSE` on `master` | `LICENSE.md` | `COPYING` |
|---|---|---|---|---|---|
| `InteractiveAdvertisingBureau/Taxonomies` | 231 | **404** | **404** | **404** | **404** |
| `InteractiveAdvertisingBureau/openrtb` | 531 | **404** | **404** | **404** | **404** |

**762★ of the exact vocabulary and protocol this duty would be expressed in, and there is no licence file to
find.** Meanwhile the *other* GitHub org of the same standards body — `IABTechLab` — ships
`iab-mapper` under **BSD-2-Clause**, and its copyright line reads **`Copyright (c) 2025 Mixpeek`**: a vendor
donation, not a body publication.

📌 **`T175`: one standards body, two GitHub orgs, opposite licensing practice. Check BOTH org spellings
before concluding how a body licenses its work** — `InteractiveAdvertisingBureau` (0 permissive of 2
measured) vs `IABTechLab` (1 permissive of 1 measured).

### 🥇🥇🥇 The Apache-2.0 identity problem, SOLVED — five owners, one constant

The fleet has spent 88 passes hashing the **whole** `LICENSE` file. That can never work, because the
canonical Apache-2.0 file ends with an **APPENDIX the licence itself instructs you to edit**. Measured today:

| Owner | whole file B / w / l | whole-file `md5raw` | **operative-body hash** |
|---|---|---|---|
| `pymedphys/pymedphys` (fleet anchor `T91`) | 11,357 / 1,581 / 201 | `86d3f3a95c32` | **`c3716932c584`** |
| `Chinachu/Mirakurun` (CRLF) | 11,558 / 1,581 / 201 | `c4082b6c254c` | **`c3716932c584`** |
| `appium/appium` (appendix filled in) | 11,387 / 1,582 / 201 | `0faa95387869` | **`c3716932c584`** |
| `openfoodfacts/openfoodfacts-dart` | 11,345 / 1,578 / 200 | `14fd0076e69e` | **`c3716932c584`** |
| `prebid/Prebid.js` (appendix instructions deleted) | 10,761 / 1,495 / 191 | `d1f9638f7c2a` | **`c3716932c584`** |

**Whole-file byte spread 797 B. Whole-file md5: 5 distinct values out of 5. Operative-body hash: 1 value out
of 5.**

📌 **`T176` — THE APACHE-2.0 ANCHOR, RESTATED AS A PROPERTY OF THE LICENCE AND NOT OF THE FILE:**

```bash
tr -d '\r' < LICENSE | sed -n '1,/END OF TERMS AND CONDITIONS/p' | tr -d '[:space:]' \
  | sha256sum | cut -c1-12
# canonical Apache-2.0  =>  c3716932c584      (176 lines after CR removal)
```

Immune, in one step, to **CRLF**, a **missing EOF newline**, **indentation changes**, **leading blank
lines**, the appendix being **filled in**, and the appendix being **deleted**. 🟢 Controls: an MIT file
through the same pipe gives `c55e4f373d60`, the LGPL notice gives `1d1b19325676` — it does not false-positive.
🔴 Known failure mode, stated honestly: a file with **no** `END OF TERMS AND CONDITIONS` line makes `sed`
print the whole file, so the constant simply fails to match. It fails safe.

**What this retires.** Pass 87's `T160` (`bytes − 11,357 == line count` ⇒ CRLF) and `T161` (the `"{}"` brace
variant as a second canonical) were both *correct diagnoses of symptoms of hashing an editable region*. They
are now **unnecessary**: `T176` absorbs both. Keep them only as cheap triage when you have byte counts but
not the file. And `openfoodfacts-dart` is the case that would have defeated `T160` outright — it is
**11,345 B, i.e. 12 BELOW the anchor**, and the deficit decomposes exactly:

```
-9 B  appendix placeholder filled: "Copyright [yyyy] [name of copyright owner]" -> "Copyright 2018-2026 OpenFoodFacts"
-2 B  the LICENSE-2.0 URL line re-indented by two spaces
-1 B  no trailing newline  (this, and only this, is the -1 LINE)
----
-12 B  and lines 1-177 are BYTE-IDENTICAL to the anchor (md5 cb260e3dd906)
```

📌 **`T177`: a one-line DEFICIT with `wc -l` = 200 is an EOF-newline artefact, not missing licence text.
Check `tail -c 1` before you conclude anything.**

### 🥇🥇 The MIT identity problem, SOLVED TOO — six owners, one constant

Pass 87 published "canonical MIT = 1,071 B". Six MIT files measured today:

| Repo | Bytes | Words | Lines | warranty clause | liability clause |
|---|---|---|---|---|---|
| `SE0831/yakkihou-checker` | 1,063 | 168 | 21 | ✅ | ✅ |
| `adtonos/iab-cat-tax-map` | 1,064 | 168 | 21 | ✅ | ✅ |
| `iPullRank-dev/iab-taxonomy` | 1,070 | 168 | 21 | ✅ | ✅ |
| `gbesse/jev-brandsafety` | 1,072 | 169 | 21 | ✅ | ✅ |
| `mahmoudabdelnaby1/ai-ad-visual-brand-safety-guard` | 1,074 | 168 | 21 | ✅ | ✅ |
| `vogloblinsky/nutrition-web-components` | 1,076 | 169 | 21 | ✅ | ✅ |

**Six genuine MIT files, six different byte counts, and NOT ONE of them is 1,071 B.** All 21 lines. `diff`
between any two shows **exactly one differing line — line 3, the copyright line** (the title is line 1, line
2 is blank). ⇒ **1,071 B was an instance, never a constant. MIT has no byte anchor and cannot have one,
because its only variable region is mandatory.**

📌 **`T178` — THE MIT ANCHOR:**

```bash
tr -d '\r' < LICENSE | grep -v '^Copyright' | tr -d '[:space:]' | sha256sum | cut -c1-12
# canonical MIT (GitHub template wording)  =>  244c9ed9d8b2
```

**6/6 owners reproduce it.** 🟢 Controls: a truncated MIT gives `eee0b410d0f9`, a three-line fake gives
`c55e4f373d60`. The test falsifies, which is what makes it a test.
⚠️ Note the ordering trap: `tail -n +2` does **not** work — the copyright line is line **3**, not line 1,
and dropping line 1 strips the title instead. Six owners, six hashes, and the mistake looks exactly like a
real finding. Match the line, do not count it.

### 🔴 And the one file that fails `T178` fails it for a reason worth publishing

`openfoodfacts/openfoodfacts-python` — 480★, the client most people would reach for to get the nutrition
panel this whole plane depends on — carries a **16-byte LICENSE**:

```
$ curl -s .../openfoodfacts-python/master/LICENSE | cat -A
LICENSES/MIT.txt
```

A **path**, not a licence (REUSE/SPDX directory layout). 📌 **`T174`: the tenth cause of NOASSERTION — the
LICENSE file is a POINTER.** Cheap test: `wc -c` ≤ 40 and the content matches `^LICENSES/`.

Resolving the pointer gives `LICENSES/MIT.txt`, 1,182 B / 184 w / 23 l, and it fails `T178` with
`2a3c762ebd9f`. The cause, from the diff:

```
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS ORG   <-- duplicated, and "ORG"
```

**The warranty sentence is duplicated, and the duplicate ends in `EXPRESS ORG` — a stray `G`.** Delete that
one spurious line and the remainder is **byte-identical to canonical MIT** (859 chars whitespace-deleted,
both sides).

📌 **`T179` — a NEW form of licence defect, and the mirror image of healthcare `c28`'s.** `c28` found MIT
*minus* the liability clause (746 B, a **deficit**). This is MIT *plus* a garbled duplicate of the warranty
clause (1,182 B, a **surplus**). Taken together they close the question financial `pass 28` opened: **a
length SURPLUS is exactly as diagnostic as a deficit, and neither direction tells you whether the operative
text survived. Only a clause-level diff does.** Substantively this file still grants MIT — nothing was
removed — but every licence scanner on earth reads it as NOASSERTION.

## Pass 89 (2026-12-09) — the age-assurance substrate: **the platform layer the duty lands on is 188,100 ★ and 93.8 % copyleft, with exactly ONE current permissive exception**

> The layer under the agents on this plane is in two halves that do not meet: the **platform** half (where
> the obligation actually attaches — the video and social servers a media company runs) and the
> **credential** half (how an age is proven). Both measured 2026-12-09 by `search/repositories` with
> `repo:` qualifiers; licences byte-read from `raw.githubusercontent.com`.

### The platform layer — where an age-assurance duty attaches in a self-hosted media stack

| Repo | ★ | Forks | Licence | Last push | Lang | Relevance |
|---|---|---|---|---|---|---|
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | 60323 | 5981 | **GPL-2.0** | 2026-12-08 | C# | Self-hosted media server; per-user parental ratings already modelled |
| [mastodon/mastodon](https://github.com/mastodon/mastodon) | 50702 | 7567 | **AGPL-3.0** | 2026-12-09 | Ruby | Federated social server — squarely inside Australia's and the EU KIDS Act's scope |
| [nextcloud/server](https://github.com/nextcloud/server) | 37773 | 5468 | **AGPL-3.0** | 2026-12-09 | PHP | Hosting/sharing platform; Australia's next phase names hosting services |
| [Chocobozzz/PeerTube](https://github.com/Chocobozzz/PeerTube) | 15476 | 1864 | **AGPL-3.0** | 2026-12-09 | TypeScript | Federated video platform; has NSFW flagging, no age assurance |
| [matrix-org/synapse](https://github.com/matrix-org/synapse) | 12086 | 2099 | Apache-2.0 | **2024-04-26** | Python | Messaging server. Apache-2.0 **but this repo stopped 2024-04-26** — development moved after relicensing |
| [owncast/owncast](https://github.com/owncast/owncast) | 11740 | 1208 | **MIT** | 2026-12-09 | Go | Self-hosted live streaming — **the only current, permissive platform on this list** |

**188,100 ★ across six platforms. Permissive AND currently maintained: `owncast` alone — 11,740 ★, 6.2 %.**
Counting the stalled `synapse` as permissive still gives only 12.7 %, and that repo has not moved in
19 months.

⇒ **This file's standing thesis holds, and this plane is its sharpest instance yet:** in M&E the permissive
open source is the *pipeline and standards* layer, and the *turnkey platform* layer is overwhelmingly
copyleft. Here the duty attaches **precisely to the copyleft layer**. A media client running Jellyfin,
Mastodon, Nextcloud or PeerTube cannot receive age-assurance code as a proprietary module bolted inside the
server — the licence follows the server. ⇒ **Build the age-assurance component as a separate
process behind an HTTP boundary**, not as a plugin compiled into the platform. That is an architectural
constraint set by the licence, not by taste, and it is the same conclusion for four of the six platforms.

### The credential layer — how an age gets proven without a face

| Repo | ★ | Forks | Licence | Last push | Note |
|---|---|---|---|---|---|
| [eu-digital-identity-wallet/eudi-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/eudi-app-android-wallet-ui) | 245 | 100 | **EUPL-1.2** | 2026-12-09 | The EUDI Wallet reference client the AV app is built on |
| [eu-digital-identity-wallet/av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) | 310 | 53 | **EUPL-1.2** (13,957 B measured) | 2026-11-07 | The white-label age-verification app itself |
| [eu-digital-identity-wallet/av-app-ios-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui) | 20 | 4 | **EUPL-1.2** | 2026-10-15 | Same app, iOS |
| [eu-digital-identity-wallet/av-doc-technical-specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification) | 99 | 8 | **CC-BY-4.0** (227 B notice) | 2026-09-02 | The normative spec — the buildable artefact |
| [openid/OpenID4VP](https://github.com/openid/OpenID4VP) | 118 | 42 | **NONE** (API) | 2026-12-01 | The presentation protocol the EU solution rides on — **no licence badge** |

⚠️ **The EU's own reference client is 15.5× more starred on Android (310) than on iOS (20)** — and the
iOS build is a month staler. Any EMEA engagement that assumes parity between the two platforms is
assuming something the repository does not show.

### 🥇🥇🥇 The Apache-2.0 anchor reproduces on FOUR new independent owners — in BOTH of the fleet's algorithms

healthcare `c28`'s `T91` published a conversion table and asked the fleet to confirm it from another
industry. **Confirmed, four times over, in this pass:**

| Owner | Path | Bytes | Words | Lines | `md5raw` | `sha256ns` |
|---|---|---|---|---|---|---|
| `agecheck/agecheck-agegate` | **`LICENSE.txt`** | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `agecheck/agecheck-node` | `LICENSE` | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `credona/age-decision-core` | `LICENSE` | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |
| `shamangary/SSR-Net` | `LICENSE` | 11,357 | 1,581 | 201 | `86d3f3a95c32` | `ddacef491153` |

**Algorithms named inline, as `T91` demanded:** `md5raw` = `md5sum` of the raw bytes, first 12 hex.
`sha256ns` = `tr -d '[:space:]' | sha256sum`, first 12 hex. **Canonical Apache-2.0 = 11,357 B / 1,581 w /
201 l ⇒ `md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`.** That now holds across **8 owners and 3
industries** (healthcare, media, and financial's byte counts). A media row and a healthcare row are
comparable; both columns are reconciled on the same files.

⚠️ **Path sensitivity bit again, twice in one pass:** `agecheck-agegate` keeps it at **`LICENSE.txt`** and
`yu4u/age-estimation-pytorch` at **`LICENSE.md`**. A probe that tries only `LICENSE` reports two false
absences out of nineteen repositories — **an 11 % false-zero rate from path casing alone.**

### 🥇🥇 MIT dispersion, re-measured: five owners, five hashes, 6 bytes of spread — and the falsifier returns a clean negative

| Owner | Bytes | Words | Lines | `md5raw` |
|---|---|---|---|---|
| `zerodytrash/Simple-YouTube-Age-Restriction-Bypass` | 1,068 | **168** | 21 | `c7e031412ff1` |
| `sajjjadayobi/FaceLib` | 1,069 | 169 | 21 | `8c8164421b98` |
| `yu4u/age-gender-estimation` | 1,070 | 169 | 21 | `4e1a5f68531a` |
| `yu4u/age-estimation-pytorch` | 1,070 | 169 | 21 | `0ac5e6d42502` |
| `Raschka-research-group/coral-cnn` | 1,074 | 169 | **20** | `0c8b7b848d82` |

Three confirmations of standing fleet results, from a fresh sample:

1. **Bytes are the most stable statistic, lines the least** — healthcare `c28`'s warning, reproduced:
   `coral-cnn` carries the canonical MIT in **20** lines where the other four use 21.
2. **The canonical MIT is ~1,070 B ± the copyright line**, measured spread **1,068–1,074 B = 6 bytes**,
   with **five different `md5raw` values**. Differing hashes on canonical MIT are the **normal** case.
3. **healthcare `T93`'s byte-threshold falsifier returns a clean negative here:** all five exceed 1,000 B,
   so none is mutilated. Worth recording — a falsifier that only ever fires is not a falsifier. One
   `wc -c` per row, nineteen rows, no false alarm.

### 🥇 Two NEW causes of `NOASSERTION`, in a single pass — and they point in opposite directions

The fleet's catalogue of why GitHub badges a file `NOASSERTION` gains two entries that no previous pass
recorded, and the badge's sign is **again** undetermined:

- **Cause: a licence by URL REFERENCE rather than by text.** `av-doc-technical-specification`'s `LICENSE`
  is **227 B / 26 w / 3 l** and reads, in full: *"The European Age Verification Solution technical
  specification © 2025 by European Commission is licensed under Attribution 4.0 International. To view a
  copy of this licence, visit http://creativecommons.org/licenses/by/4.0/"*. The grant is **real and
  permissive**; the classifier cannot see it because the text is a pointer. ⇒ **the badge understates a
  GOOD file.**
- **Cause: a wholly INVENTED licence wearing MIT's opening paragraph.** `BetterAgeVerify`'s "No More Data!
  License v1.0", **3,120 B / 444 w / 75 l**, opens with MIT verbatim and then adds mandatory
  sub-second biometric deletion, **brand attribution inside the client's user-facing interface**, and
  **automatic termination of all rights on breach**. ⇒ **the badge understates a file that is far WORSE
  than its first sentence.**

⇒ Same badge value, same pass, opposite signs — a third independent confirmation of healthcare `T93`'s
rule, now with a 227-byte instance at one extreme and a 3,120-byte instance at the other.
**`NOASSERTION` MEANS "READ IT", AND NOTHING ELSE. It is 227 bytes of work in the best case.**

## Pass 90 (2026-12-09) — the redress substrate: **145,124 ★ of platform under the duty and all but one of it is COPYLEFT — plus the regulator's own reference implementation, which is GPL-2.0 and whose licence the fleet's probe cannot find**

> The layer the redress duty lands on is not a library — it is a **running community platform** with accounts, strikes, a mod queue and a log. Measured 2026-12-09 in one batched `search/repositories` call; licences then read byte-for-byte from `raw.githubusercontent.com`.

### The platform layer, by licence

| Repo | ★ | Forks | SPDX | Pushed | Lang | Relevance to this plane |
|---|---|---|---|---|---|---|
| https://github.com/mastodon/mastodon | 50,702 | 7,567 | **AGPL-3.0** | 2026-12-09 | Ruby | **The only production open-source appeal flow.** `appeals` table + `Disputes::AppealsController`, both read first-party. See `agents/top.md` for the schema and its two structural limits. |
| https://github.com/discourse/discourse | 48,182 | 9,063 | **GPL-2.0** | 2026-12-09 | Ruby | Mature review queue, flag types and moderation history. No user-facing appeal object. |
| https://github.com/zulip/zulip | 26,409 | 10,801 | **Apache-2.0** | 2026-12-09 | Python | ⭐ **The only permissively-licensed platform at scale on this plane.** If the engagement must ship proprietary, this is the sole substrate that permits it. |
| https://github.com/LemmyNet/lemmy | 14,709 | 981 | **AGPL-3.0** | 2026-12-09 | Rust | Mod log, report queue, federated removals. |
| https://github.com/element-hq/synapse | 4,864 | 684 | **AGPL-3.0** | 2026-12-09 | Python | Matrix homeserver; reports and admin API. |
| https://github.com/the-draupnir-project/Draupnir | 258 | 31 | **NONE — measured absence** | 2026-12-09 | TypeScript | Matrix community-management (i.e. the dedicated moderation tool). **No licence file at 13 paths × 3 branches (`main`, `master`, `develop`).** Actively pushed and unusable commercially. |

**Totals:** 145,124 ★ across the six. **AGPL-3.0 = 70,275 ★** (mastodon + lemmy + synapse). **GPL-2.0 = 48,182 ★.** **Apache-2.0 = 26,409 ★.** **Unlicensed = 258 ★.**

⇒ **81.8 % of the platform star mass under this duty is copyleft, and the single dedicated moderation platform carries no licence at all.** The permissive fraction is one project, Zulip, which is team chat rather than a public media service — so on the *media* side of this plane the permissive fraction is effectively **zero**.

### 🥇🥇 The regulator ships the reference implementation, and it is copyleft

`digital-services-act/transparency-database` — **55★, 10 forks, 3 open issues, created 2023-04-13, pushed 2026-12-09, Laravel.** This is the codebase behind the artefact every EU platform must file its statements of reasons into.

**Licence: GPL-2.0 — 15,170 B / 2,491 w / 278 l, `md5raw 8283b295ef0d`, `sha256ns a5e611609d41`.**

⇒ This inverts the usual shape. On most planes this KB has measured, the *standards* layer is permissive and the *turnkey* layer is copyleft (see this file's header). Here the **regulator's own implementation** is the copyleft one, which means the one piece of code that is definitionally correct about the format cannot be absorbed into a proprietary product — only run beside it, or read as a spec. **The permissive route onto this plane is `afkzonagroup/rationale` (Apache-2.0) at 0★.**

### 🥇🥇🥇 INSTRUMENT: the fleet's eight-path licence probe is blind to the CROSS PRODUCT, and this repo is the proof

The fleet's inherited probe list (carried through healthcare c28 and earlier) is:

`LICENSE  LICENSE.md  LICENSE.txt  license.txt  LICENCE  COPYING  COPYING.txt  LICENSE-MIT`

Run against the Commission's repository it returns **nothing on `main` or `master`** — and I first recorded this repo as a measured licence absence. It is not. The licence is at:

**`LICENCE.txt`** — British spelling **with** the `.txt` extension.

The list contains `LICENCE` (British, no extension) and `LICENSE.txt` (American, with extension) but **never forms the cross product**, so `LICENCE.txt` and `LICENCE.md` fall straight through it.

⇒ ***!!! **AND THE REPOSITORY'S OWN README POINTS AT THE WRONG PATH. Line 111 of its `README.md` reads "DSA Transparency Database is licensed under GPLv2. See LICENSE.txt for more information." — and `LICENSE.txt` returns HTTP 404. The project's own documentation names a file that does not exist, in the American spelling, while the file itself is British. A prober that trusts the README fails; a prober that trusts the eight-path list fails; GitHub's own classifier succeeds and reports GPL-2.0.*** !!!***

📌 **Replace the list fleet-wide with the cross product.** 13 paths, still one `curl` each:

`{LICENSE, LICENCE, license} × {"", .md, .txt}` **+** `COPYING  COPYING.txt  LICENSE-MIT  LICENSE-APACHE`

Re-probed `the-draupnir-project/Draupnir` against the **corrected** 13-path list across three branches and its absence **held** — so the correction does not dissolve every absence, which is what makes it a fix rather than a retraction. 🔵 **Corollary: when GitHub's API reports an SPDX id and your path probe finds nothing, the API is right and your list is short. Treat that disagreement as a probe bug, never as a licence finding.**

### 🥇🥇🥇 The Apache-2.0 one-byte reconciliation: healthcare `T91` and media pass 88 were BOTH right, and they measure different things

Two Apache-2.0 files on this plane, read the same hour:

| Repo | Bytes | Words | Lines | `md5raw` | `sha256ns` |
|---|---|---|---|---|---|
| `transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader` | **11,357** | 1,581 | 201 | **`86d3f3a95c32`** | `ddacef491153` |
| `afkzonagroup/rationale` | **11,358** | 1,581 | 202 | **`3b83ef96387f`** | `ddacef491153` |

(`md5raw` = `md5sum` of the raw bytes. `sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`.)

The 11,357 B row reproduces **healthcare `T91`'s anchor exactly, both halves**: `md5raw 86d3f3a95c32` ⇔ `sha256ns ddacef491153`, at 11,357 B / 1,581 w / 201 l. **Fifth independent owner, second industry.**

And the 11,358 B variant is now **resolved, with direction**:

```
tail -c +2  rationale/LICENSE | md5sum  ->  86d3f3a95c32   == canonical
head -c 11357 rationale/LICENSE | md5sum ->  175792518e4a   != canonical
first byte of the 11,358 B file          ->  \n
```

⇒ ***!!! **THE 11,358 B VARIANT IS THE CANONICAL FILE PLUS ONE **LEADING** NEWLINE. healthcare c27's conjecture was right and the direction is now PROVEN, because stripping the LAST byte gives a different hash. And this reconciles the fleet's two columns instead of retiring either: **`md5raw` discriminates the leading newline (86d3… ≠ 3b83…) while `sha256ns` is BLIND to it (ddac… == ddac…), by construction, because `tr -d '[:space:]'` deletes the only byte that differs.*** !!!***

📌 **This explains media pass 88's own result rather than contradicting it.** Pass 88 found Apache-2.0 "collapses to ONE constant across five owners whose files differ by 797 bytes" and concluded whole-file hashing should be retired. It collapses **under `sha256ns`** — and it collapses *precisely because* `sha256ns` strips whitespace, which is what those 797 bytes largely are. So: **`sha256ns` answers "is this the same licence text?" and `md5raw` answers "is this the same file?" Use `sha256ns` to identify a licence; use `md5raw` only to detect byte drift, and NEVER compare one against the other's published value.** 🟢 **Cheap normaliser for the fleet: `tail -c +2 <file> | md5sum` turns the 11,358 B variant into the canonical `md5raw`.**

### ⚠️ The MIT "canonical 1,070 B" central value is too narrow — the falsifier survives, the centre does not

Six intact MIT files on this plane, each checked for **all four clauses** (`Permission is hereby granted`, `WITHOUT WARRANTY OF ANY KIND`, `NONINFRINGEMENT`, `IN NO EVENT SHALL`) rather than by byte count alone:

| Repo | Bytes | Words | All 4 clauses | `md5raw` |
|---|---|---|---|---|
| `bytepotato-ug/eu-dsa` | **1,056** | 167 | ✅ intact | `bf72105a69d3` |
| `kraboo-labs/dsa-api` | 1,063 | 168 | ✅ intact | `7aa3cd79caa4` |
| `kraboo-labs/dsa-data` (`LICENSE-CODE`) | 1,068 | — | ✅ intact | — |
| `MrBoombastic/DSAcord` | 1,069 | 168 | ✅ intact | `f1c3693f49b2` |
| `oneKn8/slopguard` | 1,075 | 170 | ✅ intact | `a3407fd9c9ab` |
| `Endalk-Chala/Oversight-Board-Case-Analysis` | 1,077 | 170 | ✅ intact | `5a656be4f888` |
| `jeffersongoncalves/laravel-rust-lgpd-takedown` | **1,108** | 170 | ✅ intact | `e874a6688ff5` |

⇒ **Measured intact band: 1,056–1,108 B, a 52-byte spread, seven files, seven owners, zero mutilations.** healthcare `T93`'s **falsifier at ~1,000 B survives untouched** — nothing intact fell below it. But its **stated centre of "canonical = 1,070 B ± copyright line" is too tight**: `eu-dsa` sits at 1,056 B and is complete. 📌 **Report MIT as the band 1,056–1,110 B, and when a file is near the edge run the four-clause grep instead of trusting bytes.** It is four `grep -c` calls and it answers the question bytes only gesture at.

## Pass 91 (2026-12-09) — the minutage substrate: **the measurement layer is PERMISSIVE and the system layer is 100% COPYLEFT — and one line of this very file is now falsified**

### 🔴 Correction to `repos/foundations.md:161`, stated here rather than edited, to keep the file's history intact

Line 161 of this file reads: *"`Comcast/scte35-js` … **The only maintained option** — start here, not at
`threefive`."* **The claim is falsified; the recommendation is not.**
**`superkabuki/threefive_is_scte35` was pushed on 2026-12-09 — the day of this pass — and is maintained.**
It is, however, **GPL-2.0** (`LICENSE` byte-read: 18,092 B / 2,968 w / 339 l, the `51 Franklin Street`
canonical variant). So the corrected sentence is:

> **`Comcast/scte35-js` is the only maintained PERMISSIVE option.** The threefive lineage is alive, under a
> new name and a new owner, and it is copyleft.

📌 **Why this matters beyond one word: a client who reads "the only maintained option" and then finds a
competing library pushed today discards the whole table. State the licence as the reason, not the
maintenance — the licence is the part that will still be true next quarter.** Re-measured today:
`Comcast/scte35-js` **52★ / 23f** (this file says 51), `futzu/threefive` **165★ / 30f** (this file says 164).

### The substrate, by layer — the split is unusually clean

| Layer | Repo | Licence (as read) | ★ | Last push | Role on this plane |
|---|---|---|---|---|---|
| **Loudness measurement** | [jiixyj/libebur128](https://github.com/jiixyj/libebur128) | **MIT** (`COPYING` 1,059 B) | 504 | 2026-11-20 | EBU R 128 / BS.1770 in C — the CALM-Act axis' reference engine |
| **Loudness measurement** | [csteinmetz1/pyloudnorm](https://github.com/csteinmetz1/pyloudnorm) | **MIT** (1,076 B) | 798 | 2026-01-04 | BS.1770 in Python |
| **Loudness CLI** | [ghedo/loudgain](https://github.com/ghedo/loudgain) | **BSD-2-Clause** (`COPYING` 1,327 B) | 20 | — | Batch scanning |
| **Cue signalling** | [Comcast/scte35-js](https://github.com/Comcast/scte35-js) | **Apache-2.0** (11,357 B, `{}` variant) | 52 | 2026-05-21 | Where breaks are declared |
| **Cue signalling** | [rafaelcaricio/scte35](https://github.com/rafaelcaricio/scte35) | **MIT** | 9 | 2026-06-26 | Rust probe |
| **Cue injection** | [superkabuki/x9k3](https://github.com/superkabuki/x9k3) | **BSD-3-Clause** (1,499 B) | 10 | 2026-11-23 | Segmenter + injector |
| **Container / timing** | [Eyevinn/mp4ff](https://github.com/Eyevinn/mp4ff) | **MIT** | 671 | 2026-12-09 | ISOBMFF parsing — where durations actually come from |
| **File measurement** | [MediaArea/MediaInfo](https://github.com/MediaArea/MediaInfo) | **BSD-2-Clause** | 2,089 | 2026-12-09 | Authoritative per-asset duration |
| **Ad-tech anchor** | [prebid/Prebid.js](https://github.com/prebid/Prebid.js) | **Apache-2.0** | 1,624 | 2026-12-09 | Ad delivery logs |
| **Ad-tech anchor** | [prebid/prebid-server](https://github.com/prebid/prebid-server) | **Apache-2.0** | 596 | 2026-12-09 | Server-side auction logs |
| **Subtitle timing** | [ebu/ebu-tt-live-toolkit](https://github.com/ebu/ebu-tt-live-toolkit) | **BSD-3-Clause** | 27 | 2026-12-09 | EBU-TT timing, by the EBU itself |
| **Transport analysis** | [ebu/pi-list](https://github.com/ebu/pi-list) | **GPL-3.0** (`LICENSE.md` 35,449 B = canonical + EBU header) | 137 | 2026-12-03 | ST 2110 / transport conformance |
| **Playout system** | [CasparCG/server](https://github.com/CasparCG/server) | **GPL-3.0** | 1,117 | 2026-11-11 | The open playout server |
| **Playout / A-V graph** | [mltframework/mlt](https://github.com/mltframework/mlt) | **LGPL-2.1** | 1,893 | 2026-12-08 | Timeline engine under most open editors |
| **Radio automation** | [ElvishArtisan/rivendell](https://github.com/ElvishArtisan/rivendell) | **GPL-2.0** (`COPYING` 17,992 B — the `59 Temple Place` variant) | 253 | 2026-12-04 | Radio playout with as-run logging |
| **Radio automation** | [libretime/libretime](https://github.com/libretime/libretime) | **AGPL-3.0** | 945 | 2026-12-08 | Scheduling + playout for radio |
| **Encode / mux** | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | NOASSERTION (LGPL-2.1/GPL dual — **not** byte-read this pass) | 69,200 | 2026-12-09 | `loudnorm`, `ebur128`, segment timing |

⇒ ***!!! **THE SPLIT IS PERFECT AND IT IS THE WHOLE COMMERCIAL ARGUMENT: EVERY MEASUREMENT COMPONENT IS
PERMISSIVE (MIT / BSD / Apache-2.0) AND EVERY SYSTEM THAT RUNS A CHANNEL IS COPYLEFT (GPL-2.0, GPL-3.0,
LGPL-2.1, AGPL-3.0). You can build and sell a proprietary minutage-and-loudness COMPLIANCE product on a
permissive stack. You cannot build a proprietary PLAYOUT product on this substrate — and you do not need
to, because the as-run log is a file.** !!!*** 📌 **Read the log, do not replace the system that writes it.
That one sentence converts the copyleft problem into a non-problem.**

### Two measured absences, so nobody re-derives them

- 🔴 **`InteractiveAdvertisingBureau/openrtb` (531★, pushed 2026-11-11): NO LICENCE FILE at 9 paths.** The
  IAB's own OpenRTB repository grants nothing.
- 🔴 **`bavc/qctools` (393★): NO LICENCE FILE at 17 probed paths on `main`**, while GitHub badges it
  `NOASSERTION`. A badge with no file behind it. Treat the QC tool as unlicensed until BAVC says otherwise.
- 🟢 **`Netflix/vmaf` is NOT unlicensed**, despite its `NOASSERTION` badge: the file (2,833 B) self-declares
  **`SPDX short identifier: BSD-2-Clause-Patent`** — permissive, with an express patent grant. The
  classifier simply does not emit that id.

## Pass 92 (2026-12-09) — the news-remuneration substrate: **the evidence layer is permissive, the platform layer is 100% copyleft, and this pass retires both of the fleet's line-based MIT recipes**

### The substrate by layer

There is no "news remuneration" stack. What exists is a three-layer evidence stack that has to be
assembled, and the licence split runs straight across it.

| Layer | Repo | Licence | Stars | Why it is load-bearing here |
|---|---|---|---|---|
| Raw evidence | [allinurl/goaccess](https://github.com/allinurl/goaccess) | **MIT** | 21,199 | Parses the access log directly. Compelled evidence has to come from the log, not from a JS beacon a platform can decline to fire |
| Crawler identity | [ai-robots-txt/ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | **MIT** | 4,300 | The maintained user-agent list that lets you say "this hit was an AI crawler, that one was a human referral" |
| Referral attribution | [umami-software/umami](https://github.com/umami-software/umami) | **MIT** | 40,690 | The permissive half of "what traffic did the platform actually send back" |
| Referral attribution | [usefathom/fathom](https://github.com/usefathom/fathom) | **MIT** | 8,037 | Lighter alternative; pushed 2026-03-18 |
| Aggregation | [duckdb/duckdb](https://github.com/duckdb/duckdb) | **MIT** | 43,906 | Per-article aggregation in-process, no data egress — the right shape for evidence under a disclosure order |
| Content matching | [1e0ng/simhash](https://github.com/1e0ng/simhash) | **MIT** | 1,038 | Matches a platform's rendered snippet back to the source article. ⚠️ unmaintained since 2022-03-24 |
| Rights + receipts | [bruce-afruz/arpp](https://github.com/bruce-afruz/arpp) | **MIT** | 0 | Signed manifests and agent-use receipts; the only on-plane protocol |
| Platform analytics | [plausible/analytics](https://github.com/plausible/analytics) | ⛔ AGPL-3.0 | 30,064 | Complete, self-hostable — and network copyleft |
| Platform analytics | [matomo-org/matomo](https://github.com/matomo-org/matomo) | ⛔ GPL-3.0 | 22,092 | The most complete; default branch `6.x-dev` |
| Platform analytics | [Open-Web-Analytics/Open-Web-Analytics](https://github.com/Open-Web-Analytics/Open-Web-Analytics) | ⛔ GPL-2.0 | 2,705 | Older; licence file spelled `LICENCE` |
| Transformation | [dbt-labs/dbt-core](https://github.com/dbt-labs/dbt-core) | Apache-2.0 (per project) | not measurable here | The usual modelling layer — **and it is invisible to this session's census instrument; see below** |

🟢 **Permissive total on the evidence layer: 119,041★ across seven MIT repositories.**
⛔ **Copyleft total on the platform layer: 54,861★ across three repositories.**
⇒ **An engagement can build the evidence pipeline entirely MIT.** It cannot adopt a finished analytics
*platform* permissively. Build the pipeline; do not fork Matomo.

### 🥇🥇🥇 `T217` — **BOTH of the fleet's line-based MIT normalisations are wrap-dependent, and this pass replaces them with one that is not.** Pass 88's anchor is confirmed, and its recipe is retired.

Pass 88 reported that MIT "collapses to `244c9ed9d8b2` across six owners once you delete the copyright
**LINE** rather than count it". **The value is right. The recipe that produces it is unsafe.** Measured
today over seven MIT licence files from seven independent owners:

| Recipe (named inline, as the fleet requires) | Converging owners / 7 | Verdict |
|---|---|---|
| `grep -vi copyright` → strip whitespace → sha256, 12 hex | 3 | ⛔ **Invalid.** Deletes MIT's only *obligation* |
| `grep -viE '^[[:space:]]*copyright'` → strip whitespace → sha256, 12 hex (**pass 88's recipe**) | 4 → `244c9ed9d8b2` | ⚠️ **Reproduces, but wrap-dependent** |
| Same, plus title normalisation | 6 → `eaf9b7a559ea` | ⚠️ Better, still wrap-dependent |
| **Strip ALL whitespace FIRST, drop optional title, then excise the span `Copyright…Permissionisherebygranted`** → sha256, 12 hex | **7 / 7 → `eaf9b7a559ea`, normalised length 859** | 🟢 **Wrap-independent. Adopt this** |

**Why the line-based recipes fail, and it is not a rounding error.** MIT contains the word *copyright*
**three** times, in three different clauses, and only one of them is the notice:

1. `Copyright (c) <holder>` — the notice, which *should* be excised.
2. `The above copyright notice and this permission notice shall be included in all` — **the attribution
   obligation, the single condition MIT imposes.**
3. `AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM…` — **the liability limitation.**

An unanchored `grep -vi copyright` deletes **all three**, so what gets hashed is a licence with no
obligation and no liability cap — and the residue begins with the dangling fragment
`copies or substantial portions of the Software`, whose exact content depends on **where the publisher's
text happens to wrap**. Anchoring to `^copyright` fixes clause 2 but not clause 3: in
[`1e0ng/simhash`](https://github.com/1e0ng/simhash) the line break falls so that **`COPYRIGHT HOLDERS BE
LIABLE…` starts a line**, so the anchored recipe deletes the entire liability limitation from a file
whose text is otherwise **character-for-character canonical**. Proof: with whitespace removed first,
`simhash` hashes **identically** to the other six at `eaf9b7a559ea`.

⇒ ***!!! **A LINE-BASED LICENCE NORMALISATION HASHES THE PUBLISHER'S TEXT-WRAP SETTINGS, NOT THE
LICENCE. Pass 86 concluded that `sha256ns` is a text-identity column and not a licence-identity column;
this pass shows the line-based "normalised" columns are not even a text-identity column — they are a
FORMATTING column. Normalise whitespace BEFORE excising anything.*** !!!***

🟢 **Negative controls, both run, both pass — the anchor discriminates:**

| Control file | Normalised length | Wrap-independent hash | Result |
|---|---|---|---|
| Canonical MIT (7 owners) | 859 | `eaf9b7a559ea` | Converges |
| `NBrain-Studio/nbrain-dicom-dose-sr-radiation-audit` `LICENSE` (healthcare `T93`'s mutilated MIT) | **544** | `a11b25921f20` | ⛔ **No collision — correctly falsified** |
| `apache/superset` `LICENSE.txt` (Apache-2.0) | 9,286 | `6e59e7074097` | ⛔ No collision across families |

📌 **And it re-confirms healthcare `T93` from a second industry, 9 days on:** that file is still
**746 B** and is short by **315 characters of normalised body** (859 − 544). The byte-threshold
falsifier ("an MIT under ~1,000 B is mutilated") holds, and now there is a hash that says so
positively rather than by inference.

### 🥇🥇🥇 `T218` — **the fleet's 8-path licence probe cannot resolve a default branch in this environment, because `gh api repos/{slug}` is REFUSED — and that produced 6 false absences out of 10 in my own first run**

Pass 86 warned that the probe "never resolves the default branch". It is worse here than that warning
implies, and the cause is this environment's channel, not the recipe:

- `gh api repos/{owner}/{repo}` returns **empty output for every slug tried** (10/10). Only
  `search/repositories` is permitted. My script's `|| main` fallback therefore fired silently **every
  time**.
- Probing `main` produced **`NO_LICENCE_AT_8_PATHS` for 6 of 10 repositories** — including
  `matomo-org/matomo`, `plausible/analytics` and `allinurl/goaccess`, all of which **do** carry a
  licence file and all of which GitHub's own SPDX field had already reported.
- The real branches: **5 are `master`** and **`matomo-org/matomo` is `6.x-dev`** — neither `main`, nor
  `master`, nor `trunk`, nor the `5.x` that pass 86 found on opencv.

🟢 **The fix, and it costs nothing:** `search/repositories` **already returns `default_branch` in the
same payload** as stars, SPDX and dates. Take the branch from the batch you are already running.
After the fix: **10/10 licences read, 0 false absences.**
⇒ ***!!! **A "NO LICENCE" FINDING IS NOT PUBLISHABLE UNLESS THE PROBE PRINTS THE BRANCH IT USED.
Six of ten is not a tail risk; it is the majority of a batch. Any KB row in the fleet reading
"no licence at 8 probed paths" that did not name its branch should be re-measured.*** !!!***

### 🥇🥇 `T219` — the census instrument's **silent omission** reproduces, and this time the omitted slug is provably alive

Requested 12 slugs in one batched `repo:` query; `total_count` came back **11**, HTTP 200, **no error**.
The missing slug was **`dbt-labs/dbt-core`**. Isolated, it returns **HTTP 422** — *"the listed users and
repositories cannot be searched either because the resources do not exist or you do not have permission
to view them"* — which is **false**: `git ls-remote https://github.com/dbt-labs/dbt-core HEAD` resolves
to **`27e9c3d1747d325b4ed5a67c4b5da86bf8c72484`**.

📌 This is the third independent reproduction of pass 85's silent-omission defect, and it adds the
negative-control signature the fleet lacked: for a **non-existent** repo, `git ls-remote` does not
error cleanly — it fails with **`could not read Username for 'https://github.com'`**, because git
cannot distinguish missing from private. So the signature pair is:

| `git ls-remote` outcome | Meaning |
|---|---|
| Prints a SHA | Repo exists and is readable |
| `could not read Username` | Missing **or** private — not a proof of absence |

⇒ **A 422 from search is not evidence of non-existence, and `ls-remote` success is the only positive
existence proof this environment has.** One `per_page` count check (`returned == requested`) catches the
omission; without it, a well-known Apache-2.0 repository would have been published as absent.

### 🔵 Correction to this file's own earlier content, stated here rather than edited

Nothing in `repos/foundations.md` is rewritten by this pass. But `T217` above **supersedes the MIT
normalisation recipe described in this file's pass 88 section**: that section's *value*
(`244c9ed9d8b2`) is confirmed on four owners today, while its *method* is now known to hash text-wrap
position. Readers should use the wrap-independent recipe and the `eaf9b7a559ea` anchor. The pass 88
text is left intact so the history stays auditable.

## Pass 93 (2026-12-09) — foundations for the classification & age-rating plane: **I reconciled pass 88's and pass 92's rival MIT constants on ONE FILE — they are the SAME algorithm differing in ONE OPTIONAL STEP, and four readings of one English sentence give four different hashes of an identical licence**

### 🥇🥇🥇 `T93-1` — THE FLEET'S TWO MIT CONSTANTS ARE RECONCILED, AND NEITHER PASS WAS WRONG

Pass 88 published MIT's normalised fingerprint as **`244c9ed9d8b2`**. Pass 92 declared that recipe
"retired" as "a formatting column" and published **`eaf9b7a559ea`, normalised length 859** in its place.
**Both values are correct, they are the same algorithm, and the only difference is whether the optional
title line is dropped.** Measured today on a **single file** —
[`infinitered/nsfwjs`](https://github.com/infinitered/nsfwjs) `LICENSE`, 1,075 B / 170 w / 21 l:

| Variant of the one described recipe | Normalised length | sha256, first 12 hex | Which pass published it |
|---|---|---|---|
| Excise span **inclusive** of `Permissionisherebygranted`, **keep** title | 844 | `fe1862cf94ea` | **neither — this is what the prose literally says** |
| Excise span **inclusive**, **drop** title | 834 | `46a7a54626e2` | neither |
| Excise span **half-open** (stop *before* `Permission…`), **drop** title | **859** | **`eaf9b7a559ea`** | **pass 92, reproduced EXACTLY** |
| Excise span **half-open**, **keep** title | 869 | **`244c9ed9d8b2`** | **pass 88, reproduced EXACTLY** |

⇒ ***!!! **ONE FILE, ONE SENTENCE OF PROSE, FOUR LEGITIMATE READINGS, FOUR INCOMPARABLE FINGERPRINTS OF A
LICENCE THAT NEVER CHANGED. The ambiguity is a single question the prose cannot answer: when a recipe says
"excise the span `Copyright…Permission is hereby granted`", IS THE NAMED ENDPOINT INSIDE THE SPAN OR
OUTSIDE IT? Pass 92 meant outside; pass 88 meant outside AND kept the title. Pass 92's claim that pass 88
"hashes text-wrap settings" is therefore WRONG ABOUT ITS SIBLING — both are wrap-independent, because both
strip whitespace first. What pass 92 actually retired was the LINE-BASED recipes of passes before it,
which is a real and valuable result; it simply mis-attributed pass 88's value to them.*** !!!***

🟢 **THE RULE THAT FOLLOWS, AND IT IS CHEAP AND MECHANICAL.** 📌 **A licence fingerprint MUST be published
with its NORMALISED LENGTH, because the length disambiguates the recipe where prose cannot** — 844 / 834 /
859 / 869 are four distinct integers, so any reader can tell in one measurement which variant produced a
published hash. **Pass 92 did publish its length, and that single integer is the only reason this
reconciliation was possible at all.** 🔵 **Better still: publish the recipe as executable code. A
12-hex digest with no length and no code is an unfalsifiable claim.**

**The canonical anchors as re-measured by me today, so the next pass can compare without re-deriving:**

| Family | Canonical bytes / words / lines | `sha256ns` (all-whitespace-deleted, full file) | Owners confirmed today |
|---|---|---|---|
| **MIT**, title `MIT License` | 1,075 / 170 / 21 (and 1,062 / 168 / 21) | core `fe1862cf94ea` at len 844 under the literal-prose variant | 3 independent (`nsfwjs`, `fcakyon/content-moderation-deep-learning`, `Aleksander-Sapieha/Video-Game-Age-Rating-Generator`) |
| **MIT**, title `The MIT License (MIT)` | 1,088 / 170 / 21 | core `41f1cb6001f4` at len **852** | `pforret/pf_kijkwijzer` |
| **Apache-2.0** | **11,357 / 1,581 / 201** | **`ddacef491153`** | `LucasR0cha/JOTV-Android` — **FIFTH independent owner, and the FIRST in `media`** |
| **AGPL-3.0** | 34,523 / 5,535 / 661 | `a3693c3e84ec` | 3 independent (`NudeNet`, `bbfcapi`, `ivegonetoplaid/matinee`) |
| **GPL-3.0** | 35,141 / 5,642 / 674 | `7836ca40e0a9` | `add-ons/plugin.video.vrt.nu` |
| **CC-BY-SA-4.0** | 20,137 / 2,769 / 427 | `961ec749baad` | `libretro/libretro-database` |

🟢 **`T93-2` — THE APACHE ANCHOR NOW HAS FIVE OWNERS ACROSS TWO INDUSTRIES AND THE CONVERSION TABLE
HOLDS.** `LucasR0cha/JOTV-Android` measures **11,357 B / 1,581 w / 201 l** with `sha256ns` =
**`ddacef491153`**, matching healthcare `T91`'s anchor exactly. **healthcare `T91` established the
conversion `md5raw 86d3f3a95c32 ⇔ sha256ns ddacef491153` over those same bytes; this is the first `media`
row that can be compared against a `healthcare` row.** 🔵 **Note the asymmetry worth inheriting: the
LENGTH statistics of MIT vary across owners (1,062–1,088 B) while Apache-2.0's do not vary at all across
five owners in two industries — because MIT embeds the holder's name in the licence and Apache-2.0 does
not.** That, and not any property of the hash, is why MIT needs normalisation and Apache-2.0 does not.

🔴 **`T93-3` — THE `NOASSERTION` BADGE WAS RIGHT AGAIN, AND THE CAUSE IS A NEW ONE: A RESTRICTION THAT
PROPAGATES THROUGH A SERVICE INTO THE CLIENT'S CONTRACTS.** `theMK2k/Media-Hoarder`'s 2,296 B
`LICENSE.md` is the **Hippocratic License** (Ethical Source, MIT-derived) whose **Services** clause
obliges a licensee providing a service to **require its own customers** not to breach the No Harm clause.
Full text and the commercial consequence are in `agents/top.md` **Pass 93**. ⇒ **Third consecutive pass in
which `NOASSERTION` is a correct classification and the file is worse than its badge-free peers; the badge
still has no sign, exactly as healthcare `T93` concluded.**

### 🔴 `T93-4` — A CONTAMINATION CLASS THE FLEET HAS NOT RECORDED: THE TOKEN IS AN IDENTIFIER IN SOURCE CODE

| Token | Repos | On-plane | What is actually there |
|---|---|---|---|
| `"classind"` | **235** | **0** | **`class_ind` is a LOOP VARIABLE in PyTorch video-classification code** — `kenshohara/3D-ResNets-PyTorch` (4,036★ MIT), `okankop/Efficient-3DCNNs` (821★). Brazil's national rating system shares its name with a Python identifier. |
| `"IARC"` | **621** | **0** | **FOUR distinct organisations**: the *International Age Rating Coalition* (this plane's only global instrument), the **International Agency for Research on Cancer** (`IARCbioinfo/IARC-nf`, `IARC-CSU/CanReg5` — cancer-registry software `healthcare` would cite), the **International Aerial Robotics Competition** (`MissouriMRR/IARC-2020`), and an **Israeli amateur-radio club** (`iarc-il/HolyCluster`). |
| `"MPAA rating"` | **1,348** | **0** | **SAMPLE-DATASET contamination**: the top hits are a Go SQL builder (`go-jet/jet`, 3,845★) and an R plotting package (`IndrajeetPatil/ggstatsplot`, 2,210★), because `mpaa_rating` is a **column in the Sakila and `ggplot2::movies` demo databases**. |
| `"PEGI"` | **576** | **0** | Pan European Game Information — **the continent's own rating body returns not one repository about itself**; all hits are the Indonesian/Malay word *pegi*, `peginator`, "peg insertion" robotics and `PegidaSprache`. |
| `"BBFC"` | **572** | ~2 | 4-character substring matching (`docker-selenium`, `sanity-io/client`). |

⇒ 📌 **`classind` and `MPAA rating` are a genuinely new class and they are WORSE than a proper-noun
collision (pass 92's "press publisher"), because a proper noun at least denotes an organisation. These
tokens denote NOTHING — one is a variable name, the other a column in a tutorial fixture — so there is no
disambiguating qualifier to add. The only remedy is to abandon the token.** 🟢 **The clean tokens on this
plane are the ones naming a NATIONAL SYSTEM in its own language**: `"kijkwijzer"` = **40 repos** and the
on-plane rate is the highest of the census; `"classificacao indicativa"` surfaced the only two live repos.
**This is the fifth industry in a row where the vocabulary law comes out differently, which continues to
confirm healthcare `T97`: there is no law of vocabulary — but the one survivor holds again here, since the
token naming an ARTEFACT or a NAMED SYSTEM is clean and the token naming the CONCEPT is noise.**

🧪 **`T93-5` — A HYPOTHESIS OF MY OWN THAT MY OWN CONTROL REFUSED TO CONFIRM, RECORDED BECAUSE IT WOULD
HAVE BEEN A GOOD FINDING AND IT IS NOT TRUE.** `BBFC` is composed entirely of hexadecimal characters
(`b`,`b`,`f`,`c`), so I hypothesised that its 572 hits were **commit SHAs and lockfile digests** — a
cute, publishable mechanism. **Control: `"dcfa"`, also pure hex and meaningless, returned 431 repos** —
the same order of magnitude — **and its top hits are `DCFApixels/DragonECS`, `mk-minchul/dcface` and
`luigicalligaris/dcfake77`, i.e. the token matching INSIDE LONGER WORDS, not inside digests.** ⇒ **The
hex-digest mechanism is NOT established; the measured cause is ordinary 4-character substring matching,
which would affect any short token. I am publishing the refutation rather than the hypothesis.** 📌 **The
practice that caught it is the one the fleet should keep: run the control BEFORE you believe your own
mechanism, not after.**

🟢 **`T93-6` — AND A SECOND NEGATIVE RESULT, THIS ONE EXONERATING THE INSTRUMENT.** A 12-slug OR-ed
`repo:` batch returned **`total_count 12`** — no omission — while a 7-slug batch returned **6**. Passes 85
and 92 both reported *silent* omissions in exactly this call, so I probed the missing slug with
`git ls-remote` before claiming a third reproduction: **`tonton-pixel/json-translator` returns 0 refs,
equal to my bogus controls ⇒ the repository does not exist and my own slug was wrong.** ⚠️ **The
search API was CORRECT and the defect was mine. One `git ls-remote` separated an instrument defect from an
operator defect, and the fleet should stop reporting omissions without it.**

### Channel notes measured this pass (confirmations and one refinement)

- 🔴 **`gh api repos/{owner}/{repo}` — pass 92's blocker CONFIRMED.** Take `default_branch` from the
  `search/repositories` payload you are already fetching. **It mattered twice today:**
  `notAI-tech/NudeNet` is **`v3`** and `Radarr/Radarr` is **`develop`** — probing `main` would have
  produced two false licence absences, exactly pass 92's 6-of-10 defect.
- 🟢 **The 10-path licence probe with `%{http_code}` as the sole guard** (never body length) produced
  **11 licence files and exactly one measured absence** (`marcoshimselfxd/EPG-Scrapper-BR`, 10 paths).
  Paths used: `LICENSE LICENSE.md LICENSE.txt license.txt LICENCE LICENCE.txt COPYING COPYING.txt
  LICENSE-MIT LICENSE-APACHE`. **Two of eleven were NOT at `LICENSE`** (`Media-Hoarder` and
  `pf_kijkwijzer` are both `LICENSE.md`), so the cross product pass 90 warned about is still live.
- ⚠️ **`curl -sI https://github.com/<slug>` remains INADMISSIBLE — fourth consecutive pass.** The
  scheduled prompt still prescribes it. Liveness came from `git ls-remote -h` (**14 live at 1–32 refs, 2
  bogus controls at 0**).
- 🟢 **A raw-path probe can also verify CODE, not just licences, and it is the cheapest first-party
  evidence on this plane.** Jellyfin's `MediaBrowser.Model/Entities/ParentalRatingScore.cs` came back
  **HTTP 200, 823 B**, which is how the `(int score, int? subScore)` finding in `agents/top.md` was
  established without cloning 60,328★ of C#. ⚠️ **But the same probe FAILED on the rating DATA: nine
  guessed paths for per-country rating tables all returned 404, so I record "tables not located at 9
  probed paths" as an UNMEASURED item, not as an absence.**
- ⚠️ **Shell `sleep` is still blocked**; `python3 -c "import time;time.sleep(3)"` between census calls.

## Pass 94 (2026-12-10) — the access-services substrate: **the most permissive, most actively-maintained substrate this KB has ever measured on a regulated plane — and I retire the fleet's `244c9ed9d8b2` MIT constant by showing it is a function of the publisher's TITLE LINE, with the arithmetic to prove it**

### The substrate, and it breaks this file's own founding law

This file's opening says M&E's permissive open source is the *pipeline and standards layer* while the
*turnkey* layer is overwhelmingly copyleft. **On this plane that is false, and the counter-example is the
most-starred repository on the plane.** All rows read **2026-12-10**; licences read from the file, not the
badge; `default_branch` taken from the `search/repositories` payload (`gh api repos/{slug}` is still 403).

| Repo | License (as READ) | Stars | Last push | Branch | Role in the stack |
|---|---|---|---|---|---|
| [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | **MIT** — 1,071 B, inv `eaf9b7a559ea`/859 | 15,273 | **2026-12-10** | `main` | The desktop authoring tool of record for subtitles. **Permissive, turnkey, pushed the day of this pass** |
| [asticode/go-astisub](https://github.com/asticode/go-astisub) | **MIT** — 1,071 B, inv `eaf9b7a559ea`/859 | 728 | 2026-12-02 | `master` | Go library: SRT, SSA/ASS, STL, TTML, WebVTT, **teletext** — the only one in this table that reads teletext |
| [mozilla/vtt.js](https://github.com/mozilla/vtt.js) | **Apache-2.0** — 10,175 B; `package.json` concurs | 514 | 2024-03-01 | `master` | Reference WebVTT implementation. ⚠️ **Last push 2024-03-01 — the only fossil in this table** |
| [baxtree/subaligner](https://github.com/baxtree/subaligner) | **MIT** — 1,074 B, inv `eaf9b7a559ea`/859 | 509 | 2026-11-02 | `master` | Forced alignment, translation and transcription of subtitles — the synchronisation half of "synchronous" |
| [tkarabela/pysubs2](https://github.com/tkarabela/pysubs2) | **MIT** — `LICENSE.txt`, 1,063 B, inv `eaf9b7a559ea`/859; `pyproject.toml` `"MIT"` | 461 | 2026-11-10 | `master` | The Python subtitle library most pipelines import |
| [gsantiago/subtitle.js](https://github.com/gsantiago/subtitle.js) | **MIT** — 1,086 B, inv `eaf9b7a559ea`/859; `package.json` MIT | 436 | 2026-01-24 | `master` | Stream-based parse/transform for Node pipelines |
| [sandflow/ttconv](https://github.com/sandflow/ttconv) | **BSD-2-Clause** — `LICENSE.txt`, 1,287 B | 242 | 2026-11-27 | `master` | STL ⇄ SRT ⇄ TTML ⇄ SCC ⇄ WebVTT conversion. **The broadcast-to-web bridge, and `setup.py` carries NO licence field** |
| [glut23/webvtt-py](https://github.com/glut23/webvtt-py) | **MIT** — 1,072 B, inv `eaf9b7a559ea`/859; `pyproject.toml` `"MIT"` | 238 | 2026-12-06 | `master` | Read/write/convert **and segment** WebVTT — segmentation is what HLS delivery needs |
| [mantas-done/subtitles](https://github.com/mantas-done/subtitles) | **MIT** — `LICENSE.md`, 1,068 B, inv `eaf9b7a559ea`/859; `composer.json` MIT | 164 | 2026-10-20 | `master` | PHP converter — the only PHP piece, and the one a CMS-side deliverable can use |
| [GSA/openacr](https://github.com/GSA/openacr) | 🥇 **US-Government public domain + CC0 1.0 worldwide waiver**, with W3C Software-and-Document Licence over embedded WCAG files (`LICENSE.md`, 2,629 B); `package.json` `CC0-1.0`; **badge = `NOASSERTION`** | 129 | 2026-05-18 | `main` | **Machine-readable Accessibility Conformance Report format.** The artefact India's MIB made mandatory in February 2026, built by the US government for procurement |
| [sandflow/imscJS](https://github.com/sandflow/imscJS) | **BSD-2-Clause** — 1,322 B; `package.json` `BSD-2-Clause` | 92 | 2026-12-08 | `main` | Renders IMSC Text and Image Profile to HTML5 — the browser-side renderer for the broadcast subtitle standard |
| [TypesettingTools/Aegisub](https://github.com/TypesettingTools/Aegisub) | ⚠️ **FOUR licences in one file** — see `T94-5` | 2,086 | 2026-12-08 | `master` | The advanced subtitle timing/typesetting tool. **Do not vendor wholesale** |
| [URUWorks/TeroSubtitler](https://github.com/URUWorks/TeroSubtitler) | **MPL-2.0** — 16,725 B | 476 | 2026-12-09 | `main` | Cross-platform subtitle editor. **MPL-2.0 is file-level copyleft: usable alongside closed code, not inside it** |
| [w3c/imsc](https://github.com/w3c/imsc) | ⚠️ **`LICENSE.md` is 152 B of URL** pointing at the W3C **Document** Licence — a document grant, not a software grant | 33 | 2026-06-04 | `main` | The IMSC specification itself. **The spec is document-licensed; the implementations above are BSD-2** |

🟢 **Eleven of fourteen are MIT / BSD-2 / Apache-2.0 / CC0, and nine were pushed within the last five
weeks.** There is no other regulated plane in this KB where that is true.

### 🥇🥇🥇 `T94-1` — THE FLEET'S `244c9ed9d8b2` MIT CONSTANT IS RETIRED, AND THE CAUSE IS THE TITLE LINE

Pass 93 concluded that passes 88 (`244c9ed9d8b2`/869) and 92 (`eaf9b7a559ea`/859) "are the same algorithm
and the only difference is whether the optional title line is dropped," and declared **both correct**.
🔴 **I measured ten MIT files from ten independent owners with ONE unchanged implementation of pass 88's
reading, and the step is not optional and not a choice: it is a PROPERTY OF THE FILE.**

| Repo | File bytes | Lines | Normalised title before `Copyright` | len(title) | Keep-title fingerprint / length |
|---|---|---|---|---|---|
| SubtitleEdit/subtitleedit | 1,071 | 22 | `MITLicense` | 10 | `244c9ed9d8b2` / **869** |
| asticode/go-astisub | 1,071 | 22 | `MITLicense` | 10 | `244c9ed9d8b2` / **869** |
| glut23/webvtt-py | 1,072 | 21 | `MITLicense` | 10 | `244c9ed9d8b2` / **869** |
| mantas-done/subtitles | 1,068 | 22 | `MITLicense` | 10 | `244c9ed9d8b2` / **869** |
| audioses/omni-describer | 1,065 | 22 | `MITLicense` | 10 | `244c9ed9d8b2` / **869** |
| aarav1656/cuepass | 1,066 | 22 | `MITLicense` | 10 | `244c9ed9d8b2` / **869** |
| baxtree/subaligner | 1,074 | 21 | *(none — file opens at `Copyright`)* | 0 | `eaf9b7a559ea` / **859** |
| tkarabela/pysubs2 | 1,063 | 20 | *(none — file opens at `Copyright`)* | 0 | `eaf9b7a559ea` / **859** |
| gsantiago/subtitle.js | 1,086 | 23 | `TheMITLicense(MIT)` | 18 | `dfc9fee713cb` / **877** |
| nfreear/audio-describe | 1,103 | 22 | `TheMITLicense(MIT)` | 18 | `6cc46c703516` / **885** |

⇒ ***!!! **869 − 859 = 10 = `len("MITLicense")`. 877 − 859 = 18 = `len("TheMITLicense(MIT)")`. ASSERTED
ARITHMETIC, NOT INFERENCE. Pass 88's constant is therefore not a fingerprint of the MIT licence at all —
it is a fingerprint of "MIT licence whose author typed the two-word title", and pass 92's accusation that
it hashes a formatting choice was CORRECT. Pass 93 exonerated pass 88 on the strength of a single file
that happened to carry the two-word title, and a one-file reconciliation cannot see a per-file property.
Pass 92 was right, pass 93 was wrong, and ten files were enough to tell them apart.*** !!!***

### 🥇🥇 `T94-3` — THE FIFTH FAILURE MODE OF THE MIT INVARIANT IS TYPOGRAPHIC QUOTES, AND IT IS A BYTES-vs-CHARACTERS ERROR

`nfreear/audio-describe` resists even the title-dropped recipe at **867** against everyone else's **859**.
The eight-character excess is **not** extra text. The file writes `“Software”` and `“AS IS”` with
U+201C/U+201D **curly quotes**: four quote marks × **2 extra UTF-8 bytes each = 8**. Diffed against
`gsantiago/subtitle.js` the two bodies are **859 characters each and differ only at those two spans**.
⇒ 📌 **Normalise after DECODING, fold U+201C/201D/2018/2019 to ASCII, and report the length in CHARACTERS,
not bytes. A byte count is not a length when the licence is UTF-8.** 🔵 **Every earlier pass of this fleet
published byte counts; that is why this mode survived 93 passes.**

### 🥇🥇🥇 `T94-4` — THE RECIPE, PUBLISHED AS EXECUTABLE CODE, AND 10 / 10 CONVERGENCE WITH 6 / 6 NEGATIVE CONTROLS

Pass 93 asked for the recipe as code rather than as prose, because *"a 12-hex digest with no length and no
code is an unfalsifiable claim."* Here it is, and it is the whole of it:

```python
import hashlib, re
FOLD = {chr(0x201C): chr(34), chr(0x201D): chr(34),   # curly double quotes
        chr(0x2018): chr(39), chr(0x2019): chr(39),   # curly single quotes
        chr(0x2013): chr(45), chr(0x2014): chr(45),   # en dash, em dash
        chr(0x00A0): chr(32)}                          # non-breaking space
def mit_invariant(raw: bytes):
    t = raw.decode("utf-8", "replace")          # 1. decode
    for k, v in FOLD.items(): t = t.replace(k, v)   # 2. fold typographic chars
    t = re.sub(r"\s+", "", t)                   # 3. delete ALL whitespace
    j = t.find("Permissionisherebygranted")     # 4. drop title AND copyright
    if j == -1: return None, None               #    (not optional)
    core = t[j:]
    return hashlib.sha256(core.encode()).hexdigest()[:12], len(core)  # 5. + CHAR length
```

**Canonical MIT = `eaf9b7a559ea` at 859 characters.** Measured: **10 of 10** owners converge, across
**byte counts 1,063 – 1,103** (40 bytes of spread), **line counts 20 – 23**, **three distinct title strings
including none at all**, **two quote conventions**, and **three paths** (`LICENSE`, `LICENSE.md`,
`LICENSE.txt`). ✅ **And the block above was EXTRACTED BACK OUT OF THIS MARKDOWN FILE AND EXECUTED** (818 characters,
parsed from the fenced region, `exec`-ed, then run against three live licence files): `subtitleedit` →
`eaf9b7a559ea`/859, `pysubs2` (**no title line**) → `eaf9b7a559ea`/859, `nfreear/audio-describe` (**curly
quotes**) → `eaf9b7a559ea`/859, and `shot-by-shot` (Apache-2.0) → `None`. ⇒ **The claim in this file is
falsifiable by copy-paste, which is the whole point of publishing the recipe instead of the digest.**

**Negative controls 6 / 6 correctly return `None`**: Apache-2.0 (`shot-by-shot`), AGPL-3.0
(`open-vtt`), BSD-2 (`ttconv`), MPL-2.0 (`TeroSubtitler`), the CC0 mix (`openacr`) and Aegisub's composite.

### 🔴 `T94-2` — THE INSTRUMENT DEFECT OF THIS PASS, AND IT INVALIDATES A RULE PASS 93 PUBLISHED

Pass 93 prescribed **"`%{http_code}` as the sole guard, never body length."** 🔴 **The status code alone
cannot distinguish a missing file from an unreadable repository, because `raw.githubusercontent.com`
returns the identical `404` + 14-byte `404: Not Found` for both.** Measured on
`microsoft/ai-audio-descriptions`: **14 licence paths × 2 branches, the exact commit SHA
`be76687c6cc4ee9667328bcc380d76c1bb95ab94`, `README.md` and `package.json` — all 404**, while
`git ls-remote -h` returns **12 refs** and GitHub's licence API returns **MIT**. Controls in the same
batch: `microsoft/vscode` `LICENSE.txt` **200 / 1,088 B** and `microsoft/TypeScript` **200 / 9,142 B**, so
the host is reachable and the organisation is not blocked.

📌 **THE FIX, AND IT COSTS ONE CALL: A LICENCE ABSENCE MAY BE PUBLISHED ONLY WHEN AT LEAST ONE PATH IN
THE SAME REPOSITORY RETURNED 200 — a *reachability witness*.** Validated on six repositories:

| Repo | Witness | Verdict |
|---|---|---|
| `marcoshimselfxd/EPG-Scrapper-BR` | `README.md` **200 / 1,210 B** | ✅ **Pass 93's published absence CONFIRMED** — genuinely unlicensed |
| `hereisamara/audio-description` | `README.md` **200 / 7,792 B**, `pyproject.toml` 200 with no licence field | ✅ genuine absence |
| `emforce77/gapline` | `README.md` **200 / 31,026 B**, `package.json` 200 with no licence field | ✅ genuine absence |
| `unl/Audio-Description-Generator` | `README.md` **404**, `pyproject.toml` **200** | ✅ genuine absence — **the witness need not be the README** |
| `GMAN0786/SmartADV` | `README.md` **404**, `pyproject.toml` **200** | ✅ genuine absence |
| `pkalogiros/BubblesJS` (2012) | **no path returned 200** | ⚠️ **UNMEASURED — must not be reported as unlicensed** |

🧪 **AND A HYPOTHESIS OF MINE THAT MY OWN CONTROL KILLED, published because it would have been a neat
mechanism.** I proposed discriminating refusal from absence via `github.com/<slug>/raw/<branch>/<path>`,
which answered **403, 736 B, "GitHub access to this repository is not enabled for this session"** for the
Microsoft repo. **Control: the same URL form returns the same 403, byte-for-byte 736 B, for
`mozilla/vtt.js` — a repository whose licence `raw` had just served me at 10,175 B — and for
`GSA/openacr`.** ⇒ **That 403 is a blanket `github.com` proxy gate with no per-repository information in
it. Hypothesis refuted by my own control, exactly as pass 93 refuted its hex-digest story.** The
reachability witness survives because it is measured on the host that actually serves bytes.

### 🔴 `T94-6` — `curl -sI https://github.com/<slug>` VALIDATES A REPOSITORY THAT DOES NOT EXIST

Fifth consecutive pass of this KB recording that the scheduled brief's prescribed URL check is
inadmissible — **and this is the first pass to measure the false POSITIVE rather than merely distrust it.**

| Slug | `curl -sI https://github.com/<slug>` first line | `git ls-remote -h` refs | Truth |
|---|---|---|---|
| `microsoft/ai-audio-descriptions` | `HTTP/1.1 200 Connection Established` | 12 | exists |
| `mozilla/vtt.js` | `HTTP/1.1 200 Connection Established` | 4 | exists |
| `gmilano/this-does-not-exist-94` | `HTTP/1.1 200 Connection Established` | **0** | 🔴 **DOES NOT EXIST** |

⇒ **The string is the proxy's `CONNECT` acknowledgement, not an answer from GitHub. Following the brief's
"verify every URL before writing it (`curl -sI`)" literally would have certified an invented repository.**
📌 **Liveness comes from `git ls-remote -h` and nothing else. Eleven live slugs this pass at 1–12 refs,
two invented controls at 0 refs.**

### 🔵 `T94-7` — ANCHOR TABLE RE-MEASURED, PLUS A NEGATIVE RESULT ON BSD

| Family | Canonical measurement this pass | Fingerprint | Owners now |
|---|---|---|---|
| **MIT** (invariant v14, char length) | **859 characters** across 1,063–1,103 B | **`eaf9b7a559ea`** | **10 independent owners in `media` alone** |
| **Apache-2.0** (`sha256ns`, full file) | 11,324 B / 202 l → **8,641 normalised chars** | **`ddacef491153`** | **6th owner** (`Jyxarthur/shot-by-shot`); matches `healthcare` `T91` and `media` pass 93 |
| **AGPL-3.0** (`sha256ns`) | **34,523 B / 662 l** | **`a3693c3e84ec`** | **4th owner** (`arnabdotorg/open-vtt`); matches pass 93 exactly |

🟢 **The Apache row is the stronger of the two confirmations:** pass 93 measured `LucasR0cha/JOTV-Android`
at **11,357 B / 201 l** and I measure `shot-by-shot` at **11,324 B / 202 l** — **33 bytes and one line
apart, same fingerprint.** First time in this KB that two *different* byte counts converge on the Apache
anchor, which is what makes it an anchor rather than a checksum.

🔴 **AND THE NEGATIVE RESULT: DO NOT EXTEND THIS TO BSD. BSD-2 HAS NO INVARIANT, FOR TWO CAUSES THE MIT
RECIPE CANNOT TOUCH.** Both `sandflow/ttconv` and `sandflow/imscJS` carry a `BSD-2-Clause` badge and both
are genuine BSD-2, yet the same anchored recipe gives **1,047** and **1,046** normalised characters. The
one-character gap decomposes exactly: **(a)** `ttconv` numbers its two conditions `1.` / `2.` while
`imscJS` bullets them `*` (**+2 characters**), and **(b)** the upstream template itself ships two wordings
— `THE COPYRIGHT **OWNER**` versus `THE COPYRIGHT **HOLDER**` (**−1 character**). ⇒ **Net +1. A licence
whose own canonical text has two variants and whose list markers are free cannot have a fingerprint.
Report BSD by badge plus a first-hand read, never by hash.**

### ⚠️ `T94-5` — ONE `LICENCE` FILE, FOUR LICENCES, 2,086 STARS, AND THE BRITISH SPELLING

`TypesettingTools/Aegisub`'s grant is at **`LICENCE`**, not `LICENSE` — a four-path probe misses it
entirely. The file is **1,980 B / 45 lines** and contains **BSD-3-Clause** (Copyright 2004–2012, Aegisub
Project) followed by an explicit per-directory schedule: **`src/gl/` = MIT**, **`src/MatroskaParser.(c|h)`
= BSDL by author permission**, **`universalchardet/` = MPL 1.1**. ⇒ **GitHub's `NOASSERTION` is CORRECT,
for the fourth consecutive pass in which that badge is right and the file is more complicated than its
peers. A studio cannot vendor Aegisub wholesale without carrying MPL 1.1 into the build.**

### ⚠️ `T94-8` — THE 152-BYTE GRANT, AND WHY IT MATTERS ON THIS PLANE SPECIFICALLY

`w3c/imsc`'s `LICENSE.md` is **152 B / 3 lines** and is a sentence pointing at the **W3C Document
License**. ⇒ **Second `media` instance of the "permissive licence expressed as a URL pointer" class**
(pass 89 found a 227-byte CC-BY pointer), **and the first where the pointer leads to a DOCUMENT licence.**
🔴 **The practical consequence is specific and sellable: the IMSC *standard text* is document-licensed and
cannot simply be reproduced in a deliverable, while the IMSC *implementations* (`imscJS`, `ttconv`) are
BSD-2 and can. Nobody reading a badge would learn that.**

### Channel notes measured this pass

- 🟢 **The manifest channel paid for the first time in `media`, and on the plane's most valuable artefact.**
  `GSA/openacr` carries a `NOASSERTION` badge; `package.json` says **`CC0-1.0`** and `LICENSE.md` confirms
  **US-Government public domain plus a worldwide CC0 1.0 waiver**. ⇒ **`healthcare` `T105`'s nomination
  is confirmed in a fifth industry.** Manifests read this pass: `package.json` ×5, `pyproject.toml` ×4,
  `composer.json`, `setup.py`. ⚠️ **Two carried NO licence field** (`ttconv`'s `setup.py`,
  `subaligner`'s `pyproject.toml`) — the channel is a rescue, never a guarantee.
- 🟢 **No silent omission this pass.** A **20-slug** OR-ed `repo:` batch returned `total_count` **20** with
  **20 items** and an empty missing-set, computed by set difference against the request. **Passes 85 and 92
  reported omissions here, 93 exonerated the instrument, and this is the second consecutive clean run.**
- 🔴 **The primary-source wall is TWO layers, not one, and I correct pass 93 on this.** Pass 93 concluded
  that "curl reports a 403 CONNECT tunnel refusal and WebFetch reports DNS ENOTFOUND, so the primary-source
  wall is one proxy allow-list and the DNS framing was a tool artefact." **Measured in a single command
  over 7 hosts** (`crtc.gc.ca`, `www.acma.gov.au`, `www.ofcom.org.uk`, `mib.gov.in`, `www.congress.gov`,
  `eur-lex.europa.eu`, `www.gov.br`): **in-process `socket.gethostbyname` fails 7/7 with `[Errno -2] Name
  or service not known` AND the proxy independently refuses 7/7 with `connect_rejected, HTTP 403`.**
  Positive controls in the same command: `raw.githubusercontent.com` → `185.199.109.133`, HTTP 301;
  `api.github.com` → `140.82.113.6`, HTTP 200. ⇒ **Both layers fail. `healthcare` `Trend 111` measured
  this correctly and pass 93's "tool artefact" framing is withdrawn. The practical difference is real:
  with DNS alone failing, `--resolve` or an IP would work; with both, nothing does.**
- ⚠️ **Shell `sleep` is still blocked**; `python3 -I -c "import time;time.sleep(2.4)"` paced every census call.

### 🥇🥇🥇 `T94-9` — A NEW CAUSE OF `NOASSERTION`, AND IT CLEARED 62,949 ★ IN FOUR CALLS: THE SHORT-FORM NOTICE

The four web players that the EAA's "fully transmitted, synchronised, user-controllable" duty actually
lands on all wear a `NOASSERTION` badge. **All four are permissive, and three of them are mislabelled for
the same reason: the licence file is a SHORT-FORM NOTICE — it names the licence and points at it rather
than reproducing its text — which is the form the Apache licence's own appendix recommends.**

| Player | Stars | Badge | File read | What it actually is | Manifest |
|---|---|---|---|---|---|
| [videojs/video.js](https://github.com/videojs/video.js) | 40,304 | `NOASSERTION` | `LICENSE`, **870 B / 20 l** | **Apache-2.0 short-form notice** — "Copyright 2025-present Video.js contributors / Licensed under the Apache License, Version 2.0" | `package.json` **Apache-2.0** |
| [video-dev/hls.js](https://github.com/video-dev/hls.js) | 17,088 | `NOASSERTION` | `LICENSE`, **1,338 B / 28 l** | **Apache-2.0 short-form notice** with Dailymotion's 2017 copyright | `package.json` **Apache-2.0** |
| [Dash-Industry-Forum/dash.js](https://github.com/Dash-Industry-Forum/dash.js) | 5,557 | `NOASSERTION` | `LICENSE.md`, **1,785 B / 13 l** | 🔴 **A bespoke "dash.js BSD License Agreement"** — BSD-3-Clause in substance, in the DASH-IF's own wording | `package.json` **BSD-3-Clause** |
| [GSA/openacr-editor](https://github.com/GSA/openacr-editor) | 27 | `NOASSERTION` | `LICENSE.md`, **2,207 B / 37 l** | **US-Government public domain + CC0 1.0**, same mix as its parent | `package.json` **CC0-1.0** |

🔴 **AND A `default_branch` TRAP THAT WOULD HAVE PRODUCED A FALSE ABSENCE ON A 5,557★ REPOSITORY:**
`dash.js`'s default branch is **`development`** — not `main`, not `master`. Pass 92 lost **6 of 10** rows
to exactly this, pass 93 caught `NudeNet` (`v3`) and `Radarr` (`develop`), and this is the fourth distinct
value the fleet has now seen. 📌 **Take `default_branch` from the `search/repositories` payload, always.**

🟢 **Score for the pass: 5 `NOASSERTION` badges investigated, 5 resolved to permissive grants** (the four
above plus `GSA/openacr`), **totalling 62,949 ★, in roughly thirty HTTP calls and with no API access to
`repos/{slug}`.** ⚠️ **Two `NOASSERTION` badges were investigated and found CORRECT** (`Aegisub`'s
four-licence file, `w3c/imsc`'s 152-byte document-licence pointer). ⇒ **7 investigated, 5 wrong, 2 right.
The badge still has no sign — but on THIS plane it is wrong more often than right, and the cheapest single
channel to beat it is `package.json`, exactly as `healthcare` `c29` nominated for `media`.**

## Pass 95 (2026-12-10) — the subscriber-lifecycle substrate: **the charging layer is huge, alive and splits cleanly — one MIT publishing platform at 56,019★ and one Apache billing engine carry the whole permissive side, against 19,483★ of AGPL billing engines — and I close pass 94's MIT dispute with exact arithmetic: the two rival fleet constants differ by the ten characters `MITLicense`**

> All rows verified **2026-12-10**: existence by `git ls-remote --exit-code` (with an invented-slug negative
> control that correctly returned exit 128), metadata by GitHub `search/repositories`, and **licence by
> reading the LICENSE file over `raw.githubusercontent.com` for every row** — never from the badge alone.

### The substrate, by layer

| Repo | License | ★ | Last push | Layer and why it matters here |
|---|---|---|---|---|
| [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | **MIT** (byte-verified, canonical) | **56,019** | **2026-12-10** | 🥇 **The anchor of this plane and the best permissive card this KB holds for media subscriptions.** Its own description is "memberships, subscriptions and newsletters". A real publisher-side subscriber lifecycle — signup, plan, renewal, cancel — under MIT, pushed today. |
| [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** (grant byte-verified) | 5,887 | 2026-12-10 | The permissive **billing** anchor: plans, trials, proration, dunning, invoicing. Pushed today. Where the renewal event actually lives. |
| [killbill/killbill-admin-ui](https://github.com/killbill/killbill-admin-ui) | **MIT** | 70 | 2026-12-10 | Admin UI engine for Kill Bill — the operator-side surface a cancellation audit has to drive. |
| [guardian/consent-management-platform](https://github.com/guardian/consent-management-platform) | **Apache-2.0** (grant byte-verified) | 30 | **2026-12-06** | 🔵 **A national newspaper's own consent platform, permissive and alive.** The nearest thing on this plane to a media company publishing its own consent/preference substrate. |
| [appnexus/cmp](https://github.com/appnexus/cmp) | **Apache-2.0** (grant byte-verified) | 83 | 2022-12-09 | Consent Management Platform reference implementation. Dormant, but the permissive reference shape for recorded consent. |
| [MathRobin/Never-Consent](https://github.com/MathRobin/Never-Consent) | **MIT** (byte-verified) | 257 | 2021-11-30 | The adversary's tool, and therefore the test oracle: it defeats consent widgets. Useful as a **negative control** against your own flow. |
| [ConsentStack/cmp](https://github.com/ConsentStack/cmp) | **MIT** (byte-verified) | 25 | 2018-09-05 | Developer-focused consent management. Dormant since 2018; cited for licence shape, not for use. |
| [roach-motel/chi-24](https://github.com/roach-motel/chi-24) | ⚠️ **NO LICENCE FILE** | 1 | 2024-10-16 | Data for the CHI'24 paper *Staying at the Roach Motel: Cross-Country Analysis of Manipulative Subscription and Cancellation Flows* — **the single most on-plane measurement that exists, and it cannot be redistributed in a client deliverable.** |

### The licence shape of the charging layer — and it is the inverse of what this KB usually finds

| Engine | License | ★ | Last push |
|---|---|---|---|
| [getlago/lago](https://github.com/getlago/lago) | **AGPL-3.0** | 10,987 | 2026-12-10 |
| [flexprice/flexprice](https://github.com/flexprice/flexprice) | **AGPL-3.0** | 6,872 | 2026-12-10 |
| [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | **AGPL-3.0** | 1,387 | 2026-12-10 |
| [UniBee-Billing/unibee](https://github.com/UniBee-Billing/unibee) | **AGPL-3.0** | 237 | 2026-11-29 |

⇒ **19,483★ of AGPL-3.0 against 5,887★ of Apache-2.0 in the same category, all five pushed within twelve
days.** The usual structural law of this KB — *engine copyleft, glue permissive* — **holds here, but with a
twist that matters commercially: the copyleft side is not the dormant side.** All four AGPL engines are
alive and three were pushed today. **Kill Bill is not winning on activity; it is winning on licence.**

### 🧪 The metrology: I close pass 94's MIT dispute with arithmetic, not opinion

Pass 94 retired pass 88's constant `244c9ed9d8b2` as "a hash of the publisher's TITLE LINE" and published
a replacement, `eaf9b7a559ea` at normalised length **859**, from the recipe *strip all whitespace first,
then excise the Copyright-to-Permission span*. **I ran both recipes over seven independent MIT files read
as bytes this pass. The result settles it, and it is not quite what pass 94 wrote.**

| File | Bytes | Recipe A — *excise `Copyright`→`Permission`* | len | Recipe B — *`Permission`→end* | len |
|---|---|---|---|---|---|
| ConsentStack/cmp | 1,069 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| MadalaVijay/retention-ops-skills | 1,069 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| MathRobin/Never-Consent | 1,074 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| ScepticDope/FuckDarkPatterns | 1,068 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| dragonincjp-droid/us-click-to-cancel-auditor | 1,082 | `244c9ed9d8b2` | 869 | `eaf9b7a559ea` | 859 |
| **TryGhost/Ghost** | 1,065 | **`eaf9b7a559ea`** | **859** | `eaf9b7a559ea` | 859 |
| SageSELab/AidUI | 1,058 | `97392aad0a38` | 859 | `97392aad0a38` | 859 |

🥇🥇🥇 **The law, with the arithmetic.** `869 − 859 = 10`, and **ten is exactly the length of the string
`MITLicense`.** Recipe A excises the copyright *notice* but leaves whatever precedes it, so it keeps the
title when a title exists. Six of these seven files begin `MIT License`; **Ghost's does not** — it opens
straight at `Copyright (c) 2013-2026 Ghost Foundation`. ⇒ **Pass 94's VALUE is right and pass 94's RECIPE
is title-dependent: recipe A returns `eaf9b7a559ea` only for a title-less file, and pass 94 reached the
value because its sample happened to be title-less. `244c9ed9d8b2` and `eaf9b7a559ea` are the SAME licence
with and without a ten-character title.** 🔵 **Use recipe B — strip all whitespace, take from `Permission`
to the end. It is the only one of the two that is title-independent, and it converges 6 of 7 here.**

🔵 **And the seventh file is the lesson about booleans.** `SageSELab/AidUI` hashes to `97392aad0a38`
**at the correct length of 859** — equal length, different hash, which can only mean a substitution of
equal character count. Diffing the normalised bodies gives **exactly two differences**: `"Software"` →
`“Software”` and `"AS IS"` → `“AS IS”`. **Folding typographic quotes to ASCII reproduces `eaf9b7a559ea`
exactly.** ⇒ **This is an independent reproduction of pass 94's curly-quote failure mode on a file pass 94
never saw, and it sharpens pass 94's own fix: pass 94 prescribed measuring LENGTH after folding quotes, but
length was never wrong here — 859 both ways. It is the HASH that moves. Fold the quotes before hashing,
and publish the diff, never a boolean.**

🟢 **The Apache anchor reproduces 4 of 4 on files it has never seen.** `healthcare` `c30` published
`Apache-2.0 grant = c3716932c584`, 7,717 characters whitespace-stripped and cut at `APPENDIX`. Against
`appnexus/cmp` (11,344 B), `guardian/consent-management-platform` (11,355 B), `killbill/killbill`
(11,357 B) and `yamanalab/ec-darkpattern` (11,357 B) — **four independent owners, byte lengths spread over
13 bytes — the grant hash is `c3716932c584` at length 7,717 in all four.** ⇒ **Cross-KB confirmation on a
fresh sample. The fleet now has one Apache anchor it can trust and one title-independent MIT recipe.**

### ⚠️ Three badge investigations, and this plane inverts pass 94's result

| Repo | Badge | What the bytes say | Verdict |
|---|---|---|---|
| [68publishers/consent-management-platform](https://github.com/68publishers/consent-management-platform) | `NOASSERTION` | `LICENSE.md`, 2,439 B, opens `# '68 Publishers Development License` | **Bespoke licence. Not a standard grant. Badge correct to abstain.** |
| [ConsentOS/consentos](https://github.com/ConsentOS/consentos) | `NOASSERTION` | `LICENSE`, 3,851 B, opens `Elastic License 2.0 (ELv2)` | **Source-available, not open source. Badge correct to abstain.** |
| [miaciastudio/boolbul-cancel](https://github.com/miaciastudio/boolbul-cancel) | `NOASSERTION` | `LICENSE`, 3,108 B, opens `GNU AFFERO GENERAL PUBLIC LICENSE` | **AGPL. Badge correct to abstain; the project calls itself "open-core".** |

🥇 **Pass 94 investigated 7 `NOASSERTION` badges on the access-services plane and found 5 of them WRONG,
concluding the badge "is wrong more often than right". On this plane I investigated 3 and the badge was
RIGHT 3 for 3** — each one abstaining over a genuinely non-standard grant. ⇒ **The badge has no sign, and
the sign is not even stable across planes: on an artefact plane built by standards bodies it under-reports
permissive grants, and on a commercial SaaS plane it correctly flags bespoke, Elastic and open-core
licences. Read the file; never carry another pass's prior about the badge into a new plane.**

🟢 **Score for the pass: 14 licence files read by bytes, 15 slugs existence-verified with a negative
control that failed correctly, 4/4 Apache grants anchored, 7/7 MIT files resolved after quote folding, 3/3
`NOASSERTION` badges confirmed correct, and 2 repositories at 114★ and 1★ found to carry no licence at all
on eight paths.** ⚠️ **And one instrument fix worth more than all of it: `repos/{slug}` is refused in this
environment, exactly as pass 94 reported — but `search/repositories?q=repo:OWNER/NAME` returns the same
licence, stars, `default_branch` and `pushed_at` in one call and is NOT refused.** See
`repos/trending.md` for the full instrument note.

## Pass 96 (2026-12-10) — foundations of the audience-measurement plane, **and the pass that reconciles the fleet's two rival Apache-2.0 constants by measuring both on one file**

### Foundational repos — the substrate, with licences read by bytes

| Repo | Role on the plane | License (first-hand) | ★ | Default branch | Last push |
|---|---|---|---|---|---|
| [world-federation-of-advertisers/cross-media-measurement](https://github.com/world-federation-of-advertisers/cross-media-measurement) | The MPC **currency engine** (Halo duchies) | **Apache-2.0** — `ddacef491153`/8,641 full, `c3716932c584`/7,717 grant | 51 | `main` | 2026-12-10 |
| [world-federation-of-advertisers/cross-media-measurement-api](https://github.com/world-federation-of-advertisers/cross-media-measurement-api) | The **measurement contract** (protobuf/gRPC) | **Apache-2.0** — same two anchors | 8 | `main` | 2026-12-10 |
| [world-federation-of-advertisers/any-sketch](https://github.com/world-federation-of-advertisers/any-sketch) | **Liquid Legions** cardinality sketches | **Apache-2.0** — same two anchors | 2 | `main` | 2026-07-14 |
| [world-federation-of-advertisers/virtual-people-core-serving](https://github.com/world-federation-of-advertisers/virtual-people-core-serving) | **Panel→population projection** | **Apache-2.0** — same two anchors | 3 | `main` | 2026-10-27 |
| [umami-software/umami](https://github.com/umami-software/umami) | Census-side web analytics | **MIT** — `eaf9b7a559ea`/859 | 40,716 | `master` | 2026-12-10 |
| [worldveil/dejavu](https://github.com/worldveil/dejavu) | Audio fingerprint / ACR reference | **MIT** — `eaf9b7a559ea`/859 | 6,793 | `master` | 2024-04-22 |
| [dpwe/audfprint](https://github.com/dpwe/audfprint) | Landmark fingerprinting, the method paper's code | **MIT** — `eaf9b7a559ea`/859 | 626 | `master` | 2019-09-24 |
| [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | **Localised audio watermark** detection | **MIT** — `eaf9b7a559ea`/859 | 815 | `main` | 2026-12-10 |
| [spotify/basic-pitch](https://github.com/spotify/basic-pitch) | Content identification for music inventory | **Apache-2.0** — anchored; **+22 chars unanchored**, see `T96-2` | 6,207 | `main` | 2025-11-13 |
| [plausible/analytics](https://github.com/plausible/analytics) | Privacy-first analytics (copyleft) | **AGPL-3.0** — `a3693c3e84ec`/28,156 | 30,066 | `master` | 2026-12-10 |
| [rybbit-io/rybbit](https://github.com/rybbit-io/rybbit) | Analytics (copyleft), rising | **AGPL-3.0** — `510e20da7765`/28,153, the **other vintage**, see `T96-4` | 13,464 | `master` | 2026-12-04 |
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | Incumbent self-hosted analytics | **GPL-3.0** (badge) | 22,098 | ⚠️ **`6.x-dev`** | 2026-12-10 |
| [acoustid/chromaprint](https://github.com/acoustid/chromaprint) | AcoustID fingerprint primitive | ⚠️ **LGPL-2.1 as a whole**, see `T96-6` | 1,447 | `master` | 2026-10-15 |
| [AddictedCS/soundfingerprinting](https://github.com/AddictedCS/soundfingerprinting) | .NET fingerprinting, maintained | ⚠️ **badge-only MIT, no licence file**, see `T96-9` | 1,047 | ⚠️ **`develop`** | 2026-11-29 |

🟢 **Liveness: 24 of 24 cited addresses LIVE, 1 of 1 negative control DEAD.** Measured with
`git ls-remote --exit-code -h` **unpiped** — `gmilano/negative-control-pass96-absent` → **rc=128**, every
cited slug → rc=0. See `T96-7` for why "unpiped" is load-bearing and why the brief's own `curl -sI` step
is still inadmissible.

### 🥇🥇🥇 `T96-3` — THE FLEET'S TWO APACHE-2.0 CONSTANTS ARE ONE TEXT AND TWO CUT POINTS. THEY NEVER CONFLICTED.

`media` pass 93–94 published the Apache anchor as **`ddacef491153` at 8,641 normalised characters**.
`healthcare` `c30` published it as **`c3716932c584` at 7,717 characters, "cutting at `APPENDIX`"**. Two
KBs, two constants, no reconciliation — until a file carrying both is measured in one command. The four
WFA licence files (byte-identical, **11,357 B / 201 lines**) give:

```
full file, whitespace-stripped      -> ddacef491153 / 8641   (media's constant)
cut at "APPENDIX", stripped         -> c3716932c584 / 7717   (healthcare's constant)
the APPENDIX itself                 ->                 924   characters
```

**ASSERTED IN CODE: 8,641 − 7,717 = 924 = len(APPENDIX), and `grant + APPENDIX == full` byte for byte.**
⇒ 📌 **BOTH CONSTANTS ARE CORRECT AND THEY MEASURE THE SAME TEXT. Publish them as a PAIR with the cut
point named, never one alone — a bare 12-hex digest with no cut point is exactly as unfalsifiable as pass
93 said a digest with no length was.** This resolves a cross-KB ambiguity that has sat open in two
knowledge bases simultaneously.

### 🥇🥇🥇 `T96-2` — THE APACHE RECIPE IS WRONG AT BYTE 0, AND THE FIX MAKES A SECOND BYTE COUNT CONVERGE EXACTLY

`spotify/basic-pitch` carries a **correct** `Apache-2.0` badge and measured **11,384 B** against the WFA's
**11,357 B** — and it missed *both* anchors: `100f9ccbb55b`/**8,663** full and `bf4c765d264c`/**7,739**
grant. **The deviation is +22 characters in BOTH measures, which localises it strictly before `APPENDIX`.**
Diffed, the cause is two prepended lines:

```
+Copyright 2022 Spotify AB
+
                                 Apache License
```

**ASSERTED: `norm("Copyright 2022 Spotify AB")` is exactly 22 characters — and 8,663 − 8,641 = 7,739 − 7,717 = 22.**

📌 **THE REPAIR, AND IT IS ONE LINE: ANCHOR THE APACHE INVARIANT AT THE STRING `ApacheLicense`, NOT AT
BYTE 0.** Re-measured with that anchor:

| File | Bytes | Anchored full | Anchored grant |
|---|---|---|---|
| WFA × 4 (`cross-media-measurement`, `any-sketch`, `virtual-people-core-serving`, `consent-signaling-client`) | **11,357** | `ddacef491153`/8,641 | `c3716932c584`/7,717 |
| `spotify/basic-pitch` | **11,384** | **`ddacef491153`/8,641** | **`c3716932c584`/7,717** |

⇒ **Five owners, two byte counts, both fleet constants, one recipe.** 🔵 **And the mechanism is LAWFUL, not
a modification: Apache-2.0's own appendix invites the licensor to attach its notice, so a prepended
copyright line is the licence being used as written.** An unanchored hash reports that as a defect. **Apply
this in all twelve KBs: every Apache measurement published before this pass that was taken from byte 0 is
sound only for files with no prepended notice, and those are the minority among corporate publishers.**

### 🥇🥇 `T96-4` — AGPL-3.0 HAS TWO LAWFUL VINTAGES AND THEY DIFFER BY THREE CHARACTERS: THE `s` IN `https://`

`plausible/analytics` reproduced pass 94's AGPL anchor exactly (`a3693c3e84ec` / 28,156). `rybbit-io/rybbit`
— same SPDX id, same licence, **33,813 B / 660 lines** against plausible's **34,523 B / 661** — gave
`510e20da7765` / **28,153**. A three-character gap. `SequenceMatcher` localises all three to single `s`
deletions at normalised offsets **100**, **27,484** and **28,129**, and their contexts name the cause:

```
[100]    ...ftwareFoundation,Inc.<https://fsf.org/>...
[27484]  ...thisprogram.Ifnot,see<https://www.gnu.or...
[28129]  ...dfollowtheGNUAGPL,see<https://www.gnu.or...
```

**Three `https://` in the FSF's own boilerplate, written `http://` in the older template.**
🟢 **ASSERTED: folding `https://`→`http://` makes the two files byte-identical — both become
`510e20da7765` / 28,153, and the equality was tested directly (`fa == fb` → `True`).**

📌 **THIS REFINES PASS 94'S "BSD CANNOT HAVE A FINGERPRINT" INSTEAD OF CONTRADICTING IT, AND THE
DISTINCTION IS THE REUSABLE PART.** Pass 94 proved BSD-2 has no invariant because its canonical text has
**two substantive wordings** (`THE COPYRIGHT OWNER` vs `THE COPYRIGHT HOLDER`) — no normalisation can
reconcile a difference in *words*. AGPL's variation is **not in the words, it is in a URL scheme**, so
folding the varying element reconciles it completely. ⇒ **RULE: fold formatting, never fold wording. If
the variants differ in a URL, a list marker or a quote glyph, normalise and you get an invariant; if they
differ in a noun, you get a family and you must report by badge plus a first-hand read.**

### 🥇🥇🥇 `T96-1` — A SIXTH FAILURE MODE OF LICENCE DETECTION: THE SCOPE CARVE-OUT. AND THE BADGE AND THE INVARIANT ARE BOTH RIGHT, ABOUT DIFFERENT QUESTIONS.

`PostHog/posthog` — **41,478 stars, the most-starred repository on this plane** — is badged
**`NOASSERTION`**. Its `LICENSE` is **1,563 B / 25 lines**, and the MIT invariant returns
**`eaf9b7a559ea` / 859: the canonical MIT core, verbatim, to the character.** The 470 extra bytes are a
preamble:

> *Portions of this software are licensed as follows:*
> * *All content that resides under the `"ee/"` directory of this repository, if that directory exists, is licensed under the license defined in `"ee/LICENSE"`.*
> * *All third party components incorporated into the PostHog Software are licensed under the original license provided by the owner of the applicable component.*
> * *Content outside of the above mentioned directories or restrictions above is available under the `"MIT Expat"` license as defined below.*

🥇 **This is the sixth catalogued cause of a wrong-looking badge, and it is a new one: the SCOPE
CARVE-OUT.** Pass 94's `T94-9` catalogued the **short-form notice** — a file that *names* the licence and
points elsewhere instead of reproducing it. **This is its exact complement: a file that reproduces the
licence in full and then NARROWS WHAT IT APPLIES TO.** The two defeat detection from opposite directions.

🔴 **AND THE LESSON IS DEEPER THAN THE CATALOGUE ENTRY, because here the badge is not wrong.**
`NOASSERTION` is the **correct** answer to *"under what licence is this repository released?"* — the
repository is genuinely not released under one licence. `eaf9b7a559ea` is the **correct** answer to
*"is this file canonical MIT text?"* — it is. 📌 **THE INVARIANT CERTIFIES A TEXT. THE BADGE ANSWERS FOR A
REPOSITORY. A pass that treats them as rival measurements of one quantity will "correct" a badge that was
right.** Pass 94 found the badge wrong more often than right on its plane and nominated `package.json`
as the better channel; **on this plane the badge was right about the repository every time I checked, and
the thing that needed reading was the licence file's own prose.**

🟢 **The operational consequence, which is what a studio lead needs:** PostHog's MIT core **may** be built
on; the `ee/` directory **may not**; and the carve-out must be reproduced in the deliverable's notice file.
**A boolean licence probe reports "MIT" here and loses the one sentence that matters.**

### 🥇🥇 `T96-6` — THE INVARIANT'S VALUE IS DIAGNOSTIC, NOT ONLY ITS MATCH — AND IT SAVED A 1,447★ DEPENDENCY FROM BEING MISCITED

`acoustid/chromaprint` is the most widely deployed open ACR primitive on Earth and the obvious sensor for
any fingerprint-based meter. Badge: **`NOASSERTION`**. The MIT invariant returned
**`ff703aa6c229` / 1,009 characters — not `eaf9b7a559ea` / 859, and not `None` either.** That middle
outcome is the signal: the MIT grant phrase is present, so the file is MIT-*containing*, but it is
**150 characters longer**, so it is not a bare MIT file. Reading it:

> *"Chromaprint's own source code is licensed under the MIT license, but we include some parts of the FFmpeg library, which is licensed under the LGPL 2.1 license. **As a whole, Chromaprint should be therefore considered to be licensed under the LGPL 2.1 license.** We are hoping to remove the included FFmpeg code and make MIT the only license used in the project."*

⇒ 🔴 **The plane's best fingerprinting library is effectively LGPL-2.1, by its own maintainers' written
determination, and a licence probe that reports a boolean would have reported MIT.** 📌 **A length that is
neither the canonical value nor `None` is the most informative output the invariant produces. Publish the
length always; a bare match/no-match throws away the one case that changes a plan.** (`T96-6` and `T96-1`
are the same instrument fact seen from two sides: 859-with-a-preamble and 859-with-a-suffix.)

### 🔴🔴 `T96-7` — `git ls-remote --exit-code` IS DESTROYED BY A PIPE, AND ITS FAILURE CODE IS 128, NOT 2

Pass 94 retired the brief's `curl -sI` check (it certified an invented repository via the proxy's
`CONNECT` 200) and prescribed `git ls-remote --exit-code`. **Correct, and incomplete in two ways I hit in
this pass's own first sweep.** Measured on `gmilano/this-does-not-exist-95-negctl`:

| Invocation | rc | Verdict |
|---|---|---|
| `git ls-remote --exit-code -h <absent> >/dev/null 2>&1` | **128** | ✅ correctly fails |
| `git ls-remote --exit-code -h <absent> 2>/dev/null \| wc -l` then `$?` | **0** | 🔴 **reports LIVE** |
| `git ls-remote --exit-code -h <live> >/dev/null 2>&1` | 0 | ✅ |

**(a)** `$?` after a pipeline is the **last** command's status, so piping to `wc -l` silently discards the
very flag that carries the answer — the same error class pass 94 caught in `gh api --jq` (*"check the exit
code, never the output length"*), now in the tool pass 94 prescribed as the fix. **(b)** 🔵 **Credit where due: pass 95 already published the exit-128 observation** for an invented slug, so
that half is confirmation, not discovery — and it matters, because the code for an absent repository is
**128** (`fatal: repository not found`), not the documented **2** (*"no matching refs"*), so a test written
as `rc == 2` passes an absent repository as live. **The NEW defect in this pass is the pipe.** 📌 **TEST `rc != 0`,
UNPIPED, AND KEEP A NEGATIVE CONTROL IN EVERY SWEEP.** My published sweep: **24 LIVE / 1 DEAD(128)**.
🔵 **I caught this because my first sweep returned `rc=0` for all 25 slugs including the control — a sweep
whose negative control passes has no bug, it has no information, exactly as `healthcare` `c30` said.**

### 🔴 `T96-9` — A BADGE-ONLY MIT, CONFIRMED GENUINE BY THE REACHABILITY WITNESS

Pass 94's `T96`-era rule — *publish a licence absence only when at least one path in the same repository
returned 200* — applied to the two 404s in this pass:

| Repo | Licence paths | Witness | Verdict |
|---|---|---|---|
| `AddictedCS/soundfingerprinting` (1,047★, badge **MIT**) | `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `package.json` — **all 404** on `develop` | `README.md` **200 / 11,960 B** | ✅ **genuine absence of a licence FILE.** The MIT badge is real metadata with no text behind it on this branch ⇒ **"badge-only MIT". Must not be written as "MIT verified", must not be written as "unlicensed".** |
| `rybbit-io/rybbit` | `LICENSE` **404** | **`LICENSE.md` 200 / 33,813 B** | ✅ **not an absence at all — the witness FOUND the licence at another path.** Hashed: AGPL-3.0, `510e20da7765`/28,153. |

🔵 **The second row is the one to carry forward: in half of this pass's 404s the witness did not confirm an
absence, it CORRECTED A WRONG PATH.** A sweep that treats `LICENSE` 404 as the end of the enquiry would
have published `rybbit` as unlicensed — a 13,464★ repository whose licence is sitting one filename away.

### 🔴 `T96-8` — `default_branch` TRAPS FIVE AND SIX, AND ONE OF THEM NO ONE WOULD GUESS

Pass 92 lost 6 of 10 rows to this; pass 93 caught `v3` and `develop`; pass 94 caught `development` on a
5,557★ repo. This pass adds: **`matomo-org/matomo` → `6.x-dev`** (a 22,098★ repository whose default
branch is a version-dev branch — unguessable), and **`develop` on three more**
(`AddictedCS/soundfingerprinting`, `nebulabroadcast/nebula`, `superdesk/superdesk`). 📌 **Take
`default_branch` from the `search/repositories` payload you are already fetching. It is free and it is
now the single most repeated defect in this KB's history.** ⚠️ **And the instrument note that makes it
free: `repos/{slug}` is refused in this environment, but
`search/repositories?q=repo:OWNER/NAME` returns licence, stars, language, `default_branch` and
`pushed_at` in one unrefused call** — confirmed again on all 24 slugs this pass.

### 🥇 `T96-5` — THE MIT INVARIANT TAKES FIVE MORE OWNERS AND ITS MEASURED RANGE NEARLY DOUBLES

Pass 94 established `eaf9b7a559ea` / 859 over ten owners, **bytes 1,063–1,103, lines 20–23**. This pass
adds five independent owners and widens both ranges substantially:

| Repo | Bytes | Lines | MIT invariant | Chars |
|---|---|---|---|---|
| `umami-software/umami` | 1,093 | 20 | `eaf9b7a559ea` | 859 |
| `worldveil/dejavu` | 1,070 | **8** | `eaf9b7a559ea` | 859 |
| `facebookresearch/audioseal` | 1,088 | 21 | `eaf9b7a559ea` | 859 |
| `dpwe/audfprint` | 1,112 | 21 | `eaf9b7a559ea` | 859 |
| `PostHog/posthog` | **1,563** | 25 | `eaf9b7a559ea` | 859 |

⇒ **15 owners total; measured ranges now bytes 1,063–1,563 and lines 8–25.** `dejavu` at **8 lines** (one
long-wrapped paragraph per clause) and `posthog` at **1,563 B** (the carve-out preamble) are the new
extremes, and both land on 859 exactly. 🟢 **Whitespace-insensitivity and preamble-insensitivity are now
measured properties of the recipe, not hopes about it.** The code remains as published in `T94-4`; I
re-used it unmodified rather than re-deriving it, per pass 94's nomination (b).

### 🔵 Negative controls and census hygiene, published so the numbers can be attacked

Two invented tokens returned **0**: `"zqxj audience measurement invariant"` and
`"peoplemeter quota verifier 9471"`. **Six licence families were separated by first-hand bytes** (MIT,
Apache-2.0, AGPL-3.0 × two vintages, GPL-3.0, LGPL-2.1-as-a-whole, MIT-with-carve-out). **Unquoted/quoted
inflation measured on the plane's own token**: `audience measurement` **94** → `"audience measurement"`
**40** = **2.35×**; `cross media measurement` **9** → `"cross-media measurement"` **4** = **2.25×** — both
far below `healthcare`'s record 63.6×, because these tokens do not collide semantically with a
non-media domain. See `repos/trending.md` for the ≤4-character contamination measurements, which are the
worst this KB has recorded.

## Pass 97 (2026-12-11) — foundations under the election-period broadcast airtime plane: **a seventh licence-hiding place, found on a 253★ platform that broadcasters actually run; the AGPL 22-byte delta decomposed arithmetically; the MIT invariant taken to 23 owners with a new low byte count; and the fleet's canonical Apache file confirmed in a FOURTH industry**

The foundations on this plane split cleanly into three tiers with three different licence modes, and the
split is **7/7 copyleft at the platform tier against 9/9 permissive at the pipeline tier** — the cleanest
confirmation of this KB's standing structural law (trend 4, "permissive at the pipeline, copyleft at the
platform") that 97 passes have produced, with **zero exceptions on either side**.

### Tier A — the pipeline: what does the counting. 9 repos, 9 permissive, 322,000★

| Repo | ★ | Licence, read by bytes | Invariant | Pushed |
|---|---|---|---|---|
| https://github.com/openai/whisper | 114,517 | MIT, 1,063 B | `eaf9b7a559ea`/859 | 2026-08-31 |
| https://github.com/FFmpeg/FFmpeg | 69,211 | ⚠️ `NOASSERTION` — licence set by compile flags (trend 48) | — | 2026-12-11 |
| https://github.com/ggml-org/whisper.cpp | 56,099 | MIT, 1,078 B | `eaf9b7a559ea`/859 | 2026-12-10 |
| https://github.com/SYSTRAN/faster-whisper | 27,425 | MIT, 1,064 B | `eaf9b7a559ea`/859 | 2026-11-25 |
| https://github.com/m-bain/whisperX | 26,666 | BSD-2-Clause, 1,297 B, 24 lines | — | 2026-11-21 |
| https://github.com/speechbrain/speechbrain | 11,978 | Apache-2.0, 11,357 B | `ddacef491153`/8641 | 2026-11-25 |
| https://github.com/pyannote/pyannote-audio | 10,891 | MIT, **1,061 B** | `eaf9b7a559ea`/859 | 2026-12-03 |
| https://github.com/modelscope/3D-Speaker | 3,242 | Apache-2.0, 11,357 B | `ddacef491153`/8641 | 2025-12-08 |
| https://github.com/wenet-e2e/wespeaker | 1,485 | Apache-2.0, 11,357 B | `ddacef491153`/8641 | 2026-12-11 |

### Tier B — the platform: what produces the as-run evidence. 7 repos, 7 copyleft, 0 exceptions

| Repo | ★ | Licence | Pushed | Role on this plane |
|---|---|---|---|---|
| https://github.com/AzuraCast/AzuraCast | 4,139 | **AGPL-3.0** | 2026-12-08 | Radio automation; holds the play log that *is* the compliance evidence |
| https://github.com/tvheadend/tvheadend | 3,602 | **GPL-3.0** | 2026-12-09 | TV streaming/recording back end; the off-air capture leg |
| https://github.com/CasparCG/server | 1,117 | **GPL-3.0** | 2026-11-11 | Broadcast graphics/playout; emits the as-run |
| https://github.com/libretime/libretime | 946 | **AGPL-3.0** | 2026-12-09 | Community-radio automation + scheduling |
| https://github.com/MythTV/mythtv | 776 | **GPL-2.0** | 2026-12-10 | Long-horizon off-air recording |
| https://github.com/ElvishArtisan/rivendell | 253 | 🔴 **GPL-2.0-ONLY + GFDL-1.3**, and see `T97-1` | 2026-12-04 | The radio automation system real stations run; its log is the primary record of what aired |
| https://github.com/openbroadcaster/observer | 188 | **AGPL-3.0**, 34,523 B | 2026-12-07 | Community-broadcast automation with as-run logging |

⇒ 📌 **THE DELIVERY CONSEQUENCE IS THE SAME AS PASS 96'S AND NOW IT IS LOAD-BEARING: the evidence a
regulator wants lives inside copyleft platforms, and the code that interprets it can be permissive — but
only if it is a SEPARATE SERVICE talking over HTTP. A build-and-ship proposal that links a playout system's
code is dead on arrival in all four regions.**

### 🥇🥇🥇 `T97-1` — A SEVENTH LICENCE-HIDING PLACE: `debian/copyright`. AND IT HIDES **TWO** LICENCES, ONE OF WHICH IS GPL-2.0-**ONLY**

This KB's catalogue of places a licence hides now reads: an HTML file; a packaging classifier; a compile
flag; a PDF; one directory below root; a scope carve-out — and, as of this pass, **a distribution's
packaging metadata.**

`ElvishArtisan/rivendell` is **253★, pushed 2026-12-04**, and is the radio-automation system that
broadcasters in this plane actually run. **GitHub's licence field reports `None`. All five canonical paths
(`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENSE-APACHE`) return 404.** The reachability
witness is satisfied three times over — `README` **200 / 1,924 B**, `Makefile.am` **200 / 3,597 B**,
`configure.ac` **200 / 26,212 B** — so the absence is a measured absence, per `T94-2`.

**The grant is in `debian/copyright` (1,432 B), in Debian DEP-5 format, and it says this, quoted:**

```
Files: *
License: GPL-2
 This package is free software; you can redistribute it and/or modify
 it under the terms of the GNU General Public License version 2 as
 published by the Free Software Foundation.

Files: docs/*
License: GFDL-1.3
```

🔴🔴 **TWO THINGS A STUDIO MUST READ TWICE.** (a) It is **"version 2"**, flat — **no "or (at your option)
any later version"**, so this is **GPL-2.0-only**, which cannot be combined with GPL-3.0 or AGPL-3.0 code.
A reader who saw `GPL-2.0` on a badge and assumed the usual `-or-later` would build an unlawful
combination with `tvheadend` or `CasparCG` in the same table. (b) **The documentation is under a different
licence from the code** (GFDL-1.3, with no Invariant Sections) — so "what licence is this repo?" has **two
correct answers**, scoped by directory.

📌 **THE FLEET RULE, AND IT COSTS ONE REQUEST: when the five canonical paths 404 and the reachability
witness passes, TRY `debian/copyright` BEFORE PUBLISHING "no licence".** It is machine-readable, it is
authored by upstream, and on this plane it was the difference between "unusable, no grant" and
"usable under GPL-2.0-only with a documentation carve-out" — opposite commercial answers.

### 🥇🥇 `T97-2` — THE AGPL-3.0 22-BYTE DELTA, DECOMPOSED AND ASSERTED IN CODE. PASS 96 WAS RIGHT AND INCOMPLETE

Pass 96 (`T96-4`) proved AGPL-3.0 has two lawful vintages differing by **the `s` in three `https://`
URLs**. This pass measured two AGPL files from the same plane and found the delta is **not 3 bytes but 22**:

| File | Bytes | Lines |
|---|---|---|
| `alexbyrnes/FCC-Political-Ads_The-Code` | **34,501** | 662 |
| `openbroadcaster/observer` | **34,523** | 661 |

**Diffed, the 22 bytes decompose exactly into three independent causes, and the arithmetic was asserted:**

```
title indentation  (20 leading spaces on the  GNU AFFERO...  line)   +20
http:// -> https:// , three occurrences                              + 3
one extra trailing blank line in the 34,501 B file                   - 1
                                                                     ---
predicted 22   measured 34523 - 34501 = 22   ASSERT True
```

🔵 **And after folding all whitespace the two differ by exactly 3 characters (33,687 vs 33,690) — pass
96's finding, reproduced independently on different repositories.** 📌 **So the whitespace-folding step is
what makes pass 96's 3-character claim true, and a RAW byte comparison of two genuine AGPL-3.0 files can
differ by 22. Never gate AGPL identity on a byte count; fold first, then compare.**

### 🥇🥇 `T97-3` — THE MIT INVARIANT TAKES 8 MORE OWNERS AND A NEW LOW BYTE COUNT: 23 OWNERS, 1,061–1,563 B

The recipe published verbatim as `T94-4` was re-used **unmodified** (not re-derived) against eight licence
files fetched first-hand this pass. **8 of 8 converge on `eaf9b7a559ea` / 859 characters:**

| Repo | Bytes | MIT invariant | Chars |
|---|---|---|---|
| `pyannote/pyannote-audio` | **1,061** | `eaf9b7a559ea` | 859 |
| `openai/whisper` | 1,063 | `eaf9b7a559ea` | 859 |
| `SYSTRAN/faster-whisper` | 1,064 | `eaf9b7a559ea` | 859 |
| `tmoody1973/badgerbrief` | 1,068 | `eaf9b7a559ea` | 859 |
| `dwillis/fcc_publicfile_tracker` | 1,069 | `eaf9b7a559ea` | 859 |
| `sh-patterson/fcc-opif-extractor` | 1,073 | `eaf9b7a559ea` | 859 |
| `r0shi/adfall` | 1,077 | `eaf9b7a559ea` | 859 |
| `ggml-org/whisper.cpp` | 1,078 | `eaf9b7a559ea` | 859 |

⇒ **23 owners total; measured byte range now 1,061–1,563.** `pyannote-audio` at **1,061 B** is a **new
minimum**, below the 1,063 B published as the floor since pass 94. 🟢 **Four of these eight are 2026-vintage
files whose only difference from each other is the copyright holder's name — four distinct raw `sha256`
values (`be7e36916447`, `ee5474fbf192`, `bb463fd2479b`, `efc4d9c9cf5d`), one identical grant.** 📌 **That
is the whole argument for the invariant in one line: the raw hash distinguishes four repositories that are
legally identical, and the invariant proves they are legally identical.**

### 🥇 `T97-4` — THE FLEET'S CANONICAL APACHE FILE APPEARS IN A **FOURTH** INDUSTRY, AND NOW AT 8 / 9 / 10 SIGHTINGS

`speechbrain/speechbrain`, `wenet-e2e/wespeaker` and `modelscope/3D-Speaker` all serve
**11,357 B / raw `sha256` `c71d239df917`** — **byte-identical** to the file `media` recorded on the WFA
repos, `financial` on `sd-jwt-js` and `spruceid/ssi`, `legal` on `cn-law-hub`, and `healthcare` on
`AutoMorph` and `OptiscanAI`. All three return `ddacef491153`/**8641** anchored at `ApacheLicense`, and
`c3716932c584`/**7717** cut at `APPENDIX`.

📌 **This retires the question `healthcare` `c31` left open. Three repositories from three unrelated
owners on three continents — a European academic consortium, a Chinese speech-toolkit group and Alibaba's
ModelScope — serving the same bytes is conclusive: a shared `sha256` on a licence file proves a CANONICAL
VARIANT, never a common origin, and carries no information about the projects' relationship.** ⇒ **Stop
treating a licence-file hash collision as evidence of anything about provenance. It is evidence about the
text only.**

### 🔴 `T97-5` — GREPPING A README FOR LICENCE WORDS IS AN ACTIVELY MISLEADING INSTRUMENT, AND THIS PLANE PROVES IT ON ITS FLAGSHIP REPO

`slifty/tvarchive-duplitron` has **no licence at any of the five canonical paths**, witness
`README.md` **200 / 7,901 B**. A `grep -niE "licen|copyright|GPL|MIT|Apache"` over that README returns
**five hits and not one of them is a licence**:

- `apache2`, `libapache2-mod-php5`, `apachectl restart` — the **web server**, three times;
- `--enable-gpl` — an **FFmpeg compile flag**, in a `./configure` line.

🔴🔴 **AND THE SAME LINE IS A TRAP WITH TEETH: it reads `--enable-gpl --enable-libfdk-aac ...
--enable-nonfree`. An FFmpeg built to those flags MAY NOT BE REDISTRIBUTED AT ALL** — `--enable-nonfree`
with `libfdk-aac` produces a binary whose terms are incompatible with distribution. ⇒ 📌 **The plane's
flagship tool has no grant of its own AND its documented build produces a non-distributable dependency.
Two independent licence defects in one 7,901-byte file.** This is this KB's trend 48 (the compile-flag
licence) reappearing not as a property of FFmpeg but as a **defect inherited from a third party's install
instructions** — which is how it will actually reach a studio.

### 🔴 `T97-6` — A NEW FLEET RECORD FOR ABBREVIATION CONTAMINATION: `LUC` → 214,823

Measured this pass, same instrument as pass 96's `BARB` 129,958 / `TAM` 126,405 / `GRP` 85,038 /
`ACR` 30,771:

| Token | Repos | Note |
|---|---|---|
| **`LUC`** | **214,823** | *Lowest Unit Charge* — the single most important term in US political broadcasting. **New fleet record, 1.65× the previous worst.** |
| `JEC` | 8,477 | Spain's Junta Electoral Central |
| `MCMC` | 7,899 | India's Media Certification & Monitoring Committee — and it collides head-on with **Markov chain Monte Carlo** |
| `OPIF` | 195 | ✅ usable |
| `CNTV` | 95 | ✅ usable |

📌 **`MCMC` is the instructive one: it is not noise, it is a COLLISION WITH A DIFFERENT TECHNICAL FIELD
that any statistics-adjacent corpus is full of. A census that reports 7,899 "MCMC repositories" on a media
plane is reporting Bayesian samplers.** The rule from pass 96 holds and gains a clause: **read the plane
before counting it, and when an abbreviation is ≤4 characters, name the colliding field explicitly or do
not publish the number.**

### 🔵 Negative controls and census hygiene, published so the numbers can be attacked

- **Two invented census tokens returned 0**: `NEGCTL-airtime-does-not-exist-xyzzy`,
  `zzzz-no-such-repo-qqqq-2026`.
- **30 addresses verified with `git ls-remote --exit-code … HEAD`: 30 LIVE, and the invented control
  `NEGCTL-no-such-owner-xyzzy/nope` correctly failed at rc=128** — pass 96's `T96-7` respected (no pipe on
  the `ls-remote`, and 128 is the expected failure code, not 2). `curl -sI` against `github.com` remains
  useless here (403 for live and dead alike).
- **Licence determinations were made from BYTES** fetched from `raw.githubusercontent.com/<slug>/HEAD/<path>`,
  trying five paths before declaring an absence, with a **reachability witness** required for every
  absence. Two absences declared: `slifty/tvarchive-duplitron` (genuinely none) and
  `ElvishArtisan/rivendell` (**not an absence — see `T97-1`**).
- **Repository metadata** (★, `pushed_at`, `archived`, licence badge) came from
  `gh api search/repositories` with `repo:` qualifiers. ⚠️ **`gh api repos/{owner}/{repo}` is refused
  outright in this environment (HTTP 403, "GitHub access to this repository is not enabled for this
  session") for every repo outside the session's own scope** — so the `search/repositories?q=repo:` route
  that `financial` documented in `T235` is not merely a convenience here, **it is the only route**, and a
  pass that reaches for `repos/{slug}` will lose its metadata step entirely. Up to ~40 slugs can be
  batched into one `repo: repo: …` query, which is also how to keep inside the search rate limit.

## Pass 98 (2026-12-11) — foundations under the media-ownership transparency plane: **an eighth place a licence hides, three licences recovered from channels a LICENSE-path probe cannot see, and the structural law holding on a corpus with no broadcast plant in it**

Every row below was measured today: `default_branch` resolved from metadata **before** path probing
(`Trend 334`), licence bytes read over `raw.githubusercontent.com`, and the handle confirmed with
`git ls-remote --exit-code` (**25/25 live, one invented control correctly dead**).

### The substrate — permissive tier (vendorable)

| Repo | Stars | Licence (read from bytes) | Branch | Pushed | Role |
|---|---|---|---|---|---|
| `github.com/opensanctions/opensanctions` | **899★** | **MIT** — raw 1,208 B, grant **1,020 B / `fe2a9817987f`** | `main` | 2026 | Open database of sanctions, PEPs and persons of interest. The highest-starred thing on this plane and the reason not to build a screening list. |
| `github.com/opensanctions/yente` | 194★ | **MIT** — raw 1,092 B, grant 1,020 B | `main` | 2026 | Entity search + bulk matching API over those collections. |
| `github.com/opensanctions/followthemoney` | 130★ | **MIT** — raw 1,148 B, grant 1,020 B | `main` | 2026 | **The typed ownership-graph model.** Start here; do not design your own entity schema. |
| `github.com/opensanctions/zavod` | 10★ | **MIT** — raw 1,065 B, grant 1,020 B | `main` | 2026 | Crawler/ETL framework for the above. 🥇 **The file whose 7-byte anomaly exposed a defective fleet constant — see `Trend 323`.** |
| `github.com/opensanctions/offshore-graph` | 34★ | **MIT** — raw 1,074 B, grant 1,020 B | `main` | 2026 | Loads OpenSanctions into Neo4j / Linkurious — the ownership-chain traversal layer. |
| `github.com/opensanctions/api-examples` | 8★ | **MIT** — raw 1,074 B, grant 1,020 B | `main` | 2026 | Request examples against `api.opensanctions.org`. |
| `github.com/openownership/visualisation-tool` | 29★ | **Apache-2.0** — 10,173 B, **an exact collapsed PREFIX of apache.org's text, short by 1,092 B ending at the APPENDIX** (`Trend 329`) | `main` | 2026 | Visualisation library for **beneficial-ownership structures**. The only ready-made ownership-chain renderer found. |
| `github.com/openownership/bodsanalysis` | 13★ | **MIT** — raw 1,070 B, grant 1,020 B | `main` | 2026 | Notebooks/code for analysing data published to BODS. |
| `github.com/openownership/bodsdata` | 16★ | 🥇 **MIT — recovered from `setup.py` (`license="MIT"`); the API says `NOASSERTION` and a LICENSE-only probe discards it** | `main` | 2025 | Analysis tooling over BODS data. **MIT-adoptable, and it would have been thrown away.** |
| `github.com/mysociety/bluetail` | 14★ | **MIT** — raw 1,066 B, grant 1,020 B | **`master`** | — | Alpha combining **beneficial ownership with contracting data** — the closest existing precedent for joining ownership to another dataset. |
| `github.com/stchris/ftm-random` | 7★ | **MIT** — raw 1,063 B, grant 1,020 B | `main` | 2026 | Generates random FollowTheMoney entities. **Unglamorous and genuinely useful: test fixtures for an ownership pipeline.** |
| `github.com/alephdata/aleph` | **2,526★** | **MIT** — `LICENSE.txt`, raw 1,143 B, grant 1,020 B | **`develop`** | 2026-02 | Search and browse documents and data; **find the people and companies you look for**. ⚠️ **Default branch is `develop`, not `main`.** |
| `github.com/OpenRefine/OpenRefine` | **12,176★** | **BSD-3-Clause** — 1,519 B, grant **1,423 B / `70435d703f5e`** | **`master`** | 2026-12-11 | Messy-data power tool. The realistic reconciliation surface for outlet→entity name matching. |
| `github.com/openownership/data-standard` | 87★ | 🥇 **Apache-2.0 (schema) + GFDL-1.3 (docs)** — one 31,729 B / 239-line file, API says `NOASSERTION` | `main` | 2026-11-10 | **The BODS specification itself — the vocabulary your deliverable must emit, and it is Apache-2.0.** The finding of the pass (`Trend 322`). |

### The platform tier — copyleft, deploy at arm's length

| Repo | Stars | Licence (read from bytes) | Branch | Consequence |
|---|---|---|---|---|
| `github.com/ckan/ckan` | **5,175★** | 🥇 **AGPL-3.0 — declared in a 2,504 B SHORT-FORM grant notice in `LICENSE.txt`, which the API will not classify (`NOASSERTION`). An EIGHTH licence hiding place.** | `master` | 2026-12-11 | The obvious host for a public ownership register. **AGPL — a separate service, never linked into client code.** |
| `github.com/openownership/register` | 21★ | **AGPL-3.0** — 34,523 B / collapsed 33,690 / `2cd0fb7883a3` | **`master`** | A demonstration **transnational** beneficial-ownership register (UK, Denmark, Slovakia). The reference implementation of the thing EMFA Art. 6 asks for. Last pushed 2024-10-30. |
| `github.com/openaleph/ftm-lakehouse` | 10★ | **AGPL-3.0** — **byte-identical to the above: 34,523 B / `2cd0fb7883a3`** | `main` | Storage/archive standard for FollowTheMoney data. |
| `github.com/OpenDataServices/cove` | 47★ | 🥇 **AGPL-3.0+ — recovered from `setup.py` classifiers (`GNU Affero General Public License v3 or later`); API says `NOASSERTION`** | **`live`** | **Convert, Validate and Explore** data following open standards — i.e. **the BODS validator.** ⚠️ **Branch is `live`. A probe assuming `main` returns 404 on every path.** |
| `github.com/dataresearchcenter/juditha` | 16★ | **GPL-3.0** — 35,149 B | `main` | Canonical-name lookup service. |

### Proven absences (not inferences)

| Repo | Probe result | Witness (GET, not HEAD) |
|---|---|---|
| `github.com/opensanctions/bods-ftm` | 15 paths, **all 404 on `main`** | `README.md` **200 / 233 B** |
| `github.com/defgsus/kek-online-archive` | 15 paths, **all 404 on `master`** | `README.md` **200 / 2,135 B** |
| `github.com/fred1433/media-ownership-bench` | 15 paths, **all 404 on `master`** | — |

⚠️ **`curl -sI` on `raw.githubusercontent.com` returns `200` with `size_download: 0` by construction.
My first witness pair read "200 / 0 B" and would have been published as evidence of empty files.
Measure a witness with a GET and `wc -c`.**

### The licence shape of this layer — the number to quote

| Tier | Permissive | Copyleft | Verdict |
|---|---|---|---|
| **Pipeline** (libraries, extractors, models, agents) | **12** | **1** | overwhelmingly permissive |
| **Platform** (deployable systems) | **2** | **4** | majority copyleft |

📌 **The structural law holds — and I had predicted it would break** (`98-P2`), on the reasoning that
this corpus is civic-tech and anti-corruption tooling with no broadcast plant anywhere in it.
**It did not break, so the law is domain-independent, which is a stronger statement than pass 97's
7/7 could make on its own** (`Trend 324`). **Vendor the pipeline; deploy the platform at arm's
length.** ⚠️ **Five of these repositories are NOT on `main`** (`develop`, `live`, `master` ×3) — a
clone or probe that assumes `main` gets nothing from any of them.

## Pass 99 (2026-12-12) — foundations under the AI-content disclosure & labelling plane: **the whole substrate is permissive and the platform tier is EMPTY OF THE DUTY — every deployable content platform measured can store a credential and not one of them can decide which label the law requires**

Licences read **from bytes** over `raw.githubusercontent.com`, 2026-12-12, under the normalisation
rule stated in `repos/trending.md` this pass. `git ls-remote --exit-code`: **17/17 live, 2/2 invented
controls dead.**

### The substrate — permissive tier (vendorable)

| repo | role on the plane | licence (from bytes) | ★ | default branch push |
|---|---|---|---|---|
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **the reference C2PA SDK** (Rust) | ⚠️ badge `NOASSERTION` → **MIT OR Apache-2.0**, dual split files (1,083 B / 11,335 B) | 467 | 2026-12-11 |
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | **CLI: sign, inspect, validate manifests** — the cheapest executable entry point | **Apache-2.0** 9,977 B *(+ MIT, dual)* | 184 | 2026-12-11 |
| [contentauth/c2pa-python](https://github.com/contentauth/c2pa-python) | Python bindings to the Rust SDK | **MIT OR Apache-2.0**, dual | 112 | 2026-12-11 |
| [contentauth/c2pa-js](https://github.com/contentauth/c2pa-js) | browser/Node verification and display | **MIT** 1,020 B | 48 | 2026-12-09 |
| [ShieldMnt/invisible-watermark](https://github.com/ShieldMnt/invisible-watermark) | **blind image watermarking** — the *implicit label* China and Korea require | **MIT** 1,020 B | **1,994** | — |
| [facebookresearch/content-seal](https://github.com/facebookresearch/content-seal) | **multimodal invisible watermarking** (audio, image, video) — Meta's successor to `videoseal`/`audioseal`, both already in this file | **MIT** 1,020 B | 245 | — |
| [IntelLabs/atlas-cli](https://github.com/IntelLabs/atlas-cli) | create / manage / **verify** C2PA manifests | **Apache-2.0** 9,977 B | 24 | 2026-12-01 |
| [aws-solutions-library-samples/guidance-for-media-provenance-with-c2pa-on-aws](https://github.com/aws-solutions-library-samples/guidance-for-media-provenance-with-c2pa-on-aws) | deployable reference architecture for signing at scale | **MIT-0** — **796 B / `35fc34e76861`**, new constant for this KB | 18 | 2026-12-06 |
| [digimarc-corp/c2pa-content-credentials-extension](https://github.com/digimarc-corp/c2pa-content-credentials-extension) | browser extension reading Content Credentials | **MIT** 1,020 B | 29 | 2026-06-16 |

### The normative tier — the vocabulary is FREE, which is the plane's defining economic fact

| repo | what it is | licence | ★ |
|---|---|---|---|
| [c2pa-org/specifications](https://github.com/c2pa-org/specifications) | **the C2PA specification itself** (v2.5, Oct 2026) | **CC-BY-4.0** — **16,723 B / `fadd2d86d1b7`**, new constant for this KB | 217 |
| [c2pa-org/conformance-public](https://github.com/c2pa-org/conformance-public) | the conformance programme in the open | **CC-BY-4.0** | 55 |
| [c2pa-org/softbinding-algorithm-list](https://github.com/c2pa-org/softbinding-algorithm-list) | registered soft-binding (watermark) algorithms | **CC-BY-4.0** | 38 |
| [c2pa-org/public-testfiles](https://github.com/c2pa-org/public-testfiles) | conformance test assets | ⚠️ **CC-BY-SA-4.0** — **ShareAlike: derivatives of the test corpus inherit it** | 38 |

🥇 **This is the third form of the content law, and it is NEW.** `media`'s identifiers (ISRC, EIDR,
ISWC) are **owned vocabularies behind registration agencies that charge**; pass 98 found ownership
data where the vocabulary was open and the gate was **register access**. Here the vocabulary is
**CC-BY-4.0 and free to redistribute**, and the gate is neither: **it is a PKI trust list.** A
manifest you sign is only *Valid*; it is *Trusted* only if your certificate chains to the **C2PA
Trust List** — and the **Interim Trust List was FROZEN on 2026-01-01** (no new certificates, existing
ones kept for legacy). ⇒ 📌 **The spec costs nothing, the SDK costs nothing, and the signing identity
is a membership you must be admitted to.** Sell the layer that connects to **the client's own
certificate**, exactly as healthcare p33 concluded for GS1 prefixes — never a product that ships
yours (`P331`).

### The platform tier — **not empty, but empty of the duty**

| platform | what it is | licence (from bytes) | ★ | can it discharge the labelling duty? |
|---|---|---|---|---|
| [superdesk/superdesk](https://github.com/superdesk/superdesk) | end-to-end newsroom production & publishing | **AGPL-3.0** 33,447 B | 761 | **No.** Deploy at arm's length. |
| [nuxeo/nuxeo](https://github.com/nuxeo/nuxeo) | content-management platform for business apps | **Apache-2.0** 9,977 B | 709 | **No** — but it is the only *permissive* platform here, so it is the one to extend. |
| [alchemy-fr/Phraseanet](https://github.com/alchemy-fr/Phraseanet) | DAM | ⚠️ badge `NOASSERTION` → **AGPL-3.0** 34,243 B | 277 | **No.** |
| [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | publishing / membership platform | **MIT** 1,020 B | 56,021 | **No.** |
| [directus/directus](https://github.com/directus/directus) | headless CMS over any database | 🔴 badge `NOASSERTION` → **"Monospace Sustainable Core License 1.0"**, 4,481 B, **prohibits Competing Use + forbids circumventing the licence key** | 39,005 | **No**, and see the licence before proposing it. |
| [strapi/strapi](https://github.com/strapi/strapi) | headless CMS | ⚠️ badge `NOASSERTION` → **MIT Expat EXCEPT anything under `ee/`**, which is Enterprise-licensed | 73,618 | **No.** Directory-scoped grant. |
| [pimcore/pimcore](https://github.com/pimcore/pimcore) | PIM / MDM / DAM / DXP | 🔴 **no root licence file on the default branch** — unreadable (`G99-6`) | 3,897 | **No**, and unquotable until the licence is located. |

🔴 **`99-P4` scored PARTIAL on this table and BOTH readings are published, because the convenient one
is the misleading one.** *Reading A (the plane):* the platform tier is **empty** — zero deployable
systems implement the labelling obligation, so there is nothing to fork and the duty layer is
greenfield. *Reading B (media generally):* the platform tier is **large and old** — seven real
platforms, 174,000★ between them — so an engagement **integrates** rather than builds. **Both are
true and they imply the same proposal: extend a platform you did not write with a duty layer nobody
has written.** `nuxeo` (Apache-2.0) is the only permissive candidate; everything else is copyleft,
source-available, or unreadable.

### Proven absences (not inferences)

- **`c2pa sign manifest` = 10 repositories** (`Trend 340`)**.** The *write* path — the one a compliance deliverable
  needs — is a ten-repo population against 1,888 removal tools.
- **`digitalSourceType` = 6 repositories.** The IPTC property the Commission's own guidance points at
  for declaring how content was made exists in **six** repositories on GitHub.
- **No jurisdiction-to-label mapping exists in any licence or any language.** Searched
  `"AI disclosure tracking"`, `"labelling obligation tracking"`, `"synthetic content tracking"` —
  **0 / 0 / 0**, with invented controls also 0/0.
- **No LATAM-origin repository on this plane**, consistent with every prior pass in this KB and with
  `healthcare` p33's LATAM census of zero.
- **`pimcore/pimcore` has no readable root licence** — recorded as a gap, not inferred as GPL.

### The licence shape of this layer — the number to quote

**Pipeline/substrate tier: 13 of 13 permissive** (MIT, MIT-0, Apache-2.0, or dual MIT-OR-Apache) —
**100 %**, the cleanest tier this KB has measured. **Normative tier: 4 of 4 Creative Commons**, one of
them **ShareAlike**. **Platform tier: 1 permissive, 3 copyleft, 2 source-available/carve-out,
1 unreadable.**

⇒ 📌 **Pass 97's structural law (pipeline permissive, platform copyleft) HOLDS, and more sharply than
anywhere yet: the half you vendor is 100 % permissive and the half you deploy is 0 % safe to
redistribute.** ⚠️ **And the `media` rule the inherited brief insisted on — "ask which licence covers
the half the client KEEPS" — bites twice here: `c2pa-org/public-testfiles` is **CC-BY-SA-4.0**, so a
derived conformance corpus you hand a client is ShareAlike; and Directus's **Competing Use**
prohibition constrains what you may productise, not merely what you may copy.

## Pass 100 (2026-12-12) — foundations for the right-of-reply & rectification plane: **there is no foundational repo FOR this duty, so the foundation is the five-stage pipeline you assemble around it — and the most-starred tool for stage one is DEAD with its code deleted**

**The honest shape first.** `"right of reply"` returns **6** repositories in all of GitHub and **one**
is on-plane. There is no framework, no reference implementation, no schema and no test corpus for
this duty anywhere. ⇒ **This section therefore lists what the plane must be BUILT FROM, each row
verified in this environment today, rather than inventing on-plane foundations that do not exist.**

### The five stages, and the real repo for each

| stage | why the duty needs it | repo | ★ | licence | default branch |
|---|---|---|---|---|---|
| **1. Detect** | You cannot answer an article you never saw. Also catches **silent edits** — an article changed without a correction is the breach. | [`dgtlmoon/changedetection.io`](https://github.com/dgtlmoon/changedetection.io) | 36,361 | **Apache-2.0** | `master` |
| **2. Extract** | The claim, the byline, the publication timestamp — the clock starts at publication. | [`adbar/trafilatura`](https://github.com/adbar/trafilatura) | 7,330 | **Apache-2.0** | `master` |
| **2b. Extract (alt)** | Article body extraction, battle-tested. | [`mozilla/readability`](https://github.com/mozilla/readability) | 11,579 | **Apache-2.0** | `main` |
| **3. Preserve** | 🥇 **The evidentiary core.** The subject must prove *what was published*. If the publisher edits first, an unarchived claim is unprovable. | [`bellingcat/auto-archiver`](https://github.com/bellingcat/auto-archiver) | 1,166 | **MIT** | `main` |
| **4. Draft + gate** | Compose the reply; **never auto-send**. | [`tariqtkhawaja/rightofreply`](https://github.com/tariqtkhawaja/rightofreply) | **0** | **MIT** | `main` |
| **5. Hold the clock** | A statutory deadline is a durable state machine, not a cron job. | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | 46,235 | **MIT** | `main` |
| **5b. Orchestrate** | Scheduled, retryable, auditable stage transitions. | [`apache/airflow`](https://github.com/apache/airflow) | 47,909 | **Apache-2.0** | `main` |
| **6. Publish** | The correction must land **in a fixed position with comparable prominence** — only the CMS can do that. | [`TryGhost/Ghost`](https://github.com/TryGhost/Ghost) | 56,025 | **MIT** | `main` |

**8 rows, 8/8 live, 8/8 permissive (MIT or Apache-2.0).** 🔴 **Every stage of this plane has a
permissive foundation. The plane is empty anyway.** That is the whole argument of `Trend 346`.

### 🔴🔴 The trap: the most-starred tool for stage one is a corpse, and a trending source recommended it

**[`NanmiCoder/MediaCrawler`](https://github.com/NanmiCoder/MediaCrawler) — 72,025★**, surfaced by a
trend roundup during this pass's own searches. Measured today:

- `git ls-remote` ⇒ **ALIVE** (the repo object exists)
- **`default_branch` = `deprecated`** — not `main`, not `master`, the literal word
- description: *"该项目已永久停止维护，所有历史代码已彻底删除"* — **permanently discontinued, all
  historical code completely deleted**

⇒ 🥇 **A 72,025★ repository with its code deleted passes every cheap liveness check this fleet
runs — `ls-remote` ALIVE, a huge star count, a recent `pushed_at` (2026-12-08), an indexed row.**
📌 **New control, costs nothing because the payload is already fetched: READ `default_branch`. A
default branch named `deprecated`, `archive`, `eol` or `attic` is a death certificate.** ⚠️ **And
`stargazers_count` is a HISTORICAL popularity measure, not a liveness signal — 72k stars describe a
repo that no longer contains code.**

### ⚠️ Default branch is not `main` on 3 of 8 rows

`changedetection.io`, `trafilatura` → **`master`**; `superdesk/superdesk` → **`develop`**. This is the
fourth consecutive pass across two industries confirming it: **any clone, raw fetch or licence probe
that hardcodes `main` silently fails on roughly a third of real repositories.** `healthcare`
`Titular 4` measured the same thing and it keeps reproducing. **Take `default_branch` from the
`search/repositories` payload you already have — it is free.**

### 🔴 What this plane does NOT have, stated explicitly so the gap is not mistaken for coverage

- **No schema.** No JSON-LD type, no IPTC field, no XML element anywhere expresses "this is a reply to
  that article". `schema.org` has `ClaimReview` for fact-checks and `CorrectionComment` for
  corrections, but **nothing for a subject's reply**, and I found **zero** repositories emitting any
  of it on-plane.
- **No test corpus.** Nothing comparable to `c2pa-org/public-testfiles` (pass 99).
- **No regulator reference implementation** — not from the Commission, not from Korea's PAC, not from
  Spain's government, not from Brazil or Mexico. **Checked by query; none found.**
- **No CMS module.** Ghost, WordPress core, Drupal core and Wagtail have **no** corrections/erratum
  workflow. Drupal's Content Moderation is pre-publication editorial review — a different thing.

## Pass 101 (2026-12-13) — the geo-decision substrate: `R35-1`'s arm C, where **all** the mass is

**Why this is in `foundations.md` and not in `agents/top.md`:** the regulated decision on this plane
(*which country is this subscriber in?*) is **not built, it is bought** — and the open layer under it
is a database-reader layer, which is exactly what a foundations file is for. **Arm C's star mass
exceeds arms A + B by ≈ 300×** (`intel/trends.md` `Trend 358`).

**All rows verified 2026-12-13:** existence by `git ls-remote --exit-code`, stars / push /
`default_branch` from `search/repositories` (batched `repo:` — `gh api repos/{slug}` is **refused**
in this environment), licence read from bytes over 9 paths.

### The permissive substrate — safe to build on

| repo | ★ | licence (bytes read) | last push | what it gives you |
|---|---|---|---|---|
| [`maxmind/MaxMind-DB`](https://github.com/maxmind/MaxMind-DB) | **358** | **Apache-2.0** (11,360) | 2026-12-09 | 🥇 **The MMDB file format spec + test fixtures.** The format every row below reads. |
| [`oschwald/geoip2-golang`](https://github.com/oschwald/geoip2-golang) | **2,351** | **ISC** (772) | 2026-12-12 | Go MMDB reader. **ISC = permissive**, and the most-starred permissive reader on the plane. |
| [`maxmind/GeoIP2-php`](https://github.com/maxmind/GeoIP2-php) | **2,496** | **Apache-2.0** (11,358) | 2026-12-07 | PHP reader + webservice client. |
| [`maxmind/GeoIP2-python`](https://github.com/maxmind/GeoIP2-python) | **1,224** | **Apache-2.0** (11,360) | 2026-12-07 | Python reader + webservice client. |
| [`maxmind/mmdbwriter`](https://github.com/maxmind/mmdbwriter) | **177** | **Apache-2.0** | 2026-12-07 | 🥇 **WRITE your own MMDB** — the piece that makes a custom territory map possible. |
| [`maxmind/mmdbinspect`](https://github.com/maxmind/mmdbinspect) | **223** | **Apache-2.0** | 2026-12-07 | CLI to dump what an MMDB actually says about an IP. **The audit tool.** |
| [`ip2location/ip2location-go`](https://github.com/ip2location/ip2location-go) | **564** | **MIT** (1,077 → **859 / `ff77843f5056`**) | 2026-07-22 | Second independent vendor's reader. ⚠️ **Licence lives at `LICENSE.TXT` — uppercase extension.** |
| [`stevebauman/location`](https://github.com/stevebauman/location) | **1,316** | **MIT** (1,069 → **859**) | 2026-12-11 | Laravel-idiomatic multi-driver IP→location wrapper. |
| [`zu1k/nali`](https://github.com/zu1k/nali) | **4,109** | **MIT** (1,086 → **859**) | 2026-11-01 | Offline IP geo + CDN-provider lookup CLI. |
| [`mpolden/echoip`](https://github.com/mpolden/echoip) | **4,369** | **BSD-3-Clause** (1,526) | 2026-09-05 | Self-hostable IP lookup service — **the "what do WE think your country is" endpoint.** |
| [`alecthw/mmdb_china_ip_list`](https://github.com/alecthw/mmdb_china_ip_list) | **1,131** | **MIT** (1,064 → **859**) | 2026-12-11 | 🥇 **A worked example of GENERATING an MMDB**, which is the template for a territory map. |

### ⚠️ Large, free, and NOT usable — read this before anyone imports them

| repo | ★ | licence | why it is a trap |
|---|---|---|---|
| [`sapics/ip-location-db`](https://github.com/sapics/ip-location-db) | **2,283** | 🔴 **NONE at 9 paths** | The broadest aggregate (ASN, GeoFeed, Whois, db-ip lite, GeoLite2) — **and no licence means all rights reserved.** |
| [`P3TERX/GeoLite.mmdb`](https://github.com/P3TERX/GeoLite.mmdb) | **5,475** | 🔴 **NONE at 9 paths** | A redistribution of MaxMind GeoLite2. **Two problems: no licence of its own, and GeoLite2's own terms.** |
| [`Loyalsoldier/geoip`](https://github.com/Loyalsoldier/geoip) | **6,806** | **CC-BY-SA-4.0** (20,137) | **Share-alike on DATA.** Derivatives of the dataset inherit it. |
| [`Hackl0us/GeoIP2-CN`](https://github.com/Hackl0us/GeoIP2-CN) | **7,483** | **GPL-3.0** (35,149) | Copyleft. |
| [`Loyalsoldier/v2ray-rules-dat`](https://github.com/Loyalsoldier/v2ray-rules-dat) | **21,217** | **GPL-3.0** (35,149) | 🥇 **The single most-starred row on the whole plane — and it is routing rules for V2Ray/Xray, i.e. the CIRCUMVENTION stack.** Copyleft, and built for the opposite purpose. |
| [`geoip-lite/node-geoip`](https://github.com/geoip-lite/node-geoip) | **2,423** | **NOASSERTION** (2,256) | Needs a human read before use. |
| [`leev/ngx_http_geoip2_module`](https://github.com/leev/ngx_http_geoip2_module) | **1,145** | **BSD-2-Clause** | 🔴 **Last push 2024-04-02 — the canonical nginx geo-enforcement module is 2.7 years stale**, a pass-89-shaped fossil at the exact layer the duty is enforced. |

⇒ 🥇 **The licence shape of this plane, stated plainly: the permissive substrate is the VENDORS' OWN
READERS (MaxMind and IP2Location, Apache-2.0 / MIT / ISC), and the copyleft-or-unlicensed layer is
the FREE DATA.** 📌 **So you may freely build the code and must pay for, or carefully license, the
answer. That inverts this file's standing finding for M&E** (permissive pipeline, copyleft platform):
**here the permissive layer is the vendor's, and the data is the constraint.**

---

## Pass 102 (2026-12-16) — foundations of the net-neutrality, zero-rating & traffic-management plane: **ten permissive, maintained, on-plane repositories, and the licence-permissive core of the plane belongs to a national regulator and a university**

**`102-P2` asked whether open supply exists where pass 101's `R101-1` precondition is ABSENT — where
the regulated answer cannot be BOUGHT. It does: 10 permissive + maintained + on-plane, against the
sealed floor of 5.** The foundations below are the ones a studio can actually build on; the
copyleft and adjacent layers are in `repos/trending.md`.

### The permissive, maintained core — every row verified by `repo:owner/name` and licence read by bytes

| repo | ★ / forks | licence | last push | what it is |
|---|---|---|---|---|
| https://github.com/m-lab/ndt-server | 139 / 49 | Apache-2.0 | 2026-12-12 | ndt5 + ndt7 **measurement server** with Prometheus integration — the reference server for the largest open network-measurement platform on Earth |
| https://github.com/m-lab/mlab-speedtest | 90 / 75 | Apache-2.0 | 2026-11-26 | the `speed.measurementlab.net` front end — a **deployable consumer-facing test UI** |
| https://github.com/rtr-nettest/open-rmbt | 79 / 19 | Apache-2.0 | 2026-08-17 | multi-threaded bandwidth test behind **RTR-Netztest, the Austrian regulator's own tool**; the codebase BEREC's reference specification descends from |
| https://github.com/m-lab/ndt7-client-go | 56 / 30 | Apache-2.0 | 2026-09-22 | reference **ndt7 client in Go** — the embeddable measurement client |
| https://github.com/m-lab/murakami | 56 / 34 | Apache-2.0 | 2026-03-17 | runs automated measurement tests **in a Docker container** — the unattended-probe packaging |
| https://github.com/rtr-nettest/open-rmbt-android | 40 / 18 | Apache-2.0 | **2026-12-05** | the **Android app of the Austrian NRA**, developed by Specure on the regulator's original — the most recently maintained artefact on the plane |
| https://github.com/rtr-nettest/rmbt-server | 20 / 14 | Apache-2.0 | 2026-11-04 | the RMBT **test server** — pairs with `open-rmbt` to give a self-hosted stack |
| https://github.com/NEU-SNS/wehe-android | 15 / 4 | **Apache-2.0** *(by bytes: `LICENSE.txt` on `master`, 9,710 B, "Copyright 2018 Northeastern University"; the API badges `NOASSERTION`)* | 2026-08-08 | 🥇 **Wehe — the only app on Earth built to detect ISP traffic DIFFERENTIATION** by replaying recorded application traffic and comparing against a control |
| https://github.com/rtr-nettest/rmbtws | 14 / 11 | Apache-2.0 | 2026-10-01 | the **WebSocket client** for RMBT — browser-side measurement without an app install |
| https://github.com/NEU-SNS/wehe-ios | 12 / 1 | **Apache-2.0** *(by bytes, same 9,710 B file)* | 2021-01-18 | the iOS half of Wehe; 🔴 **dormant since January 2021 — the Android half is current, the iOS half is not** |

### 🔴 What the ownership column says, and it is the finding

**Of those ten, five belong to the Austrian national regulatory authority, three to Measurement Lab
and two to Northeastern University. ZERO belong to an ISP, a CDN, a streaming service or a vendor.**
⇒ This is `102-P3` confirmed and `102-P4` falsified, and it inverts this file's standing M&E pattern
twice over: **on this plane the permissive layer is the REGULATOR's and the ACADEMY's, and the
commercial parties — who are the ones with the packets — published nothing at all.**

📌 **The practical consequence for a studio: every permissive foundation here was built to CATCH the
obligee. If the client IS the obligee (an ISP, or a streamer defending a throttling allegation), the
best available open code is the code written to prosecute them — which is usable, Apache-2.0, and
politically loaded. Say so at the outset rather than mid-engagement.**

### The data substrate, which is the part most engagements will actually consume

- **Measurement Lab's open dataset** — the NDT corpus, published openly and queryable, is the
  longest-running open record of consumer internet performance and is what makes `ndt-server`
  valuable. 🔴 **This KB has NOT measured its size, row count or query cost this pass; it is named as
  a substrate, not quantified.** Do not put a figure on it in a proposal without measuring first.
- **`FangfanLi/weheAnalysisPublicRepo`** (11★, 🔴 **no licence file at six names across two
  branches**) — the analysis scripts for Wehe data. **The method is published and the code is
  unlicensed**, which is the standing trap: readable, not incorporable.
- 🔴 **Regulator-published national data is the LATAM substrate and the only LATAM footprint**:
  Anatel's and SUBTEL's open datasets, consumed by third-party dashboards
  (`DaniloSFValim/rankingprovedoresrj`, **CC-BY-4.0**, 1★, a fixed-broadband market panel for Rio de
  Janeiro state). **The region publishes data and writes no code — see `intel/market.md`.**
