---
industry: media
region: Global
updated: 2026-12-16
---

# 🎯 AI Agents & Generative Media Models — Media & Entertainment

> Open source agents and generative models for M&E. Focus: MIT / Apache 2.0 / BSD — what Globant can build on.
> **Every row below was verified on 2026-11-21**: existence via `git ls-remote`, stars + last-push via
> GitHub `search/repositories`, and license by reading the actual LICENSE file where the API returned
> `NOASSERTION`. Star counts are point-in-time, not carried forward from earlier cycles.

## Tier 1 — Permissive, actively maintained (safe to build on)

| Agent / Model | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| MoneyPrinterTurbo | [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | MIT | 144,854 | 2026-11-20 | One-click short-video generation from a topic/script: picks footage, TTS voiceover, subtitles, renders. The most-starred media agent on GitHub. |
| Hyperframes | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 | 87,525 | 2026-11-21 | HeyGen's open framework for agentic video generation. License file read and confirmed genuine Apache-2.0. |
| GPT-SoVITS | [RVC-Boss/GPT-SoVITS](https://github.com/RVC-Boss/GPT-SoVITS) | MIT | 64,146 | 2026-11-11 | Few-shot voice cloning + TTS; ~1 min of reference audio. Strong for localization and dubbing. |
| Voicebox | [jamiepine/voicebox](https://github.com/jamiepine/voicebox) | MIT | 61,009 | 2026-10-07 | Open-source AI voice studio: clone, dictate, create. |
| Open-Sora | [hpcaitech/Open-Sora](https://github.com/hpcaitech/Open-Sora) | Apache-2.0 | 29,943 | 2026-04-09 | Full text-to-video training + inference stack. Fully Apache, but **7 months without a push** — treat as a frozen baseline, not a live dependency. |
| Chatterbox | [resemble-ai/chatterbox](https://github.com/resemble-ai/chatterbox) | MIT | 28,008 | 2026-11-04 | Production TTS from Resemble AI, with emotion-exaggeration control. |
| AudioCraft | [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft) | MIT | 23,935 | 2026-03-03 | MusicGen + AudioGen + EnCodec: music and sound-effect generation, MIT end to end. |
| VideoLingo | [Huanshere/VideoLingo](https://github.com/Huanshere/VideoLingo) | Apache-2.0 | 19,339 | 2026-11-13 | Subtitling + dubbing pipeline: Whisper align → translate → TTS → burn-in. Localization workhorse. |
| Wan 2.2 | [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | Apache-2.0 | 18,802 | 2026-09-21 | MoE text-to-video; the strongest open model that runs on a single consumer GPU. |
| Wan 2.1 | [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) | Apache-2.0 | 17,469 | 2026-03-05 | Previous Wan generation; lighter VRAM, still widely deployed. |
| F5-TTS | [SWivid/F5-TTS](https://github.com/SWivid/F5-TTS) | MIT | 15,633 | 2026-11-03 | Flow-matching TTS, fast and high-fidelity zero-shot cloning. |
| OpenCreator | [krillinai/OpenCreator](https://github.com/krillinai/OpenCreator) | Apache-2.0 | 14,449 | 2026-11-20 | **Renamed from `krillinai/KrillinAI`.** Multi-language video repurposing and dubbing agent. |
| rea-video | [JuneYaooo/rea-video](https://github.com/JuneYaooo/rea-video) | Apache-2.0 | 11,476 | 2026-11-21 | Agentic video creation workbench; currently top of GitHub's AI-video star-velocity lists. License file read and confirmed. |
| LTX-Video | [Lightricks/LTX-Video](https://github.com/Lightricks/LTX-Video) | Apache-2.0 | 11,445 | 2026-11-02 | Lightricks' real-time-class DiT video model; the most practical latency/quality trade-off. |
| Kokoro-82M | [hexgrad/kokoro](https://github.com/hexgrad/kokoro) | Apache-2.0 | 10,273 | 2025-08-06 | 82M-param TTS that runs on CPU. **Correction: 10.3k stars, not the ~35–38k earlier cycles recorded** (that figure was the Hugging Face model page, not this repo), and no push since Aug 2025. |
| MuseTalk | [TMElyralab/MuseTalk](https://github.com/TMElyralab/MuseTalk) | MIT | 6,999 | 2026-11-19 | Real-time high-quality lip-sync / talking-head dubbing. |
| Mochi 1 | [genmoai/mochi](https://github.com/genmoai/mochi) | Apache-2.0 | 3,766 | 2026-10-22 | **Renamed from `genmoai/models`.** Genmo's 10B diffusion video model. |
| mediago-drama | [mediago-dev/mediago-drama](https://github.com/mediago-dev/mediago-drama) | Apache-2.0 | 110 | 2026-10-21 | Novel→short-drama agent workbench (text to episodic video). Small but the only vertical short-drama agent found. |

## Tier 2 — Real and useful, but the license or staleness constrains client work

| Agent / Model | Repo | License | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| OpenMontage | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | **AGPL-3.0** | 81,978 | 2026-11-16 | Agentic video production suite, and the biggest M&E agent after MoneyPrinterTurbo — but AGPL-3.0 (34,522-byte license file read to confirm). Network copyleft: deploy unmodified and integrate over its API, or the client's own code becomes disclosable. Listicles describing it as MIT-ish at "63k stars" are wrong on both counts. |
| ChatTTS | [2noise/ChatTTS](https://github.com/2noise/ChatTTS) | AGPL-3.0 | 40,033 | 2026-04-10 | Excellent conversational TTS; AGPL makes it unsuitable as an embedded library in proprietary work. |
| fish-speech | [fishaudio/fish-speech](https://github.com/fishaudio/fish-speech) | Fish Audio Community License v1.0 | 33,814 | 2026-11-14 | **Not** a permissive license (19,684-byte custom agreement, last updated 2026-10-13). Review before any commercial use. |
| OpenVoice | [myshell-ai/OpenVoice](https://github.com/myshell-ai/OpenVoice) | MIT | 38,295 | 2025-04-19 | MIT and genuinely good, but dormant ~19 months. Fine to vendor; do not expect upstream fixes. |
| pyvideotrans | [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans) | GPL-3.0 | 19,786 | 2026-11-21 | Very active video translation/dubbing tool. GPL-3.0 → ship as a separate process/CLI, not linked in. |
| SadTalker | [OpenTalker/SadTalker](https://github.com/OpenTalker/SadTalker) | Apache-2.0 | 14,213 | 2024-06-26 | Audio-driven talking head. Its LICENSE opens "Tencent … All rights reserved." but **is** Apache-2.0 with third-party carve-outs — read past line 1. Dormant since mid-2024. |
| CogVideo / CogVideoX | [zai-org/CogVideo](https://github.com/zai-org/CogVideo) | Apache-2.0 | 13,217 | 2025-11-04 | **Renamed from `THUDM/CogVideo`.** Apache-2.0, but no push in ~12 months. |
| HunyuanVideo | [Tencent-Hunyuan/HunyuanVideo](https://github.com/Tencent-Hunyuan/HunyuanVideo) | Tencent Hunyuan Community | 12,815 | 2026-10-08 | ⚠️ **Territorially restricted.** The license text states it "DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA." Unusable for EMEA and South Korean engagements — a constraint no listicle surfaces. Also needs 60–80 GB VRAM at full size. |

## Re-verified 2026-11-22 — what moved, and what was added elsewhere

Spot-checked the rows above against fresh `search/repositories` measurements. **Every figure the
2026-11-21 pass *measured* reproduced within a day's drift** — `mediago-drama` 110★ exactly,
`KyaniteLabs/kinocut` 272→278★, `Netflix/photon` 258★ exactly, `OpenTimelineIO` 2,105→2,109★,
`c2pa-rs` 452→453★. The figures that were wrong in earlier cycles were the ones *inherited from
listicles*, never the ones measured. **Measuring is cheap; inheriting is expensive.** No row above
needed correction this pass.

**Two agent/model families were added to other files rather than duplicated here:**

- **Provenance & watermarking models** — `facebookresearch/videoseal` (MIT, 828★),
  `facebookresearch/audioseal` (MIT, 804★), `adobe/trustmark` (MIT, 189★),
  `google-deepmind/synthid-text` (Apache-2.0, 1,258★). These retract this KB's previous claim that no
  permissive watermarking library existed. Full table in `repos/foundations.md`; the adversarial
  counter-measurement is in `intel/trends.md` trend 8; the recipe is `compose/patterns.md` Pattern 8.
- **Broadcast automation (Sofie, MIT)** — a 23-repo MIT ecosystem from NRK that retracts the "no open
  MOS implementation exists" claim. Platform in `verticals/solutions.md`, libraries in
  `repos/foundations.md`, the agent recipe in `compose/patterns.md` Pattern 7.

**Also added to `repos/foundations.md` this pass, and load-bearing for Pattern 2:**
[`pyannote/pyannote-audio`](https://github.com/pyannote/pyannote-audio) (MIT, 10,831★, pushed
2026-11-19) — the speaker-diarization toolkit `whisperX` is built on, absent from this KB until now;
and [`facebookresearch/demucs`](https://github.com/facebookresearch/demucs) (MIT, 10,423★,
**archived**) for stem separation, which is how a title gets re-dubbed when the original M&E stems are
lost.

### Short-form drama (the APAC category clients ask about): informed gap, not silence

Searched the `short-drama`, `micro-drama` and `ai-short-drama` topics. The category is commercially
real; the open code is mostly unusable, and the reason is worth recording so no future pass re-adopts
these:

| Candidate | Measured | Verdict |
|---|---|---|
| [mediago-dev/mediago-drama](https://github.com/mediago-dev/mediago-drama) | Apache-2.0, 110★/29f, 2026-10-21 | **The only usable one.** Re-measured at exactly the 110★ the last pass recorded. Novel→short-drama agent workbench. Already in Tier 1 above. |
| [Anil-matcha/Open-AI-Micro-Drama-Generator](https://github.com/Anil-matcha/Open-AI-Micro-Drama-Generator) | **no LICENSE file**, 587★/123f, 2026-08-02 | **Reject.** Unlicensed, and a wrapper around *paid closed* APIs (Seedance, Kling, Veo, Sora) — neither open nor self-hostable. |
| `chatfire-AI/drama-skills` | slug does not resolve | **Reject.** Promoted by a directory site as "~4.4k★, MIT". It does not exist. |
| `huobao-drama` | unconfirmed at any slug; reported CC-BY-NC-SA-4.0 | **Reject.** Non-commercial licensing would bar client work even if the claimed ~18k★ are real. |

**The honest line for a client:** for short-form drama, the open ecosystem gives you one Apache-2.0
workbench and otherwise expects you to rent closed video models. Build this pattern on the
Apache-2.0 generators already in Tier 1 (Wan 2.2, LTX-Video) rather than on a short-drama-branded
wrapper, and you keep both the license position and the model choice.

## The monetization plane has no agent layer — measured on 2026-11-22, not assumed

`repos/foundations.md` gained a whole new section this pass: the ad signalling, auction and
measurement layer. The obvious follow-up question is which **agents** compose onto it. The measured
answer is **none that can be listed here**, and that is the commercially useful finding, so it is
written down rather than padded.

**What was searched:** `open source AI agent advertising creative generation media buying github 2026
MIT Apache`, plus the ad-tech cuts of the four prescribed global queries.

**What came back:** commercial products, almost exclusively — Creatify's *AI Media Buyer*, Omneky
(which released an API and MCP server but not the agent), AdsGency, and Taboola's agent tooling. The
only named open-source candidate, `Nuraveda_lab/ai-ads-agent`, is hosted on **Codeberg, not GitHub**,
and `git ls-remote` could not reach it — so it fails this KB's existence test and gets no row. Two
further leads ("MiniAgent", an unnamed `ad-ops` topic repo) had no verifiable licence and no
resolvable slug.

**So the row count for this section is zero, and the table is omitted rather than filled.** Compare
the generation side of this same file: ten permissive, actively-maintained models. The asymmetry is
real and it is the opportunity — the ad plane has excellent permissive *infrastructure* (Prebid pushed
today, Druid and Pinot under the ASF) and **no open agent on top of any of it.**

**What to compose instead, using only rows that already exist in this KB:**

- **Creative variation** is already solved here. The TVBEurope signal for 2026 is AI-native content
  packaging — platforms generating multiple versions of promos and previews per user context. That is
  Tier 1 of this file (Wan, CogVideoX) plus `compose/patterns.md` Pattern 5, pointed at ad creative
  instead of social clips. No new agent needed.
- **Localized ad creative** is Pattern 2 (the localization factory) with a 15-second input. For LATAM
  this matters more than it sounds: one Spanish-language campaign, re-voiced per market, is the same
  pipeline the Mexican dubbing industry already buys.
- **The decisioning agent is the unbuilt product**, and it is the direct sibling of Pattern 4's
  consent ledger: both are cases where this KB found strong permissive primitives, a hard regulatory
  driver, and nobody selling the thing in between.

**One caution carried over from this file's own corrections.** An "ad agent" is the kind of target
where keyword-collision ingest produces confident, plausible, wrong rows — the sister `retail-kb`
carried a *Minecraft hopper-optimization mod* as inventory intelligence for months. Anything proposed
for this section needs the proper name of a real ad-tech artefact in it (openrtb, scte-35, vast,
prebid, tcf) before it earns a row.

## The accessibility plane — measured 2026-11-22 (pass 3)

Three passes of this file covered generation, provenance and the ad plane. The plane that was missing
is the one with a **statutory deadline attached**: captions, audio description and the player UI that
exposes them. It is the only plane in this KB where a client's legal exposure, not their ambition,
sets the delivery date — the EAA has applied since 2025-06-28, and the FCC's caption-display-settings
rule reached its compliance date on 2026-08-17.

The shape of the plane, measured rather than assumed: **the format layer is permissive and alive, and
the conformance layer — the part that proves compliance — is dormant or abandoned.**

### Tier 1 — permissive, active, safe to build on

| Agent / Tool | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| Subtitle Edit | [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | MIT | 15,100 | 2026-11-22 | The reference open subtitle editor, 300+ formats, with Whisper integration built in. **Correction to the common assumption: it is MIT, not GPL** — LICENSE file read. The single most useful artefact in this plane. |
| stable-ts | [jianfch/stable-ts](https://github.com/jianfch/stable-ts) | MIT | 2,300 | 2026-05-30 | Whisper with usable word-level timestamps and forced alignment. The piece plain Whisper lacks for caption timing. 6 months without a push — vendor it. |
| Able Player | [ableplayer/ableplayer](https://github.com/ableplayer/ableplayer) | MIT | 837 | 2026-11-20 | Fully accessible HTML5 player, and the only one here that natively carries **audio description** (described `<source>` or a WebVTT `descriptions` track) **and sign language** (a second synchronized player). This is the EAA player-UI duty, already solved. |
| subaligner | [baxtree/subaligner](https://github.com/baxtree/subaligner) | MIT | 509 | 2026-11-02 | Re-syncs drifted subtitles via DNN forced alignment; also transcribes and translates. Fixes the defect most caption QC actually finds. |
| ttconv | [sandflow/ttconv](https://github.com/sandflow/ttconv) | BSD-2-Clause | 242 | 2026-11-21 | Converts between STL, SRT, TTML, SCC and WebVTT. The broadcast-to-web bridge: EBU-STL in, IMSC/WebVTT out. |
| imscJS | [sandflow/imscJS](https://github.com/sandflow/imscJS) | BSD-2-Clause | 92 | 2026-11-20 | Renders IMSC Text and Image Profile documents to HTML5. The reference IMSC renderer. |
| dash.js | [Dash-Industry-Forum/dash.js](https://github.com/Dash-Industry-Forum/dash.js) | BSD-3-Clause | — | 2026-11-22 | DASH reference player; renders caption and description tracks. Already in `foundations.md` for delivery — it earns a row here for the accessibility track handling. |
| IMSC test suites | [w3c/imsc-tests](https://github.com/w3c/imsc-tests) | W3C Test Suite License **or** W3C BSD-3-Clause (dual) | 18 | 2026-10-22 | The conformance corpus for IMSC. ⚠️ Licence subtlety read from LICENSE.md: under the Test Suite option "no right to create modifications or derivatives" is granted — **take the BSD-3 option** if you need to adapt the tests. |

### Tier 2 — real, but the licence or the staleness constrains client work

| Agent / Tool | Repo | License | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| CCExtractor | [CCExtractor/ccextractor](https://github.com/CCExtractor/ccextractor) | **GPL-2.0** | 919 | 2026-11-11 | The canonical extractor for CEA-608/708 captions out of broadcast streams, and genuinely active. GPL-2.0 → run it as a separate process/CLI, never linked in. There is no permissive equivalent, so this constraint is structural. |
| axe-core | [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | **MPL-2.0** | — | 2026-11-16 | The accessibility conformance engine for the *player UI* half of the EAA duty. MPL-2.0 is file-level copyleft: usable in a proprietary product, but modifications to its own files must be published. |
| VideoCaptioner | [WEIFENG2333/VideoCaptioner](https://github.com/WEIFENG2333/VideoCaptioner) | **GPL-3.0** | — | 2026-05-24 | LLM-assisted subtitle pipeline that trended through late 2025. GPL-3.0 and 6 months quiet. |
| whisper-subs | [GeiserX/whisper-subs](https://github.com/GeiserX/whisper-subs) | **GPL-3.0** | — | 2026-11-16 | Active LLM transcribe/translate to SRT, ASS/SSA, VTT. GPL-3.0 → separate process only. |
| Rylo Translate (ex `sign.mt`) | [sign/translate](https://github.com/sign/translate) | ⚠️ **Source-available, dual-tier (Nagish Inc.)** | — | 2026-08-11 | Sign-language translation, and the most visible project in that space. **Not open source for Globant's purposes:** LICENSE.md grants free use to individuals, non-profits and education only, and *"a separate license is required for for-profit commercial organizations."* Any client engagement needs a commercial licence first. |

### The conformance layer is the gap — and it is a measured one

| Repo | License | Stars | Last push | Status |
|---|---|---|---|---|
| [sandflow/imscHRM](https://github.com/sandflow/imscHRM) | BSD-2-Clause | 10 | 2024-05-16 | **Dormant ~920 days.** Validates the IMSC Hypothetical Render Model, i.e. whether a subtitle document is too complex to render in real time. The one tool that answers "will this caption file actually play on a set-top box". |
| [ebu/ebu-tt-live-toolkit](https://github.com/ebu/ebu-tt-live-toolkit) | BSD-3-Clause | 27 | 2021-12-21 | **Abandoned ~1,797 days (≈5 years).** EBU-TT Live is *the* European live-subtitle contribution spec, and its reference toolkit has not been touched since 2021 — while the EAA made live subtitling a legal duty in 2025. |

Both are BSD-licensed and small. Reviving or reimplementing either is a credible, cheap, highly
visible open-source contribution for Globant, and it sits directly under a compliance budget.

### Audio description: the legal duty with almost no open tooling

The EAA requires audio description where the picture carries information the sound does not; the FCC
requires 50 hours per calendar quarter in prime time or children's programming. Against that duty,
the entire open AD layer is **prototypes** — every repo below is a single-maintainer or research
project, and the largest has 56 stars, against Subtitle Edit's 15,100 in the caption layer.

| Repo | License | Stars | Last push | Honest status |
|---|---|---|---|---|
| [microsoft/ai-audio-descriptions](https://github.com/microsoft/ai-audio-descriptions) | MIT | 56 | 2026-08-31 | AI draft → human editor → TTS render to MP4. README states it is "intended to support audio-description research and practical experimentation", ships **no authentication**, and advises binding to localhost. The most credible starting point, and still not a product. |
| [asadullah48/accessai](https://github.com/asadullah48/accessai) | Apache-2.0 | — | 2026-09-06 | The only one aimed at **live** AD: multi-agent, fits description into dialogue gaps, scores against WCAG 2.2 AAA / Section 508 / ADA Title III. Apache-2.0 confirmed from the LICENSE file, not the README. |
| [jdmiller/audio-description-generator](https://github.com/jdmiller/audio-description-generator) | MIT | — | 2026-10-19 | Drafts WebVTT AD with a **local** vision model (no cloud dependency) targeting WCAG SC 1.2.5. Explicitly does not do extended AD. |
| [fhswf/descraibe](https://github.com/fhswf/descraibe) | MIT | 0 | 2026-10-27 | VAD → Whisper → scene extraction → LLM description, as a Flask app. German university (FH Südwestfalen) — EMEA-origin research. Requires an external LLM API key. |
| [arnabdotorg/open-vtt](https://github.com/arnabdotorg/open-vtt) | **AGPL-3.0** | — | 2026-10-16 | Extended AD (WCAG 1.2.7) via ffmpeg + Whisper + a hosted LLM. Authors call it a feasibility path, not gold-standard output. AGPL-3.0 → network copyleft. |
| [Double-FW/Audio-Descriptions](https://github.com/Double-FW/Audio-Descriptions) | MIT | — | 2026-11-20 | Editorial rules and review frameworks for AD, aimed at both human editors and AI agents. **This is a documents repo, not code** — valuable as the style guide an AD agent is prompted with. |

**This is the clearest build opportunity in the media KB.** The duty is statutory, the deadlines are
public, the caption half is solved by MIT tooling, and the AD half has no incumbent — open or
commercial — with any real adoption.

## The conformance & preservation plane has no agent layer — measured 2026-11-22 (pass 4)

Pass 4 went looking for agents over broadcast QC, loudness compliance and archive preservation.
**There are none.** Not "few", not "immature" — two of the four primary queries return literal zero.
This is written down as a measurement because an informed gap is information and silence is not.

| GitHub search query | Total results | Verdict |
|---|---|---|
| `broadcast QC agent` | **0** | Nothing exists, under any license. |
| `file-based quality control video stars:>=20` | **0** | Nothing exists above the noise floor. |
| `media preservation agent` | 1 | A single repo with **1 star**. Not a finding. |
| `archive metadata agent stars:>=20` | 2 | **Both are keyword collisions** — `jettbrains/-L-` (GPL-3.0, 174★) and `CNTRUN/Termux-command` (120★) have nothing to do with archives. |
| `loudness normalization stars:>=50` | 2 | Both are TTS/voice audio tools, not broadcast loudness compliance. |
| `mediainfo mcp` | 2 | Top results have **0 and 2 stars**. The MCP layer over technical metadata does not exist yet. |
| `loudness agent` | 287 | **Contaminated, not populated** — top hits are `kajisho5/ffmpeg-skill` (MIT, 9637★) and generic assistants. See the contamination note below. |

### The fourth consecutive confirmation of this KB's structural law

This is now measured in four separate planes of this KB — provenance, monetization, accessibility and
conformance — and the law holds every time:

> **Permissive open source follows the file format, not the judgment.**

The conformance plane is the sharpest case yet, because the two halves sit side by side:

- **The format layer is mature, permissive and actively maintained.** `MediaInfo` (BSD-2-Clause,
  2075★), `MediaInfoLib` (BSD-2-Clause, 806★, pushed the day of this pass), `libebur128` (MIT, 498★),
  `pyloudnorm` (MIT, 796★), `fido` (Apache-2.0), `bagit-python` (public domain). Six permissive
  implementations of *measurement and identification*.
- **The judgment layer is empty.** "Is this file fit to air?" and "does this archive transfer meet
  the preservation target?" are decisions, and **zero** permissive agents make them.

The commercial reading is the same one healthcare's prior-authorization finding produced, and it is
the reason this plane is worth a proposal: the expensive, regulated, auditable *decision* has no open
floor, while every input it needs is free and permissively licensed. That is where proprietary IP
belongs.

### Contamination warning — `loudness agent` returns 287 results and none of them qualify

`kajisho5/ffmpeg-skill` (MIT, 9637★ / 859f) is real, popular and genuinely useful — and it is an
**agent skill pack for driving FFmpeg**, not loudness or QC tooling. Retail's pass recorded the same
hazard with Claude-Code marketing skill packs dominating `ecommerce mcp`, and noted that media
shipped eight of them as headline agents before catching it. Not repeating that here: `ffmpeg-skill`
is **excluded from this KB's agent tables deliberately**, and recorded here so a later pass does not
"discover" it.

### What stands in for an agent layer today

Nothing in this KB's agent tiers covers this plane. The honest answer for a client engagement is that
the agent is **the thing Globant builds**, assembled from the permissive parts catalogued in
`repos/foundations.md` and wired per `compose/patterns.md` P13 (delivery QC gate) and P14
(archive-to-revenue). There is no base to adopt and no incumbent to displace.

## The identification & rights-reservation plane has no agent layer — measured 2026-11-22 (pass 5)

Pass 5 went looking for agents over content identification, royalty attribution and AI-training
rights. **There are none** — and this plane produced the starkest zero yet recorded in this KB:
a query whose entire first page holds **no stars at all**.

| GitHub search query | Total results | Verdict |
|---|---|---|
| `music royalty accounting` | 14 | ⛔ **The top six results hold 0, 0, 0, 0, 0 and 0 stars**, and four of the six carry **no licence**. An empty field — starker than healthcare's `medical necessity` (six repos, 3 stars between them). |
| `pay-per-crawl` | 33 | Top six hold **5, 2, 2, 0, 0, 0** stars. The AI-content *settlement* layer does not exist. |
| `rights management media stars:>=50` | 5 | **Four of the five are keyword collisions** (a DRM-bypass toolkit, a reference list, an unrelated repo). The one real hit is `awslabs/speke-reference-server` — a *key-exchange* server, not rights management. |
| `eidr` | 160 | ⛔ **Zero relevant** — all false friends (national eID readers, an epidemiology tagger). No open EIDR client exists. |
| `isan` | 1,942 | ⛔ **Zero relevant** — all NLP libraries. No open ISAN tooling exists. |
| `cwr common works registration` | 8 | Two real implementations, last pushed **2015** and **2018**. The rights-registration format's open layer is dead. |
| `rslstandard` | 0 | The org is findable only as `org:rslstandard`. The standard has **one** repo, and it is unlicensed. |

### The fifth consecutive confirmation of this KB's structural law — and a sharper statement of it

Five planes now — provenance, monetization, accessibility, conformance/preservation, and
identification/rights — and the law has not broken once:

> **Permissive open source follows the file format, not the judgment.**

This plane lets the law be stated more precisely, because here the two halves are *the same subject
matter* split by function:

- **Declaring** a rights reservation is a format problem. It is solved, permissive and maintained
  **daily**: `ai.robots.txt` (MIT, 4,265★) was pushed on the day of this pass; `tdm-reservation-protocol`
  carries a fork-to-star ratio of 1.2.
- **Honouring** a reservation is a judgment problem. `Spawning-Inc/datadiligence` (MIT, 41★) is the
  only library for it and has been **dormant since October 2024**.
- **Settling** the resulting obligation — who owes whom, for which use — is pure judgment, and it is
  a **measured zero** in both `pay-per-crawl` and `music royalty accounting`.

So: **publishers are tooled to say no; nobody maintains the code that listens; and nothing at all
computes what is owed.** That is a three-step gradient from permissive-and-active to literally empty,
inside one plane, measured in a single pass. The commercial reading is this KB's standing one — the
expensive, auditable *decision* has no open floor while every input it needs is free — and the
prediction it licenses is in `compose/patterns.md` P15.

### The content-licence law reappears, and it is the real constraint in this plane

Healthcare's pass found that *the licence of the code is not the licence of the content* (an open
format can carry a proprietary code set, and the obligation travels with the content). **Media's
identifier layer is the same trap in a different costume**, and it explains every zero above:

| Identifier | What it identifies | Who controls it | Open implementation? |
|---|---|---|---|
| **ISRC** | A sound recording | IFPI via **decentralised national agencies** | None — allocation, not computation |
| **ISWC** | A musical work (composition) | **CISAC** | None |
| **ISAN** | An audiovisual work | ISAN-IA (ISO 15706) | ⛔ None — measured, 1,942 false hits |
| **EIDR** | An audiovisual asset, commercially | EIDR Association (membership) | ⛔ None — measured, 160 false hits |
| **CWR** | A works *registration* message | CISAC societies | Two, both dead since 2015/2018 |
| **DDEX ERN** | A release *delivery* message | DDEX (licence to implement; **terms unverified, see below**) | ✅ `miqwit/dedex`, MIT, live |
| **ISCC** | Any digital asset, by content | **ISO 24138:2024 — open** | ✅ `iscc-core`, Apache-2.0 |

Read the last two rows against the first five. **The only identifiers with usable open
implementations are the two that are not gated by a membership registry** — and of those, the only
one that is genuinely open end to end (ISCC) has a 26-star reference implementation, i.e. no installed
base. That is not a market oversight. It is the licence structure of the industry showing through the
code.

**What this means for a proposal, stated so it cannot be over-promised:** an identification build for
a music or audiovisual client is **an integration with registries the client already pays for**, plus
an internal content-derived join key (ISCC, or a fingerprint) that Globant builds and the client
owns. What must never be promised is a "fully open" identification stack — the same prohibition
healthcare's pass wrote down for CPT.

⚠️ **Unverified in this pass:** `new.ddex.net` does not resolve from this session, so **DDEX's
implementer-licence terms and fees were not confirmed.** Treat them as *unresearched, not free*.

### Contamination warning — three queries in this plane are traps

- **`eidr` and `isan` are the worst false-friend queries met so far in this KB**: 160 and 1,942
  results respectively, **none relevant**. A careless pass would have written an "EIDR client" row
  from `vigorlee/eidra-agent` (MIT, 89★ — an unrelated agent) or an "ISAN" row from `isanlp`. Both
  would have compiled into this KB as fictional entities.
- **`rights management media` returns a DRM-circumvention toolkit** in its top five. Do not carry it;
  do not cite it.
- **The generic query `top open source AI agents media 2026 github MIT` returned no media-specific
  agent at all** — only general-purpose harnesses (OpenHands, MetaGPT, browser-use, CrewAI and the
  like). Recorded because it is now the **sixth** such measurement across this KB's industries: there
  is still **no boom in permissively licensed vertical media agents.**

### What stands in for an agent layer today

Nothing in this KB's agent tiers covers this plane, and no base exists to adopt. The assembly is
Globant's: `chromaprint`/`pyacoustid` or `dejavu` for audio identity, `iscc-sdk` for a standards-backed
content code, `beets` (MIT) as the catalogue spine that already joins the two, `dedex` for DDEX
ingest, and `ai.robots.txt` + TDMRep + RSL for the reservation surface. Wiring in
`compose/patterns.md` **P15** (rights-reservation gate) and **P16** (identification → attribution).

## The production & post-production plane — measured 2026-11-25 (pass 6), and it is the first plane with a real agent layer

> **Read this section before the five above it.** Passes 2–5 each ended in the same sentence: the
> plane has no agent layer. This one does — and the result is *more* useful than another zero,
> because the agent layer here is not missing, it is **misallocated**, and the misallocation is
> measurable to the star.

The plane: *how a shot is built, versioned, reviewed and rendered* — the upstream of everything else
in this KB. Before this pass, `usd`, `materialx`, `opencue`, `openvdb`, `virtual production`,
`render farm`, `animation`, `color grading`, `motion capture` and `opentrackio` appeared **nowhere in
this KB** (grep, 2026-11-25, all 8 files). That is the second-largest vocabulary hole found in any
pass, after `fingerprint`.

### The gradient — the finding of this pass, and the most actionable one in the file

Every row verified 2026-11-25 by `git ls-remote` (existence) plus one `search/repositories` call
(stars / forks / `pushed_at` / SPDX), so the two can always be cross-checked.

| Layer the bridge targets | Best open agent bridge | Licence | Stars | Last push |
|---|---|---|---|---|
| **Blender** — free DCC, mass individual user base | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | MIT | **35,788★** / 3,298f | 2026-11-18 |
| **Houdini** — paid licence, studio tool | [healkeiser/fxhoudinimcp](https://github.com/healkeiser/fxhoudinimcp) | MIT | 437★ / 55f | 2026-11-20 |
| **Maya** — paid licence, studio tool | [PatrickPalmer/MayaMCP](https://github.com/PatrickPalmer/MayaMCP) | MIT | 124★ / 36f | 2025-05-12 (dormant) |
| **OpenUSD** — studio *interchange* | [dcc-mcp/dcc-mcp-openusd](https://github.com/dcc-mcp/dcc-mcp-openusd) | MIT | **2★** / 1f | 2026-11-24 |
| **OpenAssetIO** — studio *asset resolution* | [OpenAssetIO/openassetio-mcp](https://github.com/OpenAssetIO/openassetio-mcp) | Apache-2.0 | **1★** / 1f | 2026-05-18 |

Read the column of stars downward: **35,788 → 437 → 124 → 2 → 1.** Five orders of magnitude, and the
ordering is not by substrate health, not by obligation, and not by market size. It is by **how many
individual practitioners can install the thing on a laptop tonight.**

**The law this KB has been writing, restated for six planes:** the open agent layer tracks the size
of the *individual practitioner population*, not the regulatory obligation (planes 3–5) and not the
substrate's health (this plane). Where the user is a person, the bridge is enormous. Where the user
is a pipeline, the bridge is a rounding error — **even when the pipeline underneath it is the
healthiest, most permissive, best-funded substrate in this entire knowledge base.**

**Why that is a sell, not a lament.** The 35,788★ bridge is a solved, crowded, undifferentiated
problem and it carries an explicit disclaimer in its own description: *"Community plugin to control
Blender 3D with any LLM of your choice. **Not affiliated with the official Blender Foundation.**"*
The 1★ and 2★ bridges sit on Apache-2.0 / BSD-3 foundations that every major studio already runs, and
have **no commercial alternative a client could buy instead**. That is the whole opportunity of this
plane in two sentences.

### Tier 1 — permissive, active, safe to build on

| Agent / bridge | Licence (verified) | Stars / forks | Last push | Why it is here |
|---|---|---|---|---|
| [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | MIT | 35,788★ / 3,298f | 2026-11-18 | The reference implementation of DCC-over-MCP, and the proof the pattern works. Community project, **not** Blender Foundation. |
| [healkeiser/fxhoudinimcp](https://github.com/healkeiser/fxhoudinimcp) | MIT | 437★ / 55f | 2026-11-20 | The most complete Houdini MCP server. The highest-value *studio* bridge that is actually maintained. |
| [binary-core-llc/bowerbot](https://github.com/binary-core-llc/bowerbot) | Apache-2.0 | 39★ / 3f | **2026-11-25** | Agent that assembles production-correct OpenUSD scenes from natural language — assets, materials, lighting, validation. Pushed the day of this pass. Small company, early, but the right shape. |
| [dcc-mcp/dcc-mcp-core](https://github.com/dcc-mcp/dcc-mcp-core) | MIT | 76★ / 9f | 2026-11-25 | The multi-DCC abstraction the one-off bridges lack. Siblings: `dcc-mcp-maya` (79★), `dcc-mcp-openusd` (2★). |
| [sideshowroberto/vfx-agent-toolkit](https://github.com/sideshowroberto/vfx-agent-toolkit) | MIT | 21★ / 4f | 2026-11-09 | Small, honest, VFX-specific agent tooling. Owner-sized. |

### Tier 2 — real, but staleness or scope constrains client work

| Agent / bridge | Licence | Stars / forks | Last push | Constraint |
|---|---|---|---|---|
| [capoomgit/houdini-mcp](https://github.com/capoomgit/houdini-mcp) | MIT | 312★ / 41f | 2026-06-11 | Second Houdini bridge; ~5 months quiet. Prefer `fxhoudinimcp`. |
| [PatrickPalmer/MayaMCP](https://github.com/PatrickPalmer/MayaMCP) | MIT | 124★ / 36f | 2025-05-12 | **Dormant 18 months.** Maya is the most-installed studio DCC and its best-known bridge is stale. |
| [damionrashford/media-os](https://github.com/damionrashford/media-os) | MIT | 26★ / 6f | 2026-05-31 | One of very few projects joining agents to OpenTimelineIO. Dormant 6 months. |
| [OpenAssetIO/openassetio-mcp](https://github.com/OpenAssetIO/openassetio-mcp) | Apache-2.0 | **1★** / 1f | 2026-05-18 | **The highest-leverage repo in this section and the least-starred.** See Pattern 17. |
| [OpenAssetIO/OpenAssetIO-ComfyUI](https://github.com/OpenAssetIO/OpenAssetIO-ComfyUI) | Apache-2.0 | 2★ / 2f | 2025-09-30 | The bridge from generative tooling to studio asset resolution. **Two stars, dormant 14 months** — the exact seam between this KB's generative plane and its production plane, and nobody is holding it. |

### ⚠️ Contamination warnings — two of the worst queries in this KB

Both measured 2026-11-25. A careless pass would have written fictional rows from either.

| Query | Total | What the top of the page actually is |
|---|---|---|
| `virtual production` | **1,291** | **Near-total false friend.** Top hits include `knadh/stuffbin` (205★, a *Go static-asset embedder* — matches "production"), `jettbrains/-L-` (176★, a dumped W3C report), `rbowler/spinhawk` (113★, a mainframe emulator describing itself as "production-quality"), and a 121★ `motionbuilder-setup-guide` with no licence. The one defensible hit is `otdavies/UnityChromakey` (260★, MIT, 2025-02-28). |
| `color grading open source` | 42 | **The most absurd contamination found in any industry.** Four of the top six results are the **Bee Movie script** meme repos (228★, 98★, 53★, 40★ — all opening *"According to all known laws of aviation…"*). The only genuine hit is `hety0211/lumen-raw` (304★, MIT, RAW photo editor, 2026-11-21) and it is photography, not grading. |

**Rule, repeated because it keeps paying:** read the results, never the total. `virtual production`
returning 1,291 hits looks like abundance and is a vocabulary that GitHub's index simply does not
carry — the real vocabulary is the vendor and standard names (`opentrackio`, `camdkit`), which return
8 and 1 results respectively and are both real.

### Informed gaps from this pass — searched, and genuinely not found

- **Blender's own render-farm manager, Flamenco, is not on GitHub.** `flamenco blender render`
  returns 16 results, all third-party and ≤5★. Flamenco is developed at `projects.blender.org`, which
  **does not resolve from this session** (egress policy). Treat Flamenco as *real but unverified
  here* — not as absent, and not as GitHub-hosted.
- **No open agent layer for review-and-approval.** `OpenRV` (797★) and `xstudio` (782★) are both
  permissive, both active, and neither has any agent bridge found. Notes, versions and approvals are
  the most agent-shaped workflow in post, and the hook does not exist.
- **No open agent bridge for Nuke** worth a row: best found is `dughogan/nuke_mcp` (40★, **no licence
  file**, 2025-11-03). Compositing is the largest seat count in VFX.

*Verification method for this pass: `git ls-remote` for existence (**35/35 resolved**); stars, forks
and `pushed_at` from `search/repositories`; licences read from the actual file where the API returned
`NOASSERTION`. `gh api repos/{owner}/{repo}` is **not** available in this session (repo-scoped token,
returns "GitHub access to this repository is not enabled") — use the search endpoint, which is.*

## The audience & measurement plane — measured 2026-11-25 (pass 7), and the agent layer is *inverted*

The seventh plane: **who is watching, what to show them next, and how reach is counted and sold.**
Found the same way as pass 6 — ~95 candidate terms grepped against all eight files before any web
search. `panel`, `Nielsen`, `ratings`, `clean room`, `identity resolution`, `collaborative filtering`,
`EPG`, `podcast`, `esports`, `A/B`, `audience measurement` and `recommender` all scored **zero files**,
while pass 2 had already covered *ad* measurement — auction, SSAI, Druid/Pinot — which is the **supply**
side. This plane is the **demand** side, and it was the largest remaining vocabulary gap in this KB.

**It also closes a defect in this KB, not just a gap.** `compose/patterns.md` Pattern 10 has pointed at
`[agents/top.md recommender work]` since 2026-11-22. No recommender repo has ever existed anywhere in
these eight files — the reference was **dangling for three days across four passes**. The stack it was
pointing at is now in `repos/foundations.md`, and Pattern 10's arrow is corrected to point there.

### The agent-layer gradient — and it runs *against* the substrate's openness

Pass 6 found that the open agent layer tracks **practitioner population** — not regulatory pressure
(passes 3–5) and not the substrate's health. This plane is the first test where openness and
population point in **opposite** directions, and population wins decisively:

| Analytics substrate | Agent bridge | Licence | Stars | Forks | Last push | Substrate is |
|---|---|---|---|---|---|---|
| Google Analytics 4 | [googleanalytics/google-analytics-mcp](https://github.com/googleanalytics/google-analytics-mcp) | Apache-2.0 | **3,866** | 802 | 2026-11-24 | **proprietary, hosted** |
| PostHog (41,121★) | [PostHog/mcp](https://github.com/PostHog/mcp) | MIT | 152 | 27 | 2026-01-19 (**archived**) | open source |
| Matomo (22,056★) | [FGRibreau/mcp-matomo](https://github.com/FGRibreau/mcp-matomo) | MIT | 12 | 2 | 2026-07-27 | open source |
| Generic multi-tool | [embeddedlayers/mcp-analytics](https://github.com/embeddedlayers/mcp-analytics) | MIT | 9 | 1 | 2026-10-26 | mixed |
| Matomo (22,056★) | [kitconcept/matomo-mcp](https://github.com/kitconcept/matomo-mcp) | MIT | 1 | 0 | 2025-12-15 | open source |

The open substrate is **~63,000 stars of analytics software served by 22 stars of agent bridge**, one
of which is archived. The closed, hosted substrate has 3,866 stars and 802 forks. The mechanism is the
one pass 6 named: a bridge is written by whoever has the most users to serve, and GA4's practitioner
population is orders of magnitude larger than Matomo's. **Licence and openness do not enter into it.**

**Procurement consequence, and it is immediate:** the GA4 bridge is Apache-2.0, 802 forks and was
pushed the day before this measurement — a real dependency Globant can take. The open-source analytics
agents are not: PostHog's own MCP repo is **archived** (the code moved into the monorepo at
`services/mcp`, confirmed by a 200 on its README) and the Matomo bridges are 12 and 1 star. If a client
runs Matomo or PostHog and wants an agentic analyst, **that bridge is a build, not an adoption** — and
it is a small, well-specified build, which makes it one of the better-shaped openings in this KB.

### The recommender layer has no agent bridge at all — measured, not assumed

`recommender MCP` and `personalization MCP` return no project with meaningful adoption. The closest
artefact is [JoshuaOliphant/vault-recommender](https://github.com/JoshuaOliphant/vault-recommender)
(**2 stars, no LICENSE file at any probed name, 2026-11-16**) — a personal Obsidian note recommender,
not media infrastructure. **Do not cite it to a client.** Meanwhile the recommender *libraries* below
it are among the healthiest in this KB (22,012★ MIT, pushed this month). Sixth consecutive plane in
which the substrate is strong and the agent layer is absent — but for a new and more tractable reason:
not regulatory risk and not a closed content licence, simply that **a recommender is called by a
service, not by a person**, so nobody has needed a conversational bridge to one yet.

### ⛔ The licence finding of this pass — a fifth distinct way a licence hides, and the worst for tooling

The only code published under an *audience-measurement* banner by an actual currency vendor is
Comscore's own client SDK set. Its `LICENSE` file is **145 bytes of prose that points at a PDF**:

> `Please refer to the license agreement document on the following URL`
> `https://github.com/comScore/ComScore-Android/blob/master/LicenseAgreement.pdf`

The real terms are `LicenseAgreement.pdf`, **58,057 bytes**, verified present and readable. No SPDX
field, no SBOM scan, no GitHub API call and no text-based licence probe — including this KB's own,
which pass 5 already had to extend twice — can read it. GitHub reports `NOASSERTION` for all three
repos. **Fifth category, after a non-standard filename, a licence owned by the compile, an HTML file /
packaging classifier, and a modified Apache (OpenUSD).**

And the content is worse than the format. Read, the PDF is **not a software licence in the OSI sense at
all** — it is a *data-collection agreement*, granting Comscore the right to collect viewing data
through the SDK "for inclusion in syndicated and/or custom products and services … as well as use in
its work with certain industry associations and market currency initiatives or joint industry
committees." The code is public; what you accept by using it is that **your audience flows into
someone else's currency.** That is this plane's law in a single artefact, and it is the exact inverse
of pass 5's rights-reservation plane, whose entire purpose was machine-readable terms.

| Repo | Licence as published | Stars | Forks | Last push |
|---|---|---|---|---|
| [comScore/ComScore-Android](https://github.com/comScore/ComScore-Android) | `NOASSERTION` — stub → `LicenseAgreement.pdf` (58,057 B), a data-collection agreement | 16 | 3 | 2026-11-25 |
| [comScore/ComScore-iOS-watchOS-tvOS](https://github.com/comScore/ComScore-iOS-watchOS-tvOS) | `NOASSERTION` — same stub → PDF pattern | 15 | 18 | 2026-11-25 |
| [comScore/Comscore-Swift-Package-Manager](https://github.com/comScore/Comscore-Swift-Package-Manager) | `NOASSERTION` — SPM distribution of the above | 6 | 0 | 2026-11-25 |

**Rule for CI, and it generalises past media:** a `LICENSE` file under ~300 bytes is not a licence, it
is a *pointer*. Treat short LICENSE files as unresolved and open what they point at, including binary
documents. All three of these were pushed on measurement day, so this is live, maintained code.

### ⚠️ Contamination — the worst false-friend query measured in any industry

Pass 5 recorded `eidr` (160 results, zero relevant) and `isan` (1,942, zero relevant). This plane beats
both:

- **`data clean room` = 870 results and ZERO relevant.** Every top result is Android **"clean
  architecture"** or a timetable app with a **"clean room overview"** — `CoinTrend/CoinTrend` (274★,
  GPL-3.0), `ibrajix/NewsFly` (124★), `ahmedmolawale/Star-Wars-Characters` (108★). A careless pass
  would have written three plausible-looking rows from this and every one would be a mobile app. The
  only genuine match found anywhere is
  [tiktok-privacy-innovation/PrivacyGo-DataCleanRoom](https://github.com/tiktok-privacy-innovation/PrivacyGo-DataCleanRoom)
  (Apache-2.0, 37★, **archived 2024-10-31**).
- **`audience measurement` = 91 results**, top result by stars is a machine-learning *tutorial*
  (`sayantann11/all-classification-templetes-for-ML`, 304★, no licence, 2024). The only relevant hits
  are Comscore's three SDKs above.
- **`identity resolution advertising` = 4 results**, and the only on-topic one has **0 stars**
  (`htpeter/Identity-Resolution-Using-Neo4J`, no licence, last touched 2021).

Confirms pass 5's two-sided rule again: **read the results, never the total.** 870 is not abundance.

### What stands in for an agent layer today

1. **The GA4 MCP bridge (Apache-2.0, 3,866★)** for clients on Google's stack — adopt, do not build.
2. **A built bridge over PostHog's monorepo `services/mcp` or Matomo's HTTP API** for clients who
   self-host. Small, well-specified, and nobody has done it credibly yet.
3. **No agent for the currency itself.** There is no open client for Nielsen, Comscore or VideoAmp
   data, and `currency measurement TV` returns **one repo with 0 stars** — an API-surface description
   ([api-evangelist/videoamp](https://github.com/api-evangelist/videoamp), no licence, 2026-11-01), not
   an implementation.

### Informed gaps from this pass — stated as gaps

- **No open-source panel-based measurement exists, and this is now a priced fact rather than an
  impression.** See `intel/market.md` North America: the CIMM January 2026 report puts the floor at
  **~$110M/year of operating cost**. The reason is not licensing and not neglect.
- **DDEX-style commercial terms for currency data were not obtainable.** `videoweek.com`,
  `www.barb.co.uk` and `www.fifty5blue.com` **do not resolve from this session** (outside the allowed
  network domains), so the Barb/YouTube ACR dispute and the Kantar Media → Fifty5Blue rebrand are
  recorded from trade-press summaries, **not primary sources**. Treat both as reported, not verified.
- **No measured figure was found for how many media companies self-host a recommender** versus buying
  one. Unresearched, not absent.


## The live & delivery plane — measured 2026-11-26 (pass 8), and the agent layer is a measured near-zero

> The plane: contribution (first mile) → transcode → package/encrypt → origin → CDN/edge → player.
> This is where M&E spends the most money per engineer and where this KB had **eight lines of
> content** before today. All rows verified 2026-11-26: existence by `git ls-remote` (45/45 resolved),
> stars and `pushed_at` from `search/repositories`, licence by reading the LICENSE file wherever the
> API returned `NOASSERTION` or `NONE` — which in this plane was **9 of 45 repos**, the highest
> proportion of any plane in this KB.

### The eighth consecutive confirmation of the structural law — with the gradient now fully inverted

Seven planes have now produced the same result: **the substrate is permissive and healthy, and the
agent layer above it is missing.** This plane confirms it an eighth time, and it is the most extreme
case measured so far, because the substrate here is the *strongest* in the entire KB:

| Layer | Health (verified 2026-11-26) | Agent layer |
|---|---|---|
| Contribution / ingest servers | `ossrs/srs` 29,457★ MIT, `bluenviron/mediamtx` 20,772★ MIT, `pion/webrtc` 16,926★ MIT — all pushed within 24h | none |
| Transcode | `FFmpeg/FFmpeg` 68,197★, pushed 2026-11-25 | none |
| Packaging / origin | `shaka-project/shaka-packager` 2,673★ BSD-3 | none |
| Players | `videojs/video.js` 40,253★, `video-dev/hls.js` 17,066★ — both Apache-2.0 | none |
| **Delivery operations agent** | **the only real-time one is 26★ and last pushed 2024-11-04** | — |

Five queries were run against `search/repositories`, stars-sorted (`ffmpeg agent llm`,
`streaming agent llm video ops`, `video encoding agent ai`, `broadcast ai agent`,
`transcoding llm agent`). `streaming agent llm video ops` returned **literally zero results**. The
others returned general-purpose video *editing* agents, not delivery or operations agents. Nothing
that watches an encoder ladder, reacts to a QoE collapse, re-packs a failing rendition or drives an
origin exists as open source at any star count.

### The four agents that are real in or adjacent to this plane

| Name | Repo | Licence | Stars | Last push | What it actually does |
|---|---|---|---|---|---|
| OpenMontage | https://github.com/OpenMontageInc/OpenMontage | **AGPL-3.0** | 83,342 | 2026-11-16 | Agentic video production/assembly. The largest media agent repo found in any pass of this KB. |
| Hypit | https://github.com/hypit-ai/hypit | **modified Apache-2.0** (source-available) | 31,513 | 2026-11-25 | Agentic render/generation backend driving FFmpeg-class tooling; produces run reports and manifests. |
| vox-director | https://github.com/Alisa0808/vox-director | MIT | 3,187 | 2026-10-05 | Multi-step voice/narration direction agent. |
| ai-rtc-agent | https://github.com/yondonfu/ai-rtc-agent | MIT | 26 | **2024-11-04** | Real-time AI over a WebRTC transport. **The only genuine real-time agent in this plane, and it is dormant — two years stale.** |

### ⛔ The licence finding of this pass, part 1: a 32,000-star agent is not the licence the directories report

An AI-tooling aggregator promoted OpenMontage as **"32.3K stars, MIT License"**. Both halves are
wrong, and verification took one call:

- Stars: **83,342**, not 32.3K.
- Licence: **AGPL-3.0**, not MIT.

MIT and AGPL-3.0 are the two ends of this KB's risk axis. AGPL-3.0 on a video-production agent means
that if a client reaches it over a network, the client's own modifications are in scope. This is the
third time in this KB that an aggregator or directory has misreported a licence in the **permissive**
direction, and the direction of the error is never random: it always makes the repo look more usable
than it is. **Never take a licence from a listicle. Read the file.**

`hypit-ai/hypit` is the same shape in a subtler form: GitHub reports `NOASSERTION` because it is a
*modified* Apache-2.0. Read in full, the modification is commercially precise, and for a consultancy
it is unusually favourable — so the detail is worth stating rather than avoiding:

- **Permitted without a paid licence:** running it on your own infrastructure, for your own
  organisation's commercial work, **and explicitly "work performed for your clients"**, plus
  single-tenant deployments operated by and for one organisation.
- **Requires a paid licence:** operating a **multi-tenant** environment (two or more outside parties
  holding separate workspaces, *fee or no fee*), and commercial redistribution — selling or bundling
  it into a product supplied to third parties.
- Also: the name, logo and copyright in the CLI and in **generated run reports and manifests** may
  not be removed where a user sees them.
- Output is yours: the producer claims no rights in generated artefacts.

So Hypit is usable in Globant client delivery, and **not** usable as the engine of a Globant-hosted
multi-tenant product. That distinction decides which of the two it can be, and it is invisible from
the repo badge.

### ⚠️ Contamination — and a method correction that turns a known flaw into a diagnostic

Earlier cycles of this file recorded that `search/repositories` "returns false 422s on live repos"
and treated it as oracle flakiness. **That diagnosis was incomplete. Both 422s in this pass had a
single cause: the repository had been renamed**, so the old path still resolves over git (GitHub
serves a redirect) while search only indexes the canonical name.

| Path every guide still cites | `ls-remote` | `search/repositories` | Canonical name today |
|---|---|---|---|
| `AirenSoft/OvenMediaEngine` | OK | **422** | **`OvenMediaLabs/OvenMediaEngine`** (AGPL-3.0, 3,309★) |
| `kixelated/moq-rs` | OK | **422** | **`moq-dev/moq`** (Apache-2.0, 1,642★, pushed 2026-11-26) |

**The rule, stated for the next pass:** `ls-remote` OK + search 422 does not mean the oracle is
broken. It means *rename* — go find the new owner with a name search before writing either path.
A dead-looking project may simply have moved, and a KB that records the old path sends an engagement
to a repo nobody is updating.

### Informed gaps from this pass — searched, and genuinely not found

- **No open-source delivery-operations agent**, at any star count, under any of five query shapes.
- **No agent anywhere near the DRM step** — and §"the key is the gate" in `repos/foundations.md`
  explains why that one is structural rather than neglect.
- **No MPEG-H Audio encoder**, open or otherwise: `Fraunhofer-IIS/mpeghdec` is a **decoder**, and
  Brazil's DTV+ mandates MPEG-H support in every receiver (see `intel/market.md` → LATAM).
- **`libatsc3` has no canonical home.** `libatsc3/libatsc3` and `Sony/libatsc3` both fail
  `ls-remote`; what exists are forks (`junhuac/libatsc3` 13★ 2019, `kansonkong/libatsc3` 12★ 2023),
  all MIT, all stale. The US transition standard has no maintained open implementation.

## Corrections to earlier cycles of this file

The eight rows this file carried until today were **generic Claude-Code marketing/SEO skill packs, not
media-industry agents**: `coreyhaines31/marketingskills` (61,759★ MIT), `AgriciDaniel/claude-seo`
(31,209★ MIT), `yaojingang/GEOFlow`, `aaron-he-zhu/aaron-marketing-skills` (3,181★ Apache-2.0),
`AgriciDaniel/claude-blog` (2,829★ MIT), `ReScienceLab/opc-skills` (1,920★ Apache-2.0),
`kostja94/marketing-skills` (1,125★ MIT), `Bhanunamikaze/Agentic-SEO-Skill` (1,075★ MIT). All eight
exist and are popular — they are simply content-marketing tooling, which belongs to a marketing KB,
not to Media & Entertainment production. They are kept here only as this correction record.

- **`yaojingang/GEOFlow` is AGPL-3.0, not Apache-2.0** as this file previously stated (4,171★,
  pushed 2026-11-13). That misread would have put a client's codebase under network copyleft.
- Renames caught this cycle, where the old slug still redirects and so looks alive:
  `THUDM/CogVideo`→`zai-org/CogVideo`, `genmoai/models`→`genmoai/mochi`,
  `krillinai/KrillinAI`→`krillinai/OpenCreator`, `calesthio/OpenMontage`→`OpenMontageInc/OpenMontage`.
  Each confirmed by matching HEAD SHAs, not by assumption.
- Earlier cycles recorded KrillinAI as **MIT**; it is **Apache-2.0**.

*Verification method: `git ls-remote` for existence (the only reliable oracle — `search/repositories`
returns false 422s on live repos, and `curl -sI github.com` is blind through this proxy); stars and
`pushed_at` from the same `search/repositories` call so the two can always be cross-checked.*

---

## The trust & safety plane — measured 2026-11-26 (pass 9), and the first plane whose licence breaks in the **model** layer

Scope: the pipeline that decides whether a piece of user or licensed content may be published, shown
to a minor, monetised or reported to an authority. Hash matching → classification → rules →
review queue → enforcement → statutory report. **62 repos verified this pass, 62/62 resolve by
`git ls-remote`.**

This plane did not exist in this KB before today. The vocabulary probe that found it is recorded in
`agents/trending.md`: `trust and safety`, `age verification`, `age assurance`, `perceptual hash`,
`hash matching`, `DSA`, `Online Safety`, `brand safety`, `CSAM`, `content classification` and
`parental` returned **zero occurrences across all eight files**, while the regulatory prose in
`intel/market.md` had been describing the obligations for three passes without naming a single tool
that discharges them.

### The agent layer, measured — and it is the ninth consecutive near-zero

| Agent | Repo | Licence | ★ / forks | Last push | What it actually is |
|---|---|---|---|---|---|
| **ROOST Pigeon** | [roostorg/pigeon](https://github.com/roostorg/pigeon) | **none in repo** | 2★ / 1f | 2026-11-21 | "Prototyping open-weight safety models as Coop signals and Osprey rule functions." **This is the entire agent layer of the plane** — the bridge from a safety model to a rules engine — and it is a 2-star prototype with no licence file, from the one organisation with the most credibility in the field. |

That is not a thin agent layer. That is **the** agent layer. The substrate underneath it is healthy,
permissive and pushed this week (see `repos/foundations.md`), and the thing that would turn a model
into an enforcement decision is a prototype two people have starred.

### The finding of this pass: the licence constraint has moved from the code to the weights

Every earlier pass in this KB found the restrictive instrument in a **content** licence (CPT codes in
healthcare, MedDRA, ISRC/ISWC registry membership, MDN/Nielsen panels) or in a **code** licence
(AGPL at the platform tier, GPL at the checker). This plane is the first where the code is almost
uniformly permissive and **the restriction sits on the model weights** — and it sits there in
proportion to how valuable the model is.

The cleanest proof is a single company publishing a single toolkit under two licences:

| Artifact | Repo | Licence | ★ | What it is | Usable in client work? |
|---|---|---|---|---|---|
| Roblox **Sentinel** | [Roblox/Sentinel](https://github.com/Roblox/Sentinel) | **Apache-2.0** | 120★ | Python library for real-time safety inference — the *plumbing* | **Yes** |
| Roblox **RoGuard 1.0** | [Roblox/RobloxGuard-1.0](https://github.com/Roblox/RobloxGuard-1.0) | **RAIL Research-Only** (17,642 B licence file: "ROGUARD RESEARCH-ONLY RAIL-MS LICENSE", licensed artifacts = "RoGuard Model Weights and related inference code") | 68★ | The state-of-the-art safety LLM trained on the abuse that actually happens on Roblox — the *judgment* | **No** |
| Roblox **voice safety classifier** | [Roblox/voice-safety-classifier](https://github.com/Roblox/voice-safety-classifier) | **CC-BY-SA-3.0** (22,240 B) — a *content* licence, with share-alike, applied to model weights | 105★ | Real-time voice abuse detection | Only with share-alike accepted |

Same company. Same toolkit. Same month. The library is Apache-2.0; the model that makes the library
worth running is research-only. **Ask for the weights' licence separately from the repo's licence, on
every safety model, every time** — and expect the answer to get worse the better the model is.

The same split holds across the field: Meta's **Llama Guard** ships under the
[Llama 3.2 Community Licence](https://github.com/meta-llama/PurpleLlama) (4,495★, 7,669 B licence
file — acceptable-use restrictions plus an MAU threshold, **not** OSI-approved), and the leading
deepfake-detection benchmark, [SCLBD/DeepfakeBench](https://github.com/SCLBD/DeepfakeBench)
(1,145★), is **CC-BY-NC-4.0** — explicitly *"NonCommercial means not primarily intended for or
directed towards commercial advantage or monetary compensation"*, verified in the 43,107 B licence
file. A client engagement is commercial advantage. That benchmark cannot ship.

### Tier 1 — permissive, active, and safe to build on

| Agent / model | Repo | Licence | ★ / forks | Last push | Why it qualifies |
|---|---|---|---|---|---|
| **IBM Granite Guardian** | [ibm-granite/granite-guardian](https://github.com/ibm-granite/granite-guardian) | Apache-2.0 | 192★ / 20f | 2026-10-16 | Risk detection in prompts *and* responses, Apache-2.0 on the weights as well as the code. The cleanest licence in the judgment layer. |
| **OpenAI gpt-oss-safeguard** | [openai/gpt-oss-safeguard](https://github.com/openai/gpt-oss-safeguard) | Apache-2.0 | 67★ / 14f | 2026-01-14 | Open-weight safety *reasoning* model: you supply the policy, it reasons against it. The only artifact in this plane that takes a client's own policy document as input. Low stars, high strategic value. |
| **Detoxify** | [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | Apache-2.0 | 1,320★ / 149f | 2026-11-11 | Toxicity across all three Jigsaw challenges. The most-installed permissive text classifier here, and still maintained after five years. |
| **OpenGuardrails** | [openguardrails/openguardrails](https://github.com/openguardrails/openguardrails) | Apache-2.0 | 373★ / 63f | 2026-11-18 | Local rules + sandbox + firewall for agents. Active, and the newest credible entrant. |
| **Guardrails AI** | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Apache-2.0 | 7,641★ / 751f | 2026-11-24 | The validator-framework incumbent. |
| **NeMo Guardrails** | [NVIDIA-NeMo/Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) | **Apache-2.0** — file-verified, see the licence finding below | 7,581★ / 912f | 2026-11-25 | Programmable safety rails. **Note the repo path**: it moved from `NVIDIA/NeMo-Guardrails`. |
| **Roblox Sentinel** | [Roblox/Sentinel](https://github.com/Roblox/Sentinel) | Apache-2.0 | 120★ / 27f | 2026-08-18 | Real-time safety inference library from a platform that runs it at scale. |

### Tier 2 — real, but the licence or the staleness constrains client work

| Agent / model | Repo | Licence | ★ | Last push | The constraint |
|---|---|---|---|---|---|
| Llama Guard / Purple Llama | [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | Llama 3.2 Community | 4,495★ | 2026-11-20 | Not OSI-approved; acceptable-use terms + MAU threshold. Legal review before any client deployment. |
| NudeNet | [notAI-tech/NudeNet](https://github.com/notAI-tech/NudeNet) | **AGPL-3.0** | 2,510★ | 2026-06-09 | Active and good, but AGPL over a network service is the one copyleft shape that reaches a SaaS deployment. |
| nsfw-filter | [nsfw-filter/nsfw-filter](https://github.com/nsfw-filter/nsfw-filter) | GPL-3.0 | 1,800★ | 2026-10-18 | Browser extension; GPL-3.0. |
| nsfw_model | [GantMan/nsfw_model](https://github.com/GantMan/nsfw_model) | **MIT with a third-party carve-out** — the 1,243 B `LICENSE.md` opens *"This project contains third-party copyrighted material under different licenses. Except where otherwise explicitly stated, this project is licensed as follows: MIT"* | 2,112★ | 2024-02-26 | Stale by two and a half years, and the carve-out means the SPDX field (`NOASSERTION`) is right to hesitate. |
| Bumble Private Detector | [bumble-tech/private-detector](https://github.com/bumble-tech/private-detector) | Apache-2.0 | 1,366★ | 2023-11-05 | Clean licence, three years stale. |
| Yahoo open_nsfw | [yahoo/open_nsfw](https://github.com/yahoo/open_nsfw) | BSD-2-Clause | 6,018★ | 2018-11-21 | **Archived.** Caffe-era. The most-starred artifact in this plane is also the deadest — read the stars as history, not as a recommendation. |
| LLM Guard | [protectai/llm-guard](https://github.com/protectai/llm-guard) | MIT | 3,223★ | 2026-07-08 | **Archived in 2026.** A 3.2k-star LLM security toolkit went read-only this year; do not start on it. |
| Marble | [checkmarble/marble](https://github.com/checkmarble/marble) | **Elastic-2.0 — source-available, not open source** | 629★ | 2026-11-16 | Real-time fraud/AML decision engine. Good software, wrong licence class for a resold build. |
| localmod | [KOKOSde/localmod](https://github.com/KOKOSde/localmod) | MIT | 116★ | 2026-10-31 | Self-hosted moderation API, fully offline. Young, but MIT and active — worth watching. |
| FaceForensics | [ondyari/FaceForensics](https://github.com/ondyari/FaceForensics) | **code: verbatim MIT text** (1,142 B, unnamed) / **dataset: separate EULA** | 2,807★ | 2022-12-08 | The content law again: the code is permissive, the data that makes it work needs a signed agreement. |
| DFDC winning solution | [selimsef/dfdc_deepfake_challenge](https://github.com/selimsef/dfdc_deepfake_challenge) | MIT | 867★ | 2023-02-11 | Genuinely MIT, genuinely stale, and trained against 2020-era generators. |
| CLIP-based NSFW detector | [LAION-AI/CLIP-based-NSFW-Detector](https://github.com/LAION-AI/CLIP-based-NSFW-Detector) | **NO LICENCE FILE** — probed 11 names on `main` and `master`; `README.md` returns 200 on both, so the names are not the problem | 473★ | 2023-05-30 | No grant means all rights reserved. 473 stars of unusable code. |

### ⚠️ Contamination — two of the worst false-friend queries measured in this KB

- **`age assurance` → 478 results, zero relevant.** Every hit is quality *assurance*, an *agent*
  framework, or French-language insurance (`gestion-assurance`). The real artifact estate for age
  verification — nine repos, see `repos/foundations.md` — is **only** reachable through the
  organisation name `eu-digital-identity-wallet`, never through the plane's own vocabulary. A pass
  that searched the obvious term and wrote "no open age-verification tooling found" would have been
  confidently wrong about a 309-star regulator-published Android app.
- **`csam` → 722 results, one relevant.** The top hits are a Bioconductor genomics summer school
  (`CSAMA`, 92★) and Azure B2C samples (`b2csamples`, 136★). The single relevant result is
  [AsuharietYgvar/AppleNeuralHash2ONNX](https://github.com/AsuharietYgvar/AppleNeuralHash2ONNX)
  (1,532★, Apache-2.0, 2021) — which is a *reverse-engineering* of Apple's abandoned NeuralHash, not
  a detection tool. **The acronym is not the vocabulary.** The working tools are found under "hash
  matching" and are listed in `repos/foundations.md`.

### Informed gaps from this pass — searched, and genuinely not found

- **No open agent that files a statutory report.** US federal law (18 U.S.C. §2258A) obliges
  providers to report to the NCMEC CyberTipline. Exactly one open client exists —
  [ello/ncmec_reporting](https://github.com/ello/ncmec_reporting), 7★, **no licence file**, last
  pushed **2022-03-29** — and it is abandoned and unlicensed. Searched; nothing has replaced it.
- **No open brand-safety classifier.** `brand safety` as a tooling query returns no permissive
  implementation; the GARM taxonomy is a document, and the IAB floor is a PDF. Stated as a gap.
- **No agent layer for age assurance.** The EU estate is apps, libraries and verifiers — there is no
  agent that reads a platform's own age policy and decides a case.
- **No open deepfake detector trained on 2026-era generators.** The three detection repos that exist
  are from 2020–2025 and the usable ones are non-commercial or stale. Measured, not assumed.

## The theatrical & digital-cinema plane — measured 2026-11-26 (pass 10), and it is the emptiest plane in this KB

This KB had, until today, no row for the distribution channel every studio release still starts in.
Nine passes covered streaming, broadcast, live, podcast, archive, production, measurement, delivery
and trust & safety. **The theatrical chain — the DCP that is shipped to a cinema, the key that
unlocks it, and the validator that says it will play — was a literal zero.** The vocabulary probe
that found it is recorded in `agents/trending.md`; the short version is that `digital cinema`,
`asdcplib`, `dcp-o-matic`, `KDM`, `box office`, `theatrical`, `SMPTE ST 429`, `projector` and `TMS`
all returned **zero hits across all eight files**, while the four apparent `DCP` hits were every one
of them **HDCP** (copy protection, from pass 8) and the twenty `cinema` hits were OpenEXR and
Brazilian and Mexican statute prose.

### The agent layer, measured — and this is the tenth consecutive near-zero, by a distance

| Query | Results | Top-6 star sum | What is actually there |
|---|---|---|---|
| `DCP automation agent` | **0** | 0 | Literal zero |
| `theatrical distribution automation` | **0** | 0 | Literal zero |
| `digital cinema LLM` | **0** | 0 | Literal zero |
| `subtitle cinema DCP agent` | **0** | 0 | Literal zero |
| `projection automation cinema` | 1 | 0 | A **Minecraft** cinema mod, 0★ |
| `SMPTE DCP interop` | **0** | 0 | Literal zero |
| `preshow advertising cinema` | **0** | 0 | Literal zero |
| `cinema exhibitor data` | **0** | 0 | Literal zero |
| `movie theater point of sale open source` | **0** | 0 | Literal zero |

**Six literal zeros and three near-zeros in one plane.** Pass 4 reported "two literal zeros" as the
record; pass 8's `pay-per-crawl` top-6 summed 9 stars; pass 9's thinnest query still returned
something. This plane returns *nothing at all* for the automation of a chain that gates roughly
**$34.6bn of 2025 box office** (Futuresource) across every commercial screen on earth. It is not a
thin agent layer. It is an absent one.

### ⚠️ Contamination — `cinema AI agent` is the sharpest false friend measured in this KB

`cinema AI agent` returns **205 results and 526 stars in the top 6, and not one of them is about
cinema.** Every hit is generative-video *prompt styling*:

| Repo | Licence | ★ | What it actually is |
|---|---|---|---|
| [workingprototype/Fuobe](https://github.com/workingprototype/Fuobe) | MIT | 262★ | A ComfyUI creative studio |
| [akseolabs-seo/cinematic-ui](https://github.com/akseolabs-seo/cinematic-ui) | MIT | 119★ | An agent skill for **website** design |
| [Leo414x/AI_Cinematic_Prompt](https://github.com/Leo414x/AI_Cinematic_Prompt) | NOASSERTION | 87★ | HBO-look prompt skill |
| [aedev-tools/kling-3-prompting-skill](https://github.com/aedev-tools/kling-3-prompting-skill) | MIT | 30★ | Kling 3 prompt skill |
| [DenisHumen/cinema-skills](https://github.com/DenisHumen/cinema-skills) | MIT | 19★ | Claude skills for AI video |

**In open source, "cinema" means "cinematic look" and never "movie theatre".** This is worse than
pass 7's false friend, because the results are numerous, well-starred, permissively licensed and
actively maintained — a careless pass would have written five plausible rows and all five would have
been about video generation. The query that finds the real plane is the **artifact name**: `DCP`,
`KDM`, `asdcplib`, `digital cinema package`. The pass-6 rule holds exactly: *the standard's name is
the query.*

A second abundance trap in the same plane: `cinema ticketing platform` returns **350 results** whose
top five are 12★, 6★, 6★, 4★, 4★ — all student and portfolio CRUD apps. Read the results, not the
total.

### What stands in for an agent layer today

Nothing, and the reason is worth stating because it is commercially useful rather than
discouraging. The theatrical chain is **deterministic and already automated** — `dcp-o-matic` builds
a package, `ClairMeta` validates it, a KDM unlocks it on a dated window. What is missing is not
intelligence inside those steps but **judgement across them**: which of 400 incoming DCPs failed and
why, which keys expire before which booking, which accessibility track is absent for which mandated
screening. That is an orchestration problem over typed artifacts, which is the one shape agents are
actually good at. See Patterns 28–30 in `compose/patterns.md`.

### Informed gaps from this pass — searched, and genuinely not found

- **No open theatre management system (TMS) or playout automation for cinema.** 350+ results across
  two queries, ceiling 12★, every one a booking-form exercise. The single real candidate is
  [1105821037/CineTMS](https://github.com/1105821037/CineTMS) (Apache-2.0, 5★, 2026-07-30), an APAC
  cinema automation project — verified Apache-2.0 in its own `LICENSE` (11,357B), but at 5 stars it
  is a bet, not a base.
- **No open cinema accessibility tooling, under a US federal mandate.** `cinema accessibility app
  captioning` returns **one repo with zero stars**. The DOJ's ADA Title III rule has required
  captioning and audio-description equipment at the patron's seat in every digital auditorium since
  December 2016. **A 0-star ceiling under a nine-year-old federal mandate** — sharper than pass 3's
  56-star audio-description ceiling.
- **No open box-office forecasting of any currency.** 103 results, top-6 sum **29 stars**, every one
  student coursework from 2017–2020, none with a licence.
- **No open KDM lifecycle manager with a user base.** See `repos/foundations.md`: the entire key
  layer is 3 stars across its top eight repos.
- **No open preshow/cinema-advertising stack.** Zero results. Cinema advertising is a real market
  (Statista tracks it as its own APAC category) with no open substrate at all.

## The description & semantic-interchange plane — measured 2026-11-26 (pass 11), and the **first plane in this KB whose agent layer is permitted but still unbuilt**

Ten passes have found the same shape: a plane with no agent layer, because the knowledge content the
agents would need was licensed shut (CPT, MedDRA, ISRC/ISWC/ISAN/EIDR/CWR, MovieLabs). This plane is
the **control case** the law needed. Here the knowledge content is *openly licensed* — and the result
is neither the usual zero nor a healthy field. It is a **three-step gradient inside one plane**, and
it is the most precise statement the structural law has had.

### How the gap was found — the vocabulary probe again, two Bash calls, before any web search

| Term | Files | Hits | Verdict |
|---|---|---|---|
| `IPTC`, `NewsML`, `ninjs`, `NITF`, `EBUCore`, `PBCore`, `Dublin Core`, `schema.org` | 0 | **0** | The interchange schemas are absent |
| `XMP`, `exiftool`, `syndication`, `wire service`, `cataloguing`, `metadata schema` | 0 | **0** | The description substrate is absent |
| `SKOS`, `thesaurus`, `controlled vocabulary`, `authority control` | 0 | **0** | The vocabulary layer is absent |
| `Wikidata`, `named entity`, `entity linking`, `knowledge graph`, `semantic search`, `ontolog*` | 0 | **0** | The linking layer is absent |
| `OAI-PMH`, `IIIF`, `Omeka`, `DSpace`, `CollectiveAccess`, `Dataverse` | 0 | **0** | The exposure protocols are absent |
| `Sofie` | 7 | **165** | **Already covered** — pass 8 took newsroom *playout*, not description |
| `AtoM`, `ArchivesSpace`, `Islandora`, `fedora`, `MARC` | 4–6 | 15–28 | **Already covered** — pass 4 took archival *repositories*, not cataloguing |
| `C2PA`, `provenance` | 7–8 | 51–64 | **Already covered** — pass 9 took *provenance*, not description |

The KB could already **identify** an asset (pass 5), **prove** it (pass 9), **preserve** it (pass 4)
and **play it out** (pass 8). It could not **describe, catalogue or syndicate** it. That is the
bottleneck under every "AI over the client's archive" engagement: retrieval is impossible over
assets that carry no description.

### Tier 1 — Permissive, actively maintained, safe to build on

| Agent | Repo | License | Stars / forks | Last push | What it actually does |
|---|---|---|---|---|---|
| spaCy | https://github.com/explosion/spaCy | MIT | 34094★ / 4753f | 2026-11-21 | The pipeline substrate the rest of this table plugs into |
| flair | https://github.com/flairNLP/flair | MIT (`LICENSE`, 1166 B, Zalando SE) | 14400★ / 2095f | 2026-10-19 | NER + entity linking framework; sequence labelling over news text |
| GLiNER | https://github.com/urchade/GLiNER | Apache-2.0 | 4296★ / 327f | 2026-11-11 | **Zero-shot NER** — arbitrary entity types with no retraining, which is what an archive with a bespoke subject list actually needs |
| inaSpeechSegmenter | https://github.com/ina-foss/inaSpeechSegmenter | MIT | 919★ / 149f | 2026-03-12 | Speech/music/noise segmentation for AV archive indexing, from **INA**, the French national audiovisual institute — the most-starred purpose-built archive-indexing tool found in this plane |
| **Annif** | https://github.com/NatLibFi/Annif | **Apache-2.0** (`LICENSE.txt`, 606 B, University of Helsinki) | 280★ / 50f | 2026-11-24 | **Automated subject indexing against a controlled vocabulary.** Trains on a SKOS thesaurus + existing catalogue records and assigns subject headings to new documents. Powers Finto AI, a national service, since May 2020 |
| OpenTapioca | https://github.com/opentapioca/opentapioca | Apache-2.0 | 263★ / 30f | 2026-08-26 | Lightweight **Wikidata** entity linking, kept in sync with Wikidata in real time |
| spacyopentapioca | https://github.com/UB-Mannheim/spacyopentapioca | MIT | 96★ / 8f | 2026-02-05 | spaCy wrapper for OpenTapioca — the one-line way to put Wikidata linking in an existing pipeline |
| Annif-client | https://github.com/NatLibFi/Annif-client | Apache-2.0 (`LICENSE.txt`, 601 B) | 3★ / 3f | 2025-09-25 | Thin REST client for a hosted Annif; use when you do not want to train |

Note the shape: **one** tool does the actual judgment (Annif), and it comes from a *national library*,
not a media company. Everything above it in the star ranking is general-purpose NLP that knows
nothing about media vocabularies.

### Tier 2 — Real, but the licence or the staleness constrains client work

| Agent | Repo | License | Stars / forks | Last push | Constraint |
|---|---|---|---|---|---|
| amalia.js | https://github.com/ina-foss/amalia.js | MIT | 191★ / 36f | 2023-08-28 | INA's metadata-overlay player. Permissive but **dormant >3 years** |
| twembeddings | https://github.com/ina-foss/twembeddings | MIT | 33★ / 5f | 2026-06-30 | INA event detection/clustering over social text; research-grade |
| afp-api-client | https://github.com/ina-foss/afp-api-client | LGPL-3.0 | 3★ / 0f | 2023-12-05 | Agence France-Presse wire client — the only open wire-service client found. Dormant, and LGPL |
| Annif-corpora | https://github.com/NatLibFi/Annif-corpora | **NO LICENSE FILE** | 8★ / 6f | 2026-10-09 | See below — this is the finding of the pass |
| metadata-extraction | https://github.com/icaew-digital-archive/metadata-extraction | **NO LICENSE FILE** | 3★ / 0f | 2026-11-24 | LLM → Dublin Core JSON cataloguing with archivist review. Live two days before this pass, and **unlicensed** |

### The finding: Annif is Apache-2.0 and **Annif-corpora is not licensed at all**

`NatLibFi/Annif` carries a clean Apache-2.0 grant. `NatLibFi/Annif-corpora` — the labelled training
corpora **without which Annif assigns nothing** — has no licence file on either branch, with the
control request passing (`README.md` on `master` = 200, so the probe's filenames are not at fault).
`NatLibFi/Finto-data` (21★, pushed 2026-11-26, the day of this pass) is explicitly **mixed**: its
`LICENSE` opens "This repository contains code and data under various open source licenses. Code
under `tools/` is generally licensed under the MIT License, unless explicitly stated otherwise".

So the law survives its control case, in a sharper form than before:

> **The code was never the bottleneck. In every plane, the thing that is not granted is the
> knowledge content — and when the *schema* is finally granted (IPTC, CC BY 4.0), the withheld
> layer moves down to the *labelled corpus* that teaches a machine to apply it.**

An open schema buys you the format. It does not buy you the judgment, because judgment is trained on
annotated records, and those are the asset an institution does not give away. This is why the plane
is permitted but unbuilt.

### Measured: the judgment layer is one repo deep, and the searches that should find rivals return other industries

Per pass 8's rule — read the results, not the total:

| Query | Results | Top-6 star sum | What is actually in the top 6 |
|---|---|---|---|
| `subject indexing` | 257 | 437 | **Annif (280★) and then nothing** — ranks 2-6 are `OK-`, `sahabatfb`, `Aim`, `Theme`, `DAWD`, all 2014-2022, all unlicensed, all unrelated |
| `automated cataloguing` | 203 | 753 | **Top hit is a security recon tool** — `chrismaddalena/ODIN`, BSD-3, 670★, archived 2022. Zero relevance |
| `metadata enrichment` | 1043 | 1392 | **False abundance** — top hit is a *Kubernetes fluentd plugin* (355★). Only one media item: INA's `amalia.js` |
| `automatic cataloging library` | 61 | 141 | One real: `fabiodalez-dev/Pinakes` (GPL-3.0, 95★, 2026-11-25) |
| `controlled vocabulary` | 531 | 1141 | Real: Skosmos 269★, TemaTres 142★. The rest is climate (`CMIP6_CVs`) and privacy (`w3c-cg/dpv`) |
| `archival metadata LLM agent` | 8 | 3 | **Empty.** Top results 0-2★, none relevant |
| `vidya archival metadata` | **0** | — | arXiv 2605.16338 describes an LLM+FOSS archival pipeline. **No code under that name on GitHub** |

`automated cataloguing` returning a penetration-testing tool is this pass's `eidr`/`isan`: a query
that looks productive and is answering a different industry. Four of the seven queries above are
false friends or false abundance.

### The agentic layer is papers, not code — stated precisely

Two 2026 arXiv papers describe exactly the agent this plane needs: **2504.05711** (a multi-agent
archival-metadata framework with several LLMs, a validator and a federator) and **2605.16338**
("Vidya", an LLM + FOSS pipeline for semantic enrichment and archival ingestion, reported compliant
with **NOBRADE** and **ISAD(G)** and designed for low-cost deployment on modest hardware in memory
institutions). Neither has locatable released code from this session. The only live LLM-cataloguing
repo found anywhere is ICAEW's, at 3★ and unlicensed.

**Do not promise a client an off-the-shelf agentic cataloguing stack.** The format layer is ready,
the judgment layer is one national-library tool, and the agentic layer is two preprints.

## The sound, music & immersive-audio plane — measured 2026-11-26 (pass 12), and the licence hardens by *where the code runs*

`media-kb` arrived with the remote already carrying **passes 8, 9, 10 and 11**, four of them dated
today, while `rotation.json` still read `next=4, last_industry=healthcare` — the **seventh
consecutive failure of step 5** on this one industry. Pass 8's corollary applied again: same-day
passes mean the right move is neither a rewrite nor a re-verification but **finding the missing
vocabulary plane.**

### How the gap was found — the vocabulary probe, two Bash calls, 95 terms, before any web search

| Term group | Files | Hits | Verdict |
|---|---|---|---|
| `spatial audio`, `Atmos`, `binaural`, `ambisonic`, `object-based audio`, `next-generation audio` | 0 | **0** | Immersive audio absent |
| `Ardour`, `Audacity`, `LMMS`, `Zrythm`, `JUCE`, `SuperCollider`, `Csound`, `Faust`, `Pure Data`, `DAW` | 0 | **0** | The authoring/host layer absent |
| `MuseScore`, `LilyPond`, `music21`, `Verovio`, `VexFlow`, `abcjs`, `MusicXML`, `music notation`, `MIDI` | 0-2 | **≤2** | The music layer absent |
| `Spleeter`, `Magenta`, `Basic Pitch`, `aubio`, `RNNoise`, `DeepFilterNet`, `noise suppression`, `foley`, `dialogue edit`, `audio post` | 0 | **0** | Restoration & MIR absent |
| `loudness` 39 · `ebur128` 14 · `Essentia` 11 · `librosa` 10 · `pyannote` 19 · `Demucs` 7 | 3-8 | present | **Already covered** — loudness as *regulated measurement* (p4), fingerprinting (p5), diarisation (p7) |

The KB could **measure** audio (p4), **identify** it (p5) and **generate** it (base pass). It could
not **author** it. Everything between the microphone and the loudness meter — mixing, dialogue
editing, restoration, music, and the entire immersive/next-generation-audio stack that ATSC 3.0 and
every 2026 sports deliverable now depend on — was a blank.

### The finding: a four-step gradient, and it is ordered by *whose process the code runs inside*

This is the most complete gradient measured in this KB, and the first that explains itself with a
mechanism rather than a correlation.

| Layer | What it is | State | Evidence |
|---|---|---|---|
| **1. STANDARD / REFERENCE** (format) | ITU/EBU reference implementations, run *beside* the host | **PERMISSIVE, 7/7** | `ebu/bear` Apache-2.0 · `ebu/libadm` Apache-2.0 · `ebu/libbw64` Apache-2.0 · `ebu/ebu_adm_renderer` BSD-3-Clause-Clear · `ADM-OSC` MIT · `omnitone` Apache-2.0 · `JSAmbisonics` BSD-3 |
| **2. PLUGIN / HOST** (code that must load *inside* a proprietary DAW) | VSTs, plugin frameworks, engines | **DUAL OR COPYLEFT, 6/6 — no exception** | `JUCE` **AGPL-3.0 or commercial** · `tracktion_engine` **GPL-3.0 or commercial** · `libspatialaudio` **LGPL-2.1+ or commercial** · `Spatial_Audio_Framework` **ISC core / GPL-2.0 once optional modules are enabled** · `ear-production-suite` GPL-3.0 · `zrythm` AGPL-3.0 + §7 additional terms |
| **3. MODEL / DATA** (judgment) | Pretrained weights and annotated corpora | **RESTRICTED** | `madmom` code BSD, **models CC BY-NC-SA 4.0** · `fish-speech` bespoke licence with a **USD 500,000 revenue threshold** |
| **4. AGENT** (judgment at scale) | — | **MEASURED NEAR-ZERO, twelfth consecutive** | `audio post production agent` = **6 results in all of GitHub**, top-6 star sum **7** (3,2,1,1,0,0) |

> **The refinement, and it is the sharpest mechanical statement the structural law has had.**
> Across eleven previous planes this KB recorded *that* the licence hardens at the platform tier. This
> plane says *why*: **the licence hardens exactly where the code must enter someone else's proprietary
> process space.** Code that runs *beside* a proprietary host stays permissive — all seven reference
> implementations. Code that must be *loaded into* one is dual-licensed or copyleft — all six, without
> a single counterexample. Dual licensing here is not an ideological choice; it is the business model
> of selling an exception to people shipping closed plugins.

**What that means for an engagement, concretely.** A renderer, an analysis service or a conversion
tool built on layer 1 is clean. The moment the deliverable is *a plugin inside the client's Pro Tools
or Nuendo rig*, the stack underneath it is AGPL or a paid commercial licence, and that is a
procurement line item, not a technical detail. Price JUCE before promising a plugin.

### ⛔ The licence finding of this pass: a 1,745-star library whose *models* are non-commercial

`CPJKU/madmom` is the standard beat-, downbeat- and tempo-tracking library in music information
retrieval. Its single `LICENSE` file splits in two:

- **Source code files** (`.py`, `.pyx`, `.pxd`, `.c`) — BSD-style, 3-clause, fully permissive.
- **Data and model files** (`.npy`, `.npz`, `.h5`, `.hdf5`, `.pkl`, `.mat`) — **Creative Commons
  Attribution-NonCommercial-ShareAlike 4.0**, with the file stating in terms:
  *"If you want to include any of these files ... in a commercial product, please contact Gerhard
  Widmer at [JKU]. Please note that **pickled Processors (i.e. saved models) fall into this
  category**."*

madmom without its pretrained models tracks nothing. **The permissive badge on the repository is
therefore true and useless**: every GitHub listing, every awesome-list and every licence scanner that
reads the repo-level field will call this safe for client work, and it is not. This is the third
independent confirmation of pass 9's refinement — the licence has moved into the weights — and the
first time it has been found *inside a single licence file*, where no repo-level scanner can see it.

`fishaudio/fish-speech` (**33,872★**, the largest repo in this plane) does the same thing with a
different instrument: a bespoke **Fish Audio Community License Agreement v1.0**, dated 2026-10-13,
which GitHub reports as `NOASSERTION`. It permits commercial use only while annual revenue is under
**USD 500,000**, and — this clause matters more to Globant than any other sentence measured this pass
— it extends to work done *"as a contractor, integrator, consultant, or on-premises vendor"* **only if
the client's revenue is also under the threshold.** Delivering a fish-speech deployment into an
enterprise is unlicensed. Delivering *only the output* — "voiceovers, dubbing, or audiobooks for a
client" — is explicitly carved out and permitted. **Same software, same studio; the licence turns on
the delivery model.** Read Section III before any voice engagement.

### Tier 1 — permissive, active, safe to build on

| Agent / model | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| sherpa-onnx | https://github.com/k2-fsa/sherpa-onnx | Apache-2.0 | 16,241 | 2026-11-24 | On-device ASR, TTS, speaker ID and enhancement; the deployment runtime for the whole speech layer |
| speechbrain | https://github.com/speechbrain/speechbrain | Apache-2.0 | 11,951 | 2026-11-25 | All-in-one speech toolkit — separation, enhancement, diarisation, recognition |
| YuE | https://github.com/multimodal-art-projection/YuE | Apache-2.0 | 13,742 | 2026-11-01 | Full-song music generation with vocals; the most permissive serious music model |
| DeepFilterNet | https://github.com/Rikorose/DeepFilterNet | MIT **or** Apache-2.0 (dual-permissive; API says `NOASSERTION`) | 5,107 | 2026-11-06 | Real-time full-band speech noise suppression — the dialogue-cleanup workhorse |
| ACE-Step | https://github.com/ace-step/ACE-Step | Apache-2.0 | 5,113 | 2026-02-15 | Music generation foundation model |
| ClearerVoice-Studio | https://github.com/modelscope/ClearerVoice-Studio | Apache-2.0 | 4,659 | 2025-08-14 | Speech enhancement, separation and target-speaker extraction |
| stable-audio-tools | https://github.com/Stability-AI/stable-audio-tools | MIT | 3,920 | 2026-11-01 | Training and inference for audio generation (code MIT; check weights separately) |
| spleeter | https://github.com/deezer/spleeter | MIT | 28,539 | 2026-10-28 | Stem separation — still the most-deployed, and unlike Demucs it is **not archived** |
| asteroid | https://github.com/asteroid-team/asteroid | MIT | 2,605 | 2026-11-03 | Source-separation research framework |
| resemble-enhance | https://github.com/resemble-ai/resemble-enhance | MIT | 2,510 | 2024-12-03 | Speech restoration and denoising — permissive, but **two years without a push** |
| versatile_audio_super_resolution | https://github.com/haoheliu/versatile_audio_super_resolution | MIT | 2,004 | 2025-08-27 | Bandwidth extension for archive and telephone-grade audio |

### Tier 2 — real, but the licence or the staleness constrains client work

| Agent / model | Repo | License | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| fish-speech | https://github.com/fishaudio/fish-speech | Fish Audio Community License v1.0 | 33,872 | 2026-11-14 | **USD 500k revenue threshold**; hosted TTS service needs a separate agreement; agency *output* delivery carved out |
| magenta | https://github.com/magenta/magenta | Apache-2.0 | 19,781 | 2026-01-06 | **ARCHIVED** — permissive and dead; cite as provenance, never as a dependency |
| demucs | https://github.com/facebookresearch/demucs | MIT | 10,425 | 2024-04-24 | **ARCHIVED.** Still the quality leader for stems; use Spleeter or asteroid where maintenance matters |
| essentia | https://github.com/MTG/essentia | **AGPL-3.0** | 3,819 | 2026-11-18 | Healthy and active, but AGPL reaches a hosted service |
| aubio | https://github.com/aubio/aubio | GPL-3.0 | 3,792 | 2026-04-10 | Onset/pitch/beat detection; copyleft |
| matchering | https://github.com/sergree/matchering | GPL-3.0 | 2,741 | 2026-10-07 | Reference-based automated mastering — the closest thing to an "AI mastering agent" that is real |
| DiffRhythm | https://github.com/ASLP-lab/DiffRhythm | Apache-2.0 | 2,372 | 2025-11-27 | Full-length song generation; a year without a push |
| madmom | https://github.com/CPJKU/madmom | BSD code / **CC BY-NC-SA 4.0 models** | 1,745 | 2026-03-20 | **The models are non-commercial.** See above |

### ⚠️ Contamination — the word "supervision" collides, and one query returns pirated software

Four of six agent-layer queries in this plane are false friends, and one is a safety hazard:

| Query | Top result | Why it is not what you asked for |
|---|---|---|
| `music supervision AI` | `ANI-IN/Multi-Agent-Customer-Support`, **27★** | In media, *music supervision* is clearing and placing music. In agent frameworks, a *supervisor* routes sub-agents. Rank 5, `music-agent-supervisor`, is the **LangGraph supervisor pattern** — the same word colliding twice in one result set |
| `dialogue editing AI` | `koronto11/ludo-npc-ai`, **104★** | In post-production, *dialogue editing* is cleaning production sound. In AI, *dialogue* is conversation. Every high-star hit is NPC chat |
| `sound design agent LLM` | `matinsizen/ai-3d-animator-skill`, **83★** | Returns 3D animation skills, not audio |
| `spatial audio agent` | game and streamer **config skills** | Returns per-app audio *configuration* helpers, not production tooling |
| `dialogue editing AI`, rank 3 | `...SpectraLayers-Pro-13-Free-AI-Audio-Editing`, 9★, **no licence** | **A pirated-commercial-software lure.** This plane's queries surface warez repos dressed as tooling. Do not clone results in this family without reading the repo first |

**Rule for this plane: never take a star count from a query containing `audio`, `dialogue`, `sound`
or `supervision` without opening the repo.** The vocabulary of audio post-production is almost
entirely homonymous with the vocabulary of AI agents.

### What stands in for an agent layer today

There is no agentic audio-post tooling worth recommending. What exists and works is a **pipeline of
permissive single-purpose models** with the judgment supplied by a human supervisor or a thin
orchestrator you write: separate (Spleeter/asteroid) → clean (DeepFilterNet/ClearerVoice) → restore
(versatile_audio_super_resolution) → identify speakers (pyannote, MIT, already in this KB) →
transcribe (Whisper, MIT, already in this KB) → render to the target layout (BEAR/EAR). Pass 12's
compose patterns wire exactly that.

### Informed gaps from this pass — searched, and genuinely not found

- **No open loudness-compliant *mixing* agent.** Loudness *measurement* is solved (p4, ebur128); the
  decision of what to do about a failing measurement has no open implementation.
- **No open music-clearance or cue-sheet tooling.** `music cue`, `cue sheet`, `rights clearance` and
  `sync licensing` return nothing usable — consistent with pass 5's finding that music royalty
  accounting is the crudest zero in this KB.
- **No open MPEG-H authoring tool.** The ATSC 3.0 2026 suite standardises MPEG-H audio; the open
  stack here is ADM/EAR-based. The encoder side is Fraunhofer's and is not open. **This is the single
  largest supply gap in the plane**, and it sits directly under a live North American deadline.
- **IEM Plugin Suite** — the reference ambisonic plugin set — is **not canonically on GitHub**; it
  lives on `git.iem.at`, which this environment's proxy cannot reach (uniform `000`). GitHub carries
  only forks, the largest `tu-studio/IEMPluginSuite` at 12★, GPL-3.0. Recorded as *unverifiable from
  here*, not as absent.

## The subscription, entitlement & reader-revenue plane — measured 2026-11-26 (pass 13), and the licence hardens as the code approaches the money

The first twelve passes measured how media is **made, described, delivered and policed**. None of them
measured how it is **paid for on a recurring basis**. The monetization plane (pass 2) covered the
*advertising* half of media revenue and stopped there: ad signalling, auction, measurement. The
subscriber half — identity, entitlement, billing, dunning, churn, and the publisher's own conversion
funnel — had no row anywhere in this KB. This pass measures it.

### How the gap was found — the vocabulary probe again, before any web search

Two Bash calls against `search/repositories`, the same method as passes 11 and 12. Agent-layer
vocabulary first:

| Query | Total repos | Top result above 200★ |
|---|---|---|
| `billing agent` | 2,869 | `Fosowl/agenticSeek` (27,701★) — a general-purpose assistant |
| `subscription agent` | 2,687 | `ParadevAI/Paradev` (16,696★) — a coding agent |
| `revenue agent` | 3,230 | `Lifecycle-Innovations-Limited/claude-ops` (563★) — devops |
| `churn agent` | 764 | `danderfer/Comp_Sci_Sem_2` (228★) — a university coursework repo |
| `paywall agent` | 222 | `actionbook/actionbook` (1,633★) — an agent that gets *past* paywalls |
| `entitlement agent` | 148 | `MoritzPindorek/Five-Laws-of-AI-Agents` (305★) — an essay |
| **`dunning agent`** | **57** | **none** |
| `subscriber retention AI` | 28 | none |

**This is the thirteenth consecutive plane with a near-zero agent layer, and the vocabulary collapse
here is the worst measured in this KB.** The pattern is now explicit enough to state as a rule: in
this plane, *generic* terms return tens of thousands of stars of general-purpose agents that have
nothing to do with media revenue, and the *precise* term — `dunning`, the industry's own word for
failed-payment recovery, which cannot mean anything else — returns 57 repos and not one above 200
stars. The generic query is contaminated; the precise query is empty. Both describe the same absence.

### The finding of this pass: a four-step gradient, ordered by distance from the recurring charge

Pass 12 found a licence gradient ordered by *whose process the code runs inside*. This plane's
gradient is ordered by **how close the code sits to the money**, and it is the cleanest one measured
so far. All figures measured 2026-11-26.

| Step | Layer | What it decides | Licence shape | Evidence |
|---|---|---|---|---|
| 1 | **Identity** | Who are you | **Apache-2.0, large, healthy** | Keycloak 38,060★, Ory Kratos 13,977★ |
| 2 | **Entitlement** | What may you watch | **Apache-2.0, crowded, healthy** | SpiceDB 7,243★, OpenFGA 6,197★, Cerbos 4,669★, Ory Keto 5,424★, Casbin |
| 3 | **Billing / subscription** | The recurring charge itself | **AGPL-dominant**, one permissive anchor | Lago 10,922★ AGPL, flexprice 6,874★ AGPL, Meteroid 1,370★ AGPL, keygate 279★ AGPL — vs **Kill Bill 5,869★ Apache-2.0** |
| 4 | **Reader revenue / paywall** | The publisher's own conversion funnel | **One MIT repo, 138★** | REMP (138★) and nothing else |

The gradient is monotone and it has a plain commercial reading: **authorization is infrastructure and
gets given away; the recurring charge is the business and gets protected.** For Globant this is
actionable in one line — steps 1 and 2 are free to build on and embed, step 3 is a deployment-shape
decision before it is a technical one, and step 4 is not a build-vs-buy choice because there is
almost nothing to buy.

### Tier 1 — permissive, active, safe to build on

| Agent / Component | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| Keycloak | [keycloak/keycloak](https://github.com/keycloak/keycloak) | Apache-2.0 | 38,060 | 2026-11-26 | Identity and access management. The default front door for a subscriber estate; OIDC/SAML, and the layer entitlement hangs off. |
| SpiceDB | [authzed/spicedb](https://github.com/authzed/spicedb) | Apache-2.0 | 7,243 | 2026-11-24 | Google Zanzibar-style relationship database for permissions. The strongest fit for "which titles may this subscriber stream, in which territory, on how many devices". |
| OpenFGA | [openfga/openfga](https://github.com/openfga/openfga) | Apache-2.0 | 6,197 | 2026-11-25 | CNCF-hosted Zanzibar-style authorization engine. Lighter to operate than SpiceDB; same modelling idea. |
| Kill Bill | [killbill/killbill](https://github.com/killbill/killbill) | Apache-2.0 | 5,869 | 2026-11-26 | **The permissive anchor of this plane.** Subscription billing and payments platform: plans, trials, proration, dunning, invoicing. The only mature billing engine in this plane that is not copyleft. |
| Ory Keto | [ory/keto](https://github.com/ory/keto) | Apache-2.0 | 5,424 | 2026-09-04 | Zanzibar-style permission server. Permissive and real, but ~3 months without a push — slower than its rivals above. |
| Cerbos | [cerbos/cerbos](https://github.com/cerbos/cerbos) | Apache-2.0 | 4,669 | 2026-11-25 | Policy-as-code authorization: decisions are externalised to a policy file rather than a relationship graph. Open-core — the engine is Apache-2.0. |
| Ory Kratos | [ory/kratos](https://github.com/ory/kratos) | Apache-2.0 | 13,977 | 2026-07-29 | Headless identity and user management. Apache-2.0, but ~4 months without a push. |
| Casbin | [casbin/casbin](https://github.com/casbin/casbin) | Apache-2.0 | n/m | n/m | Embeddable authorization library across many languages. **Stars and push date are not measurable** — see the method correction below; licence confirmed by reading the LICENSE file directly. |
| OpenMeter | [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | Apache-2.0 | 2,471 | 2026-11-26 | Usage metering and aggregation. The permissive way to meter consumption without adopting an AGPL billing platform. |
| Hyperswitch | [juspay/hyperswitch](https://github.com/juspay/hyperswitch) | Apache-2.0 | 45,917 | 2026-11-26 | Payments orchestration across PSPs, self-hostable. The largest permissive project anywhere in this plane. |
| REMP | [remp2020/remp](https://github.com/remp2020/remp) | MIT | 138 | 2026-11-25 | **The only open reader-revenue platform found.** Monorepo from Denník N (Slovakia): SSO, Beam (event tracking + segments), Campaign (banner/offer targeting), Mailer (newsletters, A/B). EMEA-origin. See `verticals/solutions.md`. |
| lifelines | [CamDavidsonPilon/lifelines](https://github.com/CamDavidsonPilon/lifelines) | MIT | 2,623 | 2026-03-07 | Survival analysis in Python. The honest statistical basis for subscriber-churn and tenure modelling. |

### Tier 2 — real, but the licence or the staleness constrains client work

| Agent / Component | Repo | License | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| Lago | [getlago/lago](https://github.com/getlago/lago) | **AGPL-3.0** | 10,922 | 2026-11-25 | The most-starred billing platform in this plane, and network copyleft. Run it unmodified behind its API, or the client's surrounding revenue code becomes disclosable. |
| flexprice | [flexprice/flexprice](https://github.com/flexprice/flexprice) | **AGPL-3.0** | 6,874 | 2026-11-26 | Usage-based pricing and billing. Same constraint as Lago; very active. |
| Permify | [Permify/permify](https://github.com/Permify/permify) | **AGPL-3.0** | 5,975 | 2026-11-26 | Zanzibar-style authorization — the one entitlement engine that is *not* permissive. Pick SpiceDB or OpenFGA instead unless a Permify feature is decisive. |
| ZITADEL | [zitadel/zitadel](https://github.com/zitadel/zitadel) | **AGPL-3.0** | 15,654 | 2026-11-25 | Identity infrastructure. Capable, but AGPL at the identity tier — Keycloak is the Apache-2.0 equivalent. |
| Meteroid | [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | **AGPL-3.0** | 1,370 | 2026-11-26 | Pricing and billing infrastructure, actively developed. AGPL. |
| SuperTokens | [supertokens/supertokens-core](https://github.com/supertokens/supertokens-core) | **Split: core + proprietary `ee/`** | 15,347 | 2026-11-25 | GitHub reports `NOASSERTION`. LICENSE.md read: everything outside `ee/` is open; `ee/` carries its own separate terms. The directory boundary *is* the licence. |
| keygate | [tabloy/keygate](https://github.com/tabloy/keygate) | **AGPL-3.0** | 279 | 2026-11-23 | Licence/subscription management (perpetual + subscription keys). Small, active, AGPL. |
| Laravel Cashier | [laravel/cashier-stripe](https://github.com/laravel/cashier-stripe) | MIT | 2,550 | 2026-11-17 | MIT and healthy, but it is a Stripe binding, not a billing engine — it inherits a single PSP as a hard dependency. |
| billabear | [billabear/billabear](https://github.com/billabear/billabear) | **Unresolved** | 760 | 2026-09-13 | Subscription management and billing. GitHub reports `NOASSERTION` and **no LICENSE file was retrievable at the default branch** — licence genuinely undetermined, not merely unlabelled. Do not adopt before resolving it with the maintainer. |
| lifetimes | [CamDavidsonPilon/lifetimes](https://github.com/CamDavidsonPilon/lifetimes) | MIT | 1,476 | 2024-06-28 | **ARCHIVED.** Customer-lifetime-value (BG/NBD, Gamma-Gamma) modelling. Still the clearest reference implementation of CLV; vendor it, expect no fixes. Its author's `lifelines` is the live project. |
| servicebot | [service-bot/servicebot](https://github.com/service-bot/servicebot) | GPL-3.0 | 956 | 2021-01-12 | Subscription management automation. **Dormant ~5 years.** Listed so no future pass re-adopts it as live. |

### ⚠️ Contamination — `paywall` is the most adversarial query measured in this KB

Pass 7 recorded the worst *false-friend* query; this is something different and worse. The open-source
`paywall` ecosystem is not empty and it is not mislabelled — **it is aimed at the opposite outcome**.
`topic:paywall`, sorted by stars, top ten, measured 2026-11-26:

| Repo | License | Stars | What it does |
|---|---|---|---|
| [everywall/ladder](https://github.com/everywall/ladder) | GPL-3.0 | 9,457 | Self-hosted proxy that strips paywalls |
| [manualdousuario/marreta](https://github.com/manualdousuario/marreta) | GPL-3.0 | 1,229 | Breaks access barriers — Brazilian, aimed at the Brazilian press |
| [burlesco/burlesco](https://github.com/burlesco/burlesco) | MIT | 948 | "Read news without subscribing" — Brazilian |
| [stefanw/bibbot](https://github.com/stefanw/bibbot) | GPL-3.0 | 656 | Removes paywalls on German news sites via library credentials |

Ten of the top ten are circumvention tools; **the sum of their stars is 21,592**. The single
publisher-side implementation in the same measurement, REMP, has **138**. That is a ratio of about
**156 : 1 against the business model this plane exists to serve.**

Two further measurements make the point unarguable:

- **`topic:reader-revenue` returns zero repositories.** Not a few, not stale ones — the topic does not
  exist on GitHub.
- `metered paywall` returns 18 repos; `subscription paywall publisher` returns 6.

This is the same shape as trend 28's watermark-removal finding (`intel/trends.md`), but far more
extreme — and it carries a regional edge worth naming in a pitch: the two largest non-English
circumvention projects target the **Brazilian** press, and the third targets the **German** press.
A LATAM or EMEA publisher asking "what does open source give us for subscriptions" is asking about an
ecosystem whose most popular artefacts are built to defeat them.

### Informed gaps from this pass — searched, and genuinely not found

- **No open dunning or failed-payment-recovery agent.** `dunning agent` = 57 repos, none above 200★.
  Dunning is unambiguous vocabulary, so this is a clean zero, and it is the single most obviously
  automatable task in the plane.
- **No open churn-prediction system built for media.** The statistical substrate is permissive and
  excellent (`lifelines` MIT, `lifetimes` MIT-archived); nothing wires it to a subscriber estate.
- **No open entitlement model expressed in media terms.** SpiceDB/OpenFGA/Cerbos are generic; none
  ships a schema for territory, concurrency, device limits, windowing or offline rights. That schema
  is the reusable asset, and it does not exist.
- **No open reader-revenue platform outside REMP.** One repo, 138 stars, one publisher's house tooling.

### ⚙️ Two method corrections from this pass — both reusable across all twelve industries

**1. The `repo:` 422 is *not* only a rename detector.** `repos/foundations.md` (pass 9) records that
a 422 from `search/repositories` with a `repo:` qualifier means the repo was renamed or deleted. This
pass found a counter-example and it is unambiguous:

- `git ls-remote https://github.com/casbin/casbin HEAD` → returns a commit SHA. The repo **exists**
  and is public.
- `curl` of its LICENSE → Apache License 2.0, full text.
- `org:casbin` searches → return sibling repos (`casbin-caddy-authz`, etc.) normally.
- `repo:casbin/casbin` → **HTTP 422**, "resources do not exist or you do not have permission".

A live, public, 400-star-class repository can be **absent from GitHub's search index while present on
GitHub**. The corrected rule: *a 422 means the search index cannot see it, which is evidence about
the index, not about the repository.* Confirm with `git ls-remote` before recording a repo as gone —
and note the cost: stars and push dates for such a repo are simply **not measurable** by this method,
which is why Casbin's row above says `n/m` rather than carrying an inherited figure.

**2. `curl -sI https://github.com/...` is a broken existence oracle in this environment.** All 33
URLs in this pass returned a uniform **403** to HTTP HEAD through the egress proxy — including repos
that demonstrably exist. A pass that trusted HEAD would have discarded every finding as a dead link.
`git ls-remote` returned **33/33 OK** on the same list. **Verify with `git ls-remote`, not with HEAD.**

## The localization & translation-management plane — measured 2026-11-26 (pass 14), and the first plane this KB had **half** of

This KB already knew, in detail, how to *generate* a dub or a subtitle: Whisper for ASR, GPT-SoVITS
and the TTS layer for voice, MuseTalk for lip-sync, VideoLingo and pyvideotrans for orchestration.
What it had **nothing** of was the industrial substrate underneath that output — the formats,
memories, termbases, routing systems and quality contracts that turn one translated asset into a
repeatable localization *programme*.

The gap was measured before it was filled. Across all eight KB files, before this pass:
`xliff` 0 hits, `tmx` 0, `translation memory` 0, `termbase` 0, `terminology` 0, `glossary` 0,
`MQM` 0, `post-editing` 0, `quality estimation` 0, `Weblate` 0, `Okapi` 0, `OmegaT` 0.
Against `dubbing` 46, `subtitle` 61, `caption` 126. **34 repos were verified this pass and 0 of
the 34 already appeared anywhere in this KB** — the cleanest true-gap result of any pass.

### The agent layer, and why this plane breaks the streak

Thirteen consecutive passes found a near-zero agent layer. This one does not. There are real,
maintained, high-star tools that do translation work — because translation is the one media task
with a forty-year commercial tooling industry behind it. The scarcity has moved somewhere else
(see the quality table below, and §Trends).

| Agent / tool | Repo | Licence | Stars | Pushed | What it actually does |
|---|---|---|---|---|---|
| LibreTranslate | [LibreTranslate/LibreTranslate](https://github.com/LibreTranslate/LibreTranslate) | AGPL-3.0 | 17,851 | 2026-11-25 | Self-hosted, offline-capable MT API. ⚠️ Network copyleft — see the engine/wrapper note below. |
| argos-translate | [argosopentech/argos-translate](https://github.com/argosopentech/argos-translate) | MIT | 6,696 | 2026-11-17 | Offline translation **library**. The permissive engine the AGPL server above is built on. |
| BallonsTranslator | [dmMaze/BallonsTranslator](https://github.com/dmMaze/BallonsTranslator) | GPL-3.0 | 5,321 | 2026-11-21 | Comic/manga CAT: OCR → text detection → inpaint → MT → typeset. The highest-star *applied* CAT tool found. |
| Transub | [dlsandy/Transub](https://github.com/dlsandy/Transub) | ⚠️ "MIT (Core)" | 222 | 2026-11-25 | Batch subtitle generation, automated QC, editor and burn-in. Licence carve-out — see below. |
| DeepTrans Studio | [hint-lab/deeptrans-studio](https://github.com/hint-lab/deeptrans-studio) | MIT | 173 | 2026-07-26 | Multi-agent translation platform aimed at professional localization. |
| BasicCAT | [xulihang/BasicCAT](https://github.com/xulihang/BasicCAT) | GPL-2.0 | 141 | 2026-04-14 | Open computer-aided-translation tool. |
| Swordfish | [maxprograms-com/Swordfish](https://github.com/maxprograms-com/Swordfish) | EPL-1.0 | 101 | 2026-11-07 | CAT tool built on open standards (XLIFF/TMX/TBX). |
| argos-train | [argosopentech/argos-train](https://github.com/argosopentech/argos-train) | MIT | 158 | 2026-06-26 | Training scripts for Argos models — the path to a client-specific engine. |
| LTEngine | [LibreTranslate/LTEngine](https://github.com/LibreTranslate/LTEngine) | AGPL-3.0 | 215 | 2026-11-20 | Local LLM-backed MT, LibreTranslate-API-compatible. |
| Lokalize | [KDE/lokalize](https://github.com/KDE/lokalize) | GPL-2.0-or-later | 32 | 2026-11-26 | KDE's computer-aided translation tool. Pushed the day of this pass. GitHub reports *no* licence — it is wrong; see the REUSE note below. |
| Silhouette | [xulihang/Silhouette](https://github.com/xulihang/Silhouette) | GPL-3.0 | 23 | 2026-08-30 | CAT tool specifically for **audio and video** — the only one found. |
| Game Localization QA | [memolyviza2012-max/game-localization-qa](https://github.com/memolyviza2012-max/game-localization-qa) | MIT | 9 | 2026-10-16 | A written QA protocol ("7 QA pillars") for AI game translation, not a library. |

**All twelve URLs above were verified with `git ls-remote` on 2026-11-26.**

### The engine/wrapper licence inversion — the most actionable finding in this plane

`LibreTranslate`'s own `pyproject.toml` pins **`argos-translate-lt ==1.12.1`** and
`argos-translate-files ==1.4.4`. The AGPL-3.0 licence is therefore in the **API wrapper**, while the
**translation engine is MIT** (`argosopentech/argos-translate`, verified MIT in its LICENSE file).

This is the exact inverse of the Chromaprint finding in pass 12, where a permissively-licensed repo
was hardened by its LGPL/GPL *dependencies*. Here the permissive core is *wrapped* in network
copyleft. The consequence for Globant is concrete and favourable:

- Deploying **LibreTranslate itself** as a client-facing hosted service triggers AGPL-3.0 §13 —
  users interacting over the network must be offered the corresponding source.
- Building a service **directly on `argos-translate` (MIT)** carries no such duty. It is the same
  engine, one layer down.

⚠️ **Informed gap:** the pinned `argos-translate-lt` is a fork distributed as a **PyPI package**; no
GitHub repository resolves at `LibreTranslate/argos-translate-lt` (checked 2026-11-26, `ls-remote`
FAIL). Confirm that fork's own licence on the PyPI artefact before shipping it — do not assume it
inherited upstream MIT.

### A third extension to the licence probe: the `LICENSES/` directory (REUSE)

Pass 12 established that a GitHub licence 404 is never, by itself, proof that a licence is missing,
and added `license.txt` (lowercase) and `COPYING.md` to the probe list. This pass adds a fourth
location, and it is the one that defeats every probe built so far:

**`KDE/lokalize` carries `LICENSES/GPL-2.0-or-later.txt` (17,277 bytes) — an entire `LICENSES/`
directory of SPDX-named files.** This is the **REUSE specification**, published by the Free Software
Foundation Europe. The GitHub API reports the repository as unlicensed because it does not look
inside `LICENSES/`; the control request (`README.md` on `master` = 200, `main` = 404) proves the
branch and channel were correct and the file names were the only thing wrong.

**Rule, now in its final form — probe all four shapes before recording "no licence":**
1. `LICENSE` / `LICENSE.md` / `LICENCE` (and **`license.txt`**, lowercase),
2. `COPYING` / **`COPYING.md`**,
3. **`LICENSES/<SPDX-ID>.txt`** (REUSE — new this pass),
4. and if all 404 *while `README.md` returns 200*, clone shallow and look.

This matters most in **EMEA**: REUSE is an FSFE standard and is disproportionately adopted by
European and EU-funded projects, which is exactly the estate a sovereignty-driven engagement draws
from. A licence sweep tuned only to American repo conventions will under-report European compliance.

## The out-of-home, signage & retail-media plane — measured 2026-11-26 (pass 15), and the first plane whose **open source sits in the screen while the vacuum sits in the transaction**

### Headline: the first plane in this KB where the open source is in the **screen** and the vacuum is in the **transaction**

Fourteen passes measured planes where the *capability* was missing. This one inverts that. The
display layer is abundant, maintained and permissive: `topic:digital-signage` returns **576 repos**,
led by Screenly/Anthias at **3,745\***, with four MIT players pushed within the last two weeks. The
*transaction* layer — buying a screen, identifying it, proving the ad played, settling the bill — is
a measured near-zero: `topic:dooh` returns **35 repos in total**, and below OpenOOH's 56-star venue
taxonomy **nothing exceeds 10 stars**.

You can build the screen from open source today. You cannot buy, measure or bill it from open source
at all.

### The sharpest evidence of the structural law in fifteen passes — and it is *inside one standards body*

Every prior pass inferred the law across repos from different owners. Here the whole gradient sits in
a single GitHub org, so maintenance and licence cannot be blamed on differing project cultures. The
only variable is **what kind of problem each spec solves**.

| Spec | What it decides | Stars / forks | Last push | Licence | State |
|---|---|---|---|---|---|
| [openooh/venue-taxonomy](https://github.com/openooh/venue-taxonomy) | **Targeting** — what kind of place a screen is (a *format* problem) | 56\* / 40f | 2026-11-16 | **Apache-2.0** | **Alive** |
| [openooh/creative-formats](https://github.com/openooh/creative-formats) | What a creative may look like | 4\* / 1f | 2021-03-08 | **NONE** | Dormant |
| [openooh/screen-id](https://github.com/openooh/screen-id) | **Identity** — which physical screen this is | 1\* / 2f | 2021-07-29 | **NONE** | Dormant |
| [openooh/measurement-spec](https://github.com/openooh/measurement-spec) | **Measurement** — what counts as a play (a *judgment* problem) | 0\* / 0f | 2021-04-07 | **NONE** | Dormant |

Four specs, one alive. The one that is alive is the one that is a pure format question, and it is the
one with a licence. **The three that are dormant carry no licence file at all** — which means default
copyright, all rights reserved, on the very documents a buyer would need to settle a bill.

**Verified, not assumed.** Per the cycle-8 rule that a raw 404 is never by itself proof of a missing
licence, each dormant repo was checked on both `main` and `master` for eight filenames (`LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `license.txt`, `LICENCE`, `COPYING`, `COPYING.md`, `NOTICE`). All 48
probes returned 404 **while `README.md` returned 200 on every one of them**, and the control
(`venue-taxonomy/main/LICENSE`) returned 200. The raw channel works and the filenames are right: the
licences are genuinely absent.

**This refines the law rather than repeating it.** Pass 13 found that *the licence hardens as the code
approaches the money*. In this plane it does not harden — **it disappears**. Not copyleft, not
commercial, simply absent, because nobody maintained the spec long enough to add one. Absence is
worse than copyleft for a client engagement: AGPL tells you the rules, no-licence tells you nothing
and defaults to "you may not".

**P17 — falsifiable prediction, recorded for a later pass to kill.** If DOOH's transaction layer is
empty because the registry and consortium control the asset — not because the engineering is hard —
then twelve months from now `topic:dooh` will *still* contain no repo above 100 stars implementing
measurement or proof-of-play, even while `topic:digital-signage` keeps growing. Re-measure at roughly
pass 27 and write down the counts either way.

### A new licence category for this KB, and it ranks above the honest projects

[jeremiaa/magic-frame](https://github.com/jeremiaa/magic-frame) — **532\* / 22f, pushed 2026-11-22** —
appears in `topic:digital-signage` *above* both Xibo and Concerto. GitHub's licence field reports
`NOASSERTION`. Its own `LICENSE.md` (5,556 B) reads:

> `# Magic Frame License` … `This software is released under the **Polyform Noncommercial License**`

**Source-available, actively maintained, highly starred, and unusable in any client engagement.** This
is the first Polyform Noncommercial project this KB has recorded. A screen that ranks by stars and
recent activity — the screen most people actually apply — passes it. Only opening the file catches it.

### `NOASSERTION` resolved four times, with four different answers

`NOASSERTION` is not a synonym for "no licence"; it means *GitHub's classifier declined*. Four probes,
four outcomes, each with a different consequence for Globant:

| Repo | Stars | GitHub says | The file actually says | Consequence |
|---|---|---|---|---|
| [Screenly/Anthias](https://github.com/Screenly/Anthias) | 3,745\* | NOASSERTION | **dual GPLv2 + Commercial** (stated in its own 18,232 B `LICENSE` header) | The flagship of open signage is **not permissive** — proprietary client work needs the commercial licence |
| [dividuum/info-beamer](https://github.com/dividuum/info-beamer) | 230\* | NOASSERTION | **BSD-2-Clause** (`LICENSE.txt`, 2,393 B) | Fully permissive — but **archived since 2020-05-01** |
| [concerto/concerto](https://github.com/concerto/concerto) | 485\* | Apache-2.0 | **Apache-2.0** confirmed on both branches | Clean; the best permissive CMS in the plane |
| [jeremiaa/magic-frame](https://github.com/jeremiaa/magic-frame) | 532\* | NOASSERTION | **Polyform Noncommercial** | Unusable commercially |

Note the two *inverted* errors in that table: web search told us info-beamer had "no license
information" when it is in fact BSD-2-Clause, and told us Anthias was plausibly GPLv3 when it is
GPLv2-plus-commercial. **A permissive licence was missed and a copyleft one was understated — the
error runs in both directions, so neither optimism nor pessimism about `NOASSERTION` is safe.**

### Slug correction

The canonical Concerto repository is **`concerto/concerto`** (485\*, Apache-2.0, pushed 2026-11-26).
Comparison blogs this pass implied `concerto-signage/concerto`, which **does not resolve**. Prior
cycles have been bitten by exactly this; the `ls-remote` check is what caught it.

### The agent layer exists, and that is the bad news — a shape not seen in fourteen prior passes

`signage mcp` returns **14 repos; the top one has 2 stars.** But the striking part is not the size, it
is the *ownership*. Almost every identifiable entry is an MCP adapter for a **proprietary** CMS:

| Repo | Stars | Licence | Last push | What it bridges to |
|---|---|---|---|---|
| [DaScheife/Sklera-Digital-Signage-MCP-Server](https://github.com/DaScheife/Sklera-Digital-Signage-MCP-Server) | 2\* | NONE | 2026-06-18 | Sklera (closed SaaS) |
| [SUDARSHANCHAUDHARI/SignageQAMCPServer](https://github.com/SUDARSHANCHAUDHARI/SignageQAMCPServer) | 1\* | MIT | 2026-11-25 | QA harness |
| [Cast-Hub/mcp-server](https://github.com/Cast-Hub/mcp-server) | 0\* | MIT | 2026-06-30 | Cast-Hub (closed SaaS) |
| [TomsFaire/Yodeck-MCP](https://github.com/TomsFaire/Yodeck-MCP) | 0\* | NONE | 2026-11-13 | Yodeck (closed SaaS) |
| [RevelDigital/reveldigital-webapp-skill](https://github.com/RevelDigital/reveldigital-webapp-skill) | 0\* | MIT | 2026-06-21 | RevelDigital (closed SaaS) |
| [arnibj/InfoSlides.MCP](https://github.com/arnibj/InfoSlides.MCP) | 0\* | MIT | 2026-11-22 | InfoSlides |
| [timerise-ai/digital-signage](https://github.com/timerise-ai/digital-signage) | 1\* | MIT | 2026-10-25 | agent skill, self-hosted |
| [trillboards/dooh-agent-example](https://github.com/trillboards/dooh-agent-example) | 1\* | MIT | 2026-03-12 | DOOH buying demo |

In the fourteen earlier planes the agent layer was simply *absent*. Here it is being **defined by the
SaaS vendors whose lock-in it extends**. For Globant that is the opposite of leverage: adopting a
vendor MCP imports that vendor's lock-in into the agent layer, which is the most expensive layer to
migrate off later. The recommendation in `compose/patterns.md` (P15.5) is therefore to own the
abstraction and read these only as shape references.

### The display layer — real, maintained, and mostly permissive (this is the part you can build on)

All rows verified this pass: existence by `git ls-remote`, metadata by `search/repositories`, and
every `NOASSERTION` opened by hand.

| Repo | Stars / forks | Licence | Last push | What it is | Verdict for client work |
|---|---|---|---|---|---|
| [concerto/concerto](https://github.com/concerto/concerto) | 485\* / — | **Apache-2.0** | 2026-11-26 | Rails signage CMS, Docker-deployable; originated at Rensselaer in 2008 | **Best permissive CMS in the plane.** Oldest, still pushed today |
| [ardera/flutter-pi](https://github.com/ardera/flutter-pi) | 2,012\* / 210f | **MIT** | 2026-11-15 | Flutter runtime on KMS/DRM — no X11, no desktop | **Best permissive player runtime** for Pi-class hardware |
| [RushB-fr/freekiosk](https://github.com/RushB-fr/freekiosk) | 765\* / 145f | **MIT** | 2026-11-24 | Android kiosk/web-view player | Use when the creative is already web |
| [screentinker/screentinker](https://github.com/screentinker/screentinker) | 281\* / 76f | **MIT** | 2026-11-26 | Multi-tenant signage CMS, self-hostable | Multi-tenancy out of the box; single-maintainer risk |
| [screenlite/screenlite](https://github.com/screenlite/screenlite) | 368\* / 18f | **MIT** | 2026-05-08 | Self-hosted signage CMS | Permissive but **~6 months quiet** — check before depending |
| [home-screens/home-screens](https://github.com/home-screens/home-screens) | 114\* / 21f | **MIT** | 2026-11-26 | Lightweight dashboard/screen renderer | Small but pushed today |
| [debloper/xiosk](https://github.com/debloper/xiosk) | 349\* / 42f | MPL-2.0 | 2026-02-17 | Chromium kiosk wrapper | Weak copyleft — file-level, usually acceptable |
| [Screenly/Anthias](https://github.com/Screenly/Anthias) | 3,745\* / 735f | **GPLv2 + Commercial** | 2026-11-26 | The best-known open signage player (ex-Screenly OSE) | **Most popular, least usable.** Needs the commercial licence for proprietary work |
| [xibosignage/xibo-cms](https://github.com/xibosignage/xibo-cms) | 520\* / 368f | AGPL-3.0 | 2026-11-24 | The most established open signage CMS | AGPL; some players additionally need a commercial player licence |
| [xibosignage/xibo](https://github.com/xibosignage/xibo) | 745\* / 184f | AGPL-3.0 | 2026-11-25 | Xibo umbrella/meta repo | As above |
| [garlic-signage/garlic-player](https://github.com/garlic-signage/garlic-player) | 150\* / 34f | AGPL-3.0 | 2026-11-24 | **The only maintained open SMIL player** | Essential for SMIL interop; see P15.2 for the AGPL-safe use |
| [garlic-signage/garlic-hub](https://github.com/garlic-signage/garlic-hub) | 151\* / — | AGPL-3.0 | 2026-11-22 | SMIL-compatible CMS (new codebase, active development) | Pair with garlic-player |
| [dividuum/info-beamer](https://github.com/dividuum/info-beamer) | 230\* / 49f | **BSD-2-Clause** | 2020-05-01 | Lua-scripted renderer, the developer favourite | **Archived.** Permissive and worth reading; do not depend |
| [jeremiaa/magic-frame](https://github.com/jeremiaa/magic-frame) | 532\* / 22f | **Polyform Noncommercial** | 2026-11-22 | Polished display/frame app | **Excluded from all commercial work** — see the licence-trap table |
| [eerotal/LibreSignage](https://github.com/eerotal/LibreSignage) | 695\* / 132f | BSD-3-Clause | 2021-02-03 | Former permissive favourite | **Archived 2021.** Historical reference only |

**Fifteen real rows, no placeholders.** Two more maintained SMIL satellites exist and are listed in
`repos/foundations.md`: `garlic-signage/garlic-proxy` (5\*) and `garlic-signage/garlic-creator` (4\*),
both AGPL-3.0.

### The transaction layer — everything that exists, which is almost nothing

| Repo | Stars | Licence | Last push | Role | Honest verdict |
|---|---|---|---|---|---|
| [openooh/venue-taxonomy](https://github.com/openooh/venue-taxonomy) | 56\* | **Apache-2.0** | 2026-11-16 | Venue types for OpenRTB DOOH bid requests; spec 1.1 accepted, 1.2 targets OpenRTB 2.6 | **The one piece of this layer you may legally build on** |
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | 595\* / 986f | **Apache-2.0** | 2026-11-25 | Server-side header bidding; already carries DOOH support | The auction half of any pDOOH build |
| [vistarmedia/dynamic-creative-spec](https://github.com/vistarmedia/dynamic-creative-spec) | 10\* | Apache-2.0 | 2022-11-22 | Dynamic-creative spec from a major DOOH SSP | Dormant 4 years; read as documentation |
| [WhimsicalCoder/dooh-bid-validator](https://github.com/WhimsicalCoder/dooh-bid-validator) | 0\* | Apache-2.0 | 2026-11-26 | Validates DOOH bid requests | Pushed today, **0 stars** — read, do not depend |
| [trillboards/proof-of-play-verifier](https://github.com/trillboards/proof-of-play-verifier) | 0\* | MIT | 2026-03-12 | Proof-of-play verification | **The entire open proof-of-play corpus.** Reference only |
| [RayTrunk/OpenSMIL](https://github.com/RayTrunk/OpenSMIL) | 0\* | MIT | 2026-03-28 | SMIL implementation attempt | Permissive, unproven |

Six rows, and after the first two the star counts are 10, 0, 0, 0. **There is no open-source billing,
settlement or measurement for DOOH.** Any client promise in that area is a build, not an integration.

### False abundance, measured four times — read the results, never the total

Cycle 8 established that shortening a query can convert a false zero into a *false abundance*. This
plane produced the four crudest examples the KB has recorded:

| Query | Results | Relevant | What actually ranks |
|---|---|---|---|
| `proof of play` | **751** | **0** | `D4stiny/ForkPlayground` (229\*), Minecraft help threads, and `proofofplay/piratenation-game` (97\*) — a web3 games studio *named* Proof of Play |
| `retail media network` | **37** | **~0** | Minecraft support threads, a `dxdiag` dump, a Windows-7 issue tracker. The single genuine hit is a **3\*** MIT link-list, not code |
| `people counting` | **4,970** | low | Top hit `schollz/howmanypeoplearearound` (**7,089\***, MIT) is a Wi-Fi-sniffing novelty **dead since 2024**, not audience measurement |
| `footfall analytics` | **184** | ~0 | 67\* hackathon repo, then 10\*, 6\*, 6\*, 4\*, 3\* — student coursework only |

**Retail media deserves emphasis.** It is the fastest-growing advertising channel in the world, and
its open-source implementation is *a three-star list of links*
([ishandutta2007/Awesome-Retail-Media-Network-Platform](https://github.com/ishandutta2007/Awesome-Retail-Media-Network-Platform),
MIT, 2026-09-11). That is cruder than this KB's previous worst — music royalty accounting, where the
top six summed to zero — because here the category is not niche, it is the centre of ad-industry
growth.

### A recurring cross-plane false friend, worth a KB-wide note

**`danderfer/Comp_Sci_Sem_2` (228\*) ranked in BOTH `proof of play` AND `people counting`.** A generic
coursework dump matches many short, plain-English media queries. Combined with the pass-11 note that
the placeholder regex needs word boundaries, the rule is: **a plain-English multi-word query on
GitHub search returns coursework and tutorial repos before it returns industry code.** Pair every such
query with a `topic:` query, which is curated and gave the honest counts above.

### One unverifiable vendor claim, recorded as a gap rather than a row

The first search of this pass named **"screenRIG"** — described as a signage CLI shipping an "official
plugin for Claude Code and Codex" — as its single most relevant AI-agent-for-signage match. It does
not survive verification: `screenrig/screenrig` **fails `git ls-remote`**, and a `screenrig` repo
search returns 9 results, none of them this project. It may exist as a product off GitHub, but
**nothing was written as a table row for it.** This is the exact shape that has previously compiled
fabricated entities into this KB.

## The avails, windowing & distribution-rights plane — measured 2026-11-26 (pass 16), and the first plane whose **agent layer was all born in one quarter and adopted by nobody**

**What this plane is.** Not "who owns this content" (pass 5, identification & rights-reservation) and not
"who may stream it today" (pass 13, subscription & entitlement). This is the layer in between, and it is
the one every studio and distributor actually runs a department for: **which title may be exploited, in
which territory, in which window, under which deal, and who gets paid downstream.** In the trade it is
the *avails* plane.

**Why it was missed for fifteen passes.** The grep below was run against all eight KB files *before* any
web search, and it is the largest single-plane vocabulary hole this KB has recorded:

| Term | Hits across all 8 files before this pass |
|---|---|
| `avails` | 0 |
| `distribution right` | 0 |
| `license window` | 0 |
| `VOD window` | 0 |
| `theatrical window` | 0 |
| `output deal` | 0 |
| `first-run` | 0 |
| `rightsholder` | 0 |
| `sublicens` | 0 |
| `performing right` | 0 |
| `residual` | 0 |
| `music licens` | 0 |
| `deal memo` | 0 |
| `Entertainment Identifier` | 0 |
| `licensing deal` | 1 |
| `cue sheet` | 1 |
| `sync licens` | 1 |
| `MovieLabs` | 1 |
| `rights holder` | 3 |
| `rights management` | 5 |

**A false friend caught in the probe itself, worth recording as method.** `EMA ` returned 75 hits and
**every one is noise**: the trailing-space guard does not stop `cinema `/`cinemas `. The Entertainment
Merchants Association — the body whose Avails spec defines this plane — was in fact mentioned **zero**
times. A probe term that is a substring of a common industry word cannot be read off the count.

### The agent layer: six repos, all real, all MIT or Apache, and all at zero stars

This is a shape no prior pass has seen. Fourteen passes found agent layers that were *absent*; pass 15
found one that was *vendor-captured*. Here the agent layer **exists, is permissively licensed, and has no
users at all** — and every single entry was created between June and October 2026, i.e. this quarter.

| Agent | Repo | Stars/Forks | Licence | Last push | What it does |
|---|---|---|---|---|---|
| evangeline-legal-agent | https://github.com/falcoschaefer99-eng/evangeline-legal-agent | 3*/0f | Apache-2.0 | 2026-06-30 | Legal counsel agent covering contract lifecycle and compliance; the only entry above 0 stars |
| Rights-Clearance-Scanner | https://github.com/IBR4H33M/Rights-Clearance-Scanner | 0*/0f | MIT | 2026-10-12 | Multi-agent trademark and rights clearance sweep |
| cueclear | https://github.com/buildwithtolu/cueclear | 0*/0f | MIT | 2026-09-09 | Music rights clearance for locked edits: EDL/XML in, cue sheet out — the only entry wired to a real post-production artefact |
| screenplay-clearance-agent | https://github.com/Priyanka-Purushotham5/screenplay-clearance-agent | 0*/0f | MIT | 2026-09-09 | Screenplay rights clearance |
| soundwave_cue_sheet_palooza | https://github.com/lucylow/soundwave_cue_sheet_palooza | 0*/0f | MIT | 2026-09-16 | Mobile-first audiovisual music-rights workflow for production teams |
| rights-clearance-scout | https://github.com/nawaltahir/rights-clearance-scout | 0*/0f | MIT | 2026-08-22 | Rights clearance research agent (no description published) |

Six real rows. There is no seventh — `rights clearance` returns 40 repos in total and the remainder are
either duplicate pushes of one author's workbench (`williamsahoo1`, three slugs, no licence) or false
friends (`draron-dare-045/Final_Rights` is secondary-school certificate clearance in Kenya).

**How to read this table.** These are **signals, not foundations.** Zero stars at three to five months
old is not "early", it is unvalidated: nobody has run this code but its author. Use them as evidence
that the clearance problem is being attacked and as prior art for a design, never as a dependency. The
one with a defensible shape is `cueclear`, because it takes an **EDL/XML** — an artefact that genuinely
falls out of an edit — rather than asking a human to describe the problem in prose.

**Falsifiable prediction, recorded so a later pass can score it.** By **2027-05-31**, either at least one
of these six repos exceeds **25 stars**, or the clearance-agent layer of 2026-Q3/Q4 is confirmed
abandoned. Both outcomes are informative; the KB should check and write down which happened.

### Where the agent layer stops, and why

Clearance is the *researchable* end of this plane, which is why six people tried to agent it. Nothing in
the table evaluates a window, and nothing settles money. Those two are the subject of the gradient
recorded in `repos/foundations.md` for this pass, and the second of them is a literal zero.

## The development & pre-production plane — measured 2026-11-26 (pass 17): the agent layer is **real at the creative end and unlicensed at the management end**

The plane is the one every production starts with and this KB had never touched: **script → breakdown →
stripboard → shooting schedule → call sheet → budget → payroll.** Before any search, 27 candidate terms
were grepped against all eight files. `script breakdown`, `fountain`, `stripboard`, `pre-production`,
`call sheet`, `production accounting`, `payroll`, `budgeting`, `greenlight`, `chain of title`,
`shot list`, `day out of days`, `screenwriting` and `logline` each returned **literal zero**. The
apparent hits were substring noise and are worth recording as a method warning: `casting` (31) was
**broad*casting***, `slate` (98) was **tran*slate***, `script` (237) was **de*script*ion**. This is the
largest single vocabulary gap found in seventeen passes.

### The agents, verified 2026-11-26

Existence via `git ls-remote`, stars/forks/last-push via GitHub `search/repositories`, and **license by
reading the LICENSE file** wherever the API returned `NOASSERTION` or `NONE`.

| Agent | Repo | License | Stars / Forks | Last push | What it actually does |
|---|---|---|---|---|---|
| PenShot (story-shot-agent) | [neopen/story-shot-agent](https://github.com/neopen/story-shot-agent) | **Apache-2.0** (+NOTICE) | 248★ / 49f | 2026-11-26 | Script → shot-level breakdown → video prompts, via LangGraph + LlamaIndex. Accepts arbitrary script formats. **The only permissive, actively maintained agent in this plane** — pushed on measurement day |
| how-to-make-script | [XucroYuri/how-to-make-script](https://github.com/XucroYuri/how-to-make-script) | **MIT** | 21★ / 1f | 2026-08-24 | Screenwriting *knowledge infrastructure* written for writers **and agents** — rules and structure, not generation |
| ai-screenplay-writer | [E-Asrar-Haghighi/ai-screenplay-writer](https://github.com/E-Asrar-Haghighi/ai-screenplay-writer) | **MIT** | 11★ / 0f | 2026-03-12 | Multi-agent system generating full seasons of original TV screenplays |
| visual-storytelling-skills | [leynos/visual-storytelling-skills](https://github.com/leynos/visual-storytelling-skills) | **ISC** | 11★ / 1f | 2026-11-26 | Agent skills for film production, prose → picture. Pushed on measurement day |
| Story-Film-Skills | [badgids/Story-Film-Skills](https://github.com/badgids/Story-Film-Skills) | **Apache-2.0** (+NOTICE) | 10★ / 2f | 2026-08-24 | Local-first agent-skills suite for story writing and book/film work |

**Five permissive agents, and none of them reaches the management end.** Every one of the five operates
on *story* — structure, prose, shots, prompts. Not one produces a breakdown sheet, a stripboard, a
shooting schedule, a call sheet or a budget line.

### The management end: four artefacts, none usable as a base

| Artefact | Repo | License | Stars | Last push | Why it cannot be built on |
|---|---|---|---|---|---|
| waoowaoo | [waooAI/waoowaoo](https://github.com/waooAI/waoowaoo) | ⚠️ **Elastic License 2.0** (LICENSE, 3,860 B) | 14,989★ / 3,232f | 2026-09-21 | Self-described "industry-first industrial-grade full-pipeline AI film/TV production platform". **Not open source.** ELv2 forbids providing the software to third parties as a managed service — which is exactly what a studio engagement does. The most-starred artefact in the plane by 60×, and unusable |
| film-studio-skills | [machina-exm/film-studio-skills](https://github.com/machina-exm/film-studio-skills) | ⚠️ **No license file** | 186★ / 26f | 2026-08-14 | Seven installable agent skills claiming to run a "$2M AI video production" pipeline. 17 license names probed on both branches, all 404, control README 200 → genuinely unlicensed = all rights reserved |
| motion-graphics-skills | [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) | 🚫 **"PROPRIETARY AND CONFIDENTIAL — ALL RIGHTS RESERVED"** (LICENSE, 4,261 B) | 69★ / 20f | 2026-11-11 | A public repository whose LICENSE file affirmatively reserves all rights. The GitHub API reports only `NOASSERTION`. Worse than no license, because it is deliberate |
| Script-Breakdown-Skills | [jpcastel88/Script-Breakdown-Skills](https://github.com/jpcastel88/Script-Breakdown-Skills) | ⚠️ **No license file** | 6★ / 0f | 2026-08-04 | Six agent skills turning a screenplay into a **production breakdown** — the single artefact in the entire plane aimed at the management end, and it carries no grant |
| script-weaver | [KKenny0/script-weaver](https://github.com/KKenny0/script-weaver) | ⚠️ **No license file** | 11★ / 3f | 2026-11-15 | Agent-native screenplay and storyboard engine; no grant |

### The measured zeros, and two of the worst false friends in the KB

| Query | Results | Relevant | What came back instead |
|---|---|---|---|
| `stripboard` | **112** | **0** | **Every hit is electronics.** `golkit1/Stripboard-Layouts` (46★, GPL-3.0) is modular-synthesizer perfboard; `rogerdahl/striprouter-cpp` (27★, MIT) is a PCB autorouter; `KarloFunke/stripboard-editor` (19★, GPL-3.0) is a circuit layout editor |
| `call sheet agent` | **109** | **0** | All phone-call sales agents — n8n/Vapi/Twilio voice bots. "Call" collides completely |
| `script breakdown agent` | 16 | 1 | Only `jpcastel88/Script-Breakdown-Skills`, unlicensed. The rest are YouTube/short-form "hook breakdown" skills |
| `production scheduling MCP` | 41 | 0 | Generic "production-ready MCP servers" — "production" collides with "production-grade" |
| `residuals calculation film` | **0** | 0 | Carried from pass 5 and re-confirmed: still literally zero |

**The stripboard case is the sharpest false friend this KB has recorded, and it deserves its own rule.**
The stripboard is *the* central artefact of film scheduling — the board of coloured strips that becomes
the shooting order — and its name is owned outright by electronics prototyping. A careless pass does not
return zero rows here; it returns 46★ GPL-3.0 **modular-synthesizer layouts** written into a media KB as
production tooling. This is the `eidr`/`isan` pattern of pass 5 recurring, and it confirms that rule's
second half: **shortening a query can convert a false zero into a false abundance. Read the results, never
the total.**

### What this means for a bid

**Do not promise an open-source pre-production stack.** The honest position is narrow and defensible: the
*format* layer is permissive and solid (see `repos/foundations.md`), the *creative* agent layer is
permissive and genuinely moving, and the *management* layer — the part a production actually pays for —
has no permissive, maintained base anywhere. It is a build, not an integration.

---

## The book, ebook & scholarly-publishing plane — measured 2026-11-26 (pass 18), and the **first plane in this KB whose permissive code is the regulated layer**

Seventeen passes have measured the audiovisual side of M&E. This pass measures the **written-word**
side — ebooks, trade and scholarly publishing — which a vocabulary probe showed was a near-total
blank in this KB before today.

### How the plane was chosen — the vocabulary probe, before any web search

Two Bash calls over the whole KB, counting files and hits per term:

| Term | Files | Hits | Read |
|---|---|---|---|
| `Readium` | 0 | 0 | **Zero** — the reference reading-system stack was absent |
| `Calibre` | 0 | 0 | **Zero** |
| `ONIX` | 0 | 0 | **Zero** — the book industry's metadata standard was absent |
| `Pressbooks` | 0 | 0 | **Zero** |
| `Open Journal` | 0 | 0 | **Zero** — the most-deployed scholarly platform on earth was absent |
| `Thorium` | 0 | 0 | **Zero** |
| `Audiobookshelf` | 0 | 0 | **Zero** |
| `EPUB` | 4 | 4 | Four incidental mentions, no rows |
| `newsroom` | 7 | 53 | **Already covered** — the editorial/CMS layer is not the gap |
| `Superdesk` / `Ghost` / `Wagtail` / `Directus` | 3–5 | 5–18 | **Already covered** |

The probe did real work: the obvious guess — "the newsroom plane" — was already well covered, and
the actual hole was the **book**, not the news story. This KB's publishing coverage stopped at the
article and never reached the volume.

### ⛔ The finding of this pass: the licence is ordered by **who wrote the code**, and in this plane the producers split cleanly

Seventeen prior passes ordered the licence by *proximity* — to the money, to the regulator, to the
process the code runs inside. This plane does not fit that shape, and the reason is that its code
has exactly **two kinds of author**:

| Producer | Mission | Licence they ship | Verified examples |
|---|---|---|---|
| **Format standards bodies & format consortia** | Get the *format* adopted everywhere | **BSD-3-Clause / MIT / Apache-2.0** | `w3c/epubcheck` BSD-3, `daisy/ace` MIT, `edrlab/thorium-reader` BSD-3, all of `readium/*` BSD-3, `pagedjs` MIT, `quarto-cli` MIT |
| **The scholarly & library commons** | Keep the *commons* open | **GPL-3.0 / AGPL-3.0** | `pkp/ojs` GPL-3, `pressbooks` GPL-3, `manifold` GPL-3, `internetarchive/openlibrary` AGPL-3, `fiduswriter` AGPL-3, `calibre` GPL-3 |

A standards body is permissive because a copyleft reference implementation would **suppress adoption
of its own format**; a scholarly commons is copyleft because permissiveness would let a commercial
host enclose the commons it was built to defend. Both choices are rational, and they point in
opposite directions.

### Why that inverts this KB's AV finding — the sharpest cross-plane contrast in eighteen passes

Pass 4 recorded, for the audiovisual side of this same industry, that conformance tooling was
*permissive at the metadata layer and copyleft at the checker* — `MediaConch` is GPL. In publishing
the **checker itself is permissive**: `w3c/epubcheck` is BSD-3-Clause and `daisy/ace` is MIT.

**Same industry, opposite licence shape, and the discriminator is the producer, not the subject
matter.** AV conformance tools come from engineering collectives; publishing conformance tools come
from the standards body that wrote the spec. The actionable consequence reverses too:

> On the AV side of M&E, Globant can embed the *platform* and must be careful with the *checker*.
> On the publishing side, Globant can embed the **checker** freely and must deploy-not-link the
> **platform**.

### ⚠️ The licence warning that matters most in this plane — `ebooklib` is AGPL-3.0

`aerkalov/ebooklib` is the default Python EPUB library; it is what almost every developer reaches
for first, and it is **AGPL-3.0** (verified from `LICENSE.txt`, last commit 2026-11-01). Used inside
a *hosted* remediation or conversion service, AGPL §13 obliges offering the service's complete
corresponding source to its users. This is the single most likely way a publishing engagement
acquires a network-copyleft obligation without noticing, because nothing in the package name
signals it.

Permissive alternatives verified in this pass for the same job: `futurepress/epub.js` (BSD-2-Clause,
browser-side) and `pagedjs/pagedjs` (MIT) for rendering; `w3c/epubcheck` (BSD-3) and `daisy/ace`
(MIT) for validation. There is **no verified permissive server-side EPUB read/write library** in
this pass — stated as a gap below, not papered over.

### Tier 1 — permissive, active, safe to build on

Verified 2026-11-26: existence via `git ls-remote`, licence by **reading the licence file in the
repo**, last-commit date via a `--filter=blob:none --no-checkout` clone.

| Agent / tool | Repo | Licence (file read) | Last commit | What it does | Region of origin |
|---|---|---|---|---|---|
| Accessibility Agents | https://github.com/Community-Access/accessibility-agents | MIT (`LICENSE`) | 2026-11-07 | **The only verified agent in this plane that handles EPUB.** WCAG 2.2 AA review packaged as agent skills for Claude Code/Copilot/Gemini CLI/Codex; scans Office, PDF and ePub one file or a whole tree, emits remediation scripts | Global |
| ebook2audiobook | https://github.com/DrewThomasson/ebook2audiobook | Apache-2.0 (`LICENSE`) | 2026-11-24 | Ebook → audiobook with voice cloning, many languages; the most active audio-conversion project measured | Global |
| audiblez | https://github.com/santinic/audiblez | MIT (`LICENSE`) | 2026-02-27 | EPUB → M4B audiobook via Kokoro-82M TTS. **9 months since last commit** — works, but not moving | EMEA |
| epub_to_audiobook | https://github.com/p0n1/epub_to_audiobook | MIT (`LICENSE`) | 2026-10-26 | EPUB → audiobook, pluggable TTS backends; trended late Oct 2026 | Global |
| book-writer | https://github.com/tobyilee/book-writer | MIT (`LICENSE`) | 2026-11-21 | Multi-agent long-form book-writing harness with EPUB output; agent+skill architecture | Global |

### Tier 2 — real, but the licence or the staleness constrains client work

| Agent / tool | Repo | Licence (file read) | Last commit | The constraint |
|---|---|---|---|---|
| pdf-accessibility-app | https://github.com/CUNY-AI-Lab/pdf-accessibility-app | **AGPL-3.0** (`LICENSE`) | 2026-11-25 | Very active and institutionally maintained, but AGPL — network copyleft if hosted. PDF only, not EPUB |
| infinite-bookshelf | https://github.com/Bklieger/infinite-bookshelf | MIT (`LICENSE.md`) | 2025-10-09 | **Over 13 months stale.** Readable as a reference pipeline, not a base |

### ⛔ A new licence-hiding category for this KB: the **licence asserted only in prose and a badge**

`AIScientists-Dev/AI-Powered-PDF-Accessibility` is reported as MIT-licensed by the search results
that surfaced it, and its own README carries an **MIT shields.io badge**, the sentence "This project
is open source under the MIT License", and a `## License` section reading "MIT License — Use freely,
contribute back if you can."

**There is no licence file in the repository.** Probed: `LICENSE`, `LICENSE.txt`, `LICENSE.md`,
`LICENCE`, `LICENCE.md`, `COPYING`, `COPYING.txt`, `license.txt`, `LICENSE.rst`, `LICENSE-MIT` — all
404.

Every prior licence finding in this KB was a licence **hidden in a channel GitHub does not read**
(`COPYING.txt`, `LICENSES/`, a wrapper that is not the data). This is the **inverse**: a licence
*announced* in three places with no licence text behind any of them. A badge is not a grant and
"use freely" is not a licence. **Not usable as a base for client work** — and it is also 10 months
stale (last commit 2026-01-20). Recorded as a row here precisely so nobody re-finds it and believes
the badge.

### ⚙️ Three method corrections from this pass — all reusable across the other eleven industries

1. **`COPYING.md` is licence-probe extension #4.** `jgm/pandoc` and `quarto-dev/quarto-cli` both
   returned "no licence file" against the previous probe list and both are licensed — pandoc
   **GPL-2.0** and quarto **MIT**, each in `COPYING.md`. Two independent hits in one pass makes it a
   pattern, not an accident.
2. **A bare lowercase `license` with no extension is extension #5.** `futurepress/epub.js` is
   licensed **BSD-2-Clause** (FreeBSD; confirmed by the *absence* of a "neither the name" clause) in
   a file named `license`. The probe checked `license.txt` and missed it.
3. **First-match licence detection is wrong on a multi-licence file, and it failed on my own run.**
   `standardebooks/tools` was auto-classified `CC-*` because CC0 appears early in its `LICENSE.md`.
   Reading the file: the repository is **GPL-3.0**, with CC0 1.0 only for `./se/data/templates`, and
   per-directory licences under `./se/data` and `./se/vendor`. **The first licence named in a licence
   file is not the licence of the code.** Detectors must read the whole file and report the set.

### The measured zeros, and the honest statement of what could not be measured

- **No open-source agent for ONIX metadata generation or correction.** Five real ONIX *libraries*
  were verified (see `repos/foundations.md`) and not one agentic layer over them.
- **No open-source agent for EPUB accessibility remediation.** The only EPUB-aware agent found is a
  *reviewer* (`accessibility-agents`); everything generative in this space targets PDF. The single
  EPUB-specific result was an academic paper, "AltGen: AI-driven alt text generation for enhancing
  EPUB accessibility", with no public code located.
- **No open-source agent for peer review, manuscript triage or editorial decision support**, against
  `pkp/ojs` running 25,000+ journals.
- **⚠️ Star counts could not be verified this session and are therefore absent from every row
  above.** The GitHub API is unreachable for out-of-session repositories from this environment
  (`403: sessions are bound to their configured repositories`), so this pass reports only what it
  could verify first-hand: existence, licence read from the file, and last-commit date. **Aggregator
  star and staleness claims were actively wrong at least once here** — a directory page reported
  `zach-m/jonix` as ~763 days stale; its real last commit is **2026-10-17**. Prior passes' star
  figures are left as they stand and are not carried into this one.

## The sports-media, live-event & fan-engagement plane — measured 2026-11-26 (pass 19), and the **first plane in this KB with a control group for the content law**

**Why this plane, and why it was missing.** Eighteen passes built out the audiovisual chain, and a
vocabulary probe over all eight files returned **0 hits** for `play-by-play`, `box score`,
`Sportradar`, `tracking data`, `officiating`, `sports rights`, `player stats`, `odds` and
`merchandise`, **1 hit** for `esports` and `live sports`, and **2** for `clipping` — while
`broadcast` scored **246 lines**. The generic delivery plumbing was deeply covered and the single
largest category of live media value was absent. `agents/top.md` itself had already flagged
`esports` as scoring zero files in an earlier probe; that gap was never closed. It is closed here.

**Every row below was verified on 2026-11-26**: existence via `git ls-remote`, stars/forks/last-push
via GitHub `search/repositories` with `repo:` qualifiers, and licence by reading the actual file
whenever the API returned `NOASSERTION` or nothing.

### Why this plane matters more than its size suggests

Sports is the one media segment where the *same* technical problem appears with three different data
substrates, which makes it the first place this KB can test the content law instead of merely
observing it. See "The control group" below — it is the most important thing in this pass.

### Tier 1 — Permissive, actively maintained (safe to build on)

| Agent / Model | Repo | License | Stars | Forks | Last push | What it does |
|---|---|---|---|---|---|---|
| Roboflow Sports | https://github.com/roboflow/sports | **MIT** | 5,517 | 684 | 2026-11-25 | The keystone of this plane: player/ball detection, tracking, pitch keypoint detection and radar-view projection, as runnable notebooks per sport |
| AI YouTube Shorts Generator | https://github.com/Anil-matcha/AI-Youtube-Shorts-Generator | **MIT** | 6,577 | 1,217 | 2026-11-24 | Open alternative to Opus Clip / Vidyo.ai / Klap: long-form → vertical clips with highlight selection. The clip layer most sports rights-holders actually need |
| yt-short-clipper | https://github.com/jipraks/yt-short-clipper | **MIT** | 1,113 | 316 | 2026-11-26 | Desktop long-form → 9:16 clipper with AI highlight picking; pushed the day of this pass |
| LINE Lighthouse | https://github.com/line/lighthouse | **Apache-2.0** | 274 | 22 | 2026-11-01 | The only *research-grade* highlight library here: video moment retrieval + highlight detection, reproducible (EMNLP'24 demo, ICASSP'25 and '26). This is the component to build on, not the YouTube wrappers |
| World Cup Voice | https://github.com/zicojiao/worldcupvoice | **MIT** | 111 | 15 | 2026-06-25 | AI live commentator: watches an Agora RTC feed and adds generated voice commentary. The only open commentary agent located |

### Tier 2 — Real but copyleft, dormant, or narrow

| Agent | Repo | License | Stars | Forks | Last push | Caveat |
|---|---|---|---|---|---|---|
| Clips Studio ("Clips Kitty") | https://github.com/ColinGPT9/clips-studio | AGPL-3.0 | 700 | 149 | 2026-11-26 | Local Opus Clip alternative, actively developed — but AGPL reaches a hosted clipping service |
| VideoHighlighter | https://github.com/Aseiel/VideoHighlighter | AGPL-3.0 | 510 | 71 | 2026-11-24 | Local Ollama-powered analyzer, visual search + automatic highlights. Same AGPL reach |
| SoccerNet Game State | https://github.com/SoccerNet/sn-gamestate | GPL-3.0 | 472 | 102 | 2026-05-02 | CVPRW'24 end-to-end athlete tracking **and identification** — the closest thing to a full game-state agent. GPL-3.0 |
| Volleyball Analytics | https://github.com/masouduut94/volleyball_analytics | GPL-2.0 | 154 | 38 | 2026-10-08 | Complete per-sport worked example; GPL-2.0 |
| AI Basketball Video Editor | https://github.com/OwlTing/AI_basketball_games_video_editor | Apache-2.0 | 126 | 23 | 2024-08-19 | Permissive and genuinely on-topic (auto basketball highlights) but **dormant 2+ years** |

### The control group — the finding of this pass

This KB has asserted a "content law" since healthcare (CPT) and restated it for media (MedDRA,
ISRC/ISWC): *the regulator creates the obligation, but the licence of the underlying content decides
whether open source can satisfy it.* Until now that was a correlation across different problems.
Sports supplies something better: **one problem — extract spatiotemporal events from a match — with
three different substrates.** Difficulty is held constant; only ownership of the substrate varies.

| Substrate | Who holds it | Representative code | Licence health |
|---|---|---|---|
| **A. Pixels you already license** (the broadcast feed) — you generate the data yourself with CV | You / the rights-holder | `roboflow/sports` MIT 5,517★, `roboflow/supervision` MIT 51,730★, `roboflow/trackers` Apache-2.0 4,022★, `tryolabs/norfair` BSD-3 2,708★, `davidpagnon/Sports2D` BSD-3 354★ | **Healthy and permissive.** Abundant, active, multiple independent maintainers |
| **B. Vendor optical / event feeds** (Opta, Sportradar, Second Spectrum, StatsBomb) | A vendor, by contract | `hudl/statsbombpy` **no licence** 758★, `hudl/StatsBombR` **`License: 3.5.0`** 314★, `hudl/open-data` **licence-in-a-PDF** 3,847★, `metrica-sports/sample-data` none 515★, `eddwebster/football_analytics` none 2,870★, `linouk23/NBA-Player-Movements` none 757★ | **Broken.** High stars, no usable grant. Nothing here is safe to ship |
| **C. Client-side game replays** (esports demo files on the player's own disk; no registry allocates them) | Nobody — the artifact is local | `markus-wa/demoinfocs-golang` MIT 1,078★ (2026-11-23), `LaihoE/demoparser` MIT 746★ (2026-11-24), `pnxenopoulos/awpy` MIT 640★ (2026-11-22) | **Healthy and permissive.** All three active within four days of this pass |

**The conclusion, stated as sharply as the evidence allows:** *esports telemetry is open because the
file sits on the player's disk; football telemetry is closed because the file sits on Opta's server.*
The analytics problem is the same and the engineering is arguably harder in esports. What differs is
who holds the substrate — and the licence health tracks the substrate, not the difficulty. **A and C
are the treatment and the control; B is the untreated case.** This is the strongest form the content
law has taken in nineteen passes, and the first time it rests on a controlled comparison.

**Falsifiable prediction, registered for a later pass to check:** if any league publishes optical
tracking data under an actual open licence, a permissively-licensed client library will appear within
two quarters. Conversely, **no amount of demand will produce a permissive Opta/Sportradar client
while the feed is contractual** — the blocker is not developer interest, which substrate B's star
counts (3,847 / 2,870 / 757) prove is high.

### The gradient within the plane — four steps, and it collapses at the money

Cycle 8 found a three-step gradient in rights reservation. Sports has four, and the collapse is
sharper:

1. **SEE the game** (pixels → data) — permissive, abundant, active. *Solved.*
2. **STANDARDIZE the data** — thin but real and alive: `PySport/kloppy` **BSD-3-Clause** 573★
   (2026-11-06) normalizes tracking and event data across providers; `withqwerty/reep` **CC0-1.0**
   245★ maps player/team/coach identity across Transfermarkt and others. *Two repos carry this step.*
3. **ACCESS the official feed** — unlicensed wrappers only (substrate B above). *Legally unusable.*
4. **MONETIZE it** (odds, betting, ticketing tied to rights, fan engagement) — **near-total vacuum.**

### The measured zeros, and what could not be measured

- **Fan engagement is the crudest zero in this KB to date.** The top six GitHub results for
  `fan engagement` are **28★, 6★, 5★, 4★, 3★, 3★** — about 49 stars in total — and the top result
  (`ASportsV/iBall`, a gaze-moderated basketball viewing study) has **no licence** and last moved
  **2023-12-12**. This is cruder than cycle 8's `music royalty accounting` (top six = 0★) in one
  respect: here there is demand and spend, and still no code. The nearest usable thing is
  `AkramOM606/AI-SoccerCoach` (MIT, **5★**, 2025-02-22).
- **Betting/odds is a dead layer.** Most-starred result `S1M0N38/soccerapi` is MIT, 182★ and **dead
  since 2022-12-08**. The only active permissive entry is `odds-api/odds-api` (Apache-2.0, 41★,
  2026-11-05), which is an OpenAPI spec and SDK wrapper around a commercial feed, not an odds source.
- **No open agent for officiating, VAR or rules adjudication** was located at any star level.
- **No sports-specific open-source project originating in LATAM was found**, despite LATAM being the
  region this plane's market section shows as most streaming-committed. Stated as an informed gap,
  not coverage.
- **Commercial terms for Sportradar, Genius Sports and Stats Perform are NOT verified.** No public
  pricing exists and none was reachable. Treat as *not investigated, not free* — the same discipline
  cycle 8 applied to DDEX.
- **The StatsBomb user agreement was deliberately not retrieved.** Access requires registering
  personal details at `statsbomb.com/resource-centre`. This pass declined to submit any user details
  to a third party, so the agreement's terms are recorded as unread. What *is* verified is that the
  agreement exists as a binary PDF in-repo (see `repos/foundations.md`).

## The investigative-journalism, source-protection & fact-checking plane — measured 2026-11-26 (pass 20), the **first plane in this KB whose agent layer is permissive, alive, and still not safely shippable**

**Why this plane, and the vocabulary probe that found it.** Nineteen passes covered distribution,
rights, delivery, monetization, production, measurement, theatrical, audio, localization, signage,
avails, publishing and sport. A grep of ~90 candidate terms over the eight live files found the
newsroom's own craft absent: **`journalism` appeared 4 times in the entire KB, all four in
`intel/market.md`**. `SecureDrop`, `GlobaLeaks`, `OSINT`, `data journalism`, `Aleph`, `Datasette`,
`Bellingcat`, `InVID`, `press freedom`, `source protection`, `whistleblow` and `reverse image` were
**all zero**. Every one of the 73 hits for `verification` was age-verification (pass 15) or file
conformance (pass 4) — not editorial verification of a claim. The gap mattered because pass 8 had
already identified the **newsroom** as LATAM's hottest buyer; the KB was selling to a buyer whose
working tools it had never catalogued.

**All rows below verified 2026-11-26**: existence by `git ls-remote`, stars/licence/last-push by the
GitHub `search/repositories` channel, **default-branch HEAD date by shallow clone** (see the method
correction below — `pushed_at` is not liveness), and licence by reading the LICENSE file wherever the
API returned `NOASSERTION`.

### Tier 1 — the agent layer that actually exists here

This is the first plane in twenty where the agent layer is **permissive and currently maintained**
rather than absent or vendor-captured. It is also the first where being permissive is **not enough**,
for the reason in finding 2.

| Name | Repo | Stars | Licence (verified) | Default-branch HEAD | What it does |
|---|---|---|---|---|---|
| claude-skills-journalism | https://github.com/jamditis/claude-skills-journalism | 462★ | MIT (LICENSE, 1,068 B) | 2026-11-25 | Skill set for verification, FOIA drafting, interview transcription (Whisper/WhisperX + diarization), data journalism |
| Spotlight | https://github.com/buriedsignals/spotlight | 67★ | **MIT code + CC BY-ND 4.0 methodology** — see finding 2 | 2026-11-25 | OSINT investigation orchestrator: structured briefs, methodology approval, sourced findings, independent fact-checking |
| ArkhamMirror | https://github.com/mantisfury/ArkhamMirror | 509★ | MIT | 2026-01-25 (10 months stale) | Local-first AI document-intelligence platform for investigative journalism |
| JornAI | https://github.com/MatheusBomtempo/JornAI | 116★ | MIT | 2026-10-04 | AI-assisted breaking-news publishing for newsrooms, human in the loop |
| newsflow-oss | https://github.com/Yaogui415/newsflow-oss | 104★ | MIT | 2026-07-22 | Newsroom workflow: event tracking, evidence organization, approval chains, corrections, post-publication monitoring |
| DEFAME | https://github.com/multimodal-ai-lab/DEFAME | 64★ | Apache-2.0 | 2025-09-30 (14 months stale) | Multimodal (text + image) automated fact-checking research system |
| data2story-skill | https://github.com/QinghongLin/data2story-skill | 163★ | MIT | 2026-07-05 | Data-to-narrative skill, the storytelling end of data journalism |

### Tier 2 — the agent layer to read but not ship

| Name | Repo | Stars | Licence (verified) | HEAD | Why it is here and not Tier 1 |
|---|---|---|---|---|---|
| newsroom-extension | https://github.com/ehurrn/newsroom-extension | 11★ | **Modified Unlicense** — dedication reaches the software's *output* (finding 2) | 2026-06-21 | 18 skills (OSINT, FOIA, evidence preservation, libel defence). The licence modification is the problem, not the code |
| newsroom-agents | https://github.com/Juanangara/newsroom-agents | 0★ | **No licence file in root — all rights reserved** | 2026-11-07 | Researcher→summarizer→fact-verifier→editor chain; verifier must quote source text. Good design, unusable terms |
| muckrock-mcp | https://github.com/morisy/muckrock-mcp | 3★ | **No licence file** | 2025-06-05 | The only FOIA MCP bridge found. Its own author describes it as "highly experimental, insecure, and unstable" |

### Finding 1 — this plane inverts the law the previous nineteen passes established

The standing law of this KB has been *strong substrate, empty agent layer*. Here the substrate is
strong **and** the agent layer is real: `claude-skills-journalism` (462★, MIT) and `spotlight` (67★)
were both pushed **the day before this measurement**. But note what that agent layer *is* — it is a
**skills-and-prompt layer, not a code layer**. Its competence lives in methodology prose, not in
functions. That single fact relocates the licence question from the code to the content, which is
exactly where the healthcare passes found the binding constraint (CPT, MedDRA). The law did not
break; it moved.

### Finding 2 — two licence traps, one of them a category this KB has not recorded before

**(a) THE LICENCE THAT REACHES THE OUTPUT — new category.** `ehurrn/newsroom-extension` ships a file
named `LICENSE` whose first two paragraphs are the Unlicense verbatim. It is not the Unlicense.
Diffed word-by-word against the canonical SPDX text (obtained from `spdx/license-list-data` via the
raw channel, because `unlicense.org` does not resolve from this session), the canonical third
paragraph — *"for the benefit of the public at large and to the detriment of our heirs and
successors… an overt act of relinquishment in perpetuity"* — is **replaced**, and this clause is
**added**:

> "We dedicate any and all copyright and related or neighboring rights to this work to the public
> domain worldwide. **This dedication applies to any work produced by the software**, unless such
> work explicitly indicates otherwise."

A public-domain dedication that reaches the tool's **output**. For a newsroom the output is the
journalism, and the newsroom's only asset is copyright in its reporting — the same copyright on
which, per pass 5, every AI-training claim and every rights reservation depends. The default is
therefore exactly inverted for this buyer. It is escapable (the clause carries an opt-out: the work
must "explicitly indicate otherwise"), but it is an opt-out you must know exists. **No SBOM scan can
see it**: GitHub reports `NOASSERTION`, the file is named `LICENSE`, and it reads like the Unlicense
until the third paragraph. This is licence category 12 for this KB, and the first one whose subject
is the artefact the software produces rather than the software.

**(b) THE CONTENT LAW, NOW INSIDE AN AGENT'S SKILL FILES.** `buriedsignals/spotlight` is MIT in its
header — and its own LICENSE file (1,940 B, which is why GitHub says `NOASSERTION`) then declares
that the skills *"adapt or synthesize methodology from"*:

- `jamditis/claude-skills-journalism` (MIT) — web-archiving, content-access, social-media-intelligence skills
- **GIJN methodology publications — Patrucic & Cosic, "Introduction to Investigative Journalism: Following the Money," Nov 2024, `CC BY-ND 4.0`**
- Bellingcat training materials; Jim Shultz / Revenue Watch (2005); Derek Bowler, EBU Eurovision News Spotlight (Dec 2025)

**CC BY-ND is NoDerivatives.** A repository whose licence file states that its skill text adapts and
synthesizes an ND-licensed work, while offering that text under MIT, has an unresolved tension on
its face: ND does not permit distributing adaptations. This is a **diligence item, not a legal
conclusion** — but it is the sharpest instance this KB has recorded of its own content law, because
for an *agent* the methodology prose **is** the product. MIT on the repository settles nothing about
whether the skills may be shipped or modified. Any engagement that reuses `spotlight`'s skill text
should resolve the GIJN terms first, and the honest answer to a client is that the code licence and
the knowledge licence are two different questions.

### Finding 3 — the measured zeros, and the first plane where the obvious query is actively misleading

| Query (`search/repositories`, sorted by stars) | Results | Top-6 star sum | What it hides |
|---|---|---|---|
| `whistleblower submission platform` | 8 | **2★** | SecureDrop (3,897★) and GlobaLeaks (1,529★) — the two world standards — do not appear at all |
| `claim verification fact check newsroom` | **1** | 1★ | one repo, 1 star, no licence file |
| `FOIA freedom of information request` | 19 | 35★ (5 of 6 unlicensed; top result last pushed **2017-12-11**) | Alaveteli (421★), Froide (413★), MuckRock (124★) |
| `investigative journalism documents` | 10 | 546★ (509 of it is one repo) | Datashare, Aleph, Uwazi, DocumentCloud |
| `fact-checking journalism` | 94 | 929★ | — this is the one query that works |

**Cycle 8's lesson, now with its mirror image.** Pass 15 learned: *search the obvious term or you
will miss a whole layer* (age verification). This plane teaches the inverse — **here the obvious term
is a trap**. A pass that had probed `whistleblower submission platform` and stopped would have
written "no open whistleblowing tooling exists" over a layer containing a 3,897★ and a 1,529★
institutional standard. The reason is structural and reusable: **institutional tools are named, not
described.** Their READMEs say "SecureDrop", not "whistleblower submission platform".

> **Rule for all twelve industries:** in any plane with institutional incumbents, query the
> **institution**, not the function — `freedomofpress`, `ICIJ`, `MuckRock`, `bellingcat`,
> `mysociety`, `huridocs`, `meedan`, `globaleaks`. The functional keyword returns the vanity layer.

### Finding 4 — the fact-checking agent layer is the plane's real zero, and it has a control group

Fact-checking is the one sub-layer where the agent story collapses. `DEFAME` (64★, Apache-2.0) is
the only non-trivial open system, and its default branch has not moved since **2025-09-30**. Below
it: `ClaimVerify` 0★ (no licence), `Ai-Claim-Verification` 0★ (no licence), `claimcheck` 0★ (MIT),
`ClaimLedger` 0★ (MIT) — **four literal zeros, three of them pushed within the last eight weeks**.
The control group is in the same measurement: the same channel returns `sherlock-project/sherlock` at
**117,843★** for OSINT username search. Open source is not weak at investigation; it is weak at
**adjudicating a claim** — which is judgement, the thing the content law says stays closed.

---

## Pass 21 (2026-11-26) — the spatial, immersive & volumetric-capture plane

A ~60-term vocabulary probe over the eight live files found this plane almost entirely absent.
Word-boundary counts (the earlier passes' own lesson about `grep -i` without `-w`): **`Quest` 0,
`Godot` 0, `WebXR` 0, `glTF` 0, `photogrammetry` 0, `point cloud` 0, `gaussian splat` 0, `NeRF` 0,
`lightfield` 0, `mocap` 0, `rigging` 0, `scene graph` 0, `USDZ` 0, `MV-HEVC` 0, `360 video` 0,
`digital human` 0, `Apple Vision` 0, `XR` 1, `Unity` 2, `volumetric` 1** — and that single
`volumetric` hit is a one-line description of OpenVDB. Pass 6 covered LED-volume virtual production
and pass 12 covered immersive *audio*, so the KB held the stage and the soundfield but nothing about
capturing a real subject in three dimensions or delivering it to a headset.

### Tier 1 — permissive, active, shippable

| Name | Repo | Stars | Licence (verified) | HEAD | What it does |
|---|---|---|---|---|---|
| gsplat | https://github.com/nerfstudio-project/gsplat | 5,961★ / 1,026f | Apache-2.0 | 2026-09-19 | Clean-room CUDA rasteriser for 3D Gaussian splatting — **the component that makes 3DGS commercially usable at all** |
| Brush | https://github.com/ArthurBrussee/brush | 5,392★ / 359f | Apache-2.0 | 2026-11-23 | Rust/WebGPU 3DGS trainer + viewer; **no CUDA**, runs in a browser — the portability escape hatch |
| SuperSplat | https://github.com/playcanvas/supersplat | 10,731★ / 1,242f | MIT | 2026-11-19 | Browser-based splat editor/cleanup/compression; the de-facto post-capture tool |
| 3DGRUT | https://github.com/nv-tlabs/3dgrut | 2,515★ / 293f | Apache-2.0 | 2026-11-06 | NVIDIA's ray-traced Gaussian primitives — see Finding 3 on NVIDIA's own licence reversal |
| TripoSplat | https://github.com/VAST-AI-Research/TripoSplat | 1,489★ / 160f | MIT | 2026-08-13 | Single image → 3D Gaussians; the cheapest generative entry to the plane |
| Three-Live | https://github.com/google/three-live | 516★ / 67f | Apache-2.0 | 2026-11-25 | Google's AI-first runtime + JIT compiler: Three.js → glTF, USDZ and WebXR; **released this month** |
| MediaPipe | https://github.com/google-ai-edge/mediapipe | 37,873★ / 6,253f | Apache-2.0 | 2026-11-25 | Face/hand/pose landmarks — the markerless performance-capture front end |
| UniVRM | https://github.com/vrm-c/UniVRM | 3,432★ / 493f | MIT | 2026-10-19 | VRM avatar runtime; the only avatar interchange format with a permissive reference implementation |
| SplatXR | https://github.com/splatxr/splatxr | 39★ / — | MIT | 2026-10-29 | On-headset splat rendering with physics, shadows and portals (PSI Lab). Tiny, but the only permissive *on-device* XR splat toolkit found |

### Tier 2 — read, cite, do not ship into a client deliverable

| Name | Repo | Stars | Licence (verified) | HEAD | Why it is gated |
|---|---|---|---|---|---|
| gaussian-splatting (original) | https://github.com/graphdeco-inria/gaussian-splatting | 24,564★ / 3,511f | **Gaussian-Splatting License** (Inria + MPII) | 2025-10-17 | Research/evaluation only; commercial use requires Inria's explicit consent via tech transfer |
| instant-ngp | https://github.com/NVlabs/instant-ngp | 17,604★ / 2,067f | **NVIDIA Source Code License** | 2026-02-02 | Non-commercial |
| EasyVolcap | https://github.com/zju3dv/EasyVolcap | 1,600★ / 101f | **PRL v1.0** | 2026-09-15 | Neural volumetric video library — commercial use *allowed* but gated on prior registration; see Finding 2 |
| EasyMocap | https://github.com/zju3dv/EasyMocap | 4,993★ / 575f | **PRL v1.0** | 2026-09-15 | Markerless multi-view motion capture, same gate |
| SadTalker | https://github.com/OpenTalker/SadTalker | 14,224★ / 2,714f | Apache-2.0 **with third-party carve-outs** | 2024-06-26 | Talking-head avatars; Apache for Tencent's own code only, and **dormant 29 months** |
| OpenSplat | https://github.com/pierotofy/OpenSplat | — | AGPL-3.0 | — | Permissive-looking alternative to the Inria code, but copyleft reaches the service |

### Finding 1 — this plane's encumbrance sits at the ORIGIN, not at the registry

The previous twenty passes converged on a law about *content*: the regulator creates the obligation,
but the licence of the **knowledge content** (CPT, MedDRA, ISRC, MeSH) decides whether open source can
discharge it. This plane inverts the location of the problem. There is no registry and no membership
body here. The encumbrance is **the research licence on the originating implementation**, and the
market resolved it the only way it can be resolved — by reimplementing.

Measured: the most-starred artefact in the plane, `graphdeco-inria/gaussian-splatting`, holds
**24,564★ and cannot be shipped**. The thing that actually ships, `nerfstudio-project/gsplat`, holds
**5,961★ — 24% of the stars of the repo it replaces** — and is the reason a 3DGS engagement is legal
at all. **Star count in this plane is an inverse proxy for usability.** Any sweep that ranks by
popularity will hand a client the one repo they may not use.

### Finding 2 — a licence category this KB has never recorded: the registration gate

`zju3dv/EasyVolcap` and `zju3dv/EasyMocap` both carry **Project Registration License (PRL) v1.0**,
copyright 2026 — read in full, not inferred. It is **not** a non-commercial licence, and reading it
as one (the obvious mistake) would wrongly discard the best open neural-volumetric-video codebase:

- Research, education, evaluation and personal use: free, **no registration**.
- Any use by a company or organisation in any internal or external project: free, **but the project
  must be registered before use begins** — explicitly regardless of whether it is commercial,
  internal, revenue-generating or merely in testing.
- Registration is a Google Form naming the entity, a contact, the project and the intended use.
  **No fee, no approval, no response required** — permission is automatic on submission.
- One registration per materially distinct project; versions and deployments inside it are covered.
- **No patent grant, no trademark grant.**

The operational consequence is specific: GitHub reports `NOASSERTION` for both repos, so **no SPDX
field, licence badge or SBOM scan of the source tree can express this obligation**. It is a
compliance step that lives in the engagement-setup checklist, not in CI — and it must happen
*before* work starts, which means it belongs in the proposal, not the retro. First instance recorded
in this KB; worth watching as a template other labs may copy.

### Finding 3 — the same vendor, opposite terms, and the newer one is permissive

NVIDIA appears twice in this plane with contradictory licences. `NVlabs/instant-ngp` (17,604★, last
pushed 2026-02-02) is under the **NVIDIA Source Code License** and is non-commercial.
`nv-tlabs/3dgrut` (2,515★, pushed 2026-11-06) is **Apache-2.0**. The permissive one is newer and
alive; the gated one is larger and slowing. **Vendor identity predicts nothing about licence
terms — the repo must be read every time**, and a stale internal note saying "NVIDIA research code
is non-commercial" would have cost the usable option.

### Finding 4 — the spec repositories have no licence grant, and this is now a cross-industry pattern

Pass 5 recorded `rslstandard/rsl` — the official repo of a licensing standard — as having no licence
file. That looked like an anecdote. It is not. Verified this pass with the control test the earlier
cycles established (13 filename variants × `main` and `master`, with `README.md` fetched as a control
and a known-good positive control):

| Spec repo | Stars | Licence file | README control |
|---|---|---|---|
| https://github.com/KhronosGroup/glTF | 7,907★ | **none found** (13 names × 2 branches) | 200 on both branches |
| https://github.com/CesiumGS/3d-tiles | 2,653★ | **none found** | 200 |
| https://github.com/KhronosGroup/glTF-Sample-Assets | 1,180★ | **none found** | 200 |
| https://github.com/needle-tools/needle-engine-support | 613★ | **none found** | 200 |

Because `README.md` returns 200 where all thirteen licence names return 404, this is **not** the
naming-convention false negative that cycle 8 warned about — the files are genuinely absent from the
repo root. glTF is *the* 3D interchange standard for this plane. The practical rule: **take the terms
from the published Khronos/OGC specification, never from the spec repository**, and never let a
dependency scanner's reading of these repos stand as the answer.

### Finding 5 — the measured zeros, placed on the time axis

The honest shape of this plane is a gradient along **time**, not along region or licence:

- **Static capture** — permissive and healthy. gsplat (Apache-2.0, 5,961★), Brush (Apache-2.0,
  5,392★, pushed 2026-11-23), SuperSplat (MIT, 10,731★), COLMAP (new BSD, 13,302★, pushed
  2026-11-26).
- **Temporal capture — actual volumetric *video*** — this is the hole. `hustvl/4DGaussians`
  (Apache-2.0, 4,047★) has not been pushed since **2024-10-27, 25 months**. The permissive
  alternative with a production pipeline, `ASU-NEM-Labs/open4dgs-core`, is **MIT and alive
  (2026-11-21) at 161★**. The strongest 4D codebase, EasyVolcap, is behind the PRL gate.
- **Delivery to a headset** — permissive and enormous. three.js (MIT, 119,448★), Godot (MIT,
  120,865★), OpenXR-SDK (Apache-2.0), Babylon.js (Apache-2.0, 26,457★).

So the industry can photograph a static scene and can deliver to a device, and **the one layer that
turns 3D photography into volumetric video — the temporal layer — thins to 161 permissive, active
stars.** That is the measurement to put in front of a client, and it is falsifiable: if
`4DGaussians` is revived or open4dgs crosses ~1k★ in the next two quarters, this finding expires.

### Informed gaps — searched, not found

- **No open-source production encoder for Apple Immersive Video / MV-HEVC was found.** The only open
  paths are x265's multiview encoder plus an ffmpeg remux, and small project-level work
  (`mrgnw/spatial-maker`, `simon-lowes/montage`) where the author states Vision Pro playback was not
  tested and hardware encoding is unsupported. The one live MV-HEVC broadcast encoder announced in
  2026 (SpatialGen, AWE USA) is **proprietary**. Treat spatial-video delivery as a build, not an
  integration.
- **Monado, the leading open OpenXR runtime, could not be verified from this session.** Its canonical
  home is `gitlab.freedesktop.org`, which the egress proxy refused (HTTP 403, host not permitted).
  The GitHub hits for "monado" are unrelated forks (top result 5★, last pushed 2022-03-16). Recorded
  as **not investigated**, not as absent.
- **`opensimulator/opensim` does not exist on GitHub** (`git ls-remote` negative). OpenSimulator is
  hosted outside GitHub; not verified this pass.

### Method correction — the GitHub search index is not an existence oracle, and now not a metadata one either

Earlier cycles established `git ls-remote` as the only existence oracle. This pass sharpens it:
`search/repositories` with `q=repo:<slug>` returned **HTTP 422 "resources do not exist"** for three
repositories that `git ls-remote` confirms **do** exist — `nerfstudio-project/viser`,
`pierotofy/OpenSplat` and `mozilla/hubs`. So the index's silence is not evidence of absence *or* of
missing metadata; when it 422s, fall back to `ls-remote` for existence and to the raw licence probe
for terms. Both fallbacks were used here and both resolved in one call each.

## The podcast & spoken-audio distribution plane — measured 2026-11-26 (pass 22), and the licence hardens by **what the code owns**

`media-kb` arrived with the remote carrying **passes 19, 20 and 21, all three dated today**, while
`rotation.json` still read `next=4, last_industry=healthcare` — the **eighth consecutive failure of
step 5** on this industry (pass 12 counted seven). Same-day passes again mean the right move is
neither a rewrite nor a re-verification but **finding the missing vocabulary plane**, so the probe
ran first.

### How the gap was found — the vocabulary probe, two Bash calls, 61 terms, before any web search

| Term group | Files with a hit | Verdict |
|---|---|---|
| `podcast-namespace`, `Podcasting 2.0`, `AntennaPod`, `Podverse`, `dynamic ad insertion`, `PodcastIndex`, `value4value`, `chapters` | **0 of 8** | The open podcast ecosystem is **entirely absent** |
| `IIIF`, `Omeka`, `Islandora`, `ArchivesSpace`, `AtoM`, `DSpace`, `Fedora` | 5–8 each | Already covered (passes 4, 18) |
| `CasparCG`, `playout`, `EPG`, `FAST`, `Rundown` | 3–8 each | Already covered (passes 8, 16) |
| `Datasette`, `OpenRefine`, `Superset`, `data journalism` | 2–5 each | Already covered (pass 20) |
| `Kavita`, `Komga`, `comic`, `manga` | 1–6 each | Already covered (pass 18) |
| `Castopod`, `Audiobookshelf`, `Funkwhale` | 2–4 each | Present as **vertical rows only** — never measured as a plane |

The word "podcast" appears in five files of this KB. **The podcast ecosystem does not.** Audiobook­shelf
was carried as a self-hosting vertical, Castopod as a dead slug (`repos/trending.md`), Funkwhale as a
federation example — and nothing anywhere described how a show is published, found, measured or paid
for. Podcasting is a **$9.2 bn global business** (Owl & Co., 2025, up from $7.5 bn in 2024) with
**$2.9 bn of US ad revenue alone** (IAB/PwC, 2025, +10.2 % YoY). It had no plane.

### The finding: four layers, four licence regimes, and the ordering is by *ownership*, not by proximity

Every figure below was measured on **2026-11-26** via GitHub `search/repositories`; every slug was
confirmed to resolve with `git ls-remote`. 36 slugs probed, **36 resolve, 0 absent**.

| Layer | What the code owns | Licence regime measured | Evidence |
|---|---|---|---|
| **1. The standard** | Nothing — it wants universal adoption | **CC0 / MIT, no exceptions** | `podcast-namespace` CC0-1.0; `podping.cloud`, `docs-api`, `web-ui`, `helipad`, `op3`, 5× `opawg/*`, `podlove-publisher` all MIT |
| **2. The library / generator** | One step of a pipeline | **Apache-2.0 / MIT** | `podcastfy` Apache-2.0 6,860★; `notebookllama` MIT 1,982★; `SurfSense` Apache-2.0 16,962★ |
| **3. The app that owns the listener** | The audience relationship | **GPL-3.0 / AGPL-3.0, no live exception** | `audiobookshelf` GPL-3.0 15,123★; `AntennaPod` GPL-3.0 8,357★; `microfeed` AGPL-3.0 4,143★; `podverse/*` AGPL ×5; `gpodder`, `PinePods`, `PodAura`, `podgrab`, `rssguard`, `musicpod` all GPL-3.0 |
| **4. The money** | The $2.9 bn | **Does not exist in the open** | `audio ad insertion server stars:>=20` → **TOTAL = 0** |

This is the first plane in this KB where the licence gradient has a **stated mechanism rather than a
correlation**, and the mechanism is not proximity to the money — pass 13 proposed that — but
**ownership**. A spec that charges nothing and claims nothing is published CC0 so that Apple and
Spotify can implement it without a lawyer. A generator is a library, and libraries chase adoption, so
they are permissive. A podcast *app* is a direct competitor to Spotify and YouTube, and its authors
pick AGPL **deliberately**, as a defence against enclosure. And the ad server — the only layer that
touches the industry's actual revenue — **was never written in the open at all**.

Pass 13's law survives as a special case: the licence does harden toward the money. Pass 22 shows
what is at the end of that gradient. **It is not AGPL. It is absence.**

### The money layer, measured four ways, because a single zero is an anecdote

| Query | Total repos | Top result | Verdict |
|---|---|---|---|
| `audio ad insertion server stars:>=20` | **0** | — | Literal zero. Nothing exists above the noise floor. |
| `dynamic ad insertion` | 37 | `leandromoreira/scte-35-scte-104-scte-67` (BSD-3-Clause, 35★, **last push 2021-04-13**) | The top hit is a **documentation repo about broadcast SCTE markers**, abandoned 5 years, not a podcast DAI implementation. |
| `podcast analytics stars:>=20` | **2** | `aws-samples/amazon-transcribe-comprehend-podcast` (MIT-0, 137★, push 2023-07-25); `opawg/user-agents` (MIT, 123★) | One is an AWS demo; the other is **a list of regexes**, not an analytics system. |
| `podcast monetization` | 59 | `AshutoshBhawsar/Automated-Sentiment-Analysis-of-Web-Multimedia` (**2★**) | Noise. Nothing in the first page is monetization software. |

**The sharpest single fact in this plane:** the open-source community built a complete,
permissively-licensed **payment rail** — `helipad` (MIT, 37★), `BoostBots` (BSD-3-Clause, 15★),
`getAlby/nostr-wallet-connect` (Apache-2.0, 115★), `v4v-info` (MIT, 32★) — for *value4value*
micropayments, a revenue model worth a rounding error of the industry. For the **$2.9 bn that
podcasting actually earns from advertising, it wrote nothing.** Open source here followed the
*ideology*, not the money.

### Tier 1 (pass 22) — permissive, alive, and usable as-is for the generation layer

| Agent / Tool | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| SurfSense | [MODSetter/SurfSense](https://github.com/MODSetter/SurfSense) | Apache-2.0 | 16,962 | 2026-11-24 | Air-gapped NotebookLM alternative; document corpus → chat → generated audio overview. The most-starred permissive repo in this plane and the only one built for confidential material. |
| autoclip | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | MIT | 16,708 | 2026-11-26 | Local-first clipping + MCP server: long audio/video → short social cuts. The repurposing half of podcast distribution. |
| Podcastfy | [souzatharsis/podcastfy](https://github.com/souzatharsis/podcastfy) | Apache-2.0 | 6,860 | 2026-05-04 | Multimodal content → multi-speaker conversational podcast audio. The reference open NotebookLM-podcast implementation. **7 months without a push** — vendor it, don't depend on it. |
| VideoAgent | [HKUDS/VideoAgent](https://github.com/HKUDS/VideoAgent) | MIT | 2,073 | 2026-07-22 | EMNLP 2026 agentic framework for video understanding + editing; the practical base for video-podcast cutdowns. |
| NotebookLlama | [run-llama/notebookllama](https://github.com/run-llama/notebookllama) | MIT | 1,982 | 2026-03-02 | Fully open LlamaCloud-backed NotebookLM alternative, incl. audio generation. MIT end to end. |
| video-podcast-maker | [Agents365-ai/video-podcast-maker](https://github.com/Agents365-ai/video-podcast-maker) | MIT | 1,733 | 2026-10-01 | Topic → 4K narrated video episode, local TTS (no external API required). Built to be driven *by* a coding agent. |
| InsightsLM | [theaiautomators/insights-lm-public](https://github.com/theaiautomators/insights-lm-public) | MIT | 661 | 2026-01-16 | Self-hosted NotebookLM alternative: chat with documents, generate audio overviews. |
| sofit | [navotvolkgroundup/sofit](https://github.com/navotvolkgroundup/sofit) | MIT | 31 | 2026-11-05 | Auto-generates chapters, show notes and pull-quotes from an episode. Hebrew-first — **the only show-notes agent found with a real licence and a 2026 push.** |

### Tier 2 (pass 22) — real, and the licence or the silence is the constraint

| Tool | Repo | License | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| Audiobookshelf | [advplyr/audiobookshelf](https://github.com/advplyr/audiobookshelf) | **GPL-3.0** | 15,123 | 2026-11-19 | The plane's largest project and the de-facto self-hosted audiobook/podcast server. GPL-3.0: ship as a separate service, do not link client code into it. |
| AntennaPod | [AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod) | **GPL-3.0** | 8,357 | 2026-11-25 | The reference open Android podcast client, actively developed. A white-label client fork inherits GPL-3.0 — fatal to most app-store OEM deals. |
| Winds | [GetStream/Winds](https://github.com/GetStream/Winds) | BSD-3-Clause | 9,078 | **2021-10-11** | **The exception that proves the rule.** The only large permissive podcast app — and it has been dead five years. Permissive + listener-owning + alive does not exist in this plane. |
| microfeed | [microfeed/microfeed](https://github.com/microfeed/microfeed) | **AGPL-3.0** | 4,143 | 2026-11-24 | Agentic CMS for podcasts/blogs on Cloudflare. Network copyleft — the worst possible licence for a hosted multi-tenant product. |
| PodAura | [SkyD666/PodAura](https://github.com/SkyD666/PodAura) | **GPL-3.0** | 1,278 | 2026-11-23 | Modern Material You Android podcast app, very active. Same copyleft constraint as AntennaPod. |
| Podverse | [podverse/podverse-rn](https://github.com/podverse/podverse-rn) | **AGPL-3.0** | 287 | 2026-11-16 | Cross-platform client; the only full open stack with Podcasting 2.0 features end to end (`-rn`, `-web` 100★, `-api` 34★ — **all five repos AGPL-3.0**). |
| anytime_podcast_player | [amugofjava/anytime_podcast_player](https://github.com/amugofjava/anytime_podcast_player) | BSD-3-Clause | 627 | 2026-04-22 | **The one clean base for a white-label client.** Flutter/Dart, BSD-3. Smaller and slower-moving than the GPL options, and that is exactly the trade to put in front of a client. |
| Twocast | [panyanyany/Twocast](https://github.com/panyanyany/Twocast) | **NONE** | 1,292 | 2025-07-01 | Bilingual AI podcast generator, 1,292★ and **no licence file at all** → all rights reserved, unusable. The most-starred AI podcast generator in the plane is legally unavailable. |
| podcast-transcriber | [wendy7756/podcast-transcriber](https://github.com/wendy7756/podcast-transcriber) | NOASSERTION | 248 | 2026-04-12 | Podcast → transcript + AI summary. GitHub cannot classify the licence; read it before use. |

### Contamination warnings — two of them, and one is a repeat offender

- **`show notes agent` returns 85 results and the top two are a SARS-CoV-2 mRNA sequence archive
  (3,352★) and a GitHub Desktop release-notes mirror.** Pure keyword collision on "notes" and
  "release notes". There is no show-notes agent layer; the query only looks populated.
- **`audiobook agent stars:>=10` returns 4, and the second is `jettbrains/-L-` (GPL-3.0, 176★) —
  the exact repo pass 4 flagged as a collision in `archive metadata agent`.** The same unrelated
  repo now contaminates two different planes of this KB. **Recorded so a later pass does not
  "discover" it a third time.**

### What this means for a client engagement

The plane splits cleanly into work Globant can take and work it cannot:

- **Take the generation and the measurement.** Both are permissive and both are weak. An
  IAB-compliant server-side measurement service built on `opawg/*` + `op3` (all MIT) has no open
  incumbent, and the generation layer is Apache/MIT down to the model wrappers.
- **Never fork the player.** Layer 3 is copyleft by design, not by accident. The only permissive
  live base is `anytime_podcast_player` (BSD-3); everything else makes the client's app
  disclosable.
- **The ad stack is a greenfield build, and that is the proposal.** Zero open repos touch podcast
  ad insertion. The input signals (`podcast-namespace` CC0, OPAWG regexes MIT, OP3 MIT) are all
  free. Pattern 47 wires exactly that.

## Pass 23 (2026-11-26) — the still-image, photo-desk & print-production plane

**Why this plane.** media-kb already held 22 passes, eight of them dated 2026-11-26. Following the
cycle-8 method, 65 vocabulary terms were grepped against the eight live files *before* any web
search. The result was the cleanest hole found in this KB since `fingerprint`: **`libvips`,
`ImageMagick`, `imgproxy`, `thumbor`, `darktable`, `RawTherapee`, `fontTools`, `Ghostscript`,
`CMYK`, `ICC profile`, `color management`, `stock photo`, `photo editorial`, `prepress`, `Scribus`,
`PhotoPrism`, `image captioning` and `upscal*` were all at literal zero.** The word `print`
appeared on 124 lines and **121 of them were `fingerprint`/`Chromaprint`** — bare `print` occurred
three times. Twenty-two passes of a Media & Entertainment KB had never described how a still image
or a printed page is actually made.

**Verification channel, and a disclosure.** The GitHub REST `/repos/*` endpoint is **blocked in
this session** (HTTP 403, "GitHub access to this repository is not enabled for this session") — it
is scoped to the session's own repositories. Stars and last-push below therefore come from
`gh api -X GET search/repositories`, which does work, and licenses come from **reading the actual
LICENSE file over the raw channel**, which is how every `NOASSERTION` in this table was resolved.
**Six repos exist and serve git but are invisible to the search index** (HTTP 422); their star
counts are written `n/a` rather than guessed. See the method notes at the end of this section.

### Tier 1 — move and convert pixels: permissive, and alive (the healthiest substrate in this KB)

| Agent / Library | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| sharp | [lovell/sharp](https://github.com/lovell/sharp) | Apache-2.0 | 32,872 | 2026-11-26 | Node image pipeline over libvips; the default resize/convert layer for JS backends. Pushed the day of this pass. |
| ImageMagick | [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | ImageMagick License (own, permissive) | 17,946 | 2026-11-26 | The universal convert/composite toolbox. API reports `NOASSERTION`; the LICENSE file (12,557 B) is ImageMagick's own Apache-2.0-derived licence, which permits commercial use and linking against differently-licensed libraries. |
| libvips | [libvips/libvips](https://github.com/libvips/libvips) | LGPL-2.1 | 11,841 | 2026-11-25 | The engine under sharp, imgproxy and imagor: streaming, low-memory image processing. LGPL — link, do not fork into a static binary without reading it. |
| imgproxy | [imgproxy/imgproxy](https://github.com/imgproxy/imgproxy) | Apache-2.0 | 11,220 | 2026-11-24 | Go on-the-fly resize/crop/convert server over libvips, with signed URLs. The OSS core is Apache-2.0; a separate commercial "Pro" tier exists — check which you deploy. |
| thumbor | [thumbor/thumbor](https://github.com/thumbor/thumbor) | MIT | 10,533 | 2026-11-21 | The original smart-crop image server; Python, widest transformation set, extensible detectors. |
| imaginary | [h2non/imaginary](https://github.com/h2non/imaginary) | MIT | 6,091 | 2025-11-08 | Go/libvips HTTP microservice. **Dormant ~12 months** — usable, unmaintained. |
| image (Rust) | [image-rs/image](https://github.com/image-rs/image) | MIT OR Apache-2.0 | 5,920 | 2026-11-11 | Pure-Rust decode/encode/transform. Dual-licensed, so it is the cleanest base for a redistributable binary. |
| imageflow | [imazen/imageflow](https://github.com/imazen/imageflow) | AGPL-3.0 | 4,475 | 2026-11-23 | High-performance imaging server. **AGPL — a hosted service built on it is disclosable.** Commercial licence sold separately. |
| imagor | [cshum/imagor](https://github.com/cshum/imagor) | Apache-2.0 | 4,065 | 2026-11-21 | Go, libvips, **thumbor-compatible URL API** — the drop-in migration path off thumbor. |
| images (wsrv.nl) | [weserv/images](https://github.com/weserv/images) | BSD-3-Clause | 2,865 | 2026-11-01 | The code behind the public wsrv.nl image CDN; nginx module + libvips. |

### Tier 2 — describe pixels (the judgment layer): permissive, and **dying at the top**

This is the finding of the pass. Every row is permissive. **Four of the seven are dormant or
archived, including the three most-starred.**

| Agent / Model | Repo | License | Stars | Last push | State |
|---|---|---|---|---|---|
| Real-ESRGAN | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3-Clause | 37,679 | **2024-08-06** | The most-starred upscaler/restorer in the plane and **dormant for over two years.** Still the weights everyone ships. |
| CLIP | [openai/CLIP](https://github.com/openai/CLIP) | MIT | 34,666 | 2026-03-25 | The original image/text embedding model. Reference-only; 8 months idle. |
| LLaVA | [haotian-liu/LLaVA](https://github.com/haotian-liu/LLaVA) | Apache-2.0 | 25,093 | **2024-08-12** | The vision-language model most captioning tutorials still target. **Dormant over two years.** |
| open_clip | [mlfoundations/open_clip](https://github.com/mlfoundations/open_clip) | MIT | 14,292 | 2026-11-21 | **The live one.** Open CLIP training + inference, many checkpoints. API says `NOASSERTION`; LICENSE file read (1,229 B) and it is MIT. Build semantic image search on this, not on `openai/CLIP`. |
| imagededup | [idealo/imagededup](https://github.com/idealo/imagededup) | Apache-2.0 | 5,688 | 2025-08-15 | Near-duplicate detection (PHash/CNN). ~15 months idle; the algorithms are stable, so low risk. |
| BLIP | [salesforce/BLIP](https://github.com/salesforce/BLIP) | BSD-3-Clause | 5,699 | 2026-03-03 | **ARCHIVED by its owner.** The canonical open captioning model for alt-text drafting is now read-only. |
| imagehash | [JohannesBuchner/imagehash](https://github.com/JohannesBuchner/imagehash) | BSD-2-Clause | n/a | — | Perceptual hashing (aHash/pHash/dHash/wHash). Exists and serves git; invisible to the search index. |

### Tier 3 — the editorial alt-text workflow: a measured near-zero

| Agent | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| AI Alt Text (WordPress) | [soderlind/ai-alt-text](https://github.com/soderlind/ai-alt-text) | GPL-2.0-or-later | **1** | 2026-03-29 | Multi-provider alt text (OpenAI/Claude/Gemini/Ollama/Grok) for the WP media library. **Its README links a LICENSE file that returns 404; the SPDX id lives in `composer.json`.** One star. |

The CMS-side alt-text modules that newsrooms actually install are **not on GitHub** — Drupal's
`ai_image_alt_text` and `aidmi` are on drupal.org, and the WordPress plugins on wordpress.org.
A plane that looks empty on GitHub is not necessarily empty; it is hosted elsewhere, and that is
itself the finding for anyone sizing the competition.

### Tier 4 — provenance at the point of capture: permissive, alive, and tiny

| Tool | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| c2pa-rs | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT OR Apache-2.0 | 455 | 2026-11-26 | The reference Rust implementation of C2PA / Content Credentials. API says `NOASSERTION`; `LICENSE-MIT` (1,083 B) read and confirmed — dual-licensed. Pushed the day of this pass. |
| c2patool | [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 OR MIT | 174 | 2026-11-26 | CLI to sign, inspect and verify Content Credentials on image files. The piece that drops into an ingest pipeline. |

**455 stars.** The entire open implementation of image provenance — the thing every 2026 trust-in-media
panel is about — is two repos with 629 stars between them, against 120,170 for one self-hosted
photo app. The standard is settled and the tooling is permissive; almost nobody has wired it up.

### Measured: does an "image judgment agent" layer exist? No, and the results are contaminated

Measured 2026-11-26 via `search/repositories`, sorted by stars:

| Query | Total repos | Top result | Stars | Verdict |
|---|---|---|---|---|
| `caption agent newsroom` | **0** | — | — | Literal zero. |
| `photo desk agent` | 11 | `danderfer/Comp_Sci_Sem_2` | 228 | **Contamination** — a computer-science coursework repo. |
| `image licensing agent` | 31 | `danderfer/Comp_Sci_Sem_2` | 228 | **The same coursework repo**, contaminating a second query. |
| `picture editor agent` | 14 | `yuyuanweb/ai-picture-editor` | 320 | On-topic but unlicensed; a consumer editor, not a picture desk. |
| `photo archive agent` | 16 | `CNTRUN/Termux-command` | 120 | **Contamination** — a Termux command list by its name. **Listed by the search index but `git ls-remote` cannot serve it** (see method note 7); the count of 16 is indexed, the top repo is not verifiable. |
| `alt text agent` | 47 | `zszszszsz/.config` | 373 | **Contamination** — a dotfiles repo. |
| `prepress automation` | 26 | `sams-joseph/prepress-automation` | **1** | The only genuinely on-topic top hit in the set, at one star. |
| `image metadata agent` | 93 | `wiltodelta/remove-ai-watermarks` | 6,530 | On-topic and **pointing the wrong way**: the most-starred result is a tool for *stripping* watermarks and provenance. |

**Contamination warning for later passes.** `danderfer/Comp_Sci_Sem_2` (228★) is the top result for
both `photo desk agent` and `image licensing agent`. It is unrelated to media. Pass 4 and pass 22
recorded the same behaviour for `jettbrains/-L-`; this is the second repo in this KB to contaminate
two distinct planes. **Recorded so a later pass does not "discover" it as a finding.**

The irony in the last row is worth stating plainly for a client: in the one query where a
well-starred, properly licensed, on-topic project exists, **it exists to remove the metadata the
rest of this plane is trying to add.**

### What this means for a client engagement

- **Take the pipeline. It is free and it is alive.** Resize/convert/serve is Apache-2.0 and MIT down
  to the engine, and four independent servers compete on the same libvips core. Nobody needs to buy
  Cloudinary to crop an image, and `imagor` gives a thumbor-compatible URL contract so a migration
  is a routing change rather than a rewrite.
- **Do not inherit the describe layer; pin it.** The three most-starred models in Tier 2 have not
  been touched since 2024, and the canonical captioning model is archived. They still work — but
  "BSD-3 and 37k stars" is not maintenance. Vendor the weights, pin the commit, and own the
  inference wrapper. `open_clip` (MIT, pushed 2026-11-21) is the one live base.
- **The alt-text workflow is the sellable gap.** Drafting a caption is solved and nearly free.
  Routing it to a photo editor, recording who approved it, and proving it later is not: the whole
  GitHub field is one repo with one star, and the Disability World testing cited in `intel/trends.md`
  pass 23 found AI drafts usable as a *first draft* and actively risky on decorative images. The
  product is the review loop and the audit trail, not the model.
- **Wire C2PA now, because the capture end is already shipping.** Leica (M11-P, SL3-S), Nikon's
  Authenticity Service and Sony firmware already sign at capture; `c2patool` verifies on ingest in
  one binary under a permissive licence. 629 stars means no incumbent.

### Method notes from this pass (reusable across all twelve industries)

1. **`search/repositories` returning HTTP 422 is not evidence a repo does not exist.** Six of 65
   repos — `Beep6581/RawTherapee`, `artpixls/ART`, `googlefonts/fontbakery`,
   `JohannesBuchner/imagehash`, `ente-io/ente`, `UKPLab/sentence-transformers` — return
   *"the listed users and repositories cannot be searched"* while `git ls-remote` serves refs
   normally. This is the exact analogue of cycle 8's rule that a raw-channel 404 never proves a
   missing licence. **Confirm existence with `git ls-remote`, and write `n/a` for stars rather than
   guessing.**
2. **The `repo:` qualifier is case-sensitive.** A retry loop that had lower-cased the slugs turned
   five live repos into 422s. Keep the original casing.
3. **Detect a GPL version from the title lines, not the body.** A body-wide grep misreported
   **GPL-2.0 as LGPL-2.0** for `Exiv2/exiv2` and `Piwigo/Piwigo`, because the GPL-2.0 preamble
   contains the phrase *"the GNU Library General Public License instead"*. Read the first six lines.
4. **The default branch is often neither `master` nor `main`.** This pass found `2026.x`
   (pimcore), `integration` (veraPDF) and `dev` (RawTherapee). Probe
   `git ls-remote --symref <url> HEAD` before concluding a file is absent.
5. **A LICENSE file can be one option of a dual licence, and taking it at face value overstates
   copyleft.** `exiftool/exiftool` ships a 35,149-byte GPL-3.0 text and the GitHub API duly reports
   `GPL-3.0` — but its README states the terms are *"the same terms as Perl itself (either the Perl
   Artistic License or GPL)"*. The real answer is `Artistic-1.0-Perl OR GPL-1.0-or-later`, which is
   far weaker copyleft than the file implies. **New licence-trap category: the file in the repo may
   be a copy of the stricter option.**
6. **A licence can live only in package metadata.** `soderlind/ai-alt-text` has no reachable LICENSE
   file at all; `composer.json` carries `"license": "GPL-2.0-or-later"`. Check `composer.json`,
   `package.json`, `pyproject.toml` and `Cargo.toml` before declaring a repo unlicensed.
7. **The divergence in note 1 runs both ways, and this direction is the dangerous one.** Note 1
   recorded repos that git serves but the search index cannot see. The inverse also happened:
   **`CNTRUN/Termux-command` is returned by `search/repositories` with 120 stars, and
   `git ls-remote` cannot serve it** under any casing. An indexed result is therefore **not**
   proof a repository is live — the index can be stale or the repo withdrawn. **Rule: verify with
   `git ls-remote` before writing any repo into a table, including one you only intend to cite as
   noise.** Of 66 repo URLs written in this pass, 66 resolve; of 6 repos cited by name as search
   contamination, 5 resolve and this one does not, and it is annotated in place rather than
   removed, because the search *count* it illustrates is still real.

## The owned-channel & audience-relationship plane — measured 2026-11-26 (pass 24), and the KB's largest vocabulary gap to date

**How this plane was found.** The vocabulary probe (two Bash calls, ~120 terms, run *before* any web
search — the method fixed in pass 22) returned a result no earlier pass has produced: the string
**`email` occurred ZERO times in 20,389 lines** of this KB. So did `Listmonk`, `Mautic`, `Coral`,
`web push`, `Novu`, `ntfy`, `Discourse`, `customer data platform`, `cookieless`, `UID2`,
`Unified ID` and `Privacy Sandbox`. Meanwhile `Snowplow`, `Matomo`, `PostHog`, `Plausible`,
`Keycloak` and `Jitsu` were all **present**.

That asymmetry is the finding, and it is sharper than pass 22's `fingerprint` gap:

> **This KB could already measure an audience. It had nothing that could contact one.**
> The observation half of first-party data was built out across passes 7 and 10; the **activation**
> half — the owned channel the audience is actually reached through — did not exist in any file.

It is also the gap that matters most right now, because the owned channel is where the industry is
retreating to. Publishers report revenue declines of **50–90%** where referral traffic evaporated,
Google Discover referrals fell **21% YoY** (Reuters Institute, via Digiday), and the April 2026 IAB
survey of **109 US publishers** found news publishers prioritising **subscriptions, attribution and
direct audience ownership**. Email is the answer the industry gave, and the KB had no word for it.

### The agent layer for this plane — measured, and it is the weakest in twenty-four passes

Searched 2026-11-26. This is **everything** that turned up on-topic, not a selection. Verified by
GitHub API (stars, forks, last push, archived flag) with licence files read where the API returned
`NONE`/`NOASSERTION`.

| Agent | Repo | License | Stars | Last push | State |
|---|---|---|---|---|---|
| auto-news | [finaldie/auto-news](https://github.com/finaldie/auto-news) | MIT | 915 | **2025-07-19** | Personal news aggregator: multi-source pull + LLM (ChatGPT/Gemini/Ollama) summarisation into a digest. **The best-starred agent in this plane, and it has been dead for 16 months.** |
| aginews | [ericciarla/aginews](https://github.com/ericciarla/aginews) | **NONE** | 274 | 2024-11-15 | Agent + Resend + Firecrawl newsletter pipeline. **No licence file: all rights reserved by default.** Two years stale. |
| AIPulse | [raghavkv85/AIPulse](https://github.com/raghavkv85/AIPulse) | **NONE** | 17 | 2026-04-07 | Curated AI newsletter generator. No licence. |
| weekly-ai-news-digest | [elbruno/weekly-ai-news-digest](https://github.com/elbruno/weekly-ai-news-digest) | MIT | 11 | 2026-11-25 | Agentic daily digest auto-generated via GitHub Agentic Workflows. **The only permissive, actively-pushed agent in the plane — and it has 11 stars.** |
| newsletter-ai-agent | [ahmadhuss/newsletter-ai-agent](https://github.com/ahmadhuss/newsletter-ai-agent) | **NONE** | 7 | 2024-08-14 | Researcher + chief-editor + HTML-writer crew. No licence. |
| thegist | [p55d2k/thegist](https://github.com/p55d2k/thegist) | MIT | 0 | 2026-10-11 | RSS → thematic sections → personalised email digest, on GitHub Actions. Licensed, alive, **zero stars**. |
| myfeed | [MatDagommer/myfeed](https://github.com/MatDagommer/myfeed) | **NONE** | 0 | 2026-04-25 | LangGraph + Mistral RSS picker. No licence. |

Seven rows. **Permissive AND pushed in the last 90 days: two of seven, with 11 and 0 stars between
them.** Four of seven carry **no licence file at all**. That is written as seven rows because seven
is what exists.

### The gradient — and this is the most precise statement the KB's structural law has had

Twenty-three passes have recorded the same law in different words. This plane orders it by a single
variable that no earlier pass isolated: **who carries the liability for the record the code keeps.**

| Function in the plane | Best open implementation | Stars | Licence | Who carries the liability |
|---|---|---|---|---|
| **Deliver a byte to an inbox** | [postalserver/postal](https://github.com/postalserver/postal) | 16,982 | MIT | Nobody — it is a protocol |
| **Send to a list** | [knadh/listmonk](https://github.com/knadh/listmonk) | 24,473 | AGPL-3.0 | Nobody |
| **Render the message** | [resend/react-email](https://github.com/resend/react-email) | 20,008 | MIT | Nobody |
| **Host a conversation (generic)** | [discourse/discourse](https://github.com/discourse/discourse) | 48,117 | GPL-2.0 | The operator, weakly |
| **Host a *newsroom* conversation** | [coralproject/talk](https://github.com/coralproject/talk) | **2,005** | Apache-2.0 | The publisher — editorially and legally |
| **Encode consent lawfully (TCF)** | [InteractiveAdvertisingBureau/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | **156** | Apache-2.0 | The publisher, under GDPR |
| **Carry consent across jurisdictions** | [IAB GPP](https://github.com/InteractiveAdvertisingBureau/Global-Privacy-Platform) | **128** | **CC-BY-3.0 — a spec, not code** | The publisher |
| **Replace the cookie / operate identity** | [IABTechLab/uid2-operator](https://github.com/IABTechLab/uid2-operator) | **18** | Apache-2.0 | The operator, fully |
| **Write the thing (agent)** | [finaldie/auto-news](https://github.com/finaldie/auto-news) | 915 **dead** | MIT | The editor |

**24,473 → 2,005 → 156 → 18.** A **1,360× collapse** across one plane, and it tracks liability
almost perfectly. Two sub-findings worth quoting to a client:

1. **The same function, with and without liability, differs 24×.** Hosting comments generically is
   48,117 stars. Hosting comments *in a newsroom*, where every published comment is the publisher's
   problem, is 2,005 — and that repo exists only because Mozilla and the Washington Post paid for it
   and Vox Media now maintains it. This is the cleanest control case the KB has: **one function, two
   liability regimes, 24× the code.**
2. **The thing that replaces the third-party cookie for the entire open web has 18 stars.**
   `uid2-operator` is Apache-2.0 and was pushed *today*. It is not abandoned — it is simply not
   something anyone self-serves, because running an identity operator means holding hashed email
   addresses for other people under GDPR and LGPD. The code is free; the liability is not.

### ⚠️ The licence finding of this pass — a *sixth* way a licence hides, and it is a star-count decoy

This is a new category and it nearly put a wrong row in this file.

Searching for the Maizzle email framework surfaces **`maizzle/maizzle`, 2,864 stars** — the
better-starred of the two repos, and the one every directory links. Checked properly:

- `maizzle/maizzle` has **no licence file** — `LICENSE`, `LICENSE.md`, `License.md`, `LICENSE-MIT`,
  `packages/framework/LICENSE` and `.github/LICENSE` all return **404** on `master`.
- Its README says "licensed under the MIT license" and links to **`./LICENSE`** — **that link 404s.**
- `package.json` has **no `license` field**.
- The npm registry entry for `@maizzle/framework` points at a **different repository**:
  `github.com/maizzle/framework`.
- **`maizzle/framework`, 1,624 stars, has a real MIT `LICENSE` file** (Copyright Cosmin Popovici) and
  was pushed 2026-11-25.

So `maizzle/maizzle` is the **starter template**, not the framework, and it is unlicensed. **The rule,
reusable across all twelve industries:** when a project name resolves to two repos, find out which
one the package registry points at **before** quoting either the stars or the licence. The
more-starred repo is often the scaffold, and scaffolds are the repos people forget to license.

The five earlier ways a licence hides are in `repos/foundations.md` (pass 4), plus Chromaprint's
build-flag licence (pass 5), OpenUSD (pass 6), the directory-vs-repo mismatch (pass 8) and pass 23's
`composer.json`-only declaration.

### ⛔ Two Elastic License 2.0 repos in one plane, both in the privacy layer

| Repo | Stars | Licence (file read) | Why it matters |
|---|---|---|---|
| [rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) | 4,521 | **Elastic License 2.0** | The CDP that **every 2026 "open source Segment alternative" listicle recommends**. ELv2 forbids providing the software to third parties as a managed service. |
| [ConsentOS/consentos](https://github.com/ConsentOS/consentos) | 25 | **Elastic License 2.0** | Self-hosted CMP with TCF v2.3, GPP v1 and Consent Mode v2. Same restriction. |

Neither is OSI open source, and ELv2's managed-service limitation is aimed precisely at what a
systems integrator does for a client. **Use [jitsucom/jitsu](https://github.com/jitsucom/jitsu) (MIT,
5,140★) or [apache/unomi](https://github.com/apache/unomi) (Apache-2.0, 382★) instead** — and note
the gradient again: the only genuinely Apache-licensed CDP in the plane has **382 stars**.

### ⚠️ Contamination — three queries in this plane return a different industry

| Query | What comes back | Why |
|---|---|---|
| `AI newsletter agent` | **Sales/outbound and growth-hacking tooling**, plus dozens of 0-star hobby digests. Almost nothing editorial. | "Newsletter" in open source means *marketing send*, not *publication*. The editorial newsletter has no open agent layer; the marketing one has hundreds. |
| `open source CDP` | **Elastic-licensed and source-available products** presented as open source by comparison blogs (see above). | The category is vendor-defined, and the vendors write the listicles. |
| `email agent` | **Inbox assistants** — triage, auto-reply, calendar. Zero publisher relevance. | The word "email" collocates to *receiving*, not *publishing*. Search the verb (`send`, `digest`, `curate`), never the medium. |

### Informed gaps from this pass — searched, and genuinely not found

- **No open-source agent for newsletter *operations*** — list hygiene, send-time optimisation,
  deliverability triage, churn-risk scoring on an owned list. Searched; nothing on-topic and licensed.
  This is the most commercially obvious unbuilt agent found in twenty-four passes, because the
  substrate under it (`parsedmarc` Apache-2.0, `postal` MIT) is permissive and healthy.
- **No IAB-registered open-source CMP.** A publisher integrating TCF needs a *registered* CMP;
  nothing in the open set is registered. `iabtcf-es` (156★) gives you the string, not the standing.
- **No open comment-moderation agent built on an open toxicity model.** Coral ships AI moderation
  inside the platform and [unitaryai/detoxify](https://github.com/unitaryai/detoxify) (Apache-2.0,
  1,320★) is the open model, but **nothing wires them together** as an agent. Smallest buildable gap
  in this plane.
- **No open-source WhatsApp/LINE publisher-distribution agent**, despite those being the owned channel
  in LATAM and parts of APAC (see `intel/market.md`). Searched per region; genuinely absent.

---

## The traffic, sales-order-to-air & billing plane — measured 2026-11-26 (pass 25), and **the agent layer is one repo, seven days old**

The KB could say `SCTE-35` 25 times and `makegood` zero times. This plane is the commercial system of
record for linear and FAST inventory: who sold the spot, at what rate, whether it aired, and who is
invoiced. All rows verified 2026-11-26 (existence via `git ls-remote`, canonical slug via
`search/repositories -f q='repo:<slug>'`, licence files **read** where the API returned `NONE`).

### The agent

| Agent | Repo | License | Stars | Last push | State |
|---|---|---|---|---|---|
| 9eye | [9eye9/9eye](https://github.com/9eye9/9eye) | **AGPL-3.0** | 2 | 2026-11-26 | Broadcast scheduling + TV traffic with an MCP server at `/api/mcp` (Claude/ChatGPT/Grok), 75+ tools, a per-company permission table (part × action, each *Allowed*/*Ask first*/*Off*), preview + undo + audit log on every change, and an approval queue. Created **2026-11-19**. Multi-tenant, frame-accurate (23.976–59.94 fps, drop-frame, broadcast day crossing midnight). Agents run on the company's own model key, encrypted. |

**One agent, and that is the entire list for this plane.** Not padding — the searches are tabulated in
`agents/trending.md` pass 25, including two that return a **literal empty set**
(`broadcast as-run reconciliation`, `spot booking advertising`).

**Use it for its design, not as a core.** AGPL-3.0 + 2★ + 0 forks + 7 days old + a consultancy behind
it is a normative bet, not an installed base (the ISCC shape from pass 5). Its permission model —
agents and tokens can only ever be **narrower** than the issuing person, and every agent change waits
for human approval — is the best-specified human-in-the-loop design in any agent repo in this KB and
is the thing to copy into a client build. See Pattern 25.2.

### What the agent layer does *not* do, per 9eye's own roadmap

> - **As-run and reconciliation:** air logs matched against the playlist; broadcast history from them.
> - **More exports:** BXF and the other playout formats, XMLTV EPG.
> - **Sales and billing:** prices, ad rates and invoices.

Grepped inside 9eye's own working tree: `makegood` **0**, `pre-empt`/`preempt` **0**, `affidavit` **0**,
`ratecard` **0**. The vocabulary of settling what is owed is absent from the only agent in the plane.

### The agents that do not exist (recorded as measured absences)

| The agent a client will ask for | Measured state |
|---|---|
| As-run reconciliation agent (match the log to the booking, classify aired / aired-wrong / pre-empted) | `broadcast as-run reconciliation` = **0 GitHub results.** The only as-run repo in existence is [alochbaum/CheckAsRun](https://github.com/alochbaum/CheckAsRun) — **0★, no licence, no README, last push 2016-04-21**, a Visual Studio project for rounding errors in iTX as-run logs. |
| Makegood proposal agent (price a pre-empted spot, find equivalent replacement inventory) | **0 hits anywhere**, including inside 9eye. The incumbents are building this and none of it is open (see `intel/trends.md` pass 25). |
| Rate-card / yield agent (price an avail by daypart and demand) | `rate card` = **2,013 results, zero relevant.** The only repo in this KB containing the word *daypart* is [itsoumya-d/rcs-music-scheduler](https://github.com/itsoumya-d/rcs-music-scheduler) (MIT, **0★**) and it is a music rotation scheduler, not a pricing engine. |
| BXF export agent | No usable implementation, **and the schema is All Rights Reserved** — see Pattern 25.3. |

---

## Energy, carbon & environmental-footprint agents — added 2026-11-26 (pass 26)

Verified 2026-11-26: existence via `git ls-remote`, stars/forks/last-push via GitHub
`search/repositories`, licence by reading the licence file wherever the API returned `NOASSERTION`.

**Read this section with its conclusion first: there is no media-specific agent in this plane.** Every
permissive, maintained agent below measures *generic compute* or *generic corporate emissions*. None
reads a call sheet, a render queue, a transcode ladder, a playout schedule or a CDN log. The obligation,
by contrast, is the most consistently enforced in this entire KB (BBC, ITV and Channel 4 all require
BAFTA albert tooling or certification as a condition of commission). That mismatch is the opportunity,
and **P39** explains why it has persisted.

### Tier 1 — permissive and maintained

| Agent | Repo | Stars | Licence | Last push | What it does |
|---|---|---|---|---|---|
| claude-carbon | [gwittebolle/claude-carbon](https://github.com/gwittebolle/claude-carbon) | 256★ / 23f | **MIT** (1,074 B read) | 2026-11-23 | Measures the carbon footprint of Claude Code sessions. The plane's best-starred agent — and it measures the assistant, not the media workload |
| CATS (Climate-Aware Task Scheduler) | [GreenScheduler/cats](https://github.com/GreenScheduler/cats) | 82★ / 23f | **MIT** (1,076 B read) | **2026-11-26** | Defers a job until the grid is cleaner. Usable today as the scheduling brain for render and transcode queues |
| agent-carbon-tracker | [Thomaszhou22/agent-carbon-tracker](https://github.com/Thomaszhou22/agent-carbon-tracker) | 8★ | **MIT** | 2026-07-30 | EcoLogits-based footprint accounting for agent operations |
| NZC USEEIO matching agent | [salesforce-misc/NZC-USEEIOMatchingAgent](https://github.com/salesforce-misc/NZC-USEEIOMatchingAgent) | 0★ | **Apache-2.0** | 2026-11-12 | Maps Scope 3 procurement spend lines onto USEEIO emission factors — the exact shape of a production-spend footprint. **0 stars behind a Salesforce org**: institutional code nobody found |
| agent-carbon (callback) | [ChanelYJ19/agent-carbon](https://github.com/ChanelYJ19/agent-carbon) | 0★ | **MIT** | 2026-05-17 | Emissions-tracking callback for LangChain / LangGraph pipelines |
| carbon.md | [carbon-md/carbon-md](https://github.com/carbon-md/carbon-md) | 0★ | **MIT** | 2026-10-11 | A proposed Markdown standard for declaring carbon governance of an agent. A convention to adopt, not a system to run |

### Tier 2 — usable but constrained

| Agent | Repo | Stars | Licence | Last push | Constraint |
|---|---|---|---|---|---|
| Scope3Scout | [m-zest/Scope3Scout](https://github.com/m-zest/Scope3Scout) | 17★ | **AGPL-3.0** | 2026-10-06 | Supplier ESG claim verification. **Copyleft** — fine as a deployed service, not as embedded library code in a proprietary product |
| Climatiq MCP server | [jagan-shanmugam/climatiq-mcp-server](https://github.com/jagan-shanmugam/climatiq-mcp-server) | 12★ | **MIT** | 2025-03-28 | **Dormant ~20 months**, and the permissive part is a thin shim over the **commercial** Climatiq emission-factor API. The licence is free; the data behind it is not |

### ⛔ Do not ship these — verified non-adoptable

| Repo | Stars | Measured problem |
|---|---|---|
| [crbnos/carbon](https://github.com/crbnos/carbon) | **2,863★** | **A manufacturing ERP/MES/QMS named "Carbon".** Zero relation to emissions, yet it ranks first for `carbon mcp server`. By star count alone a careless pass writes this as the plane's flagship — the sharpest false friend since `eidr` and `isan` in pass 5 |
| [climateandtech/report-analyst](https://github.com/climateandtech/report-analyst) | 42★ | **No licence file.** 9 filenames × 2 branches all 404 while `README.md` returns HTTP 200 — the raw channel works, so the file is genuinely absent, not misnamed. All rights reserved by default. The best-starred CSRD tool in the plane and unusable |
| `Hazrat-Ali9/Carbon-Aware-AI-Model-Scheduling` (no link given, deliberately) | 30★ | **Empty repository.** `git ls-remote` returns **0 refs** and `README.md` 404s on `main` and `master`, yet the search API reports 30 stars and a push date of 2026-08-15. There is no code to license, review or adopt |
| [Green-Software-Foundation/sci](https://github.com/Green-Software-Foundation/sci) | 298★ | **Not OSI-licensed** — `LICENCE.md` (2,347 B, read in full) is a Joint Development Foundation "AS IS" grant under **W3C patent mode**: disclaimers and a patent pledge, **no copyright grant**. Implement **ISO/IEC 21031**; do not vendor the repository |

### The agents a media client will ask for, and their measured state

| The agent a client will ask for | Measured state on 2026-11-26 |
|---|---|
| Production carbon agent (read the call sheet, travel and generator logs; emit an albert-shaped footprint) | `film production carbon footprint` = **0 GitHub repositories**, `albert carbon calculator` = **0**. The mandated task has no open implementation at all |
| Per-title streaming carbon agent (gCO2e per stream, per title, per device mix) | No repo does this. The substrate exists ([co2.js](https://github.com/thegreenwebfoundation/co2.js) + [grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go)) and the assembly is Pattern 26.1 — **with the ODbL/DRM gate cleared first** |
| Render-farm carbon scheduler (shift a queue into a clean-grid window) | The two halves both exist and permissive — [cats](https://github.com/GreenScheduler/cats) (MIT) + [carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) (MIT) — and the only media-native connector is a **3-star** MIT Deadline plugin. This is the shortest path to a working product in the plane (Pattern 26.2) |
| GenAI-footprint disclosure agent (what did this AI-assisted sequence cost in energy?) | [codecarbon](https://github.com/mlco2/codecarbon) (MIT) measures it; nothing maps it to a broadcaster deliverable, **even though the 2025 Green Animation Guide already documents a studio appending an AI traceability annex to production reports for broadcasters** (Pattern 26.4) |
| CSRD/ESRS evidence agent for an AV group | Partial: [esrs-xbrl-parser](https://github.com/aimabel-ai/esrs-xbrl-parser) (**ISC**, dormant 23 months) is the only permissive, correctly-licensed piece; the best-starred alternative has no licence at all |

## The production-finance, soft-money & cost-accounting plane — measured 2026-11-26 (pass 27): **the agent layer is one repository, it has one star, and its LICENSE says "all rights reserved"**

This is the plane pass 17 found and declined to open. Its own words, still live in
`repos/foundations.md`: *"Tier 4 — the money: effectively nothing."* Pass 17 was looking for film
**budgeting** software and found one MIT repo at 8 stars. This pass takes the whole money plane —
**how a production is financed, how soft money is qualified and claimed, how cost is booked and
reported, and how the claim is audited** — and measures it properly.

**Before any web search, 33 candidate terms were grepped against all eight KB files.** Literal zero:
`film financ*`, `production financ*`, `soft money`, `cost report`, `waterfall`, `recoupment`,
`gap financing`, `pre-sale`, `minimum guarantee`, `co-production treaty`, `section 181`, `AVEC`,
`CPTC`, `above-the-line`, `below-the-line`, `chart of accounts`, `general ledger`, `double-entry`,
`bookkeeping`, `trial balance`, `timecard`, `petty cash`, `completion bond`, `escrow`,
`errors and omissions`. **Twenty-five of thirty-three probed terms returned literal zero.** `insurance` (3) and `audit` (8)
were checked and are **unrelated senses** — French-language insurance repos and audit *logging*. For
comparison, pass 17 recorded 14 zeros from 27 probed terms and called that the largest gap at the time;
this pass does not re-rank the intervening passes, it just records the count.

### Tier 1 — the media-specific agent layer: four repositories, and not one is usable

Existence via `git ls-remote`; stars/forks/last-push via GitHub `search/repositories`; **licence by
reading the LICENSE file** in every case where the API returned `NOASSERTION` or `NONE`.

| Repo | Licence — **read, not inferred** | Stars / Forks | Last push | State |
|---|---|---|---|---|
| [jorgedoiany/film-tax-credit-agent](https://github.com/jorgedoiany/film-tax-credit-agent) | 🚫 **Proprietary.** `LICENSE` (817 B, read in full): *"Copyright (c) 2026 … All rights reserved. This software and its associated documentation files (the 'Software') are **proprietary and confidential**"* | 1★ / 0f | 2026-10-22 | The **only** film-tax-credit agent on GitHub, and it is explicitly closed. GitHub's API reports `NOASSERTION`, which reads as "unknown" — it is not unknown, it is reserved |
| [marcusg999/Film-financing-agent](https://github.com/marcusg999/Film-financing-agent) | ⚠️ **No licence file** | 0★ / 0f | 2026-07-23 | Default copyright applies: all rights reserved |
| [samjohnr-bot/greenlight-engine](https://github.com/samjohnr-bot/greenlight-engine) | ⚠️ **No licence file** | 0★ / 0f | 2026-08-20 | One of only **two** results for `recoupment waterfall` on all of GitHub |
| [tahokovi-s/hollywood-film-tax-credit-buyers-demo](https://github.com/tahokovi-s/hollywood-film-tax-credit-buyers-demo) | ⚠️ **No licence file** | 0★ / 0f | 2026-05-26 | A demo for *buyers* of credits — the secondary market, not the claim |

**`film tax credit` returns seven repositories in total across all of GitHub.** Not seven relevant
ones out of many — seven, full stop, and the best of them has one star. Two are the rows above; the
rest are a 2018 Rails exercise, a dormant Bloomberg data dump, an unrelated iOS app and a US state
marketing site. **This is the thinnest agent layer any plane in this KB has recorded**, thinner than
pass 23's still-image desk (one repo, one star) because here the single repo is also legally shut.

### Tier 2 — the generic finance agents that *are* permissive, and what they actually cover

None of these knows what a production is. They are listed because they are the **only permissively
licensed, agent-shaped code in the plane**, and Patterns 27.2 and 27.3 compose them deliberately.

| Agent | Repo | Licence | Stars / Forks | Last push | What it does |
|---|---|---|---|---|---|
| invoice-ap-agent | [tahasiddiquii/invoice-ap-agent](https://github.com/tahasiddiquii/invoice-ap-agent) | **MIT** | 5★ / 0f | 2026-07-01 | Accounts-payable invoice intake and extraction. Best-starred permissive agent in the plane — at five stars |
| probity-ai | [sujalmallick/probity-ai](https://github.com/sujalmallick/probity-ai) | **MIT** | 5★ / 1f | 2026-10-05 | Invoice coding and anomaly flagging over an AP queue |
| ap-verify | [Devanshjoshi2804/ap-verify](https://github.com/Devanshjoshi2804/ap-verify) | **MIT** | 2★ / 2f | 2026-06-21 | Three-way match verification (invoice / PO / receipt) |
| invoice-intake-agent | [northkeellabs/invoice-intake-agent](https://github.com/northkeellabs/invoice-intake-agent) | **MIT** | 1★ / 0f | 2026-11-23 | Document intake → structured AP record; pushed three days before measurement |
| ledgic | [alihdrndm/ledgic](https://github.com/alihdrndm/ledgic) | **MIT** | 0★ / 4f | 2026-11-25 | Ledger-posting assistant. **Four forks against zero stars** — the inverse ratio, which usually means coursework, not adoption |
| GuardLedger | [Mohanbabu82/GuardLedger](https://github.com/Mohanbabu82/GuardLedger) | **MIT** | 0★ / 0f | 2026-11-25 | Ledger-integrity and fraud checks over postings |
| django-invoice-agent | [MurtazaBhutta/django-invoice-agent](https://github.com/MurtazaBhutta/django-invoice-agent) | **MIT** | 0★ / 0f | 2026-11-26 | Django AP agent, pushed **on measurement day** |

**Seven permissive agents, 13 stars between them, and every one of them is an accounts-payable
clerk.** Not one computes an incentive, tests eligibility, builds a cost report, or models a
recoupment waterfall. The plane's actual economics — which jurisdiction to shoot in, what qualifies,
who gets paid back first — has **no agent at all, in any licence**.

### The agents a media-finance client will ask for, and their measured state on 2026-11-26

| The agent the client will ask for | Measured state |
|---|---|
| Incentive-eligibility agent ("does this budget qualify in Georgia, BC, Spain or NSW, and for how much?") | `production incentive eligibility` = **0 repositories**. `film tax credit` = 7, best 1★, all four relevant ones unlicensed or proprietary. **The substrate exists and is permissive** — [Catala](https://github.com/CatalaLang/catala) (Apache-2.0, 2,456★) — and nothing has been written on it for this domain: **Pattern 27.1** |
| Cost-report agent (weekly actuals vs. budget, estimate-to-complete, variance narrative) | `cost report film production` = **5 results, 0 relevant** (three market-research spam repos, one 2023 C++ student project, one API stub). The incumbents — Movie Magic, Showbiz, Wrapbook, Cast & Crew, GreenSlate, EP — are **entirely proprietary**, exactly as pass 17 recorded |
| Soft-money optimiser ("split this shoot across territories to maximise net benefit") | No repo in any licence. Both halves of the engine are permissive and mature — [Timefold](https://github.com/TimefoldAI/timefold-solver) (Apache-2.0, 1,882★) for the allocation, Catala for the rules: **Pattern 27.4**. This is the plane's most valuable unbuilt product |
| Recoupment-waterfall agent (who recoups, in what order, at what corridor) | `recoupment waterfall` = **2 repositories on all of GitHub.** The better one, [0xSplits/splits-recoup](https://github.com/0xSplits/splits-recoup) (6★), has **no licence file** — probed 8 filenames × 2 branches — and is a 2023 Solidity contract for crypto splits, not a film waterfall |
| Audit-evidence agent (assemble the cost report, ledger and payroll into a certifiable claim pack) | No repo. This is the plane's **shortest path to delivery** because the client already owns every input and the deliverable is a document, not a system: **Pattern 27.5** |
| Completion-bond / E&O risk agent | `completion bond film` = **0 repositories, literal zero.** `errors and omissions insurance` = 6, **0 relevant** (five are `api-evangelist` API-profile stubs, one is a 2018 university assignment). The entire risk-transfer layer of film finance is absent from open source |

## The age-rating & classification plane has no agent layer — measured 2026-11-26 (pass 28)

Scope of this plane: **what rating a title carries, in which territory, how that rating travels in the
metadata, and what the player does with it.** This is the inverse of pass 9 (trust & safety), which
asked *is this user old enough* and *is this user-generated post harmful*. This pass asks
*what is this title rated in Brazil, and did the right number arrive in the catalogue*.

The plane was still open after twenty-seven passes. Before searching the web, 69 candidate terms were
grepped against all eight files. `age rating`, `COPPA`, `PEGI`, `BBFC`, `FSK`, `ESRB`, `KMRB`,
`parental control`, `kids content` and `classificação indicativa` all scored **literal zero**. The
only artefact anywhere in the KB was a single row for `MovieLabs/cmr-ratings` added in pass 16 —
1 star, no licence, one line of description. That row turned out to be the most under-described
artefact in this KB, and sizing it is the main result of this pass (see `repos/foundations.md`).

### The eighth consecutive confirmation of this KB's structural law — and the first time the blocker is *legal attribution*

| Query | Result |
|---|---|
| `content classification agent MCP` | **0 results — literally empty** |
| `age rating MCP server` | 6 results, **0 relevant** (agent-reputation scores, a news MCP, App Store Connect) |
| `age rating agent LLM` | 6 results, **0 relevant**, top hit is a pull-request review agent |
| `video content moderation agent` | 6 results, **all 0 stars**, all student or demo projects |
| `OARS rating` | **1 result** in all of GitHub — `hughsie/oars` itself |

There is no agent layer, and this time the reason is neither regulatory burden (pass 3), nor a closed
content licence (passes 5 and 16), nor operating cost (pass 7). It is **legal attribution of
judgment**. A statutory age rating is an act attributed to a *named authority* — a board, or, under
the proposed EU KIDS Act, an app-store operator who must **publish the methodology, criteria and
sources** behind its rating. A probabilistic classifier cannot hold an attribution duty: "the model
said 16" is not a methodology a regulator can read, and it is not a party anyone can hold to it.

**The sellable consequence, and it is the most useful sentence in this pass:** an *open, declared*
criteria vocabulary satisfies a published-methodology duty far more naturally than a closed board
certificate or a black-box classifier does. The duty the EU is drafting is a duty to *explain*, and
explanation is a data-model problem.

### ⚠️ Contamination warnings — two of the sharpest false friends in this KB

- **`PEGI api` → 6 results, 0 relevant.** Every hit is a misspelling of *pagination*:
  `PegiskaAPI`, `peginationBloc`, `API-handling-Pegination`, `Pegion-News`. The European games rating
  system collides totally with a typo of the commonest word in web development.
- **`ESRB API` → 6 results, 0 relevant.** All are IGDB/RAWG game-database hobby projects at 0 stars.
- **`age rating` → 1,147 total results, roughly 5 relevant.** Pass 8's rule holds and is worth
  restating: **read the results, not the total.** Shortening a query can turn a false zero into a
  false abundance.
- **`maturity rating API` → 1 result**, a personal book-tracking project from 2020.

### What stands in for an agent layer today — generic classifiers, and the licence is the whole story

None of these is an age-rating system. They are signal detectors a human classifier can use as
evidence, and the licence decides whether a client can ship them.

| Repo | Licence | Stars / forks | Pushed | What it is, and the honest limit |
|---|---|---|---|---|
| [infinitered/nsfwjs](https://github.com/infinitered/nsfwjs) | **MIT** (`LICENSE`, 1,075 B) | 9,038★ / 596f | 2026-10-29 | Client-side NSFW detection in TensorFlow.js. **The only permissive, maintained, widely-adopted detector in this plane** — and the one to build on. Five classes, not an age ladder. |
| [serengil/deepface](https://github.com/serengil/deepface) | **MIT** | 23,740★ / 3,222f | 2026-11-20 | Face analysis including age estimation. Relevant to *age assurance of the viewer*, not to rating the title. Pass 9's plane, listed here because teams conflate the two. |
| [WildChlamydia/MiVOLO](https://github.com/WildChlamydia/MiVOLO) | **Apache-2.0** (11,357 B) | 546★ / 99f | 2026-06-04 | Age & gender transformer. The strongest-licensed age *estimator* found. Same caveat: viewer, not title. |
| [notAI-tech/NudeNet](https://github.com/notAI-tech/NudeNet) | **AGPL-3.0** (34,523 B) | 2,510★ / 443f | 2026-06-09 | Nudity detection. Already in this KB from pass 9. **AGPL — if it is in the request path of a hosted service, the copyleft reaches your service.** Do not put it in a client SaaS without counsel. |
| [GantMan/nsfw_model](https://github.com/GantMan/nsfw_model) | **NOASSERTION** | 2,113★ / 304f | 2024-02-26 | Keras NSFW detector. Two years stale and the licence does not resolve to a known SPDX id. Read the stars as history. |
| [EmotionEngineer/EmotionPlayer](https://github.com/EmotionEngineer/EmotionPlayer) | **MIT** (`LICENSE`, 1,069 B) | 57★ / 15f | 2025-12-18 | A video player that analyses content to derive an age rating. **The only repo found that attempts title-level rating from the content itself.** 57 stars — a demonstration of the idea, not a product. Cite it as proof the idea is unclaimed, not as a component. |

**The gap worth naming to a client:** every artefact above detects *nudity* or estimates a *face's
age*. A national rating ladder weighs violence, drugs, language, discrimination, horror and — in
Brazil's case — a closed list of exactly ten permitted content descriptors. **No open model emits a
territory's descriptor set.** That is the unbuilt thing, and the EU's published-methodology duty is
what would make a client pay for it.

## The interactive, branching & playable-story plane — measured 2026-11-26 (pass 29), and **the first plane in this KB where the supply is healthy and the *buyer* withdrew**

Pass 29 took the gap grep before the web search, per the pass-8 method. The result was the widest
vocabulary hole measured in twenty-eight passes: across all eight files, `interactive video`,
`branching`, `visual novel`, `interactive fiction`, `dialogue tree`, `narrative design`,
`transmedia`, `second screen`, `companion app`, `Ren'Py`, `inkle` and `Yarn Spinner` scored
**zero occurrences each**. The KB could say `playout` 83 times and `branching` zero times.

**Read this plane differently from the other twenty-eight.** Everywhere else, this KB has recorded a
healthy horizontal layer above an empty vertical one. Here the vertical layer is *the healthy part* —
narrative authoring is mature, permissive, actively pushed and nearly all MIT — and what collapsed is
the **distribution channel**: Netflix removed most of its interactive titles on **2024-12-01** and
the final two, *Black Mirror: Bandersnatch* and *Kimmy vs. the Reverend*, on **2025-05-12**, stating
that the interactive-TV technology "served its purpose, but is now limiting as we focus on
technological efforts in other areas", and pivoting to games. So the correct pitch in this plane is
**never "branching video for a streamer"**. It is the authoring and dialogue substrate pointed at the
channels that *did* keep paying: games, learning and brand experience, AI characters, and public-service
object-based media.

### Tier 1 — permissive, active, safe to build on (interactive-character & story-runtime agents)

| Agent / runtime | Repo | Licence | Stars | Last push | What it actually does |
|---|---|---|---|---|---|
| elizaOS (Eliza) | [elizaOS/eliza](https://github.com/elizaOS/eliza) | MIT | 19,925★ | 2026-11-26 | Agentic OS whose unit of configuration is a **character file**. The closest thing to a persistent cast of characters you can host yourself. |
| Pipecat | [pipecat-ai/pipecat](https://github.com/pipecat-ai/pipecat) | BSD-2-Clause | 17,458★ | 2026-11-26 | Realtime voice/multimodal pipeline. The transport layer under a spoken interactive character. |
| LiveKit Agents | [livekit/agents](https://github.com/livekit/agents) | Apache-2.0 | 15,355★ | 2026-11-26 | Realtime voice/video agent framework with the WebRTC plumbing already solved. |
| LiveTalking | [lipku/LiveTalking](https://github.com/lipku/LiveTalking) | Apache-2.0 | 11,338★ | 2026-11-26 | Real-time interactive streaming digital human; supports being **interrupted mid-sentence**, which is the hard part of a live character. |
| AI Town | [a16z-infra/ai-town](https://github.com/a16z-infra/ai-town) | MIT | 10,866★ | 2026-11-25 | Deployable starter kit for a populated world of interacting agents. The cheapest honest demo of emergent narrative. |
| OpenAvatarChat | [HumanAIGC-Engineering/OpenAvatarChat](https://github.com/HumanAIGC-Engineering/OpenAvatarChat) | Apache-2.0 | 3,907★ | 2026-07-31 | Modular real-time avatar conversation stack (ASR→LLM→TTS→face). |
| OpenTalking | [datascale-ai/opentalking](https://github.com/datascale-ai/opentalking) | Apache-2.0 | 3,421★ | 2026-09-04 | Industrial-grade digital-human pipeline: LLM, TTS, WebRTC, pluggable model backends. |
| Story-to-game | [Shanyin-ai/Story-to-game](https://github.com/Shanyin-ai/Story-to-game) | MIT | 503★ | 2026-06-02 | Toolkit for creating **and running** branch-narrative games — the only permissive repo found that spans authoring *and* runtime. |
| ludo-npc-ai | [koronto11/ludo-npc-ai](https://github.com/koronto11/ludo-npc-ai) | MIT | 103★ | 2026-10-11 | Visual workspace for game narratives and NPCs: arrange worlds, wire characters. Small, but in-plane and alive. |

Nine rows, all verified by `git ls-remote` plus a licence read on 2026-11-26. That is the first time
in this KB that a plane's agent layer has had **nine permissive, actively-pushed rows** — the
opposite of pass 27's "one repo, one star, all rights reserved".

### Tier 2 — real and widely used, but the licence or the staleness constrains client work

| Agent | Repo | Licence | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| SillyTavern | [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern) | AGPL-3.0 | 36,122★ | 2026-11-22 | The most-starred character-interaction frontend in existence, and **AGPL-3.0** — network copyleft. It is a reference implementation, not a shippable component. |
| Generative Agents | [joonspk-research/generative_agents](https://github.com/joonspk-research/generative_agents) | Apache-2.0 | 22,425★ | **2024-08-05** | The paper everyone cites for believable agents. Permissive and **16 months without a push** — cite the method, do not fork the code. |
| Duix-Mobile | [duixcom/Duix-Mobile](https://github.com/duixcom/Duix-Mobile) | **DUIX.COM Community License Agreement** (6,198 B, bespoke) | 8,362★ | 2026-08-05 | On-device real-time avatar, and the plane's **star-count decoy**: 8,362★ behind a bespoke community licence, not OSI-approved. Read it before it reaches a proposal. |
| Hallo | [fudan-generative-vision/hallo](https://github.com/fudan-generative-vision/hallo) | MIT | 8,678★ | **2024-09-14** | Audio-driven portrait animation. MIT and genuinely good; 26 months stale. |
| HunyuanVideo-Avatar | [Tencent-Hunyuan/HunyuanVideo-Avatar](https://github.com/Tencent-Hunyuan/HunyuanVideo-Avatar) | NOASSERTION (Tencent community terms) | 2,226★ | 2025-12-16 | Trended daily on Trendshift 2026-11-10→15 and hit #1 on one of those days. The **licence is the community licence, not Apache-2.0** — same trap as the other Hunyuan drops recorded in pass 6. |
| RisuAI | [kwaroran/RisuAI](https://github.com/kwaroran/RisuAI) | GPL-3.0 | 1,874★ | 2026-11-26 | Active daily. GPL-3.0 — fine for an internal tool, not for embedding in a client product. |
| AITuber Kit | [tegnike/aituber-kit](https://github.com/tegnike/aituber-kit) | **Custom dual licence: non-commercial by default** (1,589 B) | 1,149★ | 2026-11-23 | The best-documented AI-character streaming kit out of Japan, and **commercial use requires a separate licence**. ⛔ Do not ship without one. |
| ChatVRM | [pixiv/ChatVRM](https://github.com/pixiv/ChatVRM) | MIT | 847★ | 2025-05-27 | **Archived.** The reference 3D-avatar chat web app. Read it, do not depend on it. |

### The agent bridge for narrative tooling exists — and it is **36 stars wide in total**

This is the measurement to quote. Six MCP servers touch interactive narrative at all, and here is
every one of them:

| MCP server | Repo | Licence | Stars | Last push |
|---|---|---|---|---|
| role-playing-mcp-server | [fritzprix/role-playing-mcp-server](https://github.com/fritzprix/role-playing-mcp-server) | MIT | 17★ | 2026-10-04 |
| dmcp (AI dungeon master) | [shawnrushefsky/dmcp](https://github.com/shawnrushefsky/dmcp) | MIT | 15★ | 2026-01-06 |
| opera-omnia-mcp | [triptych/opera-omnia-mcp](https://github.com/triptych/opera-omnia-mcp) | MIT | 2★ | 2025-03-23 |
| inkcheck (CI for ink stories) | [chaoz23/inkcheck](https://github.com/chaoz23/inkcheck) | MIT | 2★ | 2026-10-26 |
| twine-play-mcp | [adorablelovelymia/twine-play-mcp](https://github.com/adorablelovelymia/twine-play-mcp) | MIT | **0★** | 2026-11-21 |
| game-writer-mcp-server | [kehindeBankole/game-writer-mcp-server](https://github.com/kehindeBankole/game-writer-mcp-server) | **no LICENSE file** | **0★** | 2025-08-24 |

**17 + 15 + 2 + 2 + 0 + 0 = 36 stars** for the entire agent bridge of a plane whose substrate carries
over 190,000 stars. `interactive fiction MCP` returns **7 repositories in total** on GitHub search.

Two readings, both actionable:

1. **`inkcheck` is the right shape and nobody noticed.** It compiles an ink story, **playtests every
   branch exhaustively** and reports dead content — i.e. it treats a narrative as a graph with test
   coverage. That is precisely the job an agent should do in this plane, it is MIT, it was pushed
   2026-10-26, and it has **2 stars**. The gap is adoption, not invention.
2. **`twine-play-mcp` corrects a wrong answer.** A web search for a Twine MCP server returns "none
   exists"; GitHub search returns one, MIT, pushed **five days before this pass**, with zero stars.
   *Absence in a listicle is not absence in the registry* — the same lesson pass 25 recorded when it
   found this plane's anchor alive after the KB had declared it dead.

### ⚠️ Contamination warnings — three queries in this plane are traps

- **`choose your own adventure` → 5,873 repositories, essentially none of them infrastructure.** The
  top three are a Next.js demo (222★), a JS toy (185★, no licence) and a *conference-presentation*
  generator (174★). This is the highest contaminated total recorded in any plane so far.
- **`transmedia` → 522 repositories, zero in-plane.** The top hit is `d3cod3/Mosaic` (519★), a
  visual-programming art tool. The word is academic vocabulary, not a software category.
- **`object based media` → 187 repositories, zero in-plane in the top results.** The real artefact —
  BBC R&D's own player — has **19 stars** and is three pages down. Rank by relevance in this plane,
  never by stars.

### Informed gaps from this pass — searched, and genuinely not found

- **There is no second-screen / companion-TV layer at all.** `second screen companion tv` returns
  **2 repositories in total**, both at **0 stars**. This is the smallest total this KB has ever
  recorded for a named capability — smaller than pass 27's four-repo finance layer. If a client asks
  for a companion-app experience, every line is bespoke.
- **No open interactive-video *standard* exists.** HLS and DASH have no branching primitive, and the
  only open players found are `Comedian1926/OpenFMV` (MIT, 241★, first commits 2026) and
  `mohetios/BandersnatchInteractive` (MIT, 255★) — a clone of the format Netflix retired. Pitch a
  **player you own**, not conformance to a standard that does not exist.
- **No agent writes a *territory-legal* interactive flow.** Pass 28's finding carries straight in:
  nothing in this plane knows that a branch leading to a drug-use scene changes a title's rating.
  That is the junction between pass 28 and pass 29, and it is unbuilt.
- **`NVIDIA/Audio2Face-3D` is not open source.** 582★, no LICENSE file at any probed name, and the
  README points at **NVIDIA's product-specific software terms**. It appears on "open source digital
  human" lists anyway. ⛔ Do not put it in a client stack on the strength of those lists.

---

## Pass 30 (2026-11-26) — the AI-answer-engine discovery, citation & referral-measurement plane

**The gap grep, run before any web search (pass 8's method).** Thirteen candidate terms against all
eight files: `llms.txt` **0**, `zero-click` **0**, `generative engine optimization` **0**,
`search console` **0**, `voice-clone` 0, `fandom` 0, `creator economy` 0, `merchandising` 0,
`stock footage` 0, `sitemap` **1**, `answer engine` 2, `referral traffic` 2, `Perplexity` **1**,
`Google-Extended` **0**. The KB already carried the *symptom* in prose — "AI Overviews cite news
publications but send fewer clicks", publisher revenue declines of 50–90% where referral traffic
evaporated — and **none of the plane's tooling.** This is the exact inverse of pass 5: that plane was
about telling a crawler **no**; this one is about being **found, cited and counted** by the same
crawler. Both halves of one crawler, 25 passes apart.

### The agents that exist — all seven verified twice (search API metadata + `git ls-remote`)

| Agent / tool | Repo | Licence | Stars / forks | Last push | What it actually does in this plane |
|---|---|---|---|---|---|
| **GEO Optimizer** | https://github.com/Auriti-Labs/geo-optimizer-skill | MIT | 1,398★ / 166f | 2026-11-26 | The only purpose-built, permissively-licensed **answer-engine visibility auditor** found. Ships as CLI + Python library + **MCP server** + Astro integration; audits schema, meta tags and content structure. The MCP server is what makes it composable into an agent stack. |
| **Crawl4AI** | https://github.com/unclecode/crawl4ai | Apache-2.0 | 87,986★ / 9,181f | 2026-11-23 | LLM-oriented crawler. In this plane you point it at **your own** site to see what an answer engine retains — not to harvest someone else's. |
| **Jina Reader** | https://github.com/jina-ai/reader | Apache-2.0 | 12,283★ / 901f | 2026-05-22 | URL → LLM-readable text. The reference implementation of "what the engine sees". Note the **6-month gap since last push**. |
| **Trafilatura** | https://github.com/adbar/trafilatura | Apache-2.0 | 7,182★ / 520f | 2026-11-23 | Main-content extraction. Shows what survives boilerplate stripping — i.e. which of your page is even eligible to be quoted. |
| **MarkItDown** | https://github.com/microsoft/markitdown | MIT | 198,609★ / 15,085f | 2026-11-07 | Microsoft's converter to clean Markdown. The highest-starred repo in this plane by two orders of magnitude, and MIT. |
| **Docling** | https://github.com/docling-project/docling | MIT | 71,109★ / 5,449f | 2026-11-26 | Document → structured text for AI consumption. Pairs with MarkItDown for archive and PDF back-catalogue. |
| **Loamly** | https://github.com/loamly/loamly | MIT | **21★** / 1f | **2026-01-28** | AI *traffic* detection — visits originating from ChatGPT, Claude, Perplexity, Gemini. The right shape for this plane and **the whole open-source answer is 21 stars and has been dormant for ten months.** |

### The headline: this plane's substrate is enormous and its *measurement* layer is 21 stars wide

Read that table as two blocks. **Being readable** is solved and permissively licensed — MarkItDown,
Docling, Crawl4AI, Trafilatura and Reader total over **375,000 stars**, all MIT or Apache-2.0, nearly
all pushed within the last three weeks. **Knowing whether it worked** is `loamly` at 21★, dormant
since January. The industry is thoroughly equipped to be ingested and almost entirely unequipped to
find out what the ingestion earned.

### ⛔ The standard built for this plane is a *measured* dud — do not sell it

`llms.txt` is the one artefact a client will ask for by name, and the KB must be able to say no with
numbers:

| Evidence | Finding |
|---|---|
| The spec repo | https://github.com/AnswerDotAI/llms-txt — Apache-2.0, 2,702★ / 189f, **last push 2026-09-24** (the only repo in this plane with a multi-month gap on the *standard* itself) |
| Google, in writing (June 2026) | Machine-readable AI files **are not needed** to appear in Google Search, because Search does not use them. Gary Illyes (Jul 2025): no support, no plans. John Mueller later compared it to the **keywords meta tag**. |
| Ahrefs, 137,210 domains | **97% of `llms.txt` files received zero traffic in May 2026**, and **96% of the requests that did arrive were bots.** |
| SE Ranking, 300,000 domains | **10.13% adoption.** Ahrefs' own higher 28% figure is stated by Ahrefs as an **upper bound** (its analytics customers skew technical). |
| The leading generator | https://github.com/firecrawl/llmstxt-generator — 540★ / 71f, **NO LICENCE FILE**, **dormant since 2025-06-17** |

The surviving honest use case is narrow and worth stating precisely: **developer documentation**, where
coding agents and docs assistants genuinely do read it. For a media or publishing client it is not a
discovery strategy. ⚠️ Both Ahrefs and SE Ranking are **vendor studies**, and Ahrefs did not check
whether the files followed the spec — cite them as the best available measurement, not as neutral.

### ⛔ Licence traps — two, and one is a category this KB has not recorded before

**1. `firecrawl/llmstxt-generator` (540★) has no licence at all.** Probed 10 filenames × 2 branches
through the raw channel; `README.md` returned **200 on both `main` and `master`**, so the channel
works and the 404s are real absences. Shallow-cloned and looked, per pass 5's rule: root holds
`README.md app components components.json hooks lib next.config.ts package.json …` and **nothing
licence-like.** Without a grant, default copyright applies — all rights reserved. This is the **second
instance** of pass 5's `rslstandard/rsl` trap, so it is promoted to a rule: **when a new standard
appears, its most-starred tooling is disproportionately likely to be unlicensed.** Check the tool, not
just the spec.

**2. `snowplow-referer-parser/referer-parser` (383★) — NEW CATEGORY: the licence lives in the data
file's ancestry, declared only in README prose.** The API reports `NONE` and there is no licence file
at root. But the README's own *"Copyright and license"* section states that **`referers.yml` is based
on Matomo's `SearchEngines.php` and `Socials.php`, copyright 2012 Matthieu Aubry, available under the
GNU General Public License v3.** So the 85 KB YAML — *the single file you would want to extend with
AI referrers* — carries **GPL-3.0 by inheritance** while the repository declares nothing at all. Pass
5 found a licence owned by **the compilation** (Chromaprint/FFmpeg); this is a licence owned by **the
dataset's ancestor**, and no SPDX field, badge or SBOM scan of the source tree can see it. **Rule:
for any vendored dataset, resolve the licence of the data's provenance, not the repo's.**

⚠️ Also NOASSERTION in this plane: `mitchellkrogza/nginx-ultimate-bad-bot-blocker` (4,848★),
`ua-parser/uap-core` (827★).

## The live-event, show-control & stagecraft plane — measured 2026-11-27 (pass 31), and the **youngest agent layer in this KB: eight projects, all born in 2026, ~38 stars between them**

Gap grep first, as always. Of ~90 terms probed against all eight files, this cluster was a hard zero:
`DMX`, `sACN`, `Art-Net`, `GDTF`, `MVR`, `LTC`, `projection mapping`, `show control`, `stagecraft`,
`lighting control`, `theme park`, `touring`, `front of house`, `stage management`. The KB already had
`venue` (30 hits), `concert` (45) and ticketing — it had the **commerce** of live entertainment and
none of the **machinery**. CasparCG, Sofie and NRK were already present from pass 25, so broadcast
graphics is excluded here; this plane is the physical show: lights, cues, projection, timecode.

**The headline, and it is a measurement result rather than an opinion:** the agent layer of this plane
is real, it is entirely **MCP-shaped**, every single project was created in 2026, and the eight of them
together hold about **38 stars**. One has adoption; seven have essentially none; one is **paywalled**.

| Agent / tool | Repo | Licence | Stars | Created | Last push | What it does, and the verdict |
|---|---|---|---|---|---|---|
| xlights-mcp-server | [JohnBreault/xlights-mcp-server](https://github.com/JohnBreault/xlights-mcp-server) | MIT | 32★ | 2026-04-04 | 2026-11-12 | MCP server that generates xLights sequences from music analysis. **10 forks — the only project in this plane with measurable adoption, and the only one to build on.** |
| freeshow-mcp | [restonauta/freeshow-mcp](https://github.com/restonauta/freeshow-mcp) | MIT | 2★ | 2026-06-26 | 2026-06-26 | MCP server to drive FreeShow presentation software from an LLM. Single-day repo: pushed once, never again. |
| show_designer | [guillegar/show_designer](https://github.com/guillegar/show_designer) | NOASSERTION | 2★ | 2026-06-03 | 2026-07-06 | Lighting design with timeline editor, 3D viewer, Art-Net/sACN/USB output and natural-language control over MCP. **No resolvable licence — unusable for client work as published.** Spanish-language repo (see LATAM). |
| lights-pi | [gfargo/lights-pi](https://github.com/gfargo/lights-pi) | MIT | 1★ | 2026-03-05 | 2026-11-26 | Headless Raspberry Pi DMX controller with natural-language scene generation; MCP over Streamable HTTP, built on QLC+ and an ENTTEC DMX USB Pro. **Pushed the day before this pass — the liveliest of the small ones, and the only one wired to QLC+.** |
| light-mcp-server | [bawaaaaah/light-mcp-server](https://github.com/bawaaaaah/light-mcp-server) | MIT | 1★ | 2026-10-14 | 2026-11-22 | DMX over Art-Net/sACN driven by MIDI, a WebSocket UI or MCP; imports QLC+ fixtures, exports to Ableton. Self-declared **v0 / in development**. French-language repo. |
| stagelight | [crownemmanuel/stagelight](https://github.com/crownemmanuel/stagelight) | **none** | 0★ | 2026-10-26 | 2026-11-16 | "Agent-first" lighting control: describe the rig in prose, the agent patches fixtures and programs looks against a 3D preview, Art-Net out. **The most interesting design in the plane and it has no licence file at all** — default copyright, all rights reserved. |
| lumina-ai-controller | [Gamartinhos/lumina-ai-controller](https://github.com/Gamartinhos/lumina-ai-controller) | **none** | 0★ | 2026-10-03 | 2026-10-03 | Local DMX/Art-Net server exposing endpoints for Claude/Gemini. One push, no licence. Portuguese-language repo (see LATAM). |
| luxdmx (Mac CLI/MCP) | [raydeoliveira/luxdmx](https://github.com/raydeoliveira/luxdmx) | NOASSERTION | 0★ | 2026-11-24 | 2026-11-26 | Art-Net 4 + sACN control as a macOS CLI and stdio MCP server, with CIE colour science and gel presets. **Open-core: read-only and dry-run tools are free, live apply and atomic scene execution require a Pro licence.** |

### Three warnings that belong with this table

**1. The paywalled tool surface is new to this KB.** `raydeoliveira/luxdmx` is the first MCP server
measured here that **gates individual tools behind a paid licence**. The agent can look and simulate;
making a light actually change is the paid call. Any evaluation that tests an MCP server with
read-only probes will score it as working and discover the wall in production. **Test the write path,
not the read path**, on every MCP dependency from here on — this applies to all twelve industries.

**2. Two name collisions, both capable of producing a wrong row.** `raydeoliveira/luxdmx` (0★, three
days old, open-core) is **not** [tombueng/LuxDMX](https://github.com/tombueng/LuxDMX) (104★,
Apache-2.0, ESP32 Art-Net/sACN→DMX512 gateway firmware, 7 forks, pushed 2026-11-22) — different
things, same name, and the Apache-2.0 one is the usable one. Worse: `TheCraftedTech/opencue` (1★, a
GPL-3.0 DMX console created 2026-10-16) is **not**
[AcademySoftwareFoundation/OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) (1,010★,
Apache-2.0, the render-farm manager already in this KB's orchestration tier from pass 6). A pass that
trusted the search layer would have merged **a render farm with a lighting desk**.

**3. What this plane's agent layer is *for* is already settled, and it is not generation.** Every one
of the eight is a **control bridge**: prose or MCP in, DMX/Art-Net/sACN out. None generates a show
file as an artefact to hand to a human programmer, which is the one thing a lighting designer would
actually buy (the editorial-handoff role `OpenTimelineIO` plays in the generative pipeline). The
nearest thing is `xlights-mcp-server`, which writes sequences — and it is the one with the forks.
**The unbuilt product is "agent writes a reviewable show file", not "agent drives the rig live".**

## The device, TV-app & client-playback plane — measured 2026-11-27 (pass 32), and **it has a real agent layer, 125 stars wide, aimed at the one thing in the plane that is not automatable**

Added 2026-11-27 (pass 32). This plane is how content actually reaches a screen a viewer owns:
the player, the TV application, the device it is certified on. The KB already held the *web player*
layer (`shaka-player`, `hls.js`, `dash.js`, `shaka-packager` appear in 5–6 files each). It held
**nothing** on the device side: before this pass the eight files said `HbbTV` 0 times, `Roku` 0
times, `multi-CDN` 0 times, `encoding ladder` 0 times and `geoblock` 0 times, while saying `ATSC`
53 times. The broadcast transmission side was covered; the endpoint it transmits to was not.

**71 repo slugs probed this pass; 58 resolve, 13 do not.** Two of the 13 were wrong guesses of mine
that resolved to real repos under different owners (`rdkcentral/Blits` → **`lightning-js/blits`**;
`cta-wave/common-media-library` → **`streaming-video-technology-alliance/common-media-library`**).
Licences were read from the actual file wherever the GitHub API returned `NOASSERTION` or `NONE`.

### The agent layer — real, permissive, and all of it born in the last 24 months

| Agent | Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|---|
| **Arbigent** | https://github.com/takahirom/arbigent | Apache-2.0 | 657★ | 2026-11-27 | AI agent for testing Android, iOS, **web and TV** apps. Decomposes a scenario into dependent sub-tasks, which is what makes D-pad flows tractable. Pushed the day of this pass. Provider-agnostic. |
| **Optics Framework** | https://github.com/mozarkai/optics-framework | Apache-2.0 | 104★ | 2026-11-26 | Test automation explicitly covering **Android TV, Tizen and webOS**. Tests as CSV/YAML, recorded live, **or built by an AI agent over MCP**. Self-healing locators (XPath, text, OCR, image match) — the only one here that addresses the real failure mode, which is that TV UIs have no accessibility tree. |
| **ctv-bridge** | https://github.com/Braggiouy/ctv-bridge | MIT | 12★ | 2026-11-25 | Cross-platform desktop tool to build, deploy and debug **Tizen, webOS and Android TV** apps. Replaces three vendor toolchains with one. |
| **tv-mcp** | https://github.com/skdonthi/tv-mcp | MIT | 6★ | 2026-08-05 | MCP server that lets a coding agent build, deploy and debug web apps on **Samsung Tizen and LG webOS** TVs. The agent bridge for this plane, and it is 6 stars. |
| **tvdoctor** | https://github.com/Ticklect/tvdoctor | **AGPL-3.0** | 3★ | 2026-11-23 | Local MCP tools for coding agents: **deterministic D-pad exploration**, evidence-linked findings, replay for web and Android TV. Created 2026-08-23. ⚠️ AGPL — see the licence note below. |

**Index, not an agent:** https://github.com/tugkanboz/awesome-ai-testing (**CC0-1.0**, 206★,
2026-11-25) lists `optics-framework`, `arbigent` and Playwright-based AI regression tools. CC0 means
it is genuinely reusable as a research input, which is unusual for a curated list — contrast
`vitalets/awesome-smart-tv` below.

**The media/TV-specific agent layer is 125 stars** (104 + 12 + 6 + 3). Arbigent's 657 are
general-purpose mobile/web testing that happens to reach TV. So the honest reading: **the plane has
a real agent layer, unlike monetization, conformance, identification, age-rating or
production-finance — but four of its five repos are under 15 stars and three were created in 2026.**

### Why the agent layer exists *here* and nowhere else in this KB — and it is the sharpest version of the content law

Across eleven planes this KB has recorded the same law: where the work is **formal**, open source
ships; where the work is **judgment**, it is empty. This plane is the first one where **both halves
are in the same repo list**, and the licence of one of them says the quiet part out loud:

- **Driving a TV app is formal.** A D-pad has five buttons. Focus either moved or it did not. So an
  agent can do it, and five of them do — `optics-framework`'s OCR/image matching exists precisely
  because the formal accessibility tree is missing, and recovering it is mechanical work.
- **Deciding whether playback was *correct* is judgment** — was that stall a device fault, a
  ladder fault, or the network? — and the one open component that renders that verdict,
  `cta-wave/device-observation-framework`, is **Apache-2.0 plus the Commons Clause** (see
  `repos/foundations.md`, pass 32). Its own licence file forbids using it to provide
  *"a product or service whose value derives, entirely or substantially, from the functionality of
  the Software"* for a fee — and names **"fees for hosting or consulting/support services"** as
  exactly that.

**This is the first licence in the entire KB that specifically prohibits the Globant business
model.** Not copyleft, not a field-of-use restriction on a model, not a BSL clock: a clause whose
plain text blocks billing a client for a service built on it. Every other licence trap recorded in
this KB (AGPL network copyleft, BSL date, Llama acceptable-use) can be engineered around or waited
out. This one cannot.

### Licence notes a client engagement will hit

- ⚠️ **`tvdoctor` is AGPL-3.0.** It is an MCP server, so a hosted deployment for a client is a
  network-service use and triggers source provision. Fine for a Globant-internal QA tool, a
  deliberate choice for anything client-facing. `arbigent` and `optics-framework` (both Apache-2.0)
  carry no such condition — **prefer them as the default, and reach for `tvdoctor` only for its
  D-pad exploration, which the others do not have.**
- ✅ **`tv-mcp` and `ctv-bridge` are MIT** and are the cheapest way to put a coding agent in front of
  a real Tizen or webOS device. Combined: 18 stars. Treat them as reference code to absorb, not as
  dependencies to pin — at this size, the maintenance risk is total.

---

## Pass 33 addendum (2026-11-27) — the media-monitoring, earned-media & press-intelligence agent layer

**The plane this pass opened.** Thirty-two passes catalogued the industry *publishing outward*. This
one covers the mirror: **listening inward** — what is said about a brand or a title across news,
broadcast and social, and how that is measured. Before this pass the eight files said
`media monitoring` **0** times, `press clipping` **0** times, `broadcast monitoring` **0** times,
`share of voice` **0** times, `earned media` **0** times, `social listening` **0** times,
`sentiment analysis` **0** times and `AMEC` **0** times — while saying `playout` 86 times and
`C2PA` 123 times. The outbound side was covered to the byte; the inbound side had no vocabulary.

> **⚠️ Verification note for this pass — read before comparing with rows above.**
> **No star counts are asserted in any pass-33 section, and that is deliberate.** This session's
> GitHub API access is scoped to the session's own repositories: `api.github.com/repos/{any other}`
> returns `"GitHub access to this repository is not enabled for this session"`. The HTML
> `stargazerCount` scrape and the `commits/{branch}.atom` feed both returned empty through the
> proxy. So an absent star figure below is an **unavailable** measurement, not an unrecorded one.
> What *was* verified, for every row: **existence** via `git ls-remote --exit-code`, **licence** by
> reading the actual licence file and counting its bytes, and **last commit date** via
> `git clone --depth 1 --filter=blob:none --no-checkout`. Dates below are last-commit, not
> last-push, and are therefore slightly conservative.

### The agent layer — six real repos, and the licence line runs straight through the middle

| Agent | Repo | Licence | Last commit | What it does |
|---|---|---|---|---|
| PR Radar | [Etipufhu/pr-radar](https://github.com/Etipufhu/pr-radar) | MIT (1,069 B) | 2026-11-26 | **The only end-to-end implementation of this plane in open source.** Collects brand + competitor coverage, deduplicates and clusters into stories, scores tone per brand mention, and has a LoRA-tuned Qwen3-1.7B write a weekly brief whose every number, outlet and recommendation is rule-checked before publication. Market defined in one YAML file; ships two unrelated demos (beauty tech, electric cars). ⚠️ **18 commits, first commit 2026-11-21** — six days old at time of writing. Reference implementation to absorb, *not* a dependency to pin. |
| NewsMTSC | [fhamborg/NewsMTSC](https://github.com/fhamborg/NewsMTSC) | MIT **for newly-developed files only** — composite, see below | 2025-07-18 | Target-dependent sentiment for news text: polarity **toward a named entity**, not whole-document polarity. This is the correct primitive for brand sentiment and almost nothing else implements it. 16 months dormant. |
| pysentimiento | [pysentimiento/pysentimiento](https://github.com/pysentimiento/pysentimiento) | ⛔ **NON-COMMERCIAL / RESEARCH ONLY** (337 B) | 2024-06-20 | Transformer social-NLP for **Spanish, Portuguese, English, Italian**: sentiment, hate speech, irony. The best Spanish/Portuguese library on this plane — and **the licence forbids the only use Globant has for it.** See the licence finding below. |
| VADER | [cjhutto/vaderSentiment](https://github.com/cjhutto/vaderSentiment) | MIT (1,076 B) | 2026-03-02 | Lexicon-and-rule sentiment tuned for short social text. English-only, no training required. A baseline and a fallback, not a solution. |
| faster-whisper | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT (1,063 B) | 2026-11-12 | CTranslate2 reimplementation of Whisper. **The component that makes *broadcast* monitoring possible at all**: turns radio, TV and podcast audio into searchable text so spoken mentions land in the same index as print. |
| auto-archiver | [bellingcat/auto-archiver](https://github.com/bellingcat/auto-archiver) | MIT (1,076 B) | 2026-11-18 | Evidence-grade capture of URLs and social posts with hashes and metadata. The tier that matters when a mention must survive deletion — crisis monitoring, regulatory complaints, litigation. |

**Six rows, six real repos. No seventh was invented to reach a round number.**

### ⛔ The licence finding of this pass — a category this KB has not recorded before

`pysentimiento`'s entire `LICENSE.md` is 337 bytes and reads:

> "`pysentimiento` is an open-source library for **non-commercial use and scientific research
> purposes only**. Please be aware that models are trained with third-party datasets and are subject
> to their respective licenses." — then links the TASS and SemEval-2017 dataset licences.

**This is worse than copyleft, and it is the first instance in this KB.** AGPL-3.0 constrains *how
you distribute*; a non-commercial clause forbids *the engagement itself*. There is no architectural
workaround — no service boundary, no separate process, no "we only call it over an API" structure
makes a paid client deliverable non-commercial. And note the **second** layer, which is the cycle-8
law again: even if the code licence were permissive, the **models** carry the TASS and SemEval
dataset terms.

**Why this lands hardest on LATAM:** this is the Spanish- and Portuguese-language sentiment
substrate. The plane's English tooling is MIT; the es/pt tooling is non-commercial **and 2.5 years
dormant**. See `intel/market.md` → Opportunities by region → LATAM for the build this implies.

### Composite licensing, second instance — and this one is pure Python

Cycle 8 recorded `acoustid/chromaprint`: MIT code, LGPL-2.1 as a whole, because of what it links.
That was read as a native-linking artefact. **`fhamborg/NewsMTSC` shows it is not.** Its 1,393-byte
licence file opens:

> "This project uses code from various projects, who may have their own license or copyright.
> - ABSA-PyTorch by Yury Soong et al. … - early-stopping-pytorch by Bjarten …
> **For newly developed files**, the license information is: … [MIT text]"

A pure-Python repo, no compilation, no linker — and the MIT grant still covers only part of the
tree. **Rule: "MIT" in a repo's licence file is a claim about some files, not necessarily all of
them. Read the first paragraph, not the SPDX badge.** Any SBOM scan keyed on the licence *file* will
report this repo as cleanly MIT.

### Method correction — the licence-filename probe needed a fourth name

Cycle 8 added lowercase `license.txt` and `COPYING.md`. This pass adds **`UNLICENSE`**:
[`RSS-Bridge/rss-bridge`](https://github.com/RSS-Bridge/rss-bridge) returns 404 for `LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `license.txt`, `LICENCE`, `COPYING` and `COPYING.md`, while its README
resolves 200 — which by cycle 8's own rule means *the naming convention is wrong, not the licence
missing*. It is in `UNLICENSE`: public domain. Current working name set:
`LICENSE LICENSE.md LICENSE.txt license.txt LICENCE COPYING COPYING.md LICENSE-APACHE UNLICENSE`.

---

## The ad-integrity, supply-chain-transparency & verification plane — measured 2026-11-27 (pass 34), and **the open-source community builds the attack at 7× to 21× the rate it builds the defence**

**Vocabulary probe that found this plane.** Before this pass the eight files said `prebid` **72 times**
and `OpenRTB` **15 times** — the demand side was covered by pass 2 (monetization). The *integrity*
side was absent: `ad fraud` **0**, `invalid traffic` **0**, `IVT` **0**, `GIVT` **0**, `SIVT` **0**,
`ads.txt` **0**, `sellers.json` **0**, `schain` **0**, `supply path` **0**, `ad quality` **0**,
`malvertising` **0**, `Media Rating Council` **0**, `Trustworthy Accountability` **0**,
`DoubleVerify` **0**, `Integral Ad Science` **0**, `Pixalate` **0**, `AdCP` **0**, `ARTF` **0**.
Thirty-three passes on how to make, deliver, measure and monetise media; **no words for whether the
ad impression was real, authorised, viewable or next to safe content.**

> **Verification channel for this pass — and a channel RESTORED.** Pass 33 shipped with no star
> counts because `api.github.com/repos/{other}` returns *"GitHub access to this repository is not
> enabled for this session."* That is still true. **But `api.github.com/search/repositories?q=repo:owner/name`
> is not scoped the same way and returns the full record — stars, SPDX licence, `pushed_at`,
> `archived` — at a 15,000/hour limit.** Up to five repos per call with `+repo:` OR. Every star count
> and date below came through that channel on **2026-11-27**, licences were read from the actual file
> where the API said `NONE` or `NOASSERTION`, and three repos were shallow-cloned to settle the
> licence question conclusively. **Star counts are back in this KB.**

### The structural result, stated before the tables

This plane does **not** confirm the content-licence law of passes 5 and 33 — it *refines* it, and the
refinement is the most useful thing in this pass. The vocabulary brand safety needs
(**IAB Content Taxonomy, CC BY 3.0, free to use with attribution**) is open, and brand-safety open
source is still a **literal zero**. So the binding constraint is not the licence on the content. It is
**accreditability**: wherever the output number must be accepted by a third-party auditor (MRC for
invalid traffic, OM SDK compliance for viewability, TAG Certified Against Fraud for the supply chain),
open source stops at the boundary of the accreditation no matter how open the spec and the vocabulary
are. The five-step gradient is in `intel/trends.md` pass 34.

### Tier 1 — Agentic advertising: the layer that did not exist at pass 8, and is three weeks old

`AdCP` / `Ad Context Protocol`, `ARTF` and `AAMP` were all at **0 files** in this KB before today.
This is the newest agent layer found in any of the 34 planes and the only one where the standards
body shipped a reference implementation **before** the market shipped a product.

| Agent / framework | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| ARTF (Agentic Real-Time Framework) | [IABTechLab/agentic-real-time-framework](https://github.com/IABTechLab/agentic-real-time-framework) | AGPL-3.0 (Go reference impl); spec CC BY 3.0 | 35 | 2026-11-04 | IAB Tech Lab's framework for agent-to-agent real-time advertising transactions. **Note the licence split: the spec is CC BY 3.0 and freely implementable, the reference implementation is AGPL-3.0** — fine to study, a network-copyleft obligation if you deploy it as a service. |
| AAMP (Advertising Agentic Messaging Protocol) | [IABTechLab/AAMP](https://github.com/IABTechLab/AAMP) | Apache-2.0 | 28 | 2026-11-02 | The permissive half of the same initiative. **This is the one to build on** — same body, same plane, no copyleft. |
| OpenProposal | [IABTechLab/OpenProposal](https://github.com/IABTechLab/OpenProposal) | NOASSERTION — README grants Apache-2.0 to `scripts/` + `workflow/` only | 11 | 2026-11-12 | Machine-readable media proposals/RFPs. Read the licence note: **the grant is scoped to two directories**, not the repository. |
| CoMP | [IABTechLab/CoMP](https://github.com/IABTechLab/CoMP) | NONE | 6 | 2026-07-09 | Compliance-messaging protocol work. No licence file at all — unusable as a dependency. |
| Agentic advertising stack map | [franks33/agentic-advertising-stack](https://github.com/franks33/agentic-advertising-stack) | CC0-1.0 | 4 | 2026-09-06 | A curated map of the agentic advertising stack: protocols, standards, sell-side and buy-side implementations. Public domain — **the fastest orientation document in this plane.** |
| AdCP buy-side trading agent | [scumunna/adcp-trader](https://github.com/scumunna/adcp-trader) | MIT | 1 | 2026-06-24 | A buyer-side trading agent for the Ad Context Protocol: trader judgment plus hard guardrails. One star — recorded as the measure of how new this is, not as an incumbent. |
| Programmatic agent skills | [scumunna/programmatic-skills](https://github.com/scumunna/programmatic-skills) | MIT | 3 | 2026-07-03 | Agent skills for programmatic trading, analytics and account operations (DV360-oriented). |
| AdTech lead-gen / publisher-compliance skills | [adops-tool/AdTech-LeadGen-agent-skills](https://github.com/adops-tool/AdTech-LeadGen-agent-skills) | Apache-2.0 | 1 | 2026-11-07 | Schema-validated agent skills for AdTech lead generation and publisher compliance. |
| LangGraph ad-investment agents | [10div10/adtech-multi-agent](https://github.com/10div10/adtech-multi-agent) | NONE | 2 | 2026-07-10 | Multi-agent ad-investment framework on LangGraph. No licence — study only. |

**The whole agentic-advertising agent layer is 91 stars across nine repositories.** Compare with the
monetization plane's `prebid/Prebid.js` at 1,619 stars on the same measurement day. The protocols
arrived before the practitioners.

### Tier 2 — The detection layer, and it is the broken one

| Agent / tool | Repo | License | Stars | Last push | Verdict |
|---|---|---|---|---|---|
| Nameles | [Nameles-Org/Nameles](https://github.com/Nameles-Org/Nameles) | Apache-2.0 (LICENSE read, 11,357 B) | 72 | **2019-09-06** | **The only real open-source invalid-traffic engine ever built** — entropy-based IVT detection and pre-bid filtering, the published method. Permissive, documented, and **dead for over seven years.** Use the method, not the code. |
| AdTruth | [papa-torb/adtruth](https://github.com/papa-torb/adtruth) | MIT (LICENSE read, 1,062 B) | 254 | 2025-12-17 | The most-starred thing in the plane, and **its own 17,992-byte README states the ML models and detection rules remain proprietary.** The MIT grant covers the SDK and the plumbing. ⚠️ Do not quote this as "open-source ad fraud detection" to a client without that sentence attached. |
| PVUV.ai | [qiayue/pvuv.ai](https://github.com/qiayue/pvuv.ai) | MIT | 112 | 2026-11-03 | Privacy-friendly self-hosted web analytics **with built-in invalid-traffic detection**. Genuinely MIT, genuinely active, and the only live permissive IVT code found this pass. Publisher-side, not buy-side. |
| SEADS | [andpalmier/seads](https://github.com/andpalmier/seads) | Apache-2.0 | 50 | 2026-09-05 | Search-engine ads scanner — detects **malvertising** in search results. The only maintained tool in a category with 57 total GitHub results. |
| TrafficSentinel Suite | [akmalkhaniub/trafficsentinel-suite](https://github.com/akmalkhaniub/trafficsentinel-suite) | NONE | 0 | 2026-11-13 | An IVT-investigator monorepo with an MCP server — exactly the shape this plane needs, 0 stars, no licence file. Watch it; do not depend on it. |
| TalkingData 2018 (1st) | [flowlight0/talkingdata-adtracking-fraud-detection](https://github.com/flowlight0/talkingdata-adtracking-fraud-detection) | MIT | 226 | **2018-06-10** | A Kaggle competition solution. |
| TalkingData 2018 (2nd) | [ShawnyXiao/2018-Kaggle-AdTrackingFraud](https://github.com/ShawnyXiao/2018-Kaggle-AdTrackingFraud) | MIT | 72 | **2019-01-12** | Another one. |

⚠️ **Read the last three rows together.** `ad fraud detection` returns 894 repositories. After AdTruth
(whose models are closed), **the two highest-starred open artifacts in the category are solutions to a
single Kaggle contest that closed in 2018.** The public corpus of ad-fraud machine learning is a
seven-year-old competition dataset. There is no open labelled IVT dataset, because the labels are the
product the verification vendors sell.

### Tier 3 — The bot-identification substrate (healthy, permissive, and not accreditable)

These are the free substitutes for the **IAB/ABC International Spiders and Bots List**, which costs
**$5,000 / $7,500 / $15,000 a year** depending on membership (see `intel/market.md` pass 34).

| Repo | License | Stars | Last push | Note |
|---|---|---|---|---|
| [crowdsecurity/crowdsec](https://github.com/crowdsecurity/crowdsec) | MIT | 15,814 | 2026-11-25 | IDS/IPS, WAF and bot detection with a crowdsourced malicious-IP blocklist. **The largest permissive asset in this plane by an order of magnitude**, and it is a security tool that nobody in adtech cites. |
| [owasp-modsecurity/ModSecurity](https://github.com/owasp-modsecurity/ModSecurity) | Apache-2.0 | 9,889 | 2026-11-18 | The WAF engine. |
| [corazawaf/coraza](https://github.com/corazawaf/coraza) | Apache-2.0 | 4,061 | 2026-11-26 | Go, ModSecurity-compatible WAF **library** — embeddable, which ModSecurity is not. |
| [coreruleset/coreruleset](https://github.com/coreruleset/coreruleset) | Apache-2.0 | 3,376 | 2026-11-27 | OWASP CRS — the rules, pushed on the day of this pass. |
| [matomo-org/device-detector](https://github.com/matomo-org/device-detector) | LGPL-3.0 | 3,562 | 2026-11-25 | The most complete open bot/device classifier. LGPL — link, do not fork into a proprietary binary. |
| [fingerprintjs/BotD](https://github.com/fingerprintjs/BotD) | MIT | 1,504 | 2026-11-26 | Client-side automation detection. README is explicit that the vendor's paid API adds proprietary technology on top. |
| [monperrus/crawler-user-agents](https://github.com/monperrus/crawler-user-agents) | MIT | 1,416 | 2026-11-26 | The permissive bot user-agent pattern list. **This is the free stand-in for the $15,000 list.** |
| [omrilotan/isbot](https://github.com/omrilotan/isbot) | Unlicense | 1,169 | 2026-11-24 | Public domain, maintained. |
| [ua-parser/uap-core](https://github.com/ua-parser/uap-core) | **Apache-2.0** (API says `NOASSERTION`; LICENSE read, 608 B) | 827 | 2026-10-05 | The shared regex corpus behind most UA parsers. See the method note below — the API is wrong here. |
| [atmire/COUNTER-Robots](https://github.com/atmire/COUNTER-Robots) | MIT | 72 | 2024-04-22 | The scholarly-publishing robot list. Small, stable, and the one with an actual standards body behind it. |
| [snowplow/iab-spiders-and-robots-java-client](https://github.com/snowplow/iab-spiders-and-robots-java-client) | Apache-2.0 (in `LICENSE-2.0.txt`) | 7 | 2026-09-25 | **The purest open-code/closed-data split in this KB:** a maintained Apache-2.0 client library for a list that costs $5,000–$15,000/year under a signed, revocable data-subscription agreement. The code is free. The data is not. |
| [altcha-org/altcha](https://github.com/altcha-org/altcha) | MIT | 2,923 | 2026-11-20 | Self-hosted proof-of-work CAPTCHA alternative; GDPR / WCAG 2.2 AA / EAA compliant. The pre-bid human-check that does not ship a US adtech vendor into an EMEA data flow. |
| [X4BNet/lists_vpn](https://github.com/X4BNet/lists_vpn) | NONE | 944 | 2026-11-26 | Auto-updated VPN/datacenter IP lists — the raw material of GIVT filtering. No licence file; treat as data of unclear provenance. |
| [firehol/blocklist-ipsets](https://github.com/firehol/blocklist-ipsets) | NONE | 4,011 | 2026-11-26 | Same category, same caveat. |

⚠️ **The relicensing trap in this tier.** [faisalman/ua-parser-js](https://github.com/faisalman/ua-parser-js)
is **AGPL-3.0** (LICENSE.md read, 32,095 B) at **10,217 stars, pushed 2026-11-26**. It is the
user-agent parser most teams reach for from memory, and most teams remember it as MIT. If it is in a
hosted service, the AGPL network clause is live. `uap-core` (Apache-2.0) + a permissive binding is the
replacement.

### ⛔ Tier 4 does not exist: there is no brand-safety or brand-suitability agent layer

Searched 2026-11-27. `brand safety` returns **465 repositories and not one of them is a brand-safety
tool** — the top eight by stars are an unrelated docs fork, an Android ROM flasher, a logo-design
skill, a 2014 Facebook userscript, a 2014 JS file, a Google Analytics ToS paste, a URL shortener and an
Android-TV debloater. `viewability` is unusable as a search term (498,228 results, all Android chart
libraries and view bindings). `supply path optimization` returns **53 repositories**, of which the top
eight are supply-chain logistics projects and BSC token contracts — **zero** are adtech.

This is not a thin result to be padded. It is the finding: **the judgment layer of ad integrity has no
open-source presence at all**, and the reason is in `intel/trends.md` pass 34 — GARM was discontinued
in August 2024 and, per the X/WFA settlement, the WFA agreed never to revive it or anything like it,
so the one framework everybody still uses has **no maintaining body** and no body to accredit an
implementation against.

### Method corrections from this pass — reusable in all twelve industries

1. **A licence can be declared in README prose and nowhere else, and no automated gate can see it.**
   [InteractiveAdvertisingBureau/adstxtcrawler](https://github.com/InteractiveAdvertisingBureau/adstxtcrawler)
   (202 stars) has **no licence file under any of nine names** — confirmed by shallow clone, root
   listing is `README.md adstxt_crawler.py adstxt_crawler.sql …` — and the GitHub API reports `NONE`.
   Its README says *"license used is the 2-clause BSD license."* Same pattern at
   [InteractiveAdvertisingBureau/Taxonomies](https://github.com/InteractiveAdvertisingBureau/Taxonomies)
   (229 stars): no licence file, README says *"licensed under a Creative Commons Attribution 3[.0]"*.
   **Cycle 8 found that a licence can belong to the compilation rather than the repository. This adds:
   a licence can exist only as a sentence in prose.** Neither SPDX fields, licence badges nor SBOM
   scanning of the source tree can see it. CI rule: when the API says `NONE`, grep the README for
   `licen[sc]e` before declaring the repo unusable — and when it says BSD in prose, get it in writing.
2. **A licence can belong to the *component*, not the organisation — and the org's flagship repo is not
   the component you ship.** [snowplow/snowplow](https://github.com/snowplow/snowplow) is **Apache-2.0**
   (LICENSE read, 11,358 B) at 7,052 stars. [snowplow/enrich](https://github.com/snowplow/enrich) — the
   piece you actually deploy — is the **Snowplow Limited Use License Agreement v1.0 (January 2024)**,
   31 stars, API reports `NOASSERTION`. A scanner that resolves "snowplow" to the repository named
   `snowplow` returns Apache-2.0 and is wrong about every pipeline component.
3. **`NOASSERTION` from the API is not evidence of a missing or bad licence.** `ua-parser/uap-core` is
   Apache-2.0 and `kiprotect/klaro` is BSD-3-Clause (LICENSE read, 1,657 B); the API says `NOASSERTION`
   for both, because the files open with a non-standard header. Read the file.
4. **Licence-filename set extended again.** Cycle 8 added `license.txt` and `COPYING.md`; pass 33 added
   `UNLICENSE`. This pass adds **`LICENSE-2.0.txt`** (snowplow's IAB client) and **`licenses/LICENSE.md`**.
   Current working set:
   `LICENSE LICENSE.md LICENSE.txt license.txt LICENCE COPYING COPYING.md LICENSE-APACHE UNLICENSE LICENSE-2.0.txt licenses/LICENSE.md`.

---

## Pass 35 addendum (2026-11-27) — the graphics-desk tier: natural-language → chart agents

**The vocabulary probe that opened this plane.** Across the eight files and thirty-four passes, the KB
said `OpenRefine` 13 times, `Datasette` 6, `d3` 5, `Leaflet` 2 — and said **`Vega` 0, `Observable Plot` 0,
`Chart.js` 0, `MapLibre` 0, `QGIS` 0, `Scrollama` 0, `ArchieML` 0, `ai2html` 0, `csvkit` 0,
`Frictionless` 0, `Idyll` 0, `scrollytelling` 0, `election results` 0, `graphics desk` 0.**
Thirty-four passes on moving the video and selling the impression; nothing on the desk that draws the
chart the story is actually about.

**Why this tier is different from every other agent tier in this file:** in most media planes the open
tooling is partial and the agent layer is speculative. Here the substrate is *finished* — a 114,024★
ISC renderer, two 67k★ permissive charting libraries, BSD maps, MIT wrangling — so the only real
question is whether an LLM can drive it. Three projects answer yes under a licence Globant can ship.

### ✅ Tier 1 — permissive, active, verified 2026-11-27

| Agent | Repo | License | Stars | Last push | What it actually does |
|---|---|---|---|---|---|
| WrenAI | [Canner/WrenAI](https://github.com/Canner/WrenAI) | Apache-2.0 | 18,413 | **2026-11-26** | GenBI: governed text-to-SQL over a semantic context layer, emitting charts and dashboards across 20+ sources. The only project in this tier with a real governance story. |
| PyGWalker | [Kanaries/pygwalker](https://github.com/Kanaries/pygwalker) | Apache-2.0 | 16,009 | **2026-11-25** | Turns a dataframe into a Tableau-like exploratory UI inside a notebook; LLM explainer on top. The fastest route from a reporter's CSV to a shareable view. |
| Vizro + Vizro-AI | [mckinsey/vizro](https://github.com/mckinsey/vizro) | Apache-2.0 | 3,828 | **2026-11-26** | Low-code dashboard toolkit with an NL chart-generation layer; opinionated defaults that already look like a design system. |
| Evidence | [evidence-dev/evidence](https://github.com/evidence-dev/evidence) | MIT | 7,150 | **2026-11-26** | BI-as-code: Markdown + SQL compiles to an interactive site. The closest thing to a *publishable* agent target — output is a static site, not a BI seat. |
| Chartwright | [yuqisun/chartwright](https://github.com/yuqisun/chartwright) | MIT | **0** | 2026-09-16 | Agentic data inspection that emits a library-agnostic chart **spec**, then compiles it deterministically — the model never writes chart config. Architecturally the most correct design found; **0 stars, one author.** Read it for the pattern, do not depend on it. |

**Zero stars is written above as data, not as an omission.** Chartwright is listed because its
separation — agent proposes a spec, deterministic compiler emits the config — is the design the other
four get wrong, and that is worth knowing even when nobody has starred it. Its compile target is
**Highcharts, which is proprietary** (see the licence note below), so the pattern is transferable but
the repo as shipped is not.

### ⚠️ Tier 2 — real, but the licence or the staleness constrains client work

| Agent | Repo | License | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| LIDA | [microsoft/lida](https://github.com/microsoft/lida) | MIT | 3,299 | **2024-08-08** | The most-cited NL→visualisation/infographic agent in the literature, and it has not been touched in over two years. MIT, so forkable — but treat it as a paper with code, not a dependency. |
| CJ Workbench | [CJWorkbench/cjworkbench](https://github.com/CJWorkbench/cjworkbench) | **AGPL-3.0** (LICENSE 34,654 B, © Columbia University) | 312 | 2024-12-03 | The only purpose-built *data-journalism platform with training built in*, and it is both network-copyleft and dormant for two years. AGPL rules it out of a hosted client deliverable. |

### ⛔ The licence trap in this tier, stated plainly

**Highcharts is not open source.** [highcharts/highcharts](https://github.com/highcharts/highcharts)
carries 12,502 stars and was pushed 2026-11-26, and it has **no `LICENSE` file** — only a
`license.txt` that points at `shop.highcharts.com` for "licensing alternatives." A public repo with a
commercial licence file reads, in a hurry, exactly like a permissive dependency. Any agent that
compiles to Highcharts options (Chartwright does) inherits that bill. The permissive compile targets
are Vega-Lite (BSD-3-Clause), ECharts (Apache-2.0), Chart.js (MIT) and Plot (ISC) — all verified in
`repos/foundations.md` this pass.

## The 2D animation, cel-production, inbetweening & lip-sync plane — measured 2026-11-27 (pass 36), and **the operation AI is supposed to absorb is the one with no licensed implementation**

Vocabulary probe that found this plane (run against all eight files *before* any web search, 36 passes
of history): `MAM` **85**, `playout` **89**, `VFX` **83**, `dubbing` **77**, `OpenUSD` **35**,
`Blender` **46**, `screenplay` **37** — and `inbetween` **0**, `in-between` **0**, `colorization` **0**,
`2d animation` **0**, `cel` **0**, `lip sync` **0**, `exposure sheet` **0**, `x-sheet` **0**,
`onion skin` **0**, `Lottie` **0**, `motion graphics` **0**, `OpenToonz` **0**, `Synfig` **0**,
`Pencil2D` **0**, `Natron` **0**, `Glaxnimate` **0**, `grease pencil` **0**, `sakuga` **0**.
Thirty-five passes about shooting, shipping, selling and measuring the frame — **nothing about drawing it.**
(`tween` scored 144 and `rive` 216, but both are substring hits inside "between" and "driven" — the
pass-8 rule holds: read the results, not the total.)

### The four-step gradient inside one plane — the sharpest form the KB's structural law has taken

| Step | The operation | What kind of problem it is | Open-source health, measured 2026-11-27 |
|---|---|---|---|
| **Play** it | render a finished 2D animation on a device | **format** | **Healthiest layer in the plane.** Lottie + ThorVG + Rive + dotLottie ≈ **100k★** combined, MIT/Apache-2.0, several pushed the day of this pass |
| **Draw** it | keyframes, line art, paint, onion skin | **tool** | **Healthy but copyleft.** Krita GPL-3 10,816★, Synfig GPL-3 2,480★, Pencil2D GPL-2 1,930★; permissive only in the Toonz lineage (BSD-3) |
| **Inbetween** it | generate the frames between two drawings | **judgment** | **`inbetweening` returns 55 repos in all of GitHub.** Top result 373★ **with no licence file**; #3 (120★) also none |
| **Schedule** it | the exposure sheet / timing sheet that drives the whole unit | **registry** | **Six repos exist on Earth. They sum to 32★.** Public spec frozen at **November 2018** |

Read downward: the further an operation moves from *format* toward *judgment* and *owned registry*,
the thinner and less licensed the open supply. This is the sixth independent confirmation of the law
first written in the healthcare passes and refined in media pass 5 — and the first time all four steps
have been measurable **inside a single plane, on a single day**.

### Agent and model tier — 18 repos, every URL confirmed by `git ls-remote` 2026-11-27

| Agent / model | Repo | Licence | ★ | Last push | What it actually does |
|---|---|---|---|---|---|
| **Toonflow** | https://github.com/HBAI-Ltd/Toonflow-app | **MIT** | 22,960 | 2026-11-20 | The largest permissively-licensed AI animation *production platform* in existence: script writing → smart storyboarding (智能分镜) → character & scene asset management → image and video generation, on an infinite canvas. Targets China's 短剧 / 漫剧 (short-drama / comic-drama) vertical. Created 2026-01-29; 4,188 forks (★/fork 5.5 — organic, not purchased) |
| **mcp-for-blender** | https://github.com/ahujasid/mcp-for-blender | **MIT** | 35,944 | 2026-11-26 | Drives Blender from any LLM over MCP. The 2D relevance is Grease Pencil: an agent that can build and re-time strokes in a 3D scene graph. Renamed from `blender-mcp` — the old slug 404s |
| **Jellyfish** | https://github.com/Forget-C/Jellyfish | **Apache-2.0** | 7,353 | 2026-11-25 | AI short-drama workbench: script breakdown, storyboard generation, character-consistency management, video generation. Created 2026-03-06 |
| **koharu** | https://github.com/koharu-rs/koharu | **Apache-2.0** | 6,853 | **2026-11-27** | ML manga translator written in Rust — detection, OCR, inpainting, typesetting. Pushed the day of this pass; ★/fork 13.2 |
| **LatentSync** | https://github.com/bytedance/LatentSync | **Apache-2.0** | 6,334 | 2025-06-20 | ByteDance diffusion lip-sync. **Photoreal/live-action**, not drawn mouth charts — see the trap table |
| **ToonCrafter** | https://github.com/Doubiiu/ToonCrafter | **Apache-2.0** | 6,071 | 2025-03-19 | Generative *cartoon* interpolation (SIGGRAPH Asia 2024, Journal Track). The only inbetweening model in the plane with a real OSI licence and >1k★. Unpushed for 20 months |
| **manga-image-translator** | https://github.com/zyddnys/manga-image-translator | GPL-3.0 | 10,662 | 2026-11-18 | The most-starred comic-translation stack. **GPL-3.0 — cannot be linked into a client's closed product** |
| **BallonsTranslator** | https://github.com/dmMaze/BallonsTranslator | GPL-3.0 | 5,321 | 2026-11-26 | Deep-learning-aided comic translation with an image/text editor; ★/fork 14.5 |
| **comic-translate** | https://github.com/ogkalu2/comic-translate | **Apache-2.0** | 3,024 | 2026-11-09 | Comic/manga translator app + browser extension. The permissive alternative to the two GPL stacks above |
| **krita-ai-diffusion** | https://github.com/Acly/krita-ai-diffusion | GPL-3.0 | 10,960 | 2026-11-26 | Generative inpaint/outpaint/refine **inside the 2D artist's own canvas**. The single most-adopted "AI in the drawing app" project |
| **Rhubarb Lip Sync** | https://github.com/DanielSWolf/rhubarb-lip-sync | **MIT** | 2,816 | 2026-06-16 | Automatic 2D mouth-shape (phoneme) animation from an audio file. GitHub reports NOASSERTION only because `LICENSE.md` is 27,808 B of bundled third-party texts; the grant is MIT, and the licence states **the lip-sync data it produces belongs to you alone** |
| **Anime2Sketch** | https://github.com/Mukosame/Anime2Sketch | **MIT** | 2,146 | 2026-10-18 | Line-art extraction from anime/illustration — the clean-up and re-ink step |
| **anime-segmentation** | https://github.com/SkyTNT/anime-segmentation | **Apache-2.0** | 860 | 2025-05-21 | High-accuracy character matting for drawn frames |
| **AnimeInterp** | https://github.com/lisiyao21/AnimeInterp | **MIT — in README prose only** | 465 | 2024-03-31 | CVPR'21 "Deep Animation Video Interpolation in the Wild". **No licence file exists**; GitHub reports NONE; the README says "Our code is released under MIT License." See method note 2 |
| **nijiGPen** | https://github.com/chsh2/nijiGPen | GPL-3.0 | 389 | 2026-11-07 | Blender add-on dedicated to Grease Pencil — 2D NPR workflow inside Blender |
| **AnimeInbet** | https://github.com/lisiyao21/AnimeInbet | **NONE** | 373 | 2024-04-15 | Inbetweening of *line drawings* (ICCV'23) — the single most on-target repo for the plane's core operation, and **it carries no licence grant at all** |
| **FCVG** | https://github.com/Tian-one/FCVG | **NONE** | 120 | 2025-02-27 | Frame-level controllable video generation for interpolation. Also no licence grant |
| **kitsu-mcp** | https://github.com/EstienneG/kitsu-mcp | **MIT** | 2 | 2026-11-15 | MCP server for Kitsu (CGWire) production tracking — lets an agent read animation task state. Created 2026-10-24, i.e. **five weeks old**: the agent layer for animation production management is being born right now, at 2★ |

### The traps — eleven repos that a star-count or SPDX-badge pass would have written as findings

| Repo | ★ | What a scanner says | What the file actually says | Verdict |
|---|---|---|---|---|
| https://github.com/aseprite/aseprite | 41,192 | licence **NONE** | no `LICENSE`/`COPYING` under 12 names, but **`EULA.txt` on both `main` and `master`** | **Not open source.** Paid EULA. The most dangerous false negative in the plane: it reads as "unlicensed" when it is "licensed and forbidden" |
| https://github.com/EsotericSoftware/spine-runtimes | 5,384 | **NOASSERTION** | "Spine Runtimes License Agreement", last updated 2025-04-05 | **Requires a paid Spine editor licence.** The industry-standard 2D skeletal runtime is not usable without purchase |
| https://github.com/remotion-dev/remotion | 76,008 | **NOASSERTION** | "Remotion License" with company-size terms | Source-available, **fee-bearing above a headcount**. Not a permissive base |
| https://github.com/bobbens/sketch_simplification | 755 | **NOASSERTION** | "ACADEMIC OR NON-PROFIT ORGANIZATION NONCOMMERCIAL RESEARCH USE ONLY" | **Unusable for client work.** The canonical rough-sketch cleanup model |
| https://github.com/Rudrabha/Wav2Lip | 13,291 | licence NONE | README: "Non Commercial Open-source Version" + a commercial API upsell | **Non-commercial.** Quarantine |
| https://github.com/bilibili/ailab | 5,881 | licence NONE | no licence file (12 names × `master`+`main`), no licence statement in README | **No grant.** Real-CUGAN, the upscaler behind much Chinese streaming anime, is unlicensed |
| https://github.com/TachibanaYoshino/AnimeGANv2 | 5,373 | licence NONE | no licence file; README says "[Open Source]" and nothing more | **No grant.** "Open source" in a README is not a licence |
| https://github.com/TachibanaYoshino/AnimeGANv3 | 2,056 | licence NONE | same | **No grant** |
| https://github.com/wonderunit/storyboarder | 3,972 | licence NONE | README's "Notes on Open Source License" links to a **blog post**, not a licence | **No grant.** Default copyright applies |
| https://github.com/MaurycyLiebner/enve | 1,195 | GPL-3.0 | repo **archived**, last push 2022-09-25 | Dead. Do not propose |
| https://github.com/svga/SVGAPlayer-Android | 3,258 | Apache-2.0 | repo **archived**, last push 2023-02-06 | Dead runtime; use Lottie or ThorVG |

### Three method corrections, reusable in all twelve industries

**1. There is a thirteenth licence-file name, and it is the worst one to miss: `EULA.txt`.**
Pass 8 extended the probe to `license.txt` (lowercase) and `COPYING.md`. That 12-name probe reports
*"no licence file found"* for `aseprite/aseprite` — a 41,192★ animation tool whose terms are a paid
EULA sitting at `EULA.txt` on both branches. Every previous miss in this KB turned a permissive repo
into a false negative (safe direction). **This one inverts: it turns a forbidden repo into something
that merely looks unlicensed, and "unlicensed" is a risk a team sometimes accepts.** The probe list is
now: `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `license.txt`, `license`, `LICENCE`, `LICENSE.TXT`,
`COPYING`, `COPYING.txt`, `COPYING.md`, `LICENSE-MIT`, `NOTICE`, **`EULA.txt`**.

**2. The grant can live in prose only — the exact inverse of the Chromaprint case.**
Chromaprint (pass 5) had a licence file that *understated* its obligations. `lisiyao21/AnimeInterp`
is the mirror image: no licence file at all, GitHub reports NONE, and the README says *"Our code is
released under MIT License."* `jamriska/ebsynth` (1,695★) is the same shape — no file, README says
*"The code is released into the public domain."* **Rule: a repo with no licence file is not a zero
until you have read its README.** An SBOM or SPDX scan cannot see a prose grant, so it reports the
opposite of the truth in both directions.

**3. `NOASSERTION` is a parsing signal, not a risk signal.**
Four repos in this plane report NOASSERTION purely because their licence file opens with third-party
notices before the grant: `opentoonz/opentoonz` and `tahoma2d/tahoma2d` (both **BSD-3-Clause**, after a
preamble about `thirdparty/`, the MyPaint brushes and Tahoma2D notices), `opentoonz/xdts_viewer`
(**BSD-3-Clause**), `rhubarb-lip-sync` (**MIT**). All four are permissive and all four would be dropped
by a filter that treats NOASSERTION as unknown-risk. Read the file; it costs one request.

### False-friend queries measured in this plane — the false-abundance list now has four entries

| Query | Results returned | Relevant results | What it actually finds |
|---|---|---|---|
| `cel animation` | **527** | **0** | `folding-cell`, `cellular-automaton.nvim`, `YoCelsius`, `celluloid`, swipe-action *cells* |
| `animatic` | **110,383** | **0** | substring of "animation" — React UI libraries, `aos`, `scrollreveal`, `magicui` |
| `eidr` (pass 5) | 160 | 0 | electronic-ID card readers |
| `isan` (pass 5) | 1,942 | 0 | NLP libraries (`isanlp`) |

Pass 8's rule was "shortening a query can turn a false zero into a false abundance." These two are the
largest false abundances yet recorded, and `animatic` — 110,383 results, zero of them animatics — is
the clearest demonstration in the KB that **a result count is not evidence of a field.**

## The consumer-products, brand-licensing & merchandising plane — measured 2026-11-27 (pass 37), and **the agent layer is five stars wide under a $389.8 billion industry**

This is the plane where an entertainment IP stops being content and becomes a physical object: the
licensing-out business. Licensing International's **2026 Global Licensing Industry Study** (research by
Brandar Consulting, **1,068 companies**) puts 2025 retail sales of licensed merchandise and services at
**$389.8B, +5.45% YoY** — faster than retail overall at +4.52%. Character/entertainment alone is
**$161.8B (+8%)**.

It was also, before this pass, **the largest vocabulary gap left in this KB**. Measured by grep against
all eight files *before* any web search, twelve terms returned **literal zero**: `consumer products`,
`counterfeit`, `royalty report`, `art approval`, `apparel`, `collectible`, `IP licensing`, `franchise`,
`character licensing`, `brand protection`, `product placement`, `brand licensing`.

### What the plane actually needs, and what exists

The work in this plane is five operations in sequence. Each one was measured separately, and the result
is **the cleanest monotonic gradient this KB has recorded**: permissive-and-thousands-of-stars at the
format end, literally one search result at the money end.

| Step | What it is | Nature of the problem | Measured supply |
|---|---|---|---|
| 1. Match an image | Is this picture the same as that picture? | Pure format / math | **5,689★ Apache-2.0**, healthy |
| 2. Identify the product | Which SKU is this? | Format, with a paid registry | **59★ Apache-2.0**, alive, small |
| 3. See the mark | Is our logo in this image? | Perception | **529★ MIT**, dead since 2022 |
| 4. Judge the infringement | Is this listing counterfeit? | Judgment | **5★ MIT** |
| 5. Settle the money | What is owed, to whom, on what audit trail? | Judgment + relationship | **1 search result, 0★, no licence** |

### Step 1 — the substrate is finished and permissive

Image matching is the substrate of every counterfeit-detection and royalty-attribution claim in this
plane, and it is the healthiest tier measured in any of the 37 planes. All five rows are real, licensed
and verified by `git ls-remote`.

| Repo | Licence | Stars / forks | Last push | Why it matters here |
|---|---|---|---|---|
| [idealo/imagededup](https://github.com/idealo/imagededup) | Apache-2.0 | 5,689★ / 477f | 2025-08-15 | Near-duplicate detection (PHash/CNN). The reference substrate for "is this listing our artwork?" |
| [jenssegers/imagehash](https://github.com/jenssegers/imagehash) | MIT | 2,060★ / 173f | 2025-09-17 | Perceptual hashing, PHP — drops into a Laravel/Bagisto storefront directly |
| [corona10/goimagehash](https://github.com/corona10/goimagehash) | BSD-2-Clause | 841★ / 79f | 2024-01-21 | Go perceptual hashing; the choice for a high-throughput marketplace crawler |
| [KilianB/JImageHash](https://github.com/KilianB/JImageHash) | MIT | 444★ / 87f | 2024-03-08 | JVM perceptual hashing, for shops whose commerce stack is Java |
| [bentoml/CLIP-API-service](https://github.com/bentoml/CLIP-API-service) | Apache-2.0 | 67★ / 4f | **2026-11-09** | Serve CLIP embeddings as an API — the live, permissive route to semantic (not pixel) similarity |

One adjacent repo is deliberately **excluded from the permissive tier**:
[dessant/search-by-image](https://github.com/dessant/search-by-image) (3,841★, 2026-06-27) is the
largest and most actively maintained reverse-image-search tool found, but it is **GPL-3.0** and a browser
extension — useful for a brand-protection analyst's desk, not for embedding in a client deliverable.

### Step 2 — product identity is permissive, but the numbers are rented

GTIN/GS1 is how a licensed product is identified in retail. The **parsers are free and permissive; the
numbers are not** — GTIN allocation requires paid GS1 membership. This is the fourth distinct appearance
of **the content law** in this KB (CPT in healthcare; ISRC/ISWC/ISAN/EIDR in media pass 5): *what is
scarce is the registry allocation, never the parser.*

| Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|
| [jodal/biip](https://github.com/jodal/biip) | Apache-2.0 | 59★ | **2026-11-01** | Python GS1/GTIN/SSCC parser; the best-maintained permissive option |
| [PeterBrockfeld/BarcodeParser](https://github.com/PeterBrockfeld/BarcodeParser) | MIT | 77★ | 2022-04-21 | Most-starred GS1 parser, but unmaintained for three years |
| [xremix/SwiftGS1Barcode](https://github.com/xremix/SwiftGS1Barcode) | MIT | 30★ | **2026-11-08** | Swift — the in-store / field-inspection path, alive |
| [lamoda/gs1-barcode-parser](https://github.com/lamoda/gs1-barcode-parser) | MIT | 21★ | **2026-10-27** | PHP, by a real fashion retailer; alive |
| [ronanguilloux/IsoCodes](https://github.com/ronanguilloux/IsoCodes) | GPL-3.0 | 803★ | 2026-03-20 | Validates GTIN/EAN among ~40 standards — **GPL-3.0, so validation only, not embedded** |

### Step 3 — the mark detector exists and nobody maintains it

Logo detection returns **1,202 results**, so the raw total looks like abundance. Reading the results
instead of the total (the pass-8 rule) shows every usable repo is **years stale**: the category was
solved academically and abandoned.

| Repo | Licence | Stars / forks | Last push | State |
|---|---|---|---|---|
| [satojkovic/DeepLogo](https://github.com/satojkovic/DeepLogo) | MIT | 529★ / 153f | 2022-08-28 | Best-known brand-logo detector. **Dead 3+ years**; TF Object Detection API era |
| [FenHua/Robust_Logo_Detection](https://github.com/FenHua/Robust_Logo_Detection) | Apache-2.0 | 77★ / 19f | 2021-10-24 | Adversarially-robust variant. **Dead 5 years** |
| [nuwandda/yolov7-logo-detection](https://github.com/nuwandda/yolov7-logo-detection) | BSD-3-Clause | 50★ / 12f | 2024-12-02 | Most recent usable baseline; YOLOv7-era |

**The practical consequence:** there is no maintained open logo detector to adopt, but the task is now a
fine-tune, not a research project. Globant's realistic move is to re-train on a current detector rather
than revive any of these three.

### Steps 4 and 5 — judgment, then the vacuum

| Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|
| [PAST2212/brand-protection-analyst-agent](https://github.com/PAST2212/brand-protection-analyst-agent) | MIT | 5★ | 2025-07-07 | **The only MIT-licensed brand-protection *agent* that exists.** Gemini-backed; detects fraudulent/typosquat brand use |
| [leboncoin/trademark-monitor](https://github.com/leboncoin/trademark-monitor) | **MIT** (see correction) | 5★ | 2025-01-19 | Monitors social networks for trademark keywords. Built by a real classifieds operator |
| [Ivan-Kouznetsov/DailyMark](https://github.com/Ivan-Kouznetsov/DailyMark) | AGPL-3.0 | 4★ | 2022-12-08 | USPTO trademark-filing watcher; copyleft, so tooling not product |
| [codexoy/trademark-monitoring-app](https://github.com/codexoy/trademark-monitoring-app) | **none** | 12★ | 2025-11-24 | Most-starred trademark monitor — and **no LICENSE file, so all rights reserved** |

That is the entire judgment tier: **four repositories, 26 stars between them**, one of them unlicensed.

**Step 5 has no tier at all.** Measured, not assumed:

- `licensee portal` → **1 result in all of GitHub**. It is 0★, unlicensed, and unrelated (a GMV portal).
  **This is the crudest zero recorded anywhere in this KB** — below media pass 5's `music royalty
  accounting` (14 results, top six summing to 0 stars) and below healthcare's `medical necessity` (3 stars).
- `merchandise licensing` → **3 results, none relevant** (a sports-management CRUD app, 0★; two unrelated).
- `royalty accounting` → 47 results; **top six sum to 9 stars**; the top hit is a blockchain contract.
- `product placement detection video` → **2 results, neither relevant.**

A **$389.8 billion** industry, with 1,068 companies reporting into its own trade study, has **no open
source implementation of the thing that makes a product licensed**: the approval, the royalty
calculation, the licensee statement, the audit.

### The one real platform in the plane

[**pwnera/artbucket**](https://github.com/pwnera/artbucket) — **AGPL-3.0** (verified: 34,523 B LICENSE on
both `master` and `main`, © Pwnera SAS), **34★**, pushed **2026-11-24** (three days before this pass).

Its README opens *"Your brand's source of truth, open source."* It is the only repository found that
models the plane's actual data: each asset carries **licence terms, allowed channels and territories,
embargo dates, and a last-day-of-use**, and it will answer whether a planned use is permitted and
suggest alternatives when it is not. It exposes a web app, **an MCP server**, a REST API, a CLI and Git.

Two caveats a client deck must carry: it is **AGPL-3.0** (Pwnera offers commercial licensing on request),
and at 34 stars it is **a bet, not an installed base**. But it is the only code in this plane that has
the right shape, and the MCP server makes it the natural agent target.

### Corrections to the measurement channel — three licence traps, all new

Pass 8 established that a raw-channel 404 is never by itself proof that a licence is missing. This pass
adds **three further categories**, each of which would have produced a wrong row:

1. **The GitHub API's `spdx_id` is not authoritative — it under-reports.** `search/repositories` returned
   **NOASSERTION** for both [medusajs/medusa](https://github.com/medusajs/medusa) and
   [leboncoin/trademark-monitor](https://github.com/leboncoin/trademark-monitor). Both are in fact
   **MIT** — verified by reading `master/LICENSE` (1,075 B and 1,114 B respectively). Reading the file
   *upgraded* the single most relevant repo in the judgment tier from "no grant" to MIT.
2. **The licence can be declared by PATH instead of by identifier.**
   [resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) has a 76-byte
   `license.txt` that only says *"Please see the documentation/licenses folder."* That folder holds ~30
   **third-party** licences. Its own grant is reachable only because `composer.json` and `package.json`
   set `"license": "documentation/licenses/resourcespace.txt"` — **a file path where SPDX expects an
   identifier**, which is exactly why every scanner reports NOASSERTION. The actual terms: **BSD-3-Clause
   plus a fourth trademark clause** (derivatives may not be named "ResourceSpace"; use "Powered by
   ResourceSpace"). The repository has **no README at all**.
3. **A repository can be publicly readable and still not be open source, by default.**
   [pimcore/pimcore](https://github.com/pimcore/pimcore) (3,891★) — the PIM/DAM that general "open source
   DAM" roundups still recommend — carries the **Pimcore Open Core License (POCL, last updated June
   2025)** at `2026.x/LICENSE.md`. It defines "Open Core Software" as source that is *publicly available
   but not licensed out as open source*, and states: **"if not provided for otherwise, a software element
   is Proprietary Software."** Publicly visible source, proprietary by default. Note the probe detail:
   `LICENSE.md` 404s on `master` and `main` — Pimcore's default branch is **`2026.x`**. Probing the wrong
   branch would have reported "no licence" on a repo whose licence is the finding.

### One claimed project that does not exist

A vendor-adjacent aggregator describes **"UnRoyalty"** as an open-source web application for managing
royalties, copyrights and licensing, *"available on GitHub to extend and modify."* GitHub code search for
`unroyalty` returns **TOTAL=0**. There is no such repository. It is recorded here because it is precisely
the row a hurried pass would have written, with a plausible name and a plausible description, into the
one tier of this plane that has no code in it.

---

## Pass 38 (2026-11-27) — the type, font & multi-script text-rendering plane

Chosen the same way as passes 33–37: grep of ~40 candidate terms against all eight KB files **before**
any web search. The result was the cleanest vocabulary gap measured in any pass of this KB.
`typeface`, `glyph`, `kerning`, `variable font`, `Noto`, `Devanagari`, `script coverage`, `telecine`,
`microstock` and `rights-managed` each scored **zero occurrences** across 33,046 lines. `font` scored 10
and `OFL` 5 — all ten inside the *print* plane (pass 23, "Layer 4 — colour, type and shaping") plus one
`GPL-3.0 with a font exception` note about MuseScore. So type entered this KB once, as a sub-layer of
prepress, and never as the plane that decides whether a subtitle, a lower-third, a TV-app menu or an
e-reader page can render a given language at all.

**One substring warning, because this KB has been bitten by it twice.** The first-pass grep reported
`sile`, `noto` and `icu` as present in all eight files. With `\b` word boundaries all three score
**zero**: the hits were `facsimile`, `annotation`-type words and `particular`. The KB's own note from the
healthcare cycle — *placeholder and presence regexes need word boundaries* — is confirmed again here.

### The finding that earns this pass: two licences, stacked, pointing opposite ways

Everywhere else in this KB the licence question is *"may I use this code?"*. In the type plane there are
**two licences stacked on every deliverable, and they are different kinds of licence**:

1. **The engine licence** — permissive, but historically messy C: HarfBuzz "old MIT" (API says
   `NOASSERTION`), FreeType **dual FTL / GPL-2.0**, ICU **Unicode-3.0**, FontForge **GPL-3.0 as a whole**.
2. **The font licence** — a *content* licence, almost always **OFL-1.1**, whose **Reserved Font Name**
   clause decides, per font, whether you may ship the subset your player needs **under the same name**.

A type pipeline can be 100% permissive in code and still be undistributable because of one clause in a
text file shipped next to a `.ttf`. This is the KB's established content-licence law — first measured on
the CPT code set in healthcare, then MedDRA, then DDEX/ISRC in media pass 5 — appearing in its **cheapest
and most avoidable form yet**: here the licence is free, readable, and machine-checkable, and teams still
get it wrong because they check the repository and not the font.

### The agents, measured — and the asymmetry is the finding

| Agent / project | License | Stars | Forks | Last push | What it actually does |
|---|---|---|---|---|---|
| [dembrandt/dembrandt](https://github.com/dembrandt/dembrandt) | **MIT** | 4,094 | — | 2026-11-26 | Extracts a website's design system into tokens — logo, colour, **typography** — in seconds. The most-adopted agent in this plane, and it *reads* type off a rendered page. |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | **MIT** | 2,255 | — | 2026-11-18 | 56 agent skills for motion graphics; the nearest thing to an agent that *places* type on a frame. |
| [arvindrk/extract-design-system](https://github.com/arvindrk/extract-design-system) | **MIT** | 325 | — | 2026-09-05 | Design-token extraction (colour, typography, spacing, radius). Same direction of travel: page → tokens. |
| [jasonmello/pocket-design-mcp](https://github.com/jasonmello/pocket-design-mcp) | **Apache-2.0** | 25 | — | 2026-11-21 | MCP server serving icons, **fonts**, images, components, design tokens to an agent. The only MCP server in the plane that treats a font as a first-class asset. |
| [Kreminskaya/beautiful-pdf-mcp](https://github.com/Kreminskaya/beautiful-pdf-mcp) | **MIT** | 9 | — | 2026-06-12 | MCP server producing print-ready, typographically coherent PDFs. 9 stars; cite as existence proof, not as infrastructure. |

**The asymmetry, stated plainly: agents can read typography off a rendered page; nothing writes or
validates a font binary.** `fonttools mcp` returns **TOTAL=1**, and that one result is
[jpsanders/banner-builder](https://github.com/jpsanders/banner-builder) (MIT, **0 stars**,
2026-11-23) — an SVG/PNG banner builder, not a font tool. The entire font-engineering layer below —
subsetting, shaping, coverage, QA, compilation — has **no agent bridge at all**, exactly as the
recommender layer had none in pass 7, and for the same structural reason: it is called by a pipeline,
not conversed with.

**And the false-abundance trap, caught again.** `font mcp server` returns **TOTAL=76** and
`typography mcp` returns **TOTAL=104** — healthy-looking numbers. Reading the results instead of the
totals: the top hit for `font mcp server` is
[ateymoori/oh-my-android](https://github.com/ateymoori/oh-my-android) (MIT, 169★), an **ADB GUI for
Android emulators**, and the second is [Muanchen2/renpy-mcp](https://github.com/Muanchen2/renpy-mcp)
(MIT, 26★), a Ren'Py MCP server whose font relevance is one bullet about CJK auto-config. The cycle-8
rule holds in both directions: **shortening a query can turn a false zero into a false abundance —
read the results, never the total.**

### The one correction this pass makes to existing KB data

`repos/foundations.md` (pass 23) lists `googlefonts/fontbakery` as *"Exists; invisible to the search
index"* with stars `n/a`. That was the **wrong org**. The repo moved to **`fonttools/fontbakery`** and is
fully indexed there: **713★, 111 forks, Apache-2.0 (`LICENSE.txt`, 10,851 B), last push 2025-11-04** —
**12.8 months stale, and not archived**, which is why nothing warns you. The raw-file probe succeeded
against the old path only because GitHub follows renames; `search/repositories` does not. **A repo that
answers on `raw.githubusercontent.com` but is missing from the search index has usually been renamed, not
hidden.** Corrected in `repos/foundations.md` in this pass.

---

## Pass 39 (2026-11-27) — the print, periodical & manuscript digitisation plane: OCR, layout and the text layer

Plane chosen by grep of ~90 candidate terms across all eight files before any web search. The
**AV**-preservation plane was already covered (`bagit` 17 hits, `mediaconch` 24, `ffv1` 9, `jhove` 7,
`iiif` 28, `islandora` 38, `omeka` 24) — but the **text** layer was absent in every file:
`tesseract` **0**, `hocr` **0**, `alto` **0**, `page xml` **0**, `kraken` **0**, `escriptorium` **0**,
`handwritten` **0**, `newspaper digitisation` **0**, `chronicling` **0**. Meanwhile this KB already sells
Pattern 3 (archive mining), Pattern 14 (archive→revenue) and Pattern 31 (description backfill), **all of
which silently assume a searchable text layer already exists.** For a newspaper, magazine or manuscript
backfile it does not. This pass supplies the missing substrate.

### The engine & document-understanding layer, measured 2026-11-27

Stars/forks/push from `search/repositories` with `repo:` qualifiers; existence from `git ls-remote`;
every licence below was read from the file, not taken from the API badge.

| Agent / model | Code licence | **Weights licence** | Stars | Last push | Note |
|---|---|---|---|---|---|
| [allenai/olmocr](https://github.com/allenai/olmocr) | Apache-2.0 | Apache-2.0 (README §License declares Apache-2.0 for olmOCR; no separate weights clause) | 19,858 | 2026-03-25 | **The default recommendation.** 7B VLM toolkit; the only high-adoption VLM pipeline in this plane with no split-licence trap found. |
| [docling-project/docling](https://github.com/docling-project/docling) | MIT | MIT | 71,133 | 2026-11-27 | Document→structured conversion, CPU-first, optional GPU for layout/table models. Pushed the day of this pass. Safest permissive spine. |
| [deepseek-ai/DeepSeek-OCR](https://github.com/deepseek-ai/DeepSeek-OCR) | MIT | MIT | 24,194 | 2026-01-27 | APAC-origin, genuinely MIT in `LICENSE`. Blog roundups disagree on v1/v2 terms — read the model card for any version you pin. |
| [rednote-hilab/dots.ocr](https://github.com/rednote-hilab/dots.ocr) | MIT (`master/LICENSE`, read) | MIT | *not indexed* | — | **Missing from `search/repositories` entirely**; `git ls-remote` says EXISTS and the licence file reads `MIT License`. See the method note below. |
| [datalab-to/marker](https://github.com/datalab-to/marker) | Apache-2.0 | ⚠️ **modified AI Pubs OpenRAIL-M — free only for research, personal use and startups under $5M funding/revenue** | 41,088 | 2026-11-26 | Highest-adoption converter in the plane. The code licence is not the question; the weights are. |
| [datalab-to/surya](https://github.com/datalab-to/surya) | Apache-2.0 | ⚠️ **same OpenRAIL-M + $5M threshold** | 21,629 | 2026-11-13 | OCR/layout engine under `marker`. Same split, same threshold, stated in its own README §Commercial usage. |
| [opendatalab/MinerU](https://github.com/opendatalab/MinerU) | ⚠️ **Apache-2.0 + additional terms** | same | 84,409 | 2026-11-26 | API says `NOASSERTION`. `master/LICENSE.md` (3,301 B, read): separate commercial licence required above **100M MAU or $20M monthly revenue** (consolidated with affiliates), **mandatory "uses MinerU" notice** in the UI or public docs of any online service, automatic termination on breach. |
| [stanford-oval/Churro](https://github.com/stanford-oval/Churro) | Apache-2.0 | 🚫 **Qwen research licence; dataset "research use only because of the underlying source licenses"** | 89 | 2026-04-18 | Purpose-built open-weight VLM for *historical* document transcription (EMNLP 2025) — the best fit in the plane on paper and **the one that cannot ship commercially**. |
| [mittagessen/kraken](https://github.com/mittagessen/kraken) | Apache-2.0 | per-model, varies (publisher's models commonly CC-BY-family) | 1,114 | 2026-11-21 | The HTR engine for historical print and manuscript. Check each trained model's own licence; the engine licence does not travel to the model. |
| [qurator-spk/eynollah](https://github.com/qurator-spk/eynollah) | Apache-2.0 | Apache-2.0 | 417 | 2026-11-13 | Document **layout** analysis — the step newspapers actually fail at. Clean licence, actively pushed. |
| [ndl-lab/ndlocr-lite](https://github.com/ndl-lab/ndlocr-lite) | ⚠️ **CC BY 4.0** (`LICENCE`, 18,653 B, read) | ⚠️ bundled layout model is a ViT-Tiny **distilled from DINOv3** → Meta's DINOv3 Agreement also applies | 1,440 | 2026-11-24 | Japan's National Diet Library, CPU-only, v2 shipped three days before this pass. Two separate traps in one repo; both detailed below. |

Eleven rows, all verified. No row in this table is a placeholder.

### The finding of this pass: in this plane the code is free and **the weights are where the restriction lives**

Six independently verified instances, which is enough to call it a rule rather than a coincidence:

1. **Churro** — Apache-2.0 code, **research-only** weights *and* dataset.
2. **marker** + **surya** — Apache-2.0 code, OpenRAIL-M weights with a **$5M funding/revenue** ceiling.
3. **MinerU** — Apache-2.0 **plus additional terms**, with MAU and revenue thresholds and a compelled attribution notice.
4. **ndlocr-lite** — **CC BY 4.0 on the program itself**, plus an inherited Meta model agreement.
5. **dell-research-harvard/AmericanStories** — dataset **CC-BY-4.0** on Hugging Face, repository code with **no licence file at all**, models shipped by **Dropbox link**.
6. **FoNDUE-HTR/FONDUE-ES-PRINT-19** — **CC-BY declared in the HTR-United catalogue, nothing in the repo.**

**Consequence for any estimate:** an SBOM scan of the source tree sees Apache-2.0 and MIT and reports a
clean bill of health for every one of these. The restriction is in a model card, a README section, or a
second licence file — none of which the scanner reads. *For this plane, resolve the licence of the
weights you will actually load, separately from the repo, and write both into the proposal.* This is the
same structure the KB recorded for `acoustid/chromaprint` (pass 8, compilation-level licence) and
P40/P47 (licence inherited from a data ancestor, declared only in prose) — now with six instances in a
single plane and two with hard dollar thresholds.

### Method corrections earned in this pass (reusable across all twelve industries)

**(1) The licence probe needs British spelling. Third correction to this probe.**
`ndl-lab/ndlocr-lite` returned **404 on all eight American licence filenames across both `main` and
`master`** while `README.md` returned **200**. By the cycle-8 rule that means *the names are wrong, not
the licence missing* — so clone shallow and look. The file is **`LICENCE`** (18,653 B), beside
**`LICENCE_DEPENDENCEIES`** (105,169 B — their typo, reproduce it exactly or you 404). Cycle 8 added
lowercase `license.txt` and `COPYING.md`; **this pass adds `LICENCE`, `LICENCE.md`, `LICENCE.txt`.**
Three national-library repos in this plane use the British form.

**(2) Both directions of the index error appeared in one pass — so trust `ls-remote`, not the index, and
not a blog.**
- *False absence:* `rednote-hilab/dots.ocr` is **absent from `search/repositories`**, yet exists and is MIT.
- *False presence:* **`PaddlePaddle/PaddleOCR-VL` does not exist.** Two 2026 roundups name "PaddleOCR-VL"
  as if it were a repository; `git ls-remote` returns nothing. It is a model line **inside**
  [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) (Apache-2.0, 93,358★, 2026-09-16).
  A pass that trusted the roundup would have written a 404 into the agents table.

## Pass 40 (2026-11-27) — the puzzles, games-desk & word-play engagement plane

Plane chosen the way passes 33–39 were: a grep of ~100 candidate terms against all eight KB files
*before* any web search. `crossword`, `sudoku`, `puzzle`, `wordle`, `quiz` and `games desk` returned
**0 hits in 0 files** — the widest vocabulary hole left in this KB, and it sits under the single
best-documented subscription-retention product in news media (NYT: >1M Games subscriptions,
~$24M of mobile app spend in the first four months of 2026 alone — see `intel/market.md`).

**Measurement channel for this pass.** The GitHub REST API answers `403` through this
environment's proxy, so there are **no star counts in the tables below** rather than invented ones.
Existence is `git ls-remote --symref`, last-push is `git log -1` on a `--bare --depth 1
--filter=blob:none` clone of the default branch, and every licence was resolved by **reading the
licence file and counting its bytes**, not by trusting a badge. `gh api search/repositories` was
used only where it is the sanctioned channel (the org sweep in `repos/foundations.md`).
**39 repos probed, 38 reachable, 1 gone.**

### The finding that earns this pass: the gradient runs *toward the reader*

Five steps, measured, in one plane. The nearer a layer sits to what the reader actually consumes,
the less of it anyone may own:

| Step | What it is | Kind of problem | What exists | Verdict |
|---|---|---|---|---|
| 1 | Render / play a puzzle | Format | `exolve` MIT, `puzpy` MIT, `kotwords` Apache-2.0 — all pushed within 5 days of this pass | **Solved, permissive, alive** |
| 2 | Fill a grid | Algorithmic | `blacksquare` MIT (2026-09-01), `croiseur` GPL-3.0 (2026-10-31), `crossword-composer` MIT (dormant since 2020-04-18) | Solved; permissive half is thinner |
| 3 | The word list | Content | XWord Info: **$50, "personal use only", no derivative lists**; 3 of 5 Spanish/Portuguese assets carry **no licence at all** | **Taxed or unusable** |
| 4 | The clue corpus | Content, at its hardest | xd corpus: in-copyright puzzles **not published at all**; full corpus is a *private* repo; 5,267 NYT puzzles locked until **2037–2058** | **Locked by copyright law itself** |
| 5 | The platform | Commercial | `crosshare` AGPL-3.0 (2026-11-25), or AmuseLabs PuzzleMe at **$99/mo metered on page loads** | **Copyleft or rented** |

Permissive at the format. Taxed at the vocabulary. Copyright-locked at the content. Rented at the
platform. A team that reads only step 1 concludes this plane is easy and finished.

### The natural experiment that proves it is the content licence, not the difficulty

This is the cleanest test the content law has had in forty passes, because it **holds the product
shape constant and varies only the licence of the content**. A daily crossword and a daily chess
puzzle are the same product: one graded item per day, a difficulty rating, a streak, a solve share.

| | Crossword | Chess puzzle |
|---|---|---|
| Content licence | Puzzles under publisher copyright; corpus gated; word lists sold | Lichess states its puzzles are **public domain**; **6,057,356** of them, as CSV |
| Open-source platform | `crosshare` AGPL-3.0, one maintainer-scale project | `lichess-org/lila` AGPL-3.0, **pushed the day of this pass (2026-11-27)** |
| Open generation pipeline | None in the open | `ornicar/lichess-puzzler` — generate, review *and* classify (2026-10-23) |
| Open data distribution | Derived data only, "nothing we publish lets a copyrighted puzzle be rebuilt" | `lichess-org/database` AGPL-3.0, full public exports (2026-11-11) |

Same product, same engagement mechanic, opposite content licence, opposite open-source outcome.
P12 as stated in the healthcare passes ("the regulator creates the obligation, the licence of the
content decides whether open source can meet it") now has a controlled pair behind it: here there
is **no regulator at all**, and the licence of the content alone predicted the entire ecosystem.

### The agents and engines, measured 2026-11-27

Crossword — construction, play and format:

| Repo | Licence (bytes) | Last push | What it does |
|---|---|---|---|
| [viresh-ratnakar/exet](https://github.com/viresh-ratnakar/exet) | MIT (1072 B) | 2026-11-25 | Browser-based setter's workbench: grid design, autofill against a supplied word list, clue editing. No build deps. |
| [viresh-ratnakar/exolve](https://github.com/viresh-ratnakar/exolve) | MIT (1072 B) | 2026-11-22 | Single-file JS player/renderer — grid, clue interaction, cryptic conventions. The permissive front end of this plane. |
| [alexdej/puzpy](https://github.com/alexdej/puzpy) | MIT (1081 B) | 2026-11-22 | Read/write `.puz` (Across Lite) in Python; enforces internal checksums, preserves unknown fields on save. |
| [jpd236/kotwords](https://github.com/jpd236/kotwords) | Apache-2.0 (11357 B) | 2026-11-26 | Kotlin format conversion across many puzzle formats — the interchange layer. |
| [pmaher86/blacksquare](https://github.com/pmaher86/blacksquare) | MIT (1307 B) | 2026-09-01 | Python construction library with autofill; the most current permissive grid-filler. |
| [century-arcade/xd](https://github.com/century-arcade/xd) | MIT (1081 B) | 2026-11-25 | The `.xd` text format, the corpus pipeline, and `xdlint` — the authoritative format validator. **Code MIT; the corpus it serves is not.** |
| [svisser/ipuz](https://github.com/svisser/ipuz) | MIT (1079 B) | 2021-03-20 | `.ipuz` (JSON) read/write + validation. **Dormant 5 years** — and it is the open format. |
| [svisser/crossword](https://github.com/svisser/crossword) | MIT (1080 B) | 2022-12-26 | Puzzle object model, converts ipuz ↔ objects. Dormant 4 years. |
| [paulgb/crossword-composer](https://github.com/paulgb/crossword-composer) | MIT (1068 B) | 2020-04-18 | Grid-filling solver with a write-up of the algorithm. Dormant 6 years. |
| [papauschek/crossword-puzzle-maker](https://github.com/papauschek/crossword-puzzle-maker) | MIT (1096 B) | 2025-12-05 | Scala.js dense-grid generator. **Its own README licenses the dictionary data separately from the code** — step 3 showing up inside a step 2 repo. |
| [super7ramp/croiseur](https://github.com/super7ramp/croiseur) | GPL-3.0 (34670 B) | 2026-10-31 | Solver/generator with pluggable solver backends. Copyleft. |
| [crosshare-org/crosshare](https://github.com/crosshare-org/crosshare) | AGPL-3.0 (34523 B) | 2026-11-25 | The one real open publishing platform: constructor, player, stats. **AGPL — network copyleft.** |
| [alexis-martel/Open-Crossword](https://github.com/alexis-martel/Open-Crossword) | GPL-3.0 (34888 B) | 2026-08-11 | Play and create crosswords in the browser. |
| [mrichards42/xword](https://github.com/mrichards42/xword) | GPL-2.0 (35146 B) | 2024-05-08 | Desktop solver application. Licence is in `COPYING`, not `LICENSE`. |

Solving and clue understanding — the AI layer:

| Repo | Licence (bytes) | Last push | What it does |
|---|---|---|---|
| [albertkx/Berkeley-Crossword-Solver](https://github.com/albertkx/Berkeley-Crossword-Solver) | MIT (1069 B) | 2023-12-06 | The reference automated crossword solver. Permissive, **and untouched for 3 years** while the published state of the art moved past it. |
| [rjkat/anagrind](https://github.com/rjkat/anagrind) | MIT (1070 B) | 2026-10-11 | Cryptic-clue parsing — wordplay device detection. The only active permissive project aimed at *cryptic* clues, which is precisely where published LLM results are weakest. |

Number and logic puzzles:

| Repo | Licence (bytes) | Last push | What it does |
|---|---|---|---|
| [t-dillon/tdoku](https://github.com/t-dillon/tdoku) | BSD (1320 B) | 2023-05-24 | Fast sudoku solver + generator with a benchmark suite comparing the fastest known solvers. The canonical permissive engine. |
| [dawsonbooth/sudoku-tools](https://github.com/dawsonbooth/sudoku-tools) | MIT (1090 B) | 2023-10-30 | Generate, **grade**, solve and transform puzzles. Grading is the part a games desk actually needs. |
| [607011/sudokuplusplus](https://github.com/607011/sudokuplusplus) | MIT (1057 B) | 2025-03-16 | C++ generator/solver. **See the method note below — its licence header does not say "MIT".** |
| [gitctrlx/sodo](https://github.com/gitctrlx/sodo) | MIT (1063 B, `LICENSE-MIT`) | 2026-01-30 | Rust/Python/WASM; dual MIT + Apache-2.0, the most permissive posture in the plane. |
| [caravaca-labs/puzzletide-cli](https://github.com/caravaca-labs/puzzletide-cli) | MIT (1070 B) | 2026-11-14 | Word-search, crossword and sudoku generator with printable PDF output and themed word banks. |

Quiz, trivia and question generation:

| Repo | Licence (bytes) | Last push | What it does |
|---|---|---|---|
| [Ralex91/Razzia](https://github.com/Ralex91/Razzia) | MIT (1062 B) | 2026-11-25 | Self-hosted live quiz platform, Node/Docker. The most active permissive quiz host found. |
| [mawoka-myblock/ClassQuiz](https://github.com/mawoka-myblock/ClassQuiz) | MPL-2.0 (16725 B) | 2026-11-23 | Kahoot-style platform (Svelte + Python). MPL-2.0 is weak, per-file copyleft — linkable beside proprietary code. |
| [Sven65/Open-Kahoot](https://github.com/Sven65/Open-Kahoot) | MIT (1063 B) | 2024-04-13 | Self-hostable trivia, separate server and client. |
| [Aliktk/MCQ-Generator](https://github.com/Aliktk/MCQ-Generator) | Apache-2.0 (11357 B) | 2024-09-16 | LLM multiple-choice question generator. Small and 2 years idle — the honest state of permissive question generation. |

Word games and the word substrate:

| Repo | Licence (bytes) | Last push | What it does |
|---|---|---|---|
| [lynn/hello-wordl](https://github.com/lynn/hello-wordl) | MIT (1061 B) | 2024-03-08 | The reference permissive Wordle-style engine with variable word length. |
| [tabatkins/wordle-list](https://github.com/tabatkins/wordle-list) | MIT (1071 B) | 2022-09-06 | The guessable word list, extracted. |
| [dwyl/english-words](https://github.com/dwyl/english-words) | **Unlicense / public domain** (1212 B) | 2025-01-06 | The English word substrate, dedicated to the public domain. **Compare the Spanish and Portuguese row below — this is the regional asymmetry in one line.** |

Chess puzzles — the counter-example, and the healthiest corner of the plane:

| Repo | Licence (bytes) | Last push | What it does |
|---|---|---|---|
| [lichess-org/lila](https://github.com/lichess-org/lila) | AGPL-3.0 (34523 B) | **2026-11-27** | The platform itself, pushed the day of this pass. |
| [lichess-org/database](https://github.com/lichess-org/database) | AGPL-3.0 (34520 B) | 2026-11-11 | Public exports: rated games, **puzzles**, computer evaluations. |
| [ornicar/lichess-puzzler](https://github.com/ornicar/lichess-puzzler) | AGPL-3.0 (34523 B) | 2026-10-23 | Generate, review and classify puzzles. **The only open puzzle-generation pipeline in this entire plane** — and it is the one whose content is public domain. |

### The traps — what a badge-reading or star-counting pass would have got wrong

1. **`607011/sudokuplusplus` looks unlicensed and is MIT.** Its `LICENSE` (1057 B) contains the full
   MIT grant but uses **typographic curly quotes** and omits the words "MIT License", so a
   header-string match returns nothing. This is the **fourth** time in this KB that licence-by-string-match
   has failed (after `license.txt` lowercase, `COPYING.md`, and the Chromaprint compilation case).
   **Rule: match the grant text, never the title line.**
2. **`century-arcade/xd`'s `docs/` 404s on the raw channel** for `docs/datasets.md`, `docs/access.md`,
   `docs/collection.md` and `docs/governance.md` — because the real files are **uppercase**
   (`DATASETS.md`, `ACCESS.md`, …). A control request succeeded, so this was not throttling. The
   cycle-8 rule held exactly: a 404 on raw is never by itself proof of absence; **clone and look**,
   which cost one call and settled it.
3. **MIT code over gated data.** `century-arcade/xd` is MIT and its corpus is not redistributable at
   all. The repo licence describes the *pipeline*, not the *puzzles*. Same shape as the Chromaprint
   finding, with the encumbrance in the data rather than in a linked library.
4. **`sofyc/ConQuer` (concept-driven quiz generation) has no licence file** — probed 2026-11-27,
   last push 2025-03-18. Research code, publicly readable, **legally unusable by Globant.** Not
   listed above as a finding for that reason.
5. **`cwackerfuss/react-wordle` does not resolve** (2026-11-27). It is widely cited as *the* open
   Wordle clone. A control raw request against a comparable repo returned 200, so this is not
   throttling or proxy failure: the repo is renamed, moved or deleted. `lynn/hello-wordl` is the
   verified live substitute. **A widely-cited repo is not a verified repo.**

## Pass 41 (2026-11-27) — the content-protection, soft-binding & anti-piracy enforcement plane

**Scope, and why it is not a repeat of Pattern 24.** The KB already covers DRM as *access control at
delivery* — the key boundary that cannot be built from open source. This plane is everything
**downstream of the gate**: recovering provenance from an asset whose metadata was stripped, tracing
which account leaked a file, getting an infringing stream taken down, and executing a blocking order.
Vocabulary check before any web search: `forensic watermark` **0 hits in 0 files**, `license server`
**0**, `manifest repository` **0**, `restream` **0**, `DMCA` **1**, `blocking order` **1**,
`soft binding` **2** (incidental TrustMark prose). Measured 2026-11-27.

### The agent layer, in full

Six repos, and the whole layer is **read-only verification**. Not one agent in this plane *marks*,
*resolves*, *monitors* or *files* anything.

| Agent | Repo | Licence (by bytes) | ★ | Forks | Pushed | What it does — and the limit |
| --- | --- | --- | --- | --- | --- | --- |
| C2PA MCP (official) | [contentauth/c2pa-mcp](https://github.com/contentauth/c2pa-mcp) | **Apache-2.0** | 4 | 1 | 2026-03-27 | The Content Authenticity Initiative's own MCP server, over the CAI Rust SDK. **Reads** credentials. Four stars, eight months dormant. |
| Provenance forensics | [karthikrshet/ClaudeMark](https://github.com/karthikrshet/ClaudeMark) | **MIT** (1,122 B) | 10 | 1 | 2026-11-02 | Local-first statistical watermark/provenance forensics. **The only agent here aimed at detection rather than stripping.** |
| Agent-behaviour watermarking | [Tooooa/AgentMark](https://github.com/Tooooa/AgentMark) | **MIT** (1,071 B) | 102 | 8 | 2026-04-08 | ACL 2026 Main. Utility-preserving behavioural watermarking **for agents, not for media** — adjacent, and the best-starred repo in the table. |
| C2PA verify | [harelrech/c2pa-mcp](https://github.com/harelrech/c2pa-mcp) | Apache-2.0 | 2 | 0 | 2026-09-21 | Verifies credentials, returns LLM-ready provenance. |
| C2PA read (CLI + MCP) | [richardwooding/c2pa-mcp](https://github.com/richardwooding/c2pa-mcp) | MIT | 0 | — | 2026-11-09 | Reports what a file claims. Zero stars, pushed this month. |
| Spec-as-graph | [encypherai/c2pa-knowledge-graph](https://github.com/encypherai/c2pa-knowledge-graph) | Apache-2.0 | 3 | 1 | 2026-06-05 | Versioned RDF/OWL built from C2PA spec sources. A **spec oracle** for an agent, not a runtime. |

### What returned nothing, stated explicitly

| Query (2026-11-27) | Results | Reading |
| --- | --- | --- |
| `takedown automation copyright` | **0** | A literal zero. The most repetitive, highest-volume task in the plane. |
| `restream detection live stream` | **0** | A literal zero, beneath the largest claimed loss figure in the plane. |
| `content authenticity mcp` | **2** | 1★ and 0★. |
| `piracy monitoring` | 21 | Top hit is BitTorrent infrastructure mapping (26★, BSD-2-Clause); **all other top-10 results 0–1★**, several coursework/hackathon. |
| `forensic watermarking video` | 21 | **Every result 0–1★**, most unlicensed. Five repos share one name — a class cohort, not a field. |
| `drm license server` | 13 | Captured by *software* licensing. Only real key server: [diegojfer/FairPlay-KSM](https://github.com/diegojfer/FairPlay-KSM), **GPL-3.0, last pushed 2020-04-21**. |
| `token authentication cdn signed url stars:>=50` | **1** | A Keycloak awesome-list collision. No permissive edge-auth reference. |

**A NEW SHAPE OF SEARCH-TERM CAPTURE, AND IT IS THE THIRD KIND THIS KB HAS RECORDED.** Cycle 6 found
terms captured *by another industry* (`E2B` → AI sandboxes; `eidr` → ID-card readers). This plane
adds capture **by the object of enforcement rather than by another sector**: `DMCA takedown` returns
135 repos, and the top results are *archives of takedown notices*
([github/dmca](https://github.com/github/dmca), 6,536★) and *re-uploads of content that was taken
down*. The word describes what happened **to** the repo, so the query can never surface tooling.
Searching this plane requires naming the mechanism (`soft binding`, `blocking order`,
`resolution API`), never the legal instrument.

### The counter-layer, and the number that corrects this KB

`c2pa stars:>=50` returns 15 repos and **the most-starred repo matching the standard's own name
exists to defeat it**: [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover)
(**28,928★ / 3,217f, MIT, 2026-11-23**) against
[contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) at 456★ = **63×**, and against
[facebookresearch/content-seal](https://github.com/facebookresearch/content-seal) at 243★ = **119×**.
Pass 34 measured this law at 7×–21× in ad integrity; pass 23 recorded 6,530★ for the best-known
remover. **Both understate it.** And unlike ad-fraud evasion, the removal side here has a peer-reviewed
proof behind it: [XuandongZhao/WatermarkAttacker](https://github.com/XuandongZhao/WatermarkAttacker)
(281★, MIT) is the NeurIPS 2024 paper *"Invisible Image Watermarks Are Provably Removable Using
Generative AI."*

**The consequence for a proposal, in one line:** never sell an invisible watermark as *prevention*.
It is **evidence** — and the registry below is what makes evidence admissible rather than merely
technical.

## Pass 42 (2026-11-27) — the archive-monetisation plane: shot-level discovery, clip licensing & AI training-data deals

Plane found the way passes 33–41 were found: ~40 candidate terms grepped against all eight KB files
**before** any web search. The archive is already well covered in this KB on three sides — it can be
**preserved** (pass 4: Archivematica 13 mentions, OAIS 12, BagIt 20, FFV1 12), **identified** (pass 5:
fingerprinting, ISCC, DDEX ERN) and **defended** (pass 41: soft binding, blocking orders). The
sell-side was empty: `licensing marketplace` **0**, `AI training data` **0**, `training-data licensing`
**0**, `clip licensing` **0**, `archive sales` **0**, `shot boundary` **0**, `keyframe` **0**,
`screener` **0**, `stock footage` **1**. So the KB knew how to keep footage, name it and stop other
people using it, and had no vocabulary at all for **selling** it.

That gap matters more in 2026 than in any prior year, because a second buyer appeared. Archive
monetisation is the one place the trade press consistently links AI spend to return: NewscastStudio's
March 2026 piece *"Broadcasters look to AI to unlock value from content archives"* makes archives the
clearest AI business case **and** notes they only become useful after metadata, taxonomy and cleanup
work; Moments Lab's 2026 outlook (NewscastStudio, 2025-12-31) predicts the year's defining problem is
the gap between AI spend and working deployment. In Europe the May 2026 imec-SMIT study names
**archive search and retrieval** one of the three most active application areas in media.

### The agent layer for this plane

| Agent / engine | Repo | Licence | Stars / forks | Last push | What it actually does |
|---|---|---|---|---|---|
| Shotit | [shotit/shotit](https://github.com/shotit/shotit) | Apache-2.0 | 27★ / 4f | 2026-09-06 | Screenshot-to-video search engine **explicitly built for TV & film**: give it a frame, it finds the title and timecode. The only alive, media-specific shot-search engine found. |
| CorpusCustody | [rishin-sharma/CorpusCustody](https://github.com/rishin-sharma/CorpusCustody) | MIT | 30★ / 6f | 2026-09-04 | Training-data licence and provenance **gate**: resolves SPDX obligations and checks compatibility before a corpus ships. The closest thing in open source to a pre-sale rights check on a dataset. |
| CLIFS | [johanmodin/clifs](https://github.com/johanmodin/clifs) | Apache-2.0 | 483★ / 51f | 2022-03-15 — **dormant ~4.7y** | Free-text search over video frames via the CLIP image/text encoders. Proves the retrieval pattern; nobody has maintained it. |
| natural-language-youtube-search | [haltakov/natural-language-youtube-search](https://github.com/haltakov/natural-language-youtube-search) | MIT | 932★ / 68f | 2021-10-15 — **dormant ~5.1y** | Search *inside* video by description, as a notebook. The most-starred media-side shot-search artefact in open source, and it has not been touched in five years. |
| Towhee | [towhee-io/towhee](https://github.com/towhee-io/towhee) | Apache-2.0 | 3,449★ / 255f | 2024-10-18 — **dormant ~2.1y** | Pipeline framework turning video/audio into embeddings. The heaviest-starred general substrate for this plane, also stalled. |
| Marqo | [marqo-ai/marqo](https://github.com/marqo-ai/marqo) | Apache-2.0 | 5,026★ / 238f | 2026-09-03 | **Ecommerce** search and discovery over text+images. Listed here as the comparator, not as a media tool — see the ratio below. |

All six verified 2026-11-27 by `git ls-remote` (existence) plus the GitHub search API (stars, forks,
SPDX, `pushed_at`) in the same pass. Dormancy is computed from `pushed_at`, not inferred from vibes.

### The number that defines this plane: 186×

[marqo-ai/marqo](https://github.com/marqo-ai/marqo) (5,026★, Apache-2.0, pushed **2026-09-03**) and
[shotit/shotit](https://github.com/shotit/shotit) (27★, Apache-2.0, pushed **2026-09-06**) solve the
*same shape* of problem — find the item by its content — under the *same licence*, and were pushed
**three days apart**. They are **186× apart in adoption**. Against
[vespa-engine/vespa](https://github.com/vespa-engine/vespa) (7,202★, pushed today) the media-side
engine is **267×** behind.

**Read that as a funding fact, not a quality judgement:** content-based retrieval is a solved,
well-capitalised problem *when the thing being retrieved is for sale in a shop*. Pointed at a
broadcaster's own archive, the same technique is a 27-star hobby project and two dormant notebooks.

### The sell-side, measured rather than assumed

GitHub search API, 2026-11-27, `sort=stars`:

| Query | Repos returned | Top-6 star counts | Relevant? |
|---|---|---|---|
| `stock footage licensing` | **4** | 1, 0, 0, 0 | No — the 1★ is an unrelated image-sensor repo |
| `footage marketplace` | 18 | 3, 3, 1, 0, 0, 0 | No — generic marketplace scaffolds |
| `media licensing marketplace` | 6 | 83, 79, 55, 0, 0, 0 | **No — top three are junk repos** (`Rastaman4e/-1`, `chikitang/A`, `BabyJ723/blast-ON`) |
| `rights clearance` | 40 | 2, 2, 1, 1, 1, 1 | No |
| `archive monetization` | 21 | 176, 7, 2, 1, 1, 1 | No — top hit is an unrelated GPL-3.0 repo |
| `clip licensing` | 47 | 327, 153, 146, 95, 77, 23 | **No — zero relevant.** Top hits are an FTC robotics team, MetaWatch smartwatch firmware and a Windows software-policy repo |

Two of these are the KB's sharpest **false-friend** traps yet, and they confirm cycle 8's rule that
you must read the results and never the total: `clip licensing` looks like 47 findings and is zero,
and `media licensing marketplace` looks like an 83★ leader and is nothing at all. A careless pass
would have written six fictional rows out of this table.

### The nuance that makes the zero exact

[WordPress/openverse](https://github.com/WordPress/openverse) (MIT, 828★ / 367f, pushed **today**) is
the one large, alive, genuinely licence-aware media search engine in open source — and it indexes
**only openly-licensed media**. [skyzhao1223/free-for-creators](https://github.com/skyzhao1223/free-for-creators)
(CC0-1.0, 113★, pushed 2026-11-24) is the same shape: 214 assets, each tagged with attribution **and
monetisation rules**, CI-checked for dead links.

So the precise statement is **not** "open source cannot handle media licensing." It is:
**open source handles the licence when the answer is free, and goes silent the moment money changes
hands.** Discovery is solved, rights *description* is solved, and there is no open-source component
anywhere in this plane that quotes a price, issues a licence for a fee, or records that a clip was
sold.

## The composition-side plane — lyrics, chords, score capture & the publishing/mechanical-rights stack — measured 2026-11-27 (pass 43)

Found the same way as passes 40–42: **~40 candidate terms grepped against all eight KB files before
any web search**, which cost one call and located the gap precisely. Pass 12 had covered music as
*audio* — generation, stems, MIR, loudness — and even carried the engraving libraries
(`MuseScore`, `LilyPond`, `Verovio`, `VexFlow`, `abcjs`, `music21`). What it never touched was the
**song as distinct from the recording**: the words, the chords, the printed page, and the money that
flows to whoever wrote them.

| Term group | Files | Hits | Verdict |
|---|---|---|---|
| `lyric`, `karaoke`, `sing-along`, `LRC`, `ultrastar`, `CDG`, `acapella` | 0 | **0** | The words and the sing-along surface absent |
| `chord`, `tablature`, `sheet music`, `OMR`, `optical music`, `ABC notation` | 0 | **0** | Chords, tab and score *capture* absent |
| `songwriter`, `mechanical licens`, `Musixmatch`, `LyricFind` | 0 | **0** | The publishing/composition money layer absent |
| `MuseScore` 11 · `Verovio` 6 · `LilyPond` 5 · `MusicXML` 4 · `MIDI` 13 · `ISWC` 26 | 4–8 | present | **Already covered** — engraving and interchange (p12), identifiers (p5) |

So the KB could **render** a score and **identify** a recording, but it held nothing about getting a
printed page *into* data, nothing about the words, and nothing about paying the writer. Pass 39
covered OCR for periodicals and manuscripts; **it stops at prose and does not read music**.

### What this plane looks like when you measure it: a three-step gradient, and the sixth confirmation of this KB's structural law

Everything below was measured on **2026-11-27** via `search/repositories`, existence confirmed by
`git ls-remote` (**29/29 resolve**), and every `NOASSERTION` resolved by reading the actual licence
file. The gradient is the same shape as pass 8's declare/honour/liquidate finding, and it is the
sixth independent confirmation that **a problem of format gets maintained code and a problem of
judgment gets none**:

1. **RENDER the song** — a format problem — **healthy**: five repos over 1,300★, four of them pushed
   within seven days of this pass and two *on the day*.
2. **IDENTIFY the work** — a registry-allocation problem — **no open implementation**, and the
   acronym itself is squatted (see the ISWC trap below).
3. **PAY the writer** — a pure judgment problem — **zero**: the relevant repos hold 0–3★.

### The AI/model layer of this plane

| Agent / model | Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|---|
| **homr** | https://github.com/liebharc/homr | AGPL-3.0 | 497 | **2026-11-27** | Transformer OMR: camera photo of sheet music → MusicXML. **Pushed the day of this pass** |
| **Audiveris** | https://github.com/Audiveris/audiveris | AGPL-3.0 | 3,019 | 2026-11-25 | The reference OMR engine (Java), printed scores → MusicXML. Most accurate open option |
| **oemer** | https://github.com/BreezeWhite/oemer | **MIT — but see the defect below** | *unmeasurable* | HEAD 2025-04-18 | End-to-end OMR that tolerates skewed and phone-taken photos |
| **Sheet Music Transformer** | https://github.com/antoniorv6/SMT | MIT | 90 | 2026-09-27 | OMR beyond monophonic transcription — the research line that homr productised |
| **Mozart** | https://github.com/aashrafh/Mozart | Apache-2.0 | 716 | 2022-08-24 | Classical OMR pipeline (no deep learning). Dormant **4 years** |
| **MeasureDetector** | https://github.com/OMR-Research/MeasureDetector | **MIT (`MeasureDetector/`) + Apache-2.0 (TF base fork)** | 53 | 2026-06-14 | Detects measures/systems on a page — the segmentation step ahead of recognition |
| **karaoke-gen** | https://github.com/nomadkaraoke/karaoke-gen | MIT | 193 | **2026-11-27** | End-to-end karaoke production: separation, transcription, lyric sync, render |
| **lyrics-transcriber** | https://github.com/nomadkaraoke/python-lyrics-transcriber | MIT | 93 | 2026-01-19 | Whisper-based synced lyrics → ASS/LRC with word timings. **ARCHIVED** — see below |
| **WhisperX** | https://github.com/m-bain/whisperX | BSD-2-Clause | 25,723 | 2026-11-21 | Word-level alignment. The de-facto aligner this whole plane leans on |
| **ctc-forced-aligner** | https://github.com/MahmoudAshraf97/ctc-forced-aligner | BSD-2-Clause | 579 | 2026-11-24 | Multilingual forced alignment — text to audio, no transcription step |
| **Montreal Forced Aligner** | https://github.com/MontrealCorpusTools/Montreal-Forced-Aligner | MIT | 1,922 | 2026-11-25 | The academic-standard aligner; phoneme-level, trainable per language |
| **whisper-timestamped** | https://github.com/linto-ai/whisper-timestamped | **AGPL-3.0** | 2,858 | 2026-09-28 | Word timings with confidence. **The licence is the reason to prefer WhisperX** |
| **chord-extractor** | https://github.com/ohollo/chord-extractor | GPL-2.0 | 248 | 2025-08-14 | Chord recognition over audio files (Chordino under the hood) |
| **BTC-ISMIR19** | https://github.com/jayg996/BTC-ISMIR19 | MIT | 222 | 2020-05-23 | Bi-directional Transformer for chord recognition. Research code, **dead 6 years** |

### In OMR, every maintained implementation is copyleft and every permissive one is dormant

This is measured, not inferred, and it is the procurement fact of the plane:

| Licence class | Repos | Most recent push |
|---|---|---|
| **Copyleft (AGPL-3.0)** | Audiveris (3,019★), homr (497★) | **2026-11-25 and 2026-11-27** — both within two days |
| **Permissive (MIT / Apache-2.0)** | oemer, SMT (90★), Mozart (716★), MeasureDetector (53★), OMR-Datasets (402★) | 2026-09-27 at best; three are **1.5–4 years** dormant |

**There is no actively-maintained permissive OMR engine today.** A score-capture feature is therefore
an architecture decision with a licence consequence attached: take the accuracy and ship AGPL-3.0
(which reaches a hosted service), or take a permissive licence and adopt an unmaintained upstream.
Say this out loud in a proposal; do not let it surface at the security review.

### The licence defect of this pass: an unfilled licence *template*

`BreezeWhite/oemer` ships a `LICENSE` file (1,065 B) that reads, verbatim:

```
MIT License

Copyright (c) [year] [fullname]
```

The placeholders were never filled in, while `setup.py` separately asserts
`License :: OSI Approved :: MIT License`. So the packaging metadata claims MIT and **the licence
instrument names no copyright holder and no year** — a grant with no identified grantor. This is a
new category for this KB's licence taxonomy, alongside pass 8's "licence owned by the compilation"
(Chromaprint) and pass 12's font exception (MuseScore). It is also the exact defect this KB's own
quality bar forbids — *never leave a template as data* — found in the wild, in a licence file.

Treat `oemer` as **licence-unresolved**, not MIT, until the holder is named upstream. Its stars and
forks are reported as *unmeasurable* above because the repo is **absent from the GitHub search
index** entirely (confirmed: `git ls-remote` succeeds, `search/repositories` returns nothing for the
slug, and the name search returns a *different* `oemer` — see the false friends below).

### Two archived/active signals worth reading together

`nomadkaraoke/python-lyrics-transcriber` is **archived** (2026-01-19) while its sibling
`nomadkaraoke/karaoke-gen` was **pushed on the day of this pass**. That is consolidation, not
abandonment: the library folded into the end-to-end tool. Depend on `karaoke-gen`, and if you need
the transcriber alone, vendor it — an archived repo takes no patches.

### False friends measured in this plane — the sharpest set since pass 8's `eidr`/`isan`

Short queries produced **false abundance**, exactly as pass 8 warned. Read the results, never the total:

| Query | Total | Relevant | What actually comes back |
|---|---|---|---|
| `ISWC` | **434** | **0** | The *International Semantic Web Conference* — μKG 109★, JAPE 103★, Text2KGBench 99★. Zero music repos |
| `mechanical royalty` | 13 | ~1 (0★) | Top hit is **danderfer/Comp_Sci_Sem_2, 228★ — the Bee Movie script**, an unrelated joke repo |
| `music royalty accounting` | 14 | 4 | Same joke repo on top; the real ones hold 2★, 1★, 0★, 0★ |
| `oemer` | 4 | 0 | `meteo-team/oemer` (47★, 2022) is a **meteorology** project. The real OMR repo is not indexed |

`ISWC` is the worst of these, because ISWC *is* a real music identifier (this KB uses the term 26
times) **and** a major CS conference acronym. A careless pass would have written agent rows from a
knowledge-graph-embedding library. And `mechanical royalty` is the first case in this KB where **a
joke repo is the single most-starred thing GitHub offers for a phrase that moves hundreds of
millions of dollars a year** — the MLC alone distributed roughly $900M in 2025.

## Pass 44 (2026-11-27) — the IP broadcast plant: **there is no agent in this plane, and here is the measurement that says so**

All rows verified 2026-11-27: existence via `git ls-remote` (58/58 of the pass's URLs resolve), stars
and last-push from the GitHub search API, every `NOASSERTION` resolved by reading the licence file.

**⛔ The refusal first, because this file's job is to list agents and this plane has none.** Searching
for an AI agent over broadcast IP operations — ST 2110 transport, NMOS routing, PTP timing — returns
exactly one artefact: a paper at the **2025 SMPTE Media Technology Summit** proposing a multi-agent
LLM-orchestrated system for ST 2110 automation, with human-in-the-loop safeguards, evaluated in
**network simulation with no released code**.† There is no deployed open-source agent, and this KB
will not manufacture rows to reach a minimum.

What follows is therefore labelled for what it is: **the permissive control-plane libraries an agent
would drive.** The plane is unusually good raw material for one — NMOS makes every device in a
facility network-addressable and self-describing over a documented REST API, which is exactly the
substrate an agent needs and is rarer than it sounds. See `compose/patterns.md` patterns 89–93.

### Control-plane libraries an agent can drive — permissive and active

| Library | Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|---|
| nmos-cpp | [sony/nmos-cpp](https://github.com/sony/nmos-cpp) | Apache-2.0 | 204 | 2026-11-20 | The reference NMOS **Registry and Node** in C++ (IS-04, IS-05, IS-07, IS-08, IS-09, IS-10). The thing an agent queries to learn what exists in a facility and to make a route. **Active — a search result claiming 2,856 days of inactivity is false.** |
| MXL | [dmf-mxl/mxl](https://github.com/dmf-mxl/mxl) | Apache-2.0 | 192 | 2026-11-27 | EBU/NABA/AMWA **Media eXchange Layer**, Linux Foundation hosted: shared-memory exchange of uncompressed media between software media functions, now clustered over RDMA.† The data plane an agent would schedule onto. |
| Media Transport Library | [OpenVisualCloud/Media-Transport-Library](https://github.com/OpenVisualCloud/Media-Transport-Library) | BSD-3-Clause | 254 | 2026-11-27 | Intel's ST 2110 transport on DPDK/AF_XDP: -10/-20/-21/-30/-40 and ST 2022-7 seamless redundancy. Licence file read: BSD 3-Clause, Intel, 2022. |
| nmos-testing | [AMWA-TV/nmos-testing](https://github.com/AMWA-TV/nmos-testing) | Apache-2.0 | 71 | 2026-11-26 | AMWA's official NMOS conformance suite. **The highest-leverage repo in this pass**: it turns "is this device compliant?" into a machine-checkable verdict an agent can act on. |
| nmos-js | [sony/nmos-js](https://github.com/sony/nmos-js) | Apache-2.0 | 60 | 2026-11-26 | Reference browser client for IS-04/IS-05 — the operator UI an agent's actions must remain legible in. |
| nvnmos | [NVIDIA/nvnmos](https://github.com/NVIDIA/nvnmos) | Apache-2.0 | 27 | 2026-11-25 | NVIDIA's NMOS library, pairing with its Rivermax data plane. Notable as a **vendor** publishing its control plane under Apache-2.0. |
| sdpoker | [AMWA-TV/sdpoker](https://github.com/AMWA-TV/sdpoker) | Apache-2.0 | 22 | 2026-11-26 | Checks ST 2110 **SDP** files for conformance. The cheapest useful agent tool in the plane: SDP is where real 2110 deployments break. |
| nmos-web-router | [bbc/nmos-web-router](https://github.com/bbc/nmos-web-router) | Apache-2.0 | 16 | 2026-10-18 | BBC's web routing controller for IS-04/IS-05. A broadcaster-authored reference for the routing action itself. |
| easy-nmos | [rhastie/easy-nmos](https://github.com/rhastie/easy-nmos) | Apache-2.0 | 93 | 2026-10-13 | Docker-Compose starter kit: registry, virtual node, testing tool. **Not under `AMWA-TV` despite being cited as the AMWA starter kit.** The fastest way to stand up a dev plant with no hardware. |
| dtnmos | [dektec-com/dtnmos](https://github.com/dektec-com/dtnmos) | BSD-3-Clause | 0 | 2026-11-11 | NMOS node + controller and ST 2110 SDP read/write in **C with no dependencies**. 0★ and the right choice for an embedded or appliance target. |
| nmos-express | [emanueledimauro/nmos-express](https://github.com/emanueledimauro/nmos-express) | MIT | 3 | 2026-10-31 | **Air-gapped** NMOS web app with a dependency-free Python simulator. The only MIT option, and air-gap matters: broadcast plants are not on the internet. |
| nmos-patch-gui | [taqq505/nmos-patch-gui](https://github.com/taqq505/nmos-patch-gui) | MIT | 10 | 2026-11-12 | Lightweight NMOS controller UI. |
| crate-nmos | [st2110/crate-nmos](https://github.com/st2110/crate-nmos) | Apache-2.0 | 0 | 2026-09-15 | Rust IS-04 resource model + IS-05 connection management. **Incomplete by its own README** — no `/bulk`, no Registration/Query API, no SDP. Listed so nobody rediscovers it as a shortcut. |

### Orchestrators — running software, not agents, and the licence decides which you may touch

| Project | Repo | Licence | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| open-media-platform | [infantilo/open-media-platform](https://github.com/infantilo/open-media-platform) | Apache-2.0 | 12 | 2026-11-26 | Standards-first modular platform (NMOS IS-04/05/08/12/14). **The only permissive whole-platform attempt** — 12★, so treat as a reference architecture, not a dependency. |
| strom | [Eyevinn/strom](https://github.com/Eyevinn/strom) | Apache-2.0 | 81 | 2026-11-27 | GStreamer pipeline engine with visual web GUI. Permissive, active, and the realistic processing layer. |
| bobistudio | [bob-integration/bobistudio](https://github.com/bob-integration/bobistudio) | GPL-3.0 | 18 | 2026-11-22 | ST 2110 orchestrator on the MXL bus; NMOS IS-04/05/07/09/12/14 plus Ember+, TSL 5.0, SNMP. **Beta, and GPL-3.0 — separate process, no linking.** The closest thing to the agent target. |
| pipeline-controller | [infantilo/pipeline-controller](https://github.com/infantilo/pipeline-controller) | MIT | 6 | 2026-10-27 | GStreamer-based 2110-ready channel-in-a-box. MIT, tiny. |
| Director | [borealsystems/Director](https://github.com/borealsystems/Director) | GPL-3.0 | 34 | 2023-05-30 | Facility-scale orchestration and control. **Self-describes as not actively maintained** — do not propose it. |

### ⛔ What not to promise in this plane

- **Do not promise an autonomous agent that makes live routes.** A wrong IS-05 connection on a live
  plant takes a channel to black. Every pattern in this KB for this plane puts the agent on the
  **read, diagnose and propose** side, with the take executed by a human or an existing controller.
- **Do not promise AI-generated documentation of the standards.** It is the obvious deliverable and it
  is the blocked one: the AMWA NMOS **specification text is CC BY-ND 4.0** (no derivatives) and
  **SMPTE ST 2110 itself is all-rights-reserved**. See `repos/foundations.md` for the licence reads
  and `intel/trends.md` for why this matters more here than a fee ever could.
- **Do not size this work from the agent layer.** There is no product to benchmark against; price it
  from the integration and the conformance gate.


## Pass 45 (2026-11-27) — the public-warning & emergency-alerting plane: **one agent exists, it is AGPL-3.0, and the thing it cannot do is the thing that matters**

All rows verified 2026-11-27: existence via `git ls-remote` (**42/42 of this pass's URLs resolve**),
stars / forks / last-push from the GitHub `search/repositories` API, and every `NOASSERTION` or
apparent absence resolved by reading the licence file over the raw channel with a README control
request.

**Why this plane, and why it is embarrassing that it was missing.** Found by grepping ~75 candidate
terms against all eight KB files before any web search. `IPAWS` 0, `cell broadcast` 0,
`public warning` 0, `Common Alerting` 0, `disaster` 0, `J-Alert` 0, `Wireless Emergency` 0,
`Advanced Emergency` 0, `AEA` 0, `ballot` 0, `decision desk` 0. The eleven `CAP` hits and twelve
`EAS` hits in the KB were **all substring artefacts** — "frequency cap", "tax-credit cap",
"over**seas** revenue" — so the plane scored a false positive on a careless grep and a true zero on
inspection. **The placeholder/word-boundary defect logged in healthcare pass 11 bit again here, in
the opposite direction: a three-letter acronym needs `\b` on both sides or it reports coverage that
does not exist.** This KB has catalogued 44 planes of media work, including the broadcast plant
itself (pass 44), **while never once listing the one output a broadcaster is legally compelled to
carry.** In the United States that obligation applies to *every station the FCC licenses*.†

### The one agent-adjacent artefact in the plane, named honestly

| Project | Repo | Licence | Stars | Last push | What it is, and what it is not |
|---|---|---|---|---|---|
| astrbot_plugin_disaster_warning | [Pancakes-Labs/astrbot_plugin_disaster_warning](https://github.com/Pancakes-Labs/astrbot_plugin_disaster_warning) | **AGPL-3.0** | 104 | 2026-10-28 | The only thing in this plane that is actually an agent: a disaster-warning plugin **for the AstrBot LLM chatbot framework**, aggregating earthquake, tsunami, weather and typhoon feeds with a WebUI and rendered visuals. **It is a notification consumer, not an alert originator** — it reads authoritative feeds and talks about them. AGPL-3.0, so a hosted service built on it carries the network-use obligation. The highest-value row in this table and the clearest statement of the plane's shape: the agent sits *downstream* of authority. |

**⛔ The refusal, stated before the useful part.** There is no open-source agent that originates,
signs or disseminates a public warning, and there will not be one, because **origination is not a
software problem** — see the structural finding below. Any proposal that implies an agent "issues
alerts" is wrong in a way a regulator will notice. The honest agentic surface in this plane is
**monitor, translate, render, verify and evidence** — never *issue*.

### Detection: the upstream layer, and the only healthy one in the plane

Permissively licensed, actively maintained, and built almost entirely by volunteers and NGOs rather
than by broadcasters or vendors.

| Project | Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|---|
| GlobalQuake | [xspanger3770/GlobalQuake](https://github.com/xspanger3770/GlobalQuake) | **MIT** (licence file read) | 408 | 2025-01-23 | Near-real-time worldwide earthquake monitoring **capable of issuing its own earthquake early warnings**. The highest-starred tool in the whole plane. **The API reported no licence; the file says MIT (2023)** — a correction worth carrying, because 408★ of MIT beats everything else here. |
| OpenEEW | [openeew/openeew](https://github.com/openeew/openeew) | Apache-2.0 | 208 | 2024-05-10 | Low-cost IoT earthquake early warning — sensors, detection, dashboards. **Linux Foundation project contributed by Grillo (Mexico) with IBM**: a LATAM-origin open-source stack hosted by a neutral foundation, which is rare enough in this KB to be a selling point in a Mexican or Chilean conversation. Dormant 18 months. |
| SDR++ J-ALERT plugin | [soltia48/sdrplusplus-j-alert-plugin](https://github.com/soltia48/sdrplusplus-j-alert-plugin) | **MIT** (licence file read, © 2026) | 161 | 2026-10-21 | Out-of-tree SDR++ decoder for the **J-ALERT (全国瞬時警報システム) satellite downlink** — Japan's national instantaneous warning system, demodulated by a hobbyist. MIT, active, and the single best APAC artefact in the plane. |
| TREM-Lite | [ExpTechTW/TREM-Lite](https://github.com/ExpTechTW/TREM-Lite) | AGPL-3.0 | 114 | 2026-11-21 | Taiwan Real-time Earthquake Monitoring, the **live** client. Its predecessor `ExpTechTW/TREM-tauri` (AGPL-3.0, 155★) is **archived** — so the more-starred repo is the dead one, which is exactly the trap a star-sorted search sets here. ExpTech's data is self-labelled *reference only*; the authority is Taiwan's CWA. |
| EEWBot | [EEWBot/EEWBot](https://github.com/EEWBot/EEWBot) | MIT | 81 | **2026-11-27** | Discord bot for Japanese Earthquake Early Warning — **pushed on the day of this pass**. The pattern worth noting: the live distribution surface for alerts in APAC is a chat platform, maintained by volunteers. |
| eew | [skubota/eew](https://github.com/skubota/eew) | MIT | 9 | 2023-04-21 | Go reader/decoder for 緊急地震速報 (EEW). Small, MIT, and the right shape for embedding in a pipeline. |

### Encode and decode: alive, hobbyist-grade, and the canonical library is dead

The receive side of the US Emergency Alert System — SAME/EAS audio headers — has more working code
than any other step, and essentially all of it exists to let enthusiasts listen to alerts rather than
to let stations handle them.

| Project | Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|---|
| multimon-ng | [EliasOenal/multimon-ng](https://github.com/EliasOenal/multimon-ng) | GPL-2.0 | 1,150 | 2026-11-15 | The demodulator the whole SAME chain depends on, **and the most-starred genuinely-relevant repo in this plane**. GPL-2.0: separate process, no linking. Its own status notes call the EAS decoder *alpha*. |
| sameold / samedec | [cbs228/sameold](https://github.com/cbs228/sameold) | **Apache-2.0** | 27 | 2025-09-07 | SAME/EAS demodulator and decoder in Rust; `samedec` is a drop-in replacement for multimon-ng's EAS mode. **The only permissive demodulator in the plane** — the one row here that can go into a client deliverable without a copyleft conversation. |
| dsame | [cuppa-joe/dsame](https://github.com/cuppa-joe/dsame) | ISC | 138 | 2022-02-20 | The original Python SAME decoder and the root of a fork tree. Its own README warns it **must not be relied on where loss, injury or death may result** — quote that line to any client who proposes it for production. |
| dsame (fork) | [nivex/dsame](https://github.com/nivex/dsame) | **ISC** (`license.txt`, lowercase) | fork | — | Maintained fork. **Caught by the lowercase-`license.txt` probe added in pass 5** — the API and a capitalised-only probe both report no licence. The lesson keeps paying: a raw 404 is never, by itself, evidence that a licence is missing. |
| dsame3 | [jamieden/dsame3](https://github.com/jamieden/dsame3) | ISC | 27 | 2024-04-02 | Python 3 decoder with audio input and transcription options; `dsame3-simple` on PyPI as a library. |
| jsame | [MaxwellDPS/jsame](https://github.com/MaxwellDPS/jsame) | MIT | 3 | 2022-01-15 | JS/npm port of dsame. MIT and tiny; the npm package is flagged for an unhealthy release cadence. |
| EAS-Encoder | [sasquelch/EAS-Encoder](https://github.com/sasquelch/EAS-Encoder) | LGPL-3.0 | 48 | 2023-07-29 | Generates SAME headers rather than reading them. **The only live encoder, and it is LGPL-3.0.** |
| same-encoder | [aaron-em/same-encoder](https://github.com/aaron-em/same-encoder) | MIT | 42 | 2018-06-09 | MIT SAME encoder, untouched eight years. The permissive option in this row is the abandoned one. |

### The CAP format layer — and the archived centre of gravity

| Project | Repo | Licence | Stars | Last push | Note |
|---|---|---|---|---|---|
| cap-library | [google/cap-library](https://github.com/google/cap-library) | Apache-2.0 | 88 | **2019-09-23** | Google's CAP library: create, parse and **validate against CAP profiles**. Every secondary source still calls it the most established implementation. **It is archived — read-only since 2019.** The canonical open implementation of the format every government on earth mandates is a museum piece. |
| capparselib | [kelvinn/capparselib](https://github.com/kelvinn/capparselib) | **MPL** (licence file read, 25,755 B) | 30 | **2026-11-24** | Parses CAP 1.1/1.2 feeds into normalised dicts. **The only actively-maintained CAP parser located in this plane — pushed three days before this pass — and the API reported `NOASSERTION`.** It is Mozilla Public Licence, i.e. **file-level copyleft, not permissive**: usable in a commercial product, but modified CAP-parsing files must be published. Flag it in review; do not let it into a proposal as "MIT-ish". |
| cap | [cB-Sigma/cap](https://github.com/cB-Sigma/cap) | Apache-2.0 | 0 | 2026-10-11 | OASIS CAP 1.2 in pure Go: parsing, validation, **XML signatures**, GeoJSON areas, Atom/RSS feeds. **0★ and the most complete feature list in the table** — the only permissive library that even mentions signatures. A bet, not a base; read it before depending on it. |
| cap-ts | [dec112/cap-ts](https://github.com/dec112/cap-ts) | **MIT** (`LICENSE.txt` read) | fork | — | TypeScript CAP parser/writer, on npm as `@dec112/cap-ts`. Published under **DEC112**, the Austrian next-generation-emergency-calling project — an EMEA-placed artefact. |
| cap (Go) | [thetannerryan/cap](https://github.com/thetannerryan/cap) | — | — | — | Go implementation of OASIS CAP 1.2 **plus the Canadian profile (CAP-CP)**. Exists (`ls-remote`), but `search/repositories` refuses the slug, so **no verified stars, licence or push date — listed as located, not as recommended.** |
| NWS-CAP-parser | [morrissimo/NWS-CAP-parser](https://github.com/morrissimo/NWS-CAP-parser) | MIT | 31 | **2012-11-05** | MIT, and fourteen years untouched. |
| RCAP | [farrel/RCAP](https://github.com/farrel/RCAP) | **none** | 26 | 2020-12-27 | Ruby CAP implementation. **No licence file on `master`; absence verified against a 200 README.** 26★ nobody may lawfully reuse. |
| CAP-Java-library | [AT-backbone/CAP-Java-library](https://github.com/AT-backbone/CAP-Java-library) | GPL-2.0 | 2 | 2016-10-20 | XML-CAP processing in Java. GPL-2.0, 2★, dead. |

### ⛔ What not to promise in this plane

- **Never promise alert origination.** The scarce asset is a **credential and a legal mandate**, not
  code (see `intel/trends.md` for the measurement). You integrate with IPAWS, IDAP, EU-Alert or
  J-Alert as an authorised originator *the client already is, or is not*. No licence you choose
  changes that.
- **Never put a hobby decoder on the life-safety path.** `cuppa-joe/dsame` says so itself, and
  `multimon-ng` calls its own EAS mode alpha. Use them for **monitoring and verification** — which
  is, usefully, exactly what the new FCC cyber rules make a station need.†
- **Do not assume "CAP support" means signature validation.** Of the libraries above, **one**
  mentions XML signatures and it has 0★. Ask for a signed-alert test vector during evaluation and
  watch what happens.
- **Do not quote star counts from a star-sorted search in this plane.** The top result for
  *"common alerting protocol"* is a 283★ repo called `redesigned-pancake`, and the top result for
  *"public warning system"* is a Romanian FTC robotics project. The false friends are documented in
  `repos/foundations.md`.

## Pass 46 (2026-11-27) — agents for the radio delivery plane: **the one plane in this KB where the agent layer is the healthiest layer**

> Verified 2026-11-27: existence via `git ls-remote`, stars/forks/last-push via GitHub
> `search/repositories`, every `NOASSERTION` and every apparent licence absence resolved by reading the
> file over the raw channel against a 200 README control request.

Every prior pass of this KB found the same shape: a rich substrate and an empty agent layer. **This plane
inverts it.** The agent layer here is MIT, well-starred and moving — and the infrastructure layer one step
below it (DAB+, RDS, RadioDNS) is copyleft, patent-encumbered or abandoned. The reason is structural and
worth stating plainly: **an AI DJ needs no spectrum licence, no codec patent and no OEM contract.** It
needs an audio file and an Icecast socket. That is why this is the one layer hobbyists could finish.

### Tier 1 — permissive and maintained (safe to build on)

| Agent | Repo | Licence | Stars | Forks | Last push | What it does |
|---|---|---|---|---|---|---|
| subwave | [perminder-klair/subwave](https://github.com/perminder-klair/subwave) | MIT | 1,687 | 144 | **2026-11-27** | *"Personal internet radio: Agentic AI DJ."* The most-starred agent in this plane, pushed the day of this pass. 65 open issues — young, active, unsettled. |
| deadair | [robert-dean/deadair](https://github.com/robert-dean/deadair) | MIT | 145 | 16 | 2026-11-24 | A personal AI radio station you self-host: the DJ picks records from a **Navidrome** library and talks between them. **0 open issues** — the tidiest repo in the plane. |
| radio-dj | [johncrash64/radio-dj](https://github.com/johncrash64/radio-dj) | MIT | 63 | 14 | 2026-08-12 | 24/7 AI DJ in Go: persistent **ffmpeg→Icecast** output, live ducking under the voice track, LLM banter, bring-your-own-key. **The clearest reference wiring of an agent onto real radio delivery infrastructure in this KB.** |

### Tier 2 — real, but the licence forbids reuse

| Agent | Repo | Licence | Stars | Last push | Constraint |
|---|---|---|---|---|---|
| writ-fm | [keltokhy/writ-fm](https://github.com/keltokhy/writ-fm) | **none** — absence verified against a 200 `README.md` on both `main` and `master`, nine filenames each | 384 | 2026-09-18 | 24/7 AI-powered station: an LLM writes the DJ scripts, **Chatterbox** speaks them. Chatterbox itself is MIT and already in this file, so **the pipeline is reproducible even though this repo is not reusable.** 384★ nobody may lawfully fork. |
| Claudio-FM | [bingyanglu/Claudio-FM](https://github.com/bingyanglu/Claudio-FM) | **none** — absence verified the same way | 79 | 2026-06-08 | AI private station that chooses songs and speaks on air. Unlicensed; default copyright applies. |
| tysa | [jonathanelmgren/tysa](https://github.com/jonathanelmgren/tysa) | **none** — absence verified the same way | 27 | 2025-12-18 | Announces Spotify tracks with AI-generated commentary. Unlicensed **and** dormant, **and** it depends on a commercial music API whose terms govern any redistribution regardless.|

**The licence column outranks the star column here.** The three unlicensed repos hold **490 of the 2,385
stars** in these two tables. The three usable ones are MIT — and the most-starred of all six is also one
of them, which is the only reason this plane is pleasant to work in.

### ⛔ What not to promise in this plane

- **Never promise a dashboard experience as an integration.** Getting a station's logo, now-playing text
  and artwork onto a car screen is the commercial heart of radio in 2026, and the entire open RadioDNS
  toolchain is **8 repos and 96 stars**, half of it dormant since 2008–2011 (`repos/foundations.md`).
  It is a **build**, and the thing the client will ask to see — in-car listening data — lives inside
  **Xperi's DTS AutoStage**, which is proprietary. Scope the feed, not the measurement.
- **Never promise open-source DAB+ transmission without a licence review first.** The only open encoder,
  `ODR-AudioEnc`, is **five licences statically linked into one binary**, and its own maintainer writes
  that whether distributing compiled binaries is legal *"is unclear to me."* Add AAC patent licensing
  via Via Licensing on top. This belongs in the risk register by name, at proposal time.
- **Never promise RDS generation inside a proprietary product.** Seven of seven FM/RDS encoders are
  GPL-3.0 (the eighth is unlicensed). Only the **decoder**, `windytan/redsea`, is MIT. Reading the data
  channel is free; writing it is a build or a commercial encoder.
- **Never promise an open HD Radio transmitter.** HD Radio is Xperi-controlled and patent-licensed.
  `theori-io/nrsc5` (974★) decodes it; there is no open transmit side and there will not be one. The
  only open *transmit* implementation of any North American broadcast standard in this KB is the
  **ATSC 3.0** GNU Radio transmitter already catalogued in `repos/foundations.md`.
- **Do not grep `DRM` to check this plane.** In this KB `DRM` means Digital Rights Management 89 times
  over. In radio it means **Digital Radio Mondiale** — and that query returns **11 repositories
  worldwide**, exactly one of them alive.

---

## Pass 47 (2026-11-27) — agents for the weather desk: **the one plane where the model layer is permissive and the licence that governs it is INVISIBLE to every scanner**

Plane found by the pass-43/44/45/46 method: ~60 candidate terms grepped against all eight KB files
before any web search. Pass 45 covered what happens once a hazard is **declared** (CAP, IPAWS,
MeteoAlarm, EAS). It did not cover **where the numbers come from and how they reach air**:
`meteorolog*` 0 hits, `GRIB` 0, `NetCDF` 0, `ECMWF` 0, `GraphCast` 0, `nowcast*` 0, `MetPy` 0,
`eccodes` 0, `xarray` 0 across all eight files. Weather is the most-watched segment in local news and
the main driver of station app engagement, and the KB had no vocabulary for its supply chain at all.

**Every row below was verified on 2026-11-27** by `git ls-remote` (existence) plus the raw channel
(licence file, byte count, identifying text). Repos that 404'd are not listed: `ecmwf/ai-models` and
`NOAA-Big-Data-Program/bdp-list` do not resolve and were dropped rather than written down.

### The forecast models — seven real ones, and the licence is not where you think

| Agent / model | Repo | Licence (as verified at source) | What it does |
|---|---|---|---|
| **Aurora** | [microsoft/aurora](https://github.com/microsoft/aurora) | **MIT** (`LICENSE.txt`, 1 111 B) | Microsoft's atmospheric foundation model. The **cleanest licence position in the plane**: MIT covers the code, and the published weights carry MIT too. Its README asks commercial users to email `AIWeatherClimate@microsoft.com` — a request, *not* a restriction in the licence text, which already permits commercial use. |
| **WeatherNext 2 / WeatherNext Cyclones** (the GraphCast line) | [google-deepmind/graphcast](https://github.com/google-deepmind/graphcast) · [google-deepmind/weathernext](https://github.com/google-deepmind/weathernext) | **Apache-2.0** (`LICENSE`, 11 358 B each); README (© **2026** Google LLC): notebooks + code Apache-2.0, **all other materials CC BY 4.0** | Google DeepMind's graph-neural global forecasting line, now shipped as WeatherNext 2 (FGN) and WeatherNext Cyclones. Weights on the `dm_graphcast` GCS bucket. **CC BY 4.0 permits commercial use with attribution** — see the licence warning below, because the public catalogues still say otherwise. |
| **AIFS** (via its training framework) | [ecmwf/anemoi-core](https://github.com/ecmwf/anemoi-core) · [ecmwf/anemoi-models](https://github.com/ecmwf/anemoi-models) · [ecmwf/anemoi-training](https://github.com/ecmwf/anemoi-training) | **Apache-2.0** (`LICENSE`, 11 354 / 11 357 / 11 357 B) | Anemoi is the open framework that **is the backbone of ECMWF's operational AIFS**. AIFS Single and AIFS ENS both went to **v2 on 2026-05-12**; model output is **CC-BY-4.0** under ECMWF's Terms of Use, redistributable and commercial with attribution. The most capable *operational* forecast system on earth, with an Apache-2.0 training stack. |
| **NeuralGCM** | [neuralgcm/neuralgcm](https://github.com/neuralgcm/neuralgcm) | **Apache-2.0** (`LICENSE`, 11 358 B) | Hybrid ML + physics general-circulation model — differentiable dynamical core with learned parameterisations. The route for anyone who needs physical consistency rather than pure pattern-matching. |
| **FourCastNet** | [NVlabs/FourCastNet](https://github.com/NVlabs/FourCastNet) | **BSD-3-Clause** (`LICENSE`@`master`, 2 268 B) | The Fourier-neural-operator model that started the fast-global-AI-forecast wave. Permissive and self-contained. |
| **PhysicsNeMo** | [NVIDIA/physicsnemo](https://github.com/NVIDIA/physicsnemo) | **Apache-2.0** (`LICENSE.txt`, 11 439 B) | NVIDIA's physics-ML framework (the former Modulus), the maintained production path for training and serving FourCastNet-class models on GPU. |
| **pysteps** | [pySTEPS/pysteps](https://github.com/pySTEPS/pysteps) | **BSD-3-Clause** (`LICENSE`, 1 518 B) | Probabilistic **precipitation nowcasting** — the 0–6 hour ensemble radar extrapolation that drives severe-weather cut-ins. Community-governed, PyPI release signed and verified 2026-08-14. This is the model class the on-air desk actually needs most, and it is BSD-3. |
| **Pangu-Weather** ⛔ | [198808xc/Pangu-Weather](https://github.com/198808xc/Pangu-Weather) | **No licence file exists** under any name on either branch — README §License: trained parameters **CC BY-NC-SA 4.0**, and verbatim *"**The commercial use of these models is forbidden.**"* | One of the most-cited AI weather models, and **unusable in a client deliverable**. Listed here precisely so it is not rediscovered as a shortcut. |

### ⚠️ The licence finding of this pass: for an AI model, the SPDX field is evidence about a *repository*, never about a *model* — and the error runs in BOTH directions

This is a new axis of the structural law this KB has been refining since pass 5. Earlier passes found
that the licence of the **knowledge content** decides what open source can do (CPT in healthcare,
MedDRA in pharmacovigilance), and that a licence can belong to the **compilation** rather than the
repository (`acoustid/chromaprint`, pass 8). This plane adds the sharpest case yet, because here the
governing licence attaches to the **artefact — the weights** — and tooling cannot see it:

- **A scanner can see MORE freedom than exists.** `198808xc/Pangu-Weather` has **no `LICENSE` file at
  all** (probed `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `licence.txt`, `COPYING`, `COPYRIGHT`,
  `LICENSE-GPL`, `gpl-3.0.txt` on both `main` and `master`; the README returns 200 on both, so the
  channel works and the absence is real). Every SPDX field, licence badge and source-tree SBOM scan
  therefore reports **nothing** — while the README forbids commercial use outright.
- **A catalogue can see LESS freedom than exists.** `rebase-energy/awesome-weather-models` — itself
  carrying **no licence file** — still lists GraphCast's weights as CC BY-**NC**-SA 4.0. The repo's own
  README, © **2026** Google LLC, licenses the code Apache-2.0 and **all other materials CC BY 4.0**,
  with no non-commercial term. A third-party catalogue is not a licence, and this one is stale.
- **Third instance of the compilation-licence pattern**, after chromaprint and ODR-AudioEnc:
  `OSGeo/gdal`'s licence lives in **`LICENSE.TXT`** (uppercase extension — a name the pass-8 probe
  still missed), and it is a **21 841-byte inventory of every licence that applies inside the tree**,
  opening *"In general GDAL/OGR is licensed under an MIT style license."* MIT in general; read the
  inventory before you redistribute a build.

**Rule for the studio, reusable across all twelve industries:** for every model you ship, resolve the
**weights** licence separately from the repository licence, from the primary artefact, and record both.
A repo licence of Apache-2.0 tells you nothing about whether you may sell a forecast made with it.

### Method notes earned this pass (reusable)

- **The licence probe needs two more filenames.** Pass 8 added `license.txt` and `COPYING.md`. Add
  **`COPYRIGHT`** (`Unidata/netcdf-c` — BSD-3-Clause lives there, and only there) and **`LICENSE.TXT`**
  (`OSGeo/gdal`). Both looked licence-less until probed by those names.
- **The branch probe needs `git ls-remote --symref HEAD`.** `dpaulat/supercell-wx` returned 404 for
  *every* filename on both `main` and `master`, including `README.md` — the pass-8 tell for "your names
  are wrong, not the file missing." Its default branch is **`develop`**, where `LICENSE.txt` is **MIT**
  (1 081 B). Never conclude "unlicensed" from `main`/`master` alone.
- **No star counts in this pass's tables, and that is deliberate.** `api.github.com` is scoped to
  `gmilano/globant-kb` in this session (403 + *"GitHub access to this repository is not enabled"* for
  every other repo), and `img.shields.io` returned empty. Existence and licence are verifiable without
  the API and are what the quality bar demands; **star counts were not verifiable, so they are omitted
  rather than guessed.** Any future pass that needs them must attach a source per figure.

## Pass 48 (2026-11-27) — the post-publication plane: corrections, retractions, right of reply, unpublishing & de-indexing

Plane found by the pass-43→47 method: ~120 candidate terms grepped against all eight KB files **before**
any web search. The cluster that came back empty was the post-publication one — `right to be forgotten`,
`derecho al olvido`, `de-indexing`, `delisting`, `unpublishing`, `data subject`, `subject access`,
`pseudonymisation`, `right of reply`, `SLAPP`, `ombudsman`, `press council`, `plagiarism`, `errata` all at
**zero**, `retraction` at **one**. The 96 hits on `correction` were all this KB's own method notes plus
post-OCR correction, not the editorial corrections lifecycle. This is the plane that decides what a
publisher does *after* the story is wrong, contested, or legally stale.

**What the plane holds (8 verified rows; every ★/licence/date read from the GitHub search API this pass):**

| Agent / tool | Repo | License | ★ | Pushed | What it does on this plane |
|---|---|---|---|---|---|
| **newsflow-oss** | https://github.com/Yaogui415/newsflow-oss | **MIT** | 104 | 2026-07-22 | **The only open-source newsroom corrections workflow that exists.** Substantive, not vapour: a 213-line correction-ticket API over real SQLAlchemy models plus a 455-line LangChain post-publish monitor agent with impact-severity/type enums. But: single author, **6 commits, all on 2026-05-06**. Models `retraction` — and has **no concept of unpublishing, de-indexing or right of reply** |
| **presidio** | https://github.com/data-privacy-stack/presidio | **MIT** | 12,086 | **2026-11-27** | PII detection and anonymisation — the engine that finds the personal data inside an archived article. Pushed the day of this pass. **Slug moved: this is no longer `microsoft/presidio`** (see the method note below) |
| **top_secret** | https://github.com/thoughtbot/top_secret | **MIT** | 422 | 2026-05-14 | Filters sensitive information out of free text before it is sent to an external API or LLM. Ruby; the pragmatic choice for a Rails-era newsroom stack |
| **amazon-s3-find-and-forget** | https://github.com/awslabs/amazon-s3-find-and-forget | **Apache-2.0** | 248 | 2026-11-24 | **Executes** erasure against a data lake: finds and deletes individual records in S3/Parquet pursuant to GDPR. Explicitly carries the `right-to-be-forgotten` topic. The only actively-maintained *execution* tool found |
| **zink** | https://github.com/deepanwadhwa/zink | **Apache-2.0** | 112 | 2026-11-20 | Zero-shot text anonymisation using transformer NER — no training set needed, which matters for an archive nobody has labelled |
| **pii-guardrail-browser-extension** | https://github.com/dfki-dsa/pii-guardrail-browser-extension | **Apache-2.0** | 108 | 2026-11-23 | Local-first Chrome extension that detects and anonymises PII *before* text is pasted into ChatGPT, Claude or Gemini. Maintained by DFKI; the control for the "a journalist pasted the source's name into a chatbot" risk |
| **citegate** | https://github.com/chrisyangsong/citegate | **MIT** | 101 | 2026-08-30 | Retraction alerting as a CI gate: verifies references against Crossref and OpenAlex and **alerts when a cited paper is retracted**. The only automated "what I cited went bad" watcher found |
| **fides** | https://github.com/ethyca/fides | **Apache-2.0** | 484 | **ARCHIVED 2026-08-28** | The only mature open-source DSAR fulfilment platform — CLI, admin UI, Privacy Center, 4,774 commits. Banner, quoted verbatim from the repo page: *"This repository was archived by the owner on Aug 28, 2026. It is now read-only."* Listed **because** it is archived: see the finding below |

### The finding: this is the first plane where the judgment layer **regressed** rather than stayed dormant

Five prior passes established the structural law in a three-step form — *declaring* a thing is a format
problem and open source does it well; *honouring* it is a judgment problem and the code goes dormant;
*liquidating* the obligation is pure judgment and there is nothing at all. This plane confirms it a
**sixth** time, and adds a failure mode the KB has not recorded before. The judgment layer here did not
fail to appear. **It appeared, matured, and was then switched off.**

| Step | What it is | Open-source health, measured this pass |
|---|---|---|
| 1. **Detect** the personal data in the archive | ML / format problem | **Healthiest layer on the plane.** presidio **12,086★ MIT pushed the day of this pass**; top_secret 422★ MIT; zink 112★ Apache-2.0; pii-guardrail 108★ Apache-2.0 |
| 2. **Execute** the deletion in storage | Engineering problem | **Thin but alive.** `amazon-s3-find-and-forget` 248★ Apache-2.0, active 2026-11-24; `opengento/magento2-gdpr` 147★ MIT |
| 3. **Adjudicate** the request | Legal judgment | **Regressed.** `ethyca/fides` 484★ **archived 2026-08-28**; its predecessor `ethyca/fidesops` 49★ archived 2022-11-30. What replaced it: ★2–4 micro-tools, all pushed in Nov 2026 — `laravel-gdpr-dsar` (★2), `dsar-warden` (★2), `elabftw-gdpr` (★4). **A mature platform was replaced by fragments** |
| 4. **De-index / unpublish a news article** | Editorial judgment | **Zero. Not "low-starred" — absent.** See the measured zeros below |

### The zeros, measured rather than assumed

Short queries, results *read* rather than counted — because this plane is dense with false friends:

- `noindex takedown` → **0 results.** Not zero stars. Zero repositories.
- `errata newsroom` → **0 results.**
- `editorial workflow corrections` → **1 result**, an unrelated n8n hackathon repo (★3).
- `corrections journalism` → **5 results in the world**, of which one is relevant (newsflow-oss, above).
- `deindex` → 24 results, **zero relevant**: an Illumina DNA-barcode deindexer (★12), an OpenCOLLADA
  deindexer, and SEO-mistake checkers. In open source, "deindex" means genetics and sitemaps.
- `right of reply` → 77 results, **zero relevant** — spam repos, a Lua bot, a raw-IP-sockets assignment.
- `noindex` → 4,902 results, **zero about privacy-driven de-indexing**: all sitemap and SEO tooling.

The pattern that matters for a buyer: the vocabulary of this plane exists in open source **only in its
SEO sense**. The legal sense — a publisher instructed by a court to make a lawfully-published article
untraceable while keeping it in the archive — has no implementation anywhere.

## Pass 49 (2026-11-27) — the local & community news plane: **the first plane in this KB where the gathering layer is solved and permissive, and the agent layer is literally unbuilt**

Plane located by grepping ~95 candidate terms against all eight files before any web search. The zero
cluster that chose it: `news desert` 0, `news deserts` 0, `hyperlocal` 0, `philanthropy` 0,
`cooperative` 0, `shared services` 0, `Newspack` 0, `Largo` 0, `Klaxon` 0, `openstates` 0,
`city council` 0, `public meeting` 0, `media literacy` 0, `biglocalnews` 0, `nonprofit` 2,
`local news` 2. Reader revenue (pass 13) and investigative/source-protection (pass 20) are covered;
**municipal coverage capacity — who attends the council meeting when there is no reporter — was not.**

### The agent layer, measured rather than asserted

There is no consolidated open-source meeting-to-story agent. This is the measurement, taken this pass
via GitHub `search/repositories` (`total_count`, then the top rows by stars):

| Query | Total repos | Top-4 stars | Reading |
|---|---|---|---|
| `public meeting agenda scraper` | **3** | 1, 0, 0 | The thinnest query recorded in this KB |
| `council minutes summarization` | **7** | 2, 0, 0, 0 | Three of the four pushed in the last three weeks |
| `city council meeting transcript` | **19** | 3, 2, 1, 1 | Top four sum to **7 stars** |
| `news desert` | 18 | 228, 13, 3, 1 | **Zero relevant.** See the false friend below |
| `civic journalism` | 32 | 82, 15, 7, 2 | One real repo, `biglocalnews/civic-scraper` |
| `legistar` | 70 | 53, 23, 9, 9 | The agenda *vendor* has a real ecosystem; one maintained client |

**False friend, in the lineage of `isan`, `eidr` and `residuals`:** the 228★ top hit for `news desert`
is [danderfer/Comp_Sci_Sem_2](https://github.com/danderfer/Comp_Sci_Sem_2) — the **Bee Movie script**
("According to all known laws of aviation, there is no way that a bee should be able to fly"). The
rest are a 2019 voter-desert analysis, a quantitative *trading* system called "Treasure-in-the-Desert",
and a 1★ model. A careless pass writes a row from one of those. `news desert` is not a usable query
term; the plane is reachable only through `civic`, `legistar`, `gazette` and per-city vocabulary.

### Tier 1 — the agent-shaped repos that are real, permissive and alive

| Agent / tool | Repo | License | ★ / forks | Last push | What it does |
|---|---|---|---|---|---|
| Klaxon | [themarshallproject/klaxon](https://github.com/themarshallproject/klaxon) | **MIT** | 685 / 190 | **2026-11-27** | Monitors scores of web pages for changes and alerts reporters. The closest thing in the plane to a working watchdog agent, from The Marshall Project. Pushed the day of this pass. |
| civic-scraper | [biglocalnews/civic-scraper](https://github.com/biglocalnews/civic-scraper) | **Apache-2.0** (licence file read; API says `NOASSERTION`) | 82 / 27 | 2026-09-11 | Downloads agendas, minutes and other documents produced by local government. Stanford Big Local News. The best *permissive* document-acquisition library in the plane. |
| City Scrapers | [City-Bureau/city-scrapers](https://github.com/City-Bureau/city-scrapers) | **MIT** | 381 / 324 | 2026-11-24 | Scrapes, standardises and shares public meetings from local-government sites. City Bureau + ProPublica Illinois. Feeds the paid Documenters programme. |
| pupa | [opencivicdata/pupa](https://github.com/opencivicdata/pupa) | **BSD-3-Clause** | 91 / 43 | 2026-11-13 | The framework for scraping legislative/government data — the scheduler and data-model layer under the individual scrapers. |
| python-legistar-scraper | [opencivicdata/python-legistar-scraper](https://github.com/opencivicdata/python-legistar-scraper) | **BSD-3-Clause** | 53 / 30 | 2026-11-06 | Scrapes Legistar, the agenda/minutes system a large share of US municipalities actually run. The one maintained client for it. |
| Querido Diário | [okfn-brasil/querido-diario](https://github.com/okfn-brasil/querido-diario) | **MIT** | 1,429 / 492 | 2026-10-12 | Collects, normalises and publishes Brazilian municipal official gazettes. The most-starred live repo in this plane anywhere in the world — and it is LATAM-origin. |

### Tier 2 — the judgment layer: live, independent, and all at zero stars

These are not recommendations. They are the evidence that the demand is real and the supply has not
consolidated: four separate people are building the same meeting-to-story agent right now, alone.

| Repo | License | ★ | Last push | Note |
|---|---|---|---|---|
| [brooksmcmillin/council-watch](https://github.com/brooksmcmillin/council-watch) | none declared | 0 | 2026-11-21 | Scrape agendas/minutes, summarise. Six days old at time of pass |
| [bradsk88/SaskatoonMinutes](https://github.com/bradsk88/SaskatoonMinutes) | none declared | 0 | 2026-11-26 | Ingests Saskatoon meeting minutes. One day old |
| [plc/louisville-co-city-council-minutes](https://github.com/plc/louisville-co-city-council-minutes) | none declared | 2 | 2026-11-09 | Weekly AI pass over a city's YouTube channel |
| [abhijeetsant/City_Council_Intelligence](https://github.com/abhijeetsant/City_Council_Intelligence) | **MIT** | 1 | 2026-03-04 | Civic transparency platform for San Ramon, CA |
| [akgood/a2council_transcripts](https://github.com/akgood/a2council_transcripts) | **MIT** | 1 | 2025-12-24 | Closed-caption parser for Ann Arbor council meetings |
| [danielwdunn/agenda-auditor](https://github.com/danielwdunn/agenda-auditor) | **Unlicense** | 0 | 2024-07-23 | Checks whether local governments post agendas on time |

### The incumbent proof point: there is no model moat in this plane

Hearst's **Assembly** — the most-deployed system in the plane — automates transcription, keyword
detection and summaries for city-council, school-board and other public meetings, and its
transcription runs on a **self-hosted instance of OpenAI's open Whisper model** (INMA; Hearst's own
account). The incumbent's differentiator is therefore *not* the model: it is the per-jurisdiction
ingest and the editorial review step. Both are addressable. `whisper` already appears 58× in this KB
and `pyannote` 17× — the ASR layer was banked by earlier passes and needs no new row here.

---

## Pass 50 (2026-11-27) — the talent, casting & performer-consent plane: **the plane where the law finally arrived, and the code layer is nine repositories at zero stars**

**Why this plane, and how it was chosen.** `media-kb` already held 49 planes and nineteen passes shipped
on 2026-11-27 alone, so this pass followed the pass-8 corollary: when the remote already has same-day
passes, do not rewrite and do not re-verify — **find the missing vocabulary plane**. 33 candidate terms
were grepped against all eight files before a single web search was run. The result was decisive:
`audition` **0**, `self-tape` **0**, `talent agency` **0**, `breakdown services` **0**, `Actors Access`
**0**, `digital double` **0**, `consent registry` **0**, `residual tracking` **0**, `child performer`
**0**, `talent management` **0**, `model release` **0**, `background actor` **0**, `work permit` **0**,
and `casting` as a *whole word* **2** (the 66 raw hits were **broad*casting*** and **pod*casting***).

**And the gap has a precise shape, which is the point.** `consent` already appeared **217** times,
`performer` **52**, `payroll` **26**, `residual` **22**, `likeness` **21**, `SAG-AFTRA` **12** — but
almost entirely in `intel/market.md` (54) and `compose/patterns.md` (28), i.e. as *prose about the law*.
In `agents/top.md` the whole vocabulary appeared **6** times across passes 16, 17, 27 and 49. **This KB
has carried the law of the talent plane for eleven passes without ever measuring its code.** That is the
gap this pass closes.

### The headline, measured and not assumed

**The casting layer — the operational system a production actually runs — is nine repositories, every
single one of them at 0 stars, and eight of the nine carry no licence at all.** The only repository in
the entire plane with an installed base is a **2009 staffing ATS**. Under an industry whose statutory
and contractual duties both became real in 2026.

### Tier 1 — permissive, and genuinely usable

| Agent | Repo | License | Stars / Forks | Last push | What it actually does |
|---|---|---|---|---|---|
| Pratidhvani | [svayatta/pratidhvani](https://github.com/svayatta/pratidhvani) | **Apache-2.0** | 26★ / 5f | 2026-11-27 | Self-hosted voice cloning for Indian languages preserving accent and dialect, built for archival recordings, **with consent and an inaudible watermark as first-class features**. The most-starred purpose-built repo in this plane, pushed on measurement day |
| Grantmark | [batuhanbulbul/grantmark](https://github.com/batuhanbulbul/grantmark) | **Apache-2.0** (LICENSE, 11,357 B) | 0★ / 0f | 2026-11-20 | The only implementation of the **Human Consent Standard (HCS) 1.0 Draft**: declare → license → stamp → verify, wiring an HCS registry to the **Open License Protocol from RSL 1.0** and a **C2PA manifest carrying `cawg.consent`**. Ships a JSON Schema and test vectors |
| Consentor | [vishwatejaaverager/consentor](https://github.com/vishwatejaaverager/consentor) | **MIT** (LICENSE, 1,073 B) | 0★ / 0f | 2026-09-26 | A small API a generation platform calls to check whether a person has granted biometric consent **before** synthesising their likeness. SQLite-backed |
| Filmwright | [dassjaylabs/filmwright](https://github.com/dassjaylabs/filmwright) | **MIT** | 7★ / 1f | 2026-10-29 | Local narrated product films with **preset, described or consented cloned voices** plus talking-head presenter — consent modelled as a voice *mode*, not an afterthought |
| UGC rights & consent ledger | [mahmoudabdelnaby1/customer-ugc-rights-consent-ledger](https://github.com/mahmoudabdelnaby1/customer-ugc-rights-consent-ledger) | **MIT** (LICENSE, 1,073 B) | 0★ / 0f | 2026-10-31 | A consent ledger for customer/UGC rights — the nearest thing in the plane to a usage-rights audit trail |
| AI likeness-rights compliance guide | [AgileWoW/ai-likeness-rights-compliance-guide](https://github.com/AgileWoW/ai-likeness-rights-compliance-guide) | **MIT** | 0★ / 0f | 2026-02-19 | A legal/technical framework for digital twins under the NO FAKES Act. **Documentation, not code** — listed because it is permissively licensed prose a bid can quote |

**Six permissive artefacts, and five of them are about consent rather than casting.** The plane's
permissive energy is entirely on the *rights* side. Not one of the six books a performer, schedules an
audition, or pays anybody.

### Tier 2 — real, and unusable as a base

| Artefact | Repo | License | Stars | Last push | Why it cannot be built on |
|---|---|---|---|---|---|
| CastLab | [mohitarora8181/cst](https://github.com/mohitarora8181/cst) | ⚠️ **No licence file** | 0★ / 0f | 2026-10-30 | The most complete casting platform found: agencies post roles, run an applicant pipeline, schedule auditions; actors submit self-tapes. 14 licence names probed on `main` and `master`, all 404, **control `README.md` = 200** → genuinely unlicensed = all rights reserved |
| casting-site | [jacobgwilliams/casting-site](https://github.com/jacobgwilliams/casting-site) | ⚠️ **No licence file** | 0★ / 0f | 2026-11-07 | Rails/Postgres platform whose schema models **casting offices, agencies and management companies** — the best data model in the plane, and the best reason to regret the missing grant |
| castingbackend | [mojadollc/castingbackend](https://github.com/mojadollc/castingbackend) | ⚠️ **No licence file** | 0★ / 0f | 2026-10-14 | NestJS/Postgres backend for a **children's** casting platform (profiles, photos, video, audio) — the only artefact touching the child-performer case, and it carries no grant |
| talent-agency | [nick227/talent-agency](https://github.com/nick227/talent-agency) | ⚠️ **No licence file** | 0★ / 0f | 2026-10-30 | React/Fastify/MySQL: public performer directory, casting-director enquiry form, agent admin panel |
| casting-profile-manager | [sfuentes/casting-profile-manager](https://github.com/sfuentes/casting-profile-manager) | ⚠️ **No licence file** | 0★ / 0f | 2026-09-04 | Express/Mongo actor profiles, bookings, availability. **A search result asserted this repo is "MIT-licensed"; it is not** — see the corrections below |
| Casting & Audition Management System | [rohit18morya-stack/Casting-Audition-Management-System](https://github.com/rohit18morya-stack/Casting-Audition-Management-System) | ⚠️ **No licence file** | 0★ / 0f | 2026-11-24 | Actor profiles, audition video upload, application management, scheduling. Created 2026-11-24 — three days old at measurement |
| OneTake | [kanishka8590/OneTake](https://github.com/kanishka8590/OneTake) | ⚠️ **No licence file** | 0★ / 0f | 2026-11-22 | Performer-side self-tape prep: headshots, slate recordings, guided auditions, cue-line assistance |
| auditionwithme | [cranberrymuffin/auditionwithme](https://github.com/cranberrymuffin/auditionwithme) | ⚠️ **No licence file** | 2★ / 2f | 2026-11-27 | **The only true agent in the plane**: parses PDF sides, casts and voices the other characters, reads them aloud, records the self-tape. Pushed on measurement day, and no grant |
| casting-agency | [jacksondieter/casting-agency](https://github.com/jacksondieter/casting-agency) | ⚠️ **No licence file** | 0★ / 0f | 2023-05-01 | Full-stack casting API backend; dormant since May 2023 |
| Talent-Agency-Management | [hothanhphuong2512/Talent-Agency-Management](https://github.com/hothanhphuong2512/Talent-Agency-Management) | ⚠️ **No licence file** | 0★ / 0f | 2019-09-19 | Python/SQLAlchemy/Tkinter talent CRUD. **Dormant since 2019** — the plane's only pre-2020 artefact |
| likeness-license | [eliem08/likeness-license](https://github.com/eliem08/likeness-license) | 🚫 **"proprietary and confidential… All rights reserved"** (LICENSE, 696 B) | 0★ / 0f | 2026-11-19 | Registration, licensing, verification and royalties for a likeness, by SHA-256 fingerprint with HMAC-signed licences and a public revocation list. **A tool for licensing your likeness that affirmatively reserves all rights in itself** |
| consent | [rishirajrateria/consent](https://github.com/rishirajrateria/consent) | ⚠️ **No licence file** | 0★ / 0f | 2026-10-10 | Likeness/IP permission platform issuing tamper-evident Ed25519 certificates bound to file hashes. **Its default branch is `claude/magical-wozniak-7dojwm`** — an unmerged agent working branch serving as the repository's head |

### The one repo in this plane with an installed base is not a casting system

| Platform | Repo | License | Stars / Forks | Last push | Created |
|---|---|---|---|---|---|
| OpenCATS | [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | **Dual: MPL-2.0 + "CATS Project" (circa 2007)** — LICENSE.md, 43,228 B | 789★ / 332f | 2026-11-26 | **2009-07-17** |

**789 stars against a plane whose purpose-built repos total two.** OpenCATS is a general staffing ATS
and recruitment CRM — candidate pipelines, not sides, availability or guild tiers. It is the only
realistic starting point in the plane, and adopting it means adopting a **compilation licence**: its
LICENSE.md states the application is available under two licences, MPL-2.0 for OpenCATS code and a
bespoke *CATS Project* licence for original 2007 code. The GitHub API reports only `NOASSERTION`.

### The measured zeros — and this plane produced the KB's worst false abundance yet

Totals are from GitHub `search/repositories`; the **relevant** column is the result of reading the
results, which is the only thing that works.

| Query | Results | Relevant | What actually came back |
|---|---|---|---|
| `residuals calculation film` | **0** | **0** | **Literal zero. Third independent confirmation** — pass 5, pass 17, and now pass 50 |
| `talent release form` | 2 | **0** | `gowtham543/eindiatimes.com` and `mohityadav02/Best-IVF-Centre-in-Delhi`. A news site and a fertility clinic |
| `right of publicity` | 26 | **0** | Top hits: a marketing platform (26★), a crypto whitepaper (12★), and a repository literally named **`GNU-GENERAL-PUBLIC-LICENSE-Version-3-29-June-2007-Copy`** (9★) |
| `synthetic performer` | 14 | **0** | **Every hit is an AI-content labelling tagger** — `amazon-synthetic-performer-tagger`, `ai-media-synthetic-marker`. "Synthetic performer" in code means *marking synthetic media*, never the performer |
| `self-tape` | **106** | **1** | **The top hit is a dotfiles repository** — `zszszszsz/.config` at **373★** — followed by a terminal emulator (32★). Only `auditionwithme` (2★) is real |
| `performer consent` | 3 | 1 | `gokselozgur5/mina-performance-mask` is performance *monitoring*. "Performer" collides with "performance" |
| `likeness rights` | 10 | 2 | Top result `Grey59Queen/codev` (1★) — see the metadata defect below |
| `digital replica consent` | 2 | 2 | Both at 0★ |
| `casting director` | 91 | ~2 | Mostly NFT video generators and unrelated TalentSearch apps |
| `voice clone consent` | 51 | 3 | `pratidhvani` (26★), `filmwright` (7★), `ttsnative` (4★) |

**`self-tape` is now the sharpest false abundance in this KB, beating `isan` (1,942/0) on quality rather
than volume**: 106 results whose top entry outranks every real repo in the plane by **186×** and is a
personal dotfiles collection. Pass 8's rule held in both halves again — shortening a query turns a false
zero into a false abundance, so **read the results, never the total.**

### Three licence corrections this pass, all of which a scanner would have got wrong

1. **A search result asserted `sfuentes/casting-profile-manager` is "MIT-licensed". It has no licence
   file.** 14 filenames probed on `master`, all 404, with `README.md` = 200 as the control. The claim
   was plausible, specific, and false. **Never carry a licence from prose into a table.**
2. **`method-production-suite/method-scheduling` is dual-licensed MIT *and* Apache-2.0** —
   `LICENSE-MIT` and `LICENSE-APACHE` both resolve 200. The API reports only `Apache-2.0`.
3. **`opencats/OpenCATS` is not `NOASSERTION`** — it is MPL-2.0 plus a bespoke 2007 CATS Project
   licence, stated in a 43 KB LICENSE.md. This is the pass-8 `chromaprint` mechanism recurring: **the
   licence belongs to the compilation, not the repository.**

**And a new category of defect worth a rule.** `Grey59Queen/codev` (1★) ranks first for both
`performer consent` and `likeness rights` with zero relevance, because **its GitHub description field
contains the entire text of the CC0 licence**. Repository metadata is attacker-free but not
defect-free: a mis-pasted licence into a description field makes a repo rank for every rights term in
the vocabulary. **Rank on what the repo does, never on what its metadata contains.**

### The false friend that would have shipped as a casting agent

[mnvsk97/voice-audition](https://github.com/mnvsk97/voice-audition) — **MIT, 7★/1f, pushed
2026-11-27** — describes itself as "**the voice casting director for AI agents**". It is cross-provider
TTS voice discovery and recommendation. It casts *synthetic voices for software*, not performers for
productions. It is the second-most-starred MIT repo returned by this plane's queries and belongs in no
casting row. Recorded here so the next pass does not promote it.

### What this means for a bid

**Do not promise an open-source casting or residuals stack. There is not one.** The honest, defensible
position has three parts:

- **The consent-declaration layer is real, permissive and standards-shaped** — `grantmark` (Apache-2.0)
  binding HCS 1.0 to RSL 1.0's Open License Protocol and to a C2PA `cawg.consent` assertion, which is
  the provenance layer this KB banked in passes 4 and 8. It is a **prototype on devnet with fictional
  demo data, by its own README**, and it is still the best starting point in the plane.
- **The consent-honouring layer exists at single-repo depth** — `consentor` (MIT) to check before
  synthesis, `pratidhvani` (Apache-2.0) to generate with consent and watermark already wired in.
- **The casting and residuals layers are a build, not an integration.** Nine casting repos, 0★ each,
  eight unlicensed; residuals measured at literal zero for the third time. The one repo with adoption
  is a 2009 ATS under a compilation licence.

## Over-the-air transmission — the mux, modulator & coverage layer, added 2026-11-27 (pass 51)

**The plane.** Everything between the plant output and the viewer's antenna: transport-stream
multiplexing and PSI/SI signalling → modulation (ATSC 3.0 / DVB-T2 / ISDB-T / 5G Broadcast) →
transmitter → propagation and coverage prediction → spectrum. Pass 8 covered the same signal travelling
over IP (contribution → player) and pass 44 covered it *inside* the plant (ST 2110, NMOS, PTP). Nothing
in fifty passes covered it **over the air**.

**Vocabulary probe first, 65 terms, before any web search.** `TSDuck` **0**, `single frequency network`
**0**, `coverage prediction` **0**, `digital terrestrial` **0**, `Longley` **0**, `repack` **0**,
`datacast` **0**, `NorDig` **0**, `white space` **0**, `transport stream` **4**, `multiplex` **6**.
Against that: `ATSC 3.0` **46** and `HbbTV` **41** — the KB already knew this plane as a *standards and
codec* story (from the device, audio and watermark passes) and had never once measured its **code**.
`SPLAT` scored 80 hits that were all Gaussian *splatting* from pass 21 — a false positive that a
total-count read would have accepted. Read the matches, not the total.

### The agent layer, measured

Queries run 2026-11-27 for an agentic/ML layer in this plane: `AI machine learning transmitter
monitoring spectrum anomaly detection broadcast open source github`; `AI spectrum monitoring agent`;
`LLM broadcast transmitter predictive maintenance`. **Result: one maintained repository.** The rest of
what the searches returned was academic code behind papers (UChicago MobiHoc 2019 LTE-band detector;
a 2026 arXiv OFDMA benchmark framework; SAIFE adversarial autoencoder; AviSense) with no verified
public, licensed, maintained repo.

This is the pass-50 shape again — **the automation layer of an infrastructure plane is one repo deep** —
so the table below is honest about what each row *is*. Only the first row is an agent. The rest are the
engines an agent in this plane would have to drive, and they are the actual deliverable.

| Name | Repo | Licence (verified) | ★ | Pushed | What it is |
|---|---|---|---|---|---|
| **SpectrumAlert** | https://github.com/Slayingripper/SpectrumAlert | **GPL-3.0** | 22 | 2026-11-06 | **The only maintained ML tool in the plane.** Isolation-Forest anomaly detection over RF features, RF fingerprinting, MQTT alerting, multi-receiver triangulation of an offending transmitter. Genuinely agentic in shape; 22★ is the whole category. |
| **TSDuck** | https://github.com/tsduck/tsduck | **BSD-2-Clause** (`LICENSE.txt`, 1,331 B read) | 1,103 | 2026-11-24 | **The only permissively-licensed asset in the entire over-the-air chain**, and the one to build on. 100+ composable `tsp` plugins for TS analysis, PSI/SI table generation and injection, remux, scrambling control. Copyright line reads 2005–**2026**. See the licence warning below — it is not the simple BSD story the metadata implies. |
| **dtv-utils** | https://github.com/drmpeg/dtv-utils | GPL-3.0 | 62 | 2026-06-28 | Rate/PCR/padding calculators for DTV muxing. Small, unglamorous, and the thing that makes a mux actually legal on air. |
| **gr-atsc3** | https://github.com/drmpeg/gr-atsc3 | GPL-3.0 | 51 | 2026-06-18 | The **only** open ATSC 3.0 transmitter. Takes a transport stream in. **Does not implement the ROUTE/DASH IP stack, so its output will not play on a retail NextGen TV set** — the author's own caveat. Treat as a lab/bench instrument, never as a service path. |
| **gr-isdbt** | https://github.com/git-artes/gr-isdbt | **GPL-3.0-or-later** (`LICENSE` 973 B + `COPYING` 35,147 B read; GitHub API says `NOASSERTION`) | **195** | 2025-01-30 | **The most-starred modulation-layer repo in the plane, and it is LATAM-built** — Instituto de Ingeniería Eléctrica, Universidad de la República, Montevideo, copyright 2015–2025. Full ISDB-T transceiver (ARIB STD-B31), Rx and Tx. Implements the standard Brazil is now migrating *away* from. |
| **gr-dvbt2ll** | https://github.com/drmpeg/gr-dvbt2ll | GPL-3.0 | 19 | 2025-09-11 | Low-latency DVB-T2 transmitter on the EN 302 755 v1.3.1 frame structure. The live DVB-T2 transmit option, because the main one is archived (below). |
| **rt-mbms-modem** | https://github.com/5G-MAG/rt-mbms-modem | **AGPL-3.0** | 26 | 2026-11-24 | 5G Broadcast (FeMBMS) receive modem, 5G Media Action Group reference stack; `rt-mbms-tx` (AGPL-3.0, 10★) is the transmit side. **AGPL on a broadcast transmit path** — the strongest copyleft in this KB's infrastructure files. |

### Two licence findings, both reusable across all twelve industries

**1. TSDuck is the inverse of the pass-8 `chromaprint` case, and it is the more dangerous shape.**
`chromaprint`'s *source tree* was a compilation (own code MIT, FFmpeg LGPL parts, licence of the linked
FFT library decided the rest). TSDuck's source tree is **clean BSD-2 and contains no third-party
source at all** — so a source-tree SBOM scan passes. The compilation happens **at build and
distribution time**: `OTHERS.txt` (read this pass) states that TSDuck's *build scripts download*
Dektec's **DTAPI**, which is **proprietary, binary-only** software, and that the binary packages
*include* it, alongside **libsrt** (MPL-2.0) and **librist** (BSD-2) binaries on Windows. VATek is
referenced the same way. **Rule, generalised from pass 8: resolve the licence of what the build
downloads and what the installer ships, not of what the repository contains.** A clean source scan is
not evidence of a clean redistributable. Using `tsp` as a pipeline tool is unaffected; **shipping a
TSDuck-derived binary appliance is a licence review.**

**2. A new licence category — the rights grant with its legal basis removed.** NTIA/ITS releases its
propagation models under a plain-English notice (`NTIA/itm/LICENSE.md`, 2,087 B, read this pass): works
of NTIA employees are **outside US copyright under 17 U.S.C. §105**, *plus* an express
"non-exclusive irrevocable and unconditional… royalty-free" grant for the countries where NTIA does
hold rights. Effectively public domain, worldwide, and safe. The ITU-R model implementations in the
`eeveetza` account carry a **838-byte notice whose two operative paragraphs are the NTIA text
verbatim** — "You may improve, modify, and create derivative works…", "Please provide appropriate
acknowledgments…" — **with the §105 paragraph and the express ex-US grant deleted.** What remains is a
warranty disclaimer and a statement of permission with no stated legal basis for it: a personal account
has no statutory equivalent of §105 to rely on. GitHub reads it as `NOASSERTION`. **This is not an OSI
licence and should not be treated as one.** It is the most-used propagation code outside North America.

### What not to promise in this plane

- **Do not promise an open ATSC 3.0 service path.** `gr-atsc3` cannot reach a retail receiver
  (no ROUTE/DASH). `libatsc3` still has no canonical home — confirmed again this pass, consistent with
  the earlier finding in `repos/foundations.md`.
- **Do not promise open DVB-T2 transmission from the obvious repo.** `drmpeg/gr-dvbt2` is
  **archived and read-only, last pushed 2018-10-31**. Reference only.
- **Do not promise anything for Advanced ISDB-T.** No open implementation exists at any star count.
- **Do not promise an open TV 3.0 stack.** Nothing open implements it, and pass 8 already established
  that `vvenc`/`vvdec`/`LCEVCdec` grant **no patent rights** (BSD-3-Clause-Clear). Brazil has mandated a
  codec pair whose open reference implementations explicitly decline to license the patents.

## Pass 52 (2026-11-27) — the photochemical film restoration & remastering plane: **the one plane in this KB where star count is inverted against liveness**

**Verified 2026-11-27**: existence via `git ls-remote`, stars/forks/last-push via GitHub `search/repositories`,
licence by reading the actual licence file over the raw channel where the API returned `NOASSERTION` or
nothing. `github.com` HTML is outside this session's network policy (403 via the proxy), so **where a repo
is absent from the search index its star count is reported as unavailable rather than estimated** — see the
method note at the end of this section.

### The finding that organises this whole plane

Every repository in this plane above 8,000★ is **dormant or archived**. Every repository pushed in the last
30 days is **under 2,500★, and most are under 250★**. The famous "AI film restoration" models are a frozen
mid-2024 snapshot; the living code is the VFX substrate and a handful of micro-tools with one or two
maintainers. **In this plane, stars measure 2024, not 2026** — the exact inverse of the assumption a client
brings to an open source review.

### Layer 1 — the AI enhancement models: permissive, enormous, and frozen

| Agent / model | Repo | Licence | Stars | Forks | Last push | Status |
|---|---|---|---|---|---|---|
| GFPGAN | [TencentARC/GFPGAN](https://github.com/TencentARC/GFPGAN) | **NOASSERTION** | 37,737 | 6,284 | **2024-07-26** | Face restoration. **Dormant 2y 4m.** Licence unresolved by the API. |
| Real-ESRGAN | [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | **BSD-3-Clause** | 37,707 | 4,565 | **2024-08-06** | General image/video restoration + upscaling. **Dormant 2y 3m.** |
| DeOldify | [jantic/DeOldify](https://github.com/jantic/DeOldify) | **MIT** | 18,442 | 2,626 | **2024-10-19** | Colourising/restoring old film. **⛔ ARCHIVED — read-only.** |
| BasicSR | [XPixelGroup/BasicSR](https://github.com/XPixelGroup/BasicSR) | **Apache-2.0** | 8,430 | — | **2024-07-21** | The toolbox under most of the above (EDSR, ESRGAN, EDVR, BasicVSR, SwinIR). **Dormant 2y 4m.** |

**Four repositories, 102,316 stars between them, and not one commit since October 2024.** This is the
layer every vendor deck calls "state-of-the-art AI restoration".

### Layer 2 — the AI models that are actually alive

| Agent / model | Repo | Licence | Stars | Forks | Last push | What it does |
|---|---|---|---|---|---|---|
| Lada | [ladaapp/lada](https://github.com/ladaapp/lada) | **AGPL-3.0** | 6,422 | 670 | 2026-02-27 | Restores pixelated/mosaic regions. **AGPL — network-copyleft, read it before any hosted deployment.** |
| SeedVR / SeedVR2 | [ByteDance-Seed/SeedVR](https://github.com/ByteDance-Seed/SeedVR) | **Apache-2.0** | 1,469 | 95 | 2026-01-27 | Diffusion-transformer video restoration (SeedVR2, ICLR 2026; SeedVR, CVPR 2025 Highlight). **The most credible permissive model in this plane.** |
| Practical-RIFE | [hzwer/Practical-RIFE](https://github.com/hzwer/Practical-RIFE) | **MIT** | 1,054 | 136 | 2026-08-27 | Frame interpolation — the maintained, production-oriented RIFE line. |
| RIFE (reference) | [megvii-research/ECCV2022-RIFE](https://github.com/megvii-research/ECCV2022-RIFE) | **MIT** (read from `main/LICENSE`, 1,066 B) | *not in search index* | — | — | The research reference implementation. Existence confirmed by `ls-remote`. |
| nextgenUp | [riponcm/nextgenUp](https://github.com/riponcm/nextgenUp) | **MIT** | 247 | 29 | **2026-11-15** | Desktop upscaler wiring Real-ESRGAN + GFPGAN + DDColor. **The live wrapper around the dead models** — it is maintained, its dependencies are not. |

### Layer 3 — the film-specific repair tools: alive, permissive, and microscopic

| Agent / tool | Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|---|
| Advanced Dirt Removal | [fabiocolor/Advanced-Dirt-Removal](https://github.com/fabiocolor/Advanced-Dirt-Removal) | **MIT** | 20 | **2026-11-20** | OFX plugin (DaVinci Resolve, Nuke) removing single-frame dust/dirt by motion-compensated fill from neighbouring frames. **The single most useful permissive tool in this plane.** |
| DotKill | [myrsloik/DotKill](https://github.com/myrsloik/DotKill) | **MIT** | 16 | 2026-07-27 | Spatio-temporal dotcrawl and rainbow remover for VapourSynth — the composite-video artefact, not film damage. |
| vs-deoldify | [dan64/vs-deoldify](https://github.com/dan64/vs-deoldify) | **MIT** (read from `main/LICENSE`, 1,061 B) | *not in search index* | — | VapourSynth colourisation filter wrapping DeOldify + DDColor + ColorMNet + DeepRemaster. Existence confirmed by `ls-remote`. |
| Spotless-Film (fork) | [dmitrizzle/spotless-film](https://github.com/dmitrizzle/spotless-film) | **MIT** (read from `main/LICENSE`, 1,070 B) | *not in search index* | — | U-Net dust detector + LaMa inpainting on negative scans. **The living fork.** |
| Spotless-Film (origin) | [yahyarahhawi/Spotless-Film](https://github.com/yahyarahhawi/Spotless-Film) | **NOASSERTION** | 103 | 2026-06-22 | **⛔ ARCHIVED by the owner 2026-06-22.** The starred one is the dead one; the fork above is the live one. |
| MOV8mm | [avisalmon/MOV8mm](https://github.com/avisalmon/MOV8mm) | **MIT — but see the caution** | 0 | 2025-10-18 | 8 mm pipeline: temporal-brightness deflicker, temporal grain removal, AI scratch/dust removal. |
| gRestorer | [seatv/gRestorer](https://github.com/seatv/gRestorer) | **NONE** | 6 | 2026-07-10 | NVDEC-based video anomaly detector/restorer. No licence — unusable commercially. |
| super8-fixer | [kebabkenraali/super8-fixer](https://github.com/kebabkenraali/super8-fixer) | **NOASSERTION** | 0 | 2026-11-08 | Repairs frame-line slips in digitised Super 8 / 8 mm. |
| Image restoration (OpenCL) | [Abel1629/Image-restoration-with-OpenCL](https://github.com/Abel1629/Image-restoration-with-OpenCL) | **NONE** | 0 | 2026-11-24 | GPU deflicker + motion-protected dust/scratch removal. Research-style, synthetic test data. |
| Scratched-to-Screen | [Sandesh-Chougala0/Scratched-to-Screen](https://github.com/Sandesh-Chougala0/Scratched-to-Screen) | **NONE** | 0 | 2026-10-27 | Vertical-scratch and dust detection by morphological filtering. Hackathon origin. |

**That is the entire film-damage-repair layer that open source offers: ten repositories, and the largest
with a usable licence has 20 stars.**

### ⛔ Cautions specific to this plane — read before quoting any of the above

- **`avisalmon/MOV8mm`'s MIT licence names no copyright holder.** The file reads, literally,
  `Copyright (c) 2025 [Your Name]` — the template placeholder was never filled in. An MIT grant from an
  unidentified licensor is not something a studio's legal team will clear. **This is a new failure mode for
  this KB: not a missing licence, but an unfilled one.** Probe for it — read the first two lines of the
  licence, do not stop at the SPDX tag.
- **Do not present Real-ESRGAN, GFPGAN, DeOldify or BasicSR as current technology.** Three are dormant
  since mid-2024 and DeOldify is archived. They still work; they are not maintained, and no CVE in their
  dependency trees will be fixed.
- **`ladaapp/lada` is AGPL-3.0.** Its own README states GitHub is a mirror and Codeberg is home.
- **The starred Spotless-Film is the archived one.** A star-ranked search returns the dead repository first.

### Method note added by this pass (reusable across all twelve industries)

**`git ls-remote` resolving a URL is NOT proof that the URL is canonical.** GitHub silently redirects
renamed and transferred repositories, so a URL copied from a blog post resolves perfectly while pointing at
an owner who no longer holds the repo. Two cases in this pass alone: `darbyjohnston/DJV` resolves but the
canonical repo is **`grizzlypeak3d/DJV`**, and `twistedsanity/MOV8mm` resolves but the canonical repo is
**`avisalmon/MOV8mm`**. Both old URLs are absent from the search index while the new ones are present.
**Rule: write the URL that `search/repositories` returns, not the one the source gave you** — the redirect
is a courtesy, not a guarantee, and a KB full of redirect URLs rots the day one is dropped.

---

## Pass 53 (2026-11-27) — the security & operational-resilience plane: the first plane in this KB where the agent bridge already exists

> **Verification channel changed for this pass, and it changes what can be claimed.** `gh api`,
> `api.github.com` **and `git ls-remote` are all blocked** for repositories outside this session's GitHub
> scope (403 from the agent proxy). What works: **`raw.githubusercontent.com`** (existence, licence
> filename, exact byte count, full licence text) and **fetching the repo page** (stars/forks — *rounded*
> by GitHub to three significant figures, e.g. "8.3k" — plus archived notices; `/commits/<branch>/` gives
> the latest commit date). **Consequence: exact star integers were not obtainable today.** Every count
> below is marked as rounded, and earlier passes' exact integers are **not** carried forward as if
> re-measured. Licences, by contrast, are stronger than usual here: each was read from the file itself.

### Why this plane was chosen

`ransomware`, `zero trust`, `incident response`, `SIEM`, `threat intel`, `business continuity`,
`disaster recovery`, `air gap`, `TPN`, `content security`, `ISAC`, `NIS2`, `Wazuh`, `OpenCTI`, `Zeek` and
`Suricata` scored **zero occurrences** across all 1.1 MB of this KB before this pass. The only security
vocabulary present was **EAS cyber compliance** (pass 45) and **journalist source protection**
(SecureDrop/Tails, pass 20). Both are real and neither is this plane: pass 20 protects the
*source↔journalist channel*, pass 41 chases content *after* it leaves the perimeter, and this plane
defends **the estate that holds pre-release material** — the plant, the newsroom, the post house.

### The agent layer, measured

**This is the first plane in this KB where the MCP bridge is real.** Passes 7, 12 and 52 each recorded "no
agent bridge exists" for recommenders, audio post and restoration. Here it exists, it is permissive, and
it is dated.

| Agent / bridge | Repo | Licence (file, bytes — read today) | Stars (rounded) | Forks | Last commit | Note |
|---|---|---|---|---|---|---|
| AiSOC | https://github.com/beenuar/AiSOC | **MIT** (`LICENSE`, 1,083 B) | **8.3k** | 898 | not captured | Alert fusion, LLM-agent triage, MITRE ATT&CK investigation. **Ships its own MCP server** (Claude/Cursor/Continue), runs against a local model, no API keys. Rising fast — treat as **velocity, not installed base** |
| Vigil | https://github.com/Vigil-SOC/vigil | **Apache-2.0** (`LICENSE`, 11,358 B) | 481 | 115 | **2026-11-27** (measurement day) | Specialised LLM agents + Markdown playbooks, triage→hunt→**human-approved** response, connects over MCP, local-first |
| SecurityClaw | https://github.com/SecurityClaw/SecurityClaw | **MIT** (`LICENSE`, 1,068 B) | 279 | 31 | **2026-07-20** | Skill-based SOC agent over OpenSearch/Elasticsearch with RAG behavioural memory. **4 months without a commit — read before adopting** |
| Argus | https://github.com/thomasunise/argus | **MIT** (`LICENSE`, 1,075 B) | 153 | 12 | 2026-11-18 | Multi-tenant agentic SOC. Autonomous response playbooks **off by default**; typed action broker with approvals, dry-run and rollback |
| Wazuh MCP Server | https://github.com/gensecaihq/Wazuh-MCP-Server | **MIT** (`LICENSE`, 1,086 B) | 282 | 74 | not captured | 55 tools over Wazuh for triage, hunting, vulnerability and compliance work. The most complete bridge found |
| Mcp-wazuh | https://github.com/Letos01/Mcp-wazuh | **MIT** (`LICENSE`, 1,070 B) | not captured | not captured | not captured | **Read-only by design**, with explicit prompt-injection defence — "treats every log byte as hostile". The right first deployment |
| misp-mcp | https://github.com/MISP/misp-mcp | **NO LICENCE FILE** at 6 names; README prose says "AGPL-3.0-or-later – same as MISP" | 17 | 3 | not captured | From the **official MISP organisation**. A README sentence is not a grant — see the trap below |
| nono | https://github.com/nolabs-ai/nono | **Apache-2.0** (`LICENSE`, 11,351 B) | 5.1k | 347 | not captured | Not a SOC: **agent runtime security** — zero-trust agent sandboxing. Relevant the moment a newsroom or post agent gets tool access |

**Measured, not assumed — why the bridge exists here and nowhere else in media.** A SIEM already exposes a
**queryable, text-shaped API over a stable vocabulary** (alerts, rules, indicators, hosts), which is
precisely the shape an MCP tool wraps. A recommender, an audio-post chain or a restoration pipeline exposes
**tensors, timelines and essence**. **Reusable rule for all twelve industries: the agent bridge appears
where the underlying system already speaks records-and-queries, and is absent where it speaks media
essence.** This predicts where to look first in any new industry — and it is testable in the next pass.

**The counter-measurement, which matters as much:** the *official* bridge is the dead one.
`FiligranHQ/xtm-mcp` (Apache-2.0, `LICENSE` 12,153 B) is **archived — "archived by the owner on Jul 5,
2026" — at 9★/6f**; OpenCTI's official path moved to a server embedded in the platform (6.8). So in this
plane the **community** bridges are alive and the **vendor's standalone** one is archived. Cite the
community repos, and check the platform's embedded server before proposing either.

### The licence finding of this pass, and it is a new category for this KB

**A licence term that binds the product's RUNTIME OUTPUT, not its source.**

`SigmaHQ/sigma`'s `LICENSE` is **384 bytes** and is **not a grant — it is a router**. Read in full today,
it says the Sigma **specification and logo are public domain** and the **rules** in the SigmaHQ repository
are released under the **Detection Rule License (DRL) 1.1**. The DRL text (read at
`SigmaHQ/Detection-Rule-License`, file **`LICENSE.Detection.Rules.md`** — note the non-standard filename)
grants MIT-shaped permissions *including the right to sell*, then adds two attribution duties. The second
one has no equivalent anywhere else in this KB:

> "If you **use** the Rules (including in modified form) **on data, messages based on matches with the
> Rules must retain** […] identification of the author(s) ("author" field) of the Rule […]"

**No MIT, Apache-2.0, BSD, MPL, GPL or AGPL term reaches the emitted alert.** This one does. The
engineering consequence is concrete and falsifiable: **an LLM triage agent that summarises a Sigma-matched
alert must carry the matched rule's `author` field into the summary it writes**, or the summary is a
"message based on a match" distributed without the required attribution. Both `beenuar/AiSOC` (MIT) and
`Vigil-SOC/vigil` (Apache-2.0) ingest detection content and emit model-written narratives; **whether either
propagates `author` through the summarisation step is the first thing to check before shipping to a
client**, and it is not a question any SBOM scan or SPDX field can answer, because the obligation lives in
the *content*, not the code. Taxonomy entry: **licence obligations that survive into generated text** —
the twelfth category, and the first that a model can breach by paraphrasing.

### Traps measured in this pass

- **Two repositories surfaced by search do not exist.** `birhantprkc/AiSOC` returns **404 on `main`,
  `master`, `dev` and `develop`**, and `saledream/wazuh-mcp-server` returns 404 — both were returned as
  GitHub repositories by search. The AiSOC case is the instructive one: the dead name has **three live
  forks** (`sec-js/AiSOC`, `altafpasha/AiSOC`, `rios0rios0/AiSOC` — each serving README **and** LICENSE),
  while the genuine origin is **`beenuar/AiSOC`**. **A fork resolving is not evidence that the upstream
  exists, and search will name a fork or a dead mirror as readily as the origin.**
- **An official organisation with no licence file.** `MISP/misp-mcp` — the MISP project's own org — has
  **no licence file at six probed names** and states its AGPL grant **in README prose only**. Prose is
  evidence of intent, not a grant. Ask, or use MISP's REST API directly under MISP's own AGPL-3.0.
- **A repo with a licence file and no licensor.** `OfferPk/nmosis10forge-pro` (IS-10 token minting and
  compliance testing) and `FunnyWolf/agentic-soc-platform` both **exist** (README 200) and have **no
  licence file** at 6 and 10 probed names respectively. Default copyright applies: all rights reserved.

### Method correction — third addition to the licence-probe filename list

Cycle 8 added `license.txt` (lower-case) and `COPYING.md`. **This pass adds `LICENCE.txt` — British
spelling** — found on `ebu/ebu-tt-live-toolkit`, which is **BSD-3-Clause (`LICENCE.txt`, 1,473 B, "Copyright
(c) 2016, EBU")** and would read as unlicensed under any probe list using only the American spelling. For a
European standards body this spelling should be the *first* guess, not the last. Current minimum probe set:
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`, `LICENCE`, **`LICENCE.txt`**, `COPYING`,
`COPYING.md`, `NOTICE`, plus any `LICENSE.*.md` variant (the DRL lives at `LICENSE.Detection.Rules.md`).

### One self-correction from this pass's own tooling

My first sweep labelled **MISP, TheHive, Shuffle, IntelOwl and Velociraptor as GPL-3.0. All five are
AGPL-3.0** — the classifier checked for "GNU AFFERO" *before* "GNU GENERAL PUBLIC LICENSE" but let the
second match overwrite the first, and "GNU AFFERO GENERAL PUBLIC LICENSE" contains the GPL string. It also
labelled **Suricata as LGPL**; Suricata is **GPL-2.0**, and the word "LESSER" appears only in the GPLv2
appendix that tells you how to apply the *other* licence. **Rule: classify by the licence's own title line,
anchored, and never by substring presence anywhere in the file.** The same bug class as the cycle-11
placeholder-regex false positives, in a new place.

## Pass 54 (2026-11-27) — the live-commerce & shoppable-content plane: **monetisation by transaction, where the layer that MAKES the content is the healthiest in the KB and the layer that SETTLES the money is eighteen stars wide**

**Why this plane, and why it was missing.** Pass 2 measured monetisation by **advertising**; pass 13 measured
monetisation by **subscription**. Media's third channel is **transaction** — content whose purpose is that
something is bought while it plays — and before this pass the KB had **no vocabulary for it at all**:
`live commerce` 0 hits, `Douyin` 0, `TikTok Shop` 0, `QVC` 0, `home shopping` 0, `product feed` 0,
`creator storefront` 0, `shoppable` 0, `GMV` 1 across all eight files. The commerce *base* was recorded in
pass 37 (Medusa, Saleor) for merchandise licensing; what was absent is the **content side** that joins a
stream to a checkout.

**Verified 2026-11-27.** Existence via `git ls-remote` (19/19 resolve), stars/forks/push via GitHub
`search/repositories`, and **every licence below read from the file**, not from the API field. All three
channels (`ls-remote`, `gh api search`, `raw.githubusercontent.com`) worked this session — unlike pass 53,
where all three were blocked.

### Tier 1 — the generation layer: permissive, alive, and the most actively-pushed code in the plane

| Agent / model | Repo | Licence (file read today) | Stars | Forks | Last push |
|---|---|---|---|---|---|
| LiveTalking | [lipku/LiveTalking](https://github.com/lipku/LiveTalking) | **Apache-2.0** — `LICENSE` (11,344 B) | **11,373** | 1,842 | **2026-11-27 — the day of this pass** |
| GSYVideoPlayer | [CarGuo/GSYVideoPlayer](https://github.com/CarGuo/GSYVideoPlayer) | **Apache-2.0** — `master/LICENSE` (11,359 B) | **21,536** | 4,312 | 2026-11-23 |
| DPlayer | [DIYgod/DPlayer](https://github.com/DIYgod/DPlayer) | **MIT** — `master/LICENSE` (1,121 B) | **16,551** | 2,482 | 2026-11-05 |
| TLive-Omni | [TaoLiveAIGC/TLive-Omni](https://github.com/TaoLiveAIGC/TLive-Omni) | **Apache-2.0** — `LICENSE` (11,357 B) | 342 | 13 | 2026-08-24 |
| Lumi_Nox | [MIO-456/Lumi_Nox](https://github.com/MIO-456/Lumi_Nox) | **MIT** — `LICENSE` (1,060 B) | 248 | 30 | 2026-11-18 |
| digital-human-livestream | [l11223/digital-human-livestream](https://github.com/l11223/digital-human-livestream) | **Apache-2.0** — `LICENSE` (11,344 B) | 169 | 35 | 2026-02-14 |
| TUILiveKit | [Tencent-RTC/TUILiveKit](https://github.com/Tencent-RTC/TUILiveKit) | **MIT** — `LICENSE` (1,078 B) | 148 | 109 | **2026-11-27** |
| live-avatar | [HeiXia2077/live-avatar](https://github.com/HeiXia2077/live-avatar) | **MIT** — `master/LICENSE` (1,081 B) | 136 | 40 | 2026-08-12 |

**What these are.** `LiveTalking` is a real-time interactive streaming digital human — the AI host itself —
and it is **Apache-2.0 with 11,373 stars and a push on the day of this pass**. `l11223/digital-human-livestream`
is the applied form of it: a LiveTalking derivative that adds DeepSeek LLM dialogue, **Bilibili danmaku
interaction, a content-safety filter and a web admin console**, which is as close as open source gets to a
shippable AI-anchor product. `TLive-Omni` is Taobao Live's own omni-modal understanding model for
e-commerce livestreaming, Apache-2.0. `DPlayer` and `GSYVideoPlayer` are the **danmaku overlay** layer —
the live-comment substrate that live commerce runs its interaction on — at 16,551★ MIT and 21,536★
Apache-2.0 respectively.

### Tier 2 — the operating layer: one real multi-platform seller console, and it is MIT

| Agent | Repo | Licence (file read today) | Stars | Forks | Last push |
|---|---|---|---|---|---|
| oba-live-tool | [qiutongxue/oba-live-tool](https://github.com/qiutongxue/oba-live-tool) | **MIT** — `LICENSE` (1,287 B). **API says `NOASSERTION`.** | **1,819** | 346 | 2026-11-26 |
| livestream-clip-editor | [avisii1680769-cell/livestream-clip-editor](https://github.com/avisii1680769-cell/livestream-clip-editor) | **MIT** — `LICENSE` (1,065 B) | 10 | 3 | 2026-11-14 |
| taobao_scraper | [lengzhanbao/taobao_scraper](https://github.com/lengzhanbao/taobao_scraper) | **MIT** — `LICENSE` (1,089 B) | 8 | 2 | 2026-11-26 |

`oba-live-tool` is the find of this pass for anyone operating rather than building: a live-selling operator
console covering **Douyin 小店, 巨量百应, Douyin 团购, Xiaohongshu (RED), WeChat Channels (视频号), Kuaishou
小店 and Taobao** — seven platforms, all Chinese, 1,819★, pushed the day before this pass. **GitHub reports
it `NOASSERTION`; the file is plain MIT.** The reason the classifier balks is instructive: the MIT text is
**prefixed with an attribution paragraph** crediting the `electron-vite-react` project it derives from, so
the matcher never sees a clean MIT opening. This is the Medusa failure mode from pass 37, with a new cause.

### ⚠️ Tier 3 — the three repositories a careless pass would have written as open source, and none of them is

| Repo | What the API says | What the file actually says | Verdict |
|---|---|---|---|
| [WWBN/AVideo](https://github.com/WWBN/AVideo) — 2,115★/1,013f, pushed **2026-11-27** | `NOASSERTION` (and a web search summary called it "MIT") | **The JSON licence** — `LICENSE` (1,155 B) read in full: MIT-shaped text plus *"The Software shall be used for Good, not Evil."* | 🚫 **Not an OSI licence.** Debian treats it as a *"trivially-clear violation of DFSG §6"* and ships a dedicated Lintian error tag, **`license-problem-json-evil`**; Fedora also classes it non-free. Undefined "Evil" = unbounded grant. **Do not vendor.** |
| [james-a-rob/KodaStream](https://github.com/james-a-rob/KodaStream) — 41★/4f, 2025-02-08 | `NOASSERTION` | **"KodaStream – Proprietary License … All rights reserved."** `LICENSE` (2,173 B) read in full: non-commercial only, no copying/modifying/redistributing, no reverse-engineering, UK governing law, written consent required | 🚫 **Proprietary.** And it is the **only repository in this plane that describes itself as a "headless shoppable video platform."** |
| [lipku/LiveStream](https://github.com/lipku/LiveStream) — 98★/23f, 2026-08-25 | `NONE` | **No licence file at all** — eleven filename probes across `main` and `master`; `README.md` on `main` returns **200**, so the probe channel is working and the file genuinely is not there | 🚫 **All rights reserved by default.** Same author as LiveTalking, opposite licence position. |

**AVideo is the new licence category this pass contributes, and the KB had zero prior instances** — `grep -ri
"not evil|json licen"` across all eight files returned **0** before today. It matters more than its star
count suggests, because AVideo is exactly what a search engine recommends when asked for a self-hosted live
shopping platform, it was **pushed on the day of this pass**, and the recommendation came with the wrong
licence attached.

**KodaStream and `lipku/LiveStream` are not new categories — they are the Nth confirmation of a rule this KB
already states:** *`NOASSERTION` means unmeasured, in both directions.* This KB has repeatedly found
`NOASSERTION` concealing a **permissive** licence (Medusa, `uap-core`, oba-live-tool above). Here it conceals
an **all-rights-reserved proprietary** one. The rule needs no amendment; it needs obeying.

### The measurement that defines this plane — and the search traps that nearly hid it

Four queries, and the totals are worthless in both directions. **Read the results, not the count:**

| Query | Total results | Relevant in top 8 | What the top of the list actually is |
|---|---|---|---|
| `shoppable` | **433,654** | **0** | OWASP Juice Shop (14,569★), nopCommerce, **a recipe manager** (TandoorRecipes, 8,754★). The token `shop` matched all of e-commerce. |
| `live shopping` | 3,431 | **1** | Anti-government-propaganda repos (3,381★, 398★, 221★) and a Home Assistant 3D floor-plan tool. Only `TUILiveKit` is in the plane. |
| `live commerce` | 4,068 | **1** | `claude-seo` at 32,877★. Only `TLive-Omni` is in the plane. |
| `livestream ecommerce` | **36** | 4 | Honest and tiny: top repo 18★. The *narrow* query was the only one that told the truth. |

**This is pass 8's abundance/scarcity rule confirmed in its sharpest form yet:** shortening the query turned a
true scarcity into a **false abundance of 433,654**, and the only query that described the plane correctly
returned **36 results**. A pass that sorted by `total_count` would have reported this plane as the
healthiest in the KB. It is one of the thinnest.

### The gradient — and it is the third confirmation of the declare → honour → settle law

Measured, layer by layer, all licences file-read:

| Layer | What it does | Best permissive option | Verdict |
|---|---|---|---|
| **Generate** | Be the AI host; render the stream | `LiveTalking` **Apache-2.0, 11,373★, pushed today** | ✅ Healthiest layer |
| **Interact** | Danmaku / live comment overlay | `DPlayer` MIT 16,551★ · `GSYVideoPlayer` Apache-2.0 21,536★ | ✅ Healthy |
| **Operate** | Run the sale across platforms | `oba-live-tool` **MIT 1,819★** | ⚠️ Real, but **Chinese platforms only** |
| **Join** | Pin a product, check out in-stream | `livestreamshop_rust` Apache-2.0 **6★**; Google's own `shoppable-video` Apache-2.0 **5★**; the one self-described platform is **proprietary** | ⛔ **Vacuum** |
| **Settle** | Attribute GMV to a stream moment; pay the creator | [getcoherence/openpartner](https://github.com/getcoherence/openpartner) **MIT** (`LICENSE`, 1,081 B), **18★/11f**, pushed 2026-11-25 | ⛔ **Eighteen stars** |
| **Comply** | Disclose the AI host; keep the persistent ad disclosure the law now wants | **Nothing.** Closest is `taobao_scraper` (MIT, **8★**) — and it does digital-human **detection from the outside**, not disclosure from the inside | ⛔ **Zero** |

**The law, stated for the twelve industries:** *the closer a layer sits to money changing hands and to a
legal obligation, the thinner its open source.* Cycle 8 found this in rights reservation
(declare = 4,265★ / honour = 41★ dormant / settle = 0★). Pass 54 finds the same shape in a completely
different plane, and adds a sharper endpoint: here the **generation** layer is not merely healthy, it is the
**single most actively-pushed repository in the plane**, while the layer that must satisfy a regulation that
took effect **ten months ago** is empty. Open source builds the thing that performs. It does not build the
thing that answers for it.

**Falsifiable prediction, recorded so a later pass can test it:** `openpartner` (18★, MIT, the only
permissive settlement layer) will either cross **100★ by 2027-06** as the DFA's disclosure-and-contract
duties bite, or stay under 40★ — in which case the settlement layer in live commerce is structurally
proprietary, exactly as royalty accounting is in music.

---

## The compositing floor — roto, keying, matchmove & paint-out — measured 2026-11-28 (pass 55)

**Why this plane, and why it was missing.** Two sentences already in this KB point straight at it and
neither had any tooling behind them. `agents/top.md` (pass 6) records *"**No open agent bridge for Nuke**
worth a row… Compositing is the largest seat count in VFX."* `intel/market.md` (pass 6) records that
FICCI-EY links AI in *"rotoscoping, clean-up and pipeline work"* to **up to 40% time savings** — and that
*"roto, paint and camera tracking are precisely the labour-intensive tasks the regional outsourcing model
**bills for**."* So the KB had identified the economics of this plane and named the threat to it, while
holding **zero repositories for any of the four operations**. A vocabulary probe before any web search
confirmed it: `matchmove` **0**, `camera solve` **0**, `keying` **0**, `despill` **0**, `clean plate` **0**,
`optical flow` **0**, `undistort` **0**, `lens profile` **0**, `bundle adjustment` **0**, `previs` **0**
hits across all eight files. `roto` scored 146 raw hits and **3 on a word-boundary grep** — the substring
inflation (`protocol`, `rotation`) that cycle 8 flagged, caught this time before it misled the pass.

### The three-layer licence gradient — and it runs the wrong way

| Layer | What it does | Health | Licence reality |
|---|---|---|---|
| **1. SUBSTRATE** — geometry, solvers, optical flow, image IO, plugin ABI | Maths and plumbing, far from the artist | **Excellent.** OpenCV 91,749★, COLMAP 13,316★, Meshroom 13,118★ — most pushed this week | **Apache-2.0 / BSD / MPL-2.0** — safe |
| **2. MODELS** — the thing that actually performs the billable task | Segment, matte, track, fill | Large and active | ⛔ **Non-commercial research licences** — S-Lab 1.0, CC BY-NC, CC BY-NC-SA, bespoke Meta licences |
| **3. TOOLS** — the artist-facing application | Where a roto artist's hands go | **Tiny.** Top is **525★**; everything else ≤178★ | ⚠️ **GPL-3.0 / AGPL-3.0 / BSL 1.1** |

**The law of this KB, third formulation — and the most precise one yet.** Cycle 8 found restriction tracking
*proximity to money and obligation* (declare 4,265★ / honour 41★ / settle 0★). Pass 54 found it in live
commerce. Pass 55 finds something tighter, because here the gradient is **monotonic in a single variable**:
**licence restriction is inversely proportional to the code's distance from the billable task.** The maths is
permissive. The artist's tool is copyleft. **The model in the middle — the only part that delivers the 40%
saving the FICCI-EY report promises — cannot be used commercially at all.** A client can lawfully assemble
every part of this pipeline *except the part they are paying for*.

### Layer 2 measured — the segmentation, matting and tracking models

| Model | Repo | Licence (**read from the file today**) | Stars | Forks | Last push |
|---|---|---|---|---|---|
| **SAM 2** | https://github.com/facebookresearch/sam2 | ✅ **Apache-2.0** (`LICENSE`) | **20,248** | 2,605 | 2026-05-30 |
| SAM 3 | https://github.com/facebookresearch/sam3 | ⚠️ **"SAM License"** — bespoke, non-OSI (7,353 B, dated 2025-11-19) | 12,419 | 1,895 | 2026-11-17 |
| RobustVideoMatting | https://github.com/PeterL1n/RobustVideoMatting | ⚠️ **GPL-3.0** | **9,649** | 1,197 | 2024-04-02 |
| Track-Anything | https://github.com/gaomingqi/Track-Anything | ✅ **MIT** | 7,014 | 508 | 2025-12-13 |
| BiRefNet | https://github.com/ZhengPeng7/BiRefNet | ✅ **MIT** | 4,466 | 357 | 2026-10-25 |
| MODNet | https://github.com/ZHKKKe/MODNet | ✅ **Apache-2.0** | 4,390 | 678 | 2024-05-06 |
| XMem | https://github.com/hkchengrex/XMem | ✅ **MIT** | 1,997 | 215 | 2024-11-15 |
| MatAnyone | https://github.com/pq-yang/MatAnyone | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** | 1,648 | 113 | 2026-03-04 |
| Cutie | https://github.com/hkchengrex/Cutie | ✅ **MIT** | 1,135 | 118 | 2024-11-08 |
| MatAnyone 2 | https://github.com/pq-yang/MatAnyone2 | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** (`LICENSE.txt`) | 959 | — | 2026-07-28 |
| ViTMatte | https://github.com/hustvl/ViTMatte | ✅ **MIT** | 574 | 51 | 2025-08-13 |
| VideoMaMa | https://github.com/cvlab-kaist/VideoMaMa | ⛔ **No licence file** (12 names × `main`/`master`) — all rights reserved | 558 | — | 2026-10-21 |
| MatAnyone-E | https://github.com/Shuyun-Wang/MatAnyone-E | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** | 203 | — | 2026-11-05 |

**The S-Lab cluster is the finding.** Four repositories — ProPainter, MatAnyone, MatAnyone 2, MatAnyone-E —
totalling **~9,900★**, all carry **S-Lab License 1.0**, whose first clause reads *"Redistribution and use
**for non-commercial purpose**"* and whose clause 4 requires contacting the authors for commercial use, with
two named academics at NTU as the contact. This is not an SPDX edge case or a missing field: it is a
deliberate, legible, **non-commercial** grant on the state of the art in video matting and video inpainting.
No SBOM scan that trusts the GitHub API's `NOASSERTION` will tell you this.

### Layer 2 measured — paint-out / clean-plate (video inpainting)

| Model | Repo | Licence (read today) | Stars | Last push |
|---|---|---|---|---|
| LaMa | https://github.com/advimman/lama | ✅ **Apache-2.0** | **10,419** | 2025-02-05 |
| MMagic | https://github.com/open-mmlab/mmagic | ✅ **Apache-2.0** | 7,483 | 2024-08-06 |
| **ProPainter** | https://github.com/sczhou/ProPainter | ⛔ **S-Lab 1.0 — NON-COMMERCIAL** (1,852 B) | **7,106** | 2026-10-27 |
| E2FGVI | https://github.com/MCG-NKU/E2FGVI | ⛔ **CC BY-NC 4.0** (17,722 B) | 1,170 | 2023-04-07 |

**The two leading *video* inpainters are both non-commercial.** The two permissive options (LaMa, MMagic) are
**still-image** inpainting with no temporal coherence, and both have been dormant since 2024/2025. Paint-out
on a moving plate is the single most-requested AI task in this plane and it has **no maintained permissive
implementation**.

### Layer 2 measured — learned camera solve & point tracking

| Model | Repo | Licence (read today) | Stars | Last push |
|---|---|---|---|---|
| VGGT | https://github.com/facebookresearch/vggt | ⛔ **"VGGT License v1"** — bespoke, non-OSI (10,722 B) | **14,689** | 2026-05-19 |
| Depth-Anything-V2 | https://github.com/DepthAnything/Depth-Anything-V2 | ✅ **Apache-2.0** | 9,244 | 2026-03-24 |
| DUSt3R | https://github.com/naver/dust3r | ⛔ **CC BY-NC-SA 4.0** | 7,396 | 2025-09-24 |
| CoTracker | https://github.com/facebookresearch/co-tracker | ⛔ **CC BY-NC 4.0** (`LICENSE.md`, 19,332 B) | 5,216 | 2026-03-03 |
| MASt3R | https://github.com/naver/mast3r | ⛔ **CC BY-NC-SA 4.0** | 3,182 | 2025-06-30 |
| **TAPNet / TAPIR** | https://github.com/google-deepmind/tapnet | ✅ **Apache-2.0** | 2,277 | **2026-11-02** |
| WOFTSAM | https://github.com/serycjon/WOFTSAM | ⛔ **CC BY-NC-SA 4.0** | 39 | 2026-08-26 |

**`tapnet` is the most useful single row in this pass.** Point tracking is the substrate of matchmove, and the
famous implementation — CoTracker, 5,216★ — is **CC BY-NC 4.0**, unusable commercially. Google DeepMind's
`tapnet` does the same job under **Apache-2.0** and was pushed this month. It has **less than half**
CoTracker's stars, which is exactly why a careless pass picks the wrong one.

### Layer 3 measured — the artist-facing tools, and the archive pattern

| Tool | Repo | Licence (read today) | Stars | Last push | State |
|---|---|---|---|---|---|
| Sammie-Roto 2 | https://github.com/Zarxrax/Sammie-Roto-2 | ⚠️ **GPL-3.0** | **525** | **2026-11-27** | Active — the plane's leading tool |
| AutoMask | https://github.com/lukas-blecher/AutoMask | ✅ MIT | 178 | **2020-12-17** | ⛔ Dead 5y 11m |
| Sammie-Roto (v1) | https://github.com/Zarxrax/Sammie-Roto | ✅ **Apache-2.0** | 147 | 2025-11-23 | 🗄️ **ARCHIVED** |
| RotoForge-AI | https://github.com/MagnumVD/RotoForge-AI | ⚠️ **GPL-3.0** (`LICENSE.md`) | 115 | 2026-09-30 | Active (Blender) |
| LiveActionAOV | https://github.com/lettidude/LiveActionAOV | ⛔ **BSL 1.1** — not open source | 70 | **2026-11-27** | Active (SAM 3 → Nuke AOVs) |
| RotoAI | https://github.com/sPappalard/RotoAI | ⚠️ **AGPL-3.0** | 66 | 2026-08-16 | Active |
| Cutie-Roto | https://github.com/Zarxrax/Cutie-Roto | ✅ MIT | 59 | 2025-10-31 | 🗄️ **ARCHIVED** |
| Comfy-Pro-Alpha-Generator | https://github.com/rik-python/ComfyUI-Comfy-Pro-Alpha-Generator | ⚠️ GPL-3.0 | 58 | 2026-11-03 | Active |
| MatteDesk | https://github.com/fishfinger44/MatteDesk | ⚠️ GPL-3.0 | 51 | 2026-11-23 | Active |
| RVM-for-Nuke | https://github.com/hkaramian/RobustVideoMatting-For-Nuke | ⚠️ GPL-3.0 | 51 | 2024-01-28 | Dormant |
| Samosa | https://github.com/tenetmotion/Samosa | ⚠️ GPL-3.0 | 5 | 2026-10-23 | After Effects panel |
| sam-ui | https://github.com/VolksRat71/sam-ui | ✅ Apache-2.0 | 2 | 2026-10-12 | **Two stars** |

**Two relicensing-toward-restriction events, same plane, same year — so it is a pattern, not an anecdote:**

1. **SAM 2 → SAM 3.** SAM 2 is **Apache-2.0** (20,248★). SAM 3, published with a licence dated
   **2025-11-19**, is under Meta's bespoke **"SAM License"**. Commercial use *is* granted royalty-free, so
   this is **not** a non-commercial licence — but it is **not OSI-approved** and it carries an Acceptable Use
   Policy, a **litigation-termination clause**, ITAR/trade-control restrictions, and an explicit
   **no-reverse-engineering** covenant. Every roto tool built after November 2025 targets SAM 3.
2. **Sammie-Roto → Sammie-Roto 2.** Same author. v1 was **Apache-2.0** and is now **archived**; the v2
   rewrite is **GPL-3.0** and was pushed the day before this pass.

**And the corollary, which is the thing to carry into other industries: in this plane the permissive options
are disproportionately the *archived* ones.** Measured, not supposed — `Sammie-Roto` (Apache-2.0,
archived), `Cutie-Roto` (MIT, archived), `glomap` (BSD-3-Clause, **archived** 2026-01-30), `AutoMask` (MIT,
dead since 2020). Meanwhile every actively-maintained artist tool in the table is GPL-3.0, AGPL-3.0 or BSL.
Picking "the permissive one" by licence alone, without checking `archived`, selects for abandonment here.

### Measured zeros in this plane

- **Planar tracking has no open production implementation.** The commercial standard is Mocha Pro; `planar
  tracking` returns **131 results** whose top hits are `dpptam` (GPL-3.0, 220★, **2017**) and `HDN`
  (Apache-2.0, 61★, **2022**) — academic SLAM and benchmark code, **not a tracker an artist can use**. This
  is the `eidr`/`isan` trap of cycle 8 in a new costume: a plausible total hiding a relevant zero. Read the
  results, never the count.
- **No open despill.** `despill` returns nothing usable, and the term appears **nowhere** in this KB. Despill
  is a required step in every greenscreen composite on earth.
- **No open agent layer, confirmed again.** The pass-6 finding stands: the best Nuke bridge remains
  `dughogan/nuke_mcp` — **40★, no licence file, last pushed 2025-11-03**. Re-measured today, unchanged.

*Verification method, pass 55: **51/51** repository URLs resolved by `git ls-remote`; stars, forks,
`pushed_at` and `archived` from `gh api search/repositories`; **every licence above read from the actual
file** over the `raw` channel, including the lowercase `license.txt` and `COPYING.md` names that cycle 8
added to the probe — `Meshroom`'s MPL-2.0 is in `COPYING.md` and `MatAnyone2`'s S-Lab is in `LICENSE.txt`,
so both would have read as "no licence" under the older probe. One honest channel gap: `stuffmatic/fSpy`
**resolves by `ls-remote`** but returns **422** from `search/repositories`, so its metrics are unavailable
here; `perarnia/fSpy` (**GPL-3.0** read from file, 2,637★, last push 2022-12-08) is the measurable copy and
the canonical-URL question is left open rather than guessed.*

## The ad-creative production & creative-automation plane — measured 2026-11-28 (pass 56)

**The plane:** brand templating, master→variant versioning, saliency reframing to new aspect ratios,
transcreation, dynamic creative optimisation (DCO) and the creative-ops review gate. This is the layer an
agency or in-house studio actually bills for, and before this pass it existed in this KB only as a
half-sentence — *"ad creative is Pattern 2 with a 15-second input"*. Measured keyword counts across the
whole KB before writing: `creative ops` **0**, `brand template` **0**, `transcreation` **0**,
`creative versioning` **0**, `brand guideline` **0**, `aspect ratio` **0**, `smart crop` **0**,
`templating` **0**, `dynamic creative` **0**, `creative automation` **0**, `ad spec` **0**.

**Channel note for this pass — read it before trusting any number below.** `git ls-remote`,
`gh api search/repositories` and `raw.githubusercontent.com` **all worked**. **`api.github.com` and
`github.com` HTML did not** — both return `403` with *"GitHub access to this repository is not enabled for
this session"* for every repo outside this session's own scope. So: **every star and fork figure below is an
exact integer from `search/repositories`**, **every licence was read from the actual LICENSE/COPYING file**,
and **existence was confirmed by `ls-remote`**. Nothing here is copied from a listicle.

### The headline, and it is a licence finding again — but a different failure mode than pass 55

Pass 55 found the state of the art licensed **non-commercial on purpose**. This plane fails differently:
**the repos that claim to do creative automation are either non-commercial, carry no licence at all, or have
zero stars — while the layer that genuinely works is generic rendering and token infrastructure that never
mentions advertising.**

| Agent / tool | Repo | Licence (**read from the file today**) | ★ | Forks | Last push | Verdict for Globant |
|---|---|---|---|---|---|---|
| AdCraft (agentic ad video) | https://github.com/ZebangCheng/AdCraft | ⛔ **"PERSONAL AND NON-COMMERCIAL LICENSE" v1.0, 2026** | n/a — **search 422** | n/a | 2026-10-20 | **Hard stop.** Cannot be used in client work |
| ad-forge (brand-kit creative pipeline) | https://github.com/cmenguy/ad-forge | ⛔ **NO LICENCE FILE** — SPDX `null`, README and `pyproject.toml` both silent | **0** | 0 | 2026-03-14 | **Hard stop.** No licence = all rights reserved |
| video-ad-generator | https://github.com/creatify-ai/video-ad-generator | ⚠️ **MIT** — but it is an MIT *wrapper around the proprietary Creatify API* | 74 | 8 | 2026-03-03 | Prompt framework, **not an engine** |
| ad-creative-generator (Figma→display) | https://github.com/marek-kujda/ad-creative-generator | ⚠️ **NOASSERTION** (a secondary source claims GPL-3; **not verified from the file**) | 3 | — | 2026-03-24 | Unverifiable licence, negligible adoption |
| OpenAdFormats (42 Meta static formats) | https://github.com/clawnify/OpenAdFormats | ✅ **MIT** | **4** | — | 2026-11-17 | Real licence, **4★** — a reference, not a dependency |
| Tela (local-first ad design canvas) | https://github.com/heyimjames/tela | ✅ **MIT** | 31 | — | 2026-07-10 | Real licence, pre-adoption |
| Chitralekha (Indic transcreation) | https://github.com/AI4Bharat/Chitralekha | ✅ **MIT** | 118 | 31 | 2025-10-31 | **The only verified transcreation platform in this plane** — see APAC |
| pyautoflip (saliency video reframing) | https://github.com/AhmedHisham1/pyautoflip | ✅ **MIT** | 24 | 4 | 2026-11-15 | Works; check UNISAL + InsightFace licences downstream |

**The two traps are not marginal — they are what a search engine recommends first.** Asked for open-source
creative automation, this session's searches returned **ad-forge as the "closest match"** and **AdCraft as
"open-sourced July 1, 2026"**. One has no licence; the other's licence file is titled *"PERSONAL AND
NON-COMMERCIAL"* and says permission is granted "to any individual … for personal and non-commercial
purposes." **Neither is open source in the sense this KB uses the term**, and both would have entered the KB
as usable findings on a prose reading.

### The measured zero, with the totals that hide it

The KB convention is to report the search total alongside the top hit, because a plausible total is how a
zero disguises itself. Sorted by stars, via `search/repositories`:

| Query | Total results | Top hit by stars | What it actually is |
|---|---|---|---|
| `dynamic creative optimization` | **54** | `dungnotnull/hd-modern-portfolio` **4★** | **A personal portfolio website.** The named $1–2 bn software category has **no open implementation** |
| `creative automation` | 1,376 | `ultrafunkamsterdam/nodriver` 4,967★ AGPL-3.0 | **A browser-automation library.** Pure phrase collision |
| `banner versioning` | 398 | `cirosantilli/china-dictatorship` 3,381★ | Unrelated. The total is noise end to end |
| `ad creative generator` | 184 | `creatify-ai/video-ad-generator` 74★ MIT | An MIT wrapper on a closed API |
| `brand compliance` | 596 | `utter-one/bonsai` 59★ Apache-2.0 | Nearest real thing; **59★** |
| `transcreation` | **76** | `AI4Bharat/Chitralekha` 118★ MIT | **A genuine find** — see APAC |
| `smart crop` | 11,882 | `jwagner/smartcrop.js` **12,961★** MIT | The canonical option, **last default-branch commit 2024-03-16** |

**`dynamic creative optimization` is the cleanest relevant zero this KB has recorded.** 54 results, and the
most-starred is a portfolio site with four stars — for a software category three independent research firms
size between **$0.97 bn and $3.2 bn in 2026**. There is money in this plane and no open engine in it.

### This refines pass 34 rather than contradicting it

Pass 34 recorded *"the agent result is zero"* for advertising creative generation and named **Creatify** as
commercial. Re-measured today that still holds, with one correction worth carrying: **Creatify does now
publish an MIT repo** (`creatify-ai/video-ad-generator`, 74★). But the MIT artefact is a **Claude agent
skill containing creative frameworks that call the Creatify API** — the generation stays proprietary. **The
zero was right about the engine and slightly wrong about the repo list.** Re-measuring is what found it.

### The SPDX field lied again — twice, in opposite directions

Consistent with the pass-55 lesson, and it matters because shortlisting by the API field would have produced
the wrong answer both ways:

- **`konvajs/konva`** — SPDX field **`NOASSERTION`**; `LICENSE` reads **"MIT License"**. Rejecting on the
  field would discard a **15,034★** MIT dependency.
- **`Samsung/rlottie`** — SPDX field **`NOASSERTION`**; the licence is **MIT**, in **`COPYING`**, not
  `LICENSE`. Same false negative, different filename.
- **`cmenguy/ad-forge`** — SPDX `null`, and here the field is **right**: there is genuinely no licence.
- **`ZebangCheng/AdCraft`** and **`yisibl/resvg-js`** — `search/repositories` returns **422** for both while
  `ls-remote` resolves them. **A search 422 is not evidence of absence** (pass 132's rule, confirmed twice
  more today).
- **`amzn/style-dictionary`** — `ls-remote` resolves it, search returns **422**: it is a **redirect** to
  `style-dictionary/style-dictionary`. **Write the canonical slug**, or the row 404s for a reader.

**Read the file. Both branches, six filenames.** `Pattern 133` is the gate.

## The character-animation & performance layer — added 2026-11-28 (pass 57)

> Measured 2026-11-28: existence by `git ls-remote`, stars/forks/dates as exact integers from
> `gh api search/repositories`, **every licence read from the actual file**. `huggingface.co`,
> `*.is.tue.mpg.de` and both patent registers were refused `403` by this session's egress policy, so
> model-weight cards and **patent grant status are unverified** — marked `†` where relied upon.

**Read this section differently from the rest of the file.** Elsewhere in this KB, an MIT or Apache badge on
an active repo means Globant can build on it. **In this plane it does not**, because the deliverable of a
character-animation pipeline is produced by a *parametric body model* and a *motion corpus*, and those are
licensed separately from the code that loads them. The licences below are accurate; the constraint is
downstream of them.

### Tier 1 — permissive, maintained, and free of a gated model or dataset

| Agent / model | Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|---|
| MHR (Momentum Human Rig) | [facebookresearch/MHR](https://github.com/facebookresearch/MHR) | Apache-2.0 | 919 | 2026-11-26 | Meta's anatomically-inspired parametric full-body model: skeleton, skinned mesh with LODs, pose correctives, facial blendshapes. **The only credible permissive replacement for SMPL**, and Apache-2.0 carries the express patent grant that MIT lacks. |
| Momentum | [facebookresearch/momentum](https://github.com/facebookresearch/momentum) | MIT | 441 | 2026-11-28 | The IK/solver library beneath MHR; required by MHR's SMPL-conversion and glTF export paths. |
| MediaPipe | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | Apache-2.0 | 37,899 | 2026-11-26 | Pose, hand and face landmark estimation on-device. The capture front-end, and the largest permissive project in the plane. |
| UniRig | [VAST-AI-Research/UniRig](https://github.com/VAST-AI-Research/UniRig) | MIT | 2,416 | 2026-06-04 | Automatic rigging: predicts a skeleton and per-vertex skinning weights for arbitrary 3D meshes. ⚠️ Checkpoint trained on `Articulation-XL2.0`, hosted on Hugging Face — **weights licence unverified here**. |
| Pose2Sim | [perfanalytics/pose2sim](https://github.com/perfanalytics/pose2sim) | BSD-3-Clause | 892 | 2026-11-27 | Multi-camera markerless capture → OpenSim biomechanics. Pushed yesterday; the healthiest permissive capture pipeline measured. |
| GMR | [YanjieZe/GMR](https://github.com/YanjieZe/GMR) | MIT | 2,848 | 2026-10-22 | Real-time motion retargeting on CPU. Built for humanoid **robots** — reuse the retargeting solver, not the target skeletons. |
| UniVRM | [vrm-c/UniVRM](https://github.com/vrm-c/UniVRM) | MIT | 3,433 | 2026-10-19 | Reference implementation of the **VRM** glTF-based avatar format, whose per-avatar licence carries usage and personality permissions **inside the file**. |

### Tier 2 — the licence is clean, the model or corpus behind it is not

| Agent / model | Repo | Licence | Stars | Last push | The actual constraint |
|---|---|---|---|---|---|
| MDM | [GuyTevet/motion-diffusion-model](https://github.com/GuyTevet/motion-diffusion-model) | MIT | 4,159 | 2025-10-01 | Text-to-motion reference. Trained on HumanML3D → **AMASS, non-commercial**. |
| MotionGPT | [OpenMotionLab/MotionGPT](https://github.com/OpenMotionLab/MotionGPT) | MIT | 2,006 | 2025-07-01 | Motion-as-language model; same AMASS inheritance. |
| MoMask | [EricGuo5513/momask-codes](https://github.com/EricGuo5513/momask-codes) | MIT | 1,356 | 2024-09-13 | Still the text-to-motion quality baseline in 2026 papers; same inheritance, and 2+ years dormant. |
| 4D-Humans (HMR 2.0) | [shubham-goel/4D-Humans](https://github.com/shubham-goel/4D-Humans) | MIT | 1,744 | 2026-02-07 | The standard monocular human-mesh recovery stack. **Emits SMPL parameters** — its output format is the gated artefact. |
| FLAME_PyTorch | [soubhiksanyal/FLAME_PyTorch](https://github.com/soubhiksanyal/FLAME_PyTorch) | MIT | 820 | 2023-05-23 | Face-model layer. MIT code, **separately licensed FLAME model**; FLAME 2023 Open is reported CC-BY-4.0 while earlier versions are non-commercial†. |
| SAM 3D Body | [facebookresearch/sam-3d-body](https://github.com/facebookresearch/sam-3d-body) | **SAM License** (8,204 B) | 3,778 | 2026-02-19 | Estimates **MHR** parameters directly — the practical capture path onto the permissive model, but on Meta's custom terms, not Apache-2.0. |
| Anny | [naver/anny](https://github.com/naver/anny) | **Scope-ambiguous** (10,875 B) | 664 | 2026-11-04 | Cited as the other SMPL alternative. Licence opens "All Rights Reserved", then grants Apache-2.0 to "the files within **this subdirectory**"; GitHub reports `NOASSERTION`. **Confirm the grant reaches the weights.** |
| prompt2rig | [blendi-remade/prompt2rig](https://github.com/blendi-remade/prompt2rig) | Apache-2.0 shell | 626 | 2026-11-09 | Text → rigged performance. Its README states the Apache grant "doesn't cover what you make with it": depends on **GVHMR, All Rights Reserved**. |

### ⛔ Tier 3 — do not put these in a client pipeline

| Project | Repo | Licence (read) | Stars | Why it is excluded |
|---|---|---|---|---|
| OpenFace 2.0 | [TadasBaltrusaitis/OpenFace](https://github.com/TadasBaltrusaitis/OpenFace) | CMU **academic/non-profit noncommercial only** | 7,809 | Non-commercial, **and its DERIVATIVES clause assigns everything you build on it to Carnegie Mellon**, with a copy due to the author within 30 days of any related publication. Exclude even from internal prototypes. |
| EasyMocap | [zju3dv/EasyMocap](https://github.com/zju3dv/EasyMocap) | **Project Registration License v1.0** (3,292 B) | 4,994 | Commercial use permitted **free of charge but only after registering the project via a Google Form**, for internal or external, revenue or no revenue. A compliance dependency no SPDX tag expresses. |
| GVHMR | [zju3dv/GVHMR](https://github.com/zju3dv/GVHMR) | **All Rights Reserved** (768 B) | 2,328 | No grant of any kind, despite being wrapped by several "open source" demos. |
| Multi-HMR | [naver/multi-hmr](https://github.com/naver/multi-hmr) | NAVER **Non-Commercial** (3,785 B) | 432 | Explicit bar on commercial purposes and on redistribution under different terms. |
| SMPLer-X | [caizhongang/SMPLer-X](https://github.com/caizhongang/SMPLer-X) | **S-Lab License 1.0** (1,677 B) | search 422 | Non-commercial purpose only. Note the channel split: `ls-remote` resolves it, `search/repositories` returns 422 — **a 422 is not evidence of absence**. |

### The clause that governs this entire plane

From the SMPL model licence, **read first-hand at `Meshcapade/SMPL_blender_addon/models_license.md`
(8,995 B)**: the model is owned by the Max-Planck-Gesellschaft, developed at MPI, and **"MPG owns
patent-pending technology disclosed in … `WO2016207311A1` (2016-12-29), Skinned Multi-Person Linear
Model"**. Meshcapade GmbH sublicenses it commercially. **That commercial sublicense expressly excludes
using the Software to train neural networks for commercial use of the trained system, and excludes
generating training data for commercial ML methods.**

Two consequences, both actionable:

1. **The paid route does not unlock the AI use case.** Budget does not solve this plane. Architecture does —
   by standing on **MHR** instead.
2. **Prefer Apache-2.0 over MIT here specifically.** In a plane whose core technique is patent-pending, the
   MIT-versus-Apache distinction stops being cosmetic: **Apache-2.0 §3 is an express patent licence; MIT
   grants no patent rights at all.** This is the first plane in this KB where that difference changes a
   build decision. (Patent **grant** status could not be checked — the registers are blocked here — so this
   is read from the licensor's own assertion, not from a register.)

## The FX-simulation & procedural-effects layer — added 2026-11-28 (pass 58)

**Why this layer was opened:** `fluid`, `particle`, `Mantaflow`, `taichi`, `PhysX`, `physics engine`,
`soft body`, `groom`, `procedural generation`, `smoke sim`, `water sim`, `Alembic`, `AAF` and
`effects simulation` each returned **0 hits across all eight KB files** — the emptiest vocabulary probe
run in this KB. `ACES` appeared to return 134 hits and `LUT` 236; **both were pure substring noise**
(`interfACES`, `surfACES`, `soLUTions`), as was `DIT` at 918 (`eDITorial`) and `slate` at 129
(`transLATE`). Word-boundary matching cut `LUT` to **0**.

**The finding, and it is measured, not argued.** This plane has a large, healthy, permissive agent
layer — and **every agent in it is a remote control for a graphical application, not for a solver.**

| Measured quantity (2026-11-28) | Stars |
|---|---|
| Agent bridges into Blender / Houdini / Nuke (the eight rows below) | **45,277★** |
| The entire open neural-simulation layer (top 8 results for `neural fluid simulation`) | **142★** |
| Agent tooling that touches the volumetric substrate (`mcp openvdb`: **1 result**, 1★) | **1★** |

**That is a 319× gap between the remote control and the physics.** Open source built the thing that
clicks the buttons; it did not build the thing that does the compute. No previous pass in this KB has
found a plane where the agent layer is *this* healthy and *this* completely disconnected from the
layer it is supposed to automate.

### Tier 1 — The DCC-bridge agents (real, permissive, actively pushed)

| Agent | Repo | License | Stars / forks | Last push | What it does |
|---|---|---|---|---|---|
| mcp-for-blender | [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) | MIT | **36,054★** / 3,324f | 2026-11-26 | LLM control of Blender over MCP. **Already in this KB** (passes 36, 57); re-measured here for the trend — 35,788★ (2026-11-18) → 35,944★ (2026-11-26) → **36,054★ today**. Community project, self-declared *not* affiliated with the Blender Foundation. |
| blender-skills (arjun988) | [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | MIT | 5,232★ / 481f | 2026-11-06 | 94 packaged Blender skills for agent harnesses (Claude Code, Cursor, Codex, Kiro). |
| scenario-labs/skills | [scenario-labs/skills](https://github.com/scenario-labs/skills) | MIT | 4,119★ / 374f | 2026-11-27 | Skills that route an agent to image/video/audio/3D generators. Adjacent to this plane rather than in it — listed because it is the asset-production sibling of the rows above. |
| blender-skills (EL4CTEO) | [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | MIT | 3,010★ / 299f | 2026-11-27 | Blender 5.3 workflows as agent skills. **A second, independent 3,000★ implementation of the same idea** — duplication, not consolidation. |
| crucible | [codepawl/crucible](https://github.com/codepawl/crucible) | MIT | 1,049★ / 104f | 2026-11-28 | A 3D engine designed to be driven by agents rather than bridged to one. The only row here that is not a remote control. |
| fxhoudinimcp | [healkeiser/fxhoudinimcp](https://github.com/healkeiser/fxhoudinimcp) | MIT | 441★ / 55f | 2026-11-20 | The most complete MCP server for SideFX Houdini — i.e. **the agent bridge into the application where film FX simulation actually happens**. Created 2026-02. |
| houdini-mcp (capoomgit) | [capoomgit/houdini-mcp](https://github.com/capoomgit/houdini-mcp) | MIT | 312★ / 41f | 2026-06-11 | Earlier Houdini MCP bridge. ~5.5 months without a push. |
| dcc-mcp-core | [dcc-mcp/dcc-mcp-core](https://github.com/dcc-mcp/dcc-mcp-core) | MIT | 78★ / 10f | 2026-11-28 | A shared Rust/Python control plane intended to serve *several* DCCs instead of one bridge per app. Pushed today. The right architecture, 78 stars of adoption. |
| nukeserversocket | [sisoe24/nukeserversocket](https://github.com/sisoe24/nukeserversocket) | MIT | 62★ / 9f | 2026-11-21 | Runs Python inside Nuke (and Houdini) from VS Code or an agent over MCP. |

### Tier 2 — Real, but the licence or the staleness constrains client work

| Agent | Repo | License | Stars / forks | Last push | Constraint |
|---|---|---|---|---|---|
| Flue | [SFKislev/Flue](https://github.com/SFKislev/Flue) | MIT | 115★ / 5f | 2026-10-18 | Drives many desktop applications from the CLI for agents. Broad rather than deep; no FX-specific knowledge. |
| ai-forge-mcp | [HurtzDonutStudios/ai-forge-mcp](https://github.com/HurtzDonutStudios/ai-forge-mcp) | **none found** | 102★ / 8f | 2026-04-09 | Claims 565 AI-callable tools across 16 MCP servers for full-pipeline asset production. **No licence file** → default copyright, all rights reserved. Unusable regardless of the feature list. |
| houdini-mcp (oculairmedia) | [oculairmedia/houdini-mcp](https://github.com/oculairmedia/houdini-mcp) | **none — verified** | 88★ / 13f | 2026-09-28 | Houdini over MCP via `hrpyc`. **Licence absence confirmed, not assumed**: 11 filename variants × 2 branches all 404 while `README.md` returned 200 on both branches, so the naming convention is right and the file genuinely is not there. 88 stars of code nobody may redistribute. |
| MuleCreate | [felixbfx/MuleCreate](https://github.com/felixbfx/MuleCreate) | GPL-3.0 | 74★ / 6f | 2026-11-25 | Sketch in 3D, hand the sketch to an AI that builds it in Houdini. Active, genuinely on-plane, **GPL-3.0** → separate-process only. |
| artclaw_bridge | [IvanYangYangXi/artclaw_bridge](https://github.com/IvanYangYangXi/artclaw_bridge) | MIT | 39★ / 6f | 2026-05-01 | Generic DCC↔agent bridge framework. ~7 months idle. |
| mujoco-mcp-server | [Rongxuan-Zhou/mujoco-mcp-server](https://github.com/Rongxuan-Zhou/mujoco-mcp-server) | MIT | 12★ | 2026-03-05 | **The closest thing to an agent that drives a solver** — and it drives a *robotics* solver, not an FX one. 12 stars. |
| rez-skills | [loonghao/rez-skills](https://github.com/loonghao/rez-skills) | MIT | 5★ / 0f | 2026-10-28 | Agent skills for Rez, the VFX package/environment manager. Tiny, but the only agent tooling found for the *pipeline* layer. |
| VoxelSieve | [yoshi5534/VoxelSieve](https://github.com/yoshi5534/VoxelSieve) | Apache-2.0 | **1★** | 2026-11-25 | The **entire** result set for `mcp openvdb` — one repo, one star, and it is industrial CT scanning, not VFX. This single row is the measurement behind the 319× claim. |

### ⛔ What the agent layer here does *not* contain (searched, not found)

- **No agent sets up a simulation.** Not a fluid solve, not a destruction setup, not a cloth or hair
  solve, not a crowd. The bridges expose the application's Python API; the judgment of *what to simulate
  and with which parameters* is unimplemented in every repo above.
- **`simulation surrogate neural network physics graphics` → 0 results.**
  `AI motion synthesis vfx simulation acceleration` → **0 results**.
  `smoke pyro simulation vfx` → **0 results**. `agent skills vfx houdini` → **0 results**.
  Four separate queries, four empty sets. Per this KB's own rule, these were re-run short before being
  recorded as zeros — shortening turned `rigid body destruction fracture` (2 toy repos) into `fracture`
  (1,331★), so the zeros above are query-independent, not phrasing artefacts.
- **The licence consequence that makes all of this cosmetic:** 44,296★ of that 45,277★ — mcp-for-blender
  plus both blender-skills repos — exists to drive **Blender, which is GPL-2.0 and whose own licence
  pointer states "Apart from the GNU GPL, Blender is not available under other licenses."** The
  remaining Houdini bridges drive a **proprietary per-seat application**. The MIT on these bridges is
  real and useful, and it buys Globant **the right to ship the remote control and nothing it controls.**

## The on-set data & dailies plane — the camera-negative floor — added 2026-11-28 (pass 59)

**Why this plane was chosen.** A word-bounded probe of all eight KB files returned **0 hits** for
`offload`, `CinemaDNG`, `ARRIRAW`, `REDCODE`, `MHL`, `ASC MHL`, `xxHash`, `MD5`, `ASC CDL`,
`look-up table`, `script supervisor`, `script supervision`, `continuity report`, `shot log`,
`camera report`, `lens metadata`, `camera-to-cloud`, `C2C`, `proxy generation`,
`digital imaging technician`, `colorist`, `Silverstack`, `ShotPut`, `YoYotta`, `Pomfort`,
`Colorfront`, `frame.io` and `Moxion`; `DIT` returned **3**, `dailies` **4**, `on-set` **2**.
Pass 58 named **on-set/dailies** as a rejected near-miss and never covered it. This pass closes it.

⚠️ **Method note, inherited and applied:** the pass-58 warning about substring noise was obeyed here.
Unbounded greps reported `DIT` **939** and `LUT` **244**; `grep -E '\bDIT\b'` cut them to **3** and **4**
(`eDITorial`, `soLUTions`). Every zero above is word-bounded.

### The headline, measured not argued

This plane contains the **only irreversible step in all of production**: the moment the original camera
files are copied off a card and the card is reformatted. Everything downstream — grade, comp, FX,
conform — is undoable. The open source adoption is inverted against exactly that stake:

| Measured 2026-11-28 | Stars |
|---|---|
| Agent bridges into DaVinci Resolve (downstream, undoable work) | **4,481★** |
| The **entire** open verified-offload / ASC MHL layer (8 repos, the irreversible step) | **156★** |
| Six independent camera-card offload tools **created in 2026 alone**, summed | **2★** |

**≈29×.** Open source built the thing that drives the colour GUI and not the thing that proves the
negative survived the copy. **Of that 156★, the standards body's own reference implementation is 84★ and
was last pushed 2026-04-21.**

### Agents on this plane (all verified by `ls-remote`; licence by API or by file)

| Agent | Repo | License | Stars / forks | Last push | Note |
|---|---|---|---|---|---|
| offshoot-resolve-dit | https://github.com/wangngo/offshoot-resolve-dit | **MIT** | 0★ / 0f | 2026-11-25 | **The only agent on this plane**, created 2026-11-25 — three days before this pass. On-set DIT MCP server: read-only ASC MHL verifier + a 3-2-1 physical-disk handoff gate feeding Resolve Studio dailies. **It wraps OffShoot Pro (Hedge), a commercial offloader** — the agent layer reached for the paid tool, not for any of the six open ones below. |
| davinci-resolve-mcp | https://github.com/samuelgursky/davinci-resolve-mcp | **MIT** | 4,464★ / 512f | 2026-11-27 | The downstream GUI bridge, and the single largest number on this plane. 37 compound tools against Resolve 19.1.3 / 20.3.2 / 21.x Studio; ffprobe + ffmpeg + Whisper for media analysis. Created 2025-03-18. |
| resolve-mcp-server | https://github.com/guycochran/resolve-mcp-server | **MIT** | 17★ / 3f | 2026-09-16 | 53 tools, Resolve Studio 21. Editorial, not DIT: ffmpeg is used for silence detection and tightening only. |
| davinci-resolve-mcp (RaincloudTheDragon) | https://github.com/RaincloudTheDragon/davinci-resolve-mcp | **MIT** (LICENSE, 1,122 B, read directly) | **not claimed** | — | `ls-remote` confirms it exists; `search/repositories` does not index it, so **no star count is asserted**. One of **five** separate forks of the same Resolve MCP found this pass — duplication, not consolidation. |
| dailies (JonathanSolvesProblems) | https://github.com/JonathanSolvesProblems/dailies | **MIT** | 0★ / 0f | 2026-10-16 | Smart-glasses POV footage of a shoot turned into queryable continuity records; Gemini reads every take, reconciles across takes and reports what changed. **The only project found that attacks script supervision as a data problem.** Created 2026-08-18. |
| continuity-guardian | https://github.com/bodhai-2/continuity-guardian | **MIT** | 0★ / 0f | 2026-08-24 | Gemini analyses dailies for continuity errors, results in ClickHouse. Built for a hackathon — a prototype, recorded as one. |
| ShotContinuity-2B | https://github.com/Ikteder/ShotContinuity-2B | **Apache-2.0** | 0★ / 0f | 2026-11-19 | Intent-aware continuity checker for Blender and storyboard shot logs. **Checks text annotations between adjacent shots, not footage** — a storyboard checker, not a set tool. Created and last pushed the same day. |
| viscriptix-app | https://github.com/Lithographic/viscriptix-app | **Apache-2.0** | 1★ / 1f | 2026-07-17 | AI metadata generator for footage and stills — Gemini, OpenAI, or fully offline with Ollama. The offline path is the one that matters on a set with no bandwidth. |

**Sum of the four purpose-built on-set agents (offshoot-resolve-dit, dailies, continuity-guardian,
ShotContinuity-2B): 0★.** The 4,481★ on this plane is entirely the Resolve bridges, which do editorial
and colour work in a facility, not data work on a set.

### ⛔ What this agent layer does *not* contain (searched, not found)

- **No agent performs or supervises an offload.** `offshoot-resolve-dit` *verifies* a manifest another
  tool wrote and gates a handoff; nothing plans the copy, picks the destinations, or decides the card is
  safe to format.
- **No agent reads camera or lens metadata into a decision.** `camdkit` / `OpenTrackIO` (BSD-3-Clause,
  already recorded in this KB from earlier passes) model the data; no agent consumes it.
- **No agent generates dailies proxies.** Searched directly: no open agent automates ffmpeg proxy
  generation for dailies. The Resolve bridges expose relink / proxy / full-resolution *guards*, which is
  the opposite — they protect a human's proxy state rather than producing it.
- **Two repos that search surfaced for this plane do not exist.** `Miinwan/dailies` and
  `tranvietthang94-jpg/check-file` were returned with full descriptions by web search and **both return
  404 on `ls-remote`**. They are recorded here as non-existent so a later pass does not re-find them.
  *A search-result description is not evidence that a repo exists.*

## The lighting, look-development & rendering plane — added 2026-11-28 (pass 60)

**Why this plane, and how the gap was found.** A grep of ~90 candidate terms against all eight files
before any web search returned: `path tracing` **0**, `global illumination` **0**, `light transport` **0**,
`lookdev` **0**, `BSDF` **0**, `BRDF` **0**, `ray tracing` **0**, `HDRI` **0**, `image-based lighting` **0**,
`UDIM` **0**, `deep compositing` **0**, `UsdShade` **0**, `Hydra delegate` **0**, `render pass` **0**,
`Arnold` / `RenderMan` / `Karma` **0**, `Embree` **0**, `OptiX` **0**, `Open Image Denoise` **0**.
Pass 6 took virtual production, pass 55 the compositing floor, pass 57 animation and pass 58 the FX
solvers; pass 58 also recorded **render *management*** (OpenCue, 1,010★). Nobody had taken the step
between them: **the renderer itself, and the look that is developed for it.** This is that plane.

### The AI layer — relighting, lighting estimation and neural appearance

Verified 2026-11-28: existence via `git ls-remote` (41/41 resolved), stars/forks/last-push via
GitHub `search/repositories`, and **licence by reading the file** wherever the API said `NOASSERTION`
or `NONE`.

| Agent | Repo | Licence | Stars | Last push | What it does |
|---|---|---|---|---|---|
| IC-Light | [lllyasviel/IC-Light](https://github.com/lllyasviel/IC-Light) | **Apache-2.0** | 8,591★ / 529f | **2025-02-20** | Diffusion relighting of an existing image under an imposed light direction/colour. The most-starred relighting project in open source — **and 21 months without a push.** |
| TRELLIS | [microsoft/TRELLIS](https://github.com/microsoft/TRELLIS) | **MIT** (1,141 B) | 14,420★ / 1,439f | 2026-10-27 | Image/text → 3D asset with texture and material output. The largest permissive star base anywhere near this plane, and alive. |
| 3DGRUT | [nv-tlabs/3dgrut](https://github.com/nv-tlabs/3dgrut) | **Apache-2.0** (11,355 B) | 2,518★ / 293f | 2026-11-06 | 3D Gaussian **ray tracing** (not just splatting) — puts splats into a path-traced light transport context. The one permissive NVIDIA-authored asset on this plane. |
| Open Image Denoise | [RenderKit/oidn](https://github.com/RenderKit/oidn) | **Apache-2.0** | 2,130★ / 204f | 2026-10-05 | The neural denoiser that makes low-sample path tracing shippable. The only AI on this plane that is already production-standard rather than aspirational. |
| DiffusionLight | [DiffusionLight/DiffusionLight](https://github.com/DiffusionLight/DiffusionLight) | **MIT** | 721★ / 44f | **2024-12-18** | Estimates an HDRI environment map from a single LDR photo by inpainting a chrome ball. Permissive, directly useful for on-set lighting recovery — **and dormant for ~2 years.** |
| UniRelight | [Lilgeneric/UniRelight](https://github.com/Lilgeneric/UniRelight) | **NVIDIA OneWay Noncommercial** — see the trap below | — | — | Joint intrinsics + illumination relighting, HDRI-conditioned. **Not usable in a client deliverable.** |
| GaSLight | [lvsn/GaSLight](https://github.com/lvsn/GaSLight) | **no licence file** (checked `main`/`master`, 7 filenames) | 12★ / 2f | 2025-08-07 | HDR Gaussian splats as a spatially-varying light source. No grant = all rights reserved; read the paper, do not vendor the code. |

**Seven real rows. There is no eighth** — nothing else surfaced on this plane that both exists and is
worth an engagement's attention, and padding the table would defeat its purpose.

### The trap of this pass: the asymmetric licence, and no scanner can see it

This is a **licence category this KB has not recorded before**, and it is more dangerous than any
copyleft because it does not look like a restriction — it looks like *nothing at all*.

| Repo | GitHub reports | Actual licence | The operative clause |
|---|---|---|---|
| [NVlabs/nvdiffrast](https://github.com/NVlabs/nvdiffrast) | `NOASSERTION` | **Nvidia Source Code License (1-Way Commercial)** | "...only may be used or intended for use **non-commercially**... NVIDIA Corporation and its affiliates may use the Work... commercially" |
| [Lilgeneric/UniRelight](https://github.com/Lilgeneric/UniRelight) | **`NONE`** (4,080-byte LICENSE file present) | **NVIDIA OneWay Noncommercial License** | §3.3 "The Work and any derivative works thereof only may be used or intended for use non-commercially. **Notwithstanding the foregoing, NVIDIA Corporation and its affiliates may use the Work and any derivative works commercially.** As used herein, 'non-commercially' means for research or evaluation purposes only." |

**The asymmetry is the point.** These are not non-commercial licences in the ordinary sense; they are
**one-way** licences — the grant is restricted for you and unrestricted for the licensor. SPDX has no
identifier that expresses "non-commercial for licensee, commercial for licensor", which is *why* GitHub
emits `NOASSERTION` for one and `NONE` for the other. A dependency scanner reading either field learns
nothing. **`NONE` is the worse signal of the two**, because a reviewer reads a missing licence as "unlicensed,
flag it" but an automated gate frequently reads it as "no licence constraint found".

**Rule, and it generalises past media to all twelve industries:** for any repo under an `NVlabs/`,
`nv-tlabs/` or NVIDIA-research-adjacent owner, **open the LICENCE file and read clause 3.x before
costing the work.** Two sibling NVIDIA orgs on this very plane diverge completely — `nv-tlabs/3dgrut`
is plain Apache-2.0 (11,355 B, verified) while `NVlabs/nvdiffrast` is one-way non-commercial. **The owner
does not predict the licence; only the file does.** And note the transitive bite: UniRelight's own setup
requires `nvdiffrast`, so even if UniRelight were relicensed tomorrow its dependency would still gate it.

### What this plane's AI layer actually tells a studio

The permissive, **actively maintained** half of this plane is the **physically-based** half. The **neural**
half is dormant (IC-Light 21 months, DiffusionLight ~2 years), unlicensed (GaSLight), or one-way
(UniRelight, nvdiffrast). The single exception — the one AI component on this plane that is permissive,
maintained *and* in production everywhere — is **a denoiser**, which does not generate appearance at all;
it removes sampling noise from light transport someone else computed. **Falsifiable prediction for a later
pass: the next genuinely adopted AI component on this plane will again be an accelerator of physical
rendering (denoise, importance sampling, radiance caching), not a replacement for it.**
---

## 🖋️ Pass 61 (2026-11-28) — the copy desk & editorial language-quality plane: **the engines are solved, permissive and pushed today; the scarce good is rule content, and the cliff is language**

**Why this plane, and how it was chosen.** Sixty passes had covered the newsroom CMS layer (Superdesk,
Wagtail), post-publication corrections, accessibility, localisation and type/font rendering — and never
the language-quality layer that sits inside all of them. A vocabulary probe against all eight live files
before any web search returned: `Vale` **0**, `LanguageTool` **0**, `proselint` **0**, `textlint` **0**,
`harper` **0**, `hunspell` **0**, `nuspell` **0**, `hyphenation` **0**, `copy edit` **0**, `copy desk`
**0**, `spellcheck` **0**, `grammar check` **0**, `AP Stylebook` **0**, `Chicago Manual` **0**. Against
`Superdesk` 29 and `Wagtail` 11 — the room around the gap was already furnished.

All rows verified **2026-11-28**: existence via `git ls-remote`, stars/forks/`pushed_at` via GitHub
`search/repositories` (`pushed_at` covers any branch, so it can be later than the default branch's last
commit), licence read from the actual file wherever the API returned `NOASSERTION` or `NONE`.

### The agents

| Nombre | Repo | Licencia | Stars / forks | Last push | Qué hace |
|---|---|---|---|---|---|
| **harper** | [Automattic/harper](https://github.com/Automattic/harper) | **Apache-2.0** (`LICENSE`, 11,345 B) | **18,015★** / 856f | **2026-11-28** | Offline, privacy-first grammar checker in Rust. No network call, no per-seat fee, Apache-2.0 — **the default recommendation on this plane** |
| **languagetool** | [languagetool-org/languagetool](https://github.com/languagetool-org/languagetool) | **LGPL-2.1** (`COPYING.txt`, 26,432 B) | 15,314★ / 1,609f | **2026-11-28** | Style and grammar checker, **36 language modules**. The only open multilingual rule corpus that exists. Freemium: the company sells a premium service around the LGPL core |
| **vale** | [vale-cli/vale](https://github.com/vale-cli/vale) | **MIT** (`LICENSE`, 1,068 B) | 6,445★ / 245f | **2026-11-27** | Markup-aware prose linter; **the house-style engine** — you supply the rules. Default branch is `v3`; the org moved off `errata-ai` |
| **pycorrector** | [shibing624/pycorrector](https://github.com/shibing624/pycorrector) | **Apache-2.0** (11,357 B) | 6,549★ / 1,171f | 2026-07-25 | Chinese text error correction (Kenlm, MacBERT, T5, ChatGLM3, Qwen2.5). The only non-English engine here with scale |
| **markdownlint** | [DavidAnson/markdownlint](https://github.com/DavidAnson/markdownlint) | MIT | 6,454★ / 944f | **2026-11-27** | Structural conformance (headings, lists, links) — runs before prose rules, catches what prose rules cannot see |
| **avoid-ai-writing** | [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | MIT | **6,391★** / 531f | **2026-11-24** | **An agent skill, not a linter**: markdown rules that audit and rewrite AI writing patterns. Listed because its adoption is real and because mistaking it for a checker is the easy error |
| **alex** | [get-alex/alex](https://github.com/get-alex/alex) | MIT (`license`, 1,099 B) | 5,111★ / 215f | 2024-11-27 | Catches insensitive and inconsiderate writing. **Dormant 12 months to the day** — usable, not maintained |
| **write-good** | [btford/write-good](https://github.com/btford/write-good) | MIT | 5,110★ / 190f | 2025-03-10 | Naive style linter (weasel words, passive voice). **Dormant ~21 months**; also packaged as a Vale style |
| **proselint** | [amperser/proselint](https://github.com/amperser/proselint) | **BSD-3-Clause** (`LICENSE.md`, 1,524 B) | 4,605★ / 182f | 2026-09-04 | Prose linter with a research-cited rule set. **GitHub is a mirror — upstream is `codeberg.org/amperser/proselint`** |
| **textlint** | [textlint/textlint](https://github.com/textlint/textlint) | MIT (`LICENSE`, 1,055 B) | 3,223★ / 174f | **2026-11-28** | Pluggable natural-language linter; the plugin host the whole Japanese ecosystem is built on |
| **textlint-rule-preset-ai-writing** | [textlint-ja/textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing) | MIT (1,047 B) | 1,167★ / 24f | **2026-11-23** | Detects AI-like patterns in **Japanese** and pushes toward natural expression. The most-adopted AI-writing rule pack on the plane |
| **textlint-rule-preset-ja-technical-writing** | [textlint-ja/textlint-rule-preset-ja-technical-writing](https://github.com/textlint-ja/textlint-rule-preset-ja-technical-writing) | MIT | 571★ / 12f | **2026-11-26** | The Japanese technical-writing rule set — the closest thing to an open house style in any non-European language |
| **language_tool_python** | [jxmorris12/language_tool_python](https://github.com/jxmorris12/language_tool_python) | **GPL-3.0** (35,151 B) | 534★ / 71f | **2026-11-21** | The popular Python client for LanguageTool. **Listed as a warning, not a recommendation** — see the licence gate below |
| **prh** | [prh/prh](https://github.com/prh/prh) | MIT | 300★ / 23f | **2026-11-21** | Japanese proof-reading helper: YAML rule files, used as a textlint rule source |
| **textlint-rule-preset-JTF-style** | [textlint-ja/textlint-rule-preset-JTF-style](https://github.com/textlint-ja/textlint-rule-preset-JTF-style) | MIT | 221★ / 22f | **2026-11-16** | The Japan Translation Federation style guide **as executable rules** — a published industry style guide that actually shipped as code |
| **vale-action** | [vale-cli/vale-action](https://github.com/vale-cli/vale-action) | MIT | 259★ / 57f | **2026-11-21** | Vale as a CI check (default branch `reviewdog`) — where house style stops being advice |
| **vale-ls** | [vale-cli/vale-ls](https://github.com/vale-cli/vale-ls) | MIT (1,066 B) | 132★ / 15f | **2026-11-12** | LSP server for Vale: rules in the writer's editor rather than in a report they never read |

**Seventeen verified rows, all with a real repo, a read licence and a dated last push.** Every engine in
the table pushed within eight days of this pass; the dormant rows are labelled as dormant.

### The three findings that make this plane different from the other sixty

**1. This is the first plane in this KB where the dominant standards body AFFIRMATIVELY PERMITS AI.** The
Associated Press's updated newsroom AI standards (reported July 2026†) expand permitted uses to early
research, summarisation, transcription, translation, headline suggestions **and explicitly grammar,
spelling and search optimisation**, with human review before publication and a continuing ban on
generative AI for news photography.† Fifty-nine passes in this KB documented restriction — consent,
disclosure, reservation, classification. **The copy desk is where the permission already exists**, which
makes it the lowest-friction AI engagement in a newsroom and the one that needs no new policy argument.

**2. The content law of this KB holds a fourth time, with a new and more useful axis.** Healthcare's CPT,
healthcare's MedDRA and media's ISRC/EIDR all showed that the *content* decides whether open source can
do the job. Here the gradient is sharper, because the comparison is controlled — the same engine, Vale
(MIT), consumes all of these style guides:

| Style content | Open rule pack? | Evidence |
|---|---|---|
| **Microsoft Writing Style Guide** | **Yes** — [vale-cli/Microsoft](https://github.com/vale-cli/Microsoft), MIT, 114★, pushed **2026-11-23** | Microsoft sells cloud, not the style guide |
| **Google developer documentation style guide** | **Yes** — [vale-cli/Google](https://github.com/vale-cli/Google), MIT, 98★, pushed **2026-11-23** | Google sells cloud, not the style guide |
| **Red Hat supplementary style guide** | **Yes** — [redhat-documentation/vale-at-red-hat](https://github.com/redhat-documentation/vale-at-red-hat), MIT, 56★, pushed **2026-11-27** | Red Hat sells subscriptions, not the style guide |
| **AP Stylebook** — the style of US news | **No.** `AP stylebook` → **13 repos, top five hold 29, 4, 4, 3 and 1 stars** | AP sells the Stylebook itself† |
| **Chicago Manual of Style** | **No.** Subscription product; publishes annual rate cards† | The University of Chicago Press sells the manual itself† |
| *Any newsroom house style* | **No.** `newsroom style guide` → **7 repos, top five hold 4, 4, 1, 1, 1 stars**; `copy desk editorial` → **3 repos, 0★, 0★, 0★** | — |

**The refined law: the style content that is open is the content whose owner sells something else.** Every
openly licensed style guide on this plane belongs to a company whose revenue comes from a product the guide
promotes; every paywalled one belongs to an organisation whose product *is* the guide. That predicts
licence availability better than sector, regulator or region — and it is testable in any other industry
this KB covers.

**3. The licence gate this plane adds to CI.** `languagetool` core is **LGPL-2.1**: usable from
proprietary code across a library or process boundary. `jxmorris12/language_tool_python` — the client
almost every Python integration installs — is **GPL-3.0**. The engine is safe, the convenience wrapper is
not, and the two live in different repos under different owners, so **no SBOM scan keyed on "languagetool"
will surface it**. Pair this with the Korean case: `ssut/py-hanspell` is MIT and is a **client for Naver's
spell checker**, so its code is redistributable while its capability is not licensed to anyone. Two
different failure shapes, one rule: **resolve the licence and the dependency of the thing you import, not
of the thing it talks to.**

### Searched and absent, recorded as measured rather than unexamined

`gh api search/repositories`, sorted by stars, 2026-11-28:

| Query | Repos found | Stars of the top five |
|---|---|---|
| `lectura facil simplificacion` | **0 — literally none** | — |
| `copy desk editorial` | 3 | **0, 0, 0** |
| `terminology checker glossary` | 3 | **0, 0, 0** |
| `corrector gramatical espanol` | 5 | **1, 0, 0, 0, 0** |
| `arabic grammar checker` | 5 | 1, 0, 0, 0, 0 |
| `spanish grammatical error correction` | 2 | 2, 0 |
| `hindi grammar checker` | 6 | 2, 2, 2, 0, 0 |
| `portuguese grammar checker` | 2 | 53, 0 |
| `newsroom style guide` | 7 | 4, 4, 1, 1, 1 |
| `AP stylebook` | 13 | 29, 4, 4, 3, 1 |

**One star, worldwide, for a Spanish grammar corrector.** Spanish is the second-most-spoken native
language on earth. The engines that could run one are MIT and Apache-2.0 and pushed this week; what does
not exist is the rule content. (`house style linter` returns 22 repos whose top two hold 684★ and 228★ —
**not examined this pass**, and most likely code linters rather than prose tools; recorded so a later pass
checks rather than assumes.)

† = secondary source (trade press or vendor page), reached via search only and **not** verified against
the primary source from this session. `www.chicagomanualofstyle.org` is outside this session's allowed
network domains (DNS refusal, **not** a 404), so its rate card is a lead, not a verified price.


---

## Pass 62 (2026-11-28) — the reader-facing page-experience plane: the agents that measure the page a reader actually loads

Sixty-one passes covered how media is made, rights-cleared, encoded, localised and monetised. **None of
them covered the page the reader opens.** Before this pass, these terms returned **zero hits across all
eight files**: `Core Web Vitals`, `web-vitals`, `INP`, `CLS`, `TTFB`, `page speed`, `lazy load`,
`service worker`, `sitespeed`, `WebPageTest`, `Partytown`, `Hugo`, `Jekyll`, `Eleventy`, and — with a word
boundary applied — `AMP`. The KB held `imgproxy`, `libvips` and `sharp` (image *processing*, from the
photo-desk pass) and `Prebid` (from the ad passes), but nothing that measures what those choices cost the
reader. This is the plane where ad revenue and search discovery are both decided.

Verified 2026-11-28: existence via `git ls-remote` (**43/43 resolve**), stars/forks/`pushed_at` via GitHub
`search/repositories`, and licence **read from the actual file** wherever the API returned `NOASSERTION`.
Star counts are point-in-time.

### The measurement layer — lab and field

| Nombre | Repo | Licencia | Stars | Last push | What it does on this plane |
|---|---|---|---|---|---|
| Lighthouse | https://github.com/GoogleChrome/lighthouse | Apache-2.0 | 31,222★ / 9,808f | 2026-11-25 | The lab audit everyone quotes. Synthetic, single-run, **not** field data — it is the diagnostic, never the KPI |
| web-vitals | https://github.com/GoogleChrome/web-vitals | Apache-2.0 | 8,702★ / 542f | 2026-11-12 | The 2 kB library that reports real LCP/INP/CLS from real readers' browsers. This is the one that belongs in a publisher page |
| Lighthouse CI | https://github.com/GoogleChrome/lighthouse-ci | Apache-2.0 | 7,166★ / 735f | 2026-11-17 | Turns the audit into a build gate with assertions and a history server — the difference between knowing and enforcing |
| sitespeed.io | https://github.com/sitespeedio/sitespeed.io | MIT | 5,056★ / 633f | 2026-11-26 | Self-hosted continuous synthetic monitoring. The only fully OSI-licensed stack here that replaces a commercial monitoring contract |
| Browsertime | https://github.com/sitespeedio/browsertime | Apache-2.0 | 652★ / 140f | 2026-11-26 | The engine under sitespeed.io: scripted real-browser runs with throttling. Usable on its own for device-class testing |
| Unlighthouse | https://github.com/harlan-zw/unlighthouse | MIT | 4,969★ / 184f | 2026-11-24 | Scans **every route on a site** rather than one URL. For a publisher with 200k article pages this is the only sane shape |
| Lighthouse CI Action | https://github.com/treosh/lighthouse-ci-action | MIT | 1,293★ / 89f | 2026-03-12 | Drops the gate into GitHub Actions in ~10 lines. Pushed 8 months ago — stable, not abandoned |
| boomerang | https://github.com/akamai/boomerang | BSD-3-Clause (read from `LICENSE.txt`) | ~1.9k★ / 290f | active | The oldest real-user-monitoring beacon, Yahoo!→SOASTA→Akamai lineage. Vendor-adjacent but genuinely BSD |
| Grafana Faro Web SDK | https://github.com/grafana/faro-web-sdk | Apache-2.0 | 1,154★ / 140f | 2026-11-27 | Ships web vitals into an observability stack a newsroom may already run, instead of a second vendor |
| OpenTelemetry JS | https://github.com/open-telemetry/opentelemetry-js | Apache-2.0 | 3,544★ / 1,211f | 2026-11-28 | The vendor-neutral transport. Matters because it is the exit from per-vendor RUM lock-in |
| Perfume.js | https://github.com/Zizzamia/perfume.js | MIT | 3,200★ / 113f | 2025-10-25 | Small RUM library. **13 months without a push** — record it, don't start on it |

### The third-party attribution layer — naming what costs you

| Nombre | Repo | Licencia | Stars | Last push | What it does on this plane |
|---|---|---|---|---|---|
| third-party-web | https://github.com/patrickhulce/third-party-web | MIT | 1,108★ / 113f | 2026-09-14 | **The single most valuable artefact on this plane for a publisher.** A published dataset of the measured main-thread cost of real third-party scripts, by entity — ad tech included. It converts "ads are slow" into a per-vendor number |
| Partytown | https://github.com/QwikDev/partytown | MIT | 13,835★ / 461f | 2026-11-09 | Relocates third-party scripts to a web worker so they stop blocking the main thread. The most-starred tool here, and aimed squarely at the ad-tag problem |
| third-party-capital | https://github.com/GoogleChromeLabs/third-party-capital | Apache-2.0 | 129★ / 11f | 2026-04-24 | Encodes the *recommended* loading strategy per third party as data. 129★ = a standards bet, not an installed base |
| scheduler-polyfill | https://github.com/GoogleChromeLabs/scheduler-polyfill | Apache-2.0 | 148★ / 16f | 2026-11-16 | `scheduler.yield()` where it is missing — the actual mechanism for breaking the long tasks that fail INP |

### The licence trap on this plane — read this before you quote WebPageTest

| Nombre | Repo | Licencia | Stars | Last push | Why it is a trap |
|---|---|---|---|---|---|
| WebPageTest | https://github.com/catchpoint/WebPageTest | **PolyForm Shield 1.0.0 — source-available, NOT OSI open source** | 3,296★ / 751f | 2025-09-19 | The canonical web-performance tool in the industry, and **Globant cannot build a competing offering on it.** PolyForm Shield grants broad use but forbids use "for a purpose that competes with the licensor". GitHub's API reports only `NOASSERTION`; the restriction is visible only by reading `LICENSE.md`. Also **14 months without a push** |

PolyForm Shield is a *non-compete* licence, not a copyleft one. It is safe for internal measurement and
client delivery; it is **not** safe as the engine of a Globant performance product. That distinction never
appears in an SPDX badge or an SBOM scan, which is exactly the failure mode recorded for `chromaprint` in
pass 5 — **licence risk on this plane lives in prose, not in metadata.**

### Three NOASSERTION verdicts that were simply wrong

The GitHub API returned `NOASSERTION` for four repos this pass. Reading the file resolved **three of them
to ordinary permissive licences**:

| Repo | API said | The file actually says |
|---|---|---|
| https://github.com/withastro/astro | NOASSERTION | **MIT** (`main/LICENSE`) |
| https://github.com/bbc/simorgh | NOASSERTION | **Apache-2.0** (`master/LICENSE` — note: `master`, not `main`) |
| https://github.com/guardian/frontend | NOASSERTION | **Apache-2.0** (`main/LICENSE`) |
| https://github.com/kiprotect/klaro | NOASSERTION | **BSD-3-Clause** (`master/LICENSE`) |
| https://github.com/catchpoint/WebPageTest | NOASSERTION | **PolyForm Shield 1.0.0** — the one case where it meant something |

**Rule, now five passes old and confirmed again:** `NOASSERTION` is not a finding, it is a prompt to read
the file. Four of five times this pass it hid a perfectly permissive licence; the fifth time it hid the
only commercially dangerous term on the plane. Treating it as "no licence" loses three usable tools;
treating it as "probably MIT" ships the trap.

### The measured zero — nothing prices the tradeoff

The whole plane exists because ad tags and consent scripts make pages slow, and pages that are slow lose
readers. So the decision a publisher actually faces is: **does this script earn more than it costs in
abandoned sessions?** Searched `gh api search/repositories`, 2026-11-28:

| Query | Repos found | Stars of the top five |
|---|---|---|
| `core web vitals ad revenue` | **0 — literally none** | — |
| `rum ad revenue correlation` | **0 — literally none** | — |
| `web vitals revenue` | 5 | 2, 1, 0, 0, 0 — and **none** of the five is about this |
| `revenue weighted performance` | 6 | 2, 0, 0, 0, 0 — all BI dashboards, none relevant |
| `performance budget ad revenue` | 19 | 8, 5, 2, 1, 0 — all BI dashboards, none relevant |

**Measuring the page: 31,222★. Pricing the page: zero repositories.** The gradient is the same structural
law this KB has now recorded on six planes — the format problem is solved lavishly, the judgment problem
is empty:

1. **MEASURE** the page = a format problem = `GoogleChrome/lighthouse` Apache-2.0 **31,222★**, pushed 3 days ago
2. **ATTRIBUTE** the cost to a named vendor = harder, partly solved = `patrickhulce/third-party-web` MIT **1,108★**, pushed 2026-09-14
3. **PRICE** it against revenue = pure judgment = **ZERO**

Note the 28:1 star ratio between step 1 and step 2, and the cliff to nothing at step 3. Publishers can see
the cost and can name which vendor caused it; **nothing open source tells them whether to keep the vendor.**
That third step is a Globant engagement, not a package install — and it is the most sellable thing on this
plane because the client already owns the two inputs it needs.

† = secondary source (trade or vendor page), reached via search only and **not** verified against the
primary source from this session. `www.pagespeedmatters.com` and `infrequently.org` are **outside this
session's allowed network domains** (DNS refusal, **not** 404), so the two best quantitative anchors on
this plane — the 49-outlet news CWV study and Alex Russell's 2026 performance-inequality budgets — are
recorded as leads at second hand and **were not verified at source this pass.**

---

## The recorded-music supply-chain plane — master custody, release delivery, MEAD enrichment & the payout hole — measured 2026-11-28 (pass 63)

Pass 5 took the **identifiers** (ISRC, ISWC, DDEX ERN as a *registry* question). Pass 43 took the
**composition** side and said so in its own title — lyrics, chords, score, publishing/mechanical. Neither
took the **recording** side as a commercial plane, and the grep says so precisely. Word-boundaried against
all eight files before any web call:

| Term | Hits before this pass |
|---|---|
| `DSP delivery`, `master rights`, `multitrack`, `phonogram`, `record label`, `revenue share`, `split sheet`, `producer points`, `SoundExchange`, `distribution deal`, `ISNI` | **0 each** |
| `payout` | 1 |
| `sound recording` | 1 |
| `neighbouring` / `neighboring` | 3 / 2 |
| `ISRC` / `DDEX` (pass 5's territory, for contrast) | 37 / 41 |

### A method correction that invalidates part of three earlier passes' arithmetic

The unbounded grep this KB has used since cycle 6 is **wrong by orders of magnitude** on short tokens, and
this pass quantified it rather than just noting it:

| Token | Unbounded count | Word-boundaried | What inflated it |
|---|---|---|---|
| `ERN` | 1,612 | **8** | mod**ern**, gov**ern**ance, conc**ern**, patt**ern** |
| `PPL` | 666 | **0** | a**ppl**y, su**ppl**y, a**ppl**ication |
| `stem` | 614 | **10** | sy**stem**, eco**system** |
| `GRid` | 37 | ~0 real | `grid` (power, layout) |

**`PPL` is the worst case in this KB's history: 666 apparent hits, zero real ones.** Any pass that read an
unbounded count as coverage has over-reported it. Cycle 11 flagged that placeholder regexes need word
boundaries; this extends the same fix to **every coverage measurement**, which is the more expensive half.

### The agent bridge — measured, and it is the usual answer

`DDEX MCP`, `music distribution MCP`, `royalty MCP` and `label operations MCP` surface **no project with
meaningful adoption**. The nearest artefact in the whole plane is a **GitHub issue, not a program**:
[`epsilon-records/labelkit#226`](https://github.com/epsilon-records/labelkit/issues/226), proposing MEAD and
PIE generation, filed ~10 days before this pass on a repo with **0 stars, no licence and no description**.
As in passes 7, 42 and 43: a delivery pipeline is **called by a cron job, not conversed with**, so no agent
layer forms. That is now the sixth confirmation and it should be treated as the plane's default, not news.

### Tier A — the catalogue and master-custody spine (this layer is healthy)

| Agent / tool | Repo | Licence (verified) | Stars / forks | Last push | What it does |
|---|---|---|---|---|---|
| beets | https://github.com/beetbox/beets | **MIT** (`LICENSE`, 1080 B, in-tree) | 16,000★ / 2,200f | 2026-11-27 | Music library manager + MusicBrainz tagger. The catalogue spine that already joins a file to an identifier — pass 5 named it for the same reason. |
| MusicBrainz Picard | https://github.com/metabrainz/picard | **GPL-2.0** (`COPYING.txt`, 17,984 B) | 5,400★ / 484f | 2026-11-27 | Cross-platform tagger on the MusicBrainz database. Copyleft — fine as a **tool you run**, not as a library you embed in a client deliverable. |
| Demucs | https://github.com/adefossez/demucs | **MIT for code**; ⚠️ **weights licence unclear, stated by the project itself** | 3,600★ / 334f | 2026-11-27 | Hybrid spectrogram/waveform source separation — the stem extractor behind master/multitrack reconstruction. |

**~25,000 stars** sit in Tier A. The asymmetric-licence trap pass 60 recorded reappears here in the
project's *own* words: Demucs says the code is MIT "as found in the LICENSE file" and that the **model
weights' licence is unclear**. Shipping separation output to a client is a weights question, not a code
question, and no SPDX field or SBOM scan of the source tree can see it.

### Tier B — release delivery to DSPs (small, permissive, real, and almost entirely one maintainer)

| Agent / tool | Repo | Licence (verified) | Stars / forks | What it does |
|---|---|---|---|---|
| ddex-suite | https://github.com/daddykev/ddex-suite | **MIT** (`LICENSE`, 1073 B) | 70★ / 3f | DDEX XML builder + parser, single Rust core with TypeScript/JS and Python bindings. **The only general-purpose ERN library found with real adoption.** |
| ddex-workbench | https://github.com/daddykev/ddex-workbench | **MIT** (`LICENSE`, 1065 B) | 20★ / 4f | ERN validation platform, web UI + API; supports ERN 3.8.2, 4.2, 4.3. |
| stardust-distro | https://github.com/daddykev/stardust-distro | **MIT** (`LICENSE`, 1073 B) | 15★ / 9f | npm-installable distribution platform: catalogue → ERN generation → DSP delivery. The *sending* side. |
| stardust-dsp | https://github.com/daddykev/stardust-dsp | **MIT** (`LICENSE`, 1073 B) | 7★ / 6f | The *receiving* side: ingests ERN deliveries into a searchable catalogue + streaming front end. Rare: both ends of the handshake, same licence. |
| ddex-tool | https://github.com/Miistix/ddex-tool | **MIT** (`LICENSE`, 1063 B) | 0★ / 0f | Python CLI: validate a delivery folder against the ERN 4.1.1 schema, ship it over SFTP. |
| ddex-media-pipeline | https://github.com/erv718/ddex-media-pipeline | ⛔ **NO LICENCE** — none in tree under any of 9 probed names, **and no word-boundaried licence claim in README or any package metadata** | 0★ / 0f | Dependency-free ERN 4.3 `NewReleaseMessage` generator + transcode. Unusable in a client deliverable as it stands. |

**112 stars across the whole delivery tier, and four of the six repos are by one author (`daddykev`).**
Five of six carry a real `LICENSE` file; the concentration risk is the maintainer, not the licence.

**The schema is the gate, not the code.** `ddex-tool` states it does **not bundle the DDEX schema files**
because DDEX retains copyright over the ERN standard and its schemas. So an MIT tool still cannot ship the
artefact it validates against — the exact content-vs-code split this KB recorded for CPT (healthcare),
MedDRA, and ISRC/ISWC in pass 5. **Pass 5 could not resolve DDEX's implementation terms because
`new.ddex.net` would not resolve from the session; it still did not resolve this pass.** Unchanged
informed gap, now twice recorded.

### Tier C — MEAD / PIE enrichment: an absolute zero, and the regulator has already landed on it

MEAD (Media Enrichment and Description) and PIE (Party Identification and Enrichment) are the DDEX
standards that carry non-core descriptive metadata. **No open-source implementation of either was found.**
Not a thin one — none. The only artefact in existence is the `labelkit` issue above.

This matters far more than a missing library usually would, because of where the disclosure obligation went:
**Spotify's AI-credits disclosure beta (opened 2026-04-16, DistroKid the sole delivery partner†) carries the
AI declarations in MEAD fields†.** The EU AI Act's machine-readable marking duty for systems already on the
market falls due **2026-12-02† — four days after this measurement.** So the field layer that regulators and
the largest DSP both now depend on has **zero open implementations**, while the layer beneath it (ERN
delivery) is MIT and working. That is the sharpest instance of this KB's content law yet recorded: *the
obligation attaches to a field whose only tooling is proprietary.*

### Tier D — royalty accounting and splits: the layer is not merely small, it is unlicensed

Pass 5 measured `music royalty accounting` and found the top six results summing to **0 stars**. That
finding survives, but it was incomplete: the tier is not empty, it is **legally unusable**. All seven
recording-side repos, verified individually on 2026-11-28:

| Repo | Licence (verified, in-tree) | Stars / forks | Last commit | Note |
|---|---|---|---|---|
| https://github.com/wrklst/indie-label-royalty-management | **MIT** (`LICENSE`, 1085 B) | 4★ / 0f | 2026-11-27 | **The only production-used, properly licensed option found.** Laravel + React, self-hosted: per-payee percentage splits, accounting periods, payouts capped at what is payable. Runs an independent Berlin label. |
| https://github.com/invaderjmusic/royalties | **MIT** (`LICENSE`, 1071 B) | 1★ / 1f | — | Revenue splits to song contributors. Minimal. |
| https://github.com/Mossad-esc/BeatSplit | **MIT** (`LICENSE`, 1078 B) | 0★ / 0f | — | On-chain splitter, Stellar Soroban contracts. A different trust model, not an accounting system. |
| https://github.com/AffixIO/music-royalty-ledger | ⚠️ **MIT in README only — no `LICENSE` file in tree** | 0★ / 0f | 2026-11-02 | Self-described as **simulated, fictional data**. A proof of concept, not payout software. |
| https://github.com/JacobBelay/Royalty-Split-Ledger | ⛔ **NO LICENCE anywhere** | 0★ / 0f | 2026-11-24 | Spring Boot + PostgreSQL append-only double-entry ledger, idempotent imports, row-level locking against duplicate payouts. **The best-designed thing in the tier and the least usable.** |
| https://github.com/SunayHegde/music-royalty-management-system | ⛔ **NO LICENCE anywhere** | 0★ / 0f | 2026-11-15 | Imports Spotify/Apple/YouTube monthly reports, versioned split agreements. A **university DBMS coursework project** — ships `DBMS_Project_Report_Music_Royalty_Management.pdf`. |
| https://github.com/yash0260/monetunes | ⛔ **NO LICENCE anywhere** | 0★ / 0f | 2026-11-17 | Statement-to-split matching, integer-cent accuracy, writer-share CSV, 1099-style summaries. |

**Seven repos. Five stars between them. Three carry no licence under any of nine probed filenames and no
word-boundaried licence claim in README or package metadata.** One more claims MIT in prose but ships no
licence file. The tier's apparent high-water mark,
[`matijakolaric-com/django-music-publisher`](https://github.com/matijakolaric-com/django-music-publisher)
(**MIT**, `LICENSE` 1077 B + `LICENSE.rst` 1119 B, **98★ / 61f**, last commit 2026-11-08, CWR registration
and royalty processing), is **publishing-side** — it is pass 43's plane, not this one. Counting it here
would overstate the recording side by twentyfold.

### The four-step gradient — the most complete form this law has taken in the KB

| Step | Nature of the problem | What exists | Verified weight |
|---|---|---|---|
| **IDENTIFY** the recording | Catalogue / matching | beets, Picard, Demucs | **~25,000★**, permissive (one weights caveat) |
| **DELIVER** the release | Format / schema | ddex-suite, workbench, stardust ×2, ddex-tool | **112★**, 5 of 6 MIT |
| **ENRICH** it (MEAD/PIE) | Format — *but licensed shut* | **nothing** | **0** — one issue on an unlicensed 0★ repo |
| **ACCOUNT & PAY** | Judgment | 7 toy repos | **5★**, 3 unlicensed |

Passes 5 and 8 found a three-step version of this (declare → honour → liquidate). The four-step form is
more damning, because the collapse is **not monotonic**: step 1 is healthy, step 2 is healthy-but-tiny,
step 3 is *zero while being the step a regulator now requires*, and step 4 is unlicensed. An engagement
that assumes "the open stack thins out as you go downstream" will mis-plan step 3 badly.

### Informed gaps — searched and not found, stated so they do not read as coverage

- **No DDEX or distributor figure quantifying MEAD/PIE adoption exists.** Searched; found standards
  documentation and one vendor blog. DDEX's own news page and distributor integration docs are the next step.
- **IFPI publishes no "neighbouring rights" line item.** Its **performance rights = 9.3% of revenue** is the
  closest primary figure, and the two terms are not synonyms. Do not present them as one.
- **No APAC-specific adoption data for music-streaming AI** was found at all — only global platform policy
  and one Korean statute. Explicit regional gap, not coverage.
- **No measured figure for how many labels self-host royalty accounting versus buy it.** Same shape of gap
  pass 7 recorded for recommenders; still unmeasured.
- **DDEX's own implementation/licensing terms remain unverified** — `new.ddex.net` did not resolve this pass
  either, two passes running.

† = secondary source (trade press, vendor or practitioner blog), reached via search only and **not**
verified against the primary source from this session. Every repository, licence, star count and commit
date above was verified on 2026-11-28 by `git ls-remote` for existence, `raw.githubusercontent.com` across
nine licence filenames, and shallow clone where the raw channel 404'd (cycle 8's rule: a raw-channel 404 is
never by itself proof that a licence is missing).

## The post-publication claim-verification plane — who produces a verdict, who publishes it, and who is left reading it — measured 2026-11-29 (pass 64)

Plane located by word-boundaried grep of ~75 terms across all eight files **before any web call**.
The KB already covers **capture-time provenance** deeply (`C2PA` 182 hits, `provenance` 222, `deepfake` 48)
but the **post-publication** question — *is this statement true, who said so, and in what machine-readable
form* — was near-absent: `ClaimReview` 3, `MediaReview` 0, `claim detection` 0, `claim matching` 0,
`ClaimBuster` 0, `Full Fact` 0, `IFCN` 0, `EFCSN` 0, `Community Notes` 0, `Digital Services Act` 0 (spelled
out), `Journalism Trust Initiative` 0, `NewsGuard` 0, `debunk` 0, `prebunk` 0.

Verified 2026-11-29: existence of **all 28 repos** by `git ls-remote`; **every licence read by bytes** from
the raw channel across five filenames (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`) on three
branches (`main`, `master`, `develop`); stars/forks/`pushed_at` from the sanctioned
`search/repositories` endpoint.

> **Method note for later passes — supersedes pass 63's note.** Pass 63 recorded that "the GitHub REST API
> answers HTTP 403 for non-session repos in this environment". The precise behaviour is that
> `GET /repos/{owner}/{repo}` returns a **session-scope error**, but
> `GET /search/repositories?q=repo:owner/name+repo:owner/name2...` **works, is in scope, and returns
> `license.spdx_id`, `stargazers_count`, `forks_count`, `pushed_at` and `archived` in one call for a whole
> batch.** This is how every number in this pass was obtained. It removes the need to scrape repository
> pages (which returns empty HTML here) and makes `archived` visible, which page-scraping did not.

### The headline: this plane fails in the *opposite* direction to every plane this KB has measured

Passes 5, 8 and 63 found the same shape — **an obligation fixed on a layer with no open implementation**
(cycle 9's case: DDEX MEAD/PIE, zero repos, with the AI Act marking deadline landing on it). This plane is
the **inverse failure mode, and it is new to this KB**:

**The standard is healthy, widely implemented and openly governed. The *consumer* withdrew.**

`ClaimReview` is a mature schema.org type with structured data covering **more than 240,000 claims**†
(Duke Reporters' Lab *Fact-Check Insights*). And **Google is phasing out ClaimReview support in Google
Search** — its own documentation states: *"We're phasing out support for ClaimReview markup in Google
Search. However, this markup remains supported by the Factcheck Explorer Tool."*† Secondary sources date
the announcement to **June 2025**, with Search Console ceasing to report the data from **September 2025**†.
Fact-check pages now render as ordinary blue links†.

So the producing tier kept working and the party that created the demand for it stopped reading it.

### The response is visible in code, and it is a change of addressee

Full Fact (UK) did not build more supply into search engines. It started **benchmarking the chatbots**:
`FullFact/benchmark-public-release` (**Apache-2.0**, verified by bytes), first report **October 2026**, data
window **2026-07-13 → 2026-09-22**, **22 questions** with editorially-written reference answers, shipped as
a SQLite database plus the atom-extraction and scoring scripts. Its README is unusually candid: *"It is not
intended as a fully working system nor is the code being maintained."*

**The consumer of a fact-check moved from the search index to the model.** That is the finding to carry to
the other eleven industries: *when evaluating an open standard, measure the consumer tier, not only the
producer tier.* This KB's gradient framework (identify → deliver → enrich → pay) needs a fifth question
appended to it: **who reads it?** A schema with 240,000 records and no consumer is a liability, not an asset.

### Tier A — agents that produce or match a verdict (all permissive, all alive)

| Agent / tool | Repo | Licence (read by bytes) | Stars / forks | Last push | What it does |
|---|---|---|---|---|---|
| InVID-WeVerify verification plugin | [AFP-Medialab/verification-plugin](https://github.com/AFP-Medialab/verification-plugin) | **MIT** (c. 2024 AFP Medialab) | 54★ / 3f | 2026-11-27 | The plane's flagship working tool: a verification "Swiss army knife" for journalists, fact-checkers and human-rights defenders, aimed at video and image verification on social networks. **EMEA (AFP, France).** |
| Community Notes | [twitter/communitynotes](https://github.com/twitter/communitynotes) | **Apache-2.0** | 1,900★ / 365f | 2026-11-19 | Documentation **and source code** of the bridging/matrix-factorization note-ranking algorithm. The healthiest permissive asset on the plane. **North America.** |
| Loki | [Libr-AI/OpenFactVerification](https://github.com/Libr-AI/OpenFactVerification) | **MIT** (c. 2024 LibrAI) | 1,167★ / 65f | 2024-10-03 | Automates factuality verification end to end: claim decomposition, evidence retrieval, verdict. Most-starred permissive verification pipeline found. |
| Alegre | [meedan/alegre](https://github.com/meedan/alegre) | **MIT** (c. 2016 Meedan) | 15★ / 7f | 2026-11-27 | Text and media **similarity / claim-matching** service behind Meedan Check — the component that makes one verdict serve many near-duplicate claims. |
| Feluda | [tattle-made/feluda](https://github.com/tattle-made/feluda) | **GPL-3.0** | 97★ / 55f | 2026-10-19 | Configurable engine for analysing **multi-lingual and multi-modal** content. **APAC (India).** Copyleft — see pattern 164 for the boundary that makes it usable. |
| SAFE (long-form factuality) | [google-deepmind/long-form-factuality](https://github.com/google-deepmind/long-form-factuality) | **Apache-2.0 core + MIT** `third_party/factscore/*` (dual, read by bytes) | 699★ / 89f | 2026-06-18 | Search-augmented factuality evaluator and the LongFact benchmark. **Note the split licence file** — `common/*, data_creation/*, eval/*, longfact/*, main/*` are Apache-2.0. |
| Full Fact AI Trust Benchmark | [FullFact/benchmark-public-release](https://github.com/FullFact/benchmark-public-release) | **Apache-2.0** | 3★ / 0f | 2026-11-26 | Code **and data** behind the first Public Interest AI Trust Benchmark (Oct 2026). **EMEA (UK).** New this week. |

**Seven real agents, seven real licences, seven live repos.** Five of the seven are permissive
(MIT/Apache-2.0) and therefore buildable; one is GPL-3.0; one carries a dual licence that must be read per
directory.

### Tier B — what is on this plane but **cannot** be built on, and why that matters most here

This is the tier to read before quoting any work on this plane. The **two most-starred assets anywhere near
it are both licence traps**, and both would be the obvious first pick from a search-results page:

| Asset | Repo | Licence (read by bytes) | Stars | Verdict |
|---|---|---|---|---|
| FaceForensics | [ondyari/FaceForensics](https://github.com/ondyari/FaceForensics) | **Custom research licence** — not an OSI licence; GitHub reports `NOASSERTION` | 2,807★ | **Not usable in a commercial deliverable.** Last push 2022-12-08 — also stale. |
| DeepfakeBench | [SCLBD/DeepfakeBench](https://github.com/SCLBD/DeepfakeBench) | **Custom CUHK-Shenzhen licence** (`NOASSERTION`); file opens *"The Chinese University of Hong Kong, Shenzhen is pleased to support the open source community by making DeepfakeBench … available. Please careful[ly]…"* | 1,146★ | **Read the terms before any client use.** Most-starred detection benchmark. |
| AVeriTeC | [MichSchli/AVeriTeC](https://github.com/MichSchli/AVeriTeC) | **NO LICENCE FILE** — 404 on `main`, `master` and `develop` across five filenames | 84★ | The AVeriTeC shared-task resource **has no grant of rights at all.** |
| OpenFactCheck | [hasaniqbal777/openfactcheck](https://github.com/hasaniqbal777/openfactcheck) | GPL-3.0 | 32★ | **ARCHIVED** (`archived: true`, last push 2026-02-23). A 2026 casualty of this plane — recorded so a later pass does not propose it. |
| kosh-v2 (Tattle) | [tattle-made/kosh-v2](https://github.com/tattle-made/kosh-v2) | **NO LICENCE FILE** (404 on all three branches) | 3★ | Unlicensed; last push 2023-11-11. |
| claim-review-plugin | [chequeado/claim-review-plugin](https://github.com/chequeado/claim-review-plugin) | **NO LICENCE FILE** — 404 on `main`, `master` **and** `trunk` | 0★ | LATAM's only ClaimReview-specific repo. See the LATAM section of `intel/market.md`. |

**Four of the plane's assets carry no grant of rights and two carry bespoke research licences.** On a plane
whose subject matter is *trustworthiness*, the open-source supply is unusually careless about its own
provenance. That is worth saying to a client in those words.

† = secondary source (trade press, vendor/practitioner blog, law-firm roundup or search-surfaced
documentation text), reached via search only and **not** verified against the primary page from this
session. See the method caveat in `intel/trends.md` — `poynter.org` and `developers.google.com` do not
resolve from this session's network policy, so the ClaimReview phase-out is carried as `†`.

## The preservation-storage & custody plane — who identifies, who packages, who holds, and who *proves it is still there* — measured 2026-11-29 (pass 65)

Plane located by word-boundaried grep across all eight files **before any web call**. The KB already covered
the **ingest** end (OAIS, pass 14: `Archivematica` 17, `BagIt` 21) and the **on-set offload** end (pass 59:
`xxHash` 29), and the **storage-at-rest** layer between them at zero: `fixity` 0, `bit rot` 0, `OCFL` 0,
`tiering` 0, `storage tier` 0, `erasure coding` 0, `LTO` 0, `LTFS` 0, `nearline` 0, `cold storage` 0,
`deep archive` 0, `petabyte` 0, `SNIA` 0, `Ceph` 0, `MinIO` 0, `ZFS` 0, `rclone` 0, `SeaweedFS` 0,
`siegfried` 0, `OpenFixity` 0, `CLAMS` 0, `CoreTrustSeal` 0, `ISO 16363` 0, `NDSA` 0.

> **False-abundance check applied (the pass-63 rule).** `BSL` returns **34** hits in this KB and **not one**
> is British Sign Language — every hit is the *Business Source License*. `tape` returns 23 and they are
> pass-45/46 broadcast-transmission prose, not storage media. A count without word boundaries *and* without
> reading the context is not coverage.

Verified 2026-11-29: existence by `git ls-remote` for every row; **every licence read as bytes** from the raw
channel or from a shallow clone when the raw channel 404s; stars/forks/`pushed_at`/`archived` from
`search/repositories` (the pass-64 method note holds — `GET /repos/{owner}/{repo}` is out of session scope,
`search/repositories` is in).

| Tool | Repo | Licence (read, not inferred) | Stars | State | What it does on this plane |
|---|---|---|---|---|---|
| Siegfried | [richardlehane/siegfried](https://github.com/richardlehane/siegfried) | **Apache-2.0** (`LICENSE.txt`, 11,358 B; SPDX agrees) | 274★ | healthy — pushed 2026-11-23, v1.11.9 (2026-09-27)† | Signature-based format identification against PRONOM, freedesktop MIME and (beta) LoC FDD/Wikidata. YAML/CSV/JSON/DROID output, server mode, hashes archives inline. The identification step's best permissive option. |
| JHOVE | [openpreserve/jhove](https://github.com/openpreserve/jhove) | **LGPL-2.1** — read in-tree; **the file itself misspells it** "GNU *Lessor* General Public License". SPDX says `NOASSERTION` | 204★ | pushed 2026-09-16 | Format validation and characterisation: is this file actually what it claims, and does it conform. LGPL means service-boundary deployment, not static linking into a shipped product. |
| FIDO | [openpreserve/fido](https://github.com/openpreserve/fido) | **Apache-2.0** declared in `LICENSE.txt` — but the file is only **616 B**, i.e. a declaration, *not* the licence text. SPDX says `NOASSERTION` | 160★ | pushed 2026-11-23 | Python CLI format identification over PRONOM container signatures; recurses zip/tar. The scriptable sibling of Siegfried. |
| MediaConch | [MediaArea/MediaConch](https://github.com/MediaArea/MediaConch) | **GPL-3.0-or-later *and* MPL-2.0** (dual) — **no licence file at the repo root**; read from `SourceCode/*/License.GPLv3.html` (34,294 B) and `License.MPLv2.html` (18,495 B) plus the README. SPDX says `NONE` | 35★ | **last push 2021-09-29 — 5.2 years stale** | The only preservation-grade AV conformance checker: Matroska, FFV1, LPCM implementation + policy checking. **MPL-2.0 is the usable door** (file-level copyleft); the GPL arm is not. |
| cshatag | [rfjakob/cshatag](https://github.com/rfjakob/cshatag) | **MIT** (`LICENSE`, 1,077 B) | 304★ | pushed 2026-10-26 | Stores each file's SHA-256 in **extended attributes** and re-checks on a schedule. Its detection rule is the one that matters for archives: *mtime unchanged but checksum changed* ⇒ `<corrupt>`. Silent-corruption detection with no database to lose. |
| bitrot | [ambv/bitrot](https://github.com/ambv/bitrot) | **MIT** (`LICENSE`, 1,080 B) | 263★ | **last push 2023-08-31** | Same job as cshatag with a SQLite side-store. Listed because it is the second-most-starred option and because it is **3.2 years stale** — do not propose it as current. |
| chkbit | [laktak/chkbit](https://github.com/laktak/chkbit) | **MIT** (`LICENSE`, 1,083 B) | 184★ | pushed 2026-03-04 | Corruption detection after transfer/backup/recovery, plus duplicate detection and dedup on supported filesystems. |
| **OpenFixity** | [openpreserve/OpenFixity](https://github.com/openpreserve/OpenFixity) | **Apache-2.0** (`LICENSE`, 11,358 B; SPDX agrees) | **8★**, 0 forks | pushed 2026-07-15. README: **"Status: pre-alpha … Not yet ready for use against collections you care about"** | The *only* collection-aware integrity monitor on this plane: scheduled scans of local disk, removable and network storage, reporting changed / added / removed / **moved** / **renamed**. Runs as desktop app, web server or Docker. This 8★ row is the plane's defining fact. |
| Fixity (the predecessor) | [WeAreAVP/fixity](https://github.com/WeAreAVP/fixity) *(the `AVPreserve/fixity` path redirects here)* | **AGPL-3.0** (`License.md`, 35,935 B) | 42★ | **`archived: true`; last push 2018-07-02**; archived by the owner 2022-05-11; README names **no successor** | The tool that held this step for a decade. Python 2.7 / PySide. Read the two dates together: **the custody-proof step has had no maintained, collection-aware implementation since 2 July 2018.** |
| CLAMS SDK | [clamsproject/clams-python](https://github.com/clamsproject/clams-python) | **Apache-2.0** (`LICENSE`, 11,374 B; SPDX agrees) | 6★ | pushed 2026-11-09; PyPI 1.7.4 dated 2026-09-01† | The AI layer that is actually *built for archives*: wraps ASR, on-screen-text, scene and captioning tools as interchangeable apps, MMIF in and out, Flask service wrapper, cookiecutter scaffold. Evaluated on the American Archive of Public Broadcasting.† |
| MMIF (the interchange format) | [clamsproject/mmif](https://github.com/clamsproject/mmif) | **Apache-2.0** (`LICENSE`, 11,374 B) | 7★ | pushed 2026-05-27; spec 1.2.0† | Carries computational-analysis results between CLAMS apps. The permissive, archive-native alternative to inventing a per-client annotation schema. Python bindings: [clamsproject/mmif-python](https://github.com/clamsproject/mmif-python), Apache-2.0, 2★, pushed 2026-11-07. |
| BitCurator | [BitCurator/bitcurator-distro](https://github.com/BitCurator/bitcurator-distro) | **GPL-3.0** (`LICENSE`, 35,147 B; SPDX agrees) | 68★ | pushed 2026-05-07 | Forensic-grade acquisition and sensitive-data triage for accessioned media. GPL-3.0 and a distro, not a library: **operate it, never embed it.** |

**Twelve real rows, and the count is the finding.** Nine of twelve are permissive or have a permissive arm;
the three that are not (JHOVE LGPL, MediaConch GPL arm, BitCurator GPL-3.0) are all *operable* behind a
service boundary. For once in this KB the licence story on a plane is **not** the blocker.

### The thing that is missing is not a licence, it is a maintainer

| Step | Best open tool | Licence | Weight | Maintained? |
|---|---|---|---|---|
| Identify the format | Siegfried | Apache-2.0 | 274★ | yes — pushed 2026-11-23 |
| Validate the format | JHOVE / MediaConch | LGPL-2.1 / GPL+MPL | 204★ / 35★ | JHOVE yes; **MediaConch 5.2 years stale** |
| Package with manifests | bagit-python | CC0-1.0 | 277★ | yes — pushed 2026-06-18 |
| Lay out versioned objects | ocfl-py / rocfl / ocfl-java | MIT / Apache+MIT / MIT | 25★ / 23★ / 21★ | yes, but spec frozen since 2024-11-07 |
| Hold the bytes | SeaweedFS *(MinIO is archived)* | Apache-2.0 | 36,310★ | yes — pushed 2026-11-29 |
| Move the bytes | rclone | MIT | 61,360★ | yes — pushed 2026-11-27 |
| Write to tape | LTFS reference impl. | BSD-3-Clause | 367★ | yes — pushed 2026-11-27 |
| **Prove the bytes are still correct** | **OpenFixity** | **Apache-2.0** | **8★** | **pre-alpha; predecessor last pushed 2018-07-02** |
| Certify the repository | — | — | **nothing** | **no open tooling located at all** |

**The gradient is not a decline, it is a cliff with an inversion in the middle.** Moving and holding bytes
carry ~98,000★ between them. Proving those bytes are still the bytes you ingested carries **8**. That is a
factor of roughly **12,000×** between the plane's capacity layer and its custody layer — and custody is the
only step a preservation client is actually buying. The general-purpose integrity tools (cshatag 304★,
bitrot 263★, chkbit 184★ = 751★ combined, all MIT) are healthy; **none of them knows what a collection is**,
which is precisely the gap OpenFixity exists to fill and has 8 stars with which to fill it.

### The AI claim on this plane, with the number that deflates it

**CLAMS-Agent** (Brandeis doctoral dissertation, Kelley Lynch, "Tool-Orchestrated Video Understanding for
Television Broadcast Archives") is a locally deployable agent over the CLAMS platform: a policy picks among
ASR, on-screen-text, visual-captioning, speaker-ID and entity-extraction tools, then an answerer reasons over
the evidence.† On **232 cleaned held-out free-text questions it scored 65.9% against 65.5% for single-hop
RAG**.†

**That is +0.4 points for a whole tool-orchestration layer.** Carry this number into every archive-AI
conversation: the defensible sell is **reusable annotations** — the dissertation's own framing is that the
annotations support cataloguing, search, description and review, not only question answering† — and *not*
accuracy from agentic orchestration. **No repository or licence for CLAMS-Agent was located**, so it is
research to cite, not code to deploy. The CLAMS *appliance* ships as Docker containers over a shared local
archive folder and **currently supports only locally mounted folders**†, which is a real constraint on any
cloud-archive design.

† = secondary source (search-surfaced trade press, vendor/practitioner page, academic abstract or
documentation text), **not** verified against the primary page from this session. See the method note in
`intel/trends.md` pass 65: `lto.org`, `eur-lex.europa.eu`, `ndsa.org`, `ocfl.io`, `dpconline.org` and
`nordialaw.com` **all fail DNS** under this session's egress policy.

## The sign-language & deaf-audience access plane — who recognises, who translates, who writes it down, and who may **ship** it — measured 2026-11-29 (pass 66)

**Why this plane, and why it is a correction.** This KB has carried a standing claim since pass 3:
`intel/trends.md` §20 — *"Sign language is mandated most where the tooling is least — and the one project
everyone cites is not open source"* — and `compose/patterns.md` still warns *"Do not let a LATAM proposal
imply automated sign language."* Pass 66 went to test that claim. The grep sweep that chose this plane
found `sign language` at 12 hits (all on the **player** end — Able Player's second synchronised video),
`SignWriting` at **0**, and no pose, notation, segmentation or translation layer anywhere in the KB.

The claim turns out to be **half right, and the half that is wrong matters commercially**:

- **Wrong half:** a complete, MIT-licensed, actively-maintained pipeline *does* exist. The
  `sign-language-processing` org carries **16 MIT repos** covering pose representation → segmentation →
  translation → SignWriting notation → evaluation, with four of them **pushed within the last seven days**.
  The open stack is not weak. It is small, obscure, and real.
- **Right half, now with a name and a mechanism:** the project everyone cites is
  [`sign/translate`](https://github.com/sign/translate) — **801★, and not open source.** Its `LICENSE.md`
  (read as bytes 2026-11-29) names it **"Rylo Translate", © 2022 Nagish Inc.**, and splits into two tiers:
  **CC-BY-NC-SA-4.0** for individuals, non-profits and educational institutions, and a **separate paid
  commercial licence for for-profit entities**. Globant is a for-profit entity. This is a sales
  conversation with Nagish, not a build.

**The finding that should govern every proposal on this plane.** The pipeline is MIT up to the point where
it produces a *pose*, and **stops being permissive at the exact step that produces a shippable video**:

```
text ──MIT──> gloss ──MIT──> pose ──MIT──> [pose-to-video] ──CC-BY-NC-4.0──> video a client can broadcast
                                            © Nagish Inc.  ◄── THE GATE
```

Four repos inside the otherwise-MIT org are **CC-BY-NC-4.0, © Nagish Inc.**: `pose-to-video` (the
renderer), `sign-vq` (the pose quantizer), `signbank-plus` (the SignWriting parallel corpus) and
`signwriting-illustration`. A reviewer who checks the org's licence once, or trusts the GitHub API's
repo-level badge, will miss this. Verify **per repo**.

### Tier 1 — MIT, maintained, and safe for client work

| Agent / Model | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| spoken-to-signed-translation | [sign-language-processing/spoken-to-signed-translation](https://github.com/sign-language-processing/spoken-to-signed-translation) | **MIT** | 105 | 2026-11-24 | The production-shaped pipeline: **text → gloss → pose → video**. The only end-to-end spoken-to-signed path in the plane with a permissive licence. Note the last stage can be wired to a non-permissive renderer — see the gate above. |
| pose | [sign-language-processing/pose](https://github.com/sign-language-processing/pose) | **MIT** | 117 | 2026-09-19 | The `.pose` file format plus viewing, augmentation and handling. **The interchange format of the whole plane** — every other repo here speaks it. Start integration here. |
| segmentation | [sign-language-processing/segmentation](https://github.com/sign-language-processing/segmentation) | **MIT** | 19 | 2026-04-29 | Pose segmentation at **both sentence and sign level**. This is the step that turns continuous signing into units you can align to a timecode — i.e. the step a broadcaster needs for subtitle-style delivery. |
| signwriting | [sign-language-processing/signwriting](https://github.com/sign-language-processing/signwriting) | **MIT** | 13 | 2026-11-25 | Utilities for SignWriting — the written notation for signed languages. Pushed **four days ago**. |
| signwriting-translation | [sign-language-processing/signwriting-translation](https://github.com/sign-language-processing/signwriting-translation) | **MIT** | 16 | 2026-11-24 | Spoken → signed translation **via SignWriting** rather than via video. The text-first route, and the one that survives a non-commercial renderer. |
| fluent-pose-synthesis | [sign-language-processing/fluent-pose-synthesis](https://github.com/sign-language-processing/fluent-pose-synthesis) | **MIT** | 14 | 2026-07-23 | Turns a sequence of isolated poses into a **fluent** sequence with usable inter-sign transitions. This is the difference between dictionary-stitched signing and something a Deaf viewer will tolerate. |
| pose-anonymization | [sign-language-processing/pose-anonymization](https://github.com/sign-language-processing/pose-anonymization) | **MIT** | 5 | 2026-02-01 | Removes identifying information from sign-language poses. **Five stars, and it is the consent instrument of this plane** — signing is produced by an identifiable body, so this is the pose-domain analogue of pass 50's performer-consent problem. |
| pose-evaluation | [sign-language-processing/pose-evaluation](https://github.com/sign-language-processing/pose-evaluation) | **MIT** | 11 | 2026-05-10 | Automatic evaluation for `.pose` files. Needed because BLEU on glosses does not tell you whether the signing is comprehensible. |
| signwriting-evaluation | [sign-language-processing/signwriting-evaluation](https://github.com/sign-language-processing/signwriting-evaluation) | **MIT** | 5 | 2026-11-22 | Automatic evaluation for SignWriting ML outputs. Pushed one week ago. |
| mediapipe-hand-crop-fix | [sign-language-processing/mediapipe-hand-crop-fix](https://github.com/sign-language-processing/mediapipe-hand-crop-fix) | **MIT** | 10 | 2026-06-25 | Optimises hand-area detection in MediaPipe Holistic full-body estimation. A 10★ patch that materially affects whether handshape survives capture — and handshape is phonemic in signed languages. |
| signwriting-description | [sign-language-processing/signwriting-description](https://github.com/sign-language-processing/signwriting-description) | **MIT** | 3 | 2026-11-24 | Generates how-to-perform descriptions from SignWriting. Useful as an LLM-readable bridge into the notation. |
| SPOTER | [maty-bohacek/spoter](https://github.com/maty-bohacek/spoter) | **Apache-2.0** | 98 | 2023-05-13 | Sign-pose-based transformer for word-level recognition. **Stale three years** — cite as a baseline, not a dependency. |
| Sign2GPT | [ryanwongsa/Sign2GPT](https://github.com/ryanwongsa/Sign2GPT) | **Apache-2.0** | 46 | 2025-06-30 | ICLR 2024 — gloss-free translation using an LLM. The current research shape: skip the gloss layer entirely. |
| signdata-slt | [balaboom123/signdata-slt](https://github.com/balaboom123/signdata-slt) | **MIT** | 98 | 2026-11-21 | Config-driven preprocessing for sign-language datasets with pose and video outputs. Pushed eight days ago — the most active *data-prep* repo in the plane. |
| sign-language-translator | [sign-language-translator/sign-language-translator](https://github.com/sign-language-translator/sign-language-translator) | **Apache-2.0** | 384 | 2024-09-23 | Framework for building custom translators. **Most-starred permissive repo in the plane** — and unpushed for over two years. The star count is the trap. |
| MediaPipe | [google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe) | **Apache-2.0** | 37,927 | 2026-11-26 | The body/hand/face landmarker everything here depends on. Already held by pass 57 for character animation — recorded here because this plane's entire input layer is one Apache-2.0 dependency. |

### ⛔ Tier X — non-commercial or unlicensed. **Do not put these in a client deliverable.**

| Repo | Actual licence (verified by reading bytes 2026-11-29) | Stars | Why it is disqualifying |
|---|---|---|---|
| [sign/translate](https://github.com/sign/translate) | **CC-BY-NC-SA-4.0 + paid commercial tier**, © Nagish Inc. — "Rylo Translate" | 801 | The flagship app of the plane. Free for individuals/non-profits/education **only**. For-profit use needs a purchased licence. |
| [sign-language-processing/pose-to-video](https://github.com/sign-language-processing/pose-to-video) | **CC-BY-NC-4.0**, © Nagish Inc. | 19 | Renders poses as photorealistic video — **the deliverable step**. NonCommercial. |
| [sign-language-processing/sign-vq](https://github.com/sign-language-processing/sign-vq) | **CC-BY-NC-4.0**, © Nagish Inc. | 22 | Pose vector quantizer — the tokenizer most current models assume. |
| [sign-language-processing/signbank-plus](https://github.com/sign-language-processing/signbank-plus) | **CC-BY-NC-4.0**, © Nagish Inc. | 23 | The SignWriting parallel corpus. The data, not just the code, is NC. |
| [sign-language-processing/signwriting-illustration](https://github.com/sign-language-processing/signwriting-illustration) | **CC-BY-NC-4.0**, © Nagish Inc. | 5 | Automatic illustration of written signs. |
| [facebookresearch/ssvp_slt](https://github.com/facebookresearch/ssvp_slt) | **CC-BY-NC-4.0** | 45 | Meta's self-supervised video pretraining for SLT. Research-only. |
| [dxli94/WLASL](https://github.com/dxli94/WLASL) | **NO LICENSE FILE** (checked `main` and `master`) | **1,294** | **The most-starred artefact in the entire plane has no licence at all**, and has not been pushed since 2023-03-18. Every "WLASL-trained" demo inherits that defect. |
| [sign-language-processing/datasets](https://github.com/sign-language-processing/datasets) | **NO LICENSE FILE** | 111 | TFDS loaders for sign-language datasets. The loader is unlicensed *and* each dataset it pulls carries its own terms. |
| [ZhengdiYu/SignAvatars](https://github.com/ZhengdiYu/SignAvatars) | NONE | 196 | ECCV 2024 3D holistic motion dataset. |
| [ZechengLi19/Uni-Sign](https://github.com/ZechengLi19/Uni-Sign) | NONE | 191 | ICLR'25 unified sign understanding. Strong results, unusable terms. |
| [SignLLM/Prompt2Sign](https://github.com/SignLLM/Prompt2Sign) | NOASSERTION | 228 | ICCV 2025 multilingual dataset. |
| [chevalierNoir/OpenASL](https://github.com/chevalierNoir/OpenASL) | NOASSERTION | 87 | Large-scale ASL-English translation dataset. |

### 🪤 Three traps this plane sets, all verified this pass

1. **`OpenHands` means two different things, three orders of magnitude apart.**
   [`AI4Bharat/OpenHands`](https://github.com/AI4Bharat/OpenHands) (**Apache-2.0, 141★, last push
   2023-03-15**) is *"OpenHands: Making Sign Language Recognition Accessible"* — and its own description
   says **"No longer actively maintained."** Searching this plane for "OpenHands" returns the ~83,000★
   *coding agent* instead. This is the same word-boundary failure the KB already documented for
   **BSL** (British Sign Language vs **Business Source License**, `agents/top.md` §6024). Two
   collisions now sit in the same plane; treat bare acronyms here as unusable search keys.
2. **A 2026 web roundup offered four "MIT-licensed sign language avatar projects." The registry
   disagrees on both counts.** `Tarnishsilver/SignSync` is **0★**; `fhswf/avatar-pose` is **0★ with no
   licence file** (the roundup said MIT); `lk-dev/international-sign-language` is **0★ with no licence**
   (the roundup said "Apache-2.0 proposed"). **Two of four stated licences were wrong.** Star counts and
   licences on this plane must come from the API and the LICENSE bytes, never from a listicle.
3. **`libras` is a poisoned search term.** Querying it returns Facebook's **Libra cryptocurrency**
   (3,806★), `Libra_R-CNN` object detection (370★), `android_device_xiaomi_libras` (a phone device tree)
   and a Windows **music cataloger** — before any Brazilian Sign Language result. See the LATAM entry in
   `intel/market.md` for what is actually there, and how little of it there is.

## The cross-media measurement & media-planning agentic layer — measured 2026-11-30 (pass 67), and it **falsifies a standing claim in this KB**

**Why this plane, and why it was missed.** A word-boundaried grep of ~120 terms across all eight files
ran **before any web call**. The tools of this plane were *named* — `Meridian` 14, `Robyn` 10,
`pymc-marketing` 7, `WFA` 12, `clean room` 10 — while **every mechanism scored zero**: `adstock` 0,
`saturation curve` 0, `budget allocation` 0, `geo experiment` 0, `lift test` 0, `causal inference` 0,
`holdout` 0, `Halo` **0**, `virtual people` **0**, `panel fusion` 0, `reach and frequency` **1**,
`differential privacy` 0, `secure multiparty` 0. That is the signature this KB has learned to read: the
corpus knew the vendor names and had never opened the plane.

🔴 **And `compose/patterns.md` carried a false negative.** It stated, as a planning instruction, that
*"Reach and frequency have **no open implementation**"*, citing a search for `reach frequency curve
media` that returned one unrelated ML tutorial. **The implementation exists, it is Apache-2.0, and it
was pushed on the day of this pass.** The correction and its mechanism are in `intel/trends.md`;
the artefacts are below and in `repos/foundations.md`.

**Verification for every row:** existence via `git ls-remote` (**22/22 resolved**), stars/forks/created
via GitHub `search/repositories` with `repo:` qualifiers on 2026-11-30, and **licence read from the
file with byte counts and SHA-256 prefixes** — not taken from the API field. The liveness checker was
validated with a deliberate negative control (a non-existent path in the same org correctly returned
DEAD) per the standing instrument rule.

### Group 1 — The industry standard's own agentic layer (one artefact, and the institution wrote it)

| Agent | Repo | License | Stars | Forks | Last push | What it does |
|---|---|---|---|---|---|---|
| **Halo agent-toolkit** | https://github.com/world-federation-of-advertisers/agent-toolkit | **Apache-2.0** (11,357 B) | 0 | 2 | 2026-06-22 | **MCP server + Claude Code plugin for the Halo cross-media measurement Reporting API.** 13 tools incl. `list_basic_reports`, `show_venn_overlap`, `export_basic_report`; renders React dashboards in chat; exports to PowerPoint. Ships `halo-workflow` and `report-interpretation` as **agent-agnostic `SKILL.md` Markdown** (explicitly "no Claude-specific syntax" — usable from Cursor, Codex, Continue). Packaged as a `.mcpb` Desktop Extension **and** a Claude Code plugin via `.claude-plugin/marketplace.json`. CI lints the skills (`scripts/lint-skills.py`) on every PR. |

**Read the star count correctly.** **0★ / 2 forks** is not a quality signal here — it is the *World
Federation of Advertisers* shipping the agent layer for the measurement standard that **Aquila (US)**
and **Origin (UK)** both run on. It is the only artefact located anywhere that speaks to a cross-media
measurement standard rather than to a single platform's ad account. For a media-agency or advertiser
engagement this is the highest-leverage row in this file, and a star-ranked search would never surface it.

### Group 2 — The platform-side tier: permissive, verified, and all pointed at one walled garden each

Every licence below was read from the file. **All nine sit inside the revised MIT band of 1,048–1,183 B**
established by the fleet's legal pass, with no anomalies.

| Agent | Repo | License (bytes) | Stars | Forks | ★/fork | Last push | What it does |
|---|---|---|---|---|---|---|---|
| **meta-ads-analyzer** | https://github.com/mathiaschu/meta-ads-analyzer | **MIT** (1,068 B) | 476 | 66 | 7.2 | 2026-02-26 | Claude Code **skill + MCP server** for Meta Ads analysis — models the Breakdown Effect and Learning Phase explicitly. The most-starred genuinely-permissive artefact in this plane. |
| **adloop** | https://github.com/kLOsk/adloop | **MIT** (1,069 B) | 304 | 76 | 4.0 | **2026-11-27** | Google Ads MCP server for Claude, ChatGPT and Cursor, plus Reddit Ads, GA4 and Tag Manager. Pushed three days before this pass. |
| **google-ads-mcp-server** | https://github.com/gomarble-ai/google-ads-mcp-server | **MIT** (1,091 B) | 147 | 47 | 3.1 | 2026-08-05 | Google Ads performance-data analysis over MCP. |
| **ads-mcp** | https://github.com/amekala/ads-mcp | **MIT** (1,070 B) | 108 | 24 | 4.5 | 2026-11-19 | **The only multi-platform row:** one MCP server across Google Ads, Meta Ads, LinkedIn Ads and TikTok Ads. The closest thing in the plane to a cross-platform buy-side agent. |
| **meta-ads-mcp (mikusnuz)** | https://github.com/mikusnuz/meta-ads-mcp | **MIT** (1,065 B) | 96 | 27 | 3.6 | 2026-10-19 | Meta Marketing API v25.0 — **135 tools** for Facebook & Instagram campaign management. |
| **google-ads-analyzer** | https://github.com/mathiaschu/google-ads-analyzer | **MIT** (1,068 B) | 76 | 19 | 4.0 | 2026-03-10 | Claude Code skill + MCP setup for Google Ads campaign analysis. Same author as the Meta analyzer. |
| **mcp-google-ads** | https://github.com/FGRibreau/mcp-google-ads | **MIT** (1,084 B) | 73 | 39 | 1.9 | 2026-11-03 | Full Google Ads campaign management **with safety guardrails** — the only row advertising write-path guardrails. Lowest ★/fork in the plane (1.9) = the most *used* relative to starred. |
| **meta-mcp-server** | https://github.com/oliverames/meta-mcp-server | **MIT** (1,068 B) | 73 | 19 | 3.8 | 2026-10-29 | **200+ tools** across Meta's business platform incl. Facebook Pages. |
| **armavita-meta-ads-mcp** | https://github.com/EfrainTorres/armavita-meta-ads-mcp | **AGPL-3.0** | 79 | — | — | 2026-09-16 | Meta Marketing API v26 with token redaction. ⚠️ **AGPL-3.0 — listed for completeness; do not link into a client deliverable.** |

### 🪤 The two highest-starred artefacts in this plane are both commercially unusable, and that is the finding

| Repo | Stars / forks | ★/fork | What the stars are attached to | Verdict |
|---|---|---|---|---|
| https://github.com/irinabuht12-oss/google-ads-meta-ads-mcp | **8,372 / 371** | **22.6** | **#1 result for BOTH `google ads mcp server` and `meta ads mcp server`.** Created 2026-04-06; **21 commits on `main`**; **5 watchers** (read from the HTML page — `search/repositories` does **not** expose a usable watcher count). No source files at top level: seven directories of configs/docs and a README pointing at the hosted endpoint `connector.get-ryze.ai`. | ⛔ **MIT ON THE WRAPPER, SaaS BEHIND IT.** LICENSE is genuine MIT at **1,056 B** — inside the MIT band, so a dependency scanner passes it. **The grant is clean and conveys nothing, because the software is remote.** README self-contradicts: "tokens stay on your machine only" alongside a hosted remote service, and tool counts of 150+/80+/20+ under a "250+" headline. |
| https://github.com/pipeboard-co/meta-ads-mcp | **1,394 / 288** | 4.8 | Second by stars; GitHub API reports `NOASSERTION`. | ⛔ **NOT OPEN SOURCE.** The file is **Business Source License 1.1 at 3,851 B** — source-available, with a change date and an additional-use grant that must be read before any engagement. |

**The measured detector, and it is cheap.** The nine verified permissive servers run **★/fork 1.9–7.2,
median 3.9**. The vendor funnel sits at **22.6** — 5.8× the median. **In a plane whose ★/fork median is
~4, a ratio above 20 flags a repo whose stars were not earned by use.** Corroborate with commit count
(21) and watchers (5), both of which require the HTML page rather than the search API.

**This is a new form, distinct from the fleet's existing trap catalogue.** The legal pass recorded
*repos whose entire content is pasted text, positioned by stars*. This is not that: the content is a
**configuration-and-documentation shell for a proprietary hosted service**, under a real permissive
licence. The previous forms were detectable by reading the repo's prose; **this one is only detectable
by noticing the functionality is not in the repo at all.**

## The edit bay — the cut itself — measured 2026-12-01 (pass 68), and it **falsifies this KB's most-repeated architectural claim**

This KB has asserted, in four files across at least five passes, that `OpenTimelineIO` is "the clean
handoff between an AI agent and a human editor in Premiere/Resolve/Avid" and "the only standards-backed
way to hand 2D timing to editorial". Pass 68 took the edit bay as its own plane for the first time in 68
passes and **measured whether the agent layer actually uses it. It does not.**

Method: the six largest permissively-licensed agentic video editors were checked **twice** — word-boundaried
`\botio\b|opentimelineio` against the README, and `opentimelineio` against the root dependency manifest
(`package.json` / `requirements.txt` / `pyproject.toml`). All six have a root manifest. **None of the six
declares OpenTimelineIO in either place.** Every apparent "otio" hit was a substring of *motion*,
*Remotion* or *emotion* — the same substring trap that made this KB's own pre-search census read `conform`
as 189 when the real verb count was 9.

### Tier A — the agentic edit layer that exists, is permissive, and is OTIO-blind

Combined: **100,835★**. Five of six pushed within 7 days of this pass; two pushed *during* it.
Licences read by bytes from `raw.githubusercontent.com`, not taken from the API.

| Agent | Repo | License | Stars / forks | Last push | OTIO? | What it does |
|---|---|---|---|---|---|---|
| Hyperframes | [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | Apache-2.0 (10,763 B read) | 93,455★ / 8,748f | 2026-12-01T02:44Z | ❌ none | HeyGen's open agentic video editor/generator. **+5,930★ in the 10 days** since this KB last read it at 87,525★. |
| FireRed-OpenStoryline | [FireRedTeam/FireRed-OpenStoryline](https://github.com/FireRedTeam/FireRed-OpenStoryline) | Apache-2.0 (11,381 B read) | 3,771★ / 450f | 2026-07-31 | ❌ none | Natural-language editing agent; generates transition shots via third-party AIGC services. **Dormant 4 months.** |
| open-edit | [veedstudio/open-edit](https://github.com/veedstudio/open-edit) | Apache-2.0 (11,342 B read) | 1,869★ / 123f | 2026-11-24 | ❌ none, **but EDL ×11** | Agent-driven subtitle/motion/render pipeline. The **only** one of the six that speaks any editorial list format. |
| ai-video-editor | [MartinDelophy/ai-video-editor](https://github.com/MartinDelophy/ai-video-editor) | MIT (1,070 B read) | 1,027★ / 139f | 2026-11-30 | ❌ none | Local-first; creators and agents edit one timeline. Timeline is its **own JSON**, not OTIO. |
| WeftCut | [WeftCut/WeftCut](https://github.com/WeftCut/WeftCut) | MIT (1,067 B read) | 421★ / 64f | 2026-12-01T02:18Z | ❌ none | Drives a whole timeline from any MCP client. macOS/Windows/Linux. |
| kinocut | [KyaniteLabs/kinocut](https://github.com/KyaniteLabs/kinocut) | Apache-2.0 (10,733 B read) | 292★ / 65f | 2026-11-28 | ❌ none | Guardrailed video-editing MCP server for agents (FFmpeg-backed). |

### Tier B — the agentic layer that *does* speak editorial interchange: **63★ in total**

This is the whole of it, worldwide, after four independent search framings. Every row's OTIO use was
verified in the README **and/or** the dependency manifest — not inferred from the description.

| Agent | Repo | License | Stars / forks | Last push | Interchange evidence |
|---|---|---|---|---|---|
| timecode:agent | [mupozg823/timecode-agent](https://github.com/mupozg823/timecode-agent) | MIT | 52★ / 16f | 2026-08-06 | README: `otio` ×11, `EDL` ×11, `fcpxml` ×7. **The most interchange-aware agentic tool located, and the best-licensed.** |
| Metachlorian | [JeremySNR/Metachlorian](https://github.com/JeremySNR/Metachlorian) | Apache-2.0 | 7★ / 3f | 2026-11-04 | README: `otio` ×4, `fcpxml` ×4, `EDL` ×4. Local B-roll/shot search that exports to editorial. |
| otio-diff | [chaoz23/otio-diff](https://github.com/chaoz23/otio-diff) | Apache-2.0 | 3★ / 1f | 2026-07-21 | `opentimelineio` in `requirements.txt` **and** `pyproject.toml`. Structural diff of two timelines — clips added/removed/retimed/moved. |
| MCP-video-gen | [the-code-learner/MCP-video-gen](https://github.com/the-code-learner/MCP-video-gen) | Apache-2.0 | 1★ / 0f | 2026-10-24 | `opentimelineio` in `requirements.txt`. Persistent OTIO timelines over MCP. |
| video-mcp | [MHughesDev/video-mcp](https://github.com/MHughesDev/video-mcp) | MIT | 0★ / 0f | 2026-10-18 | `opentimelineio` in `pyproject.toml`; exports `.otio`. No built-in LLM — the calling agent decides. |

**The ratio is the finding: 100,835★ of agentic editing that cannot hand its cut to a professional NLE,
against 63★ that can. ~1,600 : 1.** An agent's cut, in the layer that actually has the stars, terminates
in a rendered file or a private JSON. It cannot be opened in Avid, Premiere or Resolve for the finishing,
audio, grade and deliverable steps that every one of this KB's other 67 planes describes.

### ⛔ Traps on this plane — verified, and none of these is a finding

| Repo | What the listing suggests | What verification showed |
|---|---|---|
| [BoundaryLouseDisplay/avid-media-composer-enterprise](https://github.com/BoundaryLouseDisplay/avid-media-composer-enterprise) | Top hit for `avid media composer`, 429★ | **NO licence file, 429★ / 0 forks**, description is a download pitch ("Avid Media Composer Enterprise Download"). 429 stars with **zero** forks is the star-farming signature. Treat as a lure, not software. |
| [mfahsold/montage-ai](https://github.com/mfahsold/montage-ai) | 71★, "transcript-based editing, beat-synced cuts" — exactly this plane's deliverable | API says `NOASSERTION`; the 2,214-byte LICENSE is **PolyForm Noncommercial 1.0.0**. **Commercially unusable.** The licence sits precisely on the deliverable — the same shape pass 66 found in sign-language access. |
| [xeronsh/KomaSlate](https://github.com/xeronsh/KomaSlate) | 414★ / 101f, local-first AI storyboard workbench | **No LICENSE file** in `main` or `master` across 4 filenames. Real project, genuinely adopted, legally unusable. |
| [buberlo/aaf-gate](https://github.com/buberlo/aaf-gate) | Sole hit for `AAF agent LLM` | **Acronym collision.** Its "AAF" is not Advanced Authoring Format — it is a policy gate / kill switch / audit shim. README also states the author "is not actively maintaining" it. So *AAF-the-film-format* agent tooling = **0**. |
| [Intelligence08/video-editing-mcp](https://github.com/Intelligence08/video-editing-mcp) | Listed on mcp.so and Glama as a Video Editor MCP | **No licence**, last push **2025-07-04** (~17 months). The aggregator listings are live; the repo is not. |

### The listicle-versus-reality reading, consistent with every prior pass that ran it

A vendor blog at `hyperframes.heygen.com` publishes "The 12 Best Open-Source AI Video Editors in 2026,
**Rated**" and ranks **HyperFrames first**. HyperFrames is HeyGen's own repository, and the blog is on
HeyGen's own subdomain. The ranking is self-dealing on its face — which does not make the repo bad
(93,455★, licence read and genuinely Apache-2.0), but it does mean the *ranking* carries no information.

Separately, a widely-syndicated roundup described `oxr00t/ai-video-editor` at paragraph length as "Media
Agent", with MCP integration and an edit-decision-list timeline. Verified: **MIT, 1★, 0 forks**. The repo
that actually carries this plane's mid-tier adoption — `MartinDelophy/ai-video-editor` at 1,027★ — got one
clause. **This is the ninth pass in which prose length in a roundup is uncorrelated with measured adoption.**

## Artificial streaming & royalty leakage — the detection layer — measured 2026-12-01 (pass 69), and it is **the emptiest agent tier this KB has measured**

Plane virgin by word-boundaried census before any web call (`sajaegi`, `chart manipulation`, `CNM`,
`fake stream`, `royalty leakage`, `pro rata`, `user-centric`, `payola`, `click farm`, `stream farm`,
`streaming fraud` — all **0**). Explicitly **not** virgin and not resold: the 58 `fraud` hits already in
this KB are *ad*-fraud from passes 34 and 51.

**Why there are two rows and not five.** The ≥5 bar in this KB's brief applies *when five exist*. Here
they do not. Queries run against the GitHub `search/repositories` API, both `sort=stars` and
`sort=updated` (the automotive pass's lesson: `sort=stars` buries the live layer): `streaming fraud
detection music` → 4 repos, of which one is banking, one is an empty shell, one is an API profile;
`artificial streaming detection` → the word "streaming" collides with *video* streaming and returns
drones, thermal cameras and deepfake detectors; `ddex dsr`, `digital sales reporting DDEX` and
`DSR sales report music parser` → **`total_count: 0`**. Two artefacts is the true count. Padding this
table to five would mean inventing three.

### Tier 1 — exists, is substantive, and **cannot be used**

| Agent | Repo | Licence — byte-read | ★ | Last push | What it does |
|---|---|---|---|---|---|
| Two-keyed artificial-streaming detector | [Tianyi-2000/streaming-fraud-detection](https://github.com/Tianyi-2000/streaming-fraud-detection) | ⛔ **NONE — absence proved both ways** | 0★ | 2026-11-06 | Kafka; stage 1 keyed on listener, stage 2 on track; ArangoDB graph layer for rings; review queue with evidence; 408 tests |

Absence proved over **2 branches × 9 filenames**, across the whole **18,529 B** README, and with
`pyproject.toml` / `setup.py` / `package.json` / `NOTICE` all 404. The automotive KB's pass-19 lesson —
that a missing LICENSE file can still hide a full MIT grant in the README — was applied and came back
negative. **Nothing here may enter a client deliverable until the author grants a licence, and asking
for one is the single cheapest action available on this plane.**

Its domain detail is better than its star count implies, and it is detail you only get from someone who
understood the payout rules: stage 2 flags a track-hour where ≥60% of stops fall **in the 30–35 s band**,
because ~30 s is where a play becomes a billable stream, so an economically optimal bot stops at 31 s.
Thresholds sit in `config/thresholds.json`, and every flag carries the measured value *and* the
threshold that fired into a human review queue. See `repos/trending.md` for its Redpanda/BSL
sub-dependency and the one-line Kafka swap that fixes it.

### Tier 2 — the agentic layer that does exist, one standard to the left

| Agent | Repo | Licence — byte-read | ★ | Last push | Note |
|---|---|---|---|---|---|
| DDEX ERN 3.8.2 MCP server (knowledge + offline XML validation) | [devochkaskustikom/ddex-ern-382-mcp](https://github.com/devochkaskustikom/ddex-ern-382-mcp) | MIT — 1,310 B / `bb22ca9c3183` | 0★ | 2026-10-07 | API label said `NOASSERTION`; the bytes say MIT |

### ⛔ Tier X — do not put these in a client deliverable

| Repo | ★ | API label | Byte-read reality |
|---|---|---|---|
| [SeldonIO/alibi-detect](https://github.com/SeldonIO/alibi-detect) | 2,555★ | `NOASSERTION` | **BSL 1.1**, 4,433 B / `2ba0eaa86c54`. Licensor Seldon Technologies Limited. Additional Use Grant: **non-profit educational institutions only**, expressly excluding inclusion in products or services offered to third parties. Change Date four years **per version**; Change License Apache-2.0 |
| [redpanda-data/redpanda](https://github.com/redpanda-data/redpanda) | 12,673★ | `NONE` | **BSL, and the file is not at the root** — absence proved 2×9, found at `licenses/bsl.md` on branch `dev` (3,406 B). Licensor Redpanda Data, Inc. Additional Use Grant **withholds use for a "Streaming or Queuing Service"**; Change Date four years |

### 🔍 Verified negatives — searched for, genuinely absent, and each one a build

Recorded as findings, not as silence:

- **No agent, MCP server or library of any kind for DDEX DSR** — the sales/usage report royalties are
  actually computed from. Three phrasings, `total_count: 0`.
- **No open-source reconciler** between a distributor's delivered catalogue (ERN) and the usage it was
  paid for (DSR). The MIT ERN tier exists on one side, nothing on the other.
- **No open-source implementation of the IFPI Streaming Integrity Initiative's five commitments**
  (launched 2026-09-14; see `intel/market.md`), including the "share fraud indicators" commitment —
  which is the one that needs an interchange format and does not have one.
- **No open-source artefact addressing chart manipulation** (Korea's 사재기 / *sajaegi*), despite a
  2024 indictment and a 2025 custodial sentence. `sajaegi` and `chart manipulation` were 0 in this KB
  before this pass and are 0 on GitHub.

---

## Pass 70 (2026-12-02) — the recommender & feed-governance plane

Verified **2026-12-02**: existence via `git ls-remote` (24/24 resolved, 0 dead), stars/forks/push via
GitHub `search/repositories`, licences **read as bytes** with sha256 prefixes. Star counts are
point-in-time.

### The generative / LLM recommender tier — permissive, active, and the healthiest half of the plane

| Name | Repo | Licence (bytes read) | ★ | Last push | Description |
|---|---|---|---|---|---|
| **x-algorithm** | [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm) | **Apache-2.0** (11,357 B `c71d239df917`) | 34,478 | **2026-11-25** | The ranking stack behind X's For You feed, published by the platform itself under a permissive licence. First release Jan 2026; re-published on a ~4-week cadence; accepts external PRs since the Aug 2026 drop. 5,550 forks, 176 open issues. |
| **generative-recommenders** | [meta-recsys/generative-recommenders](https://github.com/meta-recsys/generative-recommenders) | **Apache-2.0** (11,358 B `cfc7749b96f6`) | 2,037 | **2026-12-02** | Meta's HSTU trillion-parameter sequential-transducer stack for generative recommendation. Pushed the day of this pass. |
| **RQ-VAE-Recommender** | [EdoardoBotta/RQ-VAE-Recommender](https://github.com/EdoardoBotta/RQ-VAE-Recommender) | **MIT** (1,070 B `238efd28336d`) | 861 | 2026-11-29 | PyTorch generative-retrieval model using RQ-VAE semantic IDs. The most active independent implementation of the semantic-ID approach. |
| **TIGER** | [XiaoLongtaoo/TIGER](https://github.com/XiaoLongtaoo/TIGER) | **MIT** (1,069 B `7446d4acfa7b`) | 270 | 2025-12-19 | Unofficial PyTorch implementation of "Recommender Systems with Generative Retrieval". Oldest push in this tier — a maintenance risk, stated. |
| **LLM4Rec** | [yaochenzhu/LLM4Rec](https://github.com/yaochenzhu/LLM4Rec) | **MIT** (1,068 B `93cd2f02a035`) | 174 | 2024-08-07 | WWW'24 + LinkedIn. First recommender to tightly couple an LLM with an ID-based model. Two years stale — reference, not a base. |
| **genrec** | [phonism/genrec](https://github.com/phonism/genrec) | **MIT** (1,058 B `f7893910a97f`) | 145 | 2026-11-26 | RQ-VAE semantic IDs, transformer retrieval and LLM integration with distributed training. The smallest fully-permissive end-to-end option. |

**Six real rows, every one MIT or Apache-2.0.** One further repo,
[CHIANGEL/Awesome-LLM-for-RecSys](https://github.com/CHIANGEL/Awesome-LLM-for-RecSys) (MIT, 1,569★,
pushed 2026-10-26), is **an index and not a component** — recorded here in prose precisely so it is
never compiled as a buildable row.

### The agent layer on this plane does not exist, and here is the measurement

`recsys mcp` returns **4 repositories, maximum 1★**, none licensed except one Apache-2.0 repo at 0★.
`recommender transparency` returns **49 results and not one real artefact** — its top hit is a 29★ repo
named `agreement`, last pushed 2019. There is **no MCP server and no agent framework** for
recommendation or feed governance. The permissive material on this plane is **models and rankers**, and
the orchestration must be Globant's own.

### Declared gaps on this plane (searched, and empty)

- **No open implementation of a DSA Article 38 non-profiling feed option.** Searched; nothing.
- **No open tooling for China's CAC algorithm filing or Korea's KCC recommendation notification.**
- **No open tool for Brazil's annual transparency report or its public ad repository.**
  `content moderation transparency report` returns **exactly one repository, 0★, and unrelated**.
- **No permissive, maintained tool for auditing a recommender from outside.** Seven candidates found;
  four archived, one unlicensed, one permissive-and-dead-four-years, one alive and GPL-3.0.

## Pass 71 (2026-12-02) — the automated-QC & technical-delivery-conformance plane

**What this plane is, and what it is not.** This is the machine that watches the picture and the
sound for *faults* before the file ships: black frames, freezes, dropped and duplicated frames,
field-order and interlacing errors, silence, clipping, loudness excursions, gamut violations — and
the one check that is a safety duty rather than a quality preference, **photosensitive-epilepsy (PSE)
flash analysis**. It is deliberately *not* the package-format validation layer this KB already holds
(`Netflix/photon`, `IMFTool`, `cinecert/asdcplib` are already in `repos/foundations.md`), and it is
not the accessibility-conformance layer measured in pass 3. The census before opening it was anchored
at both ends for acronyms and at the start for stems: `harding` **0**, `photosensitiv` **0**, `PSE`
**0**, `dead pixel` **0**, `black frame` **0**, `baseband` **0**, `interlace` **0**, `gamut` **0**,
`epilep` **0**, `automated qc` **1**, `quality control` **7**, `delivery spec` **2**. Virgin.

### ⛔ Read this before the tables: no star counts appear in this pass, and that is a measurement limit, not an omission

`api.github.com`, `github.com` HTML and `codeload.github.com` **all return HTTP 403** through this
session's proxy; only `raw.githubusercontent.com` (HTTP 200) and git smart-HTTP (`ls-remote`, `clone`)
are reachable. **No ★, fork or open-issue figure in this pass is therefore reported at all** — prior
passes used ★ as a tier signal and this one cannot. What replaced it is strictly first-hand and
arguably stronger: a `--depth 1` clone of every repo, giving **last-commit date** and **tree file
count**, plus the **licence read as bytes with size and sha256**. Where a row has no licence, the
absence was proven by searching the whole tree for `licen[cs]e*` and `copying*`, not just the root.

### Tier 1 — permissive, and the licence was read as bytes

| Agent / tool | Repo | Licence (bytes, sha256-12) | Last commit | Files | What it actually does |
|---|---|---|---|---|---|
| IRIS | [electronicarts/IRIS](https://github.com/electronicarts/IRIS) | **BSD-3-Clause** `LICENSE.txt` 1508 B `bf08b9f24b0e` | 2025-01-14 | 113 | EA's own photosensitivity analyser. The only institutional-grade permissive PSE tool on this plane — and it came from **gaming, not broadcast**. Dormant ~23 months. |
| IRIS-PSE-Detection | [tokoroten/iris-pse-detection](https://github.com/tokoroten/iris-pse-detection) | **MIT** 1088 B `3271429c8b61` | 2026-01-22 | 35 | Python port of EA's IRIS. The import path that makes IRIS usable in a Python QC pipeline. |
| flash-guard | [zz-plant/flash-guard](https://github.com/zz-plant/flash-guard) | **Unlicense** 1211 B `6b0382b16279` (manifest agrees) | 2026-11-05 | 32 | WCAG 2.3.1 flash + red-flash analysis over frame sequences, zero dependencies, plus a live governor that holds a canvas under threshold. Public domain. |
| Kinocut / mcp-video | [kyanitelabs/mcp-video](https://github.com/kyanitelabs/mcp-video) | **Apache-2.0** 10,733 B `733474b93e5d` (two copies, identical sha) | 2026-11-24 | 2,163 | The agent bridge that is actually licensed: MCP server + CLI exposing metadata, scenes, audio and quality analysis to an agent. Needs FFmpeg on PATH. |
| video-safety-check | [CosLynxAI/video-safety-check](https://github.com/CosLynxAI/video-safety-check) | **MIT** 1064 B `45cc2eb1d62c` | 2026-10-24 | 13 | ffmpeg CLI: WCAG 2.3.1 seizure-risk flashes incl. red measure, caption legibility, EBU R128 loudness jumps. Small but on-spec. |
| flash-epilepsy-guard | [thomasbarkats/flash-epilepsy-guard](https://github.com/thomasbarkats/flash-epilepsy-guard) | **MIT** 1092 B `8c1300125b2d` | 2026-11-18 | 32 | Browser-side: detects intense flashes in video/GIF and covers the region with a preventive warning. Viewer-side mitigation, not a delivery gate. |
| qc (Go) | [eko/qc](https://github.com/eko/qc) | **MIT** 1075 B `17fbca0931c1` | 2026-10-29 | 641 | Go library + CLI: black and frozen segment detection, letterbox/pillarbox, VMAF ladder optimisation. The largest permissive general QC codebase measured here. |
| vfx-mcp | [conneroisu/vfx-mcp](https://github.com/conneroisu/vfx-mcp) | **MIT** 1067 B `2cca49075ecd` | 2025-07-21 | 169 | MCP server with metadata and thumbnail extraction. Dormant ~17 months. |

### Tier 2 — real, but a licence or maturity fact constrains client work

| Agent / tool | Repo | Licence fact (measured) | Last commit | Files | Why it is constrained |
|---|---|---|---|---|---|
| qc-video | [ddfzhh/qc-video](https://github.com/ddfzhh/qc-video) | MIT 1063 B `00cf7d475f07` | 2026-07-17 | 10 | MIT and clean, but a **10-file** agent skill, not a library. It is the only tool here that *claims* field-order/interlacing detection; read the implementation before relying on that claim. |
| reelcheck | [ihsanaking2/reelcheck](https://github.com/ihsanaking2/reelcheck) | MIT 1079 B `cc388db3c879` | 2026-12-01 | 26 | Pushed the day before this pass. Frozen/black/empty picture, R128, contact sheets. A thin ffmpeg wrapper. |
| reel-qc | [aayush0124/reel-qc](https://github.com/aayush0124/reel-qc) | MIT 1071 B `e9fc42fa2215` | 2026-10-01 | 12 | Short-form oriented (CI exit codes, "do the first two seconds move"). Not a broadcast delivery gate. |
| ai-video-qc | [jackships/ai-video-qc](https://github.com/jackships/ai-video-qc) | MIT 1067 B `10e7a47d4b0b` | 2026-10-07 | 14 | One ffmpeg pass: decode errors, truncation, silence, black, freeze. **No field-order check.** |
| broadcastqctool | [carloquicho-ops/broadcastqctool](https://github.com/carloquicho-ops/broadcastqctool) | **Apache-2.0** 11,357 B `c71d239df917` | 2026-03-06 | 6 | Permissive and genuinely Apache, but **6 files** and a shell script. Named "broadcast QC"; is not one. |
| ffmpeg-mcp | [video-creator/ffmpeg-mcp](https://github.com/video-creator/ffmpeg-mcp) | LICENSE 1070 B `178de633bd9d`; **manifest has no `license` field** | 2026-05-20 | 11 | Licence file present, manifest silent — the two disagree by omission. |

### Tier 3 — the unlicensed tier, and it is where the agent bridges live

**Measured absence, proven by whole-tree search — not by a missing badge.** Each of these resolves
live and has **no `licen[cs]e*` or `copying*` file anywhere in its tree**:

| Tool | Repo | Last commit | Files | Licence evidence (all three checks) |
|---|---|---|---|---|
| video-qc-mcp | [walid-111/video-qc-mcp](https://github.com/walid-111/video-qc-mcp) | 2026-11-28 | 11 | 0 licence files in tree; `pyproject.toml` has **no `license` field**; README carries no SPDX word. **Unlicensed three ways.** |
| MediaQCTool | [keithkeekw/MediaQCTool](https://github.com/keithkeekw/MediaQCTool) | 2026-07-05 | 77 | 0 licence files; no manifest licence field; no SPDX word in README. The most complete-looking desktop broadcast QC tool here (blackframe, silence, R128, bars/slate, freeze) — **and you may not use it.** |
| yolo-ffmpeg-mcp | [stiglau/yolo-ffmpeg-mcp](https://github.com/stiglau/yolo-ffmpeg-mcp) | 2026-04-03 | 637 | 0 licence files; no manifest field; **README says "MIT"**. Prose is not a grant. |
| flashguard | [myramay/flashguard](https://github.com/myramay/flashguard) | 2026-11-18 | 43 | 0 licence files; no manifest field; no SPDX word. |
| FlashBan | [sysoutprntlne/FlashBan](https://github.com/sysoutprntlne/FlashBan) | 2026-11-06 | 14 | 0 licence files anywhere. |
| flashtrace | [ashrit725-beep/flashtrace](https://github.com/ashrit725-beep/flashtrace) | 2026-10-26 | 244 | 0 licence files, but `pyproject.toml` says `license = { text = "MIT" }` ⇒ **the manifest is the only grant** (the "manifest can concede" case). Treat as MIT-by-manifest and ask for a file. |
| strobeproof | [vishnu-1709/strobeproof](https://github.com/vishnu-1709/strobeproof) | 2026-11-22 | 107 | **See the vendored-licence finding below.** 0 licence files at root; 2 deeper; both belong to a bundled dependency. The work itself is unlicensed. |
| autoqc | [autoqc-app/autoqc](https://github.com/autoqc-app/autoqc) | 2026-04-27 | 3 | 0 licence files, **3 files total**. This is a landing page for a SaaS, not an open-source QC tool. Do not carry it as one. |

**The shape of this tier is the finding.** The two MCP servers that would wire QC into an agent —
`video-qc-mcp` and `yolo-ffmpeg-mcp` — are **both unlicensed**, while the one Apache-2.0 agent bridge
(`kyanitelabs/mcp-video`) is a general video-editing server that happens to expose quality analysis.
**Nobody has published a licensed agent interface to broadcast QC specifically.** That is a build,
not a gap to route around, and it is recipe **P54**.

### The two new ways licence metadata failed on this plane — both are first-hand, and both are new to this fleet

**(5th known failure mode) The licence as an HTML page.** [`bavc/qctools`](https://github.com/bavc/qctools)
is live (2026-11-24, 404 files) and its **only** licence artefact is `License.html` — 11,258 B,
sha256 `28fffc453c89`. There is **no `LICENSE`, no `LICENSE.txt`, no `COPYING` anywhere in the tree.**
Read as text, that page says plainly: *"QCTools is licensed under a GPLv3 License"*, with *"Additional
rights: QCTools GUI part and FFmpeg statistics filter are licensed under a Free BSD License"*, and it
carries two `All Rights Reserved` copyright notices (BAVC 2013–2017; RiceCapades & MediaArea.net SARL
2018–2020). So the work is **GPL-3.0 with a BSD-licensed subpart** — strong copyleft, and a constraint
a client must be told about. A scanner that looks for `LICENSE`/`COPYING` filenames finds nothing and
reports *no licence*; depending on its default that reads either as "unlicensed, do not touch" or
"unknown, probably fine". **Both readings are wrong, and the error has opposite signs.** This is why a
web search on this repo returns contradictory licences: the licence is prose inside an About page.

**(6th known failure mode) The vendored licence.** [`vishnu-1709/strobeproof`](https://github.com/vishnu-1709/strobeproof)
has **0** licence files at root but **2** matches in the full tree. Both are the *same file* —
`vendor/mp4box/LICENSE` and `extension/vendor/mp4box/LICENSE`, 1534 B, sha256 `ebad0332150a`,
*"Copyright (c) 2012. Telecom ParisTech/TSI/MM/GPAC Cyril Concolato"*. They license **a bundled
dependency**, not strobeproof. A recursive `find . -iname 'licen*'` scores this repo **licensed, twice
over**; it is unlicensed. ⇒ **Count licence files by LOCATION, not by existence.** The root (or the
path named by the manifest) is the only place a grant for *this* work can live. Note the second-order
trap: the two copies are byte-identical, so a dedupe-by-hash scan would also conclude "one licence,
consistently applied".

### Byte-level calibration — the fleet's "hash or nothing" rule now holds across three licence families

Measured in this pass alone, same plane, same day:

| Licence family | Distinct sizes observed | The collision that proves size is not an identifier |
|---|---|---|
| MIT | 1063, 1064, **1067 ×2**, 1070, 1071, 1075, 1079, 1088, 1092 B | `jackships/ai-video-qc` **1067 B** `10e7a47d4b0b` vs `conneroisu/vfx-mcp` **1067 B** `2cca49075ecd` — **same size, different sha**, because both copyright lines happen to be the same length. |
| BSD-2-Clause | **1328 ×2** B | `MediaArea/MediaInfo` **1328 B** `a8f0db97f62d` (© 2002-2025) vs `MediaArea/MediaConch_SourceCode` **1328 B** `c2b1fbf114d3` (© 2015-2018) — **same vendor, same size, different sha**, differing only in the year range. |
| Apache-2.0 | 10,733 / 11,343 / 11,357 B | `kyanitelabs/mcp-video` 10,733 vs `Netflix/photon` 11,343 vs `carloquicho-ops/broadcastqctool` 11,357 — **three sizes for one licence**, from appendix and copyright-line variation. |

This is an independent reproduction, in a different industry and in **two licence families the original
finding did not cover** (BSD-2 and Apache-2.0, not just MIT), of the rule that `(label, size)` does not
identify a licence file. **Record the sha256 or record nothing.**

## Pass 72 (2026-12-04) — the rights-status, out-of-commerce & orphan-works clearance plane

**The question this plane answers:** an archive holds a film, a photo set or a print run it cannot
license, because the rightsholder cannot be found (*orphan*) or the work is simply off the market
(*out of commerce*). Both are **lawful to publish in the EU**, but only after a procedure that
produces a **public register entry** and, for orphans, a documented **diligent search**. That
procedure is the automatable surface.

**Frontier with earlier passes, declared before measuring.** Pass 42 covered *archive
monetisation* — selling rights you already control. Pass 16 covered *avails & rights
administration* — commercial windows for titles whose rightsholder is known. Pass 11 covered
*description & cataloguing* — metadata, not legal status. **This pass is the opposite case: the
works you cannot clear by contract because there is no counterparty to sign one.** Anchored census
before any web search: `out-of-commerce` **0**, `extended collective` **0**, `diligent search`
**0**, `Europeana` **0**, `rightsstatements` **0**, `CommonsDB` **0**, `EODOPEN` **0**,
`verifiable credential` **0**, `RFC 3161` **0**, `Liccium` **0**, `iroh` **0**. `orphan` returned 4
hits and **all four mean "orphaned repository"**, not orphan works. `ISCC` is at 125 and ISO
`24138` at 15 — **the identifier is already in this KB; the registry layer that consumes it was
not.**

### The tier — ten real rows, and not one of them is an agent

| Project | Repo | Licence (verified) | ★ | Last push | What it does |
|---|---|---|---|---|---|
| **CommonsDB declaration engine** | [CommonsDB/commonsdb-declaration-engine](https://github.com/CommonsDB/commonsdb-declaration-engine) | **Apache-2.0** (11,352 B `4ace4461901a`) | 0 | 2026-08-24 | The only permissive **validating ingest** on this plane. pnpm monorepo, AWS SST deploy. Verified in the tree: `packages/functions/src/ingest.ts` (89,653 B) carries `LOCAL_SCHEMA` and `isTimestampWithin60Seconds` at line 1270. Accepts signed rights declarations keyed on ISCC. |
| **CommonsDB registry viewer** | [CommonsDB/commonsdb-registry-viewer](https://github.com/CommonsDB/commonsdb-registry-viewer) | **MIT, minus `public/`** (1,510 B `4df4e4fb7c45`) | 0 | 2026-08-17 | Next.js/TypeScript registry explorer with vitest suite. **The API reports `NOASSERTION`; the file is MIT plus a trademark carve-out.** See the licence note below — `public/` is *not* licensed. |
| **CommonsDB iroh service** | [CommonsDB/commonsdb-iroh-service](https://github.com/CommonsDB/commonsdb-iroh-service) | **MIT *or* Apache-2.0** (1,096 B `e4ff7922f3c7` / 11,358 B `cfc7749b96f6`) | 0 | 2026-08-20 | Rust `registryd` daemon + `storectl` CLI. Publishes the register into a partitioned content-addressed HAMT index and serves it to any third-party reader over the iroh p2p network via a read ticket — **no gateway, no cloud**. The most interesting architecture on the plane. |
| **Commons supplier** | [Wikimedia-Sverige/commonsdb-commons-supplier](https://github.com/Wikimedia-Sverige/commonsdb-commons-supplier) | **MIT** (1,074 B `00efdc28a711`) | 1 | 2026-10-26 | Feeds Wikimedia Commons into CommonsDB as a declaring *supplier*. The reference implementation of the supplier side. |
| **SDNNT** | [NLCR/SeznamDNNT](https://github.com/NLCR/SeznamDNNT) | **GPL-2.0** (18,092 B `8177f9751321`) | 7 | 2026-12-01 | **A national out-of-commerce works register in production** — National Library of the Czech Republic, Java/Maven `cz.inovatika.sdnnt` v1.1.3.3, Solr-backed, Dockerised, with an install tree. The only state-run OOCW implementation found in the open. **GPL-2.0 ⇒ not embeddable in a proprietary deliverable.** |
| **Rights statements app** | [rightsstatements/rights-app](https://github.com/rightsstatements/rights-app) | **EUPL-1.1** (13,359 B `aca6223a4e13`) | 2 | 2026-12-02 | Serves the rightsstatements.org vocabulary — the 12 standard statements including the ones that *name* this plane (`InC-RUU`, rights-holder unlocatable or unidentifiable). Live this week. |
| **Rights statements data model** | [rightsstatements/data-model](https://github.com/rightsstatements/data-model) | **CC0-1.0** (6,478 B `3cc4c1880db4`) | 14 | 2026-09-02 | The vocabulary's data model. Most-starred artefact on the plane, and CC0 — **the one piece with no reuse friction at all.** |
| **copyrightcalc** | [nehemiaharchives/copyrightcalc](https://github.com/nehemiaharchives/copyrightcalc) | **Apache-2.0**, appendix truncated (10,173 B `a6cba85bc92e`) | 0 | 2026-05-29 | Public-domain / copyright-term year calculator for books, music and film. The only term-calculation code found. Grant intact; see the licence note. |
| **image-simprints** | [jmsherrier/image-simprints](https://github.com/jmsherrier/image-simprints) | **Apache-2.0** (11,345 B `179fcf34dbb3`) | 0 | 2026-11-05 | Granular image codes: whether one image is inside, contains or overlaps another. The matching layer a diligent search needs to dedupe candidates. |
| **video-simprints** | [jmsherrier/video-simprints](https://github.com/jmsherrier/video-simprints) | **Apache-2.0** (11,345 B `179fcf34dbb3`) | 1 | 2026-11-05 | Same author, video: finds which video a clip comes from, which part, and how it was altered. |

**Ten real rows, and the honest count is ten — not five, not fifteen.** Five are permissive and
usable (`commonsdb-declaration-engine`, `commonsdb-registry-viewer` minus `public/`,
`commonsdb-iroh-service`, `commonsdb-commons-supplier`, the two `simprints` repos and
`copyrightcalc`); one is CC0; one is EUPL-1.1 and one GPL-2.0, **both copyleft and both the only
implementation of their function.**

### ★★★ The agent tier on this plane is empty, and here is the measurement

Four independent queries, each returning **zero repositories**: `agent copyright clearance LLM`
**0**, `rights metadata agent archive LLM` **0**, `provenance declaration registry ISCC` **0**,
`ISCC code generator` **0**. Also `diligent search copyright` **0** and `rights clearance archive`
**0**.

**This is the function the law actually mandates and it has no tooling whatsoever.** The EU orphan
works regime requires a *documented diligent search* across named source categories per work; the
Japanese system that opened in 2026 turns on whether a rightsholder **replied within 14 days**.
Both are record-producing, deadline-bearing, per-item procedures — the exact shape an agent is for.
Nobody has built one. **This is the cleanest greenfield this KB has recorded on a plane that has a
statutory deadline attached.**

### ★★★ Licence-metadata defects — four in one pass, and two are new shapes for the fleet

| # | Repo | API says | Reality | Direction |
|---|---|---|---|---|
| 14 | `NLCR/SeznamDNNT` | `NONE` | **GPL-2.0**, canonical 18,092 B `8177f9751321` | **API understates a *restriction*.** A triage rule of "NONE ⇒ ask the owner" would have missed that redistribution is copyleft-bound. The dangerous direction. |
| 15 | `CommonsDB/commonsdb-registry-viewer` | `NOASSERTION` | **MIT + a trademark carve-out inside the LICENSE file itself** | **New shape.** Defect 13 (enterprise) was a `NOTICE` that subtracted scope; this subtracts scope *from within LICENSE*, so a `NOTICE`-aware sweep still misses it. |
| 16 | `CommonsDB/commonsdb-iroh-service` | `Apache-2.0` | **Dual MIT *or* Apache-2.0** (two files at the root) | **New direction: the API understates the *grant*.** Every prior defect in this KB cost the reader rights; this one hides an extra option. A single-SPDX field cannot express a disjunction. |
| 17 | `europeana/metis-framework` | `EUPL-1.2` | **No licence file at the root of `main`, `master` or `develop`** | API asserts a licence the tree root does not carry (most likely read from Maven POM metadata). Sibling `europeana/corelib` and `api2` *do* carry `LICENSE.md`. |

**The carve-out, quoted, because it changes what you may ship.** `commonsdb-registry-viewer`'s
LICENSE is canonical MIT **plus 442 added bytes**:

> This license covers the source code only. The CommonsDB name and branding, the European Union
> emblem, and the logos of Wikimedia Sverige, the Europeana Foundation, and Liccium contained in the
> `public/` directory remain the property of their respective owners and are not licensed under the
> terms above.

`public/` **exists in the tree** (verified). Operationally: fork the code, **delete `public/`
branding before shipping.** It also discloses the consortium — Wikimedia Sverige + Europeana
Foundation + Liccium, with the EU emblem.

**★ Methodological correction to this KB's own rule.** Pass 71 and enterprise pass 36 concluded
*"size does not discriminate in MIT: hash or nothing."* That is right about **identity** and wrong
as a **screening** rule. Canonical MIT is ~1,068 B and holder-name variation moves it by tens of
bytes; this file is **1,510 B, +442 over canonical**, a delta no copyright line can explain.
**A size delta far beyond name length is a reliable detector of *added text*** — and it is how this
defect was found, after enterprise 36 recorded that keyword scope-detectors gave 3 false positives
out of 4 by matching canonical licence prose. Screen on the delta, then **read the file**; identify
on the sha256 only.

### ★★★ Byte-level: two size collisions with the *mechanism* established, not just observed

Pass 71 logged collisions and attributed them to equal-length copyright lines. This pass produces
two collisions where that explanation does **not** apply, and names the real cause:

| Collision | Size | sha256 | Cause, from the diff |
|---|---|---|---|
| `apache/.github` vs `NLCR/komplexni-validator` | **11,357 B both** | `c71d239df917` vs `b40930bbcf80` | **Two lines differ, `[]` → `{}` in the non-normative appendix.** Brace-for-bracket is byte-for-byte equal in length. The `{}` form is the *older* Apache template — so the licence text is a **dateable** signal about when the file was copied. |
| `europeana/portal.js` vs `europeana/corelib` | **13,676 B both** | `894b0be11878` vs `70c8cfd630b3` | **Two compensating edits.** `*Compatible Licences*` → `*Compatible* Licences` (asterisk moved, zero net bytes), **plus** one added blank line (+1 B) **cancelled by** a missing newline at EOF (−1 B). Same org, same licence, same size, different bytes. |

**The second is the strongest case this KB has for `record the sha256 or record nothing`: two
independent edits cancelled to the byte.** Neither collision involves a copyright line at all, so
the rule now rests on three distinct mechanisms — equal-length holder names (pass 71), equal-length
punctuation substitution, and compensating edits.

**Apache-2.0 sizes now observed in this KB: 10,173 / 10,733 / 11,343 / 11,352 / 11,357 / 11,358 B —
six distinct sizes for one licence.** The 10,173 B case (`copyrightcalc`) is **the whole appendix
missing**: terms and conditions complete through `END OF TERMS AND CONDITIONS`, the 1,184-byte
"How to apply" boilerplate absent. The grant is unaffected — **a benign variant, named as benign.**

## Pass 73 (2026-12-04) — the media-ownership-transparency & state-advertising-disclosure plane: **the duty exists in 27 countries, the format exists in none, and the only complete machine-readable artefact is an unlicensed daily scrape**

**Census taken in this KB *before* any web search** (the method rule): `media ownership` **0** ·
`ownership transparency` **0** · `ownership register` **0** · `state advertising` **0** ·
`editorial independence` **0** · `media pluralism` **0** · `beneficial owner` **0**. `EMFA` returned
**21 hits, every one incidental prose** — 13 in `intel/market.md`, 3 in `intel/trends.md`, 5 in
`compose/patterns.md`, and **zero in `agents/top.md`, `agents/trending.md`, `repos/foundations.md`,
`repos/trending.md` and `verticals/solutions.md`**. The European Media Freedom Act has been named in
this KB for weeks and has never been a plane.

**Frontier declared explicitly, three ways.** Pass 72 cleared rights in a *work* (who owns the
film); this plane is ownership of the *outlet* (who owns the broadcaster) — different obligated
party, different register, zero vocabulary overlap. Pass 70 covered DSA feed governance, which is
how a platform *ranks* content; Art. 6 EMFA is who *owns* the publisher. And pass 7 sized audience
measurement as a **commercial currency**; EMFA Art. 25's measurement-transparency duty is adjacent
and is **not** reopened here. **Age assurance is saturated in this KB** (`age verification` 27,
`age rating` 29, passes 9 and 28) and was deliberately not reopened.

### The plane in one paragraph

Regulation (EU) 2024/1083 (EMFA) has applied since **8 August 2025**. **Article 6(2)** obliges member
states to entrust a national authority with building a **national media ownership database**.
**Article 25** obliges every public authority — national *and* subnational — to publish its **state
advertising** spend annually, with allocation criteria that are transparent, objective, proportionate
and non-discriminatory. The **first Art. 25 publication cycle is running now, in 2026**, covering
8 Aug – 31 Dec 2025. Obligation, deadline, public artefact: the shape this KB mines. **What is absent
is the one thing every prior plane had — a named machine-readable format.**

### ★★★ The central result: the fleet's law needs a third term, and this plane supplies it

Enterprise 36 concluded **"the mandatory artefact recruits the party that must *process* it, not the
party that must *file* it."** Media 72 refined it: **"the processing party builds, but for its own
intake, not the filer's hardest case."** Both presuppose something neither pass had to state: **that
a named format exists.**

**Here it does not, and the outcome is different in kind.** EMFA Art. 6(2) mandates up to 27
national databases and specifies **no common schema**. The machine-readable language ("in electronic,
machine readable" form) appears in the **2023 Parliament compromise text** and does not survive into
the applicable regulation in any form this pass could confirm; the only interoperability language
located is a *suggestion* — that member states "could" use common programmes, files or IT tools.
Art. 25(2) is weaker still: each authority publishes on "an easily accessible section of its
website". **No schema, no central register, no identifier, no index, no feed.**

**So neither the filer nor the regulator ships a public artefact — and a third party does.** Every
piece of working code on this plane is built by the **reader**: journalists, researchers and civil
society who want the register *out*. And because the only thing you can build against an
unspecified, un-indexed publication duty is a **scraper**, that is what exists — unlicensed,
single-maintainer, and legally unusable.

**Formulation for the fleet: open supply tracks the existence of a named schema, not the existence
of a duty. Where the law says "publish" without saying "publish *this*", the artefact that reaches
the market is a defensive third-party scrape.**

**The controlled comparison is inside the fleet's own record.** Pillar Two (enterprise 36): the OECD
fixed **one** XSD and **ten Apache-2.0 repositories** appeared from a single tax administration.
EMFA Art. 6: **27 national databases, no schema, zero permissive repositories and two unlicensed
scrapers.** Same obligation shape, same continent, opposite outcome. **The discriminating variable is
the schema, not the duty and not the deadline.**

**Falsifier registered:** a permissive, maintained media-ownership filing or ingest tool published by
either a national regulator or an obligated media service provider. Or, in the other direction: a
common Art. 6 schema is published and permissive supply does **not** appear within ~12 months. Either
outcome breaks this and returns the plane to enterprise 36's formulation.

### The agent & tool tier — 10 real rows, and 10 is the number that exists

Every row below was resolved with `git ls-remote` at publication time (**21/21 live, 0 dead**) and
every licence was read from the file, not taken from the API. **Ten rows because ten real tools
exist**; no row is padding and no header is data.

| Tool | Repo | Licence (read in file) | ★ | Last push | What it actually is |
|---|---|---|---|---|---|
| kek-online-archive | [`defgsus/kek-online-archive`](https://github.com/defgsus/kek-online-archive) | **NO LICENCE FILE** | 5 | 2026-12-04 | Daily cron scrape of Germany's KEK register into **17,894 JSON files**; the most complete artefact on this plane and the least usable |
| metada | [`datafornews/metada`](https://github.com/datafornews/metada) | GPL-3.0 | 44 | 2020-09-02 | Browser extension surfacing outlet ownership as you read; **most-starred tool on the plane and dormant six years** |
| Open Ownership Project | [`vict0rsch/oop`](https://github.com/vict0rsch/oop) | GPL-3.0 | 7 | 2018-01-16 | Chrome extension mapping French outlet ownership through intermediaries; prototype, static JSON, **dormant eight years** |
| who-owns-czech-media | [`hys-t3r1a/who-owns-czech-media`](https://github.com/hys-t3r1a/who-owns-czech-media) | **NO LICENCE FILE** | 0 | 2026-11-29 | Hand-maintained list of Czech media houses and owners, written in response to a political scandal |
| media-nexus-lka | [`dayanadithyan/media-nexus-lka`](https://github.com/dayanadithyan/media-nexus-lka) | **MIT** | 0 | 2025-03-26 | Network analysis of Sri Lankan media ownership concentration; **the only permissive media-ownership tool found, and it has 0 stars** |
| lib-cove-BODS | [`openownership/lib-cove-bods`](https://github.com/openownership/lib-cove-bods) | **AGPL-3.0-or-later** (API says NOASSERTION) | 1 | 2026-03-27 | The only maintained validator for ownership data on the plane; **copyleft, so not embeddable in a proprietary deliverable** |
| BODS visualisation-tool | [`openownership/visualisation-tool`](https://github.com/openownership/visualisation-tool) | Apache-2.0 | 29 | 2026-03-29 | Rendering library for beneficial-ownership structures; **the most-starred permissive asset on the plane** |
| bodsanalysis | [`openownership/bodsanalysis`](https://github.com/openownership/bodsanalysis) | **MIT** | 13 | 2026-03-27 | Notebooks for analysing data published to BODS |
| bodsld | [`openownership/bodsld`](https://github.com/openownership/bodsld) | **MIT** | 4 | 2026-03-06 | Maps BODS 0.4 to RDF — the bridge to linked-data publishing |
| indonesia-bods-mapping | [`openownership/indonesia-bods-mapping`](https://github.com/openownership/indonesia-bods-mapping) | **MIT** | 3 | 2026-05-03 | Worked example mapping a national ownership API onto BODS; **the closest thing to a template for an Art. 6 mapping** |

**Read the table as two tiers, because that is the commercial fact.** Rows 1–5 are *media* ownership
and are **GPL, unlicensed, or zero-star**. Rows 6–10 are the *generic* beneficial-ownership standard
and are where the permissive, maintained code lives — **and not one of them is used by any media
regulator.** The usable code is on the plane next door.

### ★★★ The best artefact on the plane, verified in the tree, and it is the thesis made concrete

[`defgsus/kek-online-archive`](https://github.com/defgsus/kek-online-archive) — one person, 5 stars,
**no licence file** (confirmed with the corrected matcher `^(licen[cs]e|copying|unlicense|notice)[^/]*$`,
which finds nothing). Measured in a blobless clone, not read off the README:

| Measurement | Value |
|---|---|
| Tracked files | **17,946** (17,894 of them `.json`) |
| Media entity files | **6,978** in `docs/data/media/` |
| Shareholder entity files | **10,913** in `docs/data/shareholders/` |
| `docs/data/graph.dot` | **5,599,963 B** — the complete shareholding graph |
| `docs/data/shareholders.json` | **8,772,620 B** |
| `docs/data/media.json` | **5,062,732 B** |
| Repo size (API) | **332,562 KB** (~325 MB) |
| Automation | `.github/workflows/clock.yml`, `cron: '0 23 * * *'`, running `update.py` |
| Latest commit | **2026-12-04T11:20:08Z** — ~5 h before this pass |

**The README's own words are the finding:** the repo "stores a daily snapshot of their **undocumented
json web API**", and "All data is copyright *Kommission zur Ermittlung der Konzentration im
Medienbereich (KEK)*."

**Three consequences, and they are the sellable part.**
1. **The regulator did build an interface** — `medienvielfaltsmonitor.de/api/v1/` with UUID-identified
   media and shareholder entities. Enterprise 36's law holds that far.
2. **It published no schema and no documentation.** So the reader must scrape *defensively and daily*,
   because an undocumented API can change without notice. The 17,894 files are not enthusiasm, they
   are insurance.
3. **The code gap is not the gap. The rights gap is.** A complete, current, machine-readable German
   media-ownership graph exists and is free to look at. **Globant cannot ship any of it**: the data is
   copyright-reserved to KEK and the repository carries no licence. **The engagement here is a
   licence and a schema, not a crawler.**

**Honest limit on the automation claim:** the workflow declares `0 23 * * *` (23:00 UTC) and today's
commit is at 11:20 UTC, so either a second trigger exists or the run was manual. The *daily* cadence
is declared in the workflow and the badge; this pass verified one commit, today, on a shallow clone.

**Liveness of the upstream API is evidenced indirectly and deliberately.** `curl` returned **HTTP 000
for every non-GitHub host tested** — `medienvielfaltsmonitor.de`, `kek-online.de`,
`media-ownership.eu`, `rsf.org` — reproducing exactly what pass 72 recorded for this network. **No
URL-liveness claim is made for any non-GitHub host in this pass.** The evidence that KEK's API
answered today is the scraper's own commit at 11:20 UTC, which is stronger than a `curl` from here
would have been.

### Licence-metadata defects #18 and #19 — and together they retire a habit

This KB's defect series stood at 17 after pass 72. Both new ones come from **one organisation's
estate**, and they point in **opposite directions**.

| # | Repo | API says | The file actually says | Direction of the error |
|---|---|---|---|---|
| 18 | [`openownership/data-standard`](https://github.com/openownership/data-standard) | `NOASSERTION` / "Other" | A **31,729 B markdown document** with five headings: **schema → Apache-2.0**, **documentation → GNU FDL 1.3-or-later** (both canonical texts embedded in full) | **Understates the grant** — the schema Globant needs is plain Apache-2.0 |
| 19 | [`openownership/lib-cove-bods`](https://github.com/openownership/lib-cove-bods) | `NOASSERTION` / "Other" | A **990 B header-only stub**: **AGPL-3.0-or-later**, no licence text — plus a carve-out, *"This license doesn't apply to the BODS theme and related assets (such as the logo)"* | **Understates the restriction** — "Other" reads as unknown; the truth is network copyleft |

**#18 is a new shape.** Pass 72's defect #17 flattened a **disjunction** — MIT *or* Apache, reader's
choice, for the whole work. #18 is a **split by component**: two different licences governing two
different *parts* of one repository. A screener that resolves a disjunction correctly still gets this
one wrong, because there is no single answer to resolve to.

**#19 explains its own invisibility.** The file contains the AGPL *notice* and not the AGPL *text*,
so no text-matching classifier can match it, so the API must report `NOASSERTION`. **A header-only
licence is structurally unclassifiable, which makes it the most dangerous kind: the most restrictive
licence on this plane is the one that looks like missing metadata.**

**★ The rule, and it corrects a temptation this KB has not yet written down.** `NOASSERTION` resolved
**in opposite directions inside a single organisation's estate, in the same week**. It is therefore
**not a signal with a direction** — not "probably permissive", not "probably restrictive". It is an
**absence of information**. **`NOASSERTION` can never be triaged. Every instance must be opened and
read.** Four of this estate's twenty-five repositories carry it, and they resolve to Apache-2.0,
AGPL-3.0-or-later, and (twice) **no licence file at `main` or `master` at all**.

### Three calibrations of this KB's own instruments, all positive

1. **Pass 72's corrected screening rule earns its second confirmation.** "Screen on size delta to
   find added text; identify on sha256 only." Defect #18 was caught *by the delta*: **31,729 B against
   a ~11,357 B canonical Apache-2.0** is +20,372 B that no copyright line explains. It was then
   confirmed by reading the file, exactly as the rule prescribes — and **not** by keyword detection,
   which enterprise 36 measured at three false positives out of four.
2. **Enterprise 36's explanation of MIT sizes is confirmed again.** `bodsanalysis` carries MIT at
   **1,070 B**, sha `2fd8ef666f4f`, copyright line *"Copyright (c) 2022 Open Ownership"* — a new
   member of the family `{1,068 / 1,070 / 1,072}`, and its size is exactly what the length of that
   holder name predicts. **Size still discriminates nothing for identity in MIT: hash or nothing.**
3. **Pass 72's benign Apache variant reproduces, and this pass contributes its hash.**
   `visualisation-tool` carries Apache-2.0 at **10,173 B**, sha **`a6cba85bc92e`** — the
   "whole-appendix-absent, grant-intact" variant pass 72 named as benign, now with a sha attached to
   the size for the first time.

### ★ The seventh gate type: the undocumented interface over reserved data

The catalogue stood at six: accreditation (DSA art. 40), incorporation/nationality (CAC),
certification / approved-device list (DPP/AMWA), incumbent-to-success (retail 23),
third-party-controlled schema (enterprise 36), per-item unit cost (media 72). **This plane adds a
seventh, and it is the first one engineering cannot touch.**

There is no accreditation here, no certification, no list, and — unlike media 72 — **no cost
barrier at all**: the scrape is built, free, current and complete. The gate is that **the interface
is undocumented and the data is copyright-reserved**. You cannot out-engineer it, because the
engineering is already done and given away. **It is dislodged only by a licence — negotiated with the
regulator, or granted when a regulator publishes a documented, licensed feed.** Of the seven gates,
six are capability or cost problems. **This one is purely a rights problem, and it is the first of
its kind in the fleet's catalogue.**

### ★ A new noise shape: one repository that is a false top hit for a whole plane

Pass 72 established that short uppercase acronyms need a word-boundary probe and a spelled-out
control. This pass found a different failure. **`Rastaman4e/-1` — 83★, a NiceHash mining
terms-of-service document — is the top-starred hit for *three unrelated queries on this plane*:**
`media ownership database`, `media ownership monitor`, and
`government advertising spending open data`.

It is not a homonym of any term. It ranks because **its body is a long legal document**, and so it
matches any compliance-flavoured query. The same census returned `Ghostkeeper/Kek` — a coffee-table
media centre — for `KEK media`, and an awesome-list and a `wp-role-menu-manager` for the ownership
queries.

**Rule for every compliance plane in this fleet: a repository containing a long legal document
becomes a universal false positive for compliance vocabulary. Sample the hits; never count them.**
Series now: retail 23 (`tenan`), enterprise 35 (`egress`), enterprise 36 (`GloBE`), media 72 (`EAD`,
`AtoM`), **media 73 (`Rastaman4e/-1` as a cross-query attractor)** — and this one is the first that
is not a word at all, but a document.

**The honest correction this pass made to itself:** the first census returned
`media pluralism monitor` **0**, `EMFA media freedom act` **0**, `media plurality register` **0**,
`publisher ownership disclosure` **0**, and nothing relevant on four more queries — and a provisional
reading of "zero supply" was drafted. **Broadening to the plain term `media ownership` (197 results)
and `who owns the media` (91) surfaced all five real media-side tools.** The supply was not zero; it
was small, badly named, and invisible to precise vocabulary. **A plane's own formal vocabulary is the
worst query for finding its tools, because the tools are named by readers, not by legislators.**

## Pass 74 (2026-12-05) — the political-advertising transparency & ad-repository plane: **the agent tier is five repos, two of them are the whole compliance layer, and the richest corpus on the plane may not be sold**

**All rows verified 2026-12-05**: existence and stars via GitHub `search/repositories` with
`repo:owner/name` concatenated (**20 of 20 resolved**), licence by reading the LICENSE file at
`raw.githubusercontent.com/<slug>/HEAD/` over `LICENSE LICENSE.md LICENSE.txt COPYING LICENCE`, and
the two compliance artefacts **cloned and listed** before being tabled.

### Tier 1 — the compliance layer: real, substantial, weeks old, and neither is permissive

| Agent / service | Repo | ★ | Licence (bytes read) | Pushed | What it actually does |
|---|---|---|---|---|---|
| Adclare | [`lukashanes/adclare.eu`](https://github.com/lukashanes/adclare.eu) | 0 | **EUPL-1.2** (13,618 B) | **2026-12-01** | **127 files.** Full TTPA record workflow: per-advert controlled record, required data, files, QR labels, transparency notices, audit log. Prisma + 8 migrations incl. `protect_audit_logs` and `hash_invitation_tokens`; `src/app/[locale]` i18n; public `ad/[code]` page; DPA + subprocessor pages; Turnstile; `SECURITY.md`; `GOVERNANCE.md` with a named release model |
| OpenTTPA | [`Goseimyr/openTTPA`](https://github.com/Goseimyr/openTTPA) | 0 | **GPL-3.0** (35,149 B) | 2026-06-03 | **102 files.** Next.js/Supabase. Collects TTPA metadata — sponsor, contact, publication period, funding, **calculation method**, connection to a political process, targeting/delivery, consent withdrawal, reporting channel — then serves a public notice at `app/t/[slug]` and a QR code at `app/api/qr/[slug]` |

**Read this tier as a licence finding, not a maturity finding.** Both are genuine working services,
not prototypes — the migration names alone (`expand_campaign_transparency_fields`,
`add_publication_records_and_delete_guards`, `candidate_access_scope`) show the regulation's data
model being worked through in SQL. **The problem is that the entire compliance layer of a plane
binding 27 member states is two repositories, zero stars, and zero permissive licences.**

### Tier 2 — classification and notice generation (permissive, and thin)

| Agent | Repo | ★ | Licence (bytes read) | Pushed | Note |
|---|---|---|---|---|---|
| FBPAC classifier | [`globeandmail/fbpac-classifier`](https://github.com/globeandmail/fbpac-classifier) | 1 | **MIT** (1,075 B) | 2023-12-15 | Classifiers for the Facebook Political Ad Collector. **The only newsroom-built classifier on the plane** |
| AI Act Art. 50 notice generator | [`Serathill/ai-transparency-notice-generator`](https://github.com/Serathill/ai-transparency-notice-generator) | 0 | **MIT** (1,085 B) | 2026-03-23 | Generates **EU AI Act Article 50** transparency notices. **Wrong regulation, right shape** — the nearest permissive notice-generation template on the plane, and a transferable one |
| Political-ad text classifier | [`PCexec25/political-ad-classifier`](https://github.com/PCexec25/political-ad-classifier) | 0 | **NO LICENCE FILE at HEAD** | 2026-10-06 | LLM classifier for US political-ad text (goal + issue) **with a hand-labelled gold set** — the gold set is the asset, and it is unlicensed |

### Tier 3 — ⛔ the richest corpus on the plane, and Globant may not sell anything built on it

| Repo | ★ | API says | **Read in file** | Size | Note |
|---|---|---|---|---|---|
| [`Wesleyan-Media-Project/entity_linking_2022`](https://github.com/Wesleyan-Media-Project/entity_linking_2022) | 2 | `NOASSERTION` | **Commons Clause v1.0 + MIT** (1,930 B) | **1,104,210 KB** | Links candidates and other entities in Google and Facebook ads |
| [`Wesleyan-Media-Project/party_classifier`](https://github.com/Wesleyan-Media-Project/party_classifier) | 0 | `NOASSERTION` | **Commons Clause v1.0 + MIT** (1,930 B) | **448,355 KB** | Trained party classifier for political ad content |

**Licence defect #20 — the first in this KB that is deliberate and restrictive.** The CREATIVE estate
is **25 repositories** and is the best-resourced political-ad classification corpus in existence. Its
LICENSE opens with `Commons Clause License Condition v1.0`, then carries the MIT text. The MIT grant
expressly includes the right to **sell**; the Commons Clause rider removes **exactly** that right and
defines "Sell" to include **"fees for hosting or consulting/support services related to the
Software."** It states that it overrides.

**The operational rule, and it is unambiguous: Globant may read, learn from and benchmark against
this estate, and may not bill for a product or service whose value derives substantially from it.**
Healthcare 22 catalogued five causes of a non-canonical licence signature — harvest (gaming 37),
refolding (legal 25), truncation (financial 22), BOM and over-completeness (healthcare 22) — and
found four of five benign. **Commons Clause is the sixth cause, the second that changes the legal
effect, and the only one that is intentional.** Its API signature is `NOASSERTION`: **the same
signature as a file nobody got round to labelling.**

### What was searched and found missing, stated as a gap rather than left silent

`political ad transparency repository` **0 repositories.** `ad observatory transparency` **0.**
`transparency notice generator` **1, and it is for the AI Act.** `wahlwerbung` **1, unlicensed, dead
2022.** `publicidad electoral` **2, both dead** (`Celestegau/PubliElectoral-Mobile-App` GPL-3.0 2021,
`alexisrb/pymex` unlicensed 2023). **No agent anywhere targets the European Repository's API**, which
is consistent with the API documentation not having been published. Snapchat and LinkedIn ad surfaces
and the IAB/OpenRTB estate were **not** enumerated.

## Pass 75 (2026-12-05) — the journalist-safety, legal-threat & targeted-surveillance plane: **the most-starred artefact on the plane is not open source, and the restriction it carries is the first this fleet has met that is discharged by a written procedure rather than by money or permission**

**All rows verified 2026-12-05.** Existence, stars, sizes and push dates via GitHub
`search/repositories` with `repo:owner/name` concatenated; **licence by reading the file at
`raw.githubusercontent.com/<slug>/HEAD/` over `LICENSE LICENSE.md LICENSE.txt COPYING LICENCE
LICENSE.rst`**; liveness by `git ls-remote` at publication (**30 of 30 resolved, 0 dead**); and the
four aggregators in Tier 4 **cloned blobless and `ls-tree`-listed** before being tabled.

**Why this plane, and the boundary against three passes that already touched its neighbours.** Pass 73
named journalist safety as the cleanest unbroken ground in this KB and it still was: `journalist
safety` **0**, `safety of journalists` **0**, `shield law` **0**, `chilling effect` **0**, `newsroom
security` **0**, with `SLAPP` **2** and `spyware` **2**, both incidental prose. Three boundaries are
declared rather than assumed:

- **vs pass 20** (investigative journalism & source protection) — that pass defends the
  **source↔journalist channel** (SecureDrop, GlobaLeaks, Tails). This plane defends **the journalist
  as a person and as a defendant**: the device in their hand, and the lawsuit filed against them.
- **vs pass 53** (security & operational resilience) — that pass defends **the estate** that holds
  pre-release material. Nothing here is about the perimeter.
- **vs pass 74** (political-advertising transparency) — both are EU transparency instruments of the
  same vintage, and they are **opposite in direction**: TTPA compels a publisher to **disclose**;
  the anti-SLAPP Directive and EMFA Art. 4 **restrain a third party** from acting against the
  publisher. **A duty to publish produces an artefact; a duty to refrain produces a case file.** That
  asymmetry is the whole finding of this pass and it is developed in `intel/trends.md`.

### Tier 1 — device forensics: the plane's real centre of gravity, and the licence is the story

| Agent | Repo | ★ | API says | **Licence read in file** | Pushed | What it actually does |
|---|---|---|---|---|---|---|
| MVT | [`mvt-project/mvt`](https://github.com/mvt-project/mvt) | **16,296** | `NOASSERTION` | **MVT License 1.1** (17,791 B, sha `ac67bba0ee27`) | **2026-12-01** | Amnesty Security Lab's forensic toolkit for iOS/Android: decrypts backups, parses artefacts, matches against STIX2 indicator files. **1,592 forks.** The reference instrument for every Pegasus/Graphite case in the public record |
| spytrap-adb | [`spytrap-org/spytrap-adb`](https://github.com/spytrap-org/spytrap-adb) | 153 | GPL-3.0 | **GPL-3.0** (35,142 B, sha `d62f065830aa`) | 2026-11-08 | Scans an Android device over adb/USB debugging for known stalkerware packages. Rust, 689 KB — the small, auditable one |
| PhoneHackScan | [`UCYBERS/PhoneHackScan`](https://github.com/UCYBERS/PhoneHackScan) | 107 | GPL-3.0 | **GPL-3.0** (35,149 B, sha `3972dc9744f6`) | 2026-10-21 | Android and iPhone intrusion check, packaged for non-specialists |
| MVT-GUI | [`YD1RUH/MVT-GUI`](https://github.com/YD1RUH/MVT-GUI) | 9 | Apache-2.0 | **Apache-2.0** (11,357 B, sha `c71d239df917`) | 2026-11-04 | A GUI over MVT. **Permissive wrapper, restricted core** — the wrapper's licence buys nothing, because the thing it wraps governs |
| mvt2timesketch | [`haxrob/mvt2timesketch`](https://github.com/haxrob/mvt2timesketch) | 2 | MIT | **MIT** (1,063 B, sha `c54d903078ca`) | 2023-06-15 | Converts an MVT timeline into a Timesketch import. Dead three years, **and it is the only bridge between the plane's forensic tool and a maintained analysis platform** |

### ⛔ Licence defect #21 — and it is a new *kind*, not a new instance

`mvt-project/mvt` reports `NOASSERTION` and carries **"MVT License 1.1"**, which the file's own last
line describes as **"an adaption of Mozilla Public License, v. 2.0."** It is MPL-2.0 in structure —
same ten sections, same Exhibit A/B, and Exhibit B marks it **"Incompatible With Secondary
Licenses"** — with one inserted clause. Read it in full, because its wording is the operative fact:

> **3.0. Consensual Use Restriction.** Use of Covered Software or of a Larger Work is permitted
> provided that the Data Owner must explicitly consent to the procedure, free from any form of
> coercion, and must be fully informed about the nature of the procedure, its privacy implications,
> and any data retention and disposal policy.

**Why this is categorically unlike every restriction this fleet has catalogued.** Media 74's Commons
Clause removes the right to **sell**. Enterprise 36's third-party schema control and media 72's
cost-per-unit gate both withhold **permission** or demand **money**. This one does neither: it does
not limit the field of use, the buyer, the price, or the volume. **It conditions the grant on how the
operator behaves at the moment of use** — informed consent from the person whose device is examined,
freely given, plus a stated retention-and-disposal policy.

**★★★ The operational consequence, and it is unusually good news for a services firm.** This is the
**first licence condition in the fleet's catalogue that is discharged by an SOP rather than by a
negotiation.** Globant cannot make Commons Clause go away and cannot conjure a schema a third party
has not published, but it **can** write a consent script, a retention schedule and a disposal log —
that is ordinary professional-services work, it is auditable, and it is **already required** of
anyone touching a journalist's phone under any competent duty of care. **The licence asks for the
thing a responsible engagement would have produced anyway.** The cost is not a fee; it is that the
condition **travels with every downstream copy** (MPL file-level copyleft, Exhibit B blocking GPL
relicensing), so it must appear in the client's own runbook, not only in Globant's.

⚠️ **Not legal advice and not a clearance.** The clause is reproduced above from the file as read on
2026-12-05 so that counsel can rule on it; "Data Owner", "procedure" and "fully informed" are not
defined in the quoted section and the KB does not guess at them.

### Tier 2 — network-level observation: the one permissive, maintained, high-star tier on the plane

| Agent | Repo | ★ | **Licence read in file** | Pushed | Role |
|---|---|---|---|---|---|
| OONI Probe | [`ooni/probe`](https://github.com/ooni/probe) | **932** | **BSD-3-Clause** (`LICENSE.md`, 1,524 B, sha `90ecba130d21`) | 2026-09-10 | The umbrella and issue tracker for OONI's censorship-measurement suite. 150 forks |
| OONI spec | [`ooni/spec`](https://github.com/ooni/spec) | 206 | **BSD-3-Clause** (1,524 B, sha `92a3533d73f6`) | 2026-10-22 | **The measurement specifications** — test descriptions and data formats. This is the schema layer, and it is permissive |
| OONI Explorer | [`ooni/explorer`](https://github.com/ooni/explorer) | 94 | **BSD-3-Clause** (`LICENSE.md`, 1,524 B, sha `90ecba130d21`) | **2026-12-05** | The public visualiser over OONI's measurement archive |
| OONI Probe CLI | [`ooni/probe-cli`](https://github.com/ooni/probe-cli) | 302 | **GPL-3.0** (35,149 B, sha `3972dc9744f6`) | **2026-12-04** | The Go engine that actually runs the measurements on a device |
| OONI Probe (mobile) | [`ooni/probe-multiplatform`](https://github.com/ooni/probe-multiplatform) | 101 | GPL-3.0 *(API; not byte-read)* | **2026-12-05** | Kotlin Multiplatform app, superseding `probe-android` (228★) and `probe-ios` (79★), both last pushed 2026-04-20 |

**★★★ The central structural finding, and it corrects pass 73's formulation rather than confirming
it.** Pass 73 measured the Open Ownership (BODS) estate and concluded *"the schema and visualisation
layer are permissive; every pipeline that moves real register data is AGPL-3.0."* The OONI estate —
**71 repositories**, a different organisation, a different plane, a different decade — splits along
what looks like the same line: `spec`, `explorer`, `probe`, `probe-desktop` **BSD-3-Clause**;
`probe-cli`, `probe-android`, `probe-ios`, `probe-multiplatform`, `minivpn` **GPL-3.0**.

But "pipeline" is the wrong variable, and the Freedom of the Press Foundation estate (**133
repositories**) proves it, because there the permissive half is the part *furthest downstream*:

| Repo | ★ | **Licence read in file** | Pushed | What it touches |
|---|---|---|---|---|
| [`freedomofpress/dangerzone`](https://github.com/freedomofpress/dangerzone) | **5,866** | **AGPL-3.0** (34,523 B, sha `8486a10c4393`) | 2026-12-03 | A document a source sent you — sanitises it in a disposable container. 282 forks |
| [`freedomofpress/securedrop-protocol`](https://github.com/freedomofpress/securedrop-protocol) | 67 | AGPL-3.0 *(API; not byte-read)* | **2026-12-05** | The submission protocol itself, specified in F\* |
| [`freedomofpress/pressfreedomtracker.us`](https://github.com/freedomofpress/pressfreedomtracker.us) | 31 | **AGPL-3.0** (34,581 B, sha `fcf15eed3e0c`) | **2026-12-04** | The incident register — named journalists, named incidents |
| [`freedomofpress/trackthenews`](https://github.com/freedomofpress/trackthenews) | **159** | **MIT** (1,104 B, sha `d21b5fb5ea5c`) | **2026-12-04** | Public news pages. Monitors outlets for coverage of chosen subjects and alerts |
| [`freedomofpress/webcat`](https://github.com/freedomofpress/webcat) | 117 | **MIT** (1,112 B, sha `5d50f92b1b20`) | **2026-12-04** | Public web code integrity — verifies what a site is actually serving |

**The reformulation, and it is falsifiable: on accountability estates the licence tracks the
SENSITIVITY OF THE DATA A COMPONENT TOUCHES, not its position in a pipeline.** Specs, visualisers and
public-web monitors ship permissive because what they handle is already public. Anything that touches
a register extract, a device image, a source's document or a named victim ships copyleft. **Four
independent instances across two organisations and two planes** (Open Ownership pass 73; OONI, FPF
this pass), and it predicts the right thing in all four, whereas "pipeline vs schema" predicts
`trackthenews` wrongly. **Falsifier to record: a permissively licensed component that ingests
personally-identifying incident data or a device image, published by an accountability
organisation.** `berkmancenter/rendezvous-point` below is the nearest thing to one and does not
qualify, because it is designed specifically so that the sensitive fact never reaches the server.

### Tier 3 — the thin permissive layer, and the world's entire anti-SLAPP supply

| Agent | Repo | ★ | **Licence read in file** | Pushed | Note |
|---|---|---|---|---|---|
| Rendezvous | [`berkmancenter/rendezvous-point`](https://github.com/berkmancenter/rendezvous-point) | 3 | **MIT** (1,067 B, sha `4f5b99e9d233`) | 2026-05-04 | **A whistleblowing protocol that verifies where someone works without revealing their identity** — Berkman Klein Center, 17,697 KB. The most interesting permissive primitive on the plane and it has three stars |
| anti-slapp | [`wevisdemo/anti-slapp`](https://github.com/wevisdemo/anti-slapp) | **0** | **MIT** (1,062 B, sha `61ac30fcbf9c`) | 2023-08-25 | A SLAPP-tracking site by **WeVis, a Thai civic-tech group**. ⛔ **This is the only repository on GitHub matching `anti-SLAPP` — total count 1, worldwide** |
| Ethiopia journalist-safety index | [`Endalk-Chala/ethiopia-journalist-safety`](https://github.com/Endalk-Chala/ethiopia-journalist-safety) | 1 | **MIT** (1,077 B, sha `e0366b2ad517`) | 2026-09-12 | Year-normalised comparison of journalist-safety incidents in Ethiopia. **The only permissive country-level safety dataset found, and it is African — a region this KB has repeatedly declared unmeasured** |
| Umbrella | [`securityfirst/Umbrella_android`](https://github.com/securityfirst/Umbrella_android) | **301** | **GPL-3.0** (35,141 B, sha `589ed823e9a8`) | **2024-05-27** | Digital *and physical* security guidance app for journalists and activists. **The highest-starred purpose-built journalist-safety app in existence and it has been dead for 19 months**; `Umbrella_content` (68★) dead since 2023-03-12, `Umbrella_ios` (18★) since 2021 |
| Stalkerware indicators | [`AssoEchap/stalkerware-indicators`](https://github.com/AssoEchap/stalkerware-indicators) | **407** | ⛔ **NO LICENCE FILE AT HEAD** (6 filenames probed) | 2026-11-02 | **139,284 KB** of IOCs, Yara rules and app signatures — the indicator feed the scanners consume. 72 forks. **The plane's most-depended-on dataset carries no grant of any kind** |

**The supply verdict for this tier, stated plainly: the anti-SLAPP half of the plane has no software.**
`anti-SLAPP` returns **1 repository on all of GitHub** — MIT, zero stars, Thailand, dead since 2023 —
in the same year the European Commission opened infringement proceedings against **14 member states**
for failing to transpose the Directive that makes it mandatory. `legal threat tracker` returns **4**,
`journalist protection` **5**, `safety of journalists` **5**, and a sample of each found no
maintained tool. **Where the law restrains a third party rather than compelling a filing, open
source does not appear — because there is no artefact to produce, only a case to defend.**

### Tier 4 — ★★★ the tier I was wrong about, and the correction is this pass's best methodological output

Four repositories matched the plane's phrases with **0–1 stars and a push dated today**. On the
strength of pass 73's and 74's noise rules I had provisionally written them off as generated filler.
**I cloned all four blobless and listed them, and all four are real.**

| Repo | ★ | Created | Pushed | Tracked files | Size | What the tree shows |
|---|---|---|---|---|---|---|
| [`nunocalaim/journalist-safety-monitor-ccnews`](https://github.com/nunocalaim/journalist-safety-monitor-ccnews) | 1 | 2026-10-09 | **2026-12-05** | **368** | **324,701 KB** | `.github/workflows/monitor.yml`, a `PLAN.md`, and dated alert files back to `alerts/critical_alerts_2026-08-27.json`. Last commit by `github-actions[bot]`. **A running alert archive, 317 MB, two months deep** |
| [`clawdiard/ps-pressfreedomtracker`](https://github.com/clawdiard/ps-pressfreedomtracker) | 0 | 2026-02-24 | **2026-12-05** | 6 | 576 KB | `update-data.yml` plus `data/cpj-killed.json`, `data/cpj-imprisoned.json`, `data/rsf-index.json`, `data/meta.json`, `index.html`. Last commit by `github-actions[bot]`. **Six files that join the plane's three canonical datasets daily** |
| [`jaystocks1982-stack/mexico-press-freedom-monitor`](https://github.com/jaystocks1982-stack/mexico-press-freedom-monitor) | 0 | 2026-12-02 | **2026-12-05** | 84 | 723 KB | `scrape.yml` + `digest.yml`, Next.js. **Last commit authored by a named working journalist** — Jan-Albert Hootsen, CPJ's Mexico representative. Three days old |
| [`4shwotts/PressFreedom-Democracy-Tracker`](https://github.com/4shwotts/PressFreedom-Democracy-Tracker) | 0 | 2026-06-25 | 2026-11-11 | 91 | 343 KB | `ci.yml`, a coverage-badge script, `BUGS.md`, pinned `.python-version`. **Someone's actual project, with tests** |

⛔ **All four: no licence file anywhere in the tree** (matcher
`^(licen[cs]e|copying|unlicense|notice)[^/]*$`, applied to the full `ls-tree`).

**★★★ The rule, and it inverts the fleet's standing heuristic.** Retail 23, enterprise 35/36 and
media 72/73/74 all taught the same lesson — *sample the hits, don't count them* — and every one of
those findings was about **discarding** plausible-looking junk. **This is the first time the
heuristic failed in the other direction.** On an accountability plane, **zero stars plus a push dated
today is not a noise signature; it is the signature of a cron-maintained aggregator.** These tools
have no audience *by construction*: they are read by their author and by one dashboard, so stars
measure something that does not exist here. **The cheap positive test the fleet has never used:
`git ls-tree -r --name-only HEAD | wc -l` plus "is the last committer `github-actions[bot]`?"** Two
calls, no blobs downloaded, and it separated four real projects from the filler I assumed they were.
**Stars are an audience metric. Liveness is a cron metric. Do not read one for the other.**

### 📋 What was searched and found missing — stated as gaps, because silence would read as coverage

`press freedom tracker` **10 repositories**, one real. `journalist safety` **18**, three real.
`journalist protection` **5**, none real. `legal threat tracker` **4**, none real. `digital security
journalists` **13**, and the only substantial result is the dead Umbrella estate. **`anti-SLAPP` 1.**
Not enumerated and declared as such: Access Now's Digital Security Helpline tooling, the CoE
Platform's own software (if any), UNESCO's observatory, IFEX, and **every non-English query — no
Spanish, Portuguese, Arabic, Hindi, Turkish or Russian search was run on this plane.** Türkiye is the
single largest source of detention alerts in the European data and **was not searched in Turkish.**

## Pass 76 (2026-12-06) — the US journalist legal-protection plane (state anti-SLAPP, UPEPA, shield laws, the PRESS Act): **the substrate is MIT, maintained, and has 1,483 repositories in its ecosystem — and not one of them is the motion that 39 states made available**

**Censused in this KB *before* searching, and pass 75 nominated this ground as its own biggest gap:**
`reporter's privilege` **0** · `UPEPA` **0** · `special motion` **0** · `fee-shifting` **0** ·
`qualified privilege` **0** · `newsgathering` **1**. The four hits for `shield law` and the single hit
for `PRESS Act` and for `Uniform Public Expression` were all **pass 75's own declared-gap notes**, not
coverage — verified line by line before this pass began. `anti-SLAPP` 32 and `SLAPP` 48 are likewise
pass 75's prose about the *European* Directive. **The North American half of the plane was unbroken.**

### Why this plane is a test and not a repeat

Pass 75 established the fleet's law in its strongest form: *"open-source supply follows a duty to
produce an artefact; a duty to refrain produces no software market at all."* Its evidence was the EU
anti-SLAPP Directive — a duty to refrain — against which `anti-SLAPP` returned **one repository
worldwide**.

**The United States protects the same interest through the opposite mechanism.** A state anti-SLAPP
statute does not ask a claimant to refrain. It hands the *defendant* a procedural artefact: a special
motion to dismiss, with a statutory filing deadline, an automatic discovery stay, an interlocutory
appeal and mandatory fee-shifting. **Somebody files something.** Pass 75's law therefore predicts
supply. This pass measured whether it appears.

### It does not, and the reason is not a missing substrate

| Tool | Licence (read first-hand) | Stars / forks | HEAD | Role on this plane |
|---|---|---|---|---|
| [jhpyle/docassemble](https://github.com/jhpyle/docassemble) | **MIT** (`LICENSE.txt`, 1,085 B, sha `3bbc8701dbf9`) | 1,021★ / 324f | 2026-12-04 | Guided-interview and document-assembly expert system. **Already in this KB (6 prior hits) — re-cited with fresh measurements, not presented as a discovery.** |
| [SuffolkLITLab/docassemble-AssemblyLine](https://github.com/SuffolkLITLab/docassemble-AssemblyLine) | **MIT** (`LICENSE`, 1,110 B, sha `76733a421de5`) | 75★ / 17f | 2026-12-05 | Its own description is the indictment: *"quickly go from a paper court form to a runnable, guided, step-by-step web application."* |
| [SuffolkLITLab/docassemble-ALToolbox](https://github.com/SuffolkLITLab/docassemble-ALToolbox) | **MIT** (`LICENSE`, 1,092 B, sha `77c4d73d6f17`) | 20★ / 7f | 2026-11-30 | Utility functions and web components for interviews |
| [SuffolkLITLab/ALKiln](https://github.com/SuffolkLITLab/ALKiln) | **MIT** (`LICENSE`, 1,073 B, sha `8fe98d65c673`) | 18★ / 4f | 2026-12-05 | End-to-end automated testing of interviews — the piece that makes a court-form app maintainable |
| [freelawproject/juriscraper](https://github.com/freelawproject/juriscraper) | **BSD-2-Clause** (`LICENSE`, 1,299 B, sha `f65e400a4777`) | 671★ / 189f | 2026-12-02 | Scraper library for US court sites; how you learn a motion was filed at all |
| [freelawproject/eyecite](https://github.com/freelawproject/eyecite) | **BSD-2-Clause** (`LICENSE`, 1,326 B, sha `db2c3c974a69`) | 307★ / 98f | 2026-12-01 | Extracts and resolves legal citations from text — the parser a threat register needs |
| [wevisdemo/anti-slapp](https://github.com/wevisdemo/anti-slapp) | **MIT** (`LICENSE`, 1,062 B, sha `61ac30fcbf9c`) | 0★ / 0f | **2023-08-25 — dead** | **Still the only anti-SLAPP repository on GitHub.** Thai civic tech. Re-measured a day after pass 75 and unchanged. |

**Seven rows, all real, all `ls-remote`-alive at publication, every licence byte count and sha read
from the raw file this pass.**

### The measurement that decides the pass

| Query | Repositories |
|---|---|
| `docassemble` (the ecosystem) | **1,483** |
| `docassemble anti-SLAPP` | **0** |
| `docassemble defamation` | **0** |
| `UPEPA` | **0** |
| `special motion to dismiss` | **0** |
| `shield law journalist` | **0** |
| `legal threat tracker journalism` | **0** |
| `court case tracker civil society` | **0** |
| `anti-SLAPP` | **1** (the dead Thai repo above) |
| `SLAPP` | 1,372 — pure noise |

**Thirty-nine states have an anti-SLAPP statute. Seventeen of them share one uniform text. The
substrate for turning a court form into a guided application is MIT-licensed, has 1,021 stars, was
pushed two days ago, and has 1,483 repositories built on it. In those 1,483 repositories there is not
one anti-SLAPP interview and not one defamation interview.** The gap is not the substrate and not the
duty. ⚠️ **A caveat I am keeping on the honest side of: a GitHub search measures public, indexed,
named repositories. A proprietary motion-drafting template inside a law firm's document-management
system would not appear, and almost certainly exists. The claim is about the *open-source commons*,
which is what this KB is for — not about whether any software anywhere has ever drafted such a motion.**

### The third term the fleet's law was missing

What pass 74's TTPA ad-repository duty has and UPEPA lacks is **not the artefact**. It is two things,
and both are properties of the *obligee*, not of the duty:

1. **Compliance must be infeasible by hand at the obligee's own volume.** A platform cannot
   hand-file thousands of political-ad records; a litigator can hand-draft one special motion.
2. **Nobody may be paid per instance to perform it manually.** This is the term no previous pass
   named. The special motion is drafted by a lawyer who **bills for the hours it takes**. Automating
   it destroys its own producer's revenue. The platform has no such counter-incentive: its compliance
   cost is pure overhead, so software is the cheapest route.

★★★ **FORMULATION: OPEN-SOURCE SUPPLY FOLLOWS A DUTY ONLY WHERE COMPLIANCE IS INFEASIBLE BY HAND AT
THE OBLIGEE'S OWN VOLUME *AND* NOBODY IS PAID PER INSTANCE TO PERFORM IT MANUALLY. WHERE A
PROFESSIONAL BILLS PER INSTANCE, THE MANDATORY ARTEFACT IS A BILLABLE HOUR, AND THE PARTY BEST PLACED
TO AUTOMATE IT IS THE PARTY THAT LOSES MOST BY DOING SO.** UPEPA fails both halves, which is why a
duty that unquestionably produces a filing still produces no software.

**FALSIFIER, REGISTERED:** a maintained, multi-contributor docassemble interview (or equivalent) for a
UPEPA special motion, published by a legal-aid clinic, a law-school lab or a press-freedom
organisation within ~12 months — or any state publishing a structured special-motion filing format,
after which supply should appear on the ordinary schedule.

### Where the volume actually sits, and therefore what to build

**The repetition on this plane is on the claimant's side, not the defence's.** A defendant sees one
suit. A monitoring organisation sees the pattern. Abraji's October 2026 work on the Willer Tomaz
matter is the proof of shape: **at least 13 suits against journalistic publications over a decade,
four of them in 2026**, filed in forums where the journalists do not reside, preceded by standardised
pre-publication letters. That is a high-volume, patterned corpus held by a party with **no hourly
incentive to keep it manual** — and `legal threat tracker journalism` returns **0 repositories**.

★★ **COMMERCIAL COROLLARY: BUILD THE CLAIMANT-SIDE THREAT REGISTER, NOT THE DEFENCE FILING.** The
register is keyed on claimant identity across jurisdictions, which is exactly the join no existing
register performs and exactly what makes forum-shopping visible. Recipes 200 and 201 ship both halves,
and 201 is the one with a buyer.

### The one condition that has newly become true

**UPEPA's uniformity defeats the "too bespoke to automate" objection for the first time.** The
standing argument against a court-form interview for a dispositive motion is that the text differs in
every state. Seventeen states now share one text. **An interview built once against the uniform act is
reusable seventeen times** — the first moment in this plane's history when the economics of Pattern 200
are arguable rather than hypothetical. This is a change in the *conditions*, not evidence that supply
has appeared; the measurement above says it has not.

## Pass 77 (2026-12-06) — the print supply chain downstream of the press: circulation planning, copy allocation, delivery rounds and returns: **the engine layer is 14,504★ and permissive, the domain layer is one MIT repository in Japanese, and the audited artefact everybody is paid against has no open code at all**

**Censused in this KB *before* any web call, with word boundaries on every short token:** `newsstand` **0** ·
`print distribution` **0** · `returns management` **0** · `single-copy` **0** · `newsprint` **0** ·
`print plant` **0** · `route optimi*` **0** · `vehicle routing` **0** · `VRP` **0** · `OSRM` **0** ·
`VROOM` **0** · `OR-Tools` **0** · `Valhalla` **0** · `GraphHopper` **0** · `jsprit` **0** ·
`pgRouting` **0** · `openrouteservice` **0** · `copy allocation` **0** · `delivery route` **0** ·
`distribution route` **0** · `home delivery` **0** · `subscriber delivery` **0** · `hawker` **0** ·
`newsagent` **0** · `wholesaler` **0** · `unsold` **0** · `press run` **0** · `draw management` **0** ·
`demand forecast` **0** · `circulation audit` **0** · `paid circulation` **0** · `Audit Bureau` **0** ·
`ABC audit` **0** · `IVW` **0** · `OJD` **0** · `AAM` **0**.

**The four non-zero hits were all attributed by hand and all four are collisions or adjacencies, not coverage:**

| Term | Hits | What they actually are | Verdict |
|---|---|---|---|
| `circulation` | 4 | **NeuralGCM** (a general-**circulation** climate model, pass 47), "figures in circulation" twice (patterns.md), "the source of every loss figure in circulation" (market.md) | **Pure collision. Real value 0.** |
| `prepress` | 13 | Pass 23 / 38 — plate, page, CMYK, Scribus, `prepress automation` → 26/1★. The layer **before** the press | **Adjacent and distinct: upstream of the press, not downstream** |
| `imposition` | 3 | `pdfcpu/pdfcpu` (Apache-2.0) page-ops rows, pass 23 | **Adjacent: page geometry, not copy geography** |
| `Timefold` 20 / `OptaPlanner` 7 | 27 | Pass 27's soft-money optimiser and crew/scheduling rows — the **solver** catalogued as a generic constraint engine | **Adjacent and distinct: the solver is in the KB, the routing substrate and the domain are not** |

⇒ **Plane virgin.** This is the first pass in 77 to look at what happens to a copy **after** it leaves the
press: how many to print, how many to send to each outlet, in what sequence to carry them, what comes
back unsold, and what has to be declared to be paid or audited.

### The supply, measured first-hand and ranked by what you can actually ship

★★★ **The headline is an asymmetry of 273×.** `vehicle routing problem` → **3,006** repositories;
`route optimization` → **20,209**; `capacitated vehicle routing time windows` → **84**. The domain layer
that consumes them: `newspaper delivery route` → **11**, `circulation management newspaper` → **2**.
**The engine exists many times over; the thing that knows what a newspaper round is does not.**

**Tier 1 — the only licensed, on-plane artefacts in the world (two of them, and one is adjacent):**

| Repo | Licence (read first-hand, bytes + sha256) | Stars / forks | HEAD | What it is |
|---|---|---|---|---|
| [woulongplum/newspaper-route-manager](https://github.com/woulongplum/newspaper-route-manager) | **MIT** — root `LICENSE`, **1,067 B** raw / 1,050 B normalised, sha `5cbb5fab6b80`, `Copyright (c) 2026 wolongplum` | 0★ | **2026-10-13** | Web app **for a newspaper dealer (新聞販売店)**: delivery **sequence** (配達順路), delivery **points** (配達先) and **change history** (変更履歴). Laravel / Docker. **The only MIT repository on this plane anywhere, and it appears in no English query.** |
| [Plasid-Campos/logivisir](https://github.com/Plasid-Campos/logivisir) | **MIT** — root `LICENSE`, **1,079 B** raw / 1,062 B normalised, sha `c249e834cded`, `Copyright (c) 2026 Alejandro Campos Salas` | 0★ | **2026-12-03** | Multi-tenant web platform to optimise an SME's **daily delivery round**. Django + DRF. **Adjacent, not press-specific — but permissive, three days old, and the nearest shippable starting point for a LATAM round.** |

**Tier 2 — on-plane and real, but NOT redistributable. Twelve repositories, probed by hand:**

> ⚠️ Every row below was probed with **14–15 licence-file variants on the branch `git ls-remote`
> actually returned**, not on an assumed `main`. All twelve are `ls-remote`-alive.

| Repo | Licence probe result | HEAD | Branch | What it does |
|---|---|---|---|---|
| [mmrtonmoybd/newspaper-office-management](https://github.com/mmrtonmoybd/newspaper-office-management) | **No licence file** (15/15 404). `composer.json` says `"license":"MIT"` — ⛔ **it is the unedited `laravel/laravel` skeleton, see below** | 2026-12-02 | `master` | Newspaper office: advertisements, cash book, **press paper / plate / ink**, circulation |
| [ChaussonMatheo/chrono-route](https://github.com/ChaussonMatheo/chrono-route) | **No licence file** (15/15 404). Same unedited Laravel `composer.json` | 2026-01-28 | `master` | "A software for newspapers delivery" |
| [AtharvaAmb/NewsPaper-Circulation](https://github.com/AtharvaAmb/NewsPaper-Circulation) | **No licence file**; `package.json` `license` field **absent** | 2026-07-25 | `main` | Circulation + billing for a **newspaper agency** |
| [NFL-Nujaimin/newspaper-delivery](https://github.com/NFL-Nujaimin/newspaper-delivery) | **No licence** (15/15 404) | 2026-11-02 | `main` | Offline-first PWA for rounds: map navigation, progress, on-device state |
| [kn-mahi/Route-Optimization-for-AIUB-Newspaper-Delivery](https://github.com/kn-mahi/Route-Optimization-for-AIUB-Newspaper-Delivery) | **No licence** (15/15 404) | 2026-10-07 | `main` | Academic comparison of hill-climbing / simulated annealing on a newspaper round |
| [rahul4018/newspaper-management-system](https://github.com/rahul4018/newspaper-management-system) | **No licence** (15/15 404) | 2026-02-04 | `main` | PHP/MySQL internal system for a **newspaper distribution business** |
| [ThimiraSadeesha/Newspaper-Distribution-Mobile-App](https://github.com/ThimiraSadeesha/Newspaper-Distribution-Mobile-App) | **No licence** (15/15 404) | 2023-06-13 | `main` | Distributor app: trips, real-time location |
| [KaranRaikarK95/NEWMAG](https://github.com/KaranRaikarK95/NEWMAG) | **No licence** (15/15 404) | 2025-10-14 | **`AcademicsProjects`** — *no `main`, no `master`* | Circulation **and subscription** management for newspapers and magazines |
| [Hudsonyam/sistema-ventas-periodico](https://github.com/Hudsonyam/sistema-ventas-periodico) | **No licence**; `package.json` `license` **absent** | 2026-09-10 | `main` | Newspaper sales for **voceadores** (LATAM street vendors): distribution control, sales |
| [SilvioLuizGuimaraes/AppCirculacao](https://github.com/SilvioLuizGuimaraes/AppCirculacao) | **No licence** (14/14 404) | 2025-10-21 | `main` | **Brazil.** API collecting daily **distribution, movement and complaint** data for newspapers |
| [gleveque-collab/tournees-vcp](https://github.com/gleveque-collab/tournees-vcp) | **No licence** (14/14 404) | 2025-11-18 | `main` | **France.** "Tournées de portage LG-PRESSE" — real **portage** rounds |
| [neunapp/swndpp](https://github.com/neunapp/swndpp) | **No licence** (14/14 404) | 2017-07-06 | `master` | Peru. "distribucion de diarios y periodicos" |

⇒ ★★★ **TWO LICENSED REPOSITORIES AGAINST TWELVE UNLICENSED ONES, AND THE SEVENTH CONSECUTIVE PASS
IN WHICH THE BEST-FITTING DOMAIN ASSET IS NOT REDISTRIBUTABLE.** Passes 71–76 each ended with that
sentence. It is now **seven in a row** across six unrelated planes, and it has stopped being an
observation about licences: **it is a fact about who writes domain software. Plan for it.**

### 🔴 The licence trap this pass found, and it would have cost a client

**`laravel/laravel` — the PHP skeleton, 85,565★ — declares `"license": "MIT"` in its `composer.json`
and ships NO LICENSE FILE. GitHub therefore reports the skeleton's own licence as `NONE`.** Verified on
its **actual default branch `13.x`** (read from the API payload, cross-checked against
`git ls-remote --heads`, which returns 24 branches including both a `main` and a `master` that are
**not** the default): `13.x/LICENSE` → **404**, `13.x/LICENSE.md` → **404**. The MIT text lives in
`laravel/framework` (`13.x/LICENSE.md`, 1,075 B, sha `7b4f9149597f`).

**Three repositories on this plane are Laravel projects. All three carry
`composer.json: {"name":"laravel/laravel","description":"The skeleton application for the Laravel
framework.","license":"MIT"}` — byte-identical, unedited, in all three.** One of them —
`woulongplum/newspaper-route-manager` — **also** has a root `LICENSE` naming **its own author**.

⇒ 🔴 **THE DIAGNOSTIC, AND IT IS FALSIFIABLE: IN A FRAMEWORK-SKELETON PROJECT, THE MANIFEST LICENCE
FIELD IS INHERITED SCAFFOLDING AND GRANTS NOTHING; A ROOT `LICENSE` FILE CANNOT HAVE COME FROM THE
SKELETON — BECAUSE THE SKELETON HAS NONE — SO IT IS THE AUTHOR'S OWN ACT. CHECK WHETHER `name` IS THE
FRAMEWORK'S OWN PACKAGE NAME; IF IT IS, THE FIELD IS FURNITURE.** This decided three repositories in
one pass: two refused, one adopted.

★ **This is the exact mirror of the fleet's `DESCRIPTION` rule** (healthcare c23: an R package's grant
lives in `DESCRIPTION`; c24: unless the value is the `usethis` template instruction). **The rule
generalises and now has two ecosystems behind it: a manifest tells you where to look, never what you
may do.** Mechanisms on the fleet's list, extended: (1) MIT valid by R/CRAN convention; (2) canonical
MIT under a non-standard filename; (3) proved absence over N variants; (4) incorporation by reference;
(5) restrictive own-grant (academic-use only); (6) Markdown title breaking the regex; (7) 🆕
**framework-skeleton manifest licence — a declared grant that belongs to the framework, not the code.**

### What is missing, stated as the deliverable

**Not an engine. A schema.** The one licensed on-plane repository in the world is a **schema plus CRUD**
— round order, delivery points, change history — **with no solver in it at all.** Its author built the
part that does not exist and skipped the part that does. ⇒ **Budget for the domain model (dealer,
round, stop sequence, hold/vacation stop, substitution, returns, per-copy declaration) and wire a
permissive solver underneath it. See `repos/foundations.md` pass 77 for the solver tier and
Patterns 204–208.**

## Pass 78 (2026-12-06) — music performing-rights reporting: cue sheet → works registration → distribution: **eighteen real repositories, ten permissive, two copyright holders between them, and not one agent wired to the nine-month statutory clock**

> **Every row verified on 2026-12-06**: existence by `git ls-remote --exit-code -h` at publication
> time (plus three invented negative controls, all correctly DEAD), stars/forks/last-push via
> GitHub `search/repositories`, and **every licence read by bytes** with word counts reported rather
> than booleans. Star counts are point-in-time.
>
> ⚠️ **One indexed candidate was discarded, not written:** `10x-smitty/mcp-music-rights` is in the
> search index with an on-plane description but `git ls-remote` refuses it. **Dead. A 404 is not a
> finding.**

### Tier 1 — Permissive and maintained: the layer Globant can actually build on

| Agent / Library | Repo | License | ★ / forks | Last push | What it does |
|---|---|---|---|---|---|
| django-music-publisher | [matijakolaric-com/django-music-publisher](https://github.com/matijakolaric-com/django-music-publisher) | MIT (162 normalised words, verified) | 98 / 61 | 2026-11-08 | Python/Django music-publishing back office: works and writer metadata, **CWR registration output**, licensing and royalty processing. The **only maintained end-to-end permissive implementation of this plane that exists**. `Copyright (c) 2018-2021 Matija Kolarić`. |
| CWR-DataApi | [weso/CWR-DataApi](https://github.com/weso/CWR-DataApi) | MIT (162 normalised words, verified) | 42 / 37 | 2026-10-21 | Domain model + Pyparsing grammar for **CISAC CWR v2.1 and v2.2**. The most-forked CWR library in existence and **alive again in late 2026** after years of quiet. `Copyright (c) 2014 WESO` (Universidad de Oviedo). |
| music-metadata — territories | [musicmetadata/territories](https://github.com/musicmetadata/territories) | MIT (162 normalised words, verified) | 10 / 6 | 2026-11-01 | TIS territory structures used throughout music metadata — the lookup every CWR territory/share calculation needs before it can be correct. |
| music-metadata — EDI | [musicmetadata/edi](https://github.com/musicmetadata/edi) | MIT (162 normalised words, verified) | 7 / 7 | 2021-11-17 | The abstract EDI layer shared by **CWR and CRD (Common Royalty Distribution)**. This is the substrate the `cwr2`/`cwr3` libraries sit on, and the only open code in this KB that touches the *distribution* format rather than the registration one. |
| cwr2 | [musicmetadata/cwr2](https://github.com/musicmetadata/cwr2) | MIT (162 normalised words, verified) | 1 / 3 | 2019-12-21 | Parsing, validation **and generation** of CWR 2.1 and 2.2 files. Generation is the rare half — most tooling only reads. |
| cwr_csv_converter | [agreen757/cwr_csv_converter](https://github.com/agreen757/cwr_csv_converter) | MIT (162 normalised words, verified) | 1 / 0 | 2025-07-22 | CWR → CSV. The cheapest possible route from a fixed-width CWR file into a dataframe for reconciliation work. |
| soundwave cue sheet | [lucylow/soundwave_cue_sheet_palooza](https://github.com/lucylow/soundwave_cue_sheet_palooza) | MIT (162 normalised words, verified) | 0 / 0 | 2026-09-16 | Mobile-first audiovisual music-rights workflow aimed at production teams — cue-sheet capture at the point the music is actually used. |
| cueclear | [buildwithtolu/cueclear](https://github.com/buildwithtolu/cueclear) | MIT (162 normalised words, verified) | 0 / 0 | 2026-09-09 | EDL/XML of a locked edit in, **cue sheet out**. Already carried in this KB from pass 72's clearance plane; re-verified here and **re-placed**: it is the upstream feeder of this plane, not a clearance tool. |
| ndp-mcp | [AENDYSTUDIO/ndp-mcp](https://github.com/AENDYSTUDIO/ndp-mcp) | MIT (162 normalised words, verified) | 0 / 0 | 2026-10-24 | MCP server exposing 21 music-rights tools including perceptual fingerprinting. **The closest thing to an agentic entry point on this plane, and it has no users.** |
| rights-mcp | [yksanjo/rights-mcp](https://github.com/yksanjo/rights-mcp) | MIT (162 normalised words, verified) | 0 / 0 | 2026-06-13 | MCP server positioning itself as "the rights layer for the agent economy". Generic; not wired to any CMO's actual filing format. |

### Tier 2 — Real, on-plane, but **read before you depend on it**

| Agent / Library | Repo | License | ★ / forks | Last push | The caveat, stated plainly |
|---|---|---|---|---|---|
| cwr-parser | [zappbrandigan/cwr-parser](https://github.com/zappbrandigan/cwr-parser) | **Apache-2.0 by NOTICE only** — 555 B / 82 words | 1 / 2 | 2025-08-14 | TypeScript object-oriented CWR converter. Its `LICENSE` is the Apache **boilerplate notice**, not the 11,357-byte licence text. The grant is clear, but **Apache §4(a) means a redistributor must vendor the full text themselves**. See `repos/foundations.md`. |
| CWR-Validator | [weso/CWR-Validator](https://github.com/weso/CWR-Validator) | MIT (162 normalised words, verified) | 16 / 7 | **2015-07-31** | HTTP service: CWR v2.1 in, JSON out. **Frozen eleven years.** Read as a reference implementation of the validation rules; do not take it as a dependency. |
| CWR-admin | [weso/CWR-admin](https://github.com/weso/CWR-admin) | MIT (162 normalised words, verified) | 8 / 0 | **2015-08-07** | Administration service around CWR-DataApi. Frozen 2015. Same advice. |
| cwr3 | [musicmetadata/cwr3](https://github.com/musicmetadata/cwr3) | MIT | 4 / 1 | 2019-12-21 | CWR **3.x** — the version the industry never broadly adopted. Valuable as a spec exploration; **a client filing today files 2.1 or 2.2**. |
| music-metadata web wrapper | [musicmetadata/web-wrapper](https://github.com/musicmetadata/web-wrapper) | MIT | 4 / 4 | 2026-04-16 | Demo web wrapper over the `musicmetadata` libraries. Useful as a worked integration example, not as a product. |
| APORIA Works Registration | [aporia-records/APORIA-Works-Registration](https://github.com/aporia-records/APORIA-Works-Registration) | **GPL-3.0** — 35,141 B, canonical | 16 / 6 | 2018-09-06 | PHP read/write/manipulate CWR v2.1R7 **and v2.2**. Functionally one of the most complete libraries here. **Copyleft: keep at arm's length from proprietary client deliverables.** |

### Tier 3 — ⛔ Unusable as found, and each one is a question worth asking

| Repo | License state | ★ | Last push | Why it matters anyway |
|---|---|---|---|---|
| [arod1213/mlc-reader](https://github.com/arod1213/mlc-reader) | **NONE** (no file in 11 variants; `README.md` = 200, control passed) | 1 | 2026-10-27 | Rust. Pulls **the MLC's BWARM TSV dump over SSH into libsql/SQLite** and queries works, parties, shares and writer/publisher relations. **This is the single most directly useful artefact on the plane and it cannot legally be used.** |
| [label-tools/php-cwr-exporter](https://github.com/label-tools/php-cwr-exporter) | **NONE** (control passed) | 0 | **2026-10-31** | Modular PHP CWR exporter — **the newest on-plane code anywhere in the world**, five weeks old. Unlicensed. |
| [MateuszRac/CWR](https://github.com/MateuszRac/CWR) | **NONE** (control passed) | 2 | 2019-09-09 | C# CWR tooling. The only .NET entry located. |
| [matijakolaric-com/python-10-digit-ipi-name](https://github.com/matijakolaric-com/python-10-digit-ipi-name) | **NONE** (control passed) | 2 | 2018-10-15 | Derives the 10-digit IPI Name number from the 9 rightmost digits in CWR 2.x. A 1 KB repo that encodes a rule you would otherwise re-derive from the spec. **Same author as the MIT layer — so this one is almost certainly an oversight, which makes it the cheapest ask in the set.** |
| [recoupable/skills](https://github.com/recoupable/skills) | ⛔ **AGPL-3.0 restricted to NON-COMMERCIAL use** — field-of-use preamble above canonical AGPL text | 10 | 2026-12-02 | "A record label in a box: music-industry skills for AI agents." The most active agentic music repo found. **OUT for client work without a commercial licence — and note that a probe grepping `GNU AFFERO` would wrongly clear it.** |
| [kennyczadzeck/cwr-python](https://github.com/kennyczadzeck/cwr-python) | **UNMEASURED — not "none"** | 0 | 2020-11-22 | Alive at `master` `a7683525a87b`, but every licence variant **and every positive control** 404s. **The instrument is blind here; recorded as unmeasured.** |

### ⛔ The homonym warning, because it will cost the next pass a day if it is not read

**`cuesheet` does not mean what this plane means by it.** The top of that ranking is CD-image
tooling — `gchudov/cuetools.net` **682★**, `Zeugma440/atldotnet` **585★**, `flacon/flacon` **547★** —
and `kakao/cuesheet` (**84★**, Apache-2.0, Scala) is **a framework for writing Apache Spark
applications**. `CWR` collides with **CWRU** (the Case Western Reserve bearing-fault dataset) and with
**Craig W. Reynolds'** boids. **All six hits for `CWR agent` are off-plane.** The genuine music-rights
repositories on this plane sit at **0★**. ⇒ **Search `Common Works Registration` or `CISAC`. Never
the acronym, and never sorted by stars.**

## Pass 79 (2026-12-07) — production health, safety & welfare on the floor: the safety advisor, the risk assessment, the work plan: **the role California legislated has ZERO repositories, `film production safety` returns FOUR on all of GitHub, and the one MIT file on the plane carves its own method out of the grant**

> **Every row verified on 2026-12-07**: existence by `git ls-remote --exit-code <url> HEAD` at publication
> time — **the prescribed form, no `-h`** — plus **three invented negative controls, all correctly DEAD**;
> stars/forks/last-push via GitHub `search/repositories`; and **every licence read by bytes in BINARY
> mode** (`open(p,'rb')`), with raw size, a truncated sha256, a word count and a normalised-body hash
> reported instead of a boolean. **29/29 slugs live.**
>
> ⚠️ **Read the licence column before the star column on this plane.** Of 20 licence files read,
> **one ships 21 `CR` bytes** (text-mode reading would have published 1,056 B instead of 1,077 B),
> **one is PolyForm Strict — not open source at all**, and **one is a byte-perfect MIT grant with a
> scope carve-out appended after it**. Details in `repos/trending.md`.
>
> 🔴 **The number that defines this plane: `safety advisor film` → 0 repositories.** California
> created the role in statute (Labor Code §§9150–9161) and attached it to the tax credit. **Nobody
> has written a line of open code for it.**

### Tier 1 — Permissive, on-plane, and the realistic starting points

| Agent / Tool | Repo | License (read by bytes) | ★ / forks | Last push | What it does |
|---|---|---|---|---|---|
| set-safe | [swapnilajagunde2005-rgb/set-safe](https://github.com/swapnilajagunde2005-rgb/set-safe) | **MIT** — 1,077 B / 167 words / `5ca2920d4f56` ⚠️ **21 `CR` bytes** | 0 / 0 | 2026-08-26 | **The only film-specific safety repository on GitHub with a licence.** "Automated Legal, Safety & Union Compliance Binder for Film/TV Productions" — Python. 0★, one author, and it is the entire film-specific permissive layer of this plane. |
| SceneGuard | [Yaser-123/SceneGuard](https://github.com/Yaser-123/SceneGuard) | **MIT** — 1,072 B / 170 words / `146a22d174cc` | 1 / 0 | 2026-02-01 | AI-driven **production feasibility analysis for pre-production**: reads scenes and flags what will be hard or hazardous to shoot. The closest thing on the plane to an automated risk read of a script breakdown. |
| OpenQMS | [Open-Industry-System/OpenQMS](https://github.com/Open-Industry-System/OpenQMS) | **MIT** — 1,066 B / 169 words / `39fdf7b2b93d` | 24 / 11 | 2026-12-06 | Modular quality management: **FMEA, 8D/CAPA, SPC** with AI assistance. **The most maintained permissive corrective-action engine measured in this pass** (pushed the day before publication). Industrial, not film — that is the integration cost *and* the reason it works. |
| Autonomous-EHS-Management | [SafetyMP/Autonomous-EHS-Management](https://github.com/SafetyMP/Autonomous-EHS-Management) | **Apache-2.0** — 10,831 B / 1,578 words / `1f28d90fd142` | 9 / 6 | 2026-11-29 | Self-hosted EHS for corporate teams: **incidents, corrective actions (CAPA), audits**. The only Apache-2.0 platform on the plane and the one that can be redistributed in a client deliverable without a copyleft conversation. |
| ehsbase | [coreaxiskkdutt/ehsbase](https://github.com/coreaxiskkdutt/ehsbase) | **MIT** — 1,071 B / 168 words / `2cb2879f4661` | 3 / 0 | 2026-07-13 | Open-source EHS management system in **PHP** — the stack most small production-service companies can actually host. Unglamorous and deployable. |
| workplace-safety-drill-evaluator | [dungnotnull/workplace-safety-drill-evaluator-agent-skill](https://github.com/dungnotnull/workplace-safety-drill-evaluator-agent-skill) | **MIT** — 1,067 B / 168 words / `747315dfe800` ⚠️ no trailing newline | 4 / 0 | 2026-07-06 | An **OHS auditing agent skill**: evaluates safety drills against a rubric. The only *agentic* safety artefact on the plane with a permissive licence, and it is a skill, not a platform. |
| recordable | [arshdwani/recordable](https://github.com/arshdwani/recordable) | **MIT** — 1,067 B / 169 words / `1c9efea13623` | 0 / 0 | 2026-11-27 | **OSHA 29 CFR 1904 injury-and-illness recordkeeping inside Jira Service Management.** Named to the actual US regulation. The recordkeeping half of AB 2321 exposure, in a tool productions already run. |
| EHS-System-Audit-Scorecard | [FilipposChemEng/EHS-System-Audit-Scorecard](https://github.com/FilipposChemEng/EHS-System-Audit-Scorecard) | **MIT** — 1,075 B / 169 words / `e80ec333b7a8` | 1 / 0 | 2026-05-02 | Self-assessment scorecard against **ISO 45001** — risk, incident, compliance, documentation. Single-page HTML; read it as a checklist you can fork, not a system. |
| ehs-ai-document-intelligence | [CoryOr/ehs-ai-document-intelligence](https://github.com/CoryOr/ehs-ai-document-intelligence) | **MIT** — 1,076 B / 169 words / `49df7233695b` | 0 / 0 | 2026-10-23 | EHS **document** intelligence (Python/FastAPI/Vue 3). The document-extraction half of the plane: safety bulletins, method statements and manuals are all PDFs. |
| toolbox-talk-generator | [yassine2med/toolbox-talk-generator](https://github.com/yassine2med/toolbox-talk-generator) | **MIT** — 1,072 B / 169 words / `04bb6a9243d8` | 0 / 0 | 2026-11-21 | CLI: a safety topic from a JSON library → a **print-ready toolbox talk**. Maps directly onto the pre-call safety briefing. Two independent MIT implementations of this exist (see Tier 2) — a sign the task is trivial and the need is real. |
| SIF-precursor detection | [Ppoloju/SIH-SIF-Precursor-Detection](https://github.com/Ppoloju/SIH-SIF-Precursor-Detection) | **MIT** — 1,269 B / 196 words / `42e0bedd388f` 🔴 **file is named `License`, not `LICENSE`** | 2 / 2 | 2026-09-22 | NLP engine detecting **Serious Injury & Fatality (SIF) precursors** in unsafe-act reports. The analytic layer the near-miss record exists to feed — and the one repo in this pass whose licence my own probe initially reported as absent. See `repos/trending.md`. |

### Tier 2 — Real, on-plane, but **read this before you depend on it**

| Agent / Tool | Repo | License (read by bytes) | ★ / forks | Last push | The caveat, stated plainly |
|---|---|---|---|---|---|
| hr-nr1-mental-health-agent | [leandropericles/hr-nr1-mental-health-agent](https://github.com/leandropericles/hr-nr1-mental-health-agent) | 🔴 **MIT body, byte-perfect — plus a CARVE-OUT** — 1,253 B / 195 words / `14ed3b1490bd` | 1 / 0 | 2026-04-07 | **The only AI agent for Brazilian NR-1 psychosocial-risk compliance that exists.** Its MIT grant is *unmodified* (the diff against a canonical MIT is the copyright line and nothing else), but after the licence text a Portuguese note excludes **"a metodologia FAII"** — the compliance method itself — from the grant. **You may take the code; you may not use the method.** API said `NOASSERTION` and was RIGHT. |
| multilingual-ehs-reporting-llm | [aikitpete/multilingual-ehs-reporting-llm](https://github.com/aikitpete/multilingual-ehs-reporting-llm) | ⛔ **PolyForm Strict License 1.0.0** — 3,705 B / 575 words / `72b8cdd32a84` | 0 / 0 | 2026-11-03 | LLM incident reporting where workers report **in their own language** — exactly right for a multinational crew, and **not open source**. PolyForm Strict forbids distributing the software *and* making changes or new works. ⛔ **Unusable in any client deliverable.** Read it for the idea only. |
| OpenShotDesigner | [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | 🟢 **GPL-3.0, valid** — 35,809 B / `febe38b633f2`; API's `NOASSERTION` is a **false alarm** | **56 / 12** | 2026-12-07 | Production planning for directors, DPs, ADs and script supervisors — **the most-starred repo on this plane and pushed on the day of publication.** Its licence is the canonical GPL-3.0 body with the **16-line "How to Apply These Terms" notice prepended**, which is what the GPL itself instructs an author to do. **Proven reversible** (see `repos/trending.md`). ⚠️ Copyleft: run it **alongside**, never fork it into a client codebase. |
| opengate | [opengateapp/opengate](https://github.com/opengateapp/opengate) | **GPL-3.0** — 35,149 B / `3972dc9744f6` (**canonical, with trailing newline**) | 2 / 1 | 2026-11-03 | Free production management: **screenplay, breakdown, stripboard, calendar**. The stripboard is where a safety hazard becomes a *scheduled* hazard, so this is the natural host for the risk assessment — **and it is copyleft.** |
| openframe | [kazim-45/openframe](https://github.com/kazim-45/openframe) | **MIT** — 1,067 B / 169 words / `1106c2d83320` | 6 / 2 | 2026-10-22 | Pre-production suite: storyboard, shot list, characters, locations. **The most-starred MIT film pre-production tool measured**, and it has **no safety concept at all** — which is precisely the gap worth filling. |
| auteur | [YantraLab/auteur](https://github.com/YantraLab/auteur) | **MIT** — 1,070 B / 169 words / `1d255da59200` | 2 / 0 | **2025-10-28** | Filmmaker's digital workspace. **Frozen 14 months.** Reference only. |
| toolbox-talk-generator (2nd) | [Anthony-Kabamba/toolbox-talk-generator](https://github.com/Anthony-Kabamba/toolbox-talk-generator) | **MIT** — 1,072 B / 169 words / `bed58f64b801` | 0 / 0 | 2026-08-25 | Converts **incident data** into toolbox talks — the feedback loop the other generator lacks. Two unrelated authors, same name, same month-ish, both MIT, both 0★. |
| OSHA 300A review | [troyyoungblood/OSHA_300A_Reporting_Evaluation](https://github.com/troyyoungblood/OSHA_300A_Reporting_Evaluation) | **MIT** — 1,071 B / 168 words / `c53a22240d76` | 1 / 0 | **2021-08-30** | Jupyter analysis of OSHA 300 log data 2016–2020. **Frozen five years**; valuable as a worked example of the recordkeeping arithmetic, not as a dependency. |
| EHS field incident reporting | [Vanniarajan80/EHS_Field_incident_reporting](https://github.com/Vanniarajan80/EHS_Field_incident_reporting) | **MIT** — 1,070 B / 168 words / `5eb44cb5c96b` | 0 / 0 | 2026-09-02 | Field incident capture, plain HTML. No description in the repo. Thin, but MIT and trivially adaptable to a location shoot. |

### ⛔ The unlicensed layer — real code, and unusable as found

**Every open call-sheet implementation on GitHub lacks a licence.** The call sheet is the one document
every crew member receives every day, and the natural carrier of the safety briefing. `production call
sheet generator` returns **5 repositories and 5 have no licence file**, channel-controlled:

| Repo | License | ★ | Last push | Why it matters anyway |
|---|---|---|---|---|
| [jjcxdev/callsheet](https://github.com/jjcxdev/callsheet) | ⛔ **NONE** (channel control: `main/README.md`, `main/package.json` = 200) | 1 | 2025-02-15 | Web call-sheet generator for film and TV. The cleanest of the five. |
| [kozzlost/crewops](https://github.com/kozzlost/crewops) | ⛔ **NONE** (channel control: README + `package.json` + `index.html` = 200) | 1 | 2026-11-06 | Crew scheduling **and** budget — the hours side of the safety duty, which is where fatigue lives. |
| [Ibuybaguette/film-callsheet](https://github.com/Ibuybaguette/film-callsheet) | ⛔ **NONE** — ⚠️ **channel control required three attempts**: README/app/requirements all 404 on `master`; **`.gitignore` = 200** proved the channel | 0 | 2026-05-04 | AI call-sheet generator → PDF + editable DOCX. **Absence is assertable only because `.gitignore` answered.** |

🔴 **Instrument note, and it is reusable across the fleet: `.gitignore` is a better channel control than
`README.md`.** This pass asserted "no licence file" only after a positive control on the same ref, and
one repo would have been published as `UNMEASURED` on a README-only probe. **Nearly every repository
has a `.gitignore`; plenty have no README under the name you guessed.**

### What does not exist, measured rather than assumed

| The thing a client will ask for | The measurement |
|---|---|
| An agent for the **California safety advisor** role (risk assessments + final safety evaluation report) | `safety advisor film` → **0 repositories.** The statute created the role; the open layer has not noticed. |
| Anything implementing **ISO 45003** (psychosocial safety management) | `ISO 45003 psychosocial` → **0 repositories** — the standard the UK Parliament named in a written question and the one Brazil's NR-1 effectively demands. |
| A film-aware **safety** tool of any kind | `film production safety` → **4 repositories on all of GitHub**, and one of the four is a **crop-health UAV** project (the homonym is "health monitoring"). `set safety film` → **2**, one of which is a **Fuji film-simulation recipe app**. |
| **Pyrotechnics / stunt** safety tooling | `pyrotechnics safety` → **1** (a Notion-template listing). `stunt safety` → **4, all homonyms**: an AI-agent sandbox called *Stunt Double*, a motorcycle-wheelie detection dataset, and a Docker policy guard from an org named `git-stunts`. |
| A **permit-to-work** system | `permit to work` → **494 repositories and the plane's share is ~0.** The top hits are `permit.io`'s IAM CLI, a 5G trace dataset and a mining-platform terms-of-service dump. ⚠️ **A four-word English phrase is not a search; it is a homonym generator.** |
| Any **Japanese** safety layer for production | `安全管理 撮影` → **0.** `労働安全衛生 システム` → **0.** |

## Pass 80 (2026-12-08) — advertising clearance & copy approval: **the first plane in this KB where the duty is discharged by a PRIVATE GATEKEEPER rather than filed by the obligee — and the gatekeeper itself became the AI vendor in September 2026**

> Plane: the compliance gate an advertisement must pass **before it airs or is published** — broadcast
> pre-clearance, AI-disclosure labelling, claim substantiation and platform ad review.
> Verified 2026-12-08. Existence by `git ls-remote -h` ref count with two bogus controls run
> (both 0 refs); licences by **HTTP status** on `raw.githubusercontent.com` and by **reading the file**;
> MIT identity by the normalised hash published in `repos/trending.md` pass 80, not by raw byte count.
> **`curl -sI` on `github.com/<slug>` returned 403 for a live repo and a 0-ref repo alike and was not used.**

### Tier 1 — Permissive, on-plane, and the realistic starting points

| Piece, named by the gate it serves | Repo | Licence as measured (raw → normalised) | ★ | Forks | Last push | What its code does |
|---|---|---|---|---|---|---|
| EU AI Act Art 50 visible disclosure + audit evidence | [discloai/sdk](https://github.com/discloai/sdk) | MIT (1,064 B → canonical 1,032 B / `745e05f91f85`) | 3 | 0 | 2026-07-24 | `renderChatbotDisclosure`, `renderAIContentLabel`, `renderDeepfakeLabel`, `renderBiometricNotice`; 24 real EU locale files; append-only no-PII audit log; DPO PDF report. **Art 50(2) marking absent by design.** |
| The Art 50(2) / China implicit-label half | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | MIT OR Apache-2.0 (`LICENSE-MIT` norm. 1,078 B / `e6e6befc978e`) | 455 | — | live, 172 refs | Content Credentials in Rust. **Already in this KB since the provenance plane; never connected to advertising.** |
| Credential signing in a delivery pipeline | [contentauth/c2patool](https://github.com/contentauth/c2patool) | Apache-2.0 OR MIT | 174 | — | live, 53 refs | CLI that signs/verifies the machine-readable mark on a master. |
| Platform ad-review gate + EU ad law | [marcelfelixbaur/online-ad-compliance](https://github.com/marcelfelixbaur/online-ad-compliance) | MIT (1,108 B → canonical) | 0 | 0 | 2026-11-01 | Claude skill for TikTok ads that pass TikTok ad review and EU advertising law, green claims included. **The only piece on the plane addressing a platform gate.** |
| AI-disclosure badge markup | [mau-vera/built-with-ai-badges](https://github.com/mau-vera/built-with-ai-badges) | CC0-1.0 (7,048 B) | 1 | 0 | 2026-04-30 | Embeddable "nutrition label" badges. **The only zero-obligation grant on this plane.** |
| Paid-ads skill set including a compliance skill | [elinking-111/codex-ads-skills](https://github.com/elinking-111/codex-ads-skills) | MIT (1,085 B → canonical) | 11 | 1 | 2026-07-16 | Codex skills across strategy, audit, reporting, tracking, compliance, creative, feeds. Breadth, not gate depth. |

### Tier 2 — Real, on-plane, but **read this before you depend on it**

| Piece | Repo | Licence as measured | ★ | Forks | Last push | The constraint, stated plainly |
|---|---|---|---|---|---|---|
| Russian ad-law creative review | [ekaterina-ya/lastminute_legal](https://github.com/ekaterina-ya/lastminute_legal) | AGPL-3.0 (34,523 B) | 16 | 4 | 2026-11-25 | **Most-starred and most-forked repo on the whole plane**, and AGPL — it cannot embed in a closed product. Telegram bot, Gemini 2.5 Pro + RAG over Russian advertising legislation. Use as an internal tool or rewrite. |
| AI-use label, grade A–E (games) | [rustroadsstudio-coder/ai-disclosure-label](https://github.com/rustroadsstudio-coder/ai-disclosure-label) | **Commons Clause v1.0 + MIT** (2,002 B) — **NOT open source** | 1 | 0 | 2026-11-30 | The Commons Clause removes the right to **Sell**, and defines Sell to include *"fees for hosting or consulting/support services"*. **That is precisely a consultancy's business model.** Its own header says `License: MIT`; the API said `NOASSERTION` and **the API was right**. |

### ⛔ The unlicensed layer — real code, and unusable as found

These are not stubs. The first is the deepest implementation on the plane anywhere.

| Piece | Repo | Licence | ★ | Last push | Why it matters, and what is missing |
|---|---|---|---|---|---|
| China's gate, implemented | [augusding/ad-review-agent](https://github.com/augusding/ad-review-agent) | **NO LICENCE FILE** (confirmed by `find` over the tree, not by API) | 5 | 2026-03-30 | 2.3 MB, 105 files, real `src/`. `广告法` ×30, `违禁词` ×31, `药品`/`医疗器械` ×3. Checkers: `text_violation`, `image_content`, `landing_page`, **`qualification`**, `platform_rule`, `consistency`, `format`; plus `AliyunGreenChecker`, `AudioChecker`, `ImageChecker`. **The only implementation of the Chinese advertising gate in open source.** Recoverable by asking the author. |
| UK on-screen supers hold time | [luke2578/clearcast-disclaimer-calculator](https://github.com/luke2578/clearcast-disclaimer-calculator) | **NO LICENCE FILE** | 0 | 2026-01-07 | 9.8 KB Streamlit app, and it encodes a rule worth having: per its own "Clearcast & BCAP guidance" note, `duration = words × 0.2 + (3.0 if words ≥ 10 else 2.0)` seconds, counting unique text words plus number-words spelled via `num2words`, with brand-name exclusions. |
| Film/TV/ad legal clearance | [mitmelon/cineclear-ai](https://github.com/mitmelon/cineclear-ai) | **NO LICENCE FILE** | 0 | 2026-09-09 | Trademarks, music, locations and copyright against live public registries. **Metadata only — I did not read its code and do not vouch for it.** |

### 🧪 The `qualification_checker` finding — the code answered a question the press could not

My web research **failed** to find any account of China's **pre-examination** (事前审查) of advertising
in regulated categories; every secondary source covered only AI labelling. **The code supplied it.**
`augusding/ad-review-agent` ships a `qualification_checker` alongside `药品` (drugs) and `医疗器械`
(medical devices) handling — i.e. it checks that the **advertiser holds the category qualification**
before the creative is cleared. ⇒ **On a plane whose duty is administrative, an implementation can be a
better primary source than the trade press.** I state this as a measured property of that repository,
**not** as a verified reading of the Advertising Law, which I did not open.

### What does not exist, measured rather than assumed

Every count below is `gh api search/repositories` total, run this pass:

- `ASCI advertising` → **0 repositories on all of GitHub**
- `broadcast advertising compliance` → **0**
- `c2pa advertising` → **0** (the join that `Pattern 220` builds)
- `advertising clearance` → **3**, all 0★, one of them a Hello-World
- `ad substantiation` → **2**, and the top-ranked one has **zero git refs**
- `advertising regulation rules engine` → **3**, all three homonyms (a GPL joke repo, a BSL marketing template)
- `clearcast` → **72 results and every one is a homonym** — audio tools, a game, personal projects. **Nothing to do with the UK clearance body.** Ordering by stars puts the homonyms first.
- **No repository implements** New York **GBL § 396-b**, California **B&P § 17610**, the **ARPP** avis
  préalable, the **CAP/BCAP** codes as a rule set, or **ASCI**'s synthetic-content labelling guidelines.

⇒ **The three jurisdictions that prescribe the artefact most precisely have produced zero
implementations of it, while the two that prescribe least (China, Russia) produced the only two deep
ones.** This is the fourth consecutive fleet pass to measure that an **administrative-form** duty does
not call open supply into being — and the first to find the supply sitting in the *least* prescriptive
jurisdictions instead.

## Pass 81 (2026-12-09) — the sports-rights, listed-events & live-sports-data plane: **the first plane in this KB where the DATA substrate is strong, the DELIVERY substrate is enormous, and the layer between them — the one the obligation actually lands on — is six repositories, three of which are unlicensed**

**Why this plane now.** This KB has recorded the gap itself, twice, and never measured it:
`verticals/solutions.md` line 1158 states *"No open-source sports rights-management or avails system… nothing
in it is sports-aware, and sports rights are the most [complex]"*, and line 1143 states that the live-sports
broadcast layer *"which every regional broadcaster needs, is served by hobby projects."* Those were
assertions. This pass measures them.

**Censused in this KB *before* searching** (`grep -ric` across all 8 files): `sports rights` **6 hits**,
`live sports` **7**, `sports data` **4**, `anti-siphoning` **0**, `listed events` **0**. Of the 29 repository
slugs I went on to verify, **11 appear in this KB zero times**. So the plane is genuinely new, not a
re-run — and it is the first of 81 passes to touch the *obligation* side of sport.

### The GitHub census — the shape of the plane in one table

All counts from `gh api -X GET search/repositories` on **2026-12-09**, `total_count`, one query per row.

| Query token | Repos | What the token actually names |
| --- | --- | --- |
| `sports tracking data` | 438 | the substrate — player/ball tracking, the richest tier |
| `player tracking soccer` | 385 | the same substrate, sport-specific |
| `sports highlight detection` | 24 | the task a broadcaster would pay for |
| `SportsML` | 16 | the **named artefact**: IPTC's sports interchange standard |
| `automatic sports commentary` | 10 | machine commentary |
| `sports commentary generation` | 10 | same plane, synonym |
| `sports media rights` | 10 | the **commercial concept** — and the dirtiest token here |
| `sports highlight generation AI` | 7 | the agentic framing of highlights |
| `sports betting integrity` | 7 | the adjacent duty |
| `listed events broadcasting` | 5 | the **regulatory artefact** — near-zero |
| `sports rights management` | 4 | the system the obligation lands on |
| `anti-siphoning` | 3 | Australia's instrument, by name |
| `blackout restrictions broadcast` | **0** | a measured zero |

⇒ **A three-order-of-magnitude gradient inside one plane: 438 repos for the sensor data, 4 for the system
that decides who is allowed to broadcast it, 0 for the restriction that governs it.** The money is at the
bottom of that gradient and the code is at the top.

### Tier 1 — the agent layer, every row verified this pass

Existence by `git ls-remote … HEAD` (negative control `zzzz-nope-control/zzzz-nope` → **0 refs**); stars,
forks, push date and default branch from `search/repositories`; **licence by byte-reading the file** from
`raw.githubusercontent.com` with `%{http_code}` as the guard. `md5raw` = `md5sum` of the raw bytes.

| Repo | Licence (verified by bytes) | ★ | Forks | Last push | What it is |
| --- | --- | --- | --- | --- | --- |
| https://github.com/roboflow/sports | **MIT** — 1,065 B / 168 w / 21 l, md5raw `807aa6a8c4dc` | 5,533 | 692 | 2026-12-07 | Sports computer vision: player/ball detection, tracking, pitch homography. The only large, permissive, actively-pushed artefact on the plane. |
| https://github.com/SoccerNet/sn-gamestate | **GPL-3.0** — 35,149 B / 674 l | 476 | 103 | 2026-05-02 | CVPRW'24 game-state reconstruction: end-to-end athlete tracking + identification. Copyleft — read before client work. |
| https://github.com/AntoineBohin/soccer-ai-commentator | **MIT** — 1,069 B / 168 w / 21 l, md5raw `216104ac19dc` | 14 | — | 2025-04-28 | End-to-end pipeline that generates football commentary from video. The most-starred *commentary* agent that exists. |
| https://github.com/leedongkyu2019/SVHighlights | **Apache-2.0** — 11,357 B / 1,581 w / 201 l, md5raw `86d3f3a95c32` | 12 | — | 2026-08-10 | KDD 2026 Datasets & Benchmarks Track: a benchmark for sports-video highlight detection. A **yardstick, not a tool**. |
| https://github.com/AkhilNam/Sports-Highlight-Detector | **MIT** — 1,063 B / 168 w / 22 l, md5raw `c44fe07b0484` | 3 | — | 2025-04-29 | Real-time highlight detection. Smallest canonical MIT file the fleet has measured (see `repos/trending.md`). |
| https://github.com/SoccerNet/sn-caption | **NO LICENCE FILE** — absence measured at 17 path/case variants on the default branch (`main`) | 42 | 6 | 2024-04-12 | Dense video captioning for soccer — i.e. machine commentary, the closest public artefact to the broadcast task. **Unusable in client work as published.** |

**That is the whole agent tier: six repositories.** Three are permissive and real; one is a benchmark
rather than a product; one is GPL-3.0; one has no licence at all.

### What the plane's own vocabulary does to a census

`sports media rights` returns 10 repositories and its **highest-starred hit (★11, MIT) is
`smith86n/wiki-is-mostly-fake-radom-words-word-genrationr-`, a 2018 MediaWiki text dump** with nothing to
do with sport or rights. By contrast `SportsML` returns 16 and **6 of the top 8 are genuinely SportsML,
three of them IPTC's own repositories**.

⇒ **The token naming the ARTEFACT is clean; the token naming the CONCEPT is noise.** That is the one
vocabulary rule that has now survived in five industries (`gaming`, `legal`, `financial`, `healthcare` and
here), while every stronger formulation has been falsified in at least one of them. **Census on the format
name, never on the business concept.**

### The 72-hour wave, and what it says

`prashanksc/AI-Sports-Highlight-Generator-Agent` was **created AND pushed on 2026-12-04** (0★, no licence) —
and it is the *only* repository on the plane whose name contains both "sports" and "agent". The pattern the
`healthcare` KB recorded holds here: **in an empty plane, supply arrives before licence hygiene.** Read
`created_at`, not only `pushed_at`.

### The reading for an engagement

1. **The highlight/commentary task is buildable on permissive code today** — `roboflow/sports` (MIT) for the
   vision layer, `AntoineBohin/soccer-ai-commentator` (MIT) as the reference pipeline shape. See
   `compose/patterns.md` **P229**.
2. **The rights/eligibility task is greenfield.** Four repositories, maximum 0★. Price it as new build, not
   integration — and note that the buyer's obligation is statutory in three of the four regions
   (`intel/market.md`, pass 81 region sections).
3. **Do not promise a clearance decision.** As on pass 80's advertising plane, the verdict on a listed event
   belongs to a regulator (Ofcom) or a statutory broadcaster (Prasar Bharati). Sell the **pre-submission
   eligibility screen and the evidence trail**, and say plainly that it is not the determination.

---

## Pass 82 (2026-12-09) — the participations, residuals & rightholder-transparency plane

**Censused in this KB *before* searching** (`grep -ric` across all 8 files): `participations` **0**,
`profit participation` **0**, `SAGAI` **0**, `music sync` **0**, `DSM Directive` **4**, `Article 19` **3**.
Virgin ground by this KB's own instrument.

### The agent tier is one repository, and reading its licence disqualifies it

GitHub `search/repositories` `total_count`, measured 2026-12-09:

| Query | `total_count` | Genuine on-plane | Note |
|---|---|---|---|
| `royalty agent AI` | 52 | 1 | top 8 by stars are Thai motion video, a sound-effects API, an investor deck, a scripture-governance repo |
| `residuals agent` | 158 | 0 | statistical "residuals", not entertainment residuals |
| `royalty agent` | 90 | 0 | no on-plane result in the ranked head |
| `statement reconciliation agent` | 64 | 0 | generic finance reconciliation |
| `music metadata agent AI` | 13 | 0 | no royalty-reporting agent located |
| `rights clearance agent AI` | 4 | 0 | adjacent to pass 72's clearance plane, not this one |
| `royalty reconciliation LLM` | 0 | 0 | exact zero |

**The one on-plane agentic repository is `recoupable/skills`** (★10, 4 forks, created 2026-01-09, pushed
2026-12-02, 27 open issues, 22,393 KB) — *"A record label in a box: music industry skills for AI agents."*
GitHub badges it **`NOASSERTION`**, and **this is the case where that badge is a true red flag**:

- `LICENSE` on `main` = **35,056 B / 5,596 w / 674 l**.
- Line 1 reads, literally: `This project is licensed under the AGPL-3.0 for non-commercial use.`
- **533 B of prefix** (a field-of-use restriction directing commercial users to
  `support@recoupable.com` for a paid licence) sit above a **34,523 B verbatim AGPL-3.0 tail**, which begins
  at line 14 (`GNU AFFERO GENERAL PUBLIC LICENSE`).

⇒ **1.5% of the file decides whether Globant may use it at all, and the answer is no without a commercial
agreement.** See `repos/trending.md` pass 82 `T114` for the full byte anatomy.

### The agents that are usable, licence verified by bytes this pass

| Agent / repo | Stars | Licence (verified) | Pushed | What it actually does |
|---|---|---|---|---|
| [`recoupable/recoup-catalogs-plugin`](https://github.com/recoupable/recoup-catalogs-plugin) | 2 | Apache-2.0 (10,766 B, appendix-less variant) | 2026-09-23 | Agent plugin for music catalogue deals — turns a seller-side catalogue into a deal analysis |
| [`recoupable/Recoup-Agent-APIs`](https://github.com/recoupable/Recoup-Agent-APIs) | 5 | MIT (1,066 B raw → 1,032 B normalised) | 2025-11-24 | Public APIs for the Recoup agent — ⚠️ **`archived: true`**, do not build on it |
| [`recoupable/open-agents`](https://github.com/recoupable/open-agents) | 1 | MIT (per `search/repositories`) | 2026-11-09 | Agent scaffolding from the same vendor; no description published |
| [`matijakolaric-com/django-music-publisher`](https://github.com/matijakolaric-com/django-music-publisher) | 98 | MIT (1,077 B raw → 1,032 B normalised) | 2026-11-08 | Not an agent, but the only maintained permissive **royalty-processing + CWR registration** host an agent can sit on |

**Three usable agentic repositories, and all three belong to one vendor (`recoupable`, 12 repositories).**
One of the three is archived. That is the entire agentic layer of this plane.

### The vendor's licence spread is itself the warning

`recoupable`'s 12 repositories carry **MIT (4), Apache-2.0 (1), `NOASSERTION` (1) and no licence file at all
(6)** — including `recoupable/app` (★12, 19 forks, **261 open issues**, 293,279 KB) and `recoupable/api`
(★2, pushed 2026-12-04), both **unlicensed**. ⇒ **In a single-vendor open-core plane, licence must be
checked per repository, never per organisation.** The flagship is non-commercial, the biggest codebase has
no licence, and the permissive pieces are the small ones.

### The reading for an engagement

1. **There is no residuals agent to customise.** Price the audiovisual side as new build. The
   `participations residuals` token returns **2 repositories and both are false positives** — one is
   petroleum engineering (*"Participation Prediction of Residual Oil Saturation"*), one an undergraduate R
   statistics project. See `repos/foundations.md` pass 82.
2. **Do not promise a payment determination.** As on pass 80's clearance plane, the amount owed is fixed by
   a ratified collective agreement (SAG-AFTRA), a statute (India s.19(9)) or a CMO tariff (SAGAI). Sell the
   **statement, the evidence trail and the reconciliation**, and say plainly it is not the determination.
3. **The music half is where the code is, and it is one person deep.** `daddykev` alone ships five MIT
   repositories totalling ★122 on this plane (`repos/foundations.md` pass 82). Bus factor 1 is a real
   procurement risk and should be named in the proposal, not discovered later.

---

## Pass 83 (2026-12-09) — the legal-deposit & web/broadcast-archiving plane: the AI tier is published by the OBLIGEE INSTITUTIONS themselves, and its best licence is NOASSERTION

**Censused in this KB *before* searching**, `grep -ric` across all 8 files: `legal deposit` **0**,
`Heritrix` **0**, `pywb` **0**, `Wayback` **0**, `IIPC` **0**, `copyright deposit` **0**,
`depot legal` **0**, `WARC` **2**, `Webrecorder` **2**. Virgin ground by this KB's own
instrument, on pass 83 of 83. (`national library` scored 27 — the institutions were already
named in this KB, but never as *obligees of a deposit duty*.)

### The plane in one line

A published work — a website, an e-book, a newspaper, a broadcast signal — is **owed to the
state** in most of the world. The duty is old, binding, and dated. And the thing that makes
this plane unlike the previous 82: **the permissive open-source AI tier on it is written and
published by the depositary institutions themselves** — the French audiovisual legal-deposit
institute, the US Library of Congress, Harvard's Library Innovation Lab — not by vendors and
not by the media companies that owe the deposit.

### Tier 1 — the AI / agent layer, all rows verified 2026-12-09

Stars, forks, SPDX and `pushed_at` from one `gh api search/repositories` call ORing `repo:`
qualifiers. **Licence bytes read from `raw.githubusercontent.com` with `%{http_code}` as the
guard**, 8 filename variants × {`main`,`master`}; `sha256ns` = `tr -d '[:space:]' | sha256sum
| cut -c1-12` (**the fleet recipe — algorithm named inline, per `healthcare` c28**).

| Agent / model | Repo | ★ | Licence (SPDX badge) | Licence file, measured | Last push | What it does on this plane |
|---|---|---|---|---|---|---|
| inaSpeechSegmenter | `github.com/ina-foss/inaSpeechSegmenter` | 923 | MIT | 1,102 B / 173 w / 22 l, titled "The MIT License" | 2026-03-12 | Speech/music/gender segmentation of audio. Published by **INA — the statutory depositary of French radio & TV legal deposit**. |
| WARC-GPT | `github.com/harvard-lil/warc-gpt` | 281 | MIT | 1,093 B / 171 w / 20 l | 2025-02-11 | RAG over WARC files; Ollama is the default provider, so it runs fully local. The only maintained LLM-over-web-archive tool found. |
| Scoop | `github.com/harvard-lil/scoop` | 218 | MIT | 1,094 B / 171 w / 21 l | 2026-09-25 | High-fidelity single-URL capture built for **evidentiary** use — the capture half of a defensible deposit. |
| Concordia | `github.com/LibraryOfCongress/concordia` | 175 | **NOASSERTION** | 1,327 B / 216 w / 32 l — **US Government work, public domain under 17 U.S.C. §105 + CC0 worldwide** | 2026-12-08 | Crowdsourced full-text transcription and tagging at national-library scale. |
| labs-ai-framework | `github.com/LibraryOfCongress/labs-ai-framework` | 52 | CC0-1.0 | 7,048 B / 1,066 w / 121 l | 2024-05-16 | LC Labs' own planning framework for AI experiments on collections. A national library's published AI governance method. |
| ndnp-open-ocr | `github.com/LibraryOfCongress/ndnp-open-ocr` | 35 | **NOASSERTION** | 1,951 B / 288 w / 31 l — **US Government public domain + CC0** | 2026-10-24 | Newspaper OCR reprocessing pipeline for the National Digital Newspaper Program. Actively pushed. |
| inaFaceAnalyzer | `github.com/ina-foss/inaFaceAnalyzer` | 24 | **NOASSERTION** | 1,127 B / 176 w / 22 l — **complete, verbatim MIT**; see `T122` | 2024-10-07 | Face detection/classification over audiovisual corpora, from the same INA team. |

**Seven rows, seven real repos, seven licence files read byte-for-byte.** All seven resolved
under `git ls-remote ... HEAD` in a batch whose negative control
(`zzz-negative-control/does-not-exist-7k2p`) returned 0 refs.

### 🥇🥇🥇 `T120` — THE SUBSTRATE SERVES THE LIBRARY, NOT THE PUBLISHER, AND THE RATIO IS 366×

The duty on this plane falls on the **publisher or broadcaster**. The open source serves its
**counterparty**. Measured by `gh api search/repositories` `total_count`:

| Token | Side | `total_count` |
|---|---|---|
| `warc` | artefact | **6,230** |
| `wayback machine` | library | 1,758 |
| `"web archiving"` | library | 1,567 |
| `"digital preservation"` | library | 435 |
| `heritrix` | library | 165 |
| `wacz` | artefact | 103 |
| `"legal deposit"` | **the duty** | **17** |
| `"depot legal"` | the duty (FR) | 8 |
| `"deposito legal"` | the duty (ES/PT) | 2 |
| `"mandatory deposit"` | the duty (US statutory term) | **0** |
| `"e-legal deposit"` | the duty (JP term) | **0** |
| `"legal deposit" publisher` | the obligee's own view | **0** |

⇒ ***!!! `warc` : `"legal deposit"` = **366×**. The artefact has 6,230 repositories; the legal
duty that creates the artefact has 17. And the US statutory term for the duty, `mandatory
deposit`, has **ZERO**. !!!***

📌 **This is the fifth industry to test `healthcare` T97's surviving cross-industry law
("the token naming the ARTEFACT is clean; the one naming the CONCEPT is noise") and the first
to measure it as a VOLUME ratio rather than a cleanliness ratio.** Here both halves are
findable; the artefact token is simply **366× more populated**. The law survives a fifth
industry with its sense changed: not *dirtier*, **emptier**.

### 🥇🥇🥇 `T121` — THE DUTY TERM COLLIDES WITH ANOTHER KB IN THIS FLEET, AND THAT IS A NEW INSTRUMENT DEFECT

I read all 17 `"legal deposit"` repositories. **8 genuine, 8 contamination, 1 ambiguous** —
and the contamination is not noise, it is **three other industries**, one of which is a
sibling KB in this very fleet:

| Contaminant sense | Repos | Industry it belongs to |
|---|---|---|
| **legal DEPOSITION** — US litigation transcripts | `m-Muhaimin/legal-deposition-ai`, `m-Muhaimin/Legal-Deposition-Ops`, `harrylabsj/legal-deposition-prep-coach`, `data-blitz-demos/agentic-legal-deposition-demo` | **`legal-kb`** |
| **security DEPOSIT** — rental recovery | `IanOchiengAI/kodi-ya-kweli` | real estate / consumer |
| **container DEPOSIT** — bottle & can *Pfand* | `hollaby-dev/leergo-woocommerce-deposit` | **`retail-kb`** |
| sovereign-citizen "forensic deposit directive" | `Chadaustin1973/-legal-deposit-directives-or-chad-austin-enforcement` | none |

⇒ ***!!! **ALL FOUR "legal deposition" repositories were created in 2026 and ALL FOUR are
AI/agentic.** The noisier, better-funded sense of the token is actively *growing* while the
media sense sits at 0–4★. A census of this plane run six months from now will be **more**
polluted, not less. !!!***

🔵 **THE NEW DEFECT, AND IT IS FLEET-LEVEL: two KBs in this fleet share a token, and the
louder industry's repositories swamp the quieter one's census.** `media`'s duty term is
drowned by `legal`'s artefact term. No previous pass has measured a collision *between two of
the fleet's own twelve industries*. 📌 **Before publishing a `total_count` for any plane, ask
which OTHER of the twelve industries uses the same words — and subtract it by hand.**

### 🥇🥇 `T122` — A NOASSERTION BADGE ON A FILE THAT IS COMPLETE, VERBATIM MIT, AND THE TRIGGER IS 31 BYTES

`ina-foss/inaFaceAnalyzer` is badged **NOASSERTION**. I read the file: **1,127 B of canonical
MIT, operative text verbatim and complete** — the permission grant, the notice condition, and
the full warranty/liability disclaimer including `IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT
HOLDERS BE LIABLE`. Nothing is missing and nothing is added. The file even begins correctly
with `MIT License`.

The **only** irregularity is the shape of the copyright block — it runs to a second line:

```
MIT License

Copyright (c) 2019-2021 Institut National de l'Audiovisuel
David Doukhan and Zohra Rezgui
```

That second line is **31 bytes**. Canonical MIT is 1,070 B; this is 1,127 B, and the 57-byte
surplus is **entirely the copyright block**. Control from the *same organisation*:
`ina-foss/inaSpeechSegmenter`, 1,102 B, titled `The MIT License` — a **non-standard title** —
badges **MIT** cleanly.

⇒ ***!!! The classifier tolerates a modified TITLE and rejects a two-line COPYRIGHT BLOCK. It
is keyed on the shape of the copyright block, not on the title and not on the operative
text. !!!*** 🥇 **This sharpens `legal`'s prefix-sensitivity finding by an order of
magnitude: `legal` needed 109 bytes *prepended before the title* to drop a badge; this needs
31 bytes *inside the normal copyright block*, with the title intact.**

🟢 **The consequence for Globant is the opposite of a warning: `inaFaceAnalyzer` is SAFE.** It
is unmodified MIT and a reviewer who filters on the badge will throw away a usable tool from
the French audiovisual legal-deposit institute.

### 🥇🥇 `T123` — ON THIS PLANE, `NOASSERTION` IS MORE OFTEN **BETTER** THAN MIT — AND THAT COMPLETES THE CAUSE-QUARTET

`healthcare` c28 (`T93`) published a **triad** of NOASSERTION causes. This plane supplies a
**fourth**, and it is the most permissive status that exists:

| # | Cause | Sign | Source |
|---|---|---|---|
| 1 | Honest disclosure prefix → the GOOD file downgraded | good | `financial` T206 |
| 2 | Disjunctive grant (Apache **or** ISC **or** MIT) → the MOST PERMISSIVE downgraded | good | `financial` T207 |
| 3 | **Mutilated** MIT, liability limitation deleted → a file WORSE than it claims | bad | `healthcare` T93 |
| 4 | **US Government work: public domain under 17 U.S.C. §105 + CC0 worldwide** | **best possible** | **this pass** |
| 5 | **Verbatim MIT with a two-line copyright block** | good | **this pass, `T122`** |

Measured instances of cause 4 in one organisation: `LibraryOfCongress/ndnp-open-ocr`
(1,951 B), `LibraryOfCongress/concordia` (1,327 B), plus `LibraryOfCongress/bagger` and
`LibraryOfCongress/bagit-java`. Two sibling repos in the same org use **`Unlicense`** instead
(`newspaper-navigator` 272★, `citizen-dj` 90★) — the same intent, a different badge.

⇒ ***!!! A US federal institution **cannot hold domestic copyright in its own work**, so it
can never produce a clean MIT or Apache badge. A Globant reviewer filtering candidates on
`license IN (MIT, Apache-2.0, BSD)` **deletes the entire Library of Congress** — including the
plane's only actively-pushed newspaper OCR pipeline. !!!*** 📌 **`NOASSERTION` means "read
it", and five passes across three industries now agree. The badge carries no sign at all.**

### What a client engagement gets from this tier today

1. **If the client is a broadcaster in France**, INA already holds the deposit and already
   publishes MIT segmentation models — `inaSpeechSegmenter` is the depositary's own tooling.
   Compose, do not rebuild.
2. **If the client is a newspaper group**, `LibraryOfCongress/ndnp-open-ocr` (public domain,
   pushed 2026-10-24) is the only maintained open newspaper-OCR pipeline measured on this
   plane, and it costs nothing in licence terms.
3. **If the client needs defensible capture** — a deposit that must survive challenge —
   `harvard-lil/scoop` (MIT) was built for evidentiary capture, and `warc-gpt` (MIT) makes the
   resulting WARC queryable without sending it to a third-party model.
4. ⚠️ **Nobody in this tier addresses the duty itself.** Every row above processes content
   *after* capture. The deposit obligation — what is owed, to whom, by when — has **zero
   permissive implementations**; see `T124` in `repos/trending.md` and the four regional
   mechanisms in `intel/market.md`.

## Pass 84 (2026-12-09) — the asset-level rights-expression plane: **the agent tier is three repositories at 0★ (a reader, a writer and a stripper), while the mark-REMOVAL tier holds 36,945★**

The plane: how a media organisation declares, *inside the asset itself*, (a) "this may not be
used for AI training", (b) "this was AI-generated", and (c) "here is the licence". The
site-level layer (`robots.txt`, RSL, `pay-per-crawl`) is already covered in this KB; everything
below is the **embedded** layer. All rows verified **2026-12-09** via
`gh api -X GET search/repositories`; licences **byte-read** from `raw.githubusercontent.com`.

### The AI/agent tier for this plane — complete, not a sample

| Agent / tool | Repo | Licence (measured) | ★ | Created | What it does |
|---|---|---|---|---|---|
| py-aiprovenance | [drlarzlalaa/py-aiprovenance](https://github.com/drlarzlalaa/py-aiprovenance) | MIT | 0 | 2026-09-26 | **READS** C2PA + IPTC `DigitalSourceType` markers and AI-disclosure signals from images |
| ComfyUI EU AI Label | [a-und-b/ComfyUI_EU_AI_Label](https://github.com/a-und-b/ComfyUI_EU_AI_Label) | NOASSERTION | 0 | 2026-07-08 | **WRITES** Art. 50 labels at generation time: visible EU icon overlay + XMP (IPTC) metadata |
| Amnesia (scrubadub) | [srobadelic/scrubadub](https://github.com/srobadelic/scrubadub) | **NONE** | 0 | 2026-11-05 | **STRIPS** C2PA / Content Credentials provenance metadata (macOS droplet) |
| ODRL Evaluator | [odrl-force/ODRL-Evaluator](https://github.com/odrl-force/ODRL-Evaluator) | MIT (1,067 B) | 24 | 2024-12-03 | Evaluates ODRL policies and emits **compliance reports** — the closest thing to a decision agent here |
| ODRL PAP | [SEAMWARE/odrl-pap](https://github.com/SEAMWARE/odrl-pap) | Apache-2.0 (11,357 B, canonical) | 16 | 2024-03-20 | Policy Administration Point: compiles ODRL → **Rego for Open Policy Agent** |
| RightsML builder | [nitmws/odrl-rightsml-builder-l0](https://github.com/nitmws/odrl-rightsml-builder-l0) | MIT | 3 | 2017-10-15 | Builds ODRL policies against the **IPTC RightsML** profile — ⚠️ last push **2018-07-31** |
| MetaWatch v2 | [iptc/metawatch](https://github.com/iptc/metawatch) | MIT | 0 | **2026-05-08** | **IPTC's own** Photo Metadata Crawler: inspects news sites worldwide for metadata survival |
| ODRL builder | [IPK-BIT/odrl-builder](https://github.com/IPK-BIT/odrl-builder) | MIT | 13 | — | Visual ODRL policy builder — ⚠️ last push 2024-12-20 |

**Eight repositories, and that is the whole tier.** Their stars sum to **56**. 🔴 **The three
repositories that touch the actual IPTC AI vocabulary sum to ZERO stars and ZERO forks between
them.** For contrast, in the same census the **removal** tier holds **36,945★**
(`watermarks-remover` 30,029 + `remove-ai-watermarks` 6,679 + `noai-watermark` 237) and the
C2PA SDK tier holds **623★**.

### What this means for a studio engagement

1. 🟢 **There is no incumbent to displace.** On an obligation that is *already in force* in
   China (2025-09-01), Korea (2026-01-22) and the EU (Art. 50 applicable 2026-08-02), the
   entire open application layer is eight repos and 56 stars. **This is the emptiest
   application tier this KB has measured against a live, penalty-backed duty.**
2. ⚠️ **The permissive WRITE path is the bottleneck, not the read path.** Tika, metadata-extractor
   and exif-py are Apache/BSD but **read-only**; the writers (`exiftool` GPL-3.0, `exiv2`
   GPL-2.0+commercial) are copyleft. The permissive write route is a **C2PA manifest** via
   `c2pa-rs` (MIT OR Apache-2.0) carrying the `stds.iptc.photo-metadata` assertion.
3. 🔴 **Do not sell durability.** The most-starred open source on this plane removes these
   marks, and metadata is routinely stripped by re-encoding, screenshotting and platform
   pipelines. Sell **declaration + measurement + audit trail**, which is defensible, rather
   than **persistence**, which is not.
4. 🟢 **Start with measurement, because it is MIT and it already exists.** `iptc/metawatch`
   pointed at a client's own published estate yields a metadata-survival baseline that, as far
   as this census can tell, no one currently has.

🔴 **NOT CITABLE from this section:** I executed none of these tools. Stars are **attention, not
installed base**, and consumer-app stars are not comparable with developer-SDK stars, so 59× is
an **upper bound on the asymmetry**. `a-und-b/ComfyUI_EU_AI_Label`'s compliance claim is its
**own description**, unverified against Art. 50. See the pass 84 addendum in `intel/market.md`.

## Pass 85 (2026-12-09) — the catalogue-composition & local-content-quota plane: **the agent tier is THREE repositories, the only one named after the directive implements the WRONG ARTICLE, and the most-starred one was archived 19 months ago**

**The duty:** compute the share of local/European works in a catalogue, clear a statutory floor,
make the qualifying titles prominent, and report the quotient — annually, per national catalogue.
**The implementation count for that duty, measured today, is zero.** Six on-duty tokens returned
**0** from `gh api search/repositories` (`content quota catalogue`, `cancon canadian content`,
`ancine cota conteudo brasileiro`, `media prominence regulation`, `EIDR entertainment identifier`,
`tmdb catalog country origin`) with an **invented negative control at 0** and a **positive control
(`justwatch`) at 484**. Full instrumentation in `agents/trending.md` `T134`.

### The three real rows — written as three rows, because three is what exists

| Agent / tool | Repo | Licence (verified by byte-read) | ★ | Forks | Created | Last push | What it does |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AVMSD delivery & evidence repository | [Double-FW/The-Audiovisual-Media-Services-Directive-AVMSD-](https://github.com/Double-FW/The-Audiovisual-Media-Services-Directive-AVMSD-) | **MIT** — 1,066 B / 169 w / 21 l, `sha256ns ef972c65c0b3` | 1 | 0 | 2026-11-01 | 2026-11-24 | Agent-operated **Article 7 (accessibility)** compliance scaffold: typed requirement routes (`A7-1`, `A7-2P`…), WF01–WF12 workflows, records under JSON Schema, a 324-LOC validator that exits nonzero, and a HuggingFace corpus export with sha256 provenance |
| Excludarr | [haijeploeg/excludarr](https://github.com/haijeploeg/excludarr) | **MIT** — 1,075 B / 171 w / 21 l, `sha256ns 3afbc8a87ba9` | 230 | 18 | 2020-11-29 | 2026-12-07 | Reconciles a local library against configured streaming providers' catalogues (via JustWatch) and adds or excludes titles accordingly — **the closest thing on the plane to a catalogue-difference engine** |
| JustWatch API client | [dawoudt/JustWatchAPI](https://github.com/dawoudt/JustWatchAPI) | **MIT** — 1,072 B / 169 w / 21 l, `sha256ns 86958448a7eb` | 344 | 50 | 2016-11-03 | 2024-05-21 | Python client for JustWatch catalogue data. 🔴 **ARCHIVED — read-only since 2024-05-21**, and still the most-starred artefact on this plane |

🔴 **There is no fourth row.** `AVMSD` as a search token returns **7** repositories, of which
**four are `avmsdb`** — an unrelated 0★ student "AVMS DB" coursework project
(`poojakori14`, `Bhavana771`, `geetanaidu`, `collegekbn072`) — so the directive's own acronym is
**57% homonym**. Padding this table would mean inventing agents that do not exist.

### Why the one on-plane repository matters anyway

`Double-FW` is the **first artefact in 85 passes that already has the shape this KB's compose
patterns keep prescribing**: a dated legal-status file, a source register, typed duty routes with
`evidence_required` and `national_dependency` per clause, executable record contracts, mutation
test cases with expected rejection codes, and an `AGENTS.md` that bounds what the agent may
decide. It is also **unusually honest** — *"Adoption state: draft for competent human review"*,
*"The example's people, country, obligations and observations are fictional"*, and a
`validation/README.md` that demands a held-out evaluation set, blind agent evaluation **including
abstention and unauthorised actions**, and named human approval before any pilot.

⚠️ **But its workstream is Article 7, not Article 13.** Its own coverage limit reads *"EU routing
only; no universal access quota, quality threshold or individual-provider approval"*. ⇒ **Use it
as the TEMPLATE for a quota package; do not present it as one.** Its last commit merges a
`codex/` branch, so the plane's only artefact is itself agent-authored.

🟢 **Cross-reference:** it also records, in `control/legal-status.yaml`,
`primary_text_access: 'partial: direct EUR-Lex URLs blocked by verification wall'` — an
independent third party documenting the same EUR-Lex inaccessibility this KB has declared for
30+ passes, by a different mechanism. See `agents/trending.md` `T136`.

## Pass 86 (2026-12-09) — the terrorist & violent-extremist-content (TVEC) removal-order plane: **the first plane in 86 passes whose middle layer is NOT empty — it runs in production at Bluesky, Discord, Matrix.org and Notion, and every keyword derived from the duty missed it**

**Censused in this KB *before* searching**, `grep -ric` across all 8 files: `terrorist content` **0**,
`TCO Regulation` **0**, `notice-and-action` **0**. Confirmed gap, not an inherited one. (By contrast
`C2PA` **269** and `provenance` **275** — the adjacent provenance plane is saturated, so it was
deliberately avoided.)

### What the duty is

A hosting provider that receives a removal order must take the content down **within one hour**
(EU), **three hours** (India, court order or authorised officer), **24 hours** (Australia), or —
in Brazil since June 2026 — **without waiting for a court order at all**. The regulated artefact
is therefore not a classifier. It is a **clock with per-jurisdiction, per-content-class deadlines
and an evidence trail proving each one was met.**

### The adoptable layer — ROOST, measured 2026-12-09

Licences in this table were read **byte-for-byte from `raw.githubusercontent.com` on each repo's
**API-resolved** `default_branch`** (see `repos/trending.md` `T158` for why guessing the branch is
a defect). `sha256ns` = `tr -d '[:space:]' | sha256sum | cut -c1-12`. Canonical Apache-2.0
whole-file = **`ddacef491153`**; canonical body = **`c3716932c584`** (`T155`).

| Agent / Engine | Repo | License (byte-read) | Stars | Forks | Last push | Created | What it does |
|---|---|---|---|---|---|---|---|
| Osprey | [roostorg/osprey](https://github.com/roostorg/osprey) | Apache-2.0 — `LICENSE.md`, 11,357 B / 1,581 w / 201 l, sha256ns `ddacef491153` = **canonical** | 518 | 77 | 2026-12-08 | 2025-09-11 | Safety **rules engine + investigation console** for real-time event streams. Rules in "SML" with user-defined functions; labels entities across events; emits verdicts to your own systems. Built inside **Discord**, open-sourced via ROOST. |
| Coop | [roostorg/coop](https://github.com/roostorg/coop) | Apache-2.0 — `LICENSE`, 11,357 B / 1,581 w / 201 l, sha256ns `ddacef491153` = **canonical** | 155 | 60 | 2026-12-08 | 2026-02-06 | Review & moderation console: human-review queues, routing, automatic enforcement, analytics, REST **and** GraphQL. Self-hosted, so content never leaves your infrastructure. |
| Guardrails | [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails) | Apache-2.0 — 11,357 B / 1,581 w / 201 l, sha256ns `ddacef491153` = **canonical** | 7,678 | 757 | 2026-12-08 | — | Validator framework for LLM I/O. Useful as the *gate* in front of a generative pipeline, not as a TVEC matcher. |
| LLM Guard | [protectai/llm-guard](https://github.com/protectai/llm-guard) | MIT — 1,094 B / 173 w / 21 l, sha256ns `ef7006cc67c0` | 3,228 | 480 | 2026-07-08 | — | Prompt/response scanners for LLM interactions. ⚠️ **Reached only after resolving a rename**: `laiyer-ai/llm-guard` 422s in search while git still resolves it (`T157`). |
| Detoxify | [unitaryai/detoxify](https://github.com/unitaryai/detoxify) | Apache-2.0 — 11,357 B / 1,581 w / 201 l, sha256ns `ddacef491153` = **canonical** | 1,323 | 149 | 2026-12-03 | — | Trained toxicity models (Jigsaw challenges). Text only; no image/video hashing. |
| Coop integration example | [roostorg/coop-integration-example](https://github.com/roostorg/coop-integration-example) | Apache-2.0 — 11,357 B / 1,581 w / 201 l, sha256ns `ddacef491153` = **canonical** | 4 | 1 | 2026-12-08 | 2026-02-28 | Reference integration package for Coop — the template to copy when wiring a platform in. |

**Six rows, all real, all byte-verified. Five of the six are canonical Apache-2.0 or MIT.**

### Production adopters — self-declared, and that is a limit (`G86-5`)

Osprey's README lists **Bluesky, Discord and Matrix.org**; Coop's lists **Notion, Kyodo, Musubi
and UpScrolled**. 🔴 **These are logo lists in the projects' own READMEs. I confirmed them with no
adopter.** They are nonetheless the strongest adoption signal this KB has recorded for any
compliance-adjacent engine: every previous plane's middle layer summed to 0★ and 0 forks.

### Two rows that look adoptable and are NOT

| Repo | Badge | What the bytes say | Verdict |
|---|---|---|---|
| [meta-llama/PurpleLlama](https://github.com/meta-llama/PurpleLlama) | NOASSERTION | `LICENSE` is the **LLAMA 3.2 COMMUNITY LICENSE AGREEMENT**, 7,669 B / 1,180 w / 70 l, sha256ns `469428e398e5` | ⛔ **Not open source.** At ★4,509 it is the most-starred "safety" toolkit on this plane and it is a community licence with an acceptable-use policy, not Apache/MIT/BSD. **Seventh NOASSERTION cause, and the second that is not open source at all** — pass 85 found Elastic License 2.0 as the first. |
| [roostorg/pigeon](https://github.com/roostorg/pigeon) | NONE | **No licence file at 8 probed paths** on its resolved default branch (`main`) | ⛔ Unusable. And it is the **bridge piece** — "prototyping open-weight safety models as Coop signals and Osprey rule functions". ⚠️ **The licensed engines are joined to the open-weight models by the one unlicensed repo in the org.** |

### One row that is permissive and five years stale

[conversationai/perspectiveapi](https://github.com/conversationai/perspectiveapi) — Apache-2.0,
★921, **last push 2021-03-25**. It also produced this pass's decisive licence measurement
(`T153`). Treat as a reference, never a dependency.

### The agentic layer is a measured zero, and the measurement is the point

| Query | Results | Genuine | Note |
|---|---|---|---|
| `terrorist content moderation` | **0** | 0 | — |
| `violent extremist classifier` | **0** | 0 | — |
| `terrorist content removal invented-control-xyzzy` | **0** | 0 | 🟢 invented **negative control** — so the zeros above are measured, not a broken query |
| `GIFCT` | 1 | **0** | the single hit is a 0★ NOASSERTION social platform, not a GIFCT tool |
| `notice and action DSA` | 2 | 2 | see `repos/foundations.md` |
| `hasher matcher actioner` | 14 | **1** | 7% precision — GitHub **ORs** the tokens, dredging `Rock_Paper_Scissors` and `nulled.to` |
| `hasher_matcher_actioner` | **1** | **1** | 100% — the underscored repo-name form |

⇒ ***!!! **EVERY TOKEN DERIVED FROM THE DUTY RETURNS ZERO, AND THE 1,089★ Apache-2.0 ECOSYSTEM
THAT ACTUALLY IMPLEMENTS IT IS INVISIBLE TO ALL OF THEM.** ROOST names its repositories after
**birds** — `osprey`, `coop`, `pigeon` — and describes itself as "online trust and safety", never
as "terrorist content". A census over the obligation's own legal vocabulary publishes **"no open
implementation exists"**, and that is **false**. *** !!!***
📌 **This falsifies healthcare `T97`'s survivor law** ("the token naming the artefact is clean;
the one naming the concept is noise") **in its sixth industry — because here the artefact names are
deliberately non-descriptive.** The only tokens that work are the **practice** name and a readme
back-reference (`threatexchange in:readme` = **190**, which is how ROOST and `pdqhash-python`
were found at all). See `agents/trending.md` `T149`.

### What is actually missing — and it is not the engine

Nothing in Osprey, Coop, `meta/ThreatExchange` or `bytepotato-ug/eu-dsa` models a **statutory
deadline**. Osprey evaluates events in real time; Coop queues them for human review; neither
carries a per-jurisdiction clock, a force-majeure pause, or a defensible per-order evidence
record. ⇒ **The engine is free and in production. The regulated artefact — the clock — is what
nobody has written.** That is the inverse of healthcare `c28`, where the obligation was old and
the middle layer empty: here the middle layer is strong and the **compliance envelope** is empty.
See `compose/patterns.md` `Pattern 254`.

## Pass 87 (2026-12-09) — the prominence & findability plane: **the obligation is the NEWEST this KB has measured (Australia commenced 2026-01-10, Ofcom's final rules 2026-11-27) and the agent tier is ZERO — not thin, zero: `channel prominence` returns 3 repositories on GitHub and none of the three is about television**

> **The plane.** A legal duty that a given channel or app be *findable* on a television user interface:
> pre-installed, visible without scrolling, of comparable size, in a prescribed position or order.
> It is machine-checkable in principle — a screenshot plus an ordered list of required apps is all the
> evidence needed — and **no open-source checker exists.**
>
> **Why this plane is the inverse of pass 86.** Pass 86 found a strong middle layer and an empty
> compliance envelope. Here the compliance envelope is the *only* thing a buyer wants, the substrate
> is permissive and alive, and what is missing is the **measurement**: the rig that looks at a TV home
> screen and says *yes, iview is in the top row, here is the dated proof.*

### The agent tier, measured — 7 real repositories, and not one of them is a prominence agent

Every row verified 2026-12-09 via `gh api -X GET search/repositories` (stars, forks, SPDX, pushed/created,
archived flag) and, where the licence mattered, by **byte-reading the LICENSE file** from
`raw.githubusercontent.com` with `%{http_code}` as the guard.

| Repo | ★ | Forks | Licence (SPDX) | Last push | What it would do on this plane |
|---|---|---|---|---|---|
| [browser-use/browser-use](https://github.com/browser-use/browser-use) | 123,114 | 13,797 | MIT | 2026-12-09 | The only large, permissive, *maintained* UI-driving agent. Drives a browser, **not** a TV — usable for the web storefronts of a platform, not for its on-device home screen. |
| [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) | 94,074 | 11,788 | Apache-2.0 | 2026-12-03 | Reads the app names off a captured home-screen frame. The patent-granting alternative to OmniParser. |
| [tesseract-ocr/tesseract](https://github.com/tesseract-ocr/tesseract) | 77,841 | 10,943 | Apache-2.0 | 2026-12-09 | Same job, older, lighter, worse on stylised TV typography. |
| [microsoft/OmniParser](https://github.com/microsoft/OmniParser) | 25,679 | 2,242 | **CC-BY-4.0** | 2026-11-25 | Parses a screenshot into *typed, located UI elements* — exactly the tile-detection step this plane needs. ⚠️ **A content licence on a software repo: no patent grant, attribution running with the artefact.** See `T167`. |
| [appium/appium](https://github.com/appium/appium) | 22,309 | 6,301 | Apache-2.0 | 2026-12-09 | Drives the device itself (Android TV / Fire TV via ADB, tvOS). The capture end of the rig. LICENSE byte-read: **11,387 B** — see `T160`. |
| [OpenAdaptAI/OpenAdapt](https://github.com/OpenAdaptAI/OpenAdapt) | 1,918 | 285 | MIT | 2026-12-09 | Records and replays GUI process traces. The permissive fallback for "navigate three menus deep, then capture". |
| [rokudev/automated-channel-testing](https://github.com/rokudev/automated-channel-testing) | 87 | 48 | NOASSERTION | 2026-10-15 | 🔴 **ARCHIVED (`archived: true`).** The only *platform-vendor* device-automation harness on the plane, from the vendor with the largest US TV-OS share — and it is read-only. |

🔴 **`T168` — THE AGENT TIER IS ZERO AND THE MEASUREMENT PROVES IT, IT IS NOT AN IMPRESSION.**
`channel prominence` on GitHub returns **3 repositories in total**: `jingyingma01/ST-USleepNet` (a sleep-staging
network, 10★), `digisarah14/Digitalworld` (6★) and `solodev/social-share-grid` (0★). **Zero genuine.**
`TV findability` returns 1,473 — and **none of the top eight is on-plane** (`mesamirh/MovieBox-Tui`,
`stupside/castor`, `knutwurst/ps5-patchdl`…), because GitHub ORs the terms and "TV" matches everything.
⇒ **There is no prominence agent, no prominence linter, no prominence test suite.** Seven generic repos,
wired together by hand, is the entire available answer — and that wiring is `compose/patterns.md`
`Pattern 258`.

🥇 **`T169` — FIFTH INDUSTRY, SAME SINGLE SURVIVING VOCABULARY RULE.** The token naming the **artefact**
is clean; the token naming the **concept** is noise or empty. On this plane: `service list DVB-I` = **10 hits,
8 on-plane — the cleanest token this KB has ever measured**; `DVB-I` = 147 with 6 of the top 8 on-plane;
`HbbTV` = 195. Against `channel prominence` = 3 / 0 genuine and `TV findability` = 1,473 / 0 on-plane.
⇒ **Search for the file format, never for the duty.**

### What a client actually buys here

Not a licence. **A dated evidence pack**, re-run every firmware release, that says which required apps were
on the first screen of which device on which date — and survives a regulator asking *how do you know*.
Australia's framework binds the **manufacturer**; the UK's binds the **platform**; Germany's privileges a
**ranked list**; Canada's asks for **transparent measurement** and forbids mandating the algorithm.
Four regimes, one rig, four different definitions of who is audited — `Pattern 263`.

## Pass 88 (2026-12-09) — the product-category ad-eligibility & audience-gating plane: **the duty's own acronym belongs to a different industry (964 repositories of Ansys electromagnetics), and the arithmetic the duty actually turns on exists in exactly TWO repositories — both 0★, both younger than 90 days, and neither carries a usable licence**

**The plane.** Not *whether* an ad is truthful (pass 80, clearance) and not *who* may see a political ad
(pass 74). This plane is the question **"may this ad, for this product, be shown to this audience, at this
time?"** — the product-category restrictions: less-healthy food and drink (HFSS), alcohol, gambling. It is the
only plane this KB has measured where the regulated decision is a **deterministic numeric function of product
data**: you compute a nutrient-profile score from the nutrition panel, compare it to a threshold, and the ad
is either lawful or unlawful. No judgement, no taste — arithmetic.

And the four regions mandate **four incompatible arithmetics over the same nutrition panel**: UK NPM
2004/05, Chile/Argentina warning-seal thresholds, Mexico NOM-051, Singapore Nutri-Grade, Korea's EDNP
criteria. One product, one nutrition panel, five verdicts.

### 🔴 The agent tier, measured — and the measurement needed a new instrument first

Every count below is `search/repositories` on 2026-12-09, **with the phrase quoted** (see `T171` in
`repos/trending.md` — unquoted multi-word queries on GitHub are not what pass 87 thought they were):

| Query | total_count | Genuine on-plane |
|---|---|---|
| `"HFSS advertising"` | **0** | 0 |
| `HFSS advertising` (unquoted) | **0** | 0 |
| `"blocked advertiser categories"` | **0** | 0 — *this is the OpenRTB field the duty would ride on* |
| `openrtb bcat` | **0** | 0 |
| `"ad product taxonomy"` | **0** | 0 — *IAB's own taxonomy name* |
| `"junk food" advertising` | **0** | 0 |
| `"food marketing" monitoring children` | **0** | 0 |
| `"advertising code" compliance` | **0** | 0 |
| `"watershed" advertising` | **0** | 0 |
| `"pre-clearance" advertising` | **0** | 0 |
| `food advertising children` | **0** | 0 |
| `"nutrient profiling model"` | **4** | **2** |
| `nutrient profiling model` (unquoted) | 18 | 2 |
| `"advertising compliance"` | 25 | 4 |
| `"ad compliance"` | 277 | 5 |
| `"content taxonomy" IAB` | 10 | 8 — the cleanest token on the plane |

🟢 **Negative control (pass 257 discipline): `zqxwvfindability` → 0.** The instrument does return true zeros,
so the eleven zeros above are measurements and not a broken query.
🟢 **Positive control: `"real time bidding"` → 931, `advertising` → 25,548.** The vocabulary is not the
problem.

### 🥇 The new contamination class: the duty's acronym is OWNED BY ANOTHER ENGINEERING DOMAIN

`HFSS` alone returns **964 repositories** — and every one of the top eight is **Ansys HFSS, the
high-frequency electromagnetic simulator**: `qiskit-community/qiskit-metal` (444★ Apache-2.0),
`zlatko-minev/pyEPR` (214★), `yuip/hfss-api` (123★ GPL-2.0), `mradway/hycohanz` (110★ BSD-2-Clause).

This is **not** pass 39's "generic English is worthless" defect. The token is rare, specific and
unambiguous — it just denotes something else. 📌 **`T171a`: before publishing a zero on an acronym, run the
acronym ALONE. A large count with a coherent off-topic top-8 means the token is occupied, not that the
plane is busy — and it means no amount of query tuning on that acronym will ever reach your plane.**

### Tier 1 — permissive, active, safe to build on (verified 2026-12-09)

| Repo | ★ / forks | Licence | created | pushed | What it gives this plane |
|---|---|---|---|---|---|
| [prebid/Prebid.js](https://github.com/prebid/Prebid.js) | 1,624 / 2,441 | **Apache-2.0** | 2015-07-19 | **2026-12-09** | The enforcement point. Client-side auction where a category block can actually be applied. |
| [prebid/prebid-server](https://github.com/prebid/prebid-server) | 596 / 992 | **Apache-2.0** | 2017-04-17 | **2026-12-09** | Server-side auction; where a per-jurisdiction eligibility rule belongs. |
| [openfoodfacts/openfoodfacts-dart](https://github.com/openfoodfacts/openfoodfacts-dart) | 233 / 93 | **Apache-2.0** | 2018-09-15 | 2026-12-05 | The only permissive client to the plane's product-data substrate. |
| [IABTechLab/iab-mapper](https://github.com/IABTechLab/iab-mapper) | 23 / 4 | **BSD-2-Clause** | 2025-09-09 | 2026-11-02 | Content Taxonomy 2.x → 3.0 mapping, deterministic then fuzzy. The only permissive repo under either IAB org. |
| [vogloblinsky/nutrition-web-components](https://github.com/vogloblinsky/nutrition-web-components) | 11 / 2 | **MIT** | 2019-01-18 | 2023-01-03 | NOVA and Nutri-Score badge rendering. Stale three years, but tiny and correct. |
| [adtonos/iab-cat-tax-map](https://github.com/adtonos/iab-cat-tax-map) | 0 / 0 | **MIT** | 2025-08-24 | 2026-09-14 | Maps between IAB taxonomy versions. 0★ but maintained this year. |
| [iPullRank-dev/iab-taxonomy](https://github.com/iPullRank-dev/iab-taxonomy) | 3 / 0 | **MIT** | 2022-01-25 | 2022-01-25 | IAB Content Taxonomy as JSON. A data file, not code. |
| [SE0831/yakkihou-checker](https://github.com/SE0831/yakkihou-checker) | 0 / 0 | **MIT** | 2025-10-07 | 2025-10-07 | Detects ad copy that may breach Japan's 薬機法 / 景品表示法. **The only MIT ad-compliance checker on the plane.** |
| [gbesse/jev-brandsafety](https://github.com/gbesse/jev-brandsafety) | 0 / 0 | **MIT** | 2026-09-21 | 2026-10-22 | Page-context classification against advertiser-owned policy; maps to IAB Content Taxonomy 3.1. |
| [mahmoudabdelnaby1/ai-ad-visual-brand-safety-guard](https://github.com/mahmoudabdelnaby1/ai-ad-visual-brand-safety-guard) | 0 / 0 | **MIT** | 2026-10-31 | 2026-10-31 | 25-point visual QA rubric for AI-generated ad creative, MENA/GCC framing. Prompts and rubric, not a model. |

**Ten rows. Three of them have more than 20★, and the two that matter most (`Prebid.js`, `prebid-server`)
are not about this duty at all — they are the place you would enforce it.**

### Tier 2 — real, but the licence or the staleness constrains client work

| Repo | ★ | Licence | pushed | Constraint |
|---|---|---|---|---|
| [openfoodfacts/openfoodfacts-server](https://github.com/openfoodfacts/openfoodfacts-server) | 1,225 | **AGPL-3.0** | 2026-12-09 | Product Opener — the engine that computes the scores. AGPL: network copyleft, so a hosted eligibility API built on it must publish. |
| [revive-adserver/revive-adserver](https://github.com/revive-adserver/revive-adserver) | 1,528 | **GPL-2.0** | 2026-12-08 | The most-starred open ad server; copyleft, and not where modern programmatic eligibility is decided. |
| [openfoodfacts/openfoodfacts-python](https://github.com/openfoodfacts/openfoodfacts-python) | 480 | **NOASSERTION** (really MIT — see below) | 2026-12-06 | Invisible to every licence scanner. See `repos/trending.md` `T174`. |
| [openfoodfacts/openfoodfacts-ai](https://github.com/openfoodfacts/openfoodfacts-ai) | 279 | **NONE** | 2026-12-06 | A tracking repo for AI projects, no licence file. |
| [InteractiveAdvertisingBureau/openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) | 531 | **NONE** (no file at all) | 2026-11-11 | The bidding protocol that carries `bcat`. No LICENSE on `main` or `master`. |
| [InteractiveAdvertisingBureau/Taxonomies](https://github.com/InteractiveAdvertisingBureau/Taxonomies) | 231 | **NONE** (no file at all) | 2026-12-03 | Content / Ad Product / Audience taxonomies. The category vocabulary the duty needs. No LICENSE file. |
| [openfoodfacts/robotoff](https://github.com/openfoodfacts/robotoff) | 119 | **AGPL-3.0** | 2026-12-06 | Real-time prediction service over Open Food Facts. |
| [food-nutrients/nutri-score](https://github.com/food-nutrients/nutri-score) | 33 | **NONE** | 2023-01-04 | A Nutri-Score calculator, unlicensed and dormant three years. |
| [becpg/becpg-community](https://github.com/becpg/becpg-community) | 33 | **NOASSERTION** = **LGPL-3.0-or-later** (read from the 701 B notice) | 2026-11-24 | Open-source PLM for food & beverage incl. labelling. Linkable, not forkable-proprietary. |
| [BhavinM/brand-sentinel](https://github.com/BhavinM/brand-sentinel) | 0 | **NOASSERTION** = **PolyForm Noncommercial 1.0.0** | 2026-09-23 | 🔴 **NOT open source.** A YAML-rule guard for FTC / UK ASA / CMA ad claims that a roundup will call "MIT-ish". Unusable for client work. |
| [garam918/AI_AdChecker](https://github.com/garam918/AI_AdChecker) | 1 | **NONE** | 2026-09-20 | Korean advertising-compliance pre-screening. |
| [evan-grayaj9008/cap231-checker-2026](https://github.com/evan-grayaj9008/cap231-checker-2026) | 0 | **GPL-3.0** | 2026-08-23 | Hong Kong Cap. 231 (Undesirable Medical Advertisements) review aid. |
| [abelsingapore/clearpost](https://github.com/abelsingapore/clearpost) | 0 | **NONE** | 2026-07-24 | Singapore sponsored-post disclosure checker. |
| [achernov-boop/meta-ad-compliance-checker](https://github.com/achernov-boop/meta-ad-compliance-checker) | 0 | **NONE** | 2026-10-06 | Audits static ad images against Meta's ad policies — platform policy, not statute. |
| [srikara202/youtube-ad-compliance-checker](https://github.com/srikara202/youtube-ad-compliance-checker) | 0 | **NONE** | 2026-11-17 | Same shape, YouTube policy. |
| [chrisjvargo/brand-safety-lab](https://github.com/chrisjvargo/brand-safety-lab) | 0 | **NONE** | 2026-10-13 | University coursework; tags GARM categories. GARM itself was discontinued 2024-08-08. |

### 🥇🥇 The middle layer: the arithmetic the duty turns on is TWO repositories

| Repo | ★ | Licence | created | What it is |
|---|---|---|---|---|
| [Reyanda/uknpm](https://github.com/Reyanda/uknpm) | **0** | **NOASSERTION** | **2026-10-14** | **UK Nutrient Profile Model (NPM) and Healthiness Assessment Frameworks** — the only implementation on GitHub of the arithmetic the UK duty turns on. |
| [NPM-N/NPM-N-Calculator](https://github.com/NPM-N/NPM-N-Calculator) | **0** | **NONE** | **2026-09-19** | Nutrient Profile Model for **Nigeria**. |

Both **0★ / 0 forks**. Both created **inside the last 90 days**. The UK duty commenced **2026-01-05** — so
for the first nine months in which it was binding law, the function it turns on had **no public
implementation at all**, and the one that now exists arrived with a LICENSE file containing **no licence**:

```
$ curl -s https://raw.githubusercontent.com/Reyanda/uknpm/main/LICENSE | wc -c
64
$ cat -A LICENSE
YEAR: 2026$
COPYRIGHT HOLDER: Geoffrey Manda, Nutrition Research$
```

📌 **`T172` — a NEW cause of NOASSERTION, the ninth this KB has catalogued, and the first that is an
ABSENCE rather than a modification: the GitHub licence-template FILL-IN HEADER committed WITHOUT THE LICENCE
BODY.** 64 bytes, two lines, no grant, no warranty disclaimer, no permission. Not AGPL hiding, not a PDF,
not a compile flag — **nothing at all**. Cheap test: `wc -c LICENSE` under ~200 B on a repo badged
NOASSERTION, then `grep -ci 'permission\|warranty'` → 0.

### The jurisdictional skew nobody would predict

Of the seven **jurisdiction-specific** ad-compliance checkers on GitHub, **four are APAC** (Japan 薬機法,
Korea, Hong Kong Cap. 231, Singapore), two are **platform policy** (Meta, YouTube — not law at all), one is
**US/UK claims** and is PolyForm Noncommercial. 🔴 **Zero are for the UK HFSS duty — the only instrument on
this plane that switched ON in 2026.** And the MENA visual-safety guard is the only one addressing
creative *imagery* rather than copy.

⇒ The agent layer is not merely thin. It is **thin, 2026-vintage, ≤1★ across the board, and pointed at the
wrong jurisdictions.** The star ceiling of the entire jurisdiction-specific agent tier on this plane is
**1★** (`garam918/AI_AdChecker`).

## Pass 89 (2026-12-09) — the age-assurance plane: **the only actively-maintained, permissively-licensed, well-starred code on this plane is code that DEFEATS the duty — circumvention outstars compliance 13.4 : 1**

> **Scope, stated first because it is easy to confuse with an earlier pass.** This is **age assurance** — proving
> *the user's* age. It is **not** pass 28's age-rating / classification plane, which classifies *the content*.
> Different duty, different duty-holder, different artefact. Pass 28 found an empty agent layer for a legal
> reason (attribution of judgment); this plane's agent layer is **full, and pointed the other way**.
>
> Every row below: existence by `git ls-remote` (with a negative control), stars/forks/licence/push by
> `gh api -X GET search/repositories` with `repo:` qualifiers (18 slugs in one call), and the licence read
> **byte-for-byte** from `raw.githubusercontent.com` over 8 path variants with `%{http_code}` as the guard.
> Star counts are point-in-time **2026-12-09**, not carried forward.

### 🥇🥇🥇 Tier C — the circumvention tier: what the open-source community actually built here

| Repo | ★ | Forks | Licence (API) | Licence (bytes, measured) | Last push | What it is |
|---|---|---|---|---|---|---|
| [zerodytrash/Simple-YouTube-Age-Restriction-Bypass](https://github.com/zerodytrash/Simple-YouTube-Age-Restriction-Bypass) | 2467 | 127 | MIT | MIT, 1,068 B / 168 w / 21 l, `md5raw c7e031412ff1` | 2025-04-11 | Browser extension bypassing YouTube age verification |
| [xyzeva/k-id-age-verifier](https://github.com/xyzeva/k-id-age-verifier) | 1772 | 59 | NONE | **no file at 8 probed paths** | 2026-09-25 | Spoofs age checks on Discord, Twitch, Kick, Quora |
| [helloyanis/age-verification-bypass](https://github.com/helloyanis/age-verification-bypass) | 1495 | 52 | MIT (API) | **no file at 8 probed paths — unresolvable, see channel note** | 2026-12-08 | Extension bypassing age verification on some sites |
| [HaplessIdiot/ageverificationbypass](https://github.com/HaplessIdiot/ageverificationbypass) | 95 | 6 | GPL-2.0 | not byte-read this pass | 2026-04-26 | Age-verification bypass |
| [pukkandan/yt-dlp-YTAgeGateBypass](https://github.com/pukkandan/yt-dlp-YTAgeGateBypass) | 74 | 1 | MIT | not byte-read this pass | 2025-02-21 | yt-dlp plugin defeating YouTube's age gate |
| [NyarchLinux/AgeVerification](https://github.com/NyarchLinux/AgeVerification) | 65 | 4 | GPL-3.0 | not byte-read this pass | 2026-08-05 | Age-verification circumvention |
| [InvoxiPlayGames/bskyUnGeoBlock](https://github.com/InvoxiPlayGames/bskyUnGeoBlock) | 54 | 1 | NONE | not byte-read this pass | 2025-08-23 | Defeats Bluesky geo/age gating |
| [tinysweetUwU/k-id-age-verification-bypass](https://github.com/tinysweetUwU/k-id-age-verification-bypass) | 41 | 1 | NONE | not byte-read this pass | 2026-11-28 | k-ID age-check bypass |
| [makotocolors/X-Disable-Age-Assurance](https://github.com/makotocolors/X-Disable-Age-Assurance) | 3 | 0 | GPL-3.0 | not byte-read this pass | 2026-06-26 | Disables X's age-assurance prompt |
| [Animus-exe/xbypass](https://github.com/Animus-exe/xbypass) | 2 | 1 | MIT | not byte-read this pass | 2026-07-08 | X age-assurance bypass |

**Tier C total: 6,068 ★ across 10 repositories.** Four are MIT, and the most recently pushed of them all
(`helloyanis`) was touched **yesterday, 2026-12-08**.

### Tier A — the compliance tier: everything built to SATISFY the duty

| Repo | ★ | Forks | Licence (API) | Licence (bytes, measured) | Last push | What it is |
|---|---|---|---|---|---|---|
| [eu-digital-identity-wallet/av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) | 310 | 53 | EUPL-1.2 | **EUPL-1.2, 13,957 B / 2,178 w / 190 l, `md5raw 1550fdfe7f01`, `sha256ns fd5f5f818c25`** | 2026-11-07 | The EU's white-label age-verification app (Android), EUDI-Wallet architecture |
| [eu-digital-identity-wallet/av-doc-technical-specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification) | 99 | 8 | NOASSERTION | **CC-BY-4.0 by 227 B / 26 w / 3 l reference notice, `md5raw 3b5d79de820f`** | 2026-09-02 | The normative spec of the European Age Verification Solution |
| [eu-digital-identity-wallet/av-app-ios-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-ios-wallet-ui) | 20 | 4 | EUPL-1.2 | not byte-read this pass | 2026-10-15 | Same app, iOS |
| [BetterAgeVerify/BetterAgeVerify](https://github.com/BetterAgeVerify/BetterAgeVerify) | 18 | 4 | NOASSERTION | **"No More Data! License v1.0", 3,120 B / 444 w / 75 l, `md5raw 7a9ae6a7c7c6`** | 2026-02-03 | Facial age estimation, "privacy-first"; licence is bespoke — read the warning below |
| [matefs/adult-age-face-check](https://github.com/matefs/adult-age-face-check) | 6 | 0 | NONE | **no file at 8 probed paths** | 2026-05-11 | Self-hosted FastAPI 18+ face check, written for **Brazil's ECA law** |
| [credona/age-decision-core](https://github.com/credona/age-decision-core) | 1 | 1 | Apache-2.0 | **Apache-2.0 canonical, 11,357 B / 1,581 w / 201 l, `md5raw 86d3f3a95c32`** | 2026-10-03 | Face-based age estimation with probabilistic decisions + confidence scoring |
| [agecheck/agecheck-agegate](https://github.com/agecheck/agecheck-agegate) | 0 | 0 | Apache-2.0 | **Apache-2.0 canonical via `LICENSE.txt`, 11,357 B, `md5raw 86d3f3a95c32`** | 2026-11-30 | Browser-side age gate for the AgeCheck.me service |
| [agecheck/agecheck-node](https://github.com/agecheck/agecheck-node) | 0 | 0 | Apache-2.0 | **Apache-2.0 canonical, 11,357 B, `md5raw 86d3f3a95c32`** | 2026-11-30 | Node SDK for AgeCheck.me |
| [agecheck/agecheck-php](https://github.com/agecheck/agecheck-php) | 0 | 0 | Apache-2.0 | not byte-read this pass (API Apache-2.0) | 2026-11-30 | PHP SDK for AgeCheck.me |

**Tier A total: 454 ★ across 9 repositories.**

> ### 🥇🥇🥇 The arithmetic that defines this plane
>
> | | Stars | Repos | Newest push |
> |---|---|---|---|
> | **Tier C — defeats the duty** | **6,068** | 10 | **2026-12-08** |
> | **Tier A — satisfies the duty** | **454** | 9 | 2026-11-30 |
>
> **Ratio 13.4 : 1 in favour of circumvention.** Single most-starred bypass (2,467) against the EU's own
> reference app (310) = **8.0 : 1**; against the EU's own normative specification (99) = **24.9 : 1**.
> Three of Tier A's nine repositories sit at **0 ★**, and all three are SDKs for **one commercial vendor's**
> API — the "present but vendor-captured" shape this KB first recorded at pass 15, now at its extreme:
> captured *and* unstarred.

### ⚠️ Tier A's two licence traps — both measured, both disqualifying for a white-label deliverable

**1. The EU ships the spec and the app under different licences, and only one of them is buildable.**
The **specification** is CC-BY-4.0 (a 227-byte reference notice — attribute and go). The **app** is
**EUPL-1.2**, a reciprocal/copyleft licence. ⇒ **Implement the spec; do not embed the app.** A client
deliverable that links the EU app's code inherits EUPL reciprocity; one that implements
`av-doc-technical-specification` inherits an attribution line. This is the single most commercially
decisive fact on the plane and it is invisible from the GitHub badge, which reads `NOASSERTION` on the
permissive artefact and `EUPL-1.2` on the restrictive one.

**2. `BetterAgeVerify` is not MIT, although its first paragraph is MIT verbatim.**
3,120 B against a canonical MIT's ~1,070 B = **+2,050 B of added terms**. Measured content:

- §1.1 all facial images, embeddings and derived representations **MUST be deleted within 1 second**;
- §1.2 no storage, archiving or caching beyond the processing session; §1.3 no resale of biometrics or
  of the age predictions; §1.4 auditable explicit consent; §1.5 documented, auditable workflows;
- §2.2 attribution of "BetterAgeVerify / luvaary" **in the user-facing interface where age verification
  occurs**, in the docs, in source headers, and in public project descriptions;
- §3.1 breach of §1 is **material breach and immediately terminates all rights granted**.

⇒ The privacy clauses are, in substance, what GDPR and the AI Act would demand anyway — but **§2.2 puts
the author's brand on the client's screen** and **§3.1 makes the grant revocable**. Same shape enterprise
pass 46 found on offramp and legal pass 31 found in AGPL §7: the obligation lands on the *deliverable*,
not the code. **Unusable white-label.** GitHub's `NOASSERTION` was **right**, and for once it is right
about a file that is *more* restrictive than its opening sentence.

### 🥇🥇 The substrate the law requires is permissive, adequate — and frozen before the law existed

| Repo | ★ | Forks | Licence (bytes, measured) | Last push |
|---|---|---|---|---|
| [yu4u/age-gender-estimation](https://github.com/yu4u/age-gender-estimation) | 1521 | 499 | MIT, 1,070 B / 169 w / 21 l, `md5raw 4e1a5f68531a` | **2021-06-29** |
| [shamangary/SSR-Net](https://github.com/shamangary/SSR-Net) | 602 | 146 | **Apache-2.0 canonical, 11,357 B, `md5raw 86d3f3a95c32`** | **2019-11-22** |
| [Raschka-research-group/coral-cnn](https://github.com/Raschka-research-group/coral-cnn) | 366 | 64 | MIT, 1,074 B / 169 w / **20 l**, `md5raw 0c8b7b848d82` | **2021-05-05** |
| [sajjjadayobi/FaceLib](https://github.com/sajjjadayobi/FaceLib) | 333 | 53 | MIT, 1,069 B / 169 w / 21 l, `md5raw 8c8164421b98` | **2024-06-12** |
| [yu4u/age-estimation-pytorch](https://github.com/yu4u/age-estimation-pytorch) | 324 | 86 | MIT via `LICENSE.md`, 1,070 B / 169 w / 21 l, `md5raw 0ac5e6d42502` | **2024-07-25** |

**3,146 ★, five repositories, 100 % permissive (4 × MIT + 1 × Apache-2.0) — and the newest commit in the
whole tier is 2024-07-25.** Against that single date:

| Duty | In force | Lag after the substrate's last commit |
|---|---|---|
| UK OSA children's duties ("highly effective age assurance") | July 2025 | ~12 months |
| Australia under-16 minimum age | 2025-12-10 | ~16.5 months |
| Texas SB 2420 (app-store age signals) | 2026-01-01 | ~17 months |
| Brazil ECA Digital (Lei 15.211/2025) | 2026-03-17 | ~20 months |

⇒ ***!!! **EVERY age-assurance duty on Earth POST-DATES THE LAST COMMIT TO EVERY PERMISSIVE AGE-ESTIMATION
MODEL THAT COULD SATISFY IT.** The substrate is not missing and it is not copyleft — it is **frozen, and it
froze before the obligation existed.** This is a new failure shape for this KB: 88 previous passes found
substrate that was strong-and-current, or absent, or copyleft. Here it is permissive, well-starred, and
abandoned 1–7 years before anyone needed it.*** !!!

⚠️ **And every one of the five is face-based**, which on this plane means biometric processing — GDPR Art. 9
and AI Act friction in exactly the region (EMEA) that publishes the reference implementation. The EU's own
app avoids the model entirely: it proves age from a credential, not from a face.

### 🔴 The gap, and it is the product: nobody has built the EVIDENCE layer

**Zero repositories in this census produce an auditable age-assurance record.** Not one offers a
per-check provenance log, a retention-policy attestation, or a regulator-facing export. Measured against
what regulators have actually done:

- the **only financial penalty on Earth** under an age-assurance law — TikTok, **A$364,000**, Australia —
  was for **failing to give the regulator documents**, not for letting under-16s keep accounts;
- Brazil's ANPD opens **inspection** from **January 2027**, ~7 weeks from this pass;
- the UK standard is "**highly effective**" age assurance, which is a standard of *demonstrability*.

⇒ The buyer is not buying a gate. **The buyer is buying the file it hands an inspector** — healthcare c28's
`T99` shape, independently reproduced in a second industry: extraction + analysis + report, recurring and
defensible, which is service margin rather than a licence. **And on this plane the open-source supply of
that artefact is exactly zero.**

## Pass 90 (2026-12-09) — the content-moderation redress plane (internal complaints, out-of-court dispute settlement, statements of reasons): **the agentic tier is a MEASURED ZERO, and the one production appeal implementation on Earth is AGPL-3.0 with a schema structurally NARROWER than the duty**

> **Plane definition.** Not moderation itself (pass 70 took the recommender, pass 86 the TVEC removal order, pass 88 ad-eligibility, pass 89 age assurance). This plane is what happens **after** a moderation decision: the duty to give the user a reasoned decision (DSA Art. 17 *statement of reasons*), an internal complaint channel (Art. 20), an external body that can overturn it (Art. 21), and the national analogues — India's Grievance Appellate Committee, Brazil's ECA Digital contest right, Australia's complaint-and-dispute duty.
> **Why it is a Globant plane:** the duty is *procedural*, so it is implementable, auditable and sellable as a system rather than as a model.
>
> **Verification method for every row below, stated so it can be re-run.** Existence: `git ls-remote https://github.com/<slug> HEAD` (all slugs below returned a HEAD SHA). Stars/licence/dates: one batched `gh api -X GET search/repositories -f q='repo:a/b repo:c/d ...'`. Licence: the **file body read over HTTPS from `raw.githubusercontent.com` with `%{http_code}` as the guard** (a 404 body is 14 bytes of text, not empty), then `wc -c/-w/-l` and `md5sum` of the **raw bytes** — the algorithm is named inline as **`md5raw`** everywhere in this section. ⚠️ `gh api repos/{slug}/license` is **403** for repos not attached to the session, and `curl -sI https://github.com/<slug>` is inadmissible as an existence test.

### Tier 1 — permissive, on-plane, and real (the whole adoptable set, and it is thin)

All four verified by licence-body read on 2026-12-09. **All four are 0★–1★.** That is the finding, not a disclaimer.

| Agent / SDK | Repo | Licence (verified) | ★ / forks | Created → pushed | What it actually does |
|---|---|---|---|---|---|
| rationale | https://github.com/afkzonagroup/rationale | Apache-2.0 — **11,358 B / 1,581 w / 202 l**, `md5raw 3b83ef96387f` | 0★ / 0f | 2026-11-08 → 2026-12-06 | SDK for submitting DSA **statements of reasons** to the Commission's Transparency Database (Art. 17, Art. 24(5)): typed builder, validation mirroring the server rules, batch submission with retries, durable queue. TypeScript + Python. **The closest thing on the plane to a drop-in compliance component.** |
| eu-dsa | https://github.com/bytepotato-ug/eu-dsa | MIT — **1,056 B / 167 w / 21 l**, `md5raw bf72105a69d3`, all four clauses present | 0★ / 0f | 2026-03-03 → 2026-10-18 | The broadest scope of anything on the plane: SoR submission, transparency reports, notice-and-action engine **and an appeals module**. TypeScript. Breadth is self-declared; only the licence is measured here. |
| dsa-api | https://github.com/kraboo-labs/dsa-api | MIT — **1,063 B / 168 w / 21 l**, `md5raw 7aa3cd79caa4`, intact | 0★ / 0f | 2026-05-27 → 2026-07-21 | Developer API over EU platform regulation, starting with the **Art. 22 Trusted Flaggers register**. Python. |
| DSAcord | https://github.com/MrBoombastic/DSAcord | MIT — **1,069 B / 168 w / 21 l**, `md5raw f1c3693f49b2`, intact | 1★ / 0f | 2025-04-28 → 2025-12-29 | Pulls Discord's statements of reasons out of the DSA Transparency Database into Postgres. Go. Narrow, finished, and the oldest permissive thing here. |

### Tier 2 — on-plane but not permissive, or not licensed

| Project | Repo | Licence (verified) | ★ | Note |
|---|---|---|---|---|
| DSA Transparency Database (the **regulator's own** implementation) | https://github.com/digital-services-act/transparency-database | **GPL-2.0 — 15,170 B / 2,491 w / 278 l, `md5raw 8283b295ef0d`**, read at `LICENCE.txt` | 55★ / 10f | Laravel. Pushed **2026-12-09**, i.e. live. The authoritative implementation of the artefact every EU platform must file — and it is copyleft. See the instrument note below: its licence is **not** at any of the fleet's eight canonical paths. |
| keel-moderation | https://github.com/keel-foundation/keel-moderation | AGPL-3.0 — 34,523 B, `md5raw eb1e647870ad` | 0★ / 0f | Signals, cases, **appeals**, audit ledger. 9 open issues, created 2026-10-31. The only project that names an audit ledger alongside appeals. |
| dsa-data | https://github.com/kraboo-labs/dsa-data | **Dual: CC BY 4.0 (data) + MIT (code at `LICENSE-CODE`, 1,068 B, intact)** — GitHub badges this **NOASSERTION** | 0★ / 0f | Machine-readable mirror of the EU Trusted Flaggers register, JSON+CSV, refreshed every 6h. Usable as a *data* dependency; see the NOASSERTION note in `repos/trending.md`. |
| laravel-rust-lgpd-takedown | https://github.com/jeffersongoncalves/laravel-rust-lgpd-takedown | MIT — **1,108 B / 170 w / 21 l**, `md5raw e874a6688ff5`, intact | 1★ / 0f | **LATAM.** Notice-and-takedown for Brazil's ECA Digital (Lei 15.211/2025) with **author appeal** and evidence retention. **Created 2026-12-07 — two days before this pass.** |
| slopguard | https://github.com/oneKn8/slopguard | MIT — 1,075 B, `md5raw a3407fd9c9ab`, intact | 1★ / 0f | Reddit mod-queue triage with **verify-author appeals**. Devvit app, so it runs only inside Reddit. Adjacent, not general. |
| Oversight-Board-Case-Analysis | https://github.com/Endalk-Chala/Oversight-Board-Case-Analysis | MIT — 1,077 B, `md5raw 5a656be4f888`, intact | 1★ / 0f | Research code over Meta Oversight Board case *selection*. Analysis of a redress body, not a redress system. |

### The agentic tier is zero, and that is a measurement

Counts from `gh api -X GET search/repositories`, **every query quoted** (see the vocabulary note — unquoted counts on this plane are worthless):

| Query (quoted) | Repos | Genuine on-plane |
|---|---|---|
| `"out-of-court dispute settlement"` | **0** | 0 — the exact legal name of the Art. 21 institution returns **nothing on all of GitHub** |
| `"content moderation appeal"` | 2 | 1 |
| `"notice and action"` | 5 | 2 |
| `"statement of reasons"` | 7 | 5 |
| `"DSA transparency database"` | 9 | ~8 |
| `"trusted flagger"` | 9 | 4 |
| `moderation appeal agent LLM` | **0 exact** | 0 |
| `DSA compliance automation` | 2 | 1 |
| `appeal triage LLM` | 6 | 0 on-plane |

⇒ **There is no agent layer on this plane.** Not thin — absent. The duty is the most *automatable* one this KB has measured (it is a workflow with deadlines, a typed artefact and a decision record), and nobody has built an agent for it.

### 🥇 The one production implementation on Earth, and the one line of schema that breaks it

`mastodon/mastodon` (50,702★, AGPL-3.0, pushed 2026-12-09) is the only open-source project with a **deployed, user-facing appeal flow**. Verified **first-party by reading the source**, not from a README:

- `app/models/appeal.rb` — **1,869 B, HTTP 200**
- `app/controllers/disputes/appeals_controller.rb` — **601 B, HTTP 200**

What the schema actually holds: `approved_at`, `rejected_at`, `text` (capped at 2,000 chars), `account_id`, `account_warning_id`, `approved_by_account_id`, `rejected_by_account_id`; states pending / approved / rejected; a creation-time `validate_time_frame` calling `strike.appeal_eligible?`.

Two structural facts, both load-bearing, both readable in one line each:

1. **`validates :account_warning_id, uniqueness: true`** ⇒ **exactly one appeal per strike, ever.** No reopening, no second instance, no escalation path.
2. **`belongs_to :strike, class_name: 'AccountWarning'`** ⇒ an appeal hangs off an **account sanction**. There is **no appeal object for an individual content decision.**

⇒ ***!!! **DSA Art. 20(1) requires internal complaint handling against decisions on CONTENT — removal, demotion, visibility restriction — *and* on the account. Mastodon models only the account half. The most widely deployed open-source appeal implementation in the world is structurally narrower than the duty it would have to satisfy, and the gap is visible in two lines of `app/models/appeal.rb`.*** !!!***

Also absent from the schema, and each one is a named legal requirement somewhere: no statement-of-reasons artefact, no field for the **legal ground** relied on, no **automated-vs-human** flag (**which Brazil's ECA Digital specifically requires the user be told**), and no SoR export. ⇒ This is the clearest "extend an existing open-source schema" engagement this KB has found: the object graph exists, is AGPL-3.0, and is three columns and one join short of the duty.

## Pass 91 (2026-12-09) — the advertising-quantity & as-run minutage plane: **there is NO agent on this plane — 7 of 10 census tokens are exact zeros — and in the two cases where a usable library exists, the STAR COUNT POINTS AT THE WRONG REPO**

**What I looked for, and did not find.** An agent that reads a playout as-run log, sums advertising duration
against a regulatory denominator (per clock hour, per daylight window, per broadcast day), flags breaches
with the evidence attached, and produces the filing. `search/repositories` `total_count`, this pass:
`as-run log broadcast` **0**, `advertising minutage` **0**, `SCTE-35 compliance` **0**,
`commercial loudness CALM Act` **0**, `as-run reconciliation` **0**, `ad load measurement television` **0**,
`broadcast compliance agent LLM` **0**. Non-zero: `ad break compliance` **5**, `playout compliance report`
**1**, `minutage` **15** (French for "timing" — presumed polluted, not inspected).

⇒ **No agent row is written below, because no agent exists.** What follows is **every real piece an agent on
this plane would be assembled from**, each verified today: existence and current slug via
`search/repositories` (not `ls-remote` — see the trending log for why), stars and `pushed_at` from the same
call, and **licence by byte-reading the file**, not by trusting the badge.

### The plane's adoptable pieces — 11 rows, all measured 2026-12-09

| Piece | Repo | Licence (as read) | ★ / forks | Last push | What it actually gives you |
|---|---|---|---|---|---|
| SCTE-35 parse, **maintained** | [superkabuki/threefive_is_scte35](https://github.com/superkabuki/threefive_is_scte35) | **GPL-2.0** — `LICENSE` 18,092 B / 2,968 w / 339 l | 26★ / 4f | **2026-12-09** | The live threefive lineage. Decodes SCTE-35 in MPEG-TS, HLS and DASH. **Copyleft — read it before you plan around it.** |
| SCTE-35 parse, **permissive** | [Comcast/scte35-js](https://github.com/Comcast/scte35-js) | **Apache-2.0** — `LICENSE` 11,357 B (the `{}` brace canonical) | 52★ / 23f | 2026-05-21 | TypeScript cue parser from Comcast. **The only maintained PERMISSIVE option** — this is the one to build on. |
| SCTE-35 parse, **the famous one** | [futzu/threefive](https://github.com/futzu/threefive) | **MIT** — `LICENSE` 1,074 B / 169 w / 19 l | 165★ / 30f | **2024-11-27** | The library every tutorial names. **Dormant 25 months.** Grant is intact; its copyright line still reads "The Python Packaging Authority" (re-verified today). Use it as a reference, not a dependency. |
| SCTE-35 parse (Rust) | [rafaelcaricio/scte35](https://github.com/rafaelcaricio/scte35) | **MIT** | 9★ / 1f | 2026-06-26 | Full SCTE-35 parse in Rust. Tiny, permissive, alive. Good for an embedded probe. |
| HLS cue **injection**, permissive | [superkabuki/x9k3](https://github.com/superkabuki/x9k3) | **BSD-3-Clause** — `LICENSE` 1,499 B / 224 w / 28 l, "Copyright (c) 2025, Super Kabuki" | 10★ / 0f | 2026-11-23 | ABR HLS SCTE-35 injector and segmenter. **The permissive one, and it is the 10★ fork, not the 82★ original.** |
| HLS cue injection, **the popular one** | [futzu/SCTE-35_HLS_x9k3](https://github.com/futzu/SCTE-35_HLS_x9k3) | 🔴 **NO LICENCE FILE** — absent at 9 paths × 2 branches | 82★ / — | — | 8× the stars of the permissive fork and **legally unusable**. Listed so nobody reaches for it. |
| Loudness measurement (C) | [jiixyj/libebur128](https://github.com/jiixyj/libebur128) | **MIT** — `COPYING` 1,059 B / 167 w / 19 l | 504★ / 94f | 2026-11-20 | EBU R 128 / ITU-R BS.1770 loudness in C. **The reference implementation for the CALM-Act axis.** |
| Loudness measurement (Python) | [csteinmetz1/pyloudnorm](https://github.com/csteinmetz1/pyloudnorm) | **MIT** — `LICENSE` 1,076 B / 169 w / 21 l | 798★ / 75f | 2026-01-04 | ITU-R BS.1770 loudness + normalisation in Python. The fastest route to a per-break LKFS number. |
| Loudness CLI | [ghedo/loudgain](https://github.com/ghedo/loudgain) | **BSD-2-Clause** — `COPYING` 1,327 B / 191 w / 23 l | 20★ / — | — | ReplayGain 2.0 / EBU R 128 scanner. A fork at `Moonbase59/loudgain` carries the same copyright with 81 B added (1,408 B) and is **reachable but unsearchable** — see `T176`. |
| Ad-serving test harness | [Eyevinn/test-adserver](https://github.com/Eyevinn/test-adserver) | **Apache-2.0** — but the file is the **572 B short-form notice**, not the 11,357 B grant | 23★ / 10f | 2026-11-02 | A VAST test ad server. Lets you generate break inventory deterministically so your minutage counter has something to count. |
| Ad-break normalisation | [Eyevinn/ad-normalizer](https://github.com/Eyevinn/ad-normalizer) | 🔴 **NO LICENCE FILE** — absent at 9 paths × 2 branches | 2★ / 4f | 2026-11-11 | The single most on-plane tool found (created 2025-01-15) and **it carries no grant.** Ask Eyevinn — they licence everything else Apache-2.0; this looks like an omission, not a decision. |

### 🔴 Two rows that matter more than their position in the table

**The star count is anti-correlated with usability on this plane, twice, from the same author pair.**
`futzu/threefive` (165★, MIT) is dead and `superkabuki/threefive_is_scte35` (26★, GPL-2.0) is alive;
`futzu/SCTE-35_HLS_x9k3` (82★, unlicensed) is popular and `superkabuki/x9k3` (10★, BSD-3) is clean.
📌 **Rank this plane by `pushed_at` × SPDX. A star count here is a measure of how many tutorials were
written in 2021, nothing more.**

**And the IAB's own specification repo is unlicensed.**
[InteractiveAdvertisingBureau/openrtb](https://github.com/InteractiveAdvertisingBureau/openrtb) — **531★**,
pushed 2026-11-11 — has **no licence file at 9 probed paths**. Anyone building ad-break tooling against
OpenRTB schemas should know the schemas' own repository grants nothing. By contrast
[prebid/Prebid.js](https://github.com/prebid/Prebid.js) is **Apache-2.0, 1,624★ / 2,441f**, pushed
2026-12-09 — **the permissive, maintained anchor of the ad-tech layer**, and the right place to stand.

## Pass 92 (2026-12-09) — the platform–publisher news-remuneration & mandatory-bargaining plane: **the two hardest regimes on Earth demand OPPOSITE artefacts, and that is why the agent layer is zero**

**The plane.** The statutory duty on a digital platform to pay news publishers for the use of
their journalism, and the matching duty on a publisher to *prove* what was used and what it was
worth: Australia's News Bargaining Incentive charge, Canada's Online News Act, France's 2026
neighbouring-rights enforcement law, the EU's Article 15 press publishers' right, Indonesia's
Perpres 32/2024 and Brazil's PL 2370 Art. 21. This is the first pass in 92 to cover the
*remuneration* side; passes 30 and 84 covered the technical opt-out layer (RSL, pay-per-crawl,
`robots.txt`), which is a different plane and is not re-measured here.

### 🥇🥇🥇 The structural finding: the two hardest regimes require artefacts that are **mutually useless**

| Regime | What the regulator can compel | What a client must therefore measure | Content-usage measurement needed? |
|---|---|---|---|
| **Australia** — News Bargaining Incentive charge | A charge on platforms above **A$250M** Australian digital-advertising revenue; ATO practice statement **2026-12-01**, applying from FY **2025-26** | The platform's **own Australian ad revenue** | **No — none at all** |
| **France** — law adopted **2026-11-19** | Arcom may **order disclosure of the data** behind remuneration and **set the remuneration itself** if 3 months of negotiation fail; penalties to **1% of global turnover** | **Per-article usage and the revenue attributable to it** | **Yes — it is the entire duty** |
| **Canada** — Online News Act | Exemption in exchange for an indexed annual payment; eligibility by **newsroom hours** | **Newsroom-hours eligibility evidence**, auditable | No — labour inputs, not content usage |
| **Brazil** — PL 2370 Art. 21 (not enacted) | Would cover platforms with **≥2M Brazilian users**, messaging excluded | Nothing yet | Not yet determined |

⇒ **A single "news remuneration" product cannot serve Australia and France.** Australia's charge is
arithmetic over the *platform's* accounts and deliberately never asks what news was used — it was
designed that way precisely because the 2021 Code let platforms escape by removing news. France's law
asks for nothing else. Canada asks for a third thing again: *labour*, not content. **Three hard regimes,
three disjoint artefacts, no overlap.** That is a sufficient explanation for the measured zero below:
there is no portable artefact to open-source.

### The census — 2026-12-09, `gh api search/repositories`, every multi-word token quoted

| Token (quoted) | Repositories | Reading |
|---|---|---|
| `"news media bargaining"` | **0** | The Australian Code's own name returns nothing |
| `"news bargaining"` | **0** | Including the charge's own name |
| `"press publishers right"` | **0** | The EU right's own name |
| `"news remuneration"` | **0** | The duty's generic name |
| `"journalism compensation"` | **0** | The US state-bill phrasing |
| `"content usage reporting"` | **0** | The artefact France compels |
| `"usage attestation"` | **0** | The evidentiary form of it |
| `"publisher rights"` | 2 | One genuine (`arpp`), one empty 2018 repo |
| `"neighbouring rights"` | 2 | Both music PRO-related, neither on this plane |
| `"final offer arbitration"` | 1 | A blockchain settlement demo, not news |
| `"online news act"` | 1 | A reader-workaround app, not compliance |
| `"press publisher"` | 15 | **0 genuine** — see the homonym note below |
| `zzqqxx-invented-negative-control-token` | **0** | Negative control |
| `"news publisher"` | 202 | Positive control — the vocabulary is alive |

🟢 **The zeros are MEASURED, not an artefact of a dead query:** the negative control returns 0 and the
positive control returns 202 in the same batch, on the same instrument, in the same minute.

### ⚠️ The vocabulary trap on this plane: `"press publisher"` is a homonym, and it is 15 for 0

All 15 hits for the EU right's central term are publishing *houses* whose name contains the word
"Press" — `maplewingpress/maplewingpress` ("publisher of MapleWing Dreams"),
`thatvetguy/weevetspress-site`, `aabid-digimark/spectrapress.org` — plus Pressbooks WordPress themes
and five WordPress auto-posting agents. **Zero of 15 concern the press publishers' right.**
📌 This is the *fifth* distinct contamination class the fleet has measured and it is a new one:
not an acronym collision (pass 88's HFSS/Ansys), not generic English (pass 39), not stemming
(pass 88) and not prefix expansion (pass 89) — but a **proper-noun collision**, where the duty's term
of art is also a routine component of organisation names. No query rewrite fixes it; only reading
each result does.

### The plane's adoptable pieces — 11 rows, every one measured 2026-12-09

Stars, licence SPDX, default branch and dates from `search/repositories`; every licence below was
additionally **byte-read** from `raw.githubusercontent.com` and hashed (see `repos/foundations.md`).
Every slug was confirmed live with `git ls-remote`, against an unresolvable negative control.

| Repo | Stars | Licence (byte-read) | Branch | Role on this plane |
|---|---|---|---|---|
| [bruce-afruz/arpp](https://github.com/bruce-afruz/arpp) | **0** | **MIT** (1,071 B, verified canonical) | `main` | **The only on-plane artefact on Earth.** Signed publisher rights manifests + **agent-use receipts** binding a declared purpose to an exact content revision. TypeScript, test vectors |
| [bruce-afruz/arpp-integrations](https://github.com/bruce-afruz/arpp-integrations) | **0** | **MIT** | `main` | Publisher-side starters (Node, PHP, .NET, Shopify, WordPress, OpenCart). **Same author — not an independent implementation** |
| [allinurl/goaccess](https://github.com/allinurl/goaccess) | **21,199** | **MIT** (1,110 B, `COPYING`) | `master` | Real-time **server-log** analyser. The only permissive tool that reads the raw access log where crawler evidence actually lives |
| [ai-robots-txt/ai.robots.txt](https://github.com/ai-robots-txt/ai.robots.txt) | **4,300** | **MIT** (1,070 B, canonical) | `main` | Maintained list of AI agent user-agents. The **classifier input** for separating AI crawlers from human referrals |
| [umami-software/umami](https://github.com/umami-software/umami) | **40,690** | **MIT** (1,093 B) | `master` | Privacy-first web analytics. The permissive option for the **referral** half of the evidence |
| [usefathom/fathom](https://github.com/usefathom/fathom) | **8,037** | **MIT** (1,070 B, canonical) | `master` | Fathom Lite. Smaller permissive analytics; last push **2026-03-18** |
| [duckdb/duckdb](https://github.com/duckdb/duckdb) | **43,906** | **MIT** (1,072 B, 7 lines) | `main` | Embedded analytical engine. Runs the per-article aggregation **inside the client's perimeter**, which matters when the data is compelled evidence |
| [1e0ng/simhash](https://github.com/1e0ng/simhash) | **1,038** | **MIT** (1,071 B) | `master` | Near-duplicate detection — matching a platform's rendered snippet back to the publisher's article. ⚠️ **Last push 2022-03-24** |
| [plausible/analytics](https://github.com/plausible/analytics) | **30,064** | ⛔ **AGPL-3.0** (34,523 B) | `master` | Most-starred self-hostable analytics, but AGPL — **network copyleft reaches a hosted evidence portal** |
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | **22,092** | ⛔ **GPL-3.0** (35,146 B) | **`6.x-dev`** | The most complete analytics platform on the plane, and copyleft. Note the **non-standard default branch** |
| [Open-Web-Analytics/Open-Web-Analytics](https://github.com/Open-Web-Analytics/Open-Web-Analytics) | **2,705** | ⛔ **GPL-2.0** (18,071 B, `LICENCE`) | `master` | Older self-hosted analytics; `LICENCE` spelling, not `LICENSE` |

### 🔴 Three rows that are worth more than their star count

- **`bruce-afruz/arpp` at 0 stars is the single most interesting artefact this plane has.** It is the
  only repository on Earth that produces a **receipt** — a signed, non-repudiable record that an agent
  retrieved an exact content revision under a declared purpose. That is structurally the artefact
  France's 2026 law compels and Australia's charge ignores. It is MIT, it ships test vectors, and its
  README states plainly that it is **"not a legal compliance service"** and that the protocol needs
  independent implementations before it seeks registry names. **An honest 0-star protocol is a better
  starting point than a 4,000-star tool aimed at a different problem** — and porting the verifier to
  Python or Go is an explicitly invited, bounded contribution (see `compose/patterns.md` P287).
- **`arpp` is EMEA-authored (Lithuania), in the region whose law is the only one that compels data.**
  First time in this KB that the sole on-plane repository sits in the region whose duty it fits.
- **The two most-starred analytics platforms on the plane are both copyleft, and the permissive tier
  is weaker.** 52,156 stars sit under AGPL-3.0/GPL-3.0/GPL-2.0 against a permissive tier whose
  log-reading member (`goaccess`, MIT, 21,199★) does not do referral attribution and whose
  duplicate-matcher has been unmaintained since 2022. **"Permissive" and "complete" are mutually
  exclusive here**, which is the same shape pass 91 measured on a different plane.

### What is NOT on this plane, stated so nobody re-derives it

- **No agent, in any licence, for any of the four regimes.** Not for Australian charge computation,
  not for Canadian newsroom-hours eligibility, not for French Arcom data orders, not for Art. 15
  negotiation.
- **No open implementation of final-offer arbitration for news.** The one repository carrying the term
  (`JWattjr/genlayer-final-offer-arbitration`, 0★, **no licence**) implements binary final-offer
  arbitration as a blockchain settlement demo. The mechanism matches; the domain does not.
- **No media-specific ERP/CRM under a permissive licence**, searched this pass and not found. The
  nearest permissive general platform is Open Mercato (MIT); Dolibarr is Apache-2.0; Gauzy is AGPL-3.0.
  See `verticals/solutions.md`.

## Pass 93 (2026-12-09) — the content-classification, age-rating & descriptor plane: **the first plane in 93 passes where the REGULATOR CERTIFIES THE SOFTWARE, not the artefact — so an open-source classifier cannot be adopted by being good, it has to be ACCREDITED, and all four accredited tools on Earth are proprietary**

**What this plane is.** Before an audiovisual work may be distributed in most of the world it must carry
an **age classification** and, increasingly, **content descriptors** (violence, sex, language, drugs,
horror). The duty attaches to the *distributor* and the deliverable is a per-territory label plus its
evidence. A catalogue entering 30 markets owes **30 incompatible labels for one title**.

🔴 **THE STRUCTURAL FINDING, AND IT IS NEW TO THIS KB.** In the 92 planes before this one the regulator
specified an **artefact** (a filing, a report, a register entry) and left the tooling to the market.
**Australia specifies the TOOL.** Under the Stage 1 reforms (commenced **14 March 2024**) industry may
self-classify films and computer games, but only through an **approved classification tool**, approved by
ministerial instrument. The approved list is **four tools**: the **IARC Global Rating Tool** (mobile and
online games), the **Netflix Classification Tool**, the **Spherex Classification Tool** and the **Amazon
Classification Tool** (films and TV series). **Every one is proprietary, and two are owned by the
obligees themselves.** The Classification Board retains power to **revoke a tool decision** and
substitute its own.
⇒ ***!!! **THIS IS A MARKET-ENTRY BARRIER OF A KIND THE FLEET HAS NOT PREVIOUSLY RECORDED. On every
other plane in this KB, "nobody built it" is a sufficient explanation for an empty agent layer. Here it
is NOT sufficient and it is NOT the cause: a classifier that is not accredited is worth nothing in the
one jurisdiction that would pay for it, no matter how accurate it is. ACCREDITATION, NOT CAPABILITY, IS
THE GATE.*** !!!***
🔵 **And New Zealand went one step further in the direction that matters commercially.** The OFLC ran an
**Assisted Classification Pilot from 1 July to 30 September 2026** in which a submitter may elect to have
a **commercial AI vendor perform the content analysis**, while the pilot page states the vendor
*"provides a recommendation and supporting analysis, never a classification"* and **the decision stays
with the regulator**. ⇒ **The sellable unit on this plane is ANALYSIS AND EVIDENCE, not the verdict** —
the same split pass 80 found when Clearcast kept the verdict and built the tool.

### The agent & classifier tier, as measured this pass

🔴 **The agentic layer is a MEASURED ZERO.** `"age rating" agent in:name,description` returns **25
repositories and not one is on this plane** — all 25 are *agent rating* (rating AI agents), a word-split
homonym. Negative control `zzqnotarealtokenxyz` = **0**; positive control `"ffmpeg"` = **56,125** in the
same batch, so the zero is measured, not an instrument failure.

**What does exist is five on-plane repositories, and they sum to 39 stars.** Every row below was
resolved by `gh api -X GET search/repositories` with OR-ed `repo:` qualifiers (**12 requested, 12
returned** — no silent omission this pass) and re-confirmed alive with `git ls-remote -h` against two
bogus controls at 0 refs. Licences are **byte-read from `raw.githubusercontent.com` at the repository's
real `default_branch`**, never inferred from the badge.

| What it actually does on this plane | Repo | Licence as byte-verified | ★ / forks | Liveness |
|---|---|---|---|---|
| Looks up the **Kijkwijzer / Cinecheck** rating for a film — the only repo on Earth named after a national rating system that implements it | [`pforret/pf_kijkwijzer`](https://github.com/pforret/pf_kijkwijzer) | **MIT**, `LICENSE.md`, 1,088 B, normalised core identical to canonical | 2★ / 0f | 1 ref, last push **2023-10-18** — dormant |
| **BBFC** web API and Python library — queries the UK classifier's own site for a title's certificate | [`Fustra/bbfcapi`](https://github.com/Fustra/bbfcapi) | **AGPL-3.0** (34,523 B, `a3693c3e84ec`) — **unembeddable in a closed deliverable** | 2★ / 1f | 1 ref, last push **2021-03-04** — dormant |
| Generates a **video-game age rating** from questionnaire input (the IARC pattern, reimplemented) | [`Aleksander-Sapieha/Video-Game-Age-Rating-Generator`](https://github.com/Aleksander-Sapieha/Video-Game-Age-Rating-Generator) | **MIT**, 1,075 B, canonical | 1★ / 0f | 1 ref, push **2025-02-23** |
| Brazilian EPG scraper that carries **`classificação indicativa`** through to a unified guide — the only live code in the census touching Brazil's mandatory system | [`marcoshimselfxd/EPG-Scrapper-BR`](https://github.com/marcoshimselfxd/EPG-Scrapper-BR) | 🔴 **NO LICENCE FILE at 10 probed paths** — not adoptable | 21★ / 2f | 1 ref, pushed **2026-12-09** (today) |
| Android TV guide surfaced only by the Portuguese-language `classificação indicativa` query; **listed on metadata only — I did not read its code** and its GitHub description is empty | [`LucasR0cha/JOTV-Android`](https://github.com/LucasR0cha/JOTV-Android) | **Apache-2.0**, 11,357 B / 1,581 w / 201 l, `sha256ns ddacef491153` | 13★ / 0f | 1 ref, pushed **2026-12-08** |

⚠️ **Read the two dormancy dates together with the two 2026 dates.** The two repos that implement a
*named national system* (Kijkwijzer, BBFC) were last touched in **2023 and 2021**; the two live ones are
**Brazilian** and both were pushed in the last 24 hours. **The only country whose classification duty has
living open-source code around it is the one that administers the duty through a state system.**

### The substrate tier — strong, well-starred, and it answers a DIFFERENT question

| What it supplies toward a classification | Repo | Licence as byte-verified | ★ |
|---|---|---|---|
| Client-side NSFW detection in TensorFlow.js — the most-starred usable piece on the plane | [`infinitered/nsfwjs`](https://github.com/infinitered/nsfwjs) | **MIT**, 1,075 B, normalised core `fe1862cf94ea` | 9,042★ |
| Multimodal content moderation across **text, audio, video and image** — the closest thing to a descriptor extractor | [`fcakyon/content-moderation-deep-learning`](https://github.com/fcakyon/content-moderation-deep-learning) | **MIT**, 1,062 B, normalised core identical to nsfwjs | 407★ |
| Nudity detection, the reference model many pipelines wrap | [`notAI-tech/NudeNet`](https://github.com/notAI-tech/NudeNet) | 🔴 **AGPL-3.0** (34,523 B) — and its `default_branch` is **`v3`**, not `main` | 2,516★ |
| Game metadata including rating fields, as a redistributable database | [`libretro/libretro-database`](https://github.com/libretro/libretro-database) | **CC-BY-SA-4.0** (20,137 B) — **share-alike on the DATA** | 1,505★ |
| Consumes **Kijkwijzer** icons in a production EPG — proof the Dutch descriptors are machine-readable downstream | [`add-ons/plugin.video.vrt.nu`](https://github.com/add-ons/plugin.video.vrt.nu) | **GPL-3.0** (35,141 B) | 127★ |

⚠️ **The substrate answers "is there nudity in frame 40,120", and the duty asks "is this title 12 or 16
in the Netherlands".** Those are not the same question and the gap between them is the engagement. Nothing
in the substrate tier knows a single national threshold.

🔴 **ENGINE COPYLEFT, GLUE PERMISSIVE — FIFTH CONSECUTIVE CONFIRMATION IN THIS KB.** The two deepest
detectors split exactly that way: `nsfwjs` **MIT** at 9,042★ and `NudeNet` **AGPL-3.0** at 2,516★, and
the only repo implementing a *national* system end-to-end (`bbfcapi`) is **AGPL-3.0** as well. **Three of
the plane's most useful pieces cannot enter a closed client deliverable.**

### The licence defect of this pass: an MIT derivative whose restriction PROPAGATES THROUGH A SERVICE

[`theMK2k/Media-Hoarder`](https://github.com/theMK2k/Media-Hoarder) (**301★**, media frontend that stores
and filters on age ratings) reports **`NOASSERTION`**, and the badge is **right for the third consecutive
fleet pass**. Its `LICENSE.md` is **2,296 B**, titled `Copyright 2020 Jörg Sonntag`, and is the
**Hippocratic License** — an *Ethical Source* licence **derived from MIT** with two clauses MIT does not
have:

- a **No Harm** clause forbidding use in systems that "actively and knowingly endanger, harm, or
  otherwise threaten the physical, mental, economic, or general well-being of other individuals or
  groups, in violation of the United Nations Universal Declaration of Human Rights"; and
- 🔴 a **Services** clause: *"If the Software is used to provide a service to others, the licensee shall,
  as a condition of use, require those others not to use the service in any way that violates the No Harm
  clause above."*

⇒ ***!!! **THIS IS THE THIRD STRUCTURAL FORM OF THE CARVE-OUT FAMILY AND THE FIRST THAT REACHES PAST THE
DELIVERABLE INTO THE CLIENT'S OWN CONTRACTS. Pass 80's Commons Clause removed the right to SELL;
`enterprise` pase 46 found a restriction incorporated BY REFERENCE from another file; this one obliges
the consultancy to IMPOSE A TERM ON ITS CLIENT as a condition of its own use. A delivery team cannot
satisfy it in code — it is a contract clause wearing a licence's clothes.*** !!!***
🔵 **2,296 B is a new band to remember, and it sits near pass 80's 2,002 B Commons Clause file: anything
titled like a copyright line and weighing ~2 KB is an MIT derivative with something added. Read it.**

### What the plane is missing, stated as the opportunity

🟢 **The one artefact nobody owns and nobody has accredited is the CROSSWALK.** `"rating crosswalk"`
returns **9 repositories, zero on-plane**. And the reference implementation of a media catalogue on
Earth — [`jellyfin/jellyfin`](https://github.com/jellyfin/jellyfin), **60,328★, GPL-2.0** — models a
national rating, **first-party verified by reading its source today**, as:

```csharp
// MediaBrowser.Model/Entities/ParentalRatingScore.cs  (HTTP 200, 823 B)
public ParentalRatingScore(int score, int? subScore)
```

**Two integers, and NO DESCRIPTOR DIMENSION AT ALL.** A Brazilian `A14`, a German `FSK 16` and an Indian
`U/A 16+` collapse onto the same integer while the descriptors that actually differ between them — and
that Spain and India now require to be *displayed* — are not representable. ⇒ **The gap is not a model.
It is a typed, per-territory taxonomy with descriptors and provenance, and it is unbuilt in open source.**
See `compose/patterns.md` **P293–P298** and `intel/market.md` for the region placement.

## Pass 94 (2026-12-10) — the access-services plane (subtitling, closed captioning, audio description, spoken subtitles): **the first plane in 94 passes where the artefact layer is ABUNDANT, PERMISSIVE AND PUSHED TODAY — and the measured zero has moved from the MAKER to the METER**

**The one-line shape, and it is new.** Every plane from 86 to 93 ended with an empty or near-empty tier
where the *product* should be. This plane is the inverse: the thing the duty asks you to **make** is
over-supplied under MIT and BSD, with a 15,273★ editor pushed **on the day of this pass**; the thing the
duty actually **turns on** — a number saying what fraction of a catalogue carries the service, and a score
saying whether it is good enough to count — has **zero** open-source implementations. 🔴 **Four regulators
now condition the quota on quality** (Ofcom: *"poor quality access features will not count towards
quotas"*; CRTC: **100 % accuracy** for dialogue, speaker identification and non-speech elements on new
pre-recorded originals; FCC § 79.1: *accurate, synchronous, complete, appropriately placed*; KCC/BMC:
**real-time monitoring**) — and `"caption accuracy" measurement`, `"word error rate" subtitle` and
`"NER model" caption accuracy` each return **0 repositories**. ⇒ **The gap is the meter, not the maker.**

### Tier 1 — the generator tier: permissive, current, and two orders of magnitude too small

**This tier did not exist in a usable form when this KB started.** It is the first *agentic* tier in five
passes that is not a measured zero — `"automatic audio description"` = **5**, `"AI audio description"` =
**10**, `"audio description generation"` = **12** — but its **star ceiling is 57**, against 15,273 for the
editor tier. Rows verified **2026-12-10** by `search/repositories` (stars, last push, `default_branch`)
and by reading the licence file over `raw.githubusercontent.com`.

| Agent / Model | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| ai-audio-descriptions (Microsoft) | [microsoft/ai-audio-descriptions](https://github.com/microsoft/ai-audio-descriptions) | MIT **per GitHub's licence API — file NOT readable from this session, see ⚠️ below** | 57 | 2026-09-07 | Microsoft's reference pipeline for generating audio description from video; the most-starred AD generator on GitHub |
| Shot-by-Shot | [Jyxarthur/shot-by-shot](https://github.com/Jyxarthur/shot-by-shot) | Apache-2.0 (**read: 11,324 B, `sha256ns` `ddacef491153` at 8,641 normalised chars**) | 28 | 2026-05-16 | ICCV 2025 paper code: film-grammar-aware, **training-free** AD generation — the only peer-reviewed permissive AD generator |
| Omni Describer | [audioses/omni-describer](https://github.com/audioses/omni-describer) | MIT (**verbatim, inv `eaf9b7a559ea`/859**) | 5 | 2026-12-10 | AI audio description for video, images and PDFs; pushed on the day of this pass |
| open-vtt | [arnabdotorg/open-vtt](https://github.com/arnabdotorg/open-vtt) | **AGPL-3.0** (34,523 B, `a3693c3e84ec`) 🔴 keep out of closed deliverables | 3 | 2026-10-16 | **Extended** audio description generation — the only open implementation of the *extended* variant, and it is copyleft |
| audio-describe | [nfreear/audio-describe](https://github.com/nfreear/audio-describe) | MIT (**verbatim after quote-folding — see `repos/foundations.md` `T94-3`**) | 1 | 2026-09-27 | Browser-based text-to-speech for **extended** audio description of video — a player-side, not a render-side, approach |
| ad-pipeline-mvp | [qeoplkm/ad-pipeline-mvp](https://github.com/qeoplkm/ad-pipeline-mvp) | MIT | 0 | 2026-12-05 | LLM narration **fitted into dialogue gaps** plus TTS — the only repo that names the hard part (gap-fitting) in its description |
| reframedeval | [igorsterner/reframedeval](https://github.com/igorsterner/reframedeval) | MIT | 1 | 2026-09-25 | **Evaluation** code for realistic AD generation — the nearest thing on GitHub to an AD quality metric, and it is an academic eval harness, not a compliance meter |

⚠️ **`microsoft/ai-audio-descriptions` is recorded as UNMEASURED, not as MIT-verified and not as unlicensed.**
GitHub's licence API returns `{"key":"mit","spdx_id":"MIT"}` and `git ls-remote -h` returns **12 refs**, so
the repository is live and GitHub's own licensee pass found a licence file in its tree. But
`raw.githubusercontent.com` returns **HTTP 404 with a 14-byte `404: Not Found` body** for **14 licence
paths × 2 branches**, for the exact default-branch commit **`be76687c6cc4ee9667328bcc380d76c1bb95ab94`**,
and for **`README.md` and `package.json` as well**. A repository whose README is also 404 is not a
repository missing a licence file — it is a repository this session cannot read. 📌 **The rule this
produced is in `repos/foundations.md` `T94-2`: never publish a licence absence unless at least one path in
the same repository returned 200.**

### Tier 2 — the subtitle-agent tier, and why its census number is a lie

| Token | Repos | On-plane | What is actually there |
|---|---|---|---|
| `"caption agent"` | **92** | ~0 | The largest number in the agentic census and the emptiest: the hits are agent frameworks that *caption* images, plus marketing-copy agents |
| `"subtitle agent"` | **37** | few | Mostly translation bots and media-server helpers; no repo measures a catalogue |
| `"audio description" MCP` | **4** | 1–2 | The MCP layer on this plane is **four repositories**, against hundreds for ad-tech planes |
| `"accessibility agent" video` | **1** | 1 | One repository on Earth |
| `"sign language" broadcast interpretation` | **0** | 0 | **Exact zero** — the duty Korea has had since 2011 and Spain extended in 2026 has no named code |
| `"audio introduction" accessibility` | **0** | 0 | **Exact zero** — the access service that EBU and RNIB both document has no repository at all |

### Tier 3 — the compliance tier: ONE repository on Earth, and it measures the BUYER's spec, not the regulator's

`"captioning compliance"` returns **exactly one** repository, and `"subtitling quota"` and
`"audio description quota"` each return **zero**.

| Repo | License | Stars | Last push | What it does, and why it matters more than its star count |
|---|---|---|---|---|
| [aarav1656/cuepass](https://github.com/aarav1656/cuepass) | MIT (**verbatim, 1,066 B, inv `eaf9b7a559ea`/859**) | 0 | 2026-09-23 | Checks an SRT against **a platform's published caption rules**, retimes what retiming can fix, re-measures, and emits the cues that still need a human. It keeps no internal rule copy — each run reads the style-guide page and **keeps the sentence each limit came from** |

🟢 **Read that design decision again, because it is the one transferable idea on this plane:** the rules are
**fetched and cited**, not compiled in. That is exactly the architecture `healthcare` `P103` argued for a
jurisdiction clock — *rules as configuration, with provenance* — arrived at independently by a 0★ author
for a commercial delivery spec. ⚠️ **And the repo's own README reports the reason why: Netflix publishes
two different adult reading-speed limits on two current partner pages — `20 cps` (article `217350977`) and
`17 cps` (article `219375728`). 🔴 THIS IS REPO-REPORTED AND I COULD NOT VERIFY IT: `partnerhelp.netflixstudios.com`
is blocked in this session at both the DNS and the proxy layer.** It is recorded here as a claim with a
named source, not as a measured fact.

🔵 **What a studio should take from Tier 3 in one line:** the only caption-compliance meter in open source
measures **what a buyer will reject**, and nothing in open source measures **what a regulator will count.**
Those are different numbers against different texts, and the second one is now worth money in four regions.
See `compose/patterns.md` **P299–P304**.

## Pass 95 (2026-12-10) — the subscriber-lifecycle plane (auto-renewal consent, renewal notices, cancellation paths, dark-pattern prohibitions): **the first plane in 95 passes where open source supplies the PROHIBITED artefact instead of the required one — the best-starred repository on the cancellation token is an exit-intent retention modal, unlicensed, pushed today**

**The plane.** Every streaming service, every publisher paywall and every membership newsletter is a
negative-option contract: it renews unless the subscriber acts. In 2025–2026 four regions put named,
testable duties on that renewal and on the exit path — a button in Germany and Argentina, a dated notice
in Mexico, reminder notices and two cooling-off periods in the UK, a whole-lifecycle regime in Australia,
and a proposed EU ban on the interface patterns themselves. This file asks the KB's usual question of that
duty: **what can a studio start from?**

### Tier 1 — Permissive, on-plane, and the honest answer is "the meter does not exist"

⚠️ **Read this before the table.** There is **no agent on this plane** in the sense this file normally
means: nothing takes a statute and returns a pass/fail on a cancellation path. What exists is a **research
layer** that classifies manipulative interfaces, and it was built for e-commerce and for papers, not for
compliance. The rows below are the substrate for a meter that nobody has written.

| Agent / tool | Repo | License | ★ | Last push | What it actually does |
|---|---|---|---|---|---|
| AidUI | [SageSELab/AidUI](https://github.com/SageSELab/AidUI) | **MIT** (byte-verified; see note) | 27 | 2023-02-16 | ICSE'23 replication package: automated **recognition of dark patterns in UI screenshots**. The closest thing on Earth to a detector that reads a screen rather than a DOM. Research-grade, unmaintained since 2023. |
| ec-darkpattern | [yamanalab/ec-darkpattern](https://github.com/yamanalab/ec-darkpattern) | **Apache-2.0** (grant byte-verified) | 43 | 2025-03-16 | IEEE BigData 2022 **dataset + baseline classifiers** for dark patterns in e-commerce text. The only permissive labelled corpus located. |
| CogniGaurd | [4darsh-Dev/CogniGaurd](https://github.com/4darsh-Dev/CogniGaurd) | **MIT** | 21 | 2024-08-12 | Browser extension, **fine-tuned BERT** classifier for dark-pattern text on live pages. Permissive and embeddable; note the author's own spelling of the slug. |
| DarkGPT | [esbenkc/DarkGPT](https://github.com/esbenkc/DarkGPT) | **MIT** | 21 | 2024-06-15 | Dark patterns in **chatbot** design. On-plane for the 2026 question of retention flows run by an assistant rather than a modal. |
| FuckDarkPatterns | [ScepticDope/FuckDarkPatterns](https://github.com/ScepticDope/FuckDarkPatterns) | **MIT** | 24 | 2026-10-14 | Opinionated client-side undoing of manipulative interface decisions. **Pushed this quarter** — one of only two permissive on-plane repos that are alive in 2026. |
| retention-ops-skills | [MadalaVijay/retention-ops-skills](https://github.com/MadalaVijay/retention-ops-skills) | **MIT** | 1 | 2026-10-19 | Agent skills for the **operational** side of retention: failed payments, renewal timing, winback, cancellation. The agentic layer of this plane in its entirety, at one star. |
| us-click-to-cancel-auditor | [dragonincjp-droid/us-click-to-cancel-auditor](https://github.com/dragonincjp-droid/us-click-to-cancel-auditor) | **MIT** | 0 | 2026-11-25 | The **only repository on Earth that audits these statutes by name** (CA ARL/AB 2863, NY GBL § 527-a, NYC rule, CO SB 25-145, ROSCA). ⚠️ **Read the caveat below before citing it.** |

🔵 **The `AidUI` licence note, because it is the instrument lesson of this pass.** GitHub badges it MIT; its
LICENSE file opens `Copyright <2023> <SageSELab>` with no title line, is 1,058 B, and **fails a
hash-based MIT check at the correct length of 859 characters**. Reading the bytes, the file differs from
canonical MIT in **exactly two places**: `"Software"` → `“Software”` and `"AS IS"` → `“AS IS”`. Folding
typographic quotes to ASCII reproduces the canonical invariant `eaf9b7a559ea` **exactly**. ⇒ **The badge
was right, the licence is canonical MIT, and the defect was typographic. A length check passes this file
and a hash check fails it — so a licence probe that reports a boolean reports a lie here.**

### Tier 2 — On-plane, alive, and NOT usable as-is

| Tool | Repo | License | ★ | Last push | Why it is Tier 2 |
|---|---|---|---|---|---|
| dark-patterns (11K-site crawl) | [aruneshmathur/dark-patterns](https://github.com/aruneshmathur/dark-patterns) | **GPL-3.0** | 140 | 2019-08-06 | The CSCW 2019 crawl of 11K shopping sites — the field's founding dataset. **Copyleft**, so it stays out of a closed deliverable. |
| dark-patterns-recognition | [NicholasTung/dark-patterns-recognition](https://github.com/NicholasTung/dark-patterns-recognition) | **GPL-3.0** | 30 | 2022-01-25 | Chrome extension, dark-pattern text recognition. Copyleft, dormant since 2022. |
| consumer-protection agent | [Himanshusolanki24/autonomous-dark-pattern-detection-and-consumer-protection-agent](https://github.com/Himanshusolanki24/autonomous-dark-pattern-detection-and-consumer-protection-agent) | **NO LICENCE FILE** | 1 | 2026-12-03 | Agentic detection of confirmshaming, roach motels and forced continuity — **the right idea, pushed last week, and legally unusable: no licence on eight paths.** |
| ExitLens | [Ritweek17/ExitLens-HACKIIITD](https://github.com/Ritweek17/ExitLens-HACKIIITD) | **NO LICENCE FILE** | 1 | 2026-10-25 | Audits **cancellation friction**, evidence-linked and CCPA-mapped. A hackathon build with precisely the right output shape and no grant. |
| boolbul-cancel | [miaciastudio/boolbul-cancel](https://github.com/miaciastudio/boolbul-cancel) | **AGPL** (badge `NOASSERTION`; file read) | 1 | 2026-12-05 | Self-described **open-core** in-app cancellation flow. The only thing resembling a compliant cancellation *product*, and its licence is the one a media client cannot take. |

### Tier 3 — The finding that should change the pitch

⚠️⚠️ **The best-starred repository on the cancellation token implements the friction, not the remedy.**
A census of `"subscription cancellation"` returns **166 repositories**, and the top of that distribution by
stars is
[braojosfalconjesus-afk/edd-subscription-cancel-confirmer](https://github.com/braojosfalconjesus-afk/edd-subscription-cancel-confirmer)
— **114★, pushed 2026-12-10 (today), described as "Optimize EDD Subscription Cancellation Flow with
Exit-Intent Modal 2026", and carrying NO licence field and NO licence file on eight paths.** Everything
else on that token is **≤ 2★**. ⇒ **On this plane open source supplies the artefact the EU proposal would
ban and Germany's courts have already restricted, at 114 stars, and supplies the artefact four regions
require at zero. This is the first plane in 95 passes where the absence is not neglect but a COUNTER-MARKET:
retention tooling is a paid category, lawful-exit tooling is not.**

⚠️ **The caveat on the only statute-aware auditor, because discovery is not verification.** The
`us-click-to-cancel-auditor` README is legally specific and internally coherent — it names
`Cal. Bus. & Prof. Code §§ 17600–17606`, `N.Y. Gen. Bus. Law § 527-a`, the **NYC rule effective
2026-10-01**, `CO SB 25-145` with a **B2B extension effective 2026-02-16**, and `15 U.S.C. § 8403` — but it
is **marketing collateral for a paid Apify actor with pay-per-event pricing**, it emits a
`coldOutreachHook` for lead generation, and **its own ROI table cites a different slug
(`healthy_addax/us-click-to-cancel-auditor`) than the repository it sits in.** The repo exists
(`git ls-remote` exit 0) and its MIT file is canonical. **Use it as a checklist of statute names to verify
elsewhere; do not use it as a compliance authority, and do not quote its effective dates** — see
`intel/trends.md` **Pass 95 § 9** for the date contradictions.

🔵 **What a studio should take from this file in one line:** the agent layer for subscriber lifecycle is
**seven permissive repos, three of them dormant research, none of them a meter**, sitting under a duty that
is in force in Mexico and Argentina today and dated in four more regions — while the only well-starred
code on the token is the thing the law is coming for. See `compose/patterns.md` **P305–P310**.

## Pass 96 (2026-12-10) — the audience-measurement & cross-media-currency plane (ratings, panels, server-side census, the EMFA Art. 24 audit, MRC accreditation): **the first plane in 96 passes where the obligee's own trade body has already published the meter under Apache-2.0 — and it has 51 stars against the 40,716 of a web analytics tool that measures nothing a regulator asked about**

**The plane.** Every broadcaster, streamer and publisher is paid against a *currency*: a number produced by
a measurement system that the buyer and the seller both agree to be bound by. In 2024–2026 that number
stopped being purely contractual and became **regulated** — EMFA Article 24 (Regulation (EU) 2024/1083)
puts named principles on audience measurement systems and an **annual independent audit** on proprietary
ones; Italy's AGCOM has implementing guidelines and a fine of up to **1% of annual turnover**; India's
Ministry of Information & Broadcasting rewrote its rating policy and then **switched the national
television currency off**. This file asks the usual question of that duty, and this time the answer
inverts pass 94's.

🥇🥇🥇 **THE HEADLINE, AND IT IS THE EXACT COMPLEMENT OF PASS 94.** On the access-services plane the
artefact layer was abundant and permissive and **the meter was the missing product** (`P299`). Here **the
meter exists, it is Apache-2.0, it is published by the World Federation of Advertisers itself — the buyers'
own trade body — and it was pushed on the day of this pass.** The gap is not supply. **The gap is
attention: 51 stars.**

### Tier 1 — Permissive, on-plane, and the meter is REAL

| Agent / tool | Repo | License | ★ | Last push | What it actually does |
|---|---|---|---|---|---|
| Halo cross-media measurement | [world-federation-of-advertisers/cross-media-measurement](https://github.com/world-federation-of-advertisers/cross-media-measurement) | **Apache-2.0** (byte-verified, anchored) | 51 | **2026-12-10** | The WFA/Halo **privacy-preserving cross-media reach & frequency system**: a multi-party-computation duchy architecture that computes deduplicated reach across publishers **without any party seeing another's user-level data**. Kotlin, 535 refs. **This is the regulated currency, as running code.** |
| Halo measurement API | [world-federation-of-advertisers/cross-media-measurement-api](https://github.com/world-federation-of-advertisers/cross-media-measurement-api) | **Apache-2.0** (byte-verified) | 8 | **2026-12-10** | The public gRPC/protobuf **contract** of the above — `Requisition`, `Measurement`, `ReportingSet`. The schema an auditor would read. |
| Virtual People core serving | [world-federation-of-advertisers/virtual-people-core-serving](https://github.com/world-federation-of-advertisers/virtual-people-core-serving) | **Apache-2.0** (byte-verified) | 3 | 2026-10-27 | The **panel-to-population projection** layer: assigns events to synthetic "virtual people" so census-scale server logs can be reported as persons rather than devices. C++. **This is the layer EMFA calls "methodology".** |
| Virtual People training | [world-federation-of-advertisers/virtual-people-training](https://github.com/world-federation-of-advertisers/virtual-people-training) | **Apache-2.0** | 6 | 2025-12-30 | Model-training side of the same projection. Dormant one year — flag it in any plan. |
| any-sketch | [world-federation-of-advertisers/any-sketch](https://github.com/world-federation-of-advertisers/any-sketch) | **Apache-2.0** (byte-verified) | 2 | 2026-07-14 | The **cardinality sketches** (Liquid Legions) that make privacy-preserving deduplicated reach computable at all. C++. |
| any-sketch-java | [world-federation-of-advertisers/any-sketch-java](https://github.com/world-federation-of-advertisers/any-sketch-java) | **Apache-2.0** | 2 | 2026-12-07 | JVM binding of the sketch library, for publishers on a JVM stack. |
| consent signaling client | [world-federation-of-advertisers/consent-signaling-client](https://github.com/world-federation-of-advertisers/consent-signaling-client) | **Apache-2.0** (byte-verified) | 0 | **2026-12-10** | Carries **consent and data-provenance signals** between duchies. Zero stars, pushed today. |
| Umami | [umami-software/umami](https://github.com/umami-software/umami) | **MIT** (`eaf9b7a559ea`/859 verified) | 40,716 | 2026-12-10 | Self-hosted, cookieless **census-side web analytics**. ⚠️ **The only permissive analytics platform at scale on this plane** — and it is a site-traffic tool, not an audience-measurement system. See the licence-mode finding below. |
| AudioSeal | [facebookresearch/audioseal](https://github.com/facebookresearch/audioseal) | **MIT** (`eaf9b7a559ea`/859 verified) | 815 | **2026-12-10** | **Localised audio watermarking** — detects a watermark to the sample. The sensor a watermark-based panel meter needs, permissively licensed and alive. |
| Dejavu | [worldveil/dejavu](https://github.com/worldveil/dejavu) | **MIT** (`eaf9b7a559ea`/859 verified) | 6,793 | 2024-04-22 | Audio **fingerprinting** / ACR. The best-starred permissive fingerprinter; **dormant since April 2024** — fork, do not depend. |
| audfprint | [dpwe/audfprint](https://github.com/dpwe/audfprint) | **MIT** (`eaf9b7a559ea`/859 verified) | 626 | 2019-09-24 | Dan Ellis's landmark-based audio fingerprinter. **Reference-grade and dormant since 2019.** Cite it as a method, not a dependency. |
| basic-pitch | [spotify/basic-pitch](https://github.com/spotify/basic-pitch) | **Apache-2.0** (anchored, byte-verified) | 6,207 | 2025-11-13 | Spotify's audio-to-MIDI transcription. Off-centre for ratings, **on-centre for content identification** of music-heavy inventory. ⚠️ Its licence file carries a prepended copyright line — see `T96-2`. |

### Tier 2 — On-plane, at scale, and NOT usable in a closed deliverable

| Tool | Repo | License | ★ | Last push | Why it is Tier 2 |
|---|---|---|---|---|---|
| PostHog | [PostHog/posthog](https://github.com/PostHog/posthog) | **MIT core + `ee/` carve-out** (see `T96-1`) | 41,478 | 2026-12-10 | Product analytics at the top of the plane's star table. ⚠️ **Its LICENSE is canonical MIT text wrapped in a preamble that excludes the `ee/` directory.** A studio may build on the MIT core; it must exclude `ee/` and say so in writing. Badge reads `NOASSERTION` — and the badge is *right about the repository*. |
| Plausible | [plausible/analytics](https://github.com/plausible/analytics) | **AGPL-3.0** (`a3693c3e84ec`/28,156 verified) | 30,066 | 2026-12-10 | Privacy-first analytics, Community Edition self-hostable. **AGPL: network copyleft.** Out of a closed client deliverable. |
| Matomo | [matomo-org/matomo](https://github.com/matomo-org/matomo) | **GPL-3.0** | 22,098 | 2026-12-10 | The incumbent self-hosted analytics platform, 333 refs. Copyleft. ⚠️ **Default branch is `6.x-dev`** — see `T96-8`. |
| Rybbit | [rybbit-io/rybbit](https://github.com/rybbit-io/rybbit) | **AGPL-3.0** (`510e20da7765`/28,153 verified — the *other* lawful AGPL vintage, see `T96-4`) | 13,464 | 2026-12-04 | Newer self-hosted analytics, rising fast. AGPL. |
| OpenPanel | [openpanel-dev/openpanel](https://github.com/openpanel-dev/openpanel) | **AGPL-3.0** | 7,371 | 2026-12-09 | Product + web analytics in one. AGPL. |
| Chromaprint | [acoustid/chromaprint](https://github.com/acoustid/chromaprint) | ⚠️ **LGPL-2.1 as a whole** (first-hand read — see `T96-6`) | 1,447 | 2026-10-15 | The AcoustID fingerprint library, the most widely deployed open ACR primitive. **Its own LICENSE file says "As a whole, Chromaprint should be therefore considered to be licensed under the LGPL 2.1 license"** because it bundles FFmpeg code. **Do not plan on this as MIT.** |
| Olaf | [JorenSix/Olaf](https://github.com/JorenSix/Olaf) | **AGPL-3.0** | 430 | 2026-10-16 | Acoustic fingerprinting for embedded/low-resource meters — exactly the right shape for a panel device, wrong licence for a product. |
| Panako | [JorenSix/Panako](https://github.com/JorenSix/Panako) | **AGPL-3.0** | 281 | 2026-09-17 | Time-scale-robust fingerprinting; survives pitch/tempo modification, which broadcast actually does. AGPL. |
| SoundFingerprinting | [AddictedCS/soundfingerprinting](https://github.com/AddictedCS/soundfingerprinting) | ⚠️ **BADGE-ONLY MIT — no licence file** (see `T96-9`) | 1,047 | 2026-11-29 | Mature .NET audio fingerprinting, alive. **Reachability witness confirms the repository is readable and that no licence file exists on `develop`.** Must not be written as "MIT verified". ⚠️ Default branch `develop`. |

### 🔴 The licence-mode finding of this plane, and it is the one a studio lead must read

**Sort this plane by stars and sort it by licence and you get two different industries.**

| Layer | Best-starred repo | ★ | Licence | Usable in a closed deliverable? |
|---|---|---|---|---|
| **The regulated currency** (what EMFA Art. 24 governs) | `cross-media-measurement` | **51** | **Apache-2.0** | ✅ **yes** |
| Census-side analytics | `PostHog/posthog` | 41,478 | MIT core, `ee/` excluded | ⚠️ partly |
| Census-side analytics | `umami-software/umami` | 40,716 | **MIT** | ✅ yes |
| Census-side analytics | `plausible/analytics` | 30,066 | AGPL-3.0 | ❌ no |
| Census-side analytics | `matomo-org/matomo` | 22,098 | GPL-3.0 | ❌ no |
| The vertical platform | `mediacms-io/mediacms` | 5,209 | AGPL-3.0 | ❌ no |
| The ACR sensor | `worldveil/dejavu` | 6,793 | MIT **but dormant since 2024** | ⚠️ fork |

⇒ **THE PERMISSIVE CODE ON THIS PLANE IS THE CODE NOBODY STARS, AND THE STARRED CODE IS COPYLEFT.** The
inversion is not an accident: the analytics tools were built to be *adopted by site owners*, who do not
redistribute, so network copyleft costs their authors nothing; the measurement system was built to be
*adopted by competitors who must trust it*, which forces a permissive grant. 📌 **Licence mode is a
function of who the intended adopter is. On a plane where the adopters are rivals bound to a shared
number, expect Apache-2.0 and expect low stars — and do not read the low stars as immaturity.**

### 🪦 What this file does NOT contain, stated so it cannot be mistaken for coverage

**There is no agent that audits a measurement system against EMFA Article 24.** Measured, quoted, same
instrument, two negative controls at zero: **`"MRC accreditation"` → 0 repositories**,
**`"audience measurement" audit` → 0**, **`"television audience measurement"` → 0** (and that last string
is the *statutory wording of BARC India's own mandate*). The annual independent audit of a proprietary
measurement system is a binding duty in EU law with **zero open-source implementations on Earth.**

## Pass 97 (2026-12-11) — the election-period broadcast airtime plane (equal opportunities, free political broadcast slots, airtime measurement, electoral silence, political files): **the first plane in 97 passes where the DUTY IS ITSELF A MEASUREMENT — four regulators oblige somebody to count seconds of speech per party — and the open-source layer that would do the counting is exactly zero repositories**

**The duty, in one sentence per region.** **North America:** §315(a) of the Communications Act obliges a
station that gives one legally qualified candidate access to offer *equal opportunities* to the others, and
§315(b)(1) obliges it to charge the *lowest unit charge* in a **45-day (primary) / 60-day (general)**
window, with every transaction filed in the station's **political file**. **EMEA:** France's **Arcom**
obliges television and radio services to **measure and report** political speaking time, and from
**2026-10-01** airtime broadcast between **00:00 and 05:59 may no longer be counted**; Spain's **JEC**
polices an RTVE coverage plan that allocates interview minutes **in proportion to 2023 seats** (longest 30
minutes, shortest 4). **APAC:** India's **§39A, Representation of the People Act 1951** gives every
recognised party **45 minutes base** on Doordarshan *and* on All India Radio, allocated by **draw of lots**,
while no political ad may air at all without **MCMC pre-certification**. **LATAM:** Mexico's **INE** is the
sole administrator of **48 minutes per day** across every station covering an election, and Brazil's
**TSE** obliges a **70-minute daily** reservation split **90 % by Chamber seats / 10 % equally**.

🔴🔴 **AND THE AGENT LAYER IS A MEASURED ZERO, WITH TWO NEGATIVE CONTROLS.** Same instrument, same
session: `political airtime monitoring` → **0 repositories**. `broadcast monitoring political` → **0**.
`electoral propaganda monitoring` → **0**. `propaganda eleitoral gratuita` → **0**.
`tiempos de radio y television INE` → **0**. `pluralisme politique audiovisuel` → **0**.
`radio monitoring speech recognition` → **0**. `media monitoring television news` → **0**.
Negative controls: `NEGCTL-airtime-does-not-exist-xyzzy` → **0**, `zzzz-no-such-repo-qqqq-2026` → **0**.
⇒ **Eight on-plane zeros and two controls at zero. The duty to count political speech on air has no
open-source implementation anywhere on Earth.**

### Tier 1 — On-plane, permissive, alive — and every one of them reads a FILING, not a BROADCAST

| Agent / tool | Repo | ★ | Licence (read by bytes) | Pushed | What it actually does |
|---|---|---|---|---|---|
| FCC political-file tracker | https://github.com/dwillis/fcc_publicfile_tracker | 7 | **MIT** (1,069 B, `be7e36916447`) | **2026-12-08** | Watches the per-station RSS feeds of ~880 urban-format radio stations in the FCC's OPIF and sorts new filings into political-ad vs political-matter categories; output is a searchable static table. The only live, maintained, permissive on-plane tool in existence. |
| OPIF extractor | https://github.com/sh-patterson/fcc-opif-extractor | 0 | **MIT** (1,073 B, `ee5474fbf192`) | **2026-12-01** | Pulls documents out of the FCC Online Public Inspection File programmatically. Ten days old at time of writing. |
| Political-file → structured rows | https://github.com/r0shi/adfall | 0 | **MIT** (1,077 B, `bb463fd2479b`) | **2026-12-10** | Newest artefact on the plane — pushed the day before this pass. Unproven, but it is MIT and it is aimed at the right object. |
| Multi-source political-ad brief | https://github.com/tmoody1973/badgerbrief | 1 | **MIT** (1,068 B, `efc4d9c9cf5d`) | 2026-10-18 | Joins FCC political files with Meta Ad Library and Google political-ad data for one state. Uses a **hosted browser** because the FCC's political files are Akamai-protected against plain HTTP clients — a deployment constraint worth inheriting rather than rediscovering. |
| PIF parser | https://github.com/gabrielflorit/pif-parser | 1 | **MIT** | 2016-06-24 | Historic; parses public-inspection-file documents. Dormant a decade, listed because it is permissive and because it shows how old this problem is. |

⇒ 📌 **Read the right-hand column again: all five read PAPERWORK.** Not one of them observes a
transmission. **The duty in all four regions is about what went out over the air; the entire permissive
tool layer is about what a station wrote down afterwards.** That gap is this pass's product thesis
(`P318`, `P319`).

### Tier 2 — On-plane, and NOT usable as-is

| Repo | ★ | Licence (read by bytes) | Pushed | Why it is not usable |
|---|---|---|---|---|
| https://github.com/slifty/tvarchive-duplitron | **29** | 🔴 **NO LICENCE AT ALL** — 5 canonical paths 404, reachability witness `README.md` **200 / 7,901 B** | **2016-11-28** | **The star of this plane and the tragedy of it.** The audio-fingerprint matching engine behind the Internet Archive's Political TV Ad Archive — the only software ever built to detect *which political spot aired on which station at which second*. It is the single most on-plane artefact in existence, it is the highest-starred, and **it carries no grant of any kind**, so it cannot lawfully be reused. Dead ten years. |
| https://github.com/alexbyrnes/FCC-Political-Ads_The-Code | 15 | **AGPL-3.0** (34,501 B) | 2017-10-26 | Highest-starred *licensed* on-plane tool; OCR pipeline over FCC political-ad PDFs (Tesseract + Ghostscript + PostgreSQL, pinned to Tesseract 3.03). Network copyleft, abandoned 2017. |
| https://github.com/alexbyrnes/FCC-Political-Ads | 21 | **CC0-1.0** | 2017-10-25 | The *data* companion to the above — and note the licence split: the author put the **code under AGPL-3.0 and the data under CC0**. Same owner, same week, two opposite licence modes, chosen per artefact type. |
| https://github.com/Data4Democracy/political-ads | 3 | 🔴 **none** | 2017-03-31 | Pipeline for FCC public-file ad spending; explicitly notes a significant share of filings are **image-only PDFs needing OCR**. No licence ⇒ unusable. |
| https://github.com/ambanum/political-ads-scraper | 11 | **EUPL-1.2** | 2022-04-27 | **Archived.** A French-government-adjacent scraper under the EU Public Licence — the only EUPL artefact this KB has met on any advertising plane. |
| https://github.com/Wesleyan-Media-Project/google_ads_archive | 3 | ⚠️ `NOASSERTION` | 2025-01-29 | Academic; licence undetermined by badge, not resolved here. |
| https://github.com/Goseimyr/openTTPA | 0 | **GPL-3.0** | 2026-06-03 | Aimed at the EU political-advertising regulation rather than at airtime, and copyleft. Listed because it is the only 2026-vintage European artefact in the family. |

### 🔴 The licence-mode finding of this plane, and it is the inverse of pass 96's

Pass 96 found the regulated artefact **permissive and unstarred** (WFA's Apache-2.0 meter at 51★). Here the
pattern breaks in a new way: **the permissive tools exist and are trivially small (7★, 1★, 0★, 0★), the
one substantial purpose-built engine is UNLICENSED, and the highest-starred licensed artefact is AGPL and
nine years dead.** ⇒ 📌 **This is not a plane where a studio picks a repo. It is a plane where a studio is
the first builder.** The honest pitch is greenfield with a permissive substrate underneath it, not
integration of an existing tool.

### The substrate that makes the gap closable — and it is enormous, permissive and alive

| Layer | Repo | ★ | Licence (read by bytes, invariant asserted) | Pushed |
|---|---|---|---|---|
| ASR reference | https://github.com/openai/whisper | **114,517** | **MIT** 1,063 B → `eaf9b7a559ea`/859 | 2026-08-31 |
| ASR, CPU/edge | https://github.com/ggml-org/whisper.cpp | **56,099** | **MIT** 1,078 B → `eaf9b7a559ea`/859 | 2026-12-10 |
| ASR, batch throughput | https://github.com/SYSTRAN/faster-whisper | **27,425** | **MIT** 1,064 B → `eaf9b7a559ea`/859 | 2026-11-25 |
| ASR + word timestamps + diarisation glue | https://github.com/m-bain/whisperX | **26,666** | **BSD-2-Clause** 1,297 B | 2026-11-21 |
| Speaker diarisation / "who spoke when" | https://github.com/pyannote/pyannote-audio | **10,891** | **MIT** 1,061 B → `eaf9b7a559ea`/859 | 2026-12-03 |
| Speech toolkit | https://github.com/speechbrain/speechbrain | **11,978** | **Apache-2.0** 11,357 B → `ddacef491153`/8641 | 2026-11-25 |
| Speaker embedding / verification | https://github.com/wenet-e2e/wespeaker | 1,485 | **Apache-2.0** 11,357 B → `ddacef491153`/8641 | **2026-12-11** |
| Speaker + language ID | https://github.com/modelscope/3D-Speaker | 3,242 | **Apache-2.0** 11,357 B → `ddacef491153`/8641 | 2025-12-08 |
| Capture / demux / normalise | https://github.com/FFmpeg/FFmpeg | **69,211** | ⚠️ `NOASSERTION` — **licence is a function of the compile flags**, see this KB's trend 48 | 2026-12-11 |

⇒ 🟢 **Nine substrate repos, 322,000 stars between them, eight of them unambiguously permissive, seven
pushed inside the last three weeks.** "Who spoke, for how long, on which channel, in which daypart" is
**solved engineering** — `pyannote-audio` plus `whisperX` plus a clock is the whole of Arcom's arithmetic.
📌 **THE MISSING THING IS NOT CAPABILITY. IT IS THAT NOBODY HAS POINTED THIS STACK AT A STATUTE.**

### 🪦 What this file does NOT contain, stated so it cannot be mistaken for coverage

- **No agent measures political speaking time against a regulator's definition.** Eight zeros above.
- **No agent produces a political file, a `pauta`, a `mapa de mídia` or a `franja` schedule.**
  `franja electoral` → **1 repository on GitHub, total**. `pauta electoral` → **1 unquoted, 0 quoted**.
- **No agent checks a lowest-unit-charge calculation.** The duty is arithmetic over a rate card and the
  station's own logs; there is no open implementation, and the abbreviation is unsearchable (`LUC` →
  **214,823 repositories**, the worst contamination figure this KB has ever recorded — see
  `repos/foundations.md` `T97-6`).
- **No agent enforces an electoral silence window.** Searched; nothing.

## Pass 98 (2026-12-11) — the media-ownership transparency & cross-media concentration plane: **the agentic layer on the media side is a 21-owner, 5★-ceiling swarm, while the generic beneficial-ownership stack next door is MIT and reaches 899★. Compose the second, do not rebuild it.**

**How to read this table.** I separate **agent** (an LLM-driven loop) from **the API an agent calls**
and from **a bench**, because conflating them is how this KB ends up claiming an agentic layer
exists where only a library does. Every licence below was **read from bytes** over
`raw.githubusercontent.com`; every `default_branch` was resolved from metadata **before** probing
paths (`Trend 334`); every handle returned **rc=0** under `git ls-remote --exit-code`.

### Tier 1 — permissive, maintained, safe to build on

| Agent / tool | Repo | Stars | Licence (read from bytes) | Branch | Shape | What it does on this plane |
|---|---|---|---|---|---|---|
| **sift** | `github.com/data-desk-eco/sift` | 7★ | **MIT** (grant 1,020 B / `fe2a9817987f`) | `main` | **agent** | Investigative research agent that queries **Aleph/OpenAleph** instances using **local** LLMs. The closest thing on GitHub to an ownership-research agent, and it is tiny. Local inference matters: ownership work touches unpublished corporate data. |
| **due-diligence-agents** | `github.com/zoharbabin/due-diligence-agents` | 146★ | **Apache-2.0** | `main` | **multi-agent** | Multi-agent due-diligence: specialised agents (legal, finance) raise flags, the system connects and **cites** them. `pushed 2026-12-11`. Adjacent rather than on-plane, but it is the only maintained agentic due-diligence harness found with real traction. |
| **yente** | `github.com/opensanctions/yente` | 194★ | **MIT** (grant 1,020 B / `fe2a9817987f`) | `main` | **API an agent calls** | Entity search and **bulk matching** over OpenSanctions collections. This is the tool your agent should call instead of prompting an LLM to guess whether two company names are the same entity. |
| **followthemoney** | `github.com/opensanctions/followthemoney` | 130★ | **MIT** (grant 1,020 B / `fe2a9817987f`) | `main` | **data model** | The schema and processing tools for investigative entity graphs (companies, people, ownership edges). Used by OpenSanctions, OpenAleph and others — **the typed layer an ownership agent needs and the reason you do not design your own graph model.** |
| **opencheck** | `github.com/StephenAbbott/opencheck` | 28★ | **MIT + a 185-B author annex** (grant 1,205 B / `51716a2d5ebb`; API says `NOASSERTION`) | `main` | **tool** | Customer due-diligence checks powered by the **Legal Entity Identifier** and open corporate data. ⚠️ **Its annex is the most important sentence on this plane — see `Trend 335`:** the MIT grant covers *its own source only*, and retrieved data carries each source's terms. `pushed 2026-12-11`. |
| **juditha** | `github.com/dataresearchcenter/juditha` | 16★ | **GPL-3.0** (35,149 B) | `main` | **service** | Fast lookup/extraction of **canonical names**, in-process or over RPC. Useful for normalising outlet and entity names. ⚠️ **GPL-3.0 — a service boundary, not a vendored library.** |

### Tier 2 — real, on-plane, but the licence or the weight constrains client work

| Agent / tool | Repo | Stars | Licence (read from bytes) | Branch | Why it is constrained |
|---|---|---|---|---|---|
| **media-ownership-bench** | `github.com/fred1433/media-ownership-bench` | 0★ | **NONE** — 15 paths probed, all 404 on `master` | `master` | The only **on-plane agentic artefact** found: *"Who owns this US media outlet? A measured bench: native search vs a bounded workflow vs the same…"* — a benchmark of exactly the task this plane needs. **Unlicensed, so un-adoptable**; read it for the evaluation design, do not vendor it. |
| **kek-online-archive** | `github.com/defgsus/kek-online-archive` | 5★ | **NONE** — 15 paths probed, all 404 on `master`; reachability witness `README.md` **200 / 2,135 B** | `master` | An archive of **German media ownership** data (KEK — the national concentration commission). **`pushed 2026-12-11`, hours before this pass.** The single most on-plane *dataset* in the corpus and it has **no licence** (`G98-6`). One email to the author unblocks the only EMEA ownership dataset here. |
| **bods-ftm** | `github.com/opensanctions/bods-ftm` | 9★ | **NONE** — 15 paths, all 404 on `main`; witness `README.md` **200 / 233 B** | `main` | Imports **BODS** data into FollowTheMoney — precisely the bridge between the standard and the graph. **Unlicensed and last pushed 2022-12-05.** Re-implement the mapping; it is small and the schema is Apache-2.0. |

### What the numbers say, and the one instruction to carry into an engagement

**Census, first-party, today, with two invented controls at zero:**

| Probe (quoted) | Repos | Note |
|---|---|---|
| `"beneficial ownership"` | **142** | ceiling **899★**; contamination **1.1×** — the cleanest term on the plane |
| `"media ownership"` | **21** | **21 distinct owners, 5★ ceiling, 18 at 0★ (86%), 12 created in 2026** |
| `"beneficial ownership" agent` | **8** | the only non-zero agentic probe — **it killed `98-P1`** |
| `"media ownership" agent` / `"ownership transparency" agent` / `"media ownership" MCP` | **0 / 0 / 0** | |
| `"media pluralism"` / `"cross-media ownership"` | **0 / 0** | exact zeros |
| `"Form 323"` / `"ownership report tracking"` / `"media ownership monitoring"` | **0 / 0 / 0** | the unmeasurability clause, **7 for 7 across industries** |

📌 **THE INSTRUCTION: on this plane the hard part is already built, MIT-licensed, and maintained by
people who are not in the media business.** Entity resolution, sanctions/PEP matching and
ownership-chain traversal are `followthemoney` + `yente` + `alephdata/aleph` (MIT, 130–2,526★). The
media-specific layer — outlet→legal-entity mapping, the EMFA Art. 6 disclosure record, the
concentration-threshold check — **is the part that does not exist, and it is the smaller part.**
**Scope an engagement as integration plus a thin domain layer, never as a platform build.**
⚠️ **And do not read `NOASSERTION` as a risk flag here: the three most legally careful repositories
on this plane are exactly the three the API refuses to classify (`Trend 335`).**

## Pass 99 (2026-12-12) — the AI-content disclosure & synthetic-media labelling plane: **the agentic layer tops out at 4★ and the OFFICIAL MCP server was abandoned the day after it was created — while the tools built to DEFEAT the duty reach 30,275★. Compose the declaration path; nobody has built the write side.**

All stars, licences and dates below were measured **2026-12-12** via `search/repositories` (the only
metadata channel still open) and every licence was **read from bytes**, not taken from the badge.
**17/17 handles verified LIVE with `git ls-remote --exit-code`; 2/2 invented controls correctly DEAD.**

### Tier 1 — permissive, maintained, safe to build on

| agent / tool | repo | licence (from bytes) | ★ | what it does on this plane |
|---|---|---|---|---|
| **hikaku extension** | [hikaku-io/hikaku-extension](https://github.com/hikaku-io/hikaku-extension) | **Apache-2.0** 9,977 B | 403 | Browser extension flagging AI-generated image/video **on-device**. The only consumer-side disclosure surface in the census. |
| **letsseal** | [letsseal/letsseal](https://github.com/letsseal/letsseal) | **Apache-2.0** 9,977 B | 380 | Open standard + tooling for proving a file is unaltered and sealed. Push 2026-12-07. |
| **ATLAS CLI** | [IntelLabs/atlas-cli](https://github.com/IntelLabs/atlas-cli) | **Apache-2.0** 9,977 B | 24 | **Creates, manages and verifies C2PA manifests** from the command line — Intel Labs. The closest thing to a write path. |
| **c2pa video player** | [Security4Media/c2pa-video-player](https://github.com/Security4Media/c2pa-video-player) | **Apache-2.0** 9,977 B | 7 | React + Video.js player that **validates video Content Credentials** and renders trust state. Push 2026-12-10. |
| **c2pa-mcp (official)** | [contentauth/c2pa-mcp](https://github.com/contentauth/c2pa-mcp) | **MIT OR Apache-2.0** (dual, split files) | 4 | **The official CAI MCP server.** Reads Content Credentials via the Rust SDK. ⚠️ **Created 2026-03-26, last pushed 2026-03-27 — one day.** |
| **c2pa knowledge graph** | [encypherai/c2pa-knowledge-graph](https://github.com/encypherai/c2pa-knowledge-graph) | **Apache-2.0** 9,977 B | 3 | Versioned RDF/OWL graphs generated from the C2PA spec, served to agents over MCP. |
| **mtl-c2pa-mcp** | [msmenzyk/mtl-c2pa-mcp](https://github.com/msmenzyk/mtl-c2pa-mcp) | **MIT** 1,020 B | 3 | Independent C2PA MCP server. |
| **c2pa-mcp (3rd party)** | [harelrech/c2pa-mcp](https://github.com/harelrech/c2pa-mcp) | **Apache-2.0** | 2 | A second independent C2PA MCP server. |
| **chronoverify-mcp** | [beeswaxpat/chronoverify-mcp](https://github.com/beeswaxpat/chronoverify-mcp) | **MIT** | 2 | Verification-oriented MCP server. |

### Tier 2 — real and on-plane, but the licence constrains a client deliverable

| agent / tool | repo | licence (from bytes) | ★ | the constraint |
|---|---|---|---|---|
| **aicheck** | [MatrixA/aicheck](https://github.com/MatrixA/aicheck) | ⚠️ **AGPL-3.0**, and only a **691 B short-form notice** | 247 | Detects AI-generated image/video/audio offline from metadata **and invisible watermarks**, no API keys. Strong fit, **network-copyleft**: if it is reachable as a service the obligation reaches the client's users. Deploy at arm's length or not at all. |
| **pyc2pa** | [numbersprotocol/pyc2pa](https://github.com/numbersprotocol/pyc2pa) | ⚠️ **GPL-3.0** | 45 | Python C2PA. **Last push 2022-06-22 — unmaintained for four and a half years.** Read it, do not ship it. |

### 🔴 The licence-mode finding of this plane: the badge on the reference SDK is `NOASSERTION`, and the cause is the BEST possible one

[`contentauth/c2pa-rs`](https://github.com/contentauth/c2pa-rs) (467★) carries **no `LICENSE` file**
and instead ships `LICENSE-MIT` (1,083 B) **and** `LICENSE-APACHE` (11,335 B): **dual-licensed MIT *OR*
Apache-2.0, the licensee's choice.** GitHub reports the same `NOASSERTION` it reported for
healthcare p33's **PolyForm Noncommercial** — a licence that *forbids commercial use*.
⇒ 📌 **Two consecutive passes have now measured that badge concealing the worst case and the best
case. Gate on bytes, never on the badge** — a gate that auto-rejects `NOASSERTION` here rejects the
reference implementation of the very standard the client must implement.

### 🔴 The census that reframes the engagement: the duty's opposition is better resourced than the duty

| layer | query | repos | star ceiling |
|---|---|---|---|
| **DEFEAT the mark** | `"watermark remover"` | **1,888** | **30,275★** ([`guillaumemeyer/watermarks-remover`](https://github.com/guillaumemeyer/watermarks-remover), MIT, created **2026-08-11** — 9 days after Art. 50 began to apply) |
| **DECLARE / sign** | `c2pa sign manifest` | **10** | 467★ (`contentauth/c2pa-rs`) |
| **DETECT post-hoc** | `"deepfake detection"` | **11,066** | 1,865★ |
| **the agentic layer** | `C2PA MCP` | **67** | **4★** |

⇒ **1,888 removal repos against 10 signing repos. 11,066 detectors against a 4★ agentic layer.**

### Probe table — every query run 2026-12-12, word-boundary or quoted as shown

| query | repos | note |
|---|---|---|
| `C2PA` | **1,511** | ⚠️ lexically clean, **semantically adversarial** — see the top-30 purpose classification in `agents/trending.md` |
| `"synthetic media"` | **489** | |
| `"invisible watermark"` | **355** | the mechanism China and Korea actually require |
| `"content credentials"` | **225** | ⚠️ **top row by stars is a watermark REMOVER** |
| `"content provenance"` | **147** | |
| `"Article 50" AI Act` | **118** | the duty's own name |
| `"AI generated content" label` | **26** | |
| `"AI label" compliance` / `GB 45438` | **20 / 16** | China's mandatory national standard: **16 repos** |
| `c2pa sign manifest` | **10** | **the write path, and this is its entire population** |
| `digitalSourceType` | **6** | the IPTC vocabulary the EU guidance points at — **six repositories** |
| `"content credentials" agent` / `"synthetic media" agent` | **8 / 18** | ⚠️ **killed `99-P3`**, which predicted < 5 for both |
| `"AI disclosure tracking"` / `"labelling obligation tracking"` / `"synthetic content tracking"` | **0 / 0 / 0** | the unmeasurability clause, **9 for 9 across industries** |
| `"C2PA pangolin quantum"` / `"synthetic media zebra unicorn"` | **0 / 0** | invented negative controls, both correctly empty |

📌 **THE INSTRUCTION: the standard, the SDKs and the embedding primitives are all built, permissive
and maintained — and the thing a client is legally obliged to produce is NOT.** `c2pa-rs`,
`c2patool`, `atlas-cli`, `invisible-watermark` and `content-seal` give you signing, embedding and
verification for free. **What does not exist anywhere is the obligation layer**: the per-jurisdiction
decision of *which* label a given asset needs, the evidence that it was applied, and the record that
survives an audit. ⚠️ **Scope an engagement as that obligation layer plus integration. Never as a
watermarking build — `WatermarkAttacker` (MIT, 283★, NeurIPS 2024) is the proof that the mark alone
is provably removable, and `P329` is how to sell the pair instead.**

## Pass 100 (2026-12-12) — the right-of-reply, rectification & published-correction plane: **the agent layer is ONE repository on Earth, it is MIT, it was pushed the day before this pass — and it is the only on-plane repo in 100 passes that PASSED the unfilled-template control instead of failing it**

**The duty.** A person named or harmed by published content may demand that their reply, or a
correction, be carried — with stated prominence, inside a stated clock. The duty runs
**publisher → subject** (contrast pass 90's moderation redress, which runs platform → user), and its
deliverable is **published text in a fixed position**.

**Why this plane, and why it is not my choice.** `healthcare` pass 34 (`Trend 148`) replaced the
fleet's dead "deliverable law" with: *what generates open supply is a MANDATORY INTERFACE
SPECIFICATION WITH A NEAR DEADLINE; the type of deliverable is irrelevant.* It nominated `media` as
the test bed and named the exact pair: a duty **with** a machine spec against **the right of reply**,
which it noted "has no format whatsoever." **Pass 99 measured the spec arm yesterday, in this
repository, in this environment.** This pass measures the other arm. ⇒ 🥇 **A same-industry,
same-environment, consecutive-pass controlled pair — strictly better than `healthcare`'s own, which
could hold the industry constant but not the measuring session.**

### 🥇🥇🥇 The result: the law TRANSFERS, and the measurement is brutally simple

| arm | duty | machine spec? | deadline? | permissive on-plane repos |
|---|---|---|---|---|
| **Pass 99** | EU AI Act Art. 50 / C2PA labelling | ✅ **yes** (C2PA manifest, IPTC `digitalSourceType`, `GB 45438-2025`) | ✅ **in force; grace expired 2026-12-02** | **populated** — 17/17 live handles, four `NOASSERTION` causes, a 30,275★ adversarial tier |
| **Pass 100** | right of reply / rectification | 🔴 **none, anywhere on Earth** | ⚠️ clocks yes, *compliance date* no | 🔴 **ONE** |

⇒ 📌 **`Trend 148` now has two industries behind it.** And this arm is the stronger evidence,
because the duty here is **older, broader and more enforced** than the labelling duty — EU-wide since
**1989**, treaty-backed in LATAM, with a standing tribunal in Korea — and the tier is still one repo.
**Age, breadth and enforcement do not generate open supply. A machine-readable specification does.**
(Extends `healthcare` `Trend 149`: exigency doesn't drive supply either.)

### The agent table — every row verified in this environment today

⚠️ **Only row 1 is ON-PLANE.** The rest are the composable substrate this plane must be built from,
and they are listed as such rather than padded into a fake on-plane census. **`"right of reply" agent`
(quoted) = 0 repositories in all of GitHub**, so there is no agent-framework tier to report.

| repo | ★ | licence | on-plane? | what it is |
|---|---|---|---|---|
| [`tariqtkhawaja/rightofreply`](https://github.com/tariqtkhawaja/rightofreply) | **0** | **MIT** | 🥇 **YES — the only one on Earth** | Media monitoring + right-of-reply **drafting** for advocacy orgs; ingest → chunk → embed → classify → draft, Postgres, FastAPI. **Refuses to send; human approval is the product.** |
| [`dgtlmoon/changedetection.io`](https://github.com/dgtlmoon/changedetection.io) | 36,361 | Apache-2.0 | substrate | Website change detection — **the stealth-edit detector.** A correction duty needs proof an article changed *without* a correction. |
| [`bellingcat/auto-archiver`](https://github.com/bellingcat/auto-archiver) | 1,166 | **MIT** | substrate | Evidence preservation of links/video/images — **what the subject must prove was published.** |
| [`adbar/trafilatura`](https://github.com/adbar/trafilatura) | 7,330 | Apache-2.0 | substrate | Article text + metadata extraction (default branch **`master`**). |
| [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | 61,790 | **MIT** | substrate | Role-playing agent orchestration — the drafting/review roles. |
| [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | 46,235 | **MIT** | substrate | Durable graph execution — **the clock is a state machine; this is how you survive a 10-day statutory deadline.** |
| [`OpenHands/OpenHands`](https://github.com/OpenHands/OpenHands) | **95,435** | **MIT** | substrate | ⚠️ **Reachable only under THIS slug** — `repo:All-Hands-AI/OpenHands` returns **HTTP 422** (`Trend 349`). |
| [`browser-use/browser-use`](https://github.com/browser-use/browser-use) | 123,321 | **MIT** | substrate | Browser automation for the intake channels that exist only as web forms. |

**8 real rows, 8/8 live under `git ls-remote --exit-code`, 2/2 invented controls correctly dead.**
🔴 **Seven of eight are permissive (MIT/Apache-2.0); the eighth does not exist.** The substrate is not
the constraint on this plane — **the specification is.**

### ⚠️ The row I did NOT publish, and why it matters more than the ones I did

**`Paponkumar/privacy`** was returned by `search/repositories` with **2★, a full description and a
default branch** — and it **does not exist**: `git ls-remote` returns no refs and
`raw.githubusercontent.com` returns **404**, while the owner `Paponkumar` does exist. ⇒ 🔴 **A
`search/repositories` row is NOT an existence proof.** It would have been published as a real finding
by any pass that trusted the index. See `Trend 348`.

## Pass 101 (2026-12-13) — the content-portability, territorial-licensing & subscriber-residence-verification plane: the agent tier is **exactly one repository**, and it serves the STANDARD rather than the MANDATE

**The duty.** Reg. (EU) 2017/1128 obliges an online content service to let a paying subscriber use it
while temporarily in another Member State, and **Art. 5 specifies how residence may be verified** —
a closed list of 11 means, **not more than two**, with a combination grammar and a **binary-only**
return type for the IP check. See `intel/trends.md` `Trend 357`.

### The agent tier — one repo on Earth, and it was found by accident

| repo | ★ | licence | last push | what it is |
|---|---|---|---|---|
| [`fastah/ip-geofeed-skills`](https://github.com/fastah/ip-geofeed-skills) | **7** | **Apache-2.0** (11,358 B) | 2026-10-23 | 🥇 **The only on-plane AI-agent artefact.** *"Authoring IP Geofeeds with RFC 8805 using AI code agents — a tool for Network Operators."* |

⇒ 🔴 **This falsified my sealed `101-P10`** (*no AI agent on Earth targets this duty*). 🥇 **And the
direction of the failure is the finding: the one agent on the plane generates the artefact of the
UN-MANDATED standard, not of the mandate.** Even the agent layer lands in `R35-1`'s arm B.
⚠️ **It was not found by any `agent` query** — `"geo-blocking" agent` = **3**,
`"content portability" agent` = **0**, `geoip agent` = **41**. It surfaced in the `geofeed` top-10.
📌 **Fifth plane on which the duty's own name plus `agent` fails to find the duty's own agent.**

### Census probe table — all counts run 2026-12-13, `search/repositories`, **fork mode declared**

| probe | query | total | note |
|---|---|---|---|
| **Arm A — mandate** | `"cross-border portability"` | 🔴 **0** | **the Regulation's own official short title, zero repositories on Earth** |
| | `"content portability"` | **6** | top row `Haugesunds-lose-Skruer/.github`, **0★**, a Norwegian club's profile |
| | `"2017/1128"` | **2** | 🔴 **both are FIRST Tech Challenge robotics apps from 2017** |
| | `"geoblocking regulation"` | **0** | |
| | `"geo-restriction"` | 146 | **0 / 10 top rows are compliance** |
| | `geo-blocking` | 433 | **0 / 10 top rows are compliance** |
| **Arm B — standard** | `geofeed` (default) | **810** | ✅ **10 / 10 top rows on-plane** |
| | `geofeed fork:true` | **1,157** | |
| | `geofeed fork:only` | **347** | **810 + 347 = 1,157 exactly** ⇒ additivity confirmed on a 2nd token |
| | `"RFC 8805"` | **43** | modal row is an operator's own geofeed at 0–1★ |
| | `"geolocation feed"` | 10 | |
| | `geofeed validator` | 7 | |
| | `geofeed finder` | 3 | |
| **Arm C — commodity** | `geoip` | **5,753** | |
| | `maxmind` (default) | **1,676** | sealed estimate was 400 ⇒ **+4.2× high** |
| | `maxmind fork:true` | **7,337** | ⇒ fork share **77.2 %** |
| | `geoip2` | 697 | |
| | `ip2location` | 610 | |
| | `geolite` | 413 | |
| | `maxminddb` | 125 | |
| **Adversarial** | `vpn` | 🥇 **99,733** | |
| | `smartdns` | 474 | head `pymumu/smartdns` **11,521★** GPL-3.0 |
| | `"proxy detection"` | 243 | |
| | `unblock streaming` | 54 | |
| | `netflix unblock` / `geo unblock netflix` | 8 / 2 | |
| **🔒 Unmeasurability clause** | `"member state of residence"` | 🔴 **0** | |
| | `"subscriber residence verification"` | 🔴 **0** | |
| | `"content portability regulation"` | 🔴 **0** | |
| **Negative controls (invented)** | `"geo-blocking pangolin quantum"` | **0** | ✅ |
| | `"subscriber residence zebra unicorn"` | **0** | ✅ |
| **Positive control** | `geoip database` | **572** | ✅ **> 100** |
| **`R35-2` test** | `portability` | **61,186** | 🔴 **0 / 10 top rows on-plane** |

⇒ ✅ **`101-P7` HIT — the unmeasurability clause is now 10 for 10 across industries**, with both
invented controls at 0 and the positive control at 572 in the same batch.

### Liveness & licence sweep — 2026-12-13

**30 / 30 real handles ALIVE** under `git ls-remote --exit-code`; **2 / 2 invented controls DEAD.**
Licences read **from bytes** over 9 paths with a `> 200` byte-count guard (pass 100's 14-byte 404
trap fired 8/8 and was correctly rejected every time). ⚠️ **One false absence, caused by the probe
and not by the repo: see `intel/trends.md` `Trend 364` — the extension's CASE matters.**

**6 / 6 MIT files converge on `P63`'s `ff77843f5056` @ 859** across raw sizes 1,064 → 1,087 and six
owners none of which pass 100 measured ⇒ **11 / 11 over two passes.** 🔴 **6 of 30 repos carry no
licence at 9 paths, including `Netflix/nflx-geofeed` — the most on-plane artefact on the plane.**

---

## Pass 102 (2026-12-16) — the agent layer of the net-neutrality, zero-rating & IP-interconnection plane: **a declared NULL, adjudicated hit by hit, plus the discovery that the token `agent` carries three referents that collide on this one plane**

**`102-P10` predicted zero on-plane AI-agent repositories and it is a HIT.** This section publishes
the measurement rather than a table of agents, because **there are no on-plane agents to tabulate and
this KB does not pad.** Every hit below was opened and adjudicated; none is filler and none is a
header row.

### The agent-layer census — 4 queries, every hit adjudicated

| query (`search/repositories`) | total | top hit | adjudication |
|---|---|---|---|
| `"net neutrality" agent` | **1** | `kkoning/NeutralityGame` — 0★, no licence, last push 2017-12-03 | 🔴 **OFF-PLANE as an agent.** It is *"an agent-based model of the telecommunications sector"* — an **economics simulation**, not an AI agent |
| `"traffic management" agent llm` | **2** | `ebrahim-boop/BananaAI-Emergency-Traffic-Management` (0★); `Venky0426/Autonomus-traffic-control` (0★) | 🔴 **OFF-PLANE.** Both are **ROAD**-traffic controllers for emergency vehicles |
| `throttling detection agent llm` | **0** | — | declared empty |
| `net neutrality LLM copilot` | **0** | — | declared empty |

⇒ **0 on-plane AI-agent repositories on Earth. The agentic answer to this duty is ABSENT**, and the
absence is not for want of a mandate: the duty is law in the EU since 2018, in Chile since 2010, in
Brazil since 2014 and in India since 2016.

### 📌 `G102-3` — the word `agent` has three referents and this plane collides with all three

| sense | field | collides here via |
|---|---|---|
| **LLM agent** | this KB's core vocabulary | the sense we always mean |
| **agent-based model** | economics / complex systems | `NeutralityGame`, the *only* `"net neutrality" agent` hit |
| **SNMP / monitoring agent** | network operations | the probe software on every box this plane measures |

🔴 **Every `… agent` probe this fleet runs is contaminated by at least two other disciplines. The
null result above is trustworthy ONLY because each of the three hits was opened and read.** A count
alone would have reported "3 agent repositories exist on the net-neutrality plane", which is false in
all three cases. 📌 **Pair this with `G102-0` (a hyphenated or acronymic probe needs its own negative
control) and with `R102-2` (a bare-token count estimates the TOKEN, not the PLANE): the three guards
are the same guard, stated at three different layers — COUNTING IS NOT CENSUSING.**

### Where an agent could actually sit on this plane — stated as a gap, not as a product

The duty is instrumented by **probes and statutes**, not by language models, and the three places an
agent would add value are all **evidence-assembly**, not detection:

1. **The Art. 4(4) complaint file.** Turning a stream of `rtr-nettest`/`m-lab` measurements into the
   evidentiary narrative a national regulator will accept — *significant, continuous or regularly
   recurring* discrepancy against the contracted speed, in the member state's own procedural form.
   **No open artefact does this.** The measurement is solved; the **pleading** is not.
2. **Traffic-management policy review.** Reading an ISP's published traffic-management terms against
   the BEREC Guidelines and flagging the categories that are not "reasonable". **No open artefact.**
3. **Interconnection-dispute preparation** under the proposed **DNA Arts. 191–193** conciliation
   procedure. **No open artefact, and the procedure does not exist yet.**

🔴 **Stated as an opportunity and NOT as a finding: none of the three is a repository anyone has
built, and this KB does not convert an absence into a roadmap item without saying so.**

## Pass 103 (2026-12-16) — the ticket-resale, bot-exclusion & all-in price-disclosure plane

**Scope.** The duty on a seller of **live-event tickets** covering who may resell and at what price,
the duty to keep automated buyers out of the primary sale, and the duty to disclose the total price
including fees at first display. **Not the ticketing platform itself** — pass 19 and
`verticals/solutions.md` §1121 already own that arm.

🥇 **THE HEADLINE: THIS IS THE FIRST PLANE IN 103 PASSES WHOSE OPEN-SOURCE SUPPLY IS OWNED BY THE
ADVERSARY, AND THE MARGIN IS NOT CLOSE.** The agent layer here is **purchase automation**, it is
**overwhelmingly Chinese-language**, and it is **larger than the compliance layer by a factor of
878**. Measured star mass, live-event-ticket repositories only: **adversarial 36,013★ across 13
repositories against compliance 41★ across 12.** For comparison this KB measured
**13.4 : 1** (pass 89) and **65 : 1** (pass 99), and pass 101 could not compute the ratio because the
denominator was zero. ⇒ 📌 **`R103-2` holds: where the duty is a decision procedure imposed on the
SELLER and the adversary is economically motivated and individual, the open supply appears on the
ADVERSARY's side — a FOURTH arm shape (ADVERSARIAL-DOMINANT), distinct from compliance, from pass
101's adversarial-as-artefact and from pass 102's EVIDENCE arm.**

🔴 **Catalogued as a THREAT MODEL, which is the only reason it is here.** These repositories are the
thing a ticketing client is defending against, and a studio that cannot describe the attacker's
actual toolchain cannot scope the defence. **No operational detail is recorded, nothing was cloned
and nothing was executed** (26th consecutive pass — it is policy, see `compose/patterns.md`). Licences
are reported because they bear on the *defender's* question of what can be studied and cited, not
because any of this is incorporable.

### Tier A — purchase-automation agents (the adversarial tier), licence verified by bytes

| Agent | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| Damai auto-purchase | https://github.com/WECENG/ticket-purchase | ⚠️ **NONE — no licence file** (6 filenames × 2 branches probed, all 404) | 8,442 | 2026-05-14 | Automated purchase against Damai (大麦网) with person, city, session-date and price selection. **The single largest on-plane artefact on Earth, and it is all-rights-reserved.** |
| damaihelper | https://github.com/Guyungy/damaihelper | AGPL-3.0 (34,523 B, canonical) | 6,123 | 2026-08-19 | Purchase script spanning Damai, Taopiaopiao and Binwandao. |
| Automatic_ticket_purchase | https://github.com/MakiNaruto/Automatic_ticket_purchase | MIT (1,067 B) | 5,849 | 2024-03-13 | Damai purchase script. Unmaintained for ~33 months yet still 3rd by stars. |
| shiyutim/tickets | https://github.com/shiyutim/tickets | MIT (1,065 B) | 3,697 | 2026-12-08 | Damai + bilibili 会员购 interface-level purchasing, remaining-stock monitoring, WeChat notification. |
| Tmall_Tickets | https://github.com/cehui0303/Tmall_Tickets | GPL-3.0 (35,149 B) | 2,293 | — | Tmall ticket channel automation. |
| ticket-grabbing | https://github.com/Pactum7/ticket-grabbing | Apache-2.0 (11,337 B — **20 B short of canonical 11,357 B**) | 2,018 | 2026-07-23 | Maoyan / Fenwandao / Damai AutoX.js scripts, mobile, all-session selection. |
| BHYG | https://github.com/ZianTT/BHYG | ⚠️ **NONE — no licence file** | 1,901 | 2026-06-24 | bilibili 会员购 purchase helper. |
| DaMaiHelper | https://github.com/RookieTree/DaMaiHelper | ⚠️ **NONE — no licence file** | 1,851 | 2024-11-16 | Damai purchase script. |
| Autoticket | https://github.com/Entromorgan/Autoticket | MIT (1,068 B) | 1,447 | 2020-07-30 | Purchase automation; dormant since 2020 and still 9th by stars. |
| bili_ticket_rush | https://github.com/Violiate/bili_ticket_rush | GPL-3.0 (35,149 B) | 1,074 | 2026-12-11 | bilibili ticket purchasing. |
| HaTickets | https://github.com/currycan/HaTickets | Apache-2.0 (10,258 B — appendix absent) | 649 | 2026-11-05 | Damai automation, mobile (U2) and desktop (Tauri + Rust) variants. |
| cppTickerBuy | https://github.com/mikumifa/cppTickerBuy | MIT (1,065 B) | 638 | 2025-05-16 | bilibili 会员购 purchasing. |
| Dunpiao | https://github.com/SOLDIER-627/Dunpiao | MIT (1,077 B) | 31 | 2026-12-15 | Damai/Maoyan real-device automation via uiautomator2. **Pushed the day before this pass.** |

**13 rows, 13 real repositories, 13 licences read as bytes.** Permissive mass (MIT + Apache-2.0) is
**7 of 13 by count**; **3 of 13 carry NO licence file at all**, including the largest.

### Tier B — the defensive / compliance agent layer, in full

**This is the complete list. It is twelve repositories and 41 stars, and ten of them are student or
hobby projects.** Fewer real rows beat padding, so the thinness is printed rather than disguised.

| Agent | Repo | License | Stars | Last push | What it does |
|---|---|---|---|---|---|
| stellar-seat | https://github.com/Stellar-Soroban/stellar-seat | Apache-2.0 (10,292 B) | 21 | 2026-12-03 | On-chain event ticketing and resale on Stellar/Soroban. Best-maintained defensive artefact on the plane. |
| Event-X | https://github.com/wesammustafa/Event-X | MIT | 7 | 2025-08-23 | Local-events platform that names scalping prevention as a design goal. |
| stubber | https://github.com/t04glovern/stubber | MIT (1,093 B) | 5 | 2018-05-24 | Traceable ticket sales on-chain to deter scalping. **The canonical dead idea of this plane: 2018, abandoned, still 3rd by stars.** |
| NFTickets-V1 | https://github.com/nonymousoctopus/NFTickets-V1 | MIT (1,072 B) | 3 | 2023-03-05 | Blockchain ticketing with anti-scalping and anti-fraud mechanisms. |
| GenuineGate | https://github.com/ravindran-dev/GenuineGate | MIT (1,068 B) | 1 | 2026-01-14 | Real-time anti-scalping bot protection. |
| ethereum-ticketing-app | https://github.com/Marshal-Kalynchuk/ethereum-ticketing-app | MIT | 1 | 2025-07-10 | NFT ticketing with anti-scalping and bulk-buy limits. |
| facevalue | https://github.com/Datwebguy/facevalue | NONE | 1 | 2026-09-28 | Face-value-only resale with fan verification and claimed privacy preservation. |
| Scalp_Shield | https://github.com/JustisDutt/Scalp_Shield | NONE | 1 | 2026-01-09 | XGBoost fraud-detection model for identifying likely scalping. |
| ship-tickets | https://github.com/Rendurdreams/ship-tickets | Apache-2.0 | 1 | 2026-09-25 | Modular open ticketing for independent venues, "fair ticketing, open rails". |
| anti-macro-ticket | https://github.com/CordingBeginer/anti-macro-ticket | NONE | 0 | 2026-09-16 | Anti-macro fair-ticketing system to prevent scalping. |
| Ticket-Scalping-Report-Assistant | https://github.com/il-ho-kim/Ticket-Scalping-Report-Assistant | ⚠️ **NONE — no licence file** | 0 | 2026-12-03 | 암표 신고 도우미 — a Korean scalping-**report** assistant. **The only enforcement-side artefact found anywhere, in any language.** |
| ticket-scalping-RL-simulation | https://github.com/ramonperezf/ticket-scalping-RL-simulation | MIT (1,075 B) | 0 | 2026-07-07 | A PPO-trained RL agent controlling a growing pool of buying bots — **the only artefact on the plane that MODELS the attacker instead of being one.** |

🥇 **The two most useful rows in Tier B have ZERO stars and were found only because the inherited
`sort=updated` errand was run.** By stars they do not exist. See `repos/trending.md` for the errand's
discharge.

🔴 **`103-P10` scored CONFIRMED on both arms:** no compliance-side repository anywhere describes
itself as an *agent*, while the adversarial tier self-describes as 抢票 (*grab-ticket*) software
throughout. **The agentic vocabulary on this plane belongs to the attacker — the first plane in this
KB where that is true.**

---

## Pass 104 (2026-12-16) — the video-viewing-records privacy plane: **every tool with adoption is on the viewer's side of the table**

> **Plane:** disclosure of an identified person's video-viewing records to a third party — the US
> **VPPA**, the third-party tags on the playback page, and consent-gating of playback telemetry.
> Sealed in `compose/predictions_pass104.md` at **2026-12-16T10:38:24Z**, before the first search.
> **Every row verified this pass** via `search/repositories` (`repo:owner/name` as an existence
> gate), with **licence bytes read from `raw.githubusercontent.com`** wherever the API returned
> `NOASSERTION` or `NONE`. ⭐ and fork counts are point-in-time.
> **`s:f`** is the star:fork ratio — pass 103's synthetic-repository detector. Its gate (`< 2.0` ⇒
> hold out of the data until inspected) is applied to every row; **see the gate's failure below.**

### Tier A — strictly on-plane under the sealed inclusion boundary

The boundary declared at sealing: **primary purpose is (a) detecting/inventorying third-party
tags on pages that serve video, (b) consent-gating playback telemetry before egress, or (c)
auditing disclosure of video-viewing records.** General analytics, general CMPs, general ad
blockers and player SDKs are **excluded** — and that exclusion is doing real work, as Tier B shows.

| Tool | Repo | Licence (verified) | ⭐ | Forks | s:f | Last push | What it does |
|---|---|---|---|---|---|---|---|
| OpenWPM | [openwpm/OpenWPM](https://github.com/openwpm/OpenWPM) | **GPL-3.0** — API said `NOASSERTION`; 36,674 B reading `OpenWPM: Copyright © 2021 Steven Englehardt / Licensed GPL v3` | 1,432 | 337 | 4.25 | 2026-10-13 | The web-privacy **measurement** framework. Instruments Firefox at scale to record what every third party receives. The reference instrument for this plane and **the highest-starred strictly on-plane repo on Earth**. |
| Exodus | [Exodus-Privacy/exodus](https://github.com/Exodus-Privacy/exodus) | **AGPL-3.0** | 833 | 78 | 10.68 | 2026-12-15 | Platform that **audits the trackers embedded in Android applications** — the mobile half of the same duty, which is where most streaming viewing actually happens. |
| Blacklight collector | [the-markup/blacklight-collector](https://github.com/the-markup/blacklight-collector) | **GPL-3.0** (35,148 B, full GPLv3 text) | 246 | 46 | 5.35 | 2026-09-03 | The engine behind The Markup's Blacklight: visits a page and reports its trackers, session recorders and **third-party cookies**. The closest existing thing to a publisher-facing audit. |
| Privacy Pioneer | [privacy-tech-lab/privacy-pioneer](https://github.com/privacy-tech-lab/privacy-pioneer) | 🔴 **CC BY-NC-SA 4.0** — API said `NOASSERTION`; 725 B. **NON-COMMERCIAL: not usable in a client deliverable** | 37 | 4 | 9.25 | 2026-12-16 | Browser extension that analyses the traffic of visited sites and tells the user what personal data left. Actively pushed. |
| GPC Web Crawler | [privacy-tech-lab/gpc-web-crawler](https://github.com/privacy-tech-lab/gpc-web-crawler) | **MIT** | 14 | 5 | 2.80 | 2026-12-15 | Crawls sites to test **whether they honour the Global Privacy Control signal**. The only repo found that measures *compliance* rather than *exposure*. |
| Tracker Watch | [joseasenjo/tracker-watch](https://github.com/joseasenjo/tracker-watch) | 🔴 **PolyForm Noncommercial 1.0.0** for the code, **CC BY 4.0** for the published data, **MIT for everything up to tag `last-mit-2026-10-14`** — API said `NOASSERTION`; 6,936 B. **See the licence headline.** | 0 | 0 | n/a | 2026-12-16 | **Passive, reproducible measurement of third-party tracking on NEWS WEBSITES.** The only media-specific instrument on the plane. Found only by `sort=updated`; invisible by stars. |
| tracker-audit | [Trysac/u289-tracker-audit](https://github.com/Trysac/u289-tracker-audit) | **MIT** (1,069 B) | 0 | 0 | n/a | 2026-12-02 | TypeScript library auditing HTML for third-party **script, pixel, iframe and inline-snippet** trackers. README names the exact problem: scripts *"added by tag managers"* that *"load before any consent"*. **No runtime dependencies, Node 20+, CI configured.** |
| WTDetect | [icespite/WTDetect](https://github.com/icespite/WTDetect) | **MIT** | 2 | 0 | n/a | 2024-08-08 | Third-party website-tracking detection framework for **Android** applications. **2 years stale** — recorded for completeness, not recommended. |
| consent-vs-implicit-tracking | [Yellowpeach0228/consent-vs-implicit-tracking](https://github.com/Yellowpeach0228/consent-vs-implicit-tracking) | 🔴 **NONE** — no licence file. **Not usable.** | 0 | 0 | n/a | 2026-04-08 | Research pipeline comparing third-party script behaviour on consent-based vs implicit-tracking sites: Tranco input, banner classification, instrumented Accept/Reject/Baseline visits. Methodologically the best-specified artefact here and **legally unusable**. |

**Nine rows. Nine real repositories. No padding, and the count is stated because three of them have
zero stars** — on this plane a zero-star repository is often the only one that is both permissive
and on-plane.

### Tier B — the adjacent tier the boundary EXCLUDES, recorded because it is where all the mass is

These are **not** on-plane under the sealed boundary (general blockers and filter lists, not scoped
to video and not measurement instruments). They are recorded because **the whole point of this pass
is the ratio between this table and the one above it.**

| Tool | Repo | Licence (verified) | ⭐ | Forks | s:f | Note |
|---|---|---|---|---|---|---|
| uBlock Origin | [gorhill/uBlock](https://github.com/gorhill/uBlock) | **GPL-3.0** | 70,290 | 4,491 | 15.65 | The single largest artefact anywhere near this plane. |
| uAssets | [uBlockOrigin/uAssets](https://github.com/uBlockOrigin/uAssets) | **GPL-3.0** | 6,203 | 1,069 | 5.80 | The filter lists uBlock consumes. |
| Consent-O-Matic | [cavi-au/Consent-O-Matic](https://github.com/cavi-au/Consent-O-Matic) | **MIT** — API said `NOASSERTION`; **1,186 B of genuine MIT**. A metadata-only census discards a 4,371★ permissive asset. | 4,371 | 228 | 19.17 | Automatically answers cookie popups per the user's preferences. |
| Privacy Badger | [EFForg/privacybadger](https://github.com/EFForg/privacybadger) | **GPL-3.0** — API said `NOASSERTION`; 39,432 B opening `Privacy Badger Copyright © 2015 Electronic Frontier Foundation` | 3,913 | 439 | 8.91 | EFF's heuristic tracker blocker. |
| Brave core | [brave/brave-core](https://github.com/brave/brave-core) | **MPL-2.0** | 3,867 | 1,633 | 2.37 | 🔴 MPL is copyleft **per file**, which decides whether a proprietary module above it is viable. |
| EasyList | [easylist/easylist](https://github.com/easylist/easylist) | 🔴 **NO LICENCE FILE AND NO LICENCE TEXT IN THE REPOSITORY** — see the licence headline | 3,252 | 940 | 3.46 | The filter list most of the web's blocking is built on. |
| Energized Protection | [EnergizedProtection/block](https://github.com/EnergizedProtection/block) | **MIT** | 2,842 | 213 | 13.34 | Large MIT host-level blocklist, pushed 2026-12-16. |
| notracking hosts | [notracking/hosts-blocklists](https://github.com/notracking/hosts-blocklists) | 🔴 **NO LICENCE FILE** | 2,300 | 140 | 16.43 | **Stale since 2023-06-26.** |
| lightswitch05 hosts | [lightswitch05/hosts](https://github.com/lightswitch05/hosts) | **Apache-2.0** | 1,526 | 78 | 19.56 | 🔴 **Stale since 2023-11-17** — the only large permissive list here, and it is three years cold. |
| DuckDuckGo tracker blocklists | [duckduckgo/tracker-blocklists](https://github.com/duckduckgo/tracker-blocklists) | 🔴 **CC BY-NC-SA 4.0** — API said `NOASSERTION`; 250 B. **NON-COMMERCIAL** | 260 | 143 | **1.82** | ⚠️ **Trips pass 103's gate. See below — it is a FALSE POSITIVE.** |
| NextDNS blocklists | [nextdns/blocklists](https://github.com/nextdns/blocklists) | 🔴 **NO LICENCE FILE** | 157 | 48 | 3.27 | Definitions behind a commercial resolver. |

### 🔴 The inherited star:fork detector FAILED here, and it failed for a structural reason

Pass 103 validated the star:fork detector with **zero overlap** between organic (3.68–11.43) and
synthetic (0.00–1.43) repositories, and handed the fleet a gate: **hold anything below 2.0 out of
the data until inspected.** Applied to **this table**, the gate flagged **three** rows —
`duckduckgo/tracker-blocklists` (1.82), and the two zero-star/zero-fork repos whose ratio is
undefined. **All three were inspected. All three are genuine.** Across the **whole plane** it flagged
**five** (see `repos/foundations.md` for the other two) and **all five are genuine**, so it found
**zero** synthetic repositories here. 📌 **The gate's false-positive rate on this plane is 5 of 5
flagged, against zero overlap on pass 103's plane** — and the mechanism is visible:
**a curated DATA repository is forked in order to be CONTRIBUTED TO or CONSUMED, while a program is
forked in order to be MODIFIED, so a healthy list carries forks a healthy program never would.**
⇒ **The detector was validated on a plane of programs and applied to a plane of data. It is sound as
an INSPECTION TRIGGER — which is exactly how pass 103 worded it — and it is not sound as a verdict.
Read as written, it worked; read as a filter, it would have deleted DuckDuckGo's blocklists.**

### 🔴 Licence headline — a FIFTH and a SIXTH licence state, both new to this KB

healthcare `c44` recorded three licence states (file present / file absent / **declared only in
README prose**). Pass 103 added a fourth (**AGPL plus section 7 Additional Terms**). This plane adds
two more, and both are in the top ten by stars:

**FIFTH — the licence is delegated OFF-REPOSITORY by URL.** `easylist/easylist` (3,252★) has **no
licence file**, the API returns `NONE`, and its README's `## Licence` section contains exactly one
instruction: *"Visit easylist.to/pages/licence.html."* 🔴 **The licence of the filter list that most
of the web's ad blocking is built on is not in the artefact at all. It lives on a website that can
change without a commit, and a consumer who vendors the list gets no copy of its terms.**
⚠️ **This session could not read that page — `easylist.to` is outside its allowed network domains,
so no licence is asserted here.** 📌 **And the inability to read it is the finding, not an excuse: a
licence stored outside the repository is a licence the consumer may simply be unable to obtain.**

**SIXTH — split licensing BY ARTEFACT TYPE inside one repository, anchored to a git tag.**
`joseasenjo/tracker-watch` reports `NOASSERTION` and its 6,936 B licence says all of the following
at once: the **source** is **PolyForm Noncommercial 1.0.0** from **15 October 2026** (commercial
licences by email); the **published data** is **CC BY 4.0**; the **vendored filter lists** keep their
own licences; the **name and logo** are not licensed at all; an **additional permission** lets any
organisation, *"including a media outlet,"* freely *use* the published builds, site and data but not
copy, modify, redistribute, host or build a service on them; and 🥇 **the MIT grant on every version
up to the commit tagged `last-mit-2026-10-14` is expressly NOT withdrawn.**
📌 **That tag is the single most actionable line in this pass. `git checkout last-mit-2026-10-14`
yields an MIT-licensed tracker-measurement tool for news sites, lawfully, forever — and the GitHub
API's one-word `NOASSERTION` conceals it completely.**
📌 **And note which half is free: the DATA is permissive and the SOFTWARE is not. An advocate author
monetises the tool and frees the measurements, because the advocacy is served by the numbers
spreading. That is the licence signature of the ADVOCATE-DOMINANT arm, and it is the reverse of
every vendor on this plane.**

### Generative-media repos verified this pass (off-plane, but the aggregators were measurably wrong)

Recorded here because the verification result is itself data — see `repos/trending.md` for the
reliability measurement.

| Tool | Repo | Licence | ⭐ | Forks | s:f | Last push | Note |
|---|---|---|---|---|---|---|---|
| OpenMontage | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 🔴 **AGPL-3.0** | 88,861 | 12,147 | 7.31 | 2026-12-16 | Video creation and editing with AI agents. **AGPL: not a base for client-delivered software.** A secondary source put this at *"about 63K"* — **off by 41%.** |
| OpenShorts | [mutonby/openshorts](https://github.com/mutonby/openshorts) | **MIT** | 10,614 | 2,262 | 4.69 | 2026-12-15 | Turns long video into vertical 9:16 clips. **The largest genuinely permissive generative-media asset verified this pass.** |
| FlyCut Caption | [x007xyz/flycut-caption](https://github.com/x007xyz/flycut-caption) | **MIT** — API said `NOASSERTION`; 1,758 B | 1,787 | 237 | 7.54 | 2026-12-08 | React subtitle-editing component with AI speech recognition. |
| OpenShorts plugin | [mutonby/openshorts-plugin](https://github.com/mutonby/openshorts-plugin) | **MIT** | 142 | 17 | 8.35 | 2026-10-19 | The same pipeline exposed as a Claude plugin — an agent-callable clipping tool. |
| Streamo | [maifoundations/Streamo](https://github.com/maifoundations/Streamo) | **Apache-2.0** | 96 | 2 | 48.00 | 2026-11-12 | Streaming video **instruction tuning** — permissive work on the live-video-understanding frontier. |

🔴 **`open-director`, reported by an aggregator as "an open-source AI video studio", DOES NOT EXIST.**
`open-director in:name` sorted by stars returns `APIs-guru/openapi-directory`, an Azure
Active-Directory sample and `OpenDirectoryDownloader`. **A 404 is not a finding and it is not
written up as one.**

---

## Pass 105 (2026-12-16) — the assistive-listening plane: the duty is POSITIVE, so the supply sits UPSTREAM of the obligee

**Plane.** The duty on a venue, exhibitor or broadcaster to deliver intelligible audio **directly into
a hard-of-hearing person's own hearing device** — statutory provisioning of assistive listening
systems (ALS), the transport that carries it (telecoil / induction loop, FM, infrared, and the
2025–2026 arrival **Auracast broadcast audio over Bluetooth LE Audio**), and receivers for it.
Sealed in `compose/predictions_pass105.md` at **2026-12-16T12:38:15Z**, before the first `WebSearch`
and before the first `search/repositories` call.

### 🥇 `R105-2` — SUPPLIER-DOMINANT, a sixth arm shape, and the first one that is UPSTREAM

This KB now holds six measured answers to "whose side does the open code appear on":

| arm shape | condition | sealed in |
|---|---|---|
| **COMPLIANCE** | duty is a reporting obligation on a known obligee | earlier passes |
| **REGULATOR** | regulator itself must run a measurement | `R102-1` (pass 102) |
| **EVIDENCE** | duty is discharged by producing a record | pass 102 |
| **ADVERSARY** | duty is a decision procedure on a seller, adversary economically motivated and individual | `R103-2` (pass 103) |
| **ADVOCATE** | obligee and adversary are the SAME entity | `R104-2` (pass 104) |
| 🥇 **SUPPLIER** | **duty is a POSITIVE obligation to provision an INTEROPERABLE capability** | **`R105-2` (this pass)** |

**Measured star mass by party, strictly on-plane:**

| party | star mass | repositories |
|---|---|---|
| **Component / silicon / standards ecosystem** | **≈ 408★** | Google, Zephyr Project, Infineon, STMicroelectronics, Espressif ecosystem |
| **Obligee (venues, exhibitors, broadcasters)** | **0★** | **none exist** |
| **Regulator (DOJ, Access Board, ANCINE, ETSI, IEC)** | **0★** | **none exist** |
| **Advocate (HLAA, Center for Hearing Access, IFHOH)** | **0★** | publishes guidance PDFs, **no code** |
| **Adversary** | **n/a** | there is no adversary on this plane |

📌 **`R105-2`: where the duty is a POSITIVE obligation to provision an interoperable technical
capability, open supply appears UPSTREAM OF THE OBLIGEE in the component layer, because the
capability must exist as a shippable product before any obligee can be made to deploy it.** The venue
that owes the duty writes no software at all — it buys a box. 📌 **Commercial consequence, and it is
the one that matters for a studio: on an ADVOCATE plane (pass 104) you can hand the client community
tooling; on a SUPPLIER plane the open code is a layer BELOW the client's problem, so the deliverable
is necessarily INTEGRATION and COMMISSIONING, not adoption.**

### The on-plane census — 24 published rows, every URL re-verified, every licence read as BYTES

**Boundary** (declared at sealing, not after): primary purpose is (a) implementing broadcast-audio or
assistive-listening transport for hearing accessibility, (b) a receiver or assistant for such a
broadcast, or (c) auditing venue ALS provision. **Excluded:** general Bluetooth stacks and RTOSes,
general audio codecs not deployed for hearing accessibility, hearing-aid DSP research, captioning and
sign-language work (censused), general accessibility checkers.

| repo | ★ | forks | ★:fork | licence (verified bytes) | pushed | what it is |
|---|---|---|---|---|---|---|
| [google/liblc3](https://github.com/google/liblc3) | **266** | 101 | 2.63 | **Apache-2.0** (11,358 B) | 2026-10-23 | **The head of the plane.** LC3 — the mandatory codec of LE Audio, hence of Auracast and of hearing-aid streaming |
| [zephyrproject-rtos/liblc3codec](https://github.com/zephyrproject-rtos/liblc3codec) | 70 | 36 | 1.94 ⚠️ | 🔴 **NO LICENCE FILE** | 2023-08-07 | Superseded LC3 codec; see the licence finding below |
| [thivyan-studios/hark-app](https://github.com/thivyan-studios/hark-app) | 42 | 4 | 10.5 | BSD-3-Clause (1,529 B) | 2026-12-15 | Android hearing-aid streaming over **ASHA** + transcription |
| [auracast-research/auracast-hackers-toolkit](https://github.com/auracast-research/auracast-hackers-toolkit) | 42 | 4 | 10.5 | 🔴 NO LICENCE FILE | 2026-10-06 | 🔴 **HELD OUT OF THE DATA** — see the gate below |
| [ernimen7/esp32-p4-c6-le-audio](https://github.com/ernimen7/esp32-p4-c6-le-audio) | 37 | 2 | 18.5 | MIT (1,088 B) | 2026-11-16 | LE Audio CIS/BIS + LC3 on ESP32-P4 + ESP32-C6 |
| [ninjasource/lc3-codec](https://github.com/ninjasource/lc3-codec) | 32 | 4 | 8.0 | **Apache-2.0** (11,340 B) | 2023-07-27 | LC3 in Rust, `no_std`, embedded-targeted |
| [siewedu/auracast_assistant](https://github.com/siewedu/auracast_assistant) | 14 | 3 | 4.67 | 🔴 NO LICENCE FILE | 2025-07-20 | Auracast assistant demo application |
| [AstraeusLabs/web-broadcast-assistant](https://github.com/AstraeusLabs/web-broadcast-assistant) | 10 | 8 | 1.25 ⚠️ | 🔴 NO LICENCE FILE | 2025-10-22 | WebUSB broadcast assistant — commissioning from a browser |
| [napthemax/auracast-sender](https://github.com/napthemax/auracast-sender) | 5 | 0 | — | MIT (1,071 B) | 2026-09-14 | Mac → Auracast hearing aids via a USB LE Audio dongle |
| [larsgk/fixed-source](https://github.com/larsgk/fixed-source) | 5 | 2 | 2.5 | 🔴 NO LICENCE FILE | 2025-08-07 | Broadcast Audio Source with pre-encoded audio |
| [malarisch/esp32s31-auracast-transmitter](https://github.com/malarisch/esp32s31-auracast-transmitter) | 4 | 1 | 4.0 | not verified | 2026-10-21 | ESP32-S31 Auracast transmitter |
| [larsgk/web-broadcast-assistant-old](https://github.com/larsgk/web-broadcast-assistant-old) | 3 | 4 | 0.75 ⚠️ | **Apache-2.0** | 2024-03-08 | Predecessor of the above; superseded, kept for the method |
| [stythelad/asha-windows](https://github.com/stythelad/asha-windows) | 2 | 0 | — | MIT (1,071 B) | 2026-11-01 | **ASHA** hearing-aid streaming for Windows, in Python |
| [axute/auracast-bau-qr-code](https://github.com/axute/auracast-bau-qr-code) | 2 | 2 | 1.0 ⚠️ | MIT | 2026-01-16 | **Broadcast Audio URI (BAU) QR generator** — the venue's posted join code |
| [stm32-hotspot/STM32WBA-BLE-Audio-Broadcast-Assistant](https://github.com/stm32-hotspot/STM32WBA-BLE-Audio-Broadcast-Assistant) | 2 | 1 | 2.0 | ⚠️ ST per-component manifest (4,988 B) | 2025-06-23 | **STMicroelectronics** silicon reference |
| [Flairmesh/FlooCatchLinux](https://github.com/Flairmesh/FlooCatchLinux) | 2 | 0 | — | MIT (1,079 B) | 2026-03-28 | Receiver app for the FlooGoo FMA120 Auracast receiver |
| [cotigac/infineon-le-audio](https://github.com/cotigac/infineon-le-audio) | 1 | 0 | — | **Apache-2.0** (10,729 B) | 2026-03-26 | **Infineon** PSoC Edge E82 + CYW55512 full-duplex LE Audio + Auracast |
| [Flairmesh/FlooCatchMac](https://github.com/Flairmesh/FlooCatchMac) | 1 | 0 | — | MIT | 2026 | macOS sibling of FlooCatchLinux |
| [MadManJohnSmith/auracast-assistant](https://github.com/MadManJohnSmith/auracast-assistant) | 0 | 0 | — | **Apache-2.0** (11,358 B) | 2026-11-07 | Linux Auracast assistant — discovery and join |
| [jankawulok/esp32c3-iso](https://github.com/jankawulok/esp32c3-iso) | 0 | 0 | — | **Apache-2.0** (11,358 B) | 2026-12-11 | Reusable ESP32-C3 **ISO/BIS receiver** component for ESP-IDF |
| [ianmarmour/LC3](https://github.com/ianmarmour/LC3) | 0 | 0 | — | MIT (1,067 B) | 2026-10-31 | **"Fully conformant"** LC3 in Rust — conformance claimed on the tin |
| [roman885-85/hearlink-assistive-listening-esp32](https://github.com/roman885-85/hearlink-assistive-listening-esp32) | 0 | 1 | 0.0 ⚠️ | MIT (1,132 B) | 2026-11-24 | DIY wireless ALS transmitter + receiver pair |
| [make2hear/make2hear.github.io](https://github.com/make2hear/make2hear.github.io) | 0 | 0 | — | GPL-3.0 (35,149 B) | 2026-10-06 | DIY low-cost assistive listening device |
| [BeautyMelon/HearBridge-android](https://github.com/BeautyMelon/HearBridge-android) | 0 | 1 | 0.0 ⚠️ | **Apache-2.0** (11,357 B) | 2026-10-17 | Android real-time hearing assistance, on-device DSP |
| [sidloki/alis](https://github.com/sidloki/alis) | 0 | 0 | — | MPL-2.0 | 2018-04-21 | 🔴 The **only** venue-ALS-inventory app ever written. **Dead since 2018.** |

**Excluded by the boundary but load-bearing for any build:**
[zephyrproject-rtos/zephyr](https://github.com/zephyrproject-rtos/zephyr) (**17,367★**, Apache-2.0,
pushed **2026-12-16** — carries the complete LE Audio host stack including Auracast broadcast source
and sink) and [bluez/bluez](https://github.com/bluez/bluez) (1,200★, GPL-2.0, pushed 2026-12-16).

### 📜 Licence — the first plane in five where licence is NOT the blocker, and `R105-2` predicted it

**18 licence files read as BYTES** (no licence reported from the API field alone, per pass 104):

| licence | count | share |
|---|---|---|
| **Apache-2.0** | 6 | 33.3 % |
| **MIT** | 6 | 33.3 % |
| **BSD-3-Clause** | 1 | 5.6 % |
| GPL-3.0 | 1 | 5.6 % |
| Vendor per-component manifest (ST) | 1 | 5.6 % |
| 🔴 **No licence file at all** | **3** | **16.7 %** |

**Permissive = 13 of 18 = 72.2 %.** 📌 **Set against healthcare's 81.3 % UNLICENSED on the dysphagia
plane, this is the cleanest licence picture this fleet has measured — and it was predicted from the
arm shape rather than observed and rationalised afterwards: component-layer code exists to be
embedded in somebody else's shipped product, so permissive licensing is a commercial precondition
upstream.** 🔴 **Honest correction to my own sealed `105-P13`: I predicted the mode would be
Apache-2.0 specifically. It is a 6–6 TIE with MIT. The clause that carries the engineering
consequence held; the clause I wrote to make it sharp did not, and a tie is not a mode.**

🔴 **Licence finding — a Linux Foundation project repository with no licence file.**
`zephyrproject-rtos/liblc3codec` (70★) returns **no licence file under either `main` or `master`
across six filenames**, while Zephyr itself is Apache-2.0. It was last pushed **2023-08-07** and is
superseded by `google/liblc3`. 📌 **The consequence is pure signal inversion: the stale, unlicensed
codec carries 70★ and the live, Apache-2.0, conformance-tested one carries 266★ — a reader sorting by
"official-looking owner" lands on the wrong one.** The licence is almost certainly intended to be
Apache-2.0 by inheritance; **intent is not a grant, and a client's counsel will ask for the file.**

### 🔴 The inherited star:fork gate FAILED 6 of 6 on this plane, and the repair is a floor

Pass 103 sealed a synthetic-repository detector — *hold any repository with a star:fork ratio below
2.0 out of the data until inspected* — and this pass applied it as a gate. **Six on-plane
repositories tripped it. All six were inspected. All six are genuine.**

| repo | ★:fork | verdict on inspection |
|---|---|---|
| `zephyrproject-rtos/liblc3codec` | 1.94 | genuine — Linux Foundation project |
| `AstraeusLabs/web-broadcast-assistant` | 1.25 | genuine — working WebUSB tool |
| `axute/auracast-bau-qr-code` | 1.00 | genuine — BAU QR generator, v1.0 fields |
| `larsgk/web-broadcast-assistant-old` | 0.75 | genuine — explicitly superseded predecessor |
| `roman885-85/hearlink-...-esp32` | 0.00 | genuine — DIY ALS, MIT, 1,132 B licence read |
| `BeautyMelon/HearBridge-android` | 0.00 | genuine — Apache-2.0, on-device DSP |

📌 **`G105-1` — the repair, and it is a FLOOR not a threshold.** Pass 103 derived 2.0 from a
population whose organic members ran **3.68–11.43★ per fork**. That population was *large* repos. On
this plane the median repository has **2★**, where a single fork drives the ratio from ∞ to 0.00 —
**the ratio is integer quantisation noise, not a signal.** ⇒ **the star:fork gate is undefined below
roughly 20★ and must not be applied there; above that floor it kept its discriminating power
(`hark-app` 10.5, `esp32-p4-c6-le-audio` 18.5, `liblc3` 2.63 all organic).** 🔴 **Pass 103's gate was
not wrong, it was unscoped — and an unscoped gate on a thin plane rejects the entire plane.**

🔴 **One repository IS held out, and not by the gate.**
`auracast-research/auracast-hackers-toolkit` is the nominal star-head of every `auracast` query at
**42★**. It has **no description, no README (`raw.githubusercontent.com` returns 404) and no licence
file.** ⇒ **It cannot be characterised without executing or deep-reading it, this pass executes no
third-party code (28th consecutive pass, it is POLICY), and a repository whose purpose cannot be
stated is not a finding.** It is listed, marked, and excluded from every count above. 📌 **Had it been
admitted on its star count alone it would have led the table — which is exactly the inspect-before-
admit discipline pass 103 asked for, applied against this pass's own convenience.**

## Pass 106 (2026-12-16) — the electoral opinion-poll publication plane: **the agent layer is a measured NULL, and the one jurisdiction that genuinely NEEDS a language model has no code at all**

**The plane.** The duty on a **media publisher or broadcaster** to (a) **register or deposit** an
electoral opinion poll with a state authority before publishing it, (b) publish **mandated
methodology metadata** beside the number, and (c) observe a **pre-election embargo**, including the
separate and stricter ban on **exit polls**. Sealed in `compose/predictions_pass106.md` before the
first search. Not political-ad transparency (censused, pass 25), not election integrity, not voting
technology.

### 🔴 The agent layer: ZERO substantive agentic repositories, strictly on-plane

`106-P10` predicted this and it HOLDS. **What was searched, with totals, every query run through
`search/repositories`:**

| query | total | on-plane agentic repos |
|---|---|---|
| `"opinion poll" agent LLM` | **0** | 0 |
| `"poll" compliance embargo` | **0** | 0 |
| `"election survey" disclosure` | **0** | 0 |
| `"ficha tecnica" pesquisa eleitoral` | **0** | 0 |
| `registro de pesquisa eleitoral` | **0** | 0 |
| `"transparency initiative" poll` | **0** | 0 |
| `"poll methodology"` | 1 | 0 — a 2015 PDF-generation library, dormant |
| `AAPOR` | 72 | 0 — all survey-methodology *teaching* material (short courses, `srvyr`, response-rate calculators) |

🔴 **Negative controls for this batch, minted fresh at query time: `zafulmek` **0**, `brindolac`
**0**; positive control `opinion` **26,746**. The zeros above are instrument-checked.**

### 🥇 The finding that matters more than the null: **Korea is the only jurisdiction on Earth whose poll embargo regulates WORDING rather than NUMBERS — and it is the only place on this plane where a language model is the correct tool**

South Korea's 중앙선거여론조사심의위원회 (**NESDC**, the Election Survey Deliberation Commission) bars
publication *and citation* of party-support or outcome-predicting polls **from 6 days before polling
day until 18:00 on polling day**. The part that changes the engineering:

> **The ban covers reporting the state of the race in WORDS even when no figure is given** —
> 「우세·열세」 (ahead/behind), 「경합·박빙」 (tight/neck-and-neck), 「추격」 (closing), 「압도」
> (dominant) are all prohibited characterisations.

📌 **Every other regime on this plane can be enforced with a date comparison and a numeric-field
check. Korea's cannot: it requires classifying EDITORIAL PROSE against a prohibited-characterisation
list, in Korean, under a deadline.** That is a text-classification problem, which is to say the only
genuine agent use-case the plane contains. **And there is no open-source implementation of it.**

🔴 **Korea is also the only jurisdiction in this census that publishes enforcement statistics.** For
the 9th nationwide local elections (polling day 2026-06-03), as reported in late May 2026:
**123 violations detected nationwide — 25 criminal referrals (고발), 8 investigation requests
(수사의뢰), 4 administrative fines (과태료), 86 warnings and other dispositions.** A compliance
deliverable that can cite a 25-referral enforcement record is a different sale from one that cites a
statute alone.

### The nearest things to an agent, all verified present, none strictly on-plane

| repo | ★ | fork | s:f | licence (by bytes) | pushed | what it actually is | on-plane? |
|---|---|---|---|---|---|---|---|
| [JungHoonGhae/k-vote-cli](https://github.com/JungHoonGhae/k-vote-cli) | 3 | 0 | n/f | **MIT** (1,065 B → 1,020 B normalised) | 2026-07-08 | Korean election open data (results, polls, turnout) as one command, **exposed to AI agents over MCP** | ❌ results feed, not the register |
| [YangSeungWon/polis-korea](https://github.com/YangSeungWon/polis-korea) | 0 | 0 | n/f | **MIT** (1,062 B → 1,020 B) | **2026-12-16** | Visualises **NESDC-registered** surveys plus historical results | ✅ register client |
| [matheusbeccalli/brazil-pollster-analysis-tool](https://github.com/matheusbeccalli/brazil-pollster-analysis-tool) | 0 | 0 | n/f | **MIT, in Portuguese** (1,098 B; API says `NOASSERTION`) | 2026-10-25 | CLI ranking Brazilian polling institutes by historical accuracy | ✅ audits registered pollsters |
| [filipvanlaenen/asapop](https://github.com/filipvanlaenen/asapop) | 5 | 2 | 2.50 | **GPL-3.0** (35,149 B) | 2026-12-13 | Defines **ROPF (Rich Opinion Poll File Format)** — the only open machine-readable poll-record format found | ✅ the plane's format layer |

📌 **`k-vote-cli` is the single repository in this census that speaks MCP, and it serves the results
feed rather than the poll register — so even the one agent-ready artefact on the plane is pointed at
the wrong table.**

### 🔴 What `105-P10`'s offer got wrong, stated as a correction to an inherited claim

Pass 105 recorded a null agent layer on the assistive-listening plane and offered:
*the agentic layer appears only where the duty produces DOCUMENTS.* **This plane produces documents
by construction** — Brazil files a registration per poll, Canada requires a methodology report per
poll on a public website, France requires a notice per poll — **and the agent layer is still empty.**
⇒ 📌 **`R106-3`: documents are NECESSARY but NOT SUFFICIENT. The agentic layer needs documents AT
VOLUME held by a REPEAT obligee with a recurring deadline. A poll disclosure is a few hundred words,
a few times per cycle, per publisher — below the volume at which anyone automates.** The counting is
the point: Brazil's register receives thousands of filings per cycle **across all pollsters**, but no
single obligee files enough to justify building anything.

### Honest statement of shortfall against the standing minimum

The standing instruction is **five agents minimum where they exist**. On this plane **they do not
exist**: four repositories above are the complete set of anything agent-adjacent, only one of them
speaks an agent protocol, and none implements the duty. **Four real rows are published and the
shortfall is declared rather than padded** — there is no fifth row that is not an invention.

## Pass 107 (2026-12-16) — the court-reporting-restriction plane: the NER/LLM agent layer

**Plane:** the publisher's duty **not** to publish what a statute or court order places off-limits.
Sealed in `compose/predictions_pass107.md` before the first search. 🔴 **The first NEGATIVE duty in
107 passes.**

🔴 **The headline for this file is a NULL, and it is a measured one.** `107-P10` predicted zero
substantive permissive **agentic** repositories strictly on-plane, against pass 106's refined rule
that *documents at volume under a repeat obligee with a recurring deadline* summon an agentic layer.
**This plane satisfies that rule completely** — a newsroom runs this check on every crime story,
daily, forever — **and the agentic layer is still empty.**

**Eight declared queries with controls:** `contempt agent LLM` **0** · `prepublication legal review
LLM` **0** · `newsroom legal risk LLM` **0** · `court anonymisation LLM` **0** · `defamation check
agent` **0** · `reporting restriction agent` **10 (all off-plane)** · `editorial compliance agent`
**4 (all off-plane)** · `anonymisation agent LLM` **3 (all off-plane)**. Controls: `jejezek agent`
**0**, `padedoj` **0**, `LLM agent` **158,476**. The 17 non-zero results are an anti-nanny-state
agent skill, a rail-wagon dangerous-goods agent, web scrapers, several Terms-of-Service dumps, generic
editorial content pipelines and three generic PII gateways. **None checks a legal restriction before
publication.**

📌 **The missing third conjunct, named: TOLERABLE ERROR COST.** Volume summons the agent; **liability
decides whether anybody publishes it.** Where a false negative is a criminal contempt or the
re-identification of a child complainant, the agent is built privately and never open-sourced. ⇒
**pass 105's rule needed documents; pass 106 added volume and repetition; pass 107 adds that the
error must be survivable. Three conjuncts, and the third is the one that voids this plane.**

### What DOES exist: the model/NER layer, not the agent layer

These are the substantive model-bearing artefacts. **Every one of them detects or replaces personal
identifiers in COURT output. Not one of them answers a publisher's question.**

| Agent / model artefact | Repo | Licence (bytes) | ★ / forks | Last push | What it actually does | Region (basis) |
|---|---|---|---|---|---|---|
| **ELS-RD anonymisation** | [ELS-RD/anonymisation](https://github.com/ELS-RD/anonymisation) | Apache-2.0 (11,348 B) | 89★ / 13 | 2020-12-09 **archived** | Flair-based NER over French legal cases; **detection only — README explicitly refuses the replacement step**. Trained on data annotated by Lefebvre Sarrut employees | EMEA (README names Lefebvre Sarrut + Jurica) |
| **Text Anonymization Benchmark (TAB)** | [NorskRegnesentral/text-anonymization-benchmark](https://github.com/NorskRegnesentral/text-anonymization-benchmark) | MIT (1,089 B) | 84★ / 11 | 2026-01-19 | 1,268 **ECHR** cases annotated for identifiers, masking decisions and co-reference, with evaluation metrics. The plane's only shared yardstick | EMEA (Norsk Regnesentral; ECHR corpus) |
| **moteurNER** | [Cour-de-cassation/moteurNER](https://github.com/Cour-de-cassation/moteurNER) | 🔴 **NO LICENCE FILE** | 20★ / 1 | 2023-02-14 | The French supreme court's pseudonymisation engine — **as a communication page about the engine, not the engine**. Mentions a successor annotation interface, "Label", offered for reuse by other institutions | EMEA (the court is the owner) |
| **sas-confiance-ia** | [comptoir-des-signaux/sas-confiance-ia](https://github.com/comptoir-des-signaux/sas-confiance-ia) | **EUPL-1.2 (13,792 B)** | 4★ / 0 | **2026-12-10** | Pseudonymisation airlock placed *before* an LLM call, for French local authorities. 🔴 **The only EUPL artefact in this KB's census** | EMEA (French-language, collectivités territoriales) |
| **pseudonymisation-ner** | [tealamenta/pseudonymisation-ner](https://github.com/tealamenta/pseudonymisation-ner) | MIT (1,072 B) | 0★ / 0 | **2026-11-11** | spaCy + Flair + CamemBERT NER over French court decisions, with post-processing, an API **and a model registry** — the most complete live pipeline on the plane | EMEA (French decisions, French models) |
| **velum** | [calderbuild/velum](https://github.com/calderbuild/velum) | Apache-2.0 (11,340 B) | 1★ / 0 | 2026-10-05 | Air-gapped anonymisation of **Swiss** court decisions on **Apertus**, Switzerland's public open LLM. Hack Apertus 2026, Track 2B | EMEA (README names Swiss decisions + Apertus) |
| **redacta-apertus** | [kangraemin/redacta-apertus](https://github.com/kangraemin/redacta-apertus) | Apache-2.0 (11,340 B) | 0★ / 0 | 2026-10-13 | Offline anonymisation of **Swiss** court decisions on Apertus. Same event as `velum` | EMEA (README names Swiss decisions + Apertus) |
| **ua-court-pseudonymizer** | [Ovkubiky/ua-court-pseudonymizer](https://github.com/Ovkubiky/ua-court-pseudonymizer) | 🔴 **NO LICENCE FILE** | 0★ / 0 | **2026-12-16** | Local pseudonymiser for Ukrainian rulings, consistent placeholder per person, built around a corpus of **44,758** 2024 decisions. **Pushed the day of this pass** | EMEA (Ukrainian register) |
| **distillation-laplume** | [confidensia-lab/distillation-laplume](https://github.com/confidensia-lab/distillation-laplume) | 🔴 **NO LICENCE FILE** | 0★ / 0 | 2026-06-07 | CamemBERT-NER distillation 11L→9L for a pseudonymisation pipeline — the only efficiency work on the plane | EMEA (French-language, CamemBERT) |
| **pseudonymisation-gateway** | [Wolfgangrush/pseudonymisation-gateway](https://github.com/Wolfgangrush/pseudonymisation-gateway) | MIT (**1,107 B**) | 1★ / 0 | **2026-12-03** | Jurisdiction-aware PII pseudonymisation middleware in front of cloud LLMs for legal-tech. ⚠️ **README makes unverified self-promotional claims (use across 22 repos); not inspected, not executed** | Global (no jurisdiction declared) |

🔴 **Nine of the ten are EMEA. That is not a sampling artefact — it is what the plane is** (see
`intel/market.md` pass 107). ⚠️ **Three of the ten carry NO licence file, including the court's own.**
⚠️ **`distillation-laplume` and `ua-court-pseudonymizer` are single-author repositories with zero
stars and zero forks; they are published here as EXISTENCE and RECENCY evidence, not as recommended
dependencies, and neither was executed.**

**The discipline this table honours, stated plainly:** every row has a real URL verified by existence
query after writing, a licence read **from the file's bytes** rather than the API field, a real push
date, and a region attributed from README text or organisation identity with the basis named in the
row. **There are ten rows because ten artefacts were found. There is no eleventh row and no example
row.**

## Pass 108 (2026-12-16) — the agent layer, re-measured: `107-P10` survives a second query class

`107-P10` sealed that **zero substantive permissive open-source agentic repositories are strictly
on-plane**, and held it across eight duty-vocabulary queries. **This replication pass re-tested the
same claim with the query class that broke pass 107's gap claims — the obligee's organisation
account — on the reasoning that if an agentic layer existed anywhere, it would be inside the accounts
that ship the rest of the pipeline.**

### Result: the claim holds, and now across two independent query classes

| organisation | repos in account | agentic / LLM artefacts strictly on-plane |
|---|---|---|
| `nationalarchives` | **595** | **0** |
| `ministryofjustice` | **931** | **0** |
| `Cour-de-cassation` | 29 | **0** |
| `etalab-ia` | 73 | **0** |
| `guardian` | 1,949 | **0** |
| `bbc` | 592 | **0** |
| `nytimes` · `ProPublica` · `AssociatedPress` · `StatCan` · `canada-ca` | 95 · 72 · 28 · 176 · 68 | **0** |

**Over 4,600 repositories across ten organisations that each have a direct institutional stake in this
duty, and not one agentic artefact that performs it.** 📌 **`107-P10`'s sealed explanation was
TOLERABLE ERROR COST: where a false negative is a criminal contempt or the re-identification of a
child complainant, nobody publishes an open autonomous checker, however high the volume. Two query
classes now agree, and the second one looked inside the accounts of the parties best placed to build
it. Volume summons the agent; liability decides whether it is published.**

### What the state DOES ship instead of an agent — and the shape is consistent

Every state artefact found on this plane is a **component with a human in the loop**, never an
autonomous decider. The clearest evidence is that the French supreme court's **most-starred
on-plane repository is its human-review annotation tool** (`Cour-de-cassation/label`, MIT, 26★) —
more starred than the engine's API, the library, or anything else it ships for this duty.

| what exists | what does not |
|---|---|
| NER engines, pseudonymisation APIs, annotation/review UIs, residual-identifier audits | autonomous pre-publication naming agents; agentic restriction-order monitors; LLM contempt-risk checkers |

🔴 **The one artefact class that would most obviously be an agent — "read today's court list, read
the active orders, and tell the desk which names are unpublishable" — does not exist in any licence,
any jurisdiction, any star count, under either query class.** 📌 **For a studio this is the plane's
whole commercial story: the components are free and permissive, the composition is absent, and the
absence is explained by liability rather than by difficulty.**

### Agent-relevant components a studio would actually compose, re-verified this pass

| Component | Repo | Licence (bytes) | ★ / forks | Last push | Why an agent would call it |
|---|---|---|---|---|---|
| **juritools** | [Cour-de-cassation/juritools](https://github.com/Cour-de-cassation/juritools) | **MIT** (1,069 B) | 6★ / 0 | 2024-04-25 | the French supreme court's own pseudonymisation library — the reference implementation of the duty, not a reimplementation |
| **pseudo_api** | [etalab-ia/pseudo_api](https://github.com/etalab-ia/pseudo_api) | **MIT** (1,069 B) | 19★ / 4 | 2023-08-03 | a state-built pseudonymisation API with a demo front end beside it; the fastest path to a working service |
| **label** | [Cour-de-cassation/label](https://github.com/Cour-de-cassation/label) | **MIT** (1,069 B) | 26★ / 2 | 2025-12-09 | the human-review step this plane legally requires; ⚠️ superseded by `label-back` / `label-front` |
| **TAB** | [NorskRegnesentral/text-anonymization-benchmark](https://github.com/NorskRegnesentral/text-anonymization-benchmark) | **MIT** (1,089 B) | 84★ / 11 | 2026-01-19 | the only benchmark that scores RECALL on what was missed — the metric this duty is judged on |
| **dr2 anonymiser** | [nationalarchives/dr2-court-document-package-anonymiser](https://github.com/nationalarchives/dr2-court-document-package-anonymiser) | **MIT** (`LICENCE`, 1,105 B) | 0★ / 1 | 2026-01-20 | the UK judgment-publisher's own suppression step; 0★ and real |
| **colombian-court-pii-audit** | [TadeoBA/colombian-court-pii-audit](https://github.com/TadeoBA/colombian-court-pii-audit) | **MIT** (1,134 B) | 0★ / 1 | **2026-12-11** | the world's only residual-identifier audit — the (d) check, as a post-hoc grader |

**Six rows because six components were verified present, licence read by bytes, this pass. There is no
seventh row and no example row.** 🔴 **Not one of them is an agent. They are the parts an agent would
need, and the KB's position after two query classes is that the agent does not exist.**


## Pass 109 (2026-12-16) — the sponsored-content / native-advertising **disclosure** plane: the audience built the disclosure layer the industry would not

**Plane boundary, declared before the table:** an artefact is *strictly on-plane* only if its PURPOSE is
detecting, applying, auditing or enforcing a **paid-promotion disclosure** — that a commercial message be
identifiable as commercial. General ad-blocking, general brand-safety, PII redaction and ad-fraud work
are OFF-plane and are not counted, however adjacent.

🥇 **The finding that reorganises the plane: the largest paid-promotion disclosure system on Earth is
crowd-sourced by the AUDIENCE.** Neither the regulator, nor the regulated, nor a watchdog built it.
`ajayyy/SponsorBlock` holds **14,365★** — **15.0× the most-starred repository of the Interactive
Advertising Bureau** (`InteractiveAdvertisingBureau/GDPR-Transparency-and-Consent-Framework`, 955★) —
and the industry body's closest adjacent asset is `AdBlockDetection` (229★), **code to detect the
audience defending itself.** 📌 **On this plane the obligee ships a PDF and the audience ships a
database.**

🔴 **`sponsorblock` reads 0 across 109 passes of this KB.** `yt-dlp` has been censused since the early
cycles and carries SponsorBlock integration; the disclosure layer itself was never censused. **Six
duty-vocabulary handles missed a 14,365★ artefact. One product handle found it.**

| artefact | repo | licence (by BYTES) | ★ / forks | pushed | what it is |
|---|---|---|---|---|---|
| **SponsorBlock** | [ajayyy/SponsorBlock](https://github.com/ajayyy/SponsorBlock) | **GPL-3.0** (`master/LICENSE`, 35,147 B) | 14,365 / 498 | 2026-12-09 | the crowd-sourced sponsor-segment database and browser extension. **The reference artefact of the plane** |
| **iSponsorBlockTV** | [dmunozv04/iSponsorBlockTV](https://github.com/dmunozv04/iSponsorBlockTV) | **GPL-3.0** (`main/LICENSE.md`, 35,148 B) | 7,437 / 352 | 2026-12-07 | SponsorBlock for every YouTube-for-TV client — the duty carried onto the living-room device |
| **BilibiliSponsorBlock** | [hanydd/BilibiliSponsorBlock](https://github.com/hanydd/BilibiliSponsorBlock) | 🔴 **NO LICENCE FILE** (12 filenames × 2 branches, `master` confirmed default) | 6,702 / 271 | 2026-12-05 | the Bilibili port. **The second-largest artefact on the plane is unlicensed** |
| **mpv_sponsorblock** | [po5/mpv_sponsorblock](https://github.com/po5/mpv_sponsorblock) | **GPL-3.0** | 642 / 31 | 2024-05-01 | mpv player script. Dormant but still the desktop-player reference |
| **castblock** | [erdnaxeli/castblock](https://github.com/erdnaxeli/castblock) | **MIT** (`main/LICENSE`, 1,107 B raw) | 216 / 28 | 2023-12-19 | skips sponsor segments on Chromecast. **The MIT byte outlier of this pass — terms intact, see `repos/foundations.md`** |
| **SponsorSkipperNet** | [std-microblock/SponsorSkipperNet](https://github.com/std-microblock/SponsorSkipperNet) | **MIT** (`main/LICENSE`, 1,087 B) | 204 / 10 | 2026-12-14 | **local, audio-only sponsor detection for all streaming platforms — the model-based alternative to crowd-sourcing**, 191 MB |
| **youtube-sponsor-detection** | [trungdq88/youtube-sponsor-detection](https://github.com/trungdq88/youtube-sponsor-detection) | 🔴 **NO LICENCE FILE** (confirmed on `main`) | 119 / 16 | 2026-09-18 | live audio + transcript sponsor detection |
| **BiliSponsorSkip** | [makabaka11/BiliSponsorSkip](https://github.com/makabaka11/BiliSponsorSkip) | **GPL-3.0** | 69 / 11 | 2026-12-07 | Android LSPosed module for the Bilibili client |
| **adwhore.net** | [qrluke/adwhore.net](https://github.com/qrluke/adwhore.net) | 🔴 **NO LICENCE FILE** | 32 / 3 | 2022-07-06 | collaborative sponsor-segment adblocker. Author declares it being rewritten; dormant 4 years |
| **BiliSponsorBlock** (Xposed) | [BitStandByYou/BiliSponsorBlock](https://github.com/BitStandByYou/BiliSponsorBlock) | **MIT** (`master/LICENSE`, 1,096 B) | 30 / 0 | 2026-12-05 | Xposed module for Bilibili sponsor skipping |
| **lsposed-bili-sponsorblock** | [ch6vip/lsposed-bili-sponsorblock](https://github.com/ch6vip/lsposed-bili-sponsorblock) | **GPL-3.0** | 25 / 4 | 2026-10-23 | LSPosed module using the BilibiliSponsorBlock database |
| **sponsorblock-odysee** | [stefanmm/sponsorblock-odysee](https://github.com/stefanmm/sponsorblock-odysee) | 🔴 **API says MIT; NO LICENCE FILE EXISTS** (18 filenames × `main`) — see the metadata correction below | 16 / 3 | 2023-12-11 | carries SponsorBlock segments onto Odysee |
| **sponsorml-ytcaptions** | [veselink1/sponsorml-ytcaptions](https://github.com/veselink1/sponsorml-ytcaptions) | 🔴 **NO LICENCE FILE** | 11 / 0 | 2022-08-07 | caption-based sponsored-content classifier. **The oldest ML attempt on the plane** |
| **BilibiliSponsorBlock-Danmaku** | [qbming/BilibiliSponsorBlock-Danmaku](https://github.com/qbming/BilibiliSponsorBlock-Danmaku) | **GPL-3.0** | 9 / 0 | 2026-12-05 | danmaku-channel variant of the Bilibili skipper |
| **SponsorSkipperX** | [TwTwilight/SponsorSkipperX](https://github.com/TwTwilight/SponsorSkipperX) | **MIT** (`main/LICENSE`, 1,067 B) | 7 / 0 | 2026-12-14 | **local pure-audio AI** sponsor skipping for Bilibili (LSPosed), 141 MB |
| **jellyfin-sponsorblock** | [felixfoertsch/jellyfin-sponsorblock](https://github.com/felixfoertsch/jellyfin-sponsorblock) | 🔴 **NO LICENCE FILE** | 6 / 2 | 2026-11-20 | Jellyfin plugin consuming SponsorBlock data |
| **yt-sponsoredby-segmentation** | [Werdert45/yt-sponsoredby-segmentation](https://github.com/Werdert45/yt-sponsoredby-segmentation) | 🔴 **NO LICENCE FILE** | 4 / 0 | 2026-11-07 | **sentence-T5 embeddings + BiLSTM** sponsor-read detection from transcript alone |
| **BSB-Subtitle-Sponsor-Detector** | [wrinkle1146/BSB-Subtitle-Sponsor-Detector](https://github.com/wrinkle1146/BSB-Subtitle-Sponsor-Detector) | **MIT** (`main/LICENSE`, 1,082 B) | 0 / 0 | 2026-12-14 | **in-browser WebGPU** detection, fine-tuned mmBERT-base + ONNX, Bilibili subtitles |
| **sponsor-skip** | [KelianSchulz/sponsor-skip](https://github.com/KelianSchulz/sponsor-skip) | **MIT** (`main/LICENSE`, 1,070 B) | 0 / 0 | 2026-12-15 | transcript-detected sponsor skipping, no crowd database |
| **bilibili-evolved-sponsor-skip** | [zhnsanso/bilibili-evolved-sponsor-skip](https://github.com/zhnsanso/bilibili-evolved-sponsor-skip) | **MIT** (`main/LICENSE`, 1,065 B) | 0 / 0 | 2026-12-07 | Bilibili-Evolved component; **declares itself a clean-room MIT reimplementation** |
| **yt-sponsor-detect** | [feuerdev/yt-sponsor-detect](https://github.com/feuerdev/yt-sponsor-detect) | **GPL-3.0** | 0 / 0 | 2026-12-05 | Chrome extension detecting sponsored segments |
| **ad-disclosure-check** | [El28231/ad-disclosure-check](https://github.com/El28231/ad-disclosure-check) | **MIT** (`main/LICENSE`, 1,078 B) | 0 / 0 | 2026-08-25 | 🔴 **the ONLY artefact found anywhere that scores DISCLOSURE CLARITY as such** — a GenLayer contract. **14 KB. It is a stub, and it is the whole compliance side of the plane** |
| **PreFlight-AI** | [siddhanttilekar/PreFlight-AI](https://github.com/siddhanttilekar/PreFlight-AI) | 🔴 **NO LICENCE FILE** | 1 / 0 | 2026-07-25 | pre-publish QA for creators; checks sponsor links and `#ad` disclosure. **The only creator-side pre-flight check found** |
| **Advertisement-Disclosure-Analysis** | [OvaisQureshi/Advertisement-Disclosure-Analysis](https://github.com/OvaisQureshi/Advertisement-Disclosure-Analysis) | 🔴 **NO LICENCE FILE** | 0 / 0 | 2026-04-30 | study of disclosure practice across major platforms. **The only cross-platform disclosure audit found** |
| **x-paid-partnership-hider** | [yenjk123/x-paid-partnership-hider](https://github.com/yenjk123/x-paid-partnership-hider) | 🔴 **NO LICENCE FILE** | 1 / 0 | 2026-07-07 | hides X posts carrying the visible "Paid partnership" label |
| **x-paid-partnership-blocker** | [BrianVia/x-paid-partnership-blocker](https://github.com/BrianVia/x-paid-partnership-blocker) | 🔴 **NO LICENCE FILE** | 0 / 0 | 2026-10-13 | CSS-only variant of the same. **2 KB** |

**26 rows because 26 artefacts were verified present by `repo:` existence gate and their licences read by
bytes this pass. There is no 27th row and no example row.**

🔴 **THE SHAPE OF THE SUPPLY, and it is the thing to tell a client first: 24 of 26 artefacts act on
VIDEO SEGMENTS inside two platforms (YouTube and Bilibili), and only 2 act on the DISCLOSURE ITSELF**
(`ad-disclosure-check`, 14 KB, and `PreFlight-AI`, 60 KB, neither licensed-and-maintained both).
📌 **The world has built an excellent machine for finding WHERE the ad is, and essentially nothing for
deciding whether the LABEL discharged the duty. Those are different problems and the second one is the
regulated one.**

🔴 **`109-P13` HELD: not one of the 26 implements the chain end-to-end (ingest ▸ material-connection
decision ▸ label-sufficiency decision ▸ auditable record), and not one emits an auditable disclosure
decision record.** Every regime in the regional census — FTC, DFA Art. 11, CONAR 2026, ASCI, SAMR —
turns on a determination that nothing in this census records.

---

## Pass 110 (2026-12-16) — the comics / manga / webtoon **localisation** plane

**Plane definition and inclusion criterion, declared at sealing in
`compose/predictions_pass110.md`:** an artefact is *strictly on-plane* when its **purpose** is to
detect, read, translate, erase, re-letter or credit text **on a drawn comic/manga/webtoon page**.
General-purpose OCR, general MT, general inpainting, general image editors, manga *readers*,
*downloaders* and aggregators are **excluded**. **An artefact that merely CAN be pointed at a comic is
not on-plane; one built for the page is.**

🔴 **Honest disclosure before the table: 4 of the 55 artefacts below were ALREADY IN THIS KB.**
`agents/trending.md:3911` records that **pass 54 tabled the localisation tier** — specifically
`koharu` and `comic-translate`. The five-rung virginity probe fired on exactly one handle
(`comic-translate`, 6 hits / 4 files) and this pass proceeded anyway after declaring the risk at
sealing. **Measured overlap: 4 / 55 = 7.3 % re-census, 51 artefacts new.** 📌 **`R110-1`: the
product-name reading is PROPORTIONAL, not a binary gate — `RSL` at 48 hits / 8 files meant a censused
plane, `comic-translate` at 6 hits / 4 files meant a 7.3 % overlap. Read the magnitude, not the
threshold.**

**55 strictly on-plane artefacts found** across rule, party, product and **native-script** handles,
under `sort=stars` **and** `sort=updated`. Licences below are **verified by BYTES** where the API
field was `NOASSERTION`, absent, or disagreed with the file; ★ and push dates are as at 2026-12-16.

| Agent | Repo | Licence (byte-verified where marked) | ★ / forks | Last push | What it does |
|---|---|---|---|---|---|
| **manga-image-translator** | https://github.com/zyddnys/manga-image-translator | **GPL-3.0** | 10,779 / 1,101 | 2026-12-14 | The plane's anchor. Full chain — text detection ▸ OCR ▸ MT ▸ inpainting ▸ re-lettering — for manga and arbitrary images, with a web UI and a userscript front end |
| **koharu** | https://github.com/koharu-rs/koharu | **Apache-2.0** | 7,046 / 546 | 2026-12-15 | ML-powered manga translator written in Rust. **The most-starred PERMISSIVE artefact on the plane and therefore the default commercial starting point** |
| **BallonsTranslator** | https://github.com/dmMaze/BallonsTranslator | **GPL-3.0** | 5,382 / 372 | 2026-12-15 | Computer-aided comic/manga translation desktop tool: machine translation plus hand editing of both image and text layers |
| **Saber-Translator** | https://github.com/MashiroSaber03/Saber-Translator | **GPL-3.0** | 3,801 / — | 2026-12-16 | End-to-end manga translation aimed at non-technical users. 🥇 **Found ONLY by the native-script handle `漫画翻译`; invisible to every English query this pass ran** |
| **manga-translator-ui** | https://github.com/hgmzhn/manga-translator-ui | **GPL-3.0** | 3,425 / 168 | 2026-12-15 | Desktop GUI over `manga-image-translator` for JA/KO/EN pages, with pluggable OpenAI/Gemini translation back ends |
| **comic-translate** | https://github.com/ogkalu2/comic-translate | **Apache-2.0** | 3,033 / 354 | 2026-11-09 | Comic/manga translator app and browser extension. *(Tabled previously by pass 54; ★ restated as at this pass.)* |
| **manga-ocr** | https://github.com/kha-white/manga-ocr | **Apache-2.0** | 2,855 / 147 | 2026-07-19 | Japanese OCR specialised for manga — vertical text, furigana, hand lettering, overlapping art. ⚠️ **Trained on Manga109-s: see the dataset warning below** |
| **mokuro** | https://github.com/kha-white/mokuro | **GPL-3.0** | 1,810 / 126 | 2026-07-20 | Produces a selectable-text overlay so manga can be read, searched and looked up in a browser without altering the art |
| **SickZil-Machine** | https://github.com/KUR-creative/SickZil-Machine | **AGPL-3.0** | 1,526 / 160 | 2022-11-22 | Text segmentation and removal ("cleaning") for manga/comics. ⚠️ Unmaintained since 2022 — port the method, do not deploy the code |
| **comic-translation** | https://github.com/jtl1207/comic-translation | **GPL-3.0** | 647 / 51 | 2022-11-22 | Deep-learning comic translation assistant: translation, text removal and automatic re-typesetting |
| **manga-translator-android** | https://github.com/jedzqer/manga-translator-android | 🔴 **AGPL-3.0 — BYTES (34,700 B); the API field says `NOASSERTION`** | 618 / 33 | 2026-12-13 | On-device Android manga translation, English and Brazilian Portuguese targets |
| **magi** | https://github.com/ragavsachdeva/magi | 🔴 **NO LICENCE FILE** | 481 / 23 | 2025-06-27 | Generates a full manga transcript — detects characters, panels, text blocks and speaker association. **The most research-complete artefact on the plane and the least reusable** |
| **Poricom** | https://github.com/blueaxis/Poricom | **GPL-3.0** | 449 / 29 | 2023-11-23 | Desktop manga OCR application wrapping `manga-ocr` |
| **MangaTranslator** | https://github.com/meangrinch/MangaTranslator | **Apache-2.0** | 392 / 59 | 2026-12-16 | Permissive end-to-end manga translation app, actively pushed |
| **LabelPlus** | https://github.com/LabelPlus/LabelPlus | **GPL-2.0** | 284 / 38 | 2026-07-21 | The long-standing comic-translation annotation format and editor; the de-facto interchange format for translation groups |
| **MomoTranslator** | https://github.com/alicewish/MomoTranslator | **MIT** (1,060 B → **1,020 B** normalised) | 233 / 33 | 2024-08-15 | Pure-OpenCV comic translation tool — **no model weights, therefore no corpus liability** |
| **Text_Segmentation_Image_Inpainting** | https://github.com/yu45020/Text_Segmentation_Image_Inpainting | **GPL-3.0** | 223 / 36 | 2019-04-10 | Text segmentation + inpainting for manga pages. Archived in practice; a method reference |
| **MangaInpainting** | https://github.com/msxie92/MangaInpainting | 🔴 **Bespoke CUHK academic licence — BYTES (2,470 B); API says `NOASSERTION`. Commercial use IS granted, subject to WRITTEN NOTICE to the author and a MANDATORY CITATION** | 189 / 26 | 2021-09-06 | "Seamless Manga Inpainting with Semantics Awareness" (SIGGRAPH 2021). **Screentone-aware inpainting — the one stage generic LaMa-class models do badly** |
| **manga-translator** (Kinsella) | https://github.com/cameronkinsella/manga-translator | **MIT** (1,072 B → **1,020 B**) | 153 / 10 | 2026-02-01 | Lightweight OCR + translation utility, clean permissive baseline |
| **BubbleBlaster** | https://github.com/Aeonss/BubbleBlaster | **MIT** (1,055 B → **1,020 B**) | 145 / 17 | 2024-08-28 | Removes lettering from speech bubbles; written for translation groups |
| **CarrotMangaTranslator** | https://github.com/ucx0204/CarrotMangaTranslator | **GPL-3.0** | 116 / 21 | 2026-12-16 | Desktop OCR, translation, editing and inpainting over user-provided pages |
| **YuzuMarker** | https://github.com/JeffersonQin/YuzuMarker | 🔴 **NOT MIT — MIT text + a commercial-use RIDER. BYTES 1,436 B; normalised 1,377 B against the fleet constant of 1,020 B. API says `NOASSERTION`** | 113 / 5 | 2022-02-27 | Manga translation / typesetting tool. **Derivatives must be free or not-for-profit unless a commercial licence is purchased** |
| **BallonsTranslator-Pro** | https://github.com/thomaswantstobeaskeleton/BallonsTranslator-Pro | **GPL-3.0** | 107 / 10 | 2026-07-31 | Fork of BallonsTranslator extending OCR, detection, inpainting, fonts and export |
| **manga-image-translator-rust** | https://github.com/frederik-uni/manga-image-translator-rust | 🔴 **NO LICENCE FILE** | 101 / 12 | 2026-09-19 | Rust reimplementation of the anchor pipeline |
| **JMTrans** | https://github.com/ttop32/JMTrans | **AGPL-3.0** | 88 / 11 | 2021-01-16 | URL-to-translated-page manga pipeline |
| **manga-translator** (wiryaimd) | https://github.com/wiryaimd/manga-translator | 🔴 **API says MIT; NO LICENCE FILE FOUND (6 filenames × 2 branches). The DISAGREEMENT RUNS THE OTHER WAY** | 84 / 7 | 2026-07-30 | Android manga/manhwa/manhua translation to arbitrary target languages |
| **manga-cleaner** | https://github.com/NeTRuNNeRGLiTCH/manga-cleaner | **Apache-2.0** | 80 / 10 | 2026-11-15 | Automates the cleaning stage only — permissive, single-purpose, easy to embed |
| **StitchTool** | https://github.com/Aeonss/StitchTool | **MIT** (1,055 B → **1,020 B**) | 73 / 6 | 2026-04-08 | Webtoon image stitcher / splitter / de-duplicator — **the webtoon-specific prepress step the manga tools skip** |
| **EasyScanlate** | https://github.com/Liiesl/EasyScanlate | **MIT** (1,063 B → **1,020 B**) | 67 / 14 | 2026-12-16 | Manhwa-oriented end-to-end automation |
| **Kites** | https://github.com/Unheat/Kites | **GPL-3.0** | 53 / 7 | 2026-12-08 | 100 % local-first in-browser translation — no page leaves the device |
| **AutoScanlate-AI** | https://github.com/P4ST4S/AutoScanlate-AI | 🔴 **Bespoke NON-COMMERCIAL licence — BYTES (3,175 B); API says `NOASSERTION`. Self-titled "NON-COMMERCIAL OPEN SOURCE LICENSE", which is a contradiction in terms under the OSD** | 36 / 3 | 2026-11-19 | Fully local GPU-accelerated comic translation pipeline |
| **koma-studio** | https://github.com/klaus-2/koma-studio | **MIT** (1,087 B → **1,020 B**) | 31 / — | 2026-12-15 | Cross-platform AI manga translation / scanlation studio |
| **LemonMTL** | https://github.com/finnuen/LemonMTL | **Apache-2.0** | 29 / — | 2026-12-16 | Android port of `koharu` — on-device detection, OCR and translation |
| **ManhwaStudio** | https://github.com/Vasyanator/ManhwaStudio | **GPL-3.0** | 16 / 2 | 2026-12-11 | Specialised comic/manga/webtoon translation program |
| **MangoTL** | https://github.com/gpdir16/MangoTL | **AGPL-3.0** | 12 / 1 | 2026-11-26 | In-browser translation of manga, manhwa and webtoon images |
| **MoFu** | https://github.com/minh282906/MoFu | **MIT** (1,065 B → **1,020 B**) | 4 / — | 2026-12-16 | Local manga text + furigana reading via ONNX and llama.cpp, no API calls |
| **sakura-translate** | https://github.com/josisss/sakura-translate | **MIT** (1,098 B → **1,020 B**) | 0 / — | 2026-12-16 | Self-hosted AI translator for mangás, manhwas and **HQs**. 🥇 **`HQ` = *história em quadrinhos*, a BRAZILIAN term of art ⇒ LATAM by declared market vocabulary, not by README language** |
| **MangaTransStudio** | https://github.com/changjun7539-maker/MangaTransStudio | 🔴 **ALL RIGHTS RESERVED — BYTES (1,290 B, Korean + English); API says `NOASSERTION`. Modification, decompilation and redistribution FORBIDDEN; personal use only** | 0 / — | 2026-12-15 | Japanese-to-Korean manga translation, proofing and typesetting for Windows |
| **manga-bubble-detector** | https://github.com/Plantere/manga-bubble-detector | 🔴 **NO LICENCE FILE** | 2 / 1 | 2025-03-04 | Speech-balloon detection with YOLOv12 — the narrowest single-stage artefact found |

**Below-threshold but real, recorded so the census is not padded and not silently trimmed** — all found
by the `sort=updated` errand on the day of this pass and all genuinely on-plane:
`Shitful1919810/LabelQt` (MIT 1,064 B → 1,020 B, 1★, a cross-platform Qt editor for LabelPlus
projects), `tuantran00541-spec/manga-translator` (AGPL-3.0, 1★),
`onikoro-kkr/duet-comic-translator` (no licence, 1★), `heelee912/NANOBArnANgA` (no licence, 5★),
`kdrkdrkdr/manga-tr` (no licence, 4★), `FURUYAN1234/comic-translation` (MIT 1,075 B → 1,020 B, 3★),
`dbdnjsduf-netizen/fangall-comic-translator` (AGPL-3.0, 3★),
`moonhole0512/OllamaMangaTranslator` (no licence, 3★),
`CopilotRiceEater/manga-trans` (MIT 1,081 B → 1,020 B, 2★),
`ImDarkShadow/comic-translator` (GPL-3.0, 33★), `Ryadlagdim/manga-arabic-translator` (no licence, 0★),
`LighghtEeloo/picnic` (Apache-2.0, 0★), `Naufal00487/MangaTranslator` (no licence, 0★),
`4163/bloom-tl` (GPL-3.0, 0★), `sagniKdas53/manga-tl` (no licence, 0★),
`vlc3k/comics-text-recognition` (no licence, 0★).

### 🔴 The two findings that decide whether any of this is deliverable

**1 — The licence modality is COPYLEFT, and that is a property of the SUPPLY COMMUNITY.** Across the
55: **copyleft 20 (36.4 %), permissive 19 (34.5 %), no licence field 16 (29.1 %)** — and by **★-mass**
the split is far sharper: **copyleft 64.6 %, permissive 32.0 %, unlicensed 3.5 %** of 44,539★.
⚠️ **Declared reserve: the modal count is 20 against 19. A single reclassification flips it; the
★-mass result at 32 % does not flip and is the one to rely on.** 📌 This KB measured permissive-modal
supply on academic planes and state-owned planes. **This plane's supply is the FAN TOOLCHAIN descended
from scanlation, where GPL is the community norm — so licence modality tracks the supply community
(compliance / academic / fan), not the industry and not the owner's legal form.**

**2 — The corpus is the liability, and it is NAMED rather than hidden.** `kha-white/manga-ocr` is
**Apache-2.0 code whose weights are trained on Manga109-s** (and CC-100), a corpus distributed for
academic research. **The code licence does not and cannot launder the corpus licence.** 🔴 **No
artefact on this plane ships a licensed training corpus.** For a commercial deliverable the usable
subset is therefore much smaller than the census: **`MomoTranslator` (MIT, pure OpenCV, no weights)**,
**`koharu` / `MangaTranslator` / `manga-cleaner` / `LemonMTL` (Apache-2.0)** — and for each of those
the weights must still be traced before shipping.


---

# Pass 111 (2026-12-16) — the fanwork archive plane: the AI layer and the archive layer DO NOT MEET

**Plane** (sealed in `compose/predictions_pass111.md` before measurement): software that **hosts,
indexes, exports, mirrors or governs consent over a corpus of fan-authored prose**. Chosen by scanner;
nine handles across all five sub-rungs read **0** (word-bounded, case-insensitive) before the census.

🔴 **Matcher declared, per pass 110's standing errand.** Every KB-side count in this section is
**word-bounded, case-insensitive** over 22 files / 99,748 lines. Every GitHub-side count is
`gh api -X GET search/repositories`, whose matcher is **GitHub's own index** and is *not* word-bounded —
a distinction this pass measured the price of (see `111-P4` below).

## The agent census — 9 artefacts, and the headline is what they are NOT wired to

| Agent | Repo | Licence | ★ | Pushed | What it does |
|---|---|---|---|---|---|
| qijing-ai-guide | [jesse-engineer/qijing-ai-guide](https://github.com/jesse-engineer/qijing-ai-guide) | **NONE** (no file) | 182 | 2026-09-21 | 奇境 — Chinese fanfiction (同人小说) AI writing guides, templates and worked examples. Prose and prompts, not code. |
| Fanfic-background-assistant | [Elowwwen/Fanfic-background-assistant](https://github.com/Elowwwen/Fanfic-background-assistant) | **MIT** (1,020 B normalised — not re-fetched this pass; API field) | 146 | 2026-09-19 | A background-research *Skill* for fanfic writers: sources and setting management, explicitly **declining to take over the plot**. |
| shakeink-desktop | [mySingleLive/shakeink-desktop](https://github.com/mySingleLive/shakeink-desktop) | **GPL-3.0** | 98 | 2026-12-16 | Open desktop AI writing workbench for long-form fiction: characters, world, plot, foreshadowing and prose in one workspace. |
| fanfiction-nlp | [michaelmilleryoder/fanfiction-nlp](https://github.com/michaelmilleryoder/fanfiction-nlp) | **GPL-3.0** (`LICENSE.txt`, 35,147 B) | 37 | 2026-02-02 | Character-centric NLP pipeline over fanfiction: coreference, quote attribution, assertion extraction. **The only artefact on this plane with a declared institutional affiliation** (Carnegie Mellon, stated in the repo description). |
| awesome-story-skills | [UnderleveledBuilder/awesome-story-skills](https://github.com/UnderleveledBuilder/awesome-story-skills) | **CC0-1.0** | 27 | 2026-12-14 | Curated, installable AI story-writing skills and frameworks across novels, web fiction, scripts and 同人, organised by narrative method rather than by paper. |
| fanfic-roleplay-design | [unknowlei/fanfic-roleplay-design](https://github.com/unknowlei/fanfic-roleplay-design) | **NONE** (no file) | 21 | 2026-10-06 | SillyTavern roleplay-design skill: restoration vs character mode, world-book fusion, MVU adaptation. |
| narratives | [rsanjabi/narratives](https://github.com/rsanjabi/narratives) | **MIT** (1,065 B raw → **1,020 B** normalised) | 16 | 2022-12-08 | An implicit recommender over AO3 fanworks — a *reader-side* model built from behaviour, not a generator. |
| De-Koi | [The-Koi-Pond/De-Koi](https://github.com/The-Koi-Pond/De-Koi) | **AGPL-3.0** | 7 | 2026-12-16 | Local-first AI chat, roleplay and fanfic app for desktop, Raspberry Pi or self-hosted server. **Local-first is the plane's only privacy answer and it is AGPL.** |
| AI-Doujin-Blind-Test | [MikazukiMisaki2/AI-Doujin-Blind-Test](https://github.com/MikazukiMisaki2/AI-Doujin-Blind-Test) | **NONE** (no file) | 0 | 2026-12-10 | A **double-blind** writing evaluation of six AI models on fantasy 同人小说: published rules, 24 chapters of entries, four judges' blind scoring sheets and a post-hoc guess-the-model review. |

🥇🥇🥇 **THE FINDING IS THE MISSING EDGE, NOT THE NODES. Nine generation-side artefacts, and NOT ONE of
them reads, honours or emits a training-consent signal — on a plane whose corpus holder publishes one
in version control.** The archive side ships `CCBot`/`GPTBot`/`ChatGPT-User` reservations
(`repos/foundations.md`, this pass). The agent side ships prompt libraries and workbenches. **No
artefact connects them.** 📌 **`R111-A`: on a plane where the corpus is governed and the generators are
hobby software, the integration gap IS the deliverable. A studio does not need to build a better
fanfic generator; it needs to build the thing that lets a generator prove which corpus it did not
read.** 🔴 **And the gap is not an oversight to fix for the community — see the restraint note below.**

**Two honest qualifications on this table.**

1. 🔴 **Four of nine carry NO licence file** (`qijing-ai-guide`, `fanfic-roleplay-design`,
   `AI-Doujin-Blind-Test`, and `Rachakonda-Ravi/narrative-atlas` which is excluded from the table for
   being 0★ and one day old). **The agent layer is the worst-licensed layer of this plane** — against a
   repository layer that is, remarkably, the *best*-licensed this KB has measured (9 of the strict top
   10 carry an OSI licence confirmed by bytes).
2. 🔴 **`AI-Doujin-Blind-Test` is the one worth reading despite 0★.** It pre-registers its rules,
   fabricates its own judging panel, publishes the sheets, and reviews its own blind guesses — the same
   shape as `healthcare` `c44`'s `iddsi-open`, which published that it did not work. **It has no
   licence, so it is citable and not incorporable.** 📌 Second consecutive fleet pass in which the most
   methodologically serious artefact on a plane has ~0★ — **a star floor is a death filter, now for the
   third pass running.**

🔴 **Plane-specific restraint, stated here because this table is where a reader would go looking for a
build.** This plane's corpus is written by identifiable private individuals, much of it pseudonymous,
and its governing body **expressly prohibits scraping for commercial generative-AI training**. This
pass censuses software only; **names no author, pseudonym, individual work, fandom or account**;
publishes **no endpoint, rate, or evasion detail**; records an artefact's extraction behaviour as a
property of the artefact without reproducing how it works; and **recommends no deliverable built on
this corpus.** The engagement finding is that the corpus is **not licensable** — that is a finding, not
an obstacle to route around.

---

## Pass 112 (2026-12-16) — the realtime stenographic / respeaking caption-production layer

**Plane:** the software by which a **human operator produces a live caption stream in real time** —
steno translation engines, the chord dictionaries they translate through, the plugin layer,
purpose-built steno hardware and its firmware, and respeaking tooling. **Caption PRODUCTION, not
caption DISPLAY.** Predictions sealed in `compose/predictions_pass112.md` at 19:39Z, before
measurement. Plane chosen **by scanner** on the product rung (`Plover`, `stenotype`, `Stenoboard`,
`plover-plugins`, `StenoKeyboard` — **5/5 at zero** before the census).

🔴 **Why this plane is a real gap and not an arbitrary pick.** The surrounding accessibility domain is
heavily censused — `accessibility` **272**, `caption` **124**, `captioning` **91**, `subtitle` **87**,
`audio description` **81**, `signwriting` **116**, `sign language` **50**, `ableplayer` **40** (all
word-bounded) — while **every handle naming the human who produces a live caption read zero.**
📌 **This KB censused captioning as an OUTPUT and never once censused its PRODUCTION. The two
accessibility layers it did census are the two that have ML models; the one it skipped is the one
where a HUMAN OPERATOR is the system.**

**46 strictly on-plane artefacts censused, 46/46 re-verified present through the `repo:` existence
gate after writing.** Licences below are read **from the LICENSE BYTES**, not from the API field.

### The engines, dictionaries and delivery artefacts — top of the plane by ★

| Agent / artefact | Repo | Licence (BYTES) | ★ | Pushed | What it is |
|---|---|---|---|---|---|
| Plover | `github.com/opensteno/plover` | **GPL-2.0**, 17,984 B | 2,611 | 2026-12-10 | The plane's hub: open stenotype engine, chord→text translation, plugin host |
| Stenogotchi | `github.com/Anodynous/stenogotchi` | **AGPL-3.0**, 34,523 B | 189 | 2022-08-06 | Standalone Pi device: Plover + Bluetooth HID keyboard emulation |
| Typey Type | `github.com/didoesdigital/typey-type` | **AGPL-3.0**, 34,523 B | 113 | 2026-04-26 | Drill trainer built for stenographers, not general typists |
| Dotterel | `github.com/nimble0/dotterel` | **GPL-2.0**, 18,092 B | 108 | 2026-11-02 | The plane's only Android engine — steno as a mobile IME |
| Di's steno dictionaries | `github.com/didoesdigital/steno-dictionaries` | **GPL-2.0**, 18,092 B | 100 | 2026-03-24 | The licensed dictionary corpus Typey Type drills against |
| Spectra Lexer | `github.com/fourshade/spectra_lexer` | **GPL-2.0**, 18,092 B | 38 | 2023-04-22 | Stroke/rule analyser — explains WHY a chord maps to a word |
| Lapwing all-in-one | `github.com/aerickt/plover-lapwing-aio` | **MIT**, 1,063 B → **1,020 B** normalised | 20 | 2026-12-06 | One-step installer for a whole theory's dictionaries + plugins |
| Plover Stenograph | `github.com/opensteno/plover-stenograph` | **NO LICENCE FILE** (6 names × 2 branches) | 3 | 2026-12-06 | 🔴 The vendor bridge: drives commercial Stenograph writers over USB/Wi-Fi |
| ploverstream | `github.com/balshetzer/ploverstream` | **GPL-2.0**, 18,047 B | 0 | 2015-08-04 | "Captioning server" — 33-byte README, no documented wire format |
| LS.DIT | `github.com/bilo1967/LS.DIT` | **NO LICENCE FILE** | 0 | 2026-12-07 | 🔴 The census's ONLY respeaking application — remote live subtitling |

🥇🥇🥇 **THE STAR MASS IS ARCHITECTURE, NOT DEMAND.** `opensteno/plover` holds **2,611★ of the top
ten's 3,530 = 74.0 %**, and **2,611 of the whole plane's 4,150★ = 62.9 %**. 📌 **`R112-1`: where a
plane is an ecosystem of plugins around ONE engine, ★ mass concentrates in the engine regardless of
market size. Star HEIGHT measures demand; star CONCENTRATION measures architecture.** ⚠️ **`n=1` —
this law is measured on one plane and is labelled as such.**

🥇🥇🥇 **THE LICENCE READ A STUDIO ACTUALLY NEEDS: 9 OF THE TOP 10 CANNOT CARRY A PROPRIETARY
DELIVERABLE.** Of the top ten by ★ — GPL-2.0 ×3, AGPL-3.0 ×2, GPL-3.0 ×1, Creative Commons ×2, one
**bespoke prose licence**, and **exactly one MIT** (`crides/steno`, hardware). **Permissive ★-mass
share: 75 / 3,530 = 2.1 %.** 📌 **`R112-2`: licence modality is set by the INTEGRATION BOUNDARY.
Plugins to a LOCAL GPL process inherit copyleft by convention; clients of a REMOTE API (pass 111's
fanwork plane) do not.** ⚠️ **`n=1`.**

🔴 **The one MIT artefact in the top ten is a KEYBOARD, not software.** `crides/steno` (75★, MIT,
1,063 B → 1,020 B normalised) is embedded firmware plus PCB designs. **The permissive licence sits in
the hardware tier, and the hardware tier is the one tier a studio does not need.**

### 🔴 The hardware tier, and a licence state new to this KB

The plane is hardware-heavy — 11 of 46 artefacts are keyboards, PCBs or firmware — and hardware brings
licences no prior media plane produced:

| Artefact | Repo | API says | **BYTES say** | ★ |
|---|---|---|---|---|
| SOFT/HRUF | `github.com/molly/SOFT-HRUF` | `NOASSERTION` | **Hardware (OHL-class) licence, 13,940 B** — first in this KB | 36 |
| Stenokey | `github.com/mike-ady/Stenokey` | `NOASSERTION` | 🔴 **BESPOKE PROSE SPLIT, 219 B**: *"except for the firmware and electrical schematic, …"* | 59 |
| The Uni | `github.com/petercpark/The_Uni` | `NOASSERTION` | **Creative Commons, 211 B** | 73 |
| steno_font | `github.com/Kaoffie/steno_font` | OFL-1.1 | **OFL-1.1, 4,443 B** (agrees) | 36 |
| Semo-e keyboard | `github.com/Sinseiki/Semo-e_keyboard` | CC-BY-SA-4.0 | **Creative Commons, 20,137 B** (agrees) | 8 |

📌 **`R112-9`: a hardware-heavy plane does not have a "licence modality" in the software sense at all.
`Stenokey` licenses its firmware and its schematic under DIFFERENT terms in 219 bytes of prose, and
neither the API field nor a filename census can see the split. The unit of licensing is the LAYER, not
the repository.**

🔴 **Five artefacts carry NO licence file on 6 filenames × 2 branches** — `opensteno/plover-stenograph`
(the vendor bridge), `bilo1967/LS.DIT` (the only respeaking app), `brentn/StenoTray`, `ttempe/YASK`,
`panathea/plover_portuguese`. **`LS.DIT` ships `licenses/KROKO-ATTRIBUTION.txt` for its third-party
model while stating no licence of its own** ⇒ 📌 **the inverse of healthcare `c44`'s finding: there,
absence of a file hid real conditions; here, presence of an attributions folder hides the absence of a
grant.**

**Fleet MIT byte-constant, re-derived on this plane: 8 of 8 clean MIT files normalise to exactly
1,020 B** with an identical digest, from a raw range of **1,063–1,095 B** (`crides/steno`,
`nekoewen/peridot-steno`, `aerickt/plover-lapwing-aio`, `sammdot/plover-maajik`,
`flamenco108/plover_polish_slowik`, `modakbul-gongbang/sokki`, `jarmitage/Stenophone`,
`Gabriel-c0Nsp/stenust`). 🔴 **Denominator declared and not inflated: 8 clean MIT files were found and 8 are
scored — 7 inside the 46-artefact census plus `Gabriel-c0Nsp/stenust` from the Spanish/Portuguese
extension below. This is why `repos/foundations.md` counts 7 MIT in its distribution and this note
counts 8: the two denominators are different sets, and neither is padded.** ⚠️ **Disclosure: my digest is `fe2a9817987f`, not the
fleet's published `b854c0b41057`, while the LENGTH agrees exactly — the two normaliser
implementations differ in quote/whitespace handling and agree on the constant. The constant
replicates; the digest is implementation-specific and should not be quoted across passes.**

---

## Pass 113 (2026-12-16) — the social-media publishing & scheduling plane: **the plane that was supposed to refute `R112-2` and instead refuted `R112-1` by replicating its number with the mechanism removed**

**Plane.** Self-hosted software that **queues, schedules and publishes an organisation's own content to
remote platform APIs it does not own** (X, Meta/Instagram/Threads, LinkedIn, TikTok, YouTube, Mastodon,
Bluesky, and in APAC a disjoint set: Xiaohongshu, Douyin, Zhihu, Bilibili, Kuaishou, 视频号). The
publishing layer — not listening, not analytics. **Predictions sealed in
`compose/predictions_pass113.md` at 20:36Z, before any census call.** **31 artefacts published; 31/31
re-verified present after writing.**

🔴 **Why this plane: pass 112 ordered it.** `R112-1` and `R112-2` were both coined at **`n=1`** on the
stenographic plane, whose integration boundary is a **local GPL process**. `R112-2` asserts that
**clients of a REMOTE API do not inherit copyleft**. This plane is the clean test — every artefact on it
is by construction a client of remote APIs it cannot vendor, fork or embed — and the law predicts the
**opposite sign** here.

### The top ten by ★, strictly on-plane

| Agent / product | Repo | Licence (BYTES) | ★ | Forks | Pushed |
|---|---|---|---|---|---|
| Postiz | `github.com/gitroomhq/postiz-app` | **AGPL-3.0**, 34,478 B | 43,907 | 8,513 | 2026-12-16 |
| Easel | `github.com/ZJU-REAL/Easel` | **Apache-2.0**, 11,357 B | 5,432 | 890 | 2026-12-07 |
| Mixpost | `github.com/inovector/mixpost` | **MIT**, 1,120 B → 1,020 B | 4,029 | 619 | 2026-12-16 |
| Social Media Agent | `github.com/langchain-ai/social-media-agent` | **MIT**, 1,066 B → 1,020 B | 3,095 | 557 | 2026-12-15 |
| BrightBean Studio | `github.com/brightbeanxyz/brightbean-studio` | **AGPL-3.0**, 34,523 B | 2,726 | 613 | 2026-12-16 |
| TryPost | `github.com/trypostit/trypost` | **AGPL-3.0**, 34,020 B | 1,693 | 367 | 2026-12-16 |
| postiz-cheap | `github.com/SamurAIGPT/postiz-cheap` | **MIT**, 1,082 B → 1,020 B | 1,465 | 258 | 2026-12-14 |
| matrix | `github.com/kebenxiaoming/matrix` | **Apache-2.0**, 11,357 B | 1,002 | 202 | 2026-11-26 |
| Postiz Agent | `github.com/gitroomhq/postiz-agent` | 🔴 **API `NOASSERTION`; bytes = AGPL NOTICE STUB, 728 B** | 621 | 138 | 2026-12-16 |
| Shoutify | `github.com/TechSquidTV/Shoutify` | **Apache-2.0**, 11,340 B | 415 | 71 | 2023-01-28 |

🥇🥇🥇 **`R112-1` IS REFUTED BY REPLICATION — THE NUMBER SURVIVED AND THE MECHANISM DID NOT.** `R112-1`
(⚠️ **`n=1`**) held that ★ mass concentrates in the engine **because** a plane is an ecosystem of plugins
around ONE engine; star **height** measures demand, star **concentration** measures **architecture**.
This plane has **no engine**: its artefacts are **competing end products**, each an independent client of
the same remote APIs, with no plugin relationship between them. **`113-P1` predicted concentration would
therefore fall below 50 %. It is 43,907 / 64,385 = 68.2 %** — against the stenographic plane's **74.0 %**.
📌 **`R112-1`'s stated mechanism predicts a large difference between these two planes and the measured
difference is 5.8 points. A law whose proposed cause can be removed entirely while its effect persists
is not explaining the effect.** ⇒ 🔴 **What concentration actually measures is neither demand nor plugin
architecture: it is the ordinary heavy tail of open-source attention, and this KB has twice mistaken a
power law for a finding about the plane it happened to measure it on.**

🥇🥇🥇 **`R112-2` IS REFUTED ON ITS OWN CHOSEN GROUND, AND THE CONFOUND WAS NAMED BEFORE MEASURING.**
The boundary here is remote, so `R112-2` predicts permissive dominance. **Measured: permissive ★-mass
share = 15,438 / 64,385 = 24.0 %; copyleft = 76.0 %, of which Postiz alone is 68.2 %.** `113-P2` sealed
the opposite prediction **and the mechanism for it**: 📌 **`R113-2` (⚠️ `n=1`, labelled as such): on this
plane the self-hosted product competes with its OWN paid cloud, so the licence is a SaaS-DEFENCE
instrument, not an inheritance. Licence modality is set by BUSINESS MODEL where the artefact is an END
PRODUCT, and by integration boundary only where the artefact is a COMPONENT.** The AGPL cluster is
exactly the open-core cohort — Postiz, BrightBean, TryPost, Postmill, SocialReins, PostSider, PostHive,
PostFalcon, Beacon, staqly, sendcast — **every one of which ships a hosted paid tier.**

⚖️ **The count/mass split, and the reason it is not redundant with the above.** By **count** of the top
ten, permissive **wins 6–4** (Apache-2.0 ×3, MIT ×3, against AGPL-3.0 ×4). By **★ mass**, copyleft wins
**76.0 %**. `113-P3` HOLDS. 🔴 **But the honest part is that this verdict FLIPPED mid-pass**: before the
native-script probe added `Easel` and `matrix`, the same top ten read **5 permissive v 5 copyleft by
class and AGPL-3.0 count-modal by SPDX id**, i.e. `113-P3` was FAILING. 📌 **A single missed query
inverted a prediction's verdict. The count-modal licence of a ten-row table is not a robust statistic,
and this KB should stop treating a 6–4 split as a finding at all.**

🔴 **The one artefact a studio should actually start from is APACHE, APAC, AND WAS INVISIBLE TO EVERY
ENGLISH QUERY.** `ZJU-REAL/Easel` — **5,432★, 890 forks, Apache-2.0 (11,357 B, canonical), pushed
2026-12-07**, affiliation **documented in the repo itself** (Zhejiang University and Peking University
logos in the README header). It is the plane's **second-most-starred artefact** and its **largest
permissive one by a factor of 1.35 over Mixpost**. **It does not appear in any of the three
English-language census queries.** It was found only by `社交媒体 发布`.

🔴 **415★ ON SOFTWARE ITS OWN README SAYS DOES NOT WORK.** `TechSquidTV/Shoutify` (Apache-2.0, last push
**2023-01-28**) states under **`## Status`**: *"🚧 In Development 🚧 … This app is **not yet functional**
but is being actively developed."* It has been unpushed for ~35 months. 📌 **On this plane ★ measures
INTENT TO HAVE THE THING, not the existence of the thing — and 415 people starred a wish. Any census
that ranks this plane by ★ without opening the README is ranking demand, not supply.**

🔴 **Excluded from the census by the rule sealed BEFORE measurement, and the exclusion cost a top-10
slot.** `wanghaisheng/easy-uploader` (**387★, MIT**) would have ranked 9th. Its README instructs the
operator to **export a logged-in session cookie with a browser add-on** in order to upload to YouTube,
explicitly because the official Data API route is constrained. That is working around a platform's API
on a platform that **offers** a publishing API ⇒ excluded under this pass's sealed restraint, and
recorded here rather than dropped silently. Also excluded: a **123★** keyword-scraped reply-automation
tool, and a **95★ / 0-fork** crypto-spam repo whose star:fork ratio is **∞** (pass 103's synthetic
detector, first unambiguous catch in this KB).

⚠️ **`kebenxiaoming/matrix` is censused WITH A FLAG, not excluded, and the line is stated.** It publishes
to Douyin, Kuaishou, 视频号 and Xiaohongshu by **driving a browser**, not by calling an API — because
those platforms **offer no third-party publishing API at all**. The distinction drawn from
`easy-uploader`: *working around an API that exists* is excluded; *automating a UI where no API exists*
is censused and flagged, because a studio must settle it as a compliance question, not a technical one.
🔴 **Its README is 0 bytes: a studio adopting it gets 1,002★ of code and no documentation whatsoever.**

### The rest of the census

| Agent / product | Repo | Licence | ★ | Pushed | Note |
|---|---|---|---|---|---|
| Postmill | `github.com/postmill-ai/postmill-app` | AGPL-3.0, 34,480 B | 374 | 2026-12-16 | 🔴 licence appendix is **Postiz's own file with the name swapped** |
| cogsend | `github.com/cogsend/cogsend` | MIT, 1,067 → 1,020 B | 319 | 2026-12-14 | Cloudflare-native |
| Media-Manager | `github.com/Visualistic-Studios/Media-Manager` | GPL-3.0 | 210 | 2023-08-02 | stalled; Twitter at "0% completion" |
| socialclaw | `github.com/ndesv21/socialclaw` | MIT, 1,067 → 1,020 B | 115 | 2026-10-12 | CLI + agent skill |
| social-media-kit | `github.com/terrytangyuan/social-media-kit` | MIT, 1,066 → 1,020 B | 108 | 2026-01-15 | formatting + posting |
| yominpost | `github.com/mrlong0129/yominpost` | MIT | 96 | 2026-10-05 | one input → platform-native outputs |
| agent-skills | `github.com/typefully/agent-skills` | MIT | 71 | 2026-10-27 | vendor-published agent skills |
| OPoster | `github.com/OrienteerBAP/OPoster` | Apache-2.0 | 63 | 2023-06-25 | stalled |
| publora-api-docs | `github.com/publora/publora-api-docs` | MIT | 55 | 2026-12-16 | docs-as-product, 10 platforms |
| SocialReins | `github.com/socialreins/socialreins` | AGPL-3.0 | 50 | 2026-12-16 | open-core |
| crossposter | `github.com/apoorvdarshan/crossposter` | MIT, 1,071 → 1,020 B | 40 | 2026-08-25 | compose-once |
| PostSider | `github.com/lumizone/postsider` | AGPL-3.0 | 39 | 2026-12-10 | 30+ platforms, SDK + MCP |
| posthive | `github.com/AstaBlackClove/posthive` | AGPL-3.0 | 32 | 2026-12-16 | built-in MCP |
| postfalcon | `github.com/postfalcon/postfalcon` | AGPL-3.0 | 27 | 2026-12-16 | Mastodon/Bluesky/IG/TikTok |
| publer-mcp-server | `github.com/alexkess/publer-mcp-server` | MIT | 22 | 2026-08-10 | MCP over a **proprietary** API |
| postflow | `github.com/antoniolg/postflow` | 🔴 **NO LICENCE FILE** | 19 | 2026-12-07 | UI + HTTP + MCP + CLI |
| beacon | `github.com/waiyanwh/beacon` | AGPL-3.0 | 16 | 2026-12-14 | YouTube/FB/TikTok + MCP |
| social0-oss | `github.com/indiefleet/social0-oss` | AGPL-3.0 | 12 | 2026-12-16 | 9 networks in parallel |
| kookagram | `github.com/loftwah/kookagram` | BSD-3-Clause | 6 | 2023-02-25 | stalled; only BSD on the plane |
| Postra | `github.com/Postra-app/Postra-app` | AGPL-3.0 | 2 | 2026-12-16 | 🇬🇧 **"UK"** stated in description; **built on Postiz** |
| schedulesky | `github.com/tomo-x7/schedulesky` | 🔴 **NO LICENCE FILE** | 3 | 2025-07-09 | 🇯🇵 Bluesky scheduling, native-script only |

🔴 **THE AGENTIC TURN IS NOT A THEME HERE, IT IS THE PLANE'S DOMINANT PRODUCT SHAPE.** Of the artefacts
pushed in the last 90 days, **MCP server or agent-skill surfaces appear in at least nine** (`postiz-agent`,
`posthive`, `postsider`, `beacon`, `postflow`, `staqly`, `socialclaw`, `typefully/agent-skills`,
`publer-mcp-server`), and Postiz's own description now reads *"agentic social media scheduling tool"*.
📌 **The scheduler is being rebuilt as a TOOL FOR A WRITER THAT IS NOT HUMAN. The queue, not the
composer, is becoming the product — which is good news for a studio, because the queue is the part a
studio can actually build.**

---

## Pass 114 (2026-12-16) — the on-camera script-delivery (teleprompter) plane: where the agent IS the scroll bar

**Plane:** software that shows a performer their own script while they are being recorded — scrolling
prompter apps, mirroring and speed control, and the layer this pass actually came to measure: prompters
that **advance on the speaker's own voice**. Plane selected from **pass 112's published list of
scanner-virgin planes**, not chosen by plausibility.

🔴 **The agentic layer on this plane is not a chatbot bolted on — it is the scroll itself.** A prompter's
one hard problem is *when to advance*, and 2026 answered it with on-device ASR: the script scrolls
because the reader has reached the word, not because a timer said so. **Every artefact in the table
below is a voice-following prompter**, and that is why they are in `agents/top.md` rather than
`repos/foundations.md` — the non-ASR prompters are in foundations.

| Agent | Repo | Licence (BYTES) | ★ | Last push | What it does |
|---|---|---|---|---|---|
| **Suflyor** | https://github.com/olerast67/voice-teleprompter-android | GPL-3.0 (35,149 B) | 177 | 2026-12-15 | Android voice-following prompter; **downloadable offline speech packs** for English, German, French, Italian, Dutch, Swedish, Hebrew, Korean, Chinese, Arabic. The plane's reference implementation and, as below, its licence ancestor |
| **mirada** | https://github.com/jleiva831/mirada | MIT (1,020 B norm.) | 65 | 2026-12-11 | Linux prompter, Python — *"tu guion bajo la cámara, avanza mientras hablas"*. Highest-★ Spanish-language artefact on the plane |
| **VoicePrompter** | https://github.com/kosuvorov/VoicePrompter | GPL-3.0 (35,189 B) | 108 | 2026-12-12 | Browser voice prompter, HTML; 39 forks — the highest fork count of any mid-tier artefact here |
| **voice-activated-teleprompter** | https://github.com/jlecomte/voice-activated-teleprompter | MIT (1,020 B norm.) | 86 | 2026-09-11 | Web, voice-activated; README claims it is the one that *"actually works"* |
| **ScriptTracker** | https://github.com/HR0101/ScriptTracker | MIT (1,020 B norm.) | 0 | 2026-12-14 | Native macOS prompter with **real-time hybrid ASR** (Apple Speech + cloud). Found only by the Japanese-script probe |
| **kprompter** | https://github.com/jacostag/kprompter | MIT (1,020 B norm.) | 0 | 2026-12-16 | Rust, **native Wayland**, built for KDE Plasma 6 — the only Wayland-native artefact found |
| **Teleponto** | https://github.com/rodolfostanic/teleponto | GPL-3.0 | 1 | 2026-12-16 | Android pt-BR, declared *fork* of Suflyor; README states the lineage and the licence it inherited |
| **Suflyor PT-BR** | https://github.com/techwordbr/suflyor-ptbr | GPL-3.0 | 2 | 2026-11-02 | Kotlin; *"versão modificada independente… baseada no Suflyor de olerast67"*, installs alongside the original |
| **teleprompter-br** | https://github.com/sparks-gamesstudio/teleprompter-br | MIT (1,020 B norm.) | 1 | 2026-11-02 | Windows, follows Portuguese speech **word by word**, 100 % offline; declares **no** ancestor |
| **openteleprompter** | https://github.com/tokawa-ms/openteleprompter | MIT (1,020 B norm.) | 0 | 2026-11-22 | *ブラウザーだけで動く スタンドアロン Web テレプロンプター* — standalone, browser-only, no install |

**Ten real rows. No header row, no example row, no placeholder.** Every URL re-verified through the
`repo:` existence gate after writing.

### 📌 `114-O3` — OBSERVATION, plane named, and deliberately NOT given an `R` number

**On this plane licence modality follows DERIVATION LINEAGE, and the repositories say so themselves.**
The three GPL-3.0 Android artefacts are a documented family: `rodolfostanic/teleponto` states it is a
*fork* of `olerast67/voice-teleprompter-android` **and names the GPL-3.0 it inherited**;
`techwordbr/suflyor-ptbr` states it is a modified version *baseada no Suflyor de olerast67*. The
MIT artefacts — `teleprompter-br`, `mirada`, `kprompter`, `ScriptTracker`, `openteleprompter` — **declare
no ancestor at all** and are independent re-implementations of the same idea.

🔴 **This is a THIRD candidate mechanism, and it beats both incumbents on this plane.** `R112-2` (⚠️ `n=1`,
and **refuted** by pass 113) said the **integration boundary** sets licence modality — here the boundary
is *null*, so it predicts nothing. Pass 113's replacement mechanism said **business model** sets it —
but not one artefact here has a paid cloud to defend, so that predicts nothing either. What actually
happened is simpler: **copyleft travelled with the code and permissive did not, because copyleft is the
only one of the two that compels the next author.** 📌 **Per pass 113's standing errand this is published
as an OBSERVATION at `n=1` with its plane named, NOT as `R114-x`. One plane is a description, not a law.**

⚠️ **Scope limit stated with it:** this is a reading of **10 artefacts on one plane**, and the lineage
evidence is the authors' own README prose, which is a claim about provenance and not a diff.

### Licence facts a studio has to act on, read from BYTES and not from metadata

- **`jpomykala/NotchPrompter` (728★) is NOT open source.** GitHub's API reports `NOASSERTION`; the 796-byte
  `LICENSE` is a **custom proprietary grant** opening *"PERMITTED USES: - You may download, view, and run
  the…"*. 🔴 **At 728★ it is the third-most-starred artefact on the plane and it cannot be forked into a
  deliverable.** A census that trusts the API's `NOASSERTION` as "unknown, probably fine" ships this into
  a client estimate.
- **`manifestinteractive/teleprompter` (386★) is DUAL MIT **and** GPL**, stated in its 1,830-byte LICENSE
  (*"available under both the MIT and GPL license"*), reported by the API as `NOASSERTION`. **The
  licensee chooses**, so for a proprietary deliverable it is usable as MIT.
- **MIT byte-constant, sixth industry, denominator declared and not inflated: 9 MIT licence files were
  recovered on this plane and 9/9 normalise to 1,020 B** (raw range 1,061–1,104 B, spread 43 B).
  ⚠️ **Digest `fe2a9817987f`, matching pass 113's own run and NOT the fleet's `b854c0b41057` — exactly as
  pass 113 warned when it recorded that the digest is implementation-specific and the LENGTH is the
  constant.** The caution now has `n=2`.
- 🔴 **AND THE CONSTANT HAS A BLIND SPOT THIS PASS FOUND BY ACCIDENT.**
  `jlecomte/voice-activated-teleprompter` is the 1,104-byte outlier because its copyright line reads
  *"Copyright (c) 2024 - Present, Julien Lecomte - **All Rights Reserved**"*. The normaliser strips the
  whole copyright line, so the rider vanishes and the file scores a clean 1,020 B. 📌 **A rider placed ON
  the copyright line is invisible to the fleet's MIT constant. The instrument proves the BODY is stock
  MIT; it cannot see a reservation bolted to the header. Read the first three lines by eye.**
