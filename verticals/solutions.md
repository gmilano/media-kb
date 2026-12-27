---
industry: media
region: Global
updated: 2026-12-27
---

# 🏭 Vertical Platforms — Media & Entertainment

> Real, running systems to start from and add an agentic layer on top — the M&E equivalent of Odoo
> for ERP or OpenMRS for healthcare.
> ⚠️ **AS-OF, corrected in pass 171 — this header used to read "All rows verified 2026-11-21", and that
> was false for 1,123 of the 1,137 rows below it (98.8 %).** The 2026-11-21 sweep covers the **14** rows
> that existed then; the rest are dated by their pass section. **This file previously shipped a single
> all-em-dash placeholder row ending in "Por completar" as live data; it was replaced with verified
> platforms.** Audited by `make asof`.

## The license shape of this layer — read before choosing

M&E has **no permissively-licensed turnkey platform** comparable to Odoo. The mature
self-hostable platforms are copyleft or source-available, and the permissive options are either
narrow (Owncast, SRS) or headless CMSs borrowed from adjacent industries (Ghost, Payload). This is
the single most important procurement fact in this KB:

- **MIT / Apache → embed freely**: SRS, Owncast, Ghost, Payload, shaka-player, hls.js, Opencast,
  and — new on 2026-11-22, and the most consequential entry in this file — **Sofie**, the MIT
  broadcast automation platform (see below).
- **AGPL-3.0 → deploy unmodified, integrate over REST/API, keep client code in a separate process**:
  MediaCMS, PeerTube, OvenMediaEngine, Immich. Modify the source and you owe source to network users.
- **GPL-2.0/3.0 → separate process, no linking**: Jellyfin, Janus, Navidrome.
- **Source-available, not open source**: Directus, Strapi EE. Commercial terms apply; check before a bid.

## Platforms

| Platform | License | Repo | Stars | Last push | Stack | Use case |
|---|---|---|---|---|---|---|
| Ghost | MIT | [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | 55,872 | 2026-11-21 | Node.js | Publishing + newsletters + memberships. The permissive base for a digital-publisher engagement. |
| Payload | MIT | [payloadcms/payload](https://github.com/payloadcms/payload) | 45,937 | 2026-11-21 | TypeScript/Next.js | Headless CMS, MIT throughout. The cleanest permissive base for a custom media back office. |
| SRS | MIT | [ossrs/srs](https://github.com/ossrs/srs) | 29,445 | 2026-11-18 | C++ | Live streaming origin: RTMP/WebRTC/HLS/SRT. License file read — MIT, not Apache-2.0 as commonly listed. |
| Owncast | MIT | [owncast/owncast](https://github.com/owncast/owncast) | 11,683 | 2026-11-21 | Go | Self-hosted live stream + chat. Only actively-developed MIT live platform. |
| Opencast | ECL-2.0 | [Opencast/opencast](https://github.com/Opencast/opencast) | 512 | 2026-11-20 | Java | Lecture/event capture, scheduling and automated publishing. Permissive (Apache-derived ECL), low stars but used by universities and broadcasters. |
| Strapi | MIT core + Enterprise (`ee/`) | [strapi/strapi](https://github.com/strapi/strapi) | 73,531 | 2026-11-20 | Node.js | Headless CMS. License read: core is MIT, but anything under `ee/` is Enterprise-licensed — **"Strapi is MIT" is only half true**. |
| Jellyfin | GPL-2.0 | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | 59,598 | 2026-11-21 | C#/.NET | VOD/media server with a strong metadata model. GPL — separate process. |
| Directus | Monospace Sustainable Core License v1.0 | [directus/directus](https://github.com/directus/directus) | 38,611 | 2026-11-20 | TypeScript | Data platform / headless CMS over any SQL DB. **Correction: not "BSL" as an earlier cycle recorded** — license file read, it is Monospace SCL v1.0 and is *not* OSI-approved. |
| Navidrome | GPL-3.0 | [navidrome/navidrome](https://github.com/navidrome/navidrome) | 24,872 | 2026-11-20 | Go | Music streaming server (Subsonic API). |
| PeerTube | AGPL-3.0 | [Chocobozzz/PeerTube](https://github.com/Chocobozzz/PeerTube) | 15,421 | 2026-11-20 | TypeScript | Federated video platform (ActivityPub). AGPL — deploy, don't fork into client code. |
| Janus | GPL-3.0 | [meetecho/janus-gateway](https://github.com/meetecho/janus-gateway) | 9,208 | 2026-11-16 | C | WebRTC gateway for low-latency interactive media. |
| MediaCMS | AGPL-3.0 | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 5,198 | 2026-11-19 | Django/React | The most complete open video CMS: upload, transcode, playlists, REST API. AGPL. |
| OvenMediaEngine | AGPL-3.0 | [OvenMediaLabs/OvenMediaEngine](https://github.com/OvenMediaLabs/OvenMediaEngine) | 3,306 | 2026-11-18 | C++ | Sub-second latency streaming (WebRTC/LLHLS). **Correction: AGPL-3.0, not Apache-2.0** as an earlier cycle recorded — 34,452-byte license file read to confirm. Also **renamed from `AirenSoft/`**. |
| Phraseanet | GPL-3.0 (project-declared; API reports `NOASSERTION`) | [alchemy-fr/Phraseanet](https://github.com/alchemy-fr/Phraseanet) | 276 | 2026-11-20 | PHP | One of the few real open DAM/MAM systems still maintained. |

## Broadcast automation & playout — the layer this KB had no row for

Every platform in the table above is a *web* platform: publishing, VOD, streaming. None of them runs
a **channel** or a **live gallery**, which is what an actual broadcaster buys. That layer exists in
open source, it is mature, and until 2026-11-22 this KB did not list a single one of these.

| Platform | License | Repo | Stars | Forks | Last push | Use case |
|---|---|---|---|---|---|---|
| **Sofie** | **MIT** | [Sofie-Automation/sofie-core](https://github.com/Sofie-Automation/sofie-core) | 349 | 63 | 2026-11-19 | **Live studio & news automation** — rundowns, show styles, MOS/NRCS integration, device control. Commissioned by **NRK** as an open replacement for Vizrt Mosart; in daily news production at **NRK, the BBC and TV 2 Norway since 2018**. The only *permissively licensed* broadcast automation platform of any maturity, and the most significant find in this KB's history. Libraries listed in `repos/foundations.md`. |
| CasparCG | GPL-3.0 | [CasparCG/server](https://github.com/CasparCG/server) | 1,112 | 329 | 2026-11-11 | On-air **graphics and clip playout**, from **SVT** (Swedish public broadcaster). The de facto open graphics engine; Sofie drives it over its own protocol, which is also how you keep the GPL at arm's length. |
| ffplayout | GPL-3.0 | [ffplayout/ffplayout](https://github.com/ffplayout/ffplayout) | 607 | 146 | 2026-11-20 | **24/7 linear channel playout** from playlists (Rust + FFmpeg). The pragmatic way to stand up a FAST/linear channel. GPL-3.0 → run as the service it already is. |
| LibreTime | AGPL-3.0 | [libretime/libretime](https://github.com/libretime/libretime) | 940 | 250 | 2026-11-22 | **Radio automation and scheduling** (the maintained fork of Airtime). Pushed on measurement day. AGPL → deploy unmodified, integrate over its API. |
| OpenBroadcaster | AGPL-3.0 | [openbroadcaster/observer](https://github.com/openbroadcaster/observer) | 187 | 55 | 2026-11-13 | **MAM + scheduling + automation** for community radio/TV and IPTV. The closest thing to an open broadcast MAM that is still maintained. |
| OpenBroadcaster Player | AGPL-3.0 | [openbroadcaster/obplayer](https://github.com/openbroadcaster/obplayer) | 144 | 54 | 2026-09-23 | Its playout client, with **CAP / emergency alerting** built in — a real regulatory capability, not a convenience feature. |
| TVPlay | GPL-2.0 | [jaskie/PlayoutAutomation](https://github.com/jaskie/PlayoutAutomation) | 224 | 43 | 2026-04-28 | .NET channel playout automation. The only other real open playout system found. |

**The architectural consequence is large enough to change a bid.** This KB's standing thesis has been
"permissive at the pipeline, copyleft at the platform — so own the pipeline and rent the platform."
Sofie is the exception that breaks it: an MIT platform at the point in the stack where a broadcaster
has the most vendor pain (Vizrt/Mosart licensing) and where the incumbents are most expensive. For a
news or live engagement, Globant can propose **owning and extending the automation platform itself**,
not just bolting agents onto someone's REST API — and do it without inheriting a copyleft obligation.

**Discovery note:** the EBU publishes its own public-domain index of this layer at
[ebu/awesome-broadcasting](https://github.com/ebu/awesome-broadcasting) (CC0-1.0, 1,803★). It is the
right starting point for broadcast tooling; generic GitHub search is not — the measured query
`mos protocol broadcast` returns exactly one result, a dead 2★ student project from 2018.

## Gap: there is no open broadcast MAM

Searched for a permissively-licensed media asset management / MAM system suitable for broadcast and
**did not find one**. What exists:

- `atrocore/atrodam` — **archived** (129★, last push 2025-05-07).
- `immich-app/immich` (119,745★, AGPL-3.0) — excellent, but a personal photo/video library, not MAM.
- `MUKE-coder/mediakit` — recommended by current search results as the MIT option; **the repo does not exist** (404).
- Phraseanet (above) is the closest, at 276 stars and GPL-3.0.

**Refined 2026-11-22 — the gap is narrower than "there is no open MAM".** Two real systems were
found this pass that earlier passes missed, both copyleft:

- [`openbroadcaster/observer`](https://github.com/openbroadcaster/observer) — **AGPL-3.0**, 187★/55f,
  pushed 2026-11-13. Genuine MAM + scheduling + automation, actively maintained.
- [`Sofie-Automation/sofie-package-manager`](https://github.com/Sofie-Automation/sofie-package-manager)
  — **MIT**, 6★/8f, pushed 2026-11-16. Not a MAM, but it is the permissive *ingest, transfer and
  transcode orchestration* piece, which is the half of a MAM that is expensive to build.
- [`immstudios/nebula`](https://github.com/immstudios/nebula) — **ARCHIVED** (GPL-3.0, 20★, last push
  2023-04-26). Current search results still recommend it as an open MAM; it is dead. Do not adopt.

**Implication for Globant, restated precisely:** the accurate claim is not "MAM is a build" but
"**the catalogue is a build; the plumbing is not.**" Asset *movement* can be assembled from
`sofie-package-manager` (MIT) and the pipeline in `repos/foundations.md`; the searchable
asset/metadata/rights **catalogue** is still the custom, high-margin deliverable, because every
permissive option stops short of it and the one maintained full MAM is AGPL. That is a sharper and
more defensible pitch than the previous blanket statement.

## Ad serving and audience analytics — the monetization platforms

New on 2026-11-22 (second pass). This file had no row for the systems a media client uses to **sell**
inventory and **count** audiences, which is the other half of every broadcaster and publisher P&L.

| Platform | License | Repo | Stars | Forks | Last push | Use case |
|---|---|---|---|---|---|---|
| Revive Ad Server | GPL-2.0 | [revive-adserver/revive-adserver](https://github.com/revive-adserver/revive-adserver) | 1,522 | 618 | 2026-11-21 | **The only maintained open-source ad server**, and still actively pushed. Descendant of OpenX. Built for display/banner inventory — it is *not* a CTV/SSAI ad server, so do not propose it as one. |
| Eyevinn Channel Engine | Apache-2.0 | [Eyevinn/channel-engine](https://github.com/Eyevinn/channel-engine) | 134 | 34 | 2026-11-06 | Permissive FAST channel assembly with ad-break signalling. The one platform-shaped component in this plane that carries no copyleft obligation. |
| Matomo | GPL-3.0 | [matomo-org/matomo](https://github.com/matomo-org/matomo) | 22,046 | 2,944 | 2026-11-22 | Self-hosted web analytics; the GDPR-defensible Google Analytics replacement for a publisher. |
| Plausible | AGPL-3.0 | [plausible/analytics](https://github.com/plausible/analytics) | 29,912 | 1,945 | 2026-11-21 | Lightweight, cookie-free analytics. AGPL — deploy unmodified, integrate over its API. |
| PostHog | **MIT with a proprietary `ee/` carve-out** | [PostHog/posthog](https://github.com/PostHog/posthog) | 41,022 | 3,722 | 2026-11-22 | Product analytics with session replay and flags. The LICENSE file is MIT **except** everything under `ee/`, which has its own terms. Read as MIT-core, commercial-enterprise — closer to Directus/Strapi in this file's taxonomy than to Ghost. |

**Excluded after reading the licence, not before:** `countly/countly-server` presents as open source
in roundups, but its LICENSE.md is the **"Countly Lite License"** — a vendor licence, not an OSI one.
It does not belong in a permissive recommendation and is listed here only so the next pass does not
re-add it.

### This plane obeys this file's licence law exactly

The rule at the top of this file — **permissive at the pipeline, copyleft at the platform** — was
derived from generation and delivery repos. The monetization plane was researched independently this
pass and lands in precisely the same shape, which is the strongest confirmation the rule has had:

- **Permissive at the primitives:** Prebid (Apache-2.0, all three), SCTE-35 parsers (Apache-2.0/MIT),
  Druid, Pinot, Superset, Snowplow (all Apache-2.0), channel-engine (Apache-2.0).
- **Copyleft at the platforms:** Revive GPL-2.0, Matomo GPL-3.0, Plausible AGPL-3.0, PostHog's `ee/`.

The practical consequence is the same prescription: **assemble the ad stack from permissive
primitives you own, and keep any copyleft platform in a separate process behind its API.** There is
one genuine difference from the generation side. In generation, the permissive layer is where the
innovation is. Here the permissive layer is *infrastructure that already works* — Prebid was pushed
the day this was written — and the value Globant adds sits in the decisioning and creative layer
above it, which `agents/top.md` measured as empty.

## The accessibility layer of this plane — and the platform that is missing

Added 2026-11-22 (pass 3). The EAA does not only require a caption *file*; it requires the service
to deliver it and the player to expose it. That makes accessibility a **platform** question, not just
a tooling one — so it belongs in this file, not only in `agents/top.md`.

### Gap: there is no open collaborative subtitling platform — and there is a reason

This is the second structural gap this file records, alongside "there is no open broadcast MAM".

**Amara** was the open collaborative subtitling platform — the one every list still cites. Its own
about page continues to describe the project as AGPL. **It is not: Amara announced it was closing its
source code in January 2020**, and the code has been proprietary since. The docs that promise "the
source code to Amara is available on GitHub" are stale, and the ReadTheDocs build behind them has not
been rebuilt in roughly three years. No current repository or self-hosting path was found.

Do not promise a client a self-hosted Amara. The honest position: the *tools* for subtitling are
permissive and excellent (Subtitle Edit MIT, subaligner MIT, ttconv BSD-2), the *multi-user
workflow platform* around them does not exist in open source and has to be built. That is a scoped,
fundable engagement rather than a disappointment, and it is the strongest platform-shaped opportunity
in this plane.

### The one platform here with accessibility as a core service — verified in the source tree

| Platform | License | Repo | Last push | What was verified |
|---|---|---|---|---|
| Opencast | ECL-2.0 (Apache-derived, permissive) | [Opencast/opencast](https://github.com/Opencast/opencast) | 2026-11-22 | Already in the table above for lecture capture. **Re-examined this pass for accessibility, and it is the standout:** caption is a first-class service (`modules/caption-api`, `caption-impl`, `caption-remote`), with converters for **DFXP/TTML, WebVTT, SubRip and MPEG-7**, plus a transcription subsystem with engines for **Whisper, whisper.cpp and Vosk** — i.e. fully local ASR, no cloud dependency — alongside Google and Azure. Confirmed by listing the repo tree, not from documentation. |

For a client that needs an auditable captioning pipeline on permissive licences, this is the shortest
path in the whole KB: Opencast already has the service, the formats and local Whisper wired in. What
it lacks is an **IMSC** converter (DFXP is the older TTML profile) — which is exactly the hole
`sandflow/ttconv` fills as a sidecar.

### Accessibility capability of the rest of this table — stated honestly

The remaining platforms carry caption *files* as assets without treating conformance as a feature.
MediaCMS and PeerTube both accept subtitle uploads and serve them; neither validates them, neither
handles audio description as a distinct track, and both are AGPL-3.0 — so they are deploy-and-
integrate, not fork-and-embed. Jellyfin has the richest client-side subtitle handling of the group
and is GPL-2.0.

### The player tier — where the duty is actually discharged

| Component | License | Repo | Last push | Role |
|---|---|---|---|---|
| Able Player | MIT | [ableplayer/ableplayer](https://github.com/ableplayer/ableplayer) | 2026-11-20 | The accessible player: audio description via a described `<source>` or a WebVTT `descriptions` track, and sign language in a second synchronized player. MIT, so it can be embedded in client code directly. |
| dash.js | BSD-3-Clause | [Dash-Industry-Forum/dash.js](https://github.com/Dash-Industry-Forum/dash.js) | 2026-11-22 | DASH reference player, accessibility track selection. |
| axe-core | **MPL-2.0** | [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | 2026-11-16 | Automated conformance checking of the player *UI*. MPL-2.0 is file-level copyleft: ship it unmodified and the client's own code stays closed. |

The FCC's caption-display-settings rule (compliance date **2026-08-17**) is judged on four factors —
proximity, discoverability, previewability, and consistency/persistence. Those are properties of the
player UI, not of the caption file. A pitch that only promises machine captions does not answer this
rule at all; Able Player plus an axe-core gate does.

## The preservation & repository tier — added 2026-11-22 (pass 4)

The platform layer for archives. This KB already recorded that **there is no open broadcast MAM**
(see the gap section above); that remains true. What does exist — and what this file had no row for —
is the **library/archive** repository tier, which is mature, standards-based, and the natural host
for a media archive that has to survive longer than any vendor.

| Platform | License | Stars / forks | What it is | Customizable with AI? |
|---|---|---|---|---|
| [Fedora (fcrepo)](https://github.com/fcrepo/fcrepo) | **Apache-2.0** | 255★ / 138f | Durable repository core with a linked-data API. Built to outlive its own software. | Yes — permissive, API-first; embeddings and enrichment attach cleanly alongside it. |
| [Archivematica](https://github.com/artefactual/archivematica) | **AGPL-3.0** | 527★ / 136f | The reference **OAIS-conformant** preservation pipeline: ingest → normalize → package → store. | Yes, as an integrated system. AGPL means the obligation follows a networked deployment. |
| [ArchivesSpace](https://github.com/archivesspace/archivesspace) | **ECL-2.0** | 449★ / 255f | Archival description, accessioning and public access. 255 forks on 449 stars — institutions run it. | Yes — ECL-2.0 is Apache-2.0-shaped and permissive in practice. |
| [Islandora](https://github.com/Islandora/islandora) | **GPL-2.0** | refs=1659 (stars unavailable — see note) | Drupal front end over Fedora: the "repository with a website" option. | Yes, as a deployed system; GPL-2.0 constrains redistribution of derivatives. |

### This tier obeys this file's licence law — with one exception that matters

This file's standing rule is **permissive at the pipeline, copyleft at the platform**. It holds again:
Archivematica is AGPL, Islandora GPL-2.0. The exception is the important part — **Fedora is
Apache-2.0**, which makes it the one platform in this tier you can build a client-owned product
*around* rather than merely *deploy*. It is also the quietest: 255 stars, 138 forks. A fork ratio of
1.8 is what real infrastructure looks like, and it is why star count is the wrong way to choose here.

**Note on Islandora's numbers.** `search/repositories` returns nothing for `Islandora/islandora`
while `git ls-remote` returns 1659 refs. The repository plainly exists and is substantial; the search
index simply does not have it. Stars are recorded as unavailable rather than guessed. This is the
fifth time this KB has measured that false negative — **existence is `ls-remote`, full stop.**

### The gap, stated plainly: nothing here was built for broadcast

Every platform above comes from the library, museum and university-archive world. They model
*objects and descriptions*, not **frames, timecode, essence and carriage**. There is no open platform
that does both — OAIS-grade preservation *and* broadcast-grade media handling. That is a real,
measured hole in the open landscape and the reason `compose/patterns.md` P14 assembles the archive
path from a permissive repository core plus the conformance tooling in `repos/foundations.md`,
instead of naming a product. If a client already runs Archivematica or ArchivesSpace, integrate; if
they are starting clean and want to own the result, start at Fedora.

## The identification & catalogue tier — added 2026-11-22 (pass 5)

The platforms that answer *"which asset is this, and what do we know about it?"* This tier was absent
from this file entirely.

| Platform | Licence (verified) | Stars / forks | Last push | What it is, and the honest limit |
|---|---|---|---|---|
| [beets](https://github.com/beetbox/beets) | **MIT** (`LICENSE`, 1079 B) | 15,972★ / 2,207f | 2026-11-22 | Catalogue manager with a real plugin API; ships MusicBrainz lookup **and** Chromaprint fingerprinting. Audio-only, CLI-first, single-user by design — it is a **library spine, not a multi-tenant service**. |
| [MusicBrainz Server](https://github.com/metabrainz/musicbrainz-server) | **GPL-2.0-or-later** (`COPYING.md`; `leaflet` BSD-2) | 1,114★ / 347f | 2026-11-19 | The open music-metadata encyclopedia. The *database* is the asset; self-hosting the server is a real operation, not a weekend. |
| [Picard](https://github.com/metabrainz/picard) | GPL-2.0 (`COPYING.txt`, 17983 B) | 5,398★ / 479f | 2026-11-19 | Desktop tagger: AcoustID fingerprint → MusicBrainz identity. The working **proof** that the ID→metadata join is solvable with open parts. Desktop, not a service. |
| [ListenBrainz](https://github.com/metabrainz/listenbrainz-server) | GPL-2.0 (`LICENSE`, 18205 B) | 1,077★ / 402f | 2026-11-22 | Open listening-history + recommendation data. Ratio 2.7 = genuinely deployed. |
| [ISCC Web](https://github.com/iscc/iscc-web) | Apache-2.0 | 9★ / 4f | 2026-11-09 | HTTP service around ISO 24138 content codes. A **deployment template**, not a platform — treat it as the 200 lines you would otherwise write. |

### This tier obeys this file's licence law — and names the exception precisely

The law this file records (*permissive at the pipeline, copyleft at the platform*) holds for all three
MetaBrainz platforms: **GPL-2.0 across the board.** The exception is **`beets`, which is MIT at
15,972 stars** — the second MIT platform-tier entry this KB has found (cf. T10), and the more useful
of the two, because it sits exactly where an identification build starts.

**Scoping consequence, stated plainly:** a client product can embed and extend `beets` without
copyleft reaching the product. It cannot do that with MusicBrainz, Picard or ListenBrainz — those are
**services you run and integrate with**, not code you ship. For a music or archive engagement, that
is the single most important line in this file.

### Gap: there is no open rights-management or royalty platform — and the reason is licensing, not neglect

Measured this pass, not inferred: `music royalty accounting` returns **14 results whose top six hold
zero stars between them**, four of them with no licence at all. `rights management media stars:>=50`
returns five hits, **four of which are keyword collisions** (including a DRM-circumvention toolkit —
do not carry it, do not cite it).

So there is no Odoo-of-royalties, no OpenMRS-of-rights. This KB has met this shape before: in
healthcare, the absence of a permissive revenue-cycle platform turned out to be a **licensing
impossibility**, because the output of the process must be expressed in proprietary CPT codes. Media
is the same trap in a different costume:

- **ISRC** (recordings) — IFPI via national agencies. **ISWC** (works) — CISAC. **ISAN** — ISAN-IA.
  **EIDR** — membership association. **CWR** — CISAC society membership.
- A royalty statement is *expressed in those identifiers*. The obligation travels with the content,
  not the code.
- Therefore a royalty platform cannot be bought open **or** built open end to end, and its open layer
  starved: the only two CWR implementations have been dead since **2015** and **2018**.

**This does not close the business — it relocates it**, exactly as healthcare's pass concluded. The
client already pays for the registry memberships. Globant builds the **attribution and judgment layer
on top**, and the deliverable with margin is the rules/attribution logic the client owns, versions and
audits. **What must never be promised is an "all open source" rights or royalty platform.**

The one genuinely open identifier is **ISCC** (ISO 24138:2024, Apache-2.0 implementation) — usable as
the *internal* join key, never as the identifier a client's partners will already recognise. A
26-star reference implementation is a standards-backed bet, not an installed base.

### Gap: the rights-reservation surface has no platform at all

The declaration formats are real and permissive (`ai.robots.txt` MIT 4,265★, TDMRep, RSL 1.0), but
there is **no platform that manages reservations across a catalogue** — no console, no audit trail, no
per-asset policy store. The library for *honouring* reservations (`Spawning-Inc/datadiligence`, MIT)
has been **dormant since 2024-10-09**, and the settlement layer (`pay-per-crawl`) is a measured zero.
See `compose/patterns.md` **P15**.

## How to add the AI layer

1. Deploy the platform **unmodified** — this preserves your license position for AGPL/GPL bases.
2. Integrate over its REST/GraphQL API from a separate service you own.
3. Put agents (`agents/top.md`) in that service; keep model weights and prompts on your side of the line.
4. Emit C2PA Content Credentials on every generated asset (`compose/patterns.md`, Pattern 1) — in the
   EU, South Korea, Vietnam and India this is now a legal requirement, not a nice-to-have.

## The production-pipeline tier — added 2026-11-25 (pass 6)

The systems a studio actually runs to track shots, versions, tasks and renders. This is the tier the
agents of `agents/top.md` pass 6 would sit on, and the tier where this file's licence law gets its
**third** category.

All rows verified 2026-11-25: existence by `git ls-remote`, stars / forks / `pushed_at` / SPDX from
`search/repositories`, licences read from the file where the API returned `NOASSERTION`.

| Platform | Licence (verified) | Stars / forks | Last push | What it is |
|---|---|---|---|---|
| [cgwire/kitsu](https://github.com/cgwire/kitsu) | **AGPL-3.0** | 776★ / 190f | 2026-11-25 | Collaboration platform for animation and VFX production — the closest thing to an open ShotGrid |
| [cgwire/zou](https://github.com/cgwire/zou) | **AGPL-3.0** | 203★ / 148f | 2026-11-24 | Kitsu's API server. Fork ratio **1.4** — the lowest in this file, meaning people *deploy* it |
| [cgwire/gazu](https://github.com/cgwire/gazu) | LGPL-3.0 | 98★ / 67f | 2026-11-24 | Python client for the Kitsu/Zou API — **the integration surface, and weaker copyleft than the platform** |
| [cgwire/kitsu-docker](https://github.com/cgwire/kitsu-docker) | Apache-2.0 | 60★ / 37f | 2026-11-24 | Containerised deployment |
| [ynput/ayon-core](https://github.com/ynput/ayon-core) | Apache-2.0 | 80★ / 93f | 2026-11-25 | AYON pipeline client core. Fork ratio **0.86 — more forks than stars**, the strongest deployment signal in this file |
| [ynput/ayon-backend](https://github.com/ynput/ayon-backend) | ⚠️ **FSL-1.1-ALv2** (3,744 B) | 40★ / 40f | 2026-11-25 | **The AYON server. Source-available, not open source** — see below |
| [ynput/ayon-frontend](https://github.com/ynput/ayon-frontend) | ⚠️ **FSL-1.1-ALv2** (3,744 B) | 31★ / 45f | 2026-11-25 | The AYON web UI. Same licence as the backend |
| [ynput/ayon-launcher](https://github.com/ynput/ayon-launcher) | Apache-2.0 | 55★ / 29f | 2026-11-25 | Desktop launcher |
| [quadproduction/quadpype](https://github.com/quadproduction/quadpype) | MIT | 10★ / 1f | 2026-11-25 | **MIT** pipeline for 2D/3D/VFX productions — an OpenPype-lineage fork, tiny but permissive and active |
| [tumblehead/TumblePipe](https://github.com/tumblehead/TumblePipe) | MIT | 31★ / 2f | 2026-11-25 | A small studio pipeline for animation/VFX in Houdini. Owner-sized and honest about it |

**DCC integrations for AYON, all Apache-2.0 and all pushed within days of this pass:**
[ayon-blender](https://github.com/ynput/ayon-blender) (20★), [ayon-houdini](https://github.com/ynput/ayon-houdini)
(18★), [ayon-python-api](https://github.com/ynput/ayon-python-api) (17★),
[ayon-shotgrid](https://github.com/ynput/ayon-shotgrid) (15★),
[ayon-kitsu](https://github.com/ynput/ayon-kitsu) (14★),
[ayon-resolve](https://github.com/ynput/ayon-resolve) (13★).

### Render-farm platforms

| Platform | Licence | Stars / forks | Last push | Note |
|---|---|---|---|---|
| [AcademySoftwareFoundation/OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) | **Apache-2.0** | 1,010★ / 273f | 2026-11-23 | Deploy unmodified; the only permissive farm manager at this scale |
| [CGRU/cgru](https://github.com/CGRU/cgru) | LGPL-3.0 | 302★ / 117f | 2026-10-18 | CGRU/AFANASY |
| [uberware/sqi](https://github.com/uberware/sqi) | **AGPL-3.0** | 44★ / 1f | 2026-11-25 | 2026 entrant. AGPL — a hosted render service built on it is a network-copyleft question |

### ⚠️ This tier obeys this file's licence law — and adds a third category to it

The law as this file has carried it: **permissive at the pipeline, copyleft at the platform.** Five
planes upheld it. This tier upholds it *and extends it*:

- **Permissive at the pipeline** — ✅ emphatically. The ASWF substrate under this tier is 19 code
  projects over 100★, all Apache-2.0/BSD-3 (`repos/foundations.md`), and every AYON *client* and DCC integration is Apache-2.0.
- **Copyleft at the platform** — ✅ Kitsu and Zou are **AGPL-3.0**; the independent farm managers are
  **LGPL-3.0** and **AGPL-3.0**.
- **New: delayed-open at the platform** — ⚠️ AYON's server and web UI are **FSL-1.1-ALv2**
  (*Functional Source Licence, ALv2 Future Licence*): source-available now, Apache-2.0 only after a
  delay. **This is not an OSI-approved open-source licence.**

**The practical trap, stated for a proposal.** "AYON is Apache-2.0" is true of everything a developer
touches and false of the server a client would deploy. The licence boundary runs *inside one product*,
between the clients (Apache-2.0) and the service (FSL). Before any AYON engagement, read
`ayon-backend/LICENSE` and decide deliberately — and note that `gazu` (LGPL-3.0) is deliberately
weaker copyleft than the Kitsu platform it talks to, which is the vendor telling you exactly where
the intended integration seam is. **Use it.**

### ⛔ Archived — do not start new work here

| Repo | Licence | Stars / forks | Last push | Status |
|---|---|---|---|---|
| [ynput/OpenPype](https://github.com/ynput/OpenPype) | MIT | 301★ / 118f | 2024-09-18 | **ARCHIVED.** Superseded by AYON. The most-starred pipeline in this lineage is the dead one — a listicle will still recommend it |

### Gap: there is still no open broadcast MAM — and now we can say *why* precisely

The gap recorded earlier in this file stands, and this pass sharpens it. The production world has
**three** maintained open asset platforms (Kitsu AGPL, AYON split-licence, quadpype MIT) plus a
permissive asset-resolution *standard* (`OpenAssetIO`, 353★, Apache-2.0). None of them is a broadcast
MAM: they are built around **shots, tasks and versions**, not around **programmes, rights windows and
playout**. The vocabulary is wrong, not the maturity. A client wanting a MAM cannot be handed Kitsu;
a client wanting shot tracking should never be sold a MAM build.

### How to add the AI layer to this tier, specifically

The generic four-step recipe in **§ *How to add the AI layer*** above applies unchanged. Two
additions this pass measured, continuing its numbering:

5. **Put the agent on the Apache-2.0 client, never on the copyleft server.** For Kitsu that means
   `gazu` (LGPL-3.0, 98★); for AYON that means `ayon-core`/`ayon-python-api` (Apache-2.0) and
   **not** `ayon-backend` (FSL).
6. **Prefer `OpenAssetIO` (Apache-2.0) as the agent's view of "what is an asset"** rather than a
   platform's own schema — it is the one layer here designed to be vendor-neutral, and it keeps the
   build portable between Kitsu, AYON and a studio's in-house tracker. The MCP bridge for it exists
   and has **one star** (`OpenAssetIO/openassetio-mcp`); see `compose/patterns.md` Pattern 17.

## The audience & personalization tier — added 2026-11-25 (pass 7)

The platforms a media client would **run** to recommend content, test whether the recommendation worked,
and count the audience. Pass 2 added the ad-serving and web-analytics platforms (Revive, Matomo,
Plausible, PostHog — still in the table above, not repeated here). This tier is the demand side.

| Platform | License | Repo | Stars | Forks | Last push | Use case |
|---|---|---|---|---|---|---|
| Jellyfin | **GPL-2.0** | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | 59,763 | 5,878 | 2026-11-25 | The only mature open media server with a real catalogue, user profiles and watch history — **the realistic test bed for a recommender before it touches a client's production OTT stack.** GPL-2.0: deploy it, integrate over its API, do not fork it into a product. |
| Umami | **MIT** | [umami-software/umami](https://github.com/umami-software/umami) | 40,358 | 8,656 | 2026-11-25 | **The only large self-hosted analytics platform that is genuinely MIT** — Matomo is GPL-3.0, Plausible AGPL-3.0, PostHog MIT-with-carve-out. For a publisher that needs to *modify* its analytics platform, this is the one row in this file that permits it. |
| Redash | **BSD-2-Clause** | [getredash/redash](https://github.com/getredash/redash) | 28,902 | 4,647 | 2026-11-25 | Query + dashboard layer over the audience warehouse. Lighter than Superset and more permissive. |
| Cube | **Apache-2.0** by default (dual Apache-2.0 / MIT, `LICENSE` 254 B) | [cube-js/cube](https://github.com/cube-js/cube) | 21,294 | 2,210 | 2026-11-25 | Semantic layer: define "a view", "a unique viewer", "completion" **once**, so the recommender, the ad stack and the board deck cannot disagree. **The highest-leverage small platform in this plane** and the cheapest fix for the cross-platform fragmentation Deloitte names as the binding constraint. |
| Unleash | **AGPL-3.0** (`LICENSE` read, 34,523 B) | [Unleash/unleash](https://github.com/Unleash/unleash) | 14,342 | 933 | 2026-11-25 | Feature flags and staged rollout. **Widely mis-described as Apache-2.0 — it is not.** Run unmodified behind its API or choose Flagsmith. |
| Flagsmith | **BSD-3-Clause** | [Flagsmith/flagsmith](https://github.com/Flagsmith/flagsmith) | 9,879 | 659 | 2026-11-25 | Flags + remote config, self-hostable. **The most permissive real platform in this tier — the default recommendation for client work.** |
| GrowthBook | **MIT with an enterprise carve-out** (`packages/{back-end/src,front-end,shared/src}/enterprise`) | [growthbook/growthbook](https://github.com/growthbook/growthbook) | 8,659 | 919 | 2026-11-25 | The only one here with real statistics — CUPED variance reduction and sequential testing. **This is how you prove a recommender earned its keep** rather than asserting it. |
| Gorse | **Apache-2.0** | [gorse-io/gorse](https://github.com/gorse-io/gorse) | 9,928 | 931 | 2026-11-25 | A recommender **service** with REST/gRPC, not a notebook library — the only component in this plane that is deployable as a platform rather than assembled. Pushed on measurement day. |
| Trieve | **MIT** | [devflowinc/trieve](https://github.com/devflowinc/trieve) | 2,727 | 254 | 2026-01-25 | Search + recommendations + RAG + analytics in one Rust service. MIT and genuinely useful, but **10 months without a push — verify maintenance before proposing it.** |
| OP3 | **MIT** | [skymethod/op3](https://github.com/skymethod/op3) | 144 | 10 | 2026-11-25 | **The only open audience-measurement service in this file.** Podcast download analytics as an open prefix. Works because podcast delivery is an open HTTP download — see the gap note below. |
| iptv-org/epg | **Unlicense** | [iptv-org/epg](https://github.com/iptv-org/epg) | 3,560 | 561 | 2026-11-21 | EPG grabbers for hundreds of sources emitting XMLTV — programme metadata without a vendor feed. Public-domain dedication; **the legality of the underlying *streams* is a separate question from the data.** |

### ⚠️ This tier adds a FOURTH licence category to this file's taxonomy

The rule at the top of this file — **permissive at the pipeline, copyleft at the platform** — held for
generation, delivery, monetization, accessibility, preservation and identification. This tier is the
first that **partly breaks it**, and the exceptions are instructive:

1. **Copyleft at the platform, as expected:** Jellyfin GPL-2.0, Unleash AGPL-3.0, Matomo GPL-3.0.
2. **Permissive at the platform, breaking the rule:** **Flagsmith BSD-3-Clause, Umami MIT, Redash
   BSD-2-Clause, Gorse Apache-2.0, Trieve MIT.** Five permissive platforms in one tier — more than the
   rest of this file combined. The reason appears to be commercial rather than cultural: these products
   monetise **hosting**, not the licence, so they have no reason to use copyleft as a moat.
3. **MIT with a carve-out:** PostHog (`ee/`), GrowthBook (three `enterprise` directories).
4. **NEW — source-available, which is not open source at all:**
   [rudderlabs/rudder-server](https://github.com/rudderlabs/rudder-server) (4,520★, pushed on measurement
   day) is under the **Elastic License 2.0** (`LICENSE`, 3,793 B). **ELv2 forbids providing the software
   to third parties as a managed service** — which is precisely the systems-integrator model. It is
   excluded from the table above and named here so no later pass adds it. Use **Jitsu (MIT)** or
   **Snowplow (Apache-2.0)**.

This joins **delayed-open (FSL-1.1-ALv2, AYON — pass 6)** as the second non-OSI category this file has
had to carry. **Read the LICENSE file of every platform before it reaches a client proposal:** four of
the eleven rows above have a licence that a badge or an SPDX field reports incorrectly or not at all.

### Gap: there is no open audience-measurement platform for video, and podcasting shows exactly why

OP3 is the only open measurement *service* in this file, and it covers **podcasts**. That is not an
accident of community interest — it is structural:

- **Podcast delivery is an open RSS/HTTP download.** The observation point is the publisher's **own**
  redirect. No panel is required, and no gatekeeper can withhold it. So an open, privacy-respecting
  measurement service appeared, and the shared reference data that makes two counts comparable
  ([opawg/user-agents-v2](https://github.com/opawg/user-agents-v2), MIT, **more forks than stars**) is
  maintained collaboratively.
- **Television and streaming are not observable that way.** Measuring them requires either a
  **nationally representative panel** — which CIMM prices at **$110M/year minimum to operate** (see
  `intel/market.md` North America) — or **ACR against third-party content**, which in EMEA was
  **stopped by cease-and-desist** (see `intel/market.md` EMEA). So no platform exists at any star count.

**Prescription, and it is the honest one:** never propose an open-source *currency*. Propose the
client's **own** first-party audience platform — assembled from the permissive rows above — and prove
its value with media-mix modelling and controlled experiments rather than against a rating. Pattern 20.

**Two caveats to carry into any proposal:** OP3 states IAB v2 compliance as a **goal contingent on
sponsorship, not certification** — do not claim it is certified. And `growlfm/odl`, the alternative
open download-counting spec, **exists but has no licence file at all** (verified across six filename
probes while `README.md` returns 200). Use its specification, not its code.

## The live & delivery tier — added 2026-11-26 (pass 8)

> Running systems for contribution, origin, packaging and playout that a studio can deploy and then
> add an agentic layer to. All rows verified 2026-11-26 (`git ls-remote` + `search/repositories`,
> licence read from file wherever the API returned `NOASSERTION` or `NONE`).

| Platform | Repo | Licence | Stars | Last push | What you get |
|---|---|---|---|---|---|
| SRS | https://github.com/ossrs/srs | MIT | 29,457 | 2026-11-25 | Full streaming server: RTMP/SRT/WebRTC/HLS, clustering. **APAC-origin, MIT — the most permissive platform-tier option at scale.** |
| MediaMTX | https://github.com/bluenviron/mediamtx | MIT | 20,772 | 2026-11-25 | Single Go binary, SRT/RTSP/WebRTC/HLS in and out. The fastest credible starting point. |
| ZLMediaKit | https://github.com/ZLMediaKit/ZLMediaKit | MIT *(read)* | 17,729 | 2026-11-25 | C++11 media server, broad protocol coverage. **APAC-origin.** |
| LiveKit | https://github.com/livekit/livekit | Apache-2.0 | 22,396 | 2026-11-25 | Self-hostable WebRTC SFU + agents framework; the interactive/low-latency end. |
| OvenMediaEngine | https://github.com/OvenMediaLabs/OvenMediaEngine | **AGPL-3.0** | 3,309 | 2026-11-25 | Sub-second LL-HLS/WebRTC origin. **Note the rename** — guides still cite `AirenSoft/…`. |
| MistServer | https://github.com/DDVTECH/mistserver | **Unlicense (public domain)** | 521 | 2026-11-23 | Ingest/transcode/playout platform with **zero licence obligations**. |
| Ant Media Server | https://github.com/ant-media/Ant-Media-Server | **no root LICENSE** — open-core | 4,747 | 2026-11-23 | Ultra-low-latency WebRTC platform; Community vs Enterprise split. **Verify terms in writing.** |
| Jellyfin | https://github.com/jellyfin/jellyfin | GPL-2.0 | 59,765 | 2026-11-25 | Media server/library with transcoding and client apps. |
| Tvheadend | https://github.com/tvheadend/tvheadend | GPL-3.0 | 3,587 | 2026-11-25 | DVB/IPTV backend — the broadcast-input platform. |
| Eyevinn Channel Engine | https://github.com/Eyevinn/channel-engine | Apache-2.0 | 135 | 2026-11-06 | FAST/linear channel assembly from VOD. **EMEA-origin.** |
| Apache Traffic Server | https://github.com/apache/trafficserver | Apache-2.0 | 2,001 | 2026-11-25 | Caching proxy / CDN core — the self-hosted edge. |
| RDK Thunder | https://github.com/rdkcentral/Thunder | Apache-2.0 | 61 | 2026-11-25 | Set-top/device framework: the far end of the chain. |

### ⚠️ This tier **breaks** this file's licence law twice — the first plane in which it fails

This file's law has been "copyleft at the platform, permissive at the pipeline" since pass 2, with one
MIT exception. The live & delivery tier produces two exceptions at once, and one of them goes further
than MIT has ever gone:

- **`DDVTECH/mistserver` is public domain.** `COPYING.md`: "dedicated to the public domain… anyone can
  use MistServer for any purpose - including commercial purposes - without any restrictions." A
  platform-tier streaming server with **no obligations of any kind**. At 521★, almost nobody knows.
- **`ossrs/srs` and `ZLMediaKit` are MIT at 29,457★ and 17,729★** — platform-tier systems, not
  libraries, at the permissive end and at the top of the star rankings.

So in this tier the law is not merely bent, it is **inverted**: the most-adopted platforms are the
most permissive ones. The copyleft options (`OvenMediaEngine` AGPL-3.0, `Jellyfin` GPL-2.0,
`Tvheadend` GPL-3.0) are real but are *not* where the adoption is.

### ⛔ The two gates this tier cannot give you, no matter which platform you pick

Every platform above will ingest, transcode, package and deliver. **Neither of the following is
obtainable from any of them**, and both must be sourced commercially — see `repos/foundations.md`:

1. **Premium DRM.** The key/licence server for Widevine, PlayReady and FairPlay requires a signed
   agreement with Google, Microsoft and Apple respectively. ClearKey is the only fully-open DRM and
   no studio accepts it. There is **no open-source path to a Widevine L1 / HDCP premium service.**
2. **Codec patent rights.** The VVC, LCEVC, MPEG-H and AV1 reference implementations are permissive
   in copyright and explicitly grant **no** patent rights (`BSD-3-Clause-Clear` / "No PATENT
   LICENSE"). Pool royalties are a separate budget line.

### Gap: there is no open-source broadcast-grade **playout and channel origination** platform

Searched this pass and stated as a gap rather than left silent. `Eyevinn/channel-engine` (135★)
assembles FAST/linear channels from VOD and is the closest thing that exists; `MistServer` and `SRS`
do playout only in the streaming sense. Nothing open source provides broadcast playout with
as-run logging, secondary events, branding/graphics insertion and redundancy — the capabilities a
channel actually needs. This is the **second** structural MAM/playout gap this KB has recorded (the
first being the absent open broadcast MAM, passes 2 and 6), and it has the same cause: the buyers are
few, large, and already locked to vendors with certification obligations.

### Gap: no maintained open ATSC 3.0 stack, while the US transition runs

`libatsc3/libatsc3` and `Sony/libatsc3` both fail `ls-remote`. Only stale MIT forks exist (13★/2019,
12★/2023). See `intel/market.md` → North America for the deadline this sits under.

### How to add the AI layer to this tier, specifically

The agent layer here is a **measured zero** (`agents/top.md`, pass 8), so everything below is
unbuilt — which is the point:

1. **Start from MediaMTX or SRS** (both MIT) rather than an AGPL platform, so the agent you write
   stays yours.
2. **Instrument before you automate.** Join player-side QoE (`hls.js`/`shaka-player` events) to
   origin and edge logs; `Netflix/vmaf` (BSD-2-Clause-**Patent**, express patent grant) gives you an
   objective quality number an agent can act on.
3. **Give the agent the ladder, not the pixels.** Rendition selection, segment re-packing and origin
   failover are decisions; generative work belongs in the production plane (pass 6).
4. **Keep the DRM step out of the agent's reach.** It is a contractual boundary, and nothing in this
   plane's tooling can cross it.

---

## The trust & safety tier — added 2026-11-26 (pass 9)

The platform layer that decides whether content may be published, shown to a minor, monetised or
reported. Until this pass this file had **no row** for it, while `intel/market.md` had been
describing the obligations for three passes.

| Platform | Repo | Licence | ★ / forks | Last push | What it replaces |
|---|---|---|---|---|---|
| **ROOST Coop** | [roostorg/coop](https://github.com/roostorg/coop) | Apache-2.0 | 150★ / 55f | **2026-11-26** | The review console of a commercial T&S suite (Hive, ActiveFence, Checkstep). Dashboard, queues, routing, automatic enforcement rules, integrations — **self-hosted, so content never leaves the client's infrastructure.** |
| **ROOST Osprey** | [roostorg/osprey](https://github.com/roostorg/osprey) | Apache-2.0 | 511★ / 73f | 2026-11-23 | The rules engine. **Discord's production engine, donated.** |
| **Jigsaw Altitude** | [Jigsaw-Code/altitude](https://github.com/Jigsaw-Code/altitude) | Apache-2.0 | 44★ / 11f | 2026-06-21 | A whole T&S function for a platform too small to staff one. Explicitly designed for small platforms. |
| **Conversation AI Moderator** | [conversationai/conversationai-moderator](https://github.com/conversationai/conversationai-moderator) | Apache-2.0 | 208★ / 31f | 2026-06-22 | Machine-assisted human moderation for comment sections — the newsroom use case. |
| **Ozone** | [bluesky-social/ozone](https://github.com/bluesky-social/ozone) | dual MIT/Apache-2.0 | 548★ / 94f | 2026-11-23 | Labelling console for atproto. The only **stackable** model here: third parties publish labels, users subscribe. |
| **Draupnir** | [the-draupnir-project/Draupnir](https://github.com/the-draupnir-project/Draupnir) | Apache-2.0 (via REUSE) | 253★ / 30f | **2026-11-26** | Community management and moderation for Matrix. Successor to mjolnir. |
| **EU Age Verification app** | [av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) | **EUPL-1.2** | 309★ / 52f | 2026-11-07 | A commercial age-assurance vendor (Yoti, AU10TIX, VerifyMy). Published by the European Commission, with a ZKP design that reveals only whether the threshold is met. |
| **DSA Transparency Database** | [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | **GPL-2.0** | 55★ / 10f | 2026-11-25 | Nothing — it *is* the regulator's system. Read it to understand what a statement of reasons must contain. |
| **Marble** | [checkmarble/marble](https://github.com/checkmarble/marble) | **Elastic-2.0 — source-available, not open source** | 629★ / 97f | 2026-11-16 | A fraud/AML decision engine. Listed because it is good and widely recommended, and flagged because the licence class is wrong for a resold build. |

### ⚠️ This tier **breaks** this file's licence law — and the replacement is better

Since pass 2 this file has recorded that **the platform tier is copyleft** (PeerTube AGPL, MediaCMS
AGPL, Castopod AGPL, Funkwhale AGPL, Janus GPL, OpenMontage AGPL, Directus MSCL-1.0-GPL). In the trust &
safety tier, **every platform is Apache-2.0 or MIT**.

The exception is systematic, not random, and it rewrites the law into something that predicts rather
than describes:

> **The publisher sets the licence, not the layer.** An **operator** donating infrastructure it runs
> itself wants adoption and ships permissive (Discord → Osprey, Jigsaw → Altitude, Meta →
> content-review-filters, Bluesky → Ozone). A **vendor** protects a business model and ships
> copyleft or source-available (Marble → Elastic-2.0). A **public body** ships copyleft because
> reuse-with-reciprocity is its mandate (the Commission → GPL-2.0, EUPL-1.2).

Test it against this file's existing rows and it holds: PeerTube, Funkwhale and Castopod are
community/vendor projects, while **Sofie** — the MIT exception this file already flagged as unusual —
was commissioned by **NRK, an operator**. The law was right about the pattern and wrong about the
cause.

### Gap: there is no open age-gated **streaming** platform

Searched. The EU estate provides the age-verification *app*, the *verifier UI* and even a
**cinema** reference frontend, but **no open OTT/VOD platform integrates any of it**. None of the
platforms in this file's main table — PeerTube, MediaCMS, Owncast, Funkwhale, Castopod — has an
age-assurance hook at all. A Brazilian or EU streaming client facing ECA Digital or the DSA has to
have that integration built, and the pieces to build it with are all permissive or EUPL-1.2.
**This is the most concrete unbuilt thing in this file** — see `compose/patterns.md` Pattern 17.

### Gap: no open T&S platform speaks a statutory reporting format

Coop, Osprey, Altitude and Ozone all end at "enforcement action taken." None of them files a
CyberTipline report, a DSA statement of reasons, or an ANPD notification. The only artifacts that do
are [ello/ncmec_reporting](https://github.com/ello/ncmec_reporting) (7★, no licence, dead since
2022-03-29) and [afkzonagroup/rationale](https://github.com/afkzonagroup/rationale) (0★, Apache-2.0,
2026-11-22). **The gap between "we removed it" and "we told the regulator we removed it" is
unbuilt**, and it is the half with legal consequences.

## The theatrical & exhibition tier — added 2026-11-26 (pass 10)

This is the shortest tier in this file, and the shortness **is** the finding. Theatrical exhibition
is a ~$34.6bn channel (2025 box office, Futuresource) running on roughly 200,000 screens worldwide,
and it has **no open-source platform layer at all.** Not a weak one — an absent one.

| Platform | Licence | ★ / forks | Last push | What it is |
|---|---|---|---|---|
| [1105821037/CineTMS](https://github.com/1105821037/CineTMS) | Apache-2.0 | 5★ / 1f | 2026-07-30 | 影院自动化放映控制系统 — cinema automation and theatre management. **The only real open TMS candidate found, anywhere.** Apache-2.0 verified in its own `LICENSE` (11,357B). APAC-origin |
| [cth103/dcpomatic](https://github.com/cth103/dcpomatic) | GPL-2.0 | 175★ / 38f | 2026-11-24 | Not a platform, but the de-facto standard *application* of the tier: the tool festivals, distributors and post houses actually run to produce a DCP |
| [ClairMeta/ClairMeta](https://github.com/ClairMeta/ClairMeta) | **BSD-3-Clause** | 106★ / 30f | 2026-10-10 | The validation service a platform would wrap. The only permissively licensed component in the whole tier |
| [PostPerfection/kdmcourier](https://github.com/PostPerfection/kdmcourier) | AGPL-3.0 | 1★ / 0f | 2026-11-13 | KDM distribution for distributors — cinemas from FLM files, bookings. Two weeks old, 1 star. The nearest thing to a distribution platform |

Four rows, and three of them are libraries or applications rather than platforms. Compare the
trust & safety tier added in pass 9, which had a healthy permissive platform layer that arrived by
donation; this tier has nothing to donate.

### ⚠️ This tier does not merely break this file's licence law — it inverts it

The law stated at the top of this file is *permissive at the component, copyleft at the platform*.
Pass 8 recorded the first plane where it failed twice. **In the theatrical tier the inversion is
total**: the applications and distribution tools are GPL/AGPL, and the only permissive licences are
the validator and the codec substrate. The commercial consequence is concrete and belongs in the
first week of any engagement:

- **Validation, metadata and QC → can be built permissively** on `ClairMeta` (BSD-3) and
  `asdcplib` (BSD-3). This is also where the client's pain is highest, which is a fortunate
  alignment rather than a designed one.
- **Authoring and packaging → cannot.** `dcpomatic`/`libdcp`/`libsub` are GPL-2.0(+),
  `opendcp` GPL-3.0, `DcpToolkit` is MIT but 3★. Either contribute upstream, keep the copyleft
  boundary at a process boundary (a service the client calls, not a library they link), or rewrite on
  `asdcplib`.
- **Key management → does not exist.** 3 stars across the entire open estate.

### Gap: there is no open theatre management system, and the query proves why nobody noticed

`theatre management system cinema` returns **31 results** and `cinema ticketing platform` returns
**350** — and the ceiling across both is **12 stars**. They are student projects, bootcamp
capstones and portfolio pieces, in volume. The abundance is what has kept this gap invisible: a
search looks productive, and every result is a seat-booking form. The real artifacts of the tier —
**TMS, LMS, playout scheduling, KDM ingest, FLM (Facility List Message) exchange** — have, between
them, one 5-star Apache-2.0 repo.

The incumbents are entirely proprietary: GDC, Dolby (CineAsset / CineInspect), Unique, Barco, Sony.
**SMPTE's own `DPROVE2` DCP verifier is a member tool, not open source** — noted so nobody spends a
pass looking for its repository.

### Gap: no open cinema accessibility platform, under a nine-year-old US federal mandate

The DOJ's ADA Title III rule (published 2016-12-02) requires every US movie theatre with a digital
auditorium to **own and maintain** closed-captioning and audio-description equipment delivered to
the patron's individual seat, on a scaling table — 4 captioning devices and 1 audio-description
device for a single-auditorium site, 12 and 8+ for sixteen or more. `cinema accessibility app
captioning` returns **one repository, with zero stars.**

This is the **hardest version of pass 3's finding** anywhere in this KB. Pass 3 recorded a 56-star
ceiling for audio description under a statutory mandate and called it the largest unmet mandate in
media. Theatrical accessibility has a **0-star ceiling under a mandate nine years old**, and the
rule's own limiting clause explains the market precisely: theatres must have the *equipment*, but
the rule **does not require them to add captions or audio description to films not already
distributed with those features.** So the obligation sits on the exhibitor, the content duty sits
with the distributor, and the artifact that connects them — an accessibility track correctly
authored into the DCP and verified before the key is issued — **has no platform, open or
commercial, that treats it as a first-class object.** LATAM has gone further than the US here (see
`intel/market.md`: Brazil's IN 165/2022 and Mexico's new Federal Film and Audiovisual Act), with the
same zero tooling.

### How to add the AI layer to this tier, specifically

The chain is deterministic and already automated; what is missing is judgement *across* steps. Do
not put a model inside `asdcplib`. Put an agent above the pipeline:

1. **Ingest triage.** `ClairMeta` emits structured validation output per DCP. An agent reads 400 of
   those a week, clusters failure modes, and tells an operations team which are reissues, which are
   supplier-systematic and which are one-off — the pass-9 pattern of an agent over typed results.
2. **Key-window reasoning.** KDMs carry dated validity per screen. An agent that joins bookings to
   key windows and flags "this Thursday 19:40 screening has no valid key" is a small build against a
   daily operational risk with **no open competitor at all**.
3. **Accessibility conformance gate.** Check that mandated caption and audio-description tracks are
   present, correctly labelled and actually render, *before* the key ships. This is Pattern 29.

Full recipes: Patterns 28–30 in `compose/patterns.md`.

## Description, cataloguing & syndication platforms — measured 2026-11-26 (pass 11)

Pass 4 catalogued archival *repositories* as preservation systems. This section is the different
question a client actually asks: **what do we run that lets a human or an agent describe, catalogue
and then syndicate the asset?** Licences below are the verified file, not the API's guess.

### Newsroom & editorial systems — the plane's commercial centre, and it is all copyleft

| Platform | Repo | License | Stars / forks | Last push | What you get |
|---|---|---|---|---|---|
| Superdesk | https://github.com/superdesk/superdesk | **AGPL-3.0** | 760★ / 236f | 2026-11-23 | Sourcefabric's end-to-end newsroom: ingest, authoring, curation, archive, distribution. Python. The only serious open newsroom CMS |
| Superdesk Core | https://github.com/superdesk/superdesk-core | AGPL-3.0 | 32★ / 89f | 2026-11-25 | The backend you actually extend (note forks ≫ stars — a build-on repo) |
| Superdesk Newshub | https://github.com/superdesk/newsroom | GPL-3.0 | 24★ / 32f | 2026-11-23 | **Content distribution / syndication** store fed by Superdesk output — the closest open thing to a wire-service delivery tier |
| Wagtail | https://github.com/wagtail/wagtail | BSD-3-Clause | 20779★ / 4750f | 2026-11-26 | Django CMS. **The only permissive option in this table**, and the pragmatic base when AGPL is refused |

**The constraint to state in any proposal:** every purpose-built open newsroom system is AGPL or GPL.
If the client will not accept AGPL for a hosted service, there is **no open-source newsroom CMS for
them** — the honest answer is Wagtail plus custom editorial workflow, not Superdesk.

### Cataloguing & description systems

| Platform | Repo | License | Stars / forks | Last push | What you get |
|---|---|---|---|---|---|
| ArchivesSpace | https://github.com/archivesspace/archivesspace | **ECL-2.0** (`COPYING`, 748 B — Educational Community License, an OSI-approved Apache-2.0 variant) | 450★ / 255f | 2026-11-25 | Archival description **and a metadata authoring tool** — emits EAD, MARCXML, MODS, Dublin Core, METS |
| CollectiveAccess Providence | https://github.com/collectiveaccess/providence | GPL-3.0 | 389★ / 200f | 2026-11-25 | Cataloguing with **out-of-the-box PBCore support**; the configurable choice for AV collections |
| Omeka S | https://github.com/omeka/omeka-s | GPL-3.0 | 534★ / 179f | 2026-11-24 | **Dublin Core native** publishing platform |
| ↳ OAI-PMH Repository module | https://github.com/Daniel-KM/Omeka-S-module-OaiPmhRepository | GPL-3.0 | 5★ / 7f | 2026-10-05 | Exposes Omeka S items to harvesters **and appends IIIF `info.json` + manifest links to the Dublin Core records** — the single cheapest way to make a collection both harvestable and IIIF-viewable |
| Pinakes | https://github.com/fabiodalez-dev/Pinakes | GPL-3.0 | 95★ / 11f | 2026-11-25 | Library cataloguing app; the one real hit from `automatic cataloging library` |

### Repositories & discovery — the exposure tier

| Platform | Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|---|
| DSpace | https://github.com/DSpace/DSpace | BSD-3-Clause | 1116★ / 1509f | 2026-11-23 | Repository; **permissive**, and forks ≫ stars |
| Dataverse | https://github.com/IQSS/dataverse | Apache-2.0 (`LICENSE.md`, 10889 B) | 1080★ / 574f | 2026-11-24 | Repository for datasets; **permissive** |
| Blacklight | https://github.com/projectblacklight/blacklight | Apache-2.0 (`LICENSE`, 788 B) | 800★ / 254f | 2026-11-24 | Solr-backed **discovery UI**; permissive |
| Fedora | https://github.com/fcrepo/fcrepo | Apache-2.0 | 255★ / 138f | **2026-11-26** | Repository architecture with OAI-PMH support; permissive, pushed the day of this pass |
| VuFind | https://github.com/vufind-org/vufind | GPL-2.0 | 311★ / 404f | 2026-11-25 | Discovery layer |
| Islandora | https://github.com/Islandora/islandora | GPL-2.0 (`LICENSE`, 18092 B) | *not in the search index* — see method note in `repos/foundations.md` | — | Drupal + Fedora repository framework |
| ↳ Islandora documentation | https://github.com/Islandora/documentation | MIT | 112★ / 69f | 2026-11-25 | The citable, indexed companion repo |
| ↳ Islandora Metadata Committee | https://github.com/islandora-interest-groups/Islandora-Metadata-Committee | no licence file | 37★ / 42f | 2026-11-20 | Where the community's metadata mappings are argued out |

### IIIF — the one genuinely permissive, genuinely healthy sub-stack in this plane

| Platform | Repo | License | Stars / forks | Last push | Role |
|---|---|---|---|---|---|
| Mirador | https://github.com/ProjectMirador/mirador | Apache-2.0 | 625★ / 280f | 2026-11-25 | Multi-window IIIF viewer; comparison and annotation |
| Universal Viewer | https://github.com/UniversalViewer/universalviewer | MIT (`LICENSE.txt`, 1227 B — Wellcome, British Library, NLW) | 576★ / 210f | 2026-11-25 | Embeddable IIIF viewer |
| Cantaloupe | https://github.com/cantaloupe-project/cantaloupe | **NCSA** (`LICENSE.txt`, 1870 B — University of Illinois/NCSA Open Source License, BSD-style permissive) | 308★ / 124f | 2026-11-23 | IIIF **image server**; dynamic derivatives |
| Goobi viewer | https://github.com/intranda/goobi-viewer-core | GPL-2.0 | 27★ / 17f | 2026-11-20 | Presentation of digitised cultural assets |

Three of four IIIF components are permissive (Apache-2.0, MIT, NCSA) and all four were pushed within
six days of this pass. **IIIF is the recommendation when a client needs image/AV delivery with
structure and annotation and cannot take copyleft** — it is the exception to this plane's copyleft rule.

### Informed gaps — searched, and genuinely not there

- **VocBench 3** is real and BSD-3-licensed per the EU's SEMIC catalogue, and was the system used to
  manage **EuroVoc** — but it has **no canonical GitHub repository**. Searching `vocbench` returns
  only third-party Dockerfiles at 1-4★. Its home is outside GitHub; do not cite a GitHub slug for it.
- **ShowVoc**, the second platform the EU Publications Office runs alongside VocBench, has **no
  meaningful GitHub presence** — the top `showvoc` result is 0★.
- **pymarc** (MARC record handling in Python) is **archived on GitHub** at `edsu/pymarc` (259★, last
  push 2020-02-03). The live project is on GitLab at https://gitlab.com/pymarc/pymarc — the only one
  of the 60 URLs in this pass that returned HTTP 200 through curl. Cite the GitLab URL.
- **No open-source system was found that does IIIF delivery *and* OAI-PMH harvesting out of the
  box.** The Omeka S module above is the closest, and it is a 5★ module. Assembling that pair is
  integration work, not adoption.
- **No open implementation of EBUCorePlus tooling** was found beyond the ontology itself — the only
  Java port, `jebu-core`, targets the old EBUCore and died in 2018.

## Audio & music platforms — added 2026-11-26 (pass 12)

Real systems a client may already be running, that can be customised with AI on top. Note the
licence column harder than usual: in this plane the **applications** are copyleft almost without
exception, so "customise and ship" is a different proposition from "customise and operate".

| Platform | Repo | License | Stars | What it is | How AI layers onto it |
|---|---|---|---|---|---|
| **Ardour** | https://github.com/Ardour/ardour | GPL-2.0 | 5,459 | Full professional DAW with surround/Atmos-capable busses; Linux-first, used in broadcast post | Drive it over Lua/OSC for batch dialogue cleanup and conform; keep models out-of-process so the GPL boundary stays clean |
| **Audacity** | https://github.com/audacity/audacity | GPL-3.0 | 19,185 | The most-installed audio editor on earth; standard in newsroom and podcast workflows | Ships a plugin interface; the realistic AI pattern is a **sidecar service** (DeepFilterNet/Whisper) the editor calls, not in-tree model code |
| **EBU EAR Production Suite** | https://github.com/ebu/ear-production-suite | GPL-3.0-or-later | 126 | **The open object-based (ADM) production toolset** — VST plugins + renderer, Reaper-optimised | The only open route from a mix to a conformant ADM/BW64 deliverable. Automate the authoring, render with `bear`/`ebu_adm_renderer` |
| **Zrythm** | https://github.com/zrythm/zrythm | AGPL-3.0 + §7 terms | 3,223 | Modern DAW, active daily | Licence is declared by REUSE pointer — read `LICENSES/` before any derivative |
| **LMMS** | https://github.com/LMMS/lmms | GPL-2.0 | 10,736 | Pattern-based production suite | Generation models (YuE, ACE-Step) produce stems; LMMS is the arrangement surface |
| **Mixxx** | https://github.com/mixxxdj/mixxx | GPL-2.0+ | 7,445 | DJ and radio playout system | Beat/key analysis is built in; `basic-pitch` and `aubio` extend it |
| **MuseScore** | https://github.com/musescore/MuseScore | GPL-3.0 + font exception | 15,489 | Notation application with a very large install base | Pair with `basic-pitch` (audio→MIDI) and `verovio`/`music21` for score interchange |
| **beets** | https://github.com/beetbox/beets | **MIT** | 15,983 | Music library management, tagging, metadata | **The one permissive platform in this table.** Plugin architecture; the natural host for an AI cataloguing step — and the bridge to the description plane (p11) |
| **MusicBrainz Picard** | https://github.com/metabrainz/picard | GPL-2.0 | 5,408 | Reference music tagger over the MusicBrainz database | Pairs with the fingerprinting layer from pass 5 (Chromaprint/AcoustID) |
| **Sonic Pi** | https://github.com/sonic-pi-net/sonic-pi | MIT source, **GPLv3 by linkage** | 12,293 | Live-coding music environment; strong education footprint | Education engagements; note the real distribution obligation is GPLv3 |

**The pattern that works commercially in this plane.** Every application above except `beets` is
copyleft, so the safe architecture is the same one in all of them: **keep the AI out of the
application process.** Run models as a service, have the DAW or editor call it, and ship your own
code under your own terms. The permissive substrate for that service is in `repos/foundations.md` —
`sherpa-onnx`, `DeepFilterNet`, `speechbrain`, `spleeter`, `bear`, `libadm`.

**And the reverse warning:** if the client's ask is literally "a plugin in our Pro Tools rig", there
is no permissive plugin framework. `JUCE` is AGPL-3.0 or a paid commercial licence, and
`tracktion_engine` is the same model. That is a budget line, and it should appear in the proposal
rather than in the third sprint.

## The subscription & reader-revenue tier — added 2026-11-26 (pass 13)

Real, deployable platforms a client can run for the **subscriber** side of media revenue. Pass 2
covered ad serving; this covers identity, entitlement, billing and the publisher's conversion funnel.

| Platform | License | Repo | Stars | Last push | What it is |
|---|---|---|---|---|---|
| Kill Bill | **Apache-2.0** | [killbill/killbill](https://github.com/killbill/killbill) | 5,869 | 2026-11-26 | Subscription billing and payments platform: plans, trials, proration, invoicing, **dunning**. Plugin architecture for PSPs. The permissive anchor of this tier. |
| Keycloak | **Apache-2.0** | [keycloak/keycloak](https://github.com/keycloak/keycloak) | 38,060 | 2026-11-26 | Identity and access management — OIDC/SAML, federation, social login. The subscriber front door. |
| Hyperswitch | **Apache-2.0** | [juspay/hyperswitch](https://github.com/juspay/hyperswitch) | 45,917 | 2026-11-26 | Payments orchestration across PSPs, self-hostable, PCI-compliant posture. APAC-origin (Juspay, India). |
| SpiceDB | **Apache-2.0** | [authzed/spicedb](https://github.com/authzed/spicedb) | 7,243 | 2026-11-24 | Zanzibar-style permission database — the entitlement brain for territory, concurrency and device limits. |
| OpenMeter | **Apache-2.0** | [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | 2,471 | 2026-11-26 | Usage metering and aggregation; pairs with Kill Bill to keep the whole chain permissive. |
| **REMP** | **MIT** | [remp2020/remp](https://github.com/remp2020/remp) | 138 | 2026-11-25 | **The only open reader-revenue platform in existence.** Four services: SSO, Beam (events, conversions, segments), Campaign (offer/banner targeting on those segments), Mailer (newsletters, A/B). Docker-compose. Run in production by Denník N (Slovakia). |
| Lago | AGPL-3.0 | [getlago/lago](https://github.com/getlago/lago) | 10,922 | 2026-11-25 | Metering and usage-based billing. The most-starred billing platform here, and network copyleft. |
| flexprice | AGPL-3.0 | [flexprice/flexprice](https://github.com/flexprice/flexprice) | 6,874 | 2026-11-26 | Usage-based pricing and billing, self-host or cloud. |
| ZITADEL | AGPL-3.0 | [zitadel/zitadel](https://github.com/zitadel/zitadel) | 15,654 | 2026-11-25 | Identity infrastructure — the AGPL alternative to Keycloak. |
| Ghost | MIT | [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | 55,913 | 2026-11-26 | Publishing with **native memberships, subscriptions and newsletters**. Already in this file as a CMS; it belongs here too — it is the one mainstream MIT platform that ships a paid-membership funnel out of the box. |

### ⚠️ This tier obeys this file's licence law — and names the exception precisely

The law recorded across passes 2–12 is "permissive at the library, copyleft at the platform". Here it
holds at the billing tier (Lago, flexprice, Meteroid, keygate all AGPL) and **breaks cleanly at two
platforms**: Kill Bill is a full platform under Apache-2.0, and Ghost is a full platform under MIT.

The distinguishing factor is visible in both cases: Kill Bill and Ghost both monetise through a
**hosted service run by the project's own company**, and neither needs copyleft to protect that,
because the moat is operations rather than source. Lago and flexprice sell the same software they
publish, so they use AGPL to make self-hosting-and-reselling unattractive. **The licence tracks the
business model, not the layer** — which is the sharpest version of this file's law so far.

### Gap: there is no open subscriber-management platform built for video

Searched `topic:subscription-management`, `topic:billing`, `topic:membership` and
`subscription paywall publisher` (6 results). Everything found is either **generic SaaS billing**
(Kill Bill, Lago, flexprice, Meteroid — built for API metering and seat-based plans) or **publisher
reader-revenue** (REMP). Nothing models what a video service actually sells:

- concurrent-stream limits and device registration,
- territory and windowing rights,
- offline-download entitlements with expiry,
- hybrid ad-tier/paid-tier plan switching,
- pause/win-back flows, which is where streaming churn is actually fought.

A video operator today assembles this from Keycloak + SpiceDB + Kill Bill and writes the media
semantics itself. **That assembled schema is the reusable asset, and it does not exist in the open.**

### Gap: the one open churn component is unlicensed and dead

[remp2020/pythia-tools](https://github.com/remp2020/pythia-tools) — churn-propensity aggregation over
REMP's Beam data — has **no licence file at all** (4★) and has not been pushed since **2023-03-20**.
The only open reader-revenue platform did build a churn layer; it is the single unusable piece of it.

### Correction to an earlier cycle of this file

Line ~553 of this file still lists "Directus BSL" in a summary of copyleft/source-available
platforms. **Directus is not BSL**, as the platform table above (line ~40) already records — it is
the **Monospace Sustainable Core License v1.0 (MSCL-1.0-GPL)**. Pass 13 read the licence in full;
its terms, including a professional-services permission and a four-year GPL-3.0 change date, are in
`repos/foundations.md`.

### How to add the AI layer to this tier, specifically

The agent layer here is a measured zero (13th consecutive plane — see `agents/top.md`), so every item
below is a build, not an integration:

1. **Dunning triage** over Kill Bill's failed-payment events — the most obviously automatable task in
   the plane, and `dunning agent` returns 57 repos with nothing above 200★.
2. **Churn-risk scoring** on `lifelines` (MIT) fed by REMP Beam events, replacing the dead
   `pythia-tools`.
3. **Entitlement reasoning** over a SpiceDB graph: "why can this subscriber not play this title in
   this territory on this device" is a question the graph can answer and no product asks.
4. **Cancellation-journey compliance** — see Pattern 13.1 in `compose/patterns.md`; the UK regime
   starts **1 January 2027**.

## The localization & translation-management tier — added 2026-11-26 (pass 14)

These are the Odoo-equivalents of this plane: complete, deployable, self-hostable systems that run a
localization programme end to end, and that AI can be layered **on top of** rather than replacing.
All are real products with real deployments — Weblate and Pontoon run the localization of major open
source estates, and Pontoon is Mozilla's production system.

| Platform | Repo | Licence | Stars | Forks | Pushed | Why it matters |
|---|---|---|---|---|---|---|
| **Weblate** | [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | GPL-3.0 | 6,185 | 1,392 | 2026-11-26 | The reference self-hosted continuous-localization server, with tight VCS integration. Highest-star platform in the tier and pushed the day of this pass. GPL-3.0: fine to deploy and to extend for a client; a derived work you distribute is GPL. |
| **Pontoon** | [mozilla/pontoon](https://github.com/mozilla/pontoon) | **BSD-3-Clause** | 1,680 | 620 | 2026-11-25 | Mozilla's own production localization platform. **The only permissively-licensed mature platform in this tier** — the default pick when the client must own and relicense the result. |
| **Lingo.dev** | [lingodotdev/lingo.dev](https://github.com/lingodotdev/lingo.dev) | Apache-2.0 | 5,400 | 812 | 2026-11-20 | Localization-engineering toolchain (CLI/CI oriented). Apache-2.0 core; connects to the vendor's paid engine, so check which half you are depending on. |
| **Tolgee** | [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) | ⚠️ Apache-2.0 **+ `ee/`** | 4,164 | 381 | 2026-11-25 | Developer- and translator-friendly platform. GitHub says `NOASSERTION`; the LICENSE file says **Apache-2.0 by default**, with everything under `ee/` and `/webapp/src/ee` under a separate enterprise licence. Usable — *better* than its badge implies. |
| **Traduora** | [ever-co/ever-traduora](https://github.com/ever-co/ever-traduora) | AGPL-3.0 | 2,140 | 224 | 2026-11-25 | Open translation-management platform. ⚠️ AGPL-3.0: offering it as a hosted service to a client's users triggers the source-offer duty. |
| **inlang** | [generaltranslation/inlang](https://github.com/generaltranslation/inlang) | MIT | 2,012 | 184 | 2026-11-24 | Git-based translation management — the memory and the review history live in the repo. MIT, actively pushed. |
| **Mojito** | [box/mojito](https://github.com/box/mojito) | Apache-2.0 | 389 | 73 | 2026-11-09 | Box's continuous-localization automation platform. Apache-2.0, real corporate maintenance, string-centric. |
| **Localess** | [Lessify/localess](https://github.com/Lessify/localess) | MIT | 75 | 20 | 2026-11-25 | Translation management **plus** CMS in one — unusual and directly relevant to a publisher. MIT, small, current. |
| **Texterify** | [txty-io/texterify](https://github.com/txty-io/texterify) | ⚠️ **BSL 1.1** | 203 | 17 | 2026-10-09 | ❌ **Do not build on this.** See the licence table below. |
| **Serge** | [serge-community/serge](https://github.com/serge-community/serge) | ⚠️ "same terms as Perl 5.10.0" | 228 | 48 | 2024-06-13 | Continuous localization, originally from Evernote. Dormant since mid-2024 and the grant is prose, not SPDX. Reference architecture only. |

### ⚠️ Four platforms, four different licences, one identical GitHub label

Every one of the four rows below is reported by the GitHub API as **`NOASSERTION`**. They are not
remotely the same thing, and the spread runs from *more* permissive than advertised to effectively
proprietary. All four licence files were fetched and read on 2026-11-26.

| Repo | GitHub API says | The LICENSE file actually says | Can Globant build on it? |
|---|---|---|---|
| [tolgee/tolgee-platform](https://github.com/tolgee/tolgee-platform) | NOASSERTION | Apache-2.0 by default; `ee/` and `/webapp/src/ee` under `ee/LICENSE` | **Yes**, outside the `ee/` directories. The label understates it. |
| [txty-io/texterify](https://github.com/txty-io/texterify) | NOASSERTION | **Business Source License 1.1**, *Additional Use Grant: **None***, four-year change date | **No.** BSL with no use grant is proprietary until the change date. |
| [serge-community/serge](https://github.com/serge-community/serge) | NOASSERTION | "the same terms as Perl 5.10.0" → Artistic-1.0 / GPL-1.0-or-later dual | Legally yes, but the grant is unparseable prose and the project is dormant. |
| [dlsandy/Transub](https://github.com/dlsandy/Transub) | NOASSERTION | "MIT License **(Core)**" — with `_advanced/`, "Pro algorithms" and **prompts** excluded | Partially. The MIT half is real; the half that works is not. |

**Rule: `NOASSERTION` is never a verdict. It is an instruction to open the file.** Reading it costs
one request and changes the answer in both directions — it *cleared* Tolgee for use and it
*disqualified* Texterify, and no badge, SPDX field or SBOM scan distinguishes the two.

### A new licence category for this KB: the prompts are the proprietary asset

Pass 12 recorded that a licence can belong to the **compilation** rather than the repository
(Chromaprint: MIT source, LGPL as a whole). `dlsandy/Transub` adds a category that only exists in
the AI era. Its LICENSE reads, verbatim:

> *Transub Pro algorithms, prompts, and the closed module shipped as `_advanced/` are NOT licensed
> under MIT. See LICENSE-PRO and NOTICE.*

**The code is MIT and the prompts are not.** In a repo whose product *is* a prompt chain, that
inverts the usual assumption: the source tree scans clean, every `.py` file is MIT, an SBOM reports
no issue — and the asset that makes the tool work is withheld. Clone it and you have an engine with
the tuning removed.

**Rule, generalisable to all twelve industries: for any AI-era repository, grep the LICENSE and
NOTICE for `prompt`, `model`, `weights` and `Pro` before accepting the badge.** A permissive licence
over code says nothing about the artefacts the code loads.

## The out-of-home, signage & retail-media plane — measured 2026-11-26 (pass 15)

The customisable-platform question for this plane has an unusually clean answer: **three permissive
CMSs you can put AI on top of, one copyleft family you cannot ship closed, and no retail-media
platform at any licence.**

| Platform | Licence | Stars | Last push | Customisable for AI-on-top? |
|---|---|---|---|---|
| [concerto/concerto](https://github.com/concerto/concerto) | **Apache-2.0** | 485\* | 2026-11-26 | **Yes — the Odoo-equivalent of this plane.** Rails + Docker, 18 years of deployment history, permissive |
| [screentinker/screentinker](https://github.com/screentinker/screentinker) | **MIT** | 281\* | 2026-11-26 | Yes, and multi-tenant already — the fastest route to a managed offering |
| [screenlite/screenlite](https://github.com/screenlite/screenlite) | **MIT** | 368\* | 2026-05-08 | Yes, but confirm the project is still moving (quiet ~6 months) |
| [xibosignage/xibo-cms](https://github.com/xibosignage/xibo-cms) | AGPL-3.0 | 520\* | 2026-11-24 | Technically the most capable and complete; **AGPL blocks a closed deliverable** |
| [garlic-signage/garlic-hub](https://github.com/garlic-signage/garlic-hub) | AGPL-3.0 | 151\* | 2026-11-22 | Only if SMIL interop is a hard requirement |
| [Screenly/Anthias](https://github.com/Screenly/Anthias) | GPLv2 + Commercial | 3,745\* | 2026-11-26 | Only under the commercial licence |
| **Retail media network** | — | — | — | **Nothing exists.** `retail media network` = 37 results, the only genuine hit a 3\* link-list. This is a greenfield build |

**The comparison that matters for a studio pitch:** healthcare has OpenMRS, education has Moodle, ERP
has Odoo — each a permissive, decade-old, deployable platform. Out-of-home *does* have its equivalent
in **Concerto** (Apache-2.0, 2008, pushed today), and almost nobody names it, because the search
results and the comparison blogs lead with Anthias and Xibo, which are the two least licence-friendly
options in the plane. **That gap between what ranks and what is usable is itself the finding.**

## The avails, windowing & distribution-rights tier — measured 2026-11-26 (pass 16)

**The headline for a studio engagement: there is no open-source rights-management platform.** Not a weak
one, not a dormant one — none. The systems that actually hold avails and deal terms in production are all
proprietary: **FilmTrack**, **Whip Media**, **Rightsline**, **FADEL**, **Vistex**. A search for
`content licensing rights platform` returns 11 repositories, whose on-topic entries are one GPL-2.0
TypeScript DRM experiment at 1 star and a commercial product's marketing repo at 0.

That changes the shape of the engagement. In every other plane in this KB the question is *which open
platform do we extend*. Here the question is **what do we build beside the incumbent**, and the answer
depends on its API surface.

### The substrate you actually compose from

Since no vertical platform exists, this plane is assembled from horizontal pieces. All verified
2026-11-26:

| Platform | Repo | Stars | Licence | Role in this plane |
|---|---|---|---|---|
| Open Policy Agent | https://github.com/open-policy-agent/opa | 12529* | Apache-2.0 | The window/territory decision engine. Rego expresses "title X, territory Y, date Z, deal D → permitted?" cleanly; this is the only credible answer to step 2 of the gradient |
| Cerbos | https://github.com/cerbos/cerbos | 4669* | Apache-2.0 | Same role, policy-as-config rather than policy-as-code; easier to hand to a rights analyst who is not an engineer |
| Apache Superset | https://github.com/apache/superset | 75692* | Apache-2.0 | Catalogue-composition reporting — the AVMSD 30% share, the Brazilian quota, window-gap exposure by territory |
| ERPNext | https://github.com/frappe/erpnext | 41645* | GPL-3.0 | Where deal and settlement records would land if the client wants one system of record. GPL-3.0 — raise before designing |
| Odoo | https://github.com/odoo/odoo | 56111* | **NOASSERTION** | Contract and subscription modules are the nearest ERP fit. Repo-level licence does not resolve to a single SPDX id; the community/enterprise split must be settled with counsel before it is proposed |
| Metabase | https://github.com/metabase/metabase | 50557* | **NOASSERTION** | Alternative to Superset for analyst-facing avails reporting; same licence caveat — the open-core boundary is the risk, not the code |

### Digital asset management: live, and not licensed for this

Avails records point at assets, so DAM is adjacent. Two real systems are actively maintained, and
**neither is usable under the MIT/Apache/BSD bar this KB works to**:

| Platform | Repo | Stars/Forks | Licence as published | Last push |
|---|---|---|---|---|
| Phraseanet | https://github.com/alchemy-fr/Phraseanet | 276*/106f | **GPL, version unspecified** — its own `LICENSE` reads "Licensed under GPL license" with no version | 2026-11-25 |
| ResourceSpace | https://github.com/resourcespace/resourcespace | 95*/29f | **Unresolved** — `license.txt` says only "Please see the documentation/licenses folder for all applicable licenses" | 2026-11-26 |

Both are **NOASSERTION** on the GitHub API, and this pass establishes *why* in each case, which is the
part a badge cannot tell you:

- **Phraseanet names a licence family without a version.** "GPL" is not a licence; GPL-2.0-only and
  GPL-3.0-or-later have materially different implications for a hosted deployment. An SBOM will happily
  record "GPL" and a reviewer will happily approve it.
- **ResourceSpace defers to a folder** — the compilation-owned licence pattern pass 8 recorded for
  `acoustid/chromaprint`. The effective licence is the *union* of whatever is in that directory, and the
  directory is not readable from an unauthenticated API call. Clone it and read the folder before
  quoting a licence to a client.

Open-source DAM built *specifically for media* is dead: `myabc/mediateca` (2015), `mymam/mymam` (2013),
`jcftang/hydradam` — WGBH's own — (2012). Nothing since.

### ⚠️ Kaltura's GitHub repositories no longer resolve

`kaltura/server` and `kaltura/platform-install-packages` — for a decade the standard citation for "the
open-source video platform" — both return **nothing from `git ls-remote`**. They are gone or no longer
public.

This KB has **never** cited Kaltura (checked: 0 mentions across all eight files), so there is nothing to
correct. It is recorded here so that no future pass, reaching for the obvious open-source video platform
from memory, writes a row that 404s. A decade-old reflex citation is exactly the kind of thing that
survives in a model's memory long after it stops being true on disk.

### Why "no vertical platform" is the sellable finding

A client in this plane already owns FilmTrack or Whip Media and is not replacing it. The opportunity is
**the layer beside it**: validated avails ingest, a window-decision service, and catalogue-composition
compliance reporting. API Evangelist published independent public-API profiles for both
`api-evangelist/filmtrack` (2026-10-30) and `api-evangelist/whip-media-group` (2026-11-01) — 0 stars, no
licence, and not code, but they confirm the thing that matters commercially: **the incumbents expose
public API surfaces**, so integration is a real design and not a hope.

## The development & production-management tier — added 2026-11-26 (pass 17)

The Odoo-equivalent question for this plane is: **is there a production-management platform you can
deploy, then put an agent on top of?** Measured answer: **no.** This is the thinnest vertical tier in the
KB — thinner than the "no open broadcast MAM" gap recorded earlier in this file.

### What exists

| Platform | License | Repo | Stars | Last push | Deployable today? |
|---|---|---|---|---|---|
| Open Shot Designer | **GPL-3.0** | [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | 47★ / 9f | 2026-11-16 | Partly. Broadest scope in the tier — lined script, shot list, storyboard, floor plan, scheduling, call sheets, crew/cast, budget, locations, continuity log, all in a browser tab. Single-author, 47 stars: pilot it, do not stake a studio on it. **GPL-3.0 → deploy unmodified and integrate over its boundary** |
| Beat | **GPL-3.0-or-later** | [lmparppei/Beat](https://github.com/lmparppei/Beat) | 368★ / 60f | 2026-11-02 | Yes, as an *authoring* app on macOS only. Mature and maintained, but it is a screenwriting editor, not a production platform |
| Trelby | GPL-2.0 | [trelby/trelby](https://github.com/trelby/trelby) | 354★ / 107f | 2025-10-21 | Yes, cross-platform authoring. Thirteen months without a push |
| CineSched + CineSpend | GPL-3.0-or-later / **MIT** | [ChrisTempel/CineSched](https://github.com/ChrisTempel/CineSched) · [ChrisTempel/CineSpend](https://github.com/ChrisTempel/CineSpend) | 15★ / 8★ | 2026-10-11 / 2026-10-06 | macOS only, and they are two separate apps — scheduling and budgeting do not share a model. CineSpend is **MIT** and is the only permissive budgeting code located anywhere in this plane |
| method-scheduling | **Apache-2.0** | [method-production-suite/method-scheduling](https://github.com/method-production-suite/method-scheduling) | 1★ / 1f | 2026-11-21 | Not yet. But it is **the only Apache-2.0 licence in the tier**, it covers breakdown → stripboard → day-out-of-days → reports, and it declares an open file format. **The one to watch**: a permissive licence on the right scope is worth more here than 47 stars on a GPL one |
| Open Gate | GPL-3.0 | [opengateapp/opengate](https://github.com/opengateapp/opengate) | 1★ / 1f | 2026-11-03 | Not yet. Widest single-project scope on paper (screenplay → breakdown → stripboard → call sheets → storyboards + budget), one star |

### 🚫 What looks like the answer and is not

[waooAI/waoowaoo](https://github.com/waooAI/waoowaoo) — **14,989★ / 3,232f, last push 2026-09-21** —
presents itself as the "industry-first industrial-grade full-pipeline AI film and TV production platform"
and is, by star count, 60× larger than anything else in this plane. **Its LICENSE file is the Elastic
License 2.0** (3,860 B, verified by reading). That is a source-available licence, not open source: ELv2
prohibits providing the software to third parties as a hosted or managed service and prohibits working
around its licence-key functionality. **A studio engagement delivered on top of it is the prohibited use
case.** The GitHub API reports only `NOASSERTION` here, so a metadata scan will not catch it.

This is the third distinct non-open "open" licence the KB has now recorded on a plane's largest artefact
(after Tencent Hunyuan's territorial community licence and the BSL on Directus) and it is the pattern to
check first whenever a plane has exactly one dominant repository.

### Gap: there is no open production-management platform, and the reason is structural

**The incumbents are wholly proprietary and they own the file formats:** Movie Magic Scheduling and
Budgeting, Showbiz, Gorilla, StudioBinder, Yamdu, SetHero, Croogloo; Wrapbook and Cast & Crew on payroll.
A production office's artefacts — the stripboard, the day-out-of-days, the call sheet, the budget
top-sheet — exist as proprietary formats, and the only interchange that is actually open is **Fountain, at
the script end, before any of the production data is created.**

That asymmetry is the whole finding. The open format sits at the *beginning* of the pipeline; every
artefact downstream of the breakdown is proprietary. So integration work in this plane is import-only:
you can read the script, and from there you are writing the model yourself. **Scope accordingly — this is
a build with a permissive front door, not a platform customisation.**

### Honest gap statement

A single Odoo-class candidate would change this tier completely, and none was found. Searched
2026-11-26: `open source film production scheduling breakdown call sheet github`,
`open source film production accounting budgeting payroll software github`, GitHub
`search/repositories` for `stripboard`, `script breakdown agent`, `call sheet agent`,
`production scheduling MCP`, plus the 27-term grep listed in `agents/top.md`. The directory sites
(SourceForge, Slashdot, G2) return only proprietary products for these categories. **If a client needs
production management, the correct answer is that the open base does not exist — say so and price the
build.**

---

## Book & scholarly-publishing platforms — measured 2026-11-26 (pass 18)

Real, running systems a client already operates or could be stood up on, with an agentic layer added
on top — the publishing equivalent of Odoo for ERP or OpenMRS for healthcare. All rows verified
2026-11-26 by reading the licence file and taking the last-commit date from a filtered clone.

**The deployment rule for this whole section, in one line:** every platform here is **GPL-3.0,
AGPL-3.0 or LGPL** — there is no permissive publishing *platform*. Globant's engagement model in
this plane is therefore **deploy, configure and extend as separate services**, not link into
proprietary code. The permissive components are the *conformance and rendering* libraries
(`repos/foundations.md`), which is where proprietary value can sit.

### Scholarly & academic publishing — the most-deployed open platforms on earth

| Platform | Repo | Licence (file) | Last commit | What it runs | Why it matters |
|---|---|---|---|---|---|
| **Open Journal Systems (OJS)** | https://github.com/pkp/ojs | GPL-3.0 (`LICENSE`) | 2026-11-26 | Journal submission → peer review → publication | **25,000+ journals worldwide.** The single largest installed base in this plane. Dominant in LATAM — see the opportunity in `intel/market.md` |
| **Open Monograph Press (OMP)** | https://github.com/pkp/omp | GPL-3.0 (`LICENSE`) | 2026-11-23 | Monographs, edited volumes, scholarly editions | Same PKP stack and workflow model as OJS, applied to books |
| **pkp-lib** | https://github.com/pkp/pkp-lib | GPL-3.0 (`LICENSE`) | 2026-11-23 | Shared framework under OJS/OMP | **Integrate here, not in OJS directly** — the stable seam for plugins across both |
| **PubPub** | https://github.com/pubpub/pubpub | LGPL (`LICENSE`) | 2026-11-24 | Drafting, peer review, journal and book hosting | **LGPL = weak copyleft**, the mildest licence of any platform in this plane. Where a client needs proprietary extension, this is the least constrained starting point |
| **Manifold** | https://github.com/manifoldscholar/manifold | GPL-3.0 (`LICENSE.md`) | 2026-11-19 | Scholarly monograph reading and annotation | University-press reading platform; strong annotation model |
| **Fidus Writer** | https://github.com/fiduswriter/fiduswriter | AGPL-3.0 (`LICENSE`) | 2026-11-12 | Collaborative academic authoring | AGPL — network copyleft applies if hosted for third parties |
| **Thoth** | https://github.com/thoth-pub/thoth | **Apache-2.0** (`LICENSE`) | 2026-11-25 | OA book metadata management, ONIX/MARC export | **The one permissive platform-adjacent system here.** EMEA (COPIM/UK). If metadata is the engagement, start here |

### Trade publishing, books & open textbooks

| Platform | Repo | Licence (file) | Last commit | What it runs |
|---|---|---|---|---|
| **Pressbooks** | https://github.com/pressbooks/pressbooks | GPL-3.0 (`LICENSE.md`) | 2026-11-25 | Book production on WordPress multisite; outputs PDF, EPUB and web from one source. Heavily used for open textbooks in NA higher education |
| **Calibre** | https://github.com/kovidgoyal/calibre | GPL-3.0 (`LICENSE`) | 2026-11-26 | Library management and format conversion; the de facto desktop standard, scriptable headless via `calibredb`/`ebook-convert` |
| **Sigil** | https://github.com/Sigil-Ebook/Sigil | GPL-3.0 (`COPYING.txt`) | 2026-11-25 | WYSIWYG EPUB editor — the tool a human remediator sits in front of |
| **Standard Ebooks tools** | https://github.com/standardebooks/tools | GPL-3.0 + **CC0** for `./se/data/templates` | 2026-11-25 | Production pipeline with a genuinely reusable CC0-dedicated template set |
| **Omeka S** | https://github.com/omeka/Omeka-S | GPL-3.0 (`LICENSE`) | 2026-11-24 | Digital collections and exhibits publishing — the archive-facing option |

### Reading, distribution & catalogue systems

| Platform | Repo | Licence (file) | Last commit | What it runs |
|---|---|---|---|---|
| **Thorium Reader** | https://github.com/edrlab/thorium-reader | **BSD-3-Clause** (`LICENSE`) | 2026-11-26 | Reference desktop reading app (EDRLab, France): EPUB, LCP, audiobooks, **and the accessibility behaviour the EAA expects of a reading system** |
| **Komga** | https://github.com/gotson/komga | **MIT** (`LICENSE`) | 2026-11-24 | Ebook/comic server with OPDS. **The only permissive reading server verified** |
| **Kavita** | https://github.com/Kareadita/Kavita | GPL-3.0 (`LICENSE`) | 2026-11-22 | Self-hosted reading server, broad format support |
| **Calibre-Web** | https://github.com/janeczku/calibre-web | GPL-3.0 (`LICENSE`) | 2026-11-22 | Web front end over an existing Calibre library — the fastest path to a browser-based catalogue |
| **Audiobookshelf** | https://github.com/advplyr/audiobookshelf | GPL-3.0 (`LICENSE`) | 2026-11-19 | Self-hosted audiobook and podcast server — the delivery end of any ebook→audiobook pipeline |
| **Open Library** | https://github.com/internetarchive/openlibrary | AGPL-3.0 (`LICENSE`) | 2026-11-26 | Bibliographic catalogue and work/edition identifiers; usable as an enrichment source |
| **KOReader** | https://github.com/koreader/koreader | AGPL-3.0 (`COPYING`) | 2026-11-25 | E-ink device reading application |

### Which platform to start from, by engagement type

| If the engagement is… | Start from | Licence consequence |
|---|---|---|
| Journal or scholarly workflow, incl. AI editorial policy | **`pkp/pkp-lib`** (plugin seam), deployed as OJS/OMP | GPL-3.0 — deploy and extend via plugins; keep proprietary models behind a service boundary |
| Scholarly platform needing proprietary extension | **PubPub** | LGPL — weak copyleft; the only platform here that tolerates linking |
| Book metadata, ONIX/MARC, catalogue distribution | **Thoth** + `titusz/onixcheck` + `chrisribal/onix-parser` | **Apache-2.0 / Apache-2.0 / MIT — fully permissive path, end to end.** The cleanest commercial route in this plane |
| Open textbook or multi-format book production | **Pressbooks** | GPL-3.0 — WordPress plugin model makes extension conventional |
| EAA backlist remediation at scale | **`w3c/epubcheck` + `daisy/ace` + Sigil for human fix-up** | **BSD-3 + MIT** for the automated layer; GPL-3 only for the desktop editor a human drives |
| Reading app or accessible reading system | **Thorium Reader** / `readium/*` | **BSD-3-Clause** — permissive, embeddable |
| Ebook/audiobook delivery to end users | **Komga** (MIT) or Audiobookshelf (GPL-3) | Komga if the product must stay proprietary |

## The sports & live-event plane — measured 2026-11-26 (pass 19)

**The shape of this layer, and it is worse than the M&E average.** This file already records that
M&E has no permissively-licensed turnkey platform comparable to Odoo. Sports is the extreme case:
there is **no open-source sports-media platform at all** — nothing that manages rights, schedules a
linear sports channel, runs a fan community or reconciles a rights payment. What exists splits into
two unrelated groups: **generic event/ticketing platforms** (healthy, copyleft, not sports-aware)
and **scoreboard overlay utilities** (tiny, permissive, genuinely useful). The middle is empty.

### Group 1 — Event & ticketing platforms (real systems, all copyleft)

| Platform | Repo | License | Stars | Forks | Last push | What it is |
|---|---|---|---|---|---|---|
| Hi.Events | https://github.com/HiEventsDev/Hi.Events | ⚠️ **AGPL-3.0 + §7(b) attribution** (file `LICENCE`, 35,725 B) | 4,201 | 760 | 2026-11-26 | Event management and ticket selling; actively developed. **The §7(b) clause requires you to retain their attribution** — read it before white-labelling |
| Attendize | https://github.com/Attendize/Attendize | `NOASSERTION` — treat as unresolved | 4,278 | 1,233 | 2024-08-20 | Ticket selling + event management (Laravel). **Dormant 2+ years** |
| Dreeve | https://github.com/dreeveapp/dreeve | AGPL-3.0 | 2,224 | 150 | 2026-11-25 | Self-hosted dashboard for sports and fitness data; the most active sports-adjacent platform found |
| Zammad | https://github.com/zammad/zammad | AGPL-3.0 | 6,150 | 1,112 | 2026-11-26 | General helpdesk — relevant because **no sports-specific fan-support system exists** |
| Frappe Helpdesk | https://github.com/frappe/helpdesk | AGPL-3.0 | 3,517 | 1,032 | 2026-11-25 | Same role, same caveat |

**Licence consequence for the studio.** Every usable platform in this group is AGPL-3.0, and
Hi.Events adds an attribution term on top. A client-facing deployment therefore means either
honouring AGPL §13 (publish the modified source of the hosted service) or keeping the platform at
arm's length behind an API boundary, with Globant's proprietary value in a separate service. This is
the same architecture this file recommends for the rest of M&E; sports does not offer an exception.

### Group 2 — Scoreboard & overlay utilities (permissive, tiny, and the honest finding is their size)

| Tool | Repo | License | Stars | Forks | Last push |
|---|---|---|---|---|---|
| sport-streamer | https://github.com/JimThatcher/sport-streamer | **MIT** | 31 | 3 | 2023-06-07 |
| Froggi | https://github.com/obfedder/Froggi | **MIT** | 12 | 1 | 2025-05-14 |
| fly-scoreboard (OBS overlay) | https://github.com/mmlTools/fly-scoreboard | GPL-2.0 | 12 | 10 | 2026-10-26 |

Three real tools, none above 31 stars, two dormant. **Fewer real rows beat padding:** these are the
only open scoreboard/overlay projects located, and their size *is* the finding — the graphics layer
of a live sports broadcast, which every regional broadcaster needs, is served by hobby projects.
The composable alternative is to drive overlays from `roboflow/sports` (MIT) output into a browser
source, which `compose/patterns.md` Pattern 18 sets out.

### Group 3 — Odds & market data (one entry, and it is a wrapper)

| Tool | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| odds-api | https://github.com/odds-api/odds-api | **Apache-2.0** | 41 | 2026-11-05 | OpenAPI spec, SDKs, MCP server and mocks for a **commercial** odds feed. Permissive client, paid data |
| soccerapi | https://github.com/S1M0N38/soccerapi | MIT | 182 | **2022-12-08** | The most-starred open odds scraper, **dead four years** |

### What does not exist — stated as gaps, not omissions

Searched this pass and **not found at any usable star level**:

- **No open-source sports rights-management or avails system.** Pass 16 built out the avails and
  windowing plane generally; nothing in it is sports-aware, and sports rights are the most
  fragmented in M&E (per-territory, per-competition, per-window, per-platform).
- **No open-source fan-engagement or fan-community platform.** The entire category tops out at
  **28 stars** with no licence (see `agents/top.md`). Clubs and leagues buy this; nobody has built it
  openly.
- **No open-source sports federation / league management system** (fixtures, officials, discipline,
  registrations) comparable to what OpenMRS is for health or Moodle for education.
- **No open-source officiating or VAR tooling.**
- **No sports-specific DAM.** The general M&E options already in this file apply unchanged.
- **Sportradar, Genius Sports and Stats Perform commercial terms are NOT verified** — no public
  pricing, nothing reachable. Treat as *not investigated, not free*.

**Why this matters for an engagement.** In every other plane this KB has mapped, the question is
*which* open platform to extend. In sports it is the opposite: the platform layer is the deliverable.
Globant can build the sports-aware layer — rights, fixtures, fan identity — on a generic AGPL event
platform held at arm's length, with the permissive CV and data stack doing the sport-specific work.

## Newsroom & investigation platforms — measured 2026-11-26 (pass 20)

> Real, running systems a newsroom already operates, that an agentic layer can sit on top of — the
> journalism equivalent of Odoo for ERP. All verified 2026-11-26 (existence, stars, licence file,
> default-branch HEAD).

| Platform | Repo | Stars | Licence | HEAD | What it is, and who runs it |
|---|---|---|---|---|---|
| Superdesk | https://github.com/superdesk/superdesk | 760★ | AGPL-3.0 | 2026-11-26 | Headless newsroom CMS — end-to-end news creation, curation, distribution (Sourcefabric) |
| Ghost | https://github.com/TryGhost/Ghost | 55,920★ | MIT | 2026-11-26 | Publishing + membership/subscription platform; the permissive option at the publishing end |
| Datashare | https://github.com/ICIJ/datashare | 784★ | AGPL-3.0 | 2026-11-26 | Self-hosted document search with OCR and NER; built and run by ICIJ for cross-border investigations |
| Uwazi | https://github.com/huridocs/uwazi | 330★ | MIT | 2026-11-26 | Structured documentation database (HURIDOCS); the permissive platform in this tier |
| DocumentCloud | https://github.com/MuckRock/documentcloud | 54★ | AGPL-3.0 | 2026-11-24 | Document hosting, annotation and embedding for publication (MuckRock) |
| Alaveteli | https://github.com/mysociety/alaveteli | 421★ | AGPL-3.0 | 2026-11-25 | Public FOI request platform; mySociety, deployed across many jurisdictions |
| Froide | https://github.com/okfde/froide | 413★ | MIT | 2026-11-09 | FOI platform of Open Knowledge Foundation Deutschland — **the permissive FOI option** |
| MuckRock | https://github.com/MuckRock/muckrock | 124★ | AGPL-3.0 | 2026-11-24 | US federal/state records requests, with a public request archive |
| Meedan Check | https://github.com/meedan/check | 131★ | MIT | 2026-09-23 | Collaborative media-annotation and tipline platform used by fact-checking orgs |
| SecureDrop | https://github.com/freedomofpress/securedrop | 3,897★ | AGPL-3.0 | 2026-11-24 | The source-intake system a newsroom installs; Freedom of the Press Foundation |

**Read this before quoting Meedan Check.** The 131★ repo `meedan/check` is, by its own description,
the *"development environment for Meedan Check"* — a compose wrapper. The application backend is
**`meedan/check-api` (21★, MIT, pushed 2026-11-24)**. Both are real and both are MIT; the star count
that looks like adoption belongs to the scaffolding. Quote the component you intend to deploy.

**The licence shape of this tier, and why it differs from the rest of the KB.** Nine of the eleven
rows above are the *turnkey platform* layer, and seven of those are copyleft — consistent with the
pattern this file recorded in pass 1 (permissive pipelines, copyleft platforms). What is specific to
journalism is that the copyleft here is **AGPL rather than GPL**, and the deployments are **hosted
services** — so §13 is live, not theoretical. Two consequences for an engagement:

- **Froide (MIT) and Uwazi (MIT) are the two escape hatches in this tier.** If a client needs a
  records-access portal or a documentation database inside a proprietary product, those are the
  starting points, and they are both currently maintained.
- **For the AGPL platforms, the cleanest posture is "we operate it for you, unmodified, and build
  our value beside it"** — agents that call the platform's API, not forks of the platform. That is
  how every pattern in `compose/patterns.md` for this plane is wired.

---

## Spatial & immersive platforms — measured 2026-11-26 (pass 21)

The brief for this file is the Odoo/OpenMRS/Moodle shape: a **real system you can stand up and
customise with AI on top**. For immersive media that system mostly does not exist, and the honest
finding is the custodianship history rather than the feature list.

### Group 1 — Social/immersive-space platforms you can self-host

| Platform | Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|---|
| Hubs (Community Edition) | https://github.com/Hubs-Foundation/hubs | 2,228★ / 1,387f | MPL-2.0 | 2026-10-29 | The closest thing to an "Odoo of immersive" — rooms, avatars, scene upload, WebXR in-browser. **Custodian changed: Mozilla shut the hosted service on 2024-05-31 and the codebase is now maintained by the Hubs Foundation** (Mozilla's own support pages state both) |
| Overte | https://github.com/overte-org/overte | 289★ / 83f | Apache-2.0 (`LICENSE`) | 2026-11-23 | Full 3D social platform with its own server stack. **Governed by Overte e.V., a German association — the only EMEA-domiciled open immersive platform found** |
| Vircadia | https://github.com/vircadia/vircadia-native-core | 543★ / 173f | Apache-2.0 (`LICENSE`) | 2025-07-01 | Overte's predecessor, **17 months without a push** — use Overte instead |

**The lineage is the risk disclosure.** Read the copyright headers in sequence: High Fidelity, Inc.
(2013–2019) → Vircadia contributors / DigiSomni LLC (2019–2022) → Overte e.V. (2022–2026). The same
codebase has been handed down through **two abandonments**, and the category's most-starred entry
(Hubs) survived a third when its corporate sponsor withdrew. Any client proposal that puts a social-VR
platform at the centre of a multi-year engagement has to carry a maintenance plan, because **every
platform in this category has already outlived at least one owner.** The permissive licences (MPL-2.0,
Apache-2.0) are what made each handover legally possible — which is the argument for insisting on them.

### Group 2 — 3D asset management and publishing (the DAM layer for spatial)

| Platform | Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|---|
| Manyfold | https://github.com/manyfold3d/manyfold | 2,264★ / 152f | AGPL-3.0 | 2026-11-26 | Self-hosted 3D asset manager (Rails + three.js); tagging, previews, library organisation. AGPL reaches a hosted offering |
| xeokit SDK | https://github.com/xeokit/xeokit-sdk | 969★ / 335f | AGPL-3.0 | 2026-11-25 | Web viewer SDK for very large models; BIM-focused but format-general. AGPL — dual licensing is sold commercially |
| CesiumJS | https://github.com/CesiumGS/cesium | 15,990★ / 3,906f | Apache-2.0 | 2026-11-26 | Streams massive 3D Tiles datasets; the permissive option when the scene is bigger than memory |
| `<model-viewer>` | https://github.com/google/model-viewer | 8,360★ / 965f | Apache-2.0 | 2026-11-18 | One tag to put a glTF on a page with an AR handoff on both mobile platforms — the lowest-effort production surface in this plane |

### Group 3 — Engines as platforms

| Platform | Repo | Stars | Licence (verified) | HEAD | Note |
|---|---|---|---|---|---|
| Godot | https://github.com/godotengine/godot | 120,865★ / 27,647f | MIT | 2026-11-25 | The only large engine under MIT; with `GodotVR/godot-xr-tools` (MIT, 749★) the entire XR chain is permissive end to end |
| O3DE | https://github.com/o3de/o3de | 9,929★ / 2,601f | **Apache-2.0 OR MIT, licensee elects** | 2026-11-26 | Linux Foundation governance; the cleanest licence terms of any engine here |
| PlayCanvas | https://github.com/playcanvas/engine | 17,382★ / 2,075f | MIT | 2026-11-26 | Web-first; same house as SuperSplat, so the splat path is native |
| Babylon.js | https://github.com/BabylonJS/Babylon.js | 26,457★ / 3,748f | Apache-2.0 | 2026-11-26 | Strongest out-of-the-box WebXR feature coverage |

### What does not exist — stated as gaps, not omissions

- **There is no open-source volumetric-video *platform*.** Ingest, process, store, version, transcode
  and deliver a volumetric asset: no single system does this. `ASU-NEM-Labs/open4dgs-core` (MIT,
  161★) is the only permissive production 4D pipeline found, and it is a pipeline, not a platform.
  This is a build opportunity, not an integration.
- **No open media-asset-management system handles spatial assets as first-class.** Manyfold is built
  for 3D-print libraries; the broadcast MAM layer catalogued in earlier passes has no notion of a
  splat, a point cloud or a USD stage.
- **No open-source Apple Immersive Video / MV-HEVC production chain.** Verified absent this pass; the
  only live broadcast encoder announced in 2026 is proprietary (SpatialGen, AWE USA).
- **Monado** — the leading open OpenXR runtime, and the piece that would make a self-hosted headset
  stack complete — **could not be verified from this session**: `gitlab.freedesktop.org` was refused
  by the egress proxy (HTTP 403). Recorded as not investigated. Treat as "exists, terms unconfirmed
  here", not as absent.
- **`opensimulator/opensim` is not on GitHub** (`git ls-remote` negative). OpenSimulator is hosted
  elsewhere and was not verified this pass.

## Podcast & spoken-audio platforms — measured 2026-11-26 (pass 22)

Real, customizable systems for publishing, hosting, serving and measuring podcasts. The pattern that
governs this file's earlier rows holds here too, and harder: **every platform that owns the listener
relationship is copyleft, and the one permissive publishing platform is the smallest of them.**

| Platform | Repo / home | License | Stars | What it is | AI layer Globant can add |
|---|---|---|---|---|---|
| **Podlove Publisher** | [podlove/podlove-publisher](https://github.com/podlove/podlove-publisher) | **MIT** | 310 | WordPress-based podcast publishing: episode management, standards-compliant feed generation, chapters, contributors. **The only MIT publishing platform in this plane** — and therefore the default base for a client-owned, white-labelled podcast CMS. | Auto chapters + show notes + transcript (`sofit`, `autoclip`), episode SEO, feed validation against `podcast-namespace`. |
| **Audiobookshelf** | [advplyr/audiobookshelf](https://github.com/advplyr/audiobookshelf) | **GPL-3.0** | 15,123 | Self-hosted audiobook and podcast server with its own clients. The plane's biggest project and the practical choice for an internal/enterprise spoken-audio library. | Semantic search over transcripts, per-title summarisation. Deploy unmodified and integrate over its API; **do not link client code in**. |
| **Castopod** | `code.castopod.org` (**not GitHub**) | **AGPL-3.0** | not measured | Purpose-built open podcast *hosting* platform (PHP/CodeIgniter 4) with ActivityPub federation, built-in analytics, RSS generation; project docs give **1.15.0, Feb 2026**. | Fediverse-native distribution + auto-transcripts. **Network copyleft: unsuitable as the base of a hosted multi-tenant product.** Host blocked by this session's proxy — terms from project docs, figures not asserted. |
| **microfeed** | [microfeed/microfeed](https://github.com/microfeed/microfeed) | **AGPL-3.0** | 4,143 | Lightweight CMS on Cloudflare for podcasts, blogs and media; self-hosted, "agentic". | Same AGPL constraint as Castopod, with the same consequence for SaaS. Viable for a client hosting their *own* single tenant. |
| **PinePods** | [madeofpendletonwool/PinePods](https://github.com/madeofpendletonwool/PinePods) | **GPL-3.0** | 1,089 | Rust, self-hosted podcast management + playback for a household or team, with sync. | Internal "listening library" for a research or comms team; recommendation over the team's own feed set. |
| **Podverse** | [podverse/podverse-rn](https://github.com/podverse/podverse-rn) | **AGPL-3.0** | 287 | The most complete open **Podcasting 2.0** stack: app (`-rn`), web (`-web`, 100★), API (`-api`, 34★), ops (`-ops`, 17★) — all AGPL-3.0. Chapters, transcripts, cross-app playlists, v4v. | The reference to *read* when implementing namespace features. Not a fork candidate: AGPL across all five repos. |
| **AntennaPod** | [AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod) | **GPL-3.0** | 8,357 | The reference open Android podcast client, actively developed. | Nothing shippable: a white-label fork inherits GPL-3.0, which kills most OEM and app-store arrangements. Listed so that it is **ruled out on purpose**, not by omission. |
| **Anytime Podcast Player** | [amugofjava/anytime_podcast_player](https://github.com/amugofjava/anytime_podcast_player) | **BSD-3-Clause** | 627 | Flutter/Dart podcast player, cross-platform. | **The only clean white-label client base in the plane.** Smaller and slower-moving than the GPL options — that trade-off is the conversation to have with the client, and it is a short one, because the alternative is disclosing their source. |
| **OP3** | [skymethod/op3](https://github.com/skymethod/op3) | **MIT** | 144 | The Open Podcast Prefix Project: a self-hostable analytics prefix that counts downloads transparently. | The base for an auditable, GDPR-reviewable measurement service — see `intel/market.md` EMEA and Pattern 48. |
| **Funkwhale** | `dev.funkwhale.audio` (**not GitHub**) | **AGPL-3.0** | not measured | Federated audio hosting (music + podcasts), ActivityPub. Already carried in this file's main table. | Host blocked by this session's proxy; no figures asserted this pass. |

### The licence law of this file, tested again and confirmed

This file's earlier passes established that **self-hostable media platforms are copyleft by default**
(PeerTube AGPL, MediaCMS AGPL, Owncast, Funkwhale AGPL, Castopod AGPL, Janus GPL, OpenMontage AGPL).
Pass 22 tested it against a plane the file had never measured and it held — with a refinement worth
recording:

> The copyleft is not a property of "self-hostable". It is a property of **owning the audience
> relationship**. In the podcast plane the *spec* is CC0, the *analytics prefix* is MIT, the
> *publishing plugin* is MIT — and every single artefact that sits between a listener and a show is
> GPL or AGPL, with the only permissive large exception (`GetStream/Winds`, BSD-3, 9,078★) dead
> since **2021-10-11**.

**Consequence for a proposal.** There is a permissive path through this plane, but it is narrow and
it has to be chosen deliberately: **Podlove Publisher (MIT) to publish, OP3 (MIT) to measure, the
namespace (CC0) to describe, Anytime (BSD-3) if a client-branded app is required.** Any other
combination of this plane's platforms puts GPL or AGPL into the client's delivery, and in the hosted
case the AGPL ones put it into their service.

### What does not exist as a platform at all

There is **no open-source podcast ad server, dynamic-ad-insertion service, or ad-measurement
platform** — not a weak one, not an abandoned one, none (`audio ad insertion server stars:>=20`
→ 0 results, measured 2026-11-26). Every commercial system in that slot is proprietary
(Megaphone, Acast, Triton, ART19, Spreaker). For a client who needs it, that is not an integration;
it is a build, and the inputs for it are all permissive. Pattern 47.

## Pass 23 (2026-11-26) — still-image platforms: photo libraries, image servers, IIIF and page layout

Real, running systems for the still-image and print plane — the ones a client may already have, or
should start from. All licences read from the actual LICENSE file; stars and last-push from
`search/repositories`. `n/a` = exists and serves git, invisible to the search index.

### The licence shape of this layer — read before choosing

**The photo-library layer is almost entirely AGPL-3.0, and that is the single most important
commercial fact in this plane.** Of the seven self-hostable photo platforms below, five are
AGPL-3.0, one is GPL-2.0, and **exactly one is permissive.** AGPL means that if the client's
deployment is reachable by users over a network, the source — including modifications — must be
offered to those users. For a media client who wants to *own* a differentiated picture archive,
that is usually disqualifying, and it is almost never noticed at the pilot stage.

| Platform | Repo | License | Stars | Last push | What it is, and the catch |
|---|---|---|---|---|---|
| **LibrePhotos** | [LibrePhotos/librephotos](https://github.com/LibrePhotos/librephotos) | **MIT** | 8,187 | 2026-11-26 | **The only permissive self-hosted photo library in this plane.** Albums, faces, semantic search, timeline, map view. If the engagement needs a photo archive the client owns outright and can extend as a closed product, this is the start point — there is no second option. |
| Immich | [immich-app/immich](https://github.com/immich-app/immich) | AGPL-3.0 | 120,170 | 2026-11-26 | The most popular self-hosted photo platform by a wide margin, and the best AI story: **CLIP-based natural-language smart search** plus face recognition, with native iOS/Android background backup. Pushed daily. **AGPL** — deploy it, extend it internally, but a hosted product built on it is disclosable. Memory requirements are the practical constraint on small servers. |
| PhotoPrism | [photoprism/photoprism](https://github.com/photoprism/photoprism) | AGPL-3.0 | 40,481 | 2026-11-26 | The photographer-grade option: **strong RAW handling and disk-based archives**, on-device models via ONNX Runtime, AI tagging and scene search. API reports `NOASSERTION`; LICENSE (33,824 B) read — AGPL-3.0. Sources disagree on how open-ended its semantic search is versus Immich's; verify against its own docs for a search-led brief. |
| Pixelfed | [pixelfed/pixelfed](https://github.com/pixelfed/pixelfed) | AGPL-3.0 | 7,155 | 2026-11-25 | Federated (ActivityPub) image-sharing platform — the base for a publisher-owned, non-Instagram visual community. AGPL. |
| Piwigo | [Piwigo/Piwigo](https://github.com/Piwigo/Piwigo) | GPL-2.0 | 3,891 | 2026-11-22 | Long-lived PHP photo library / light DAM with a real plugin ecosystem. API reports `NOASSERTION`; `LICENSE.txt` (18,092 B) read — **GPL-2.0, not LGPL.** GPL-2.0 without the network clause, so a hosted deployment does not trigger disclosure the way AGPL does. |
| Ente | [ente-io/ente](https://github.com/ente-io/ente) | AGPL-3.0 | n/a | — | End-to-end-encrypted photo storage. The one to look at when confidentiality of unpublished images is the requirement. Invisible to the search index; exists and serves git. |
| Nextcloud Photos | [nextcloud/photos](https://github.com/nextcloud/photos) | AGPL-3.0 | 725 | 2026-11-24 | The photo app for an existing Nextcloud estate. Relevant mainly when the client already runs Nextcloud — then it is a configuration, not a project. |

### Editorial / enterprise DAM — thin, and one licence trap

| Platform | Repo | License | Stars | Last push | Note |
|---|---|---|---|---|---|
| Phraseanet | [alchemy-fr/Phraseanet](https://github.com/alchemy-fr/Phraseanet) | GPL-3.0 | 276 | 2026-11-25 | A genuine media-company DAM — ingest, IPTC/XMP metadata editing, controlled vocabularies, publication. API reports `NOASSERTION`; LICENSE (35,414 B) read — GPL-3.0. Actively pushed, and at 276 stars it is the most credible open editorial DAM found. |
| Pimcore | [pimcore/pimcore](https://github.com/pimcore/pimcore) | **POCL — source-available, NOT open source** | 3,891 | 2026-11-26 | **Licence trap, and widely mis-stated.** Pimcore (DAM + PIM + CMS) is listed as "open source" in most 2026 DAM roundups. Its `LICENSE.md` on the default branch is the **Pimcore Open Core License (POCL)**, last updated June 2025 — a negotiated agreement between Pimcore GmbH and the licensee, not an OSI licence. The GitHub API reports `NOASSERTION`, and **its default branch is `2026.x`**, so a probe of `master`/`main` returns 404 and looks like a missing file. **Do not put Pimcore in a proposal as open source without legal review.** |

**Informed gap — ResourceSpace.** Named in several 2026 roundups as a leading fully open-source DAM
(and the one most often recommended for media libraries). **It could not be verified in this pass:**
`montala/ResourceSpace` and `montala/resourcespace` both return no refs from `git ls-remote`, and
`resourcespace.com` was not reachable from this environment. Its source is distributed from the
vendor's own infrastructure rather than GitHub. **No row is written for it and no URL is asserted** —
if a client raises it, verify the licence and source channel directly with Montala first.

### IIIF — the standards-based way to serve an image archive, and it is permissive

This is the quiet good news of the layer. The archive-image delivery stack is **MIT, BSD and
Apache-2.0 end to end** — the opposite of the photo-library layer above. IIIF is already in this KB
from the preservation and journalism passes; the serving and viewing components enter here.

| Component | Repo | License | Stars | Last push | Role |
|---|---|---|---|---|---|
| OpenSeadragon | [openseadragon/openseadragon](https://github.com/openseadragon/openseadragon) | BSD-3-Clause | 3,543 | 2026-11-20 | Deep-zoom viewer for very large images — scanned pages, maps, high-resolution art. The front end of any archive-image product. |
| Mirador | [ProjectMirador/mirador](https://github.com/ProjectMirador/mirador) | Apache-2.0 | 626 | 2026-11-25 | Multi-window IIIF workspace: compare several images or manuscript openings side by side, with annotation. |
| Cantaloupe | [cantaloupe-project/cantaloupe](https://github.com/cantaloupe-project/cantaloupe) | **MIT** | 308 | 2026-11-23 | IIIF Image API server — dynamic tiling, cropping and scaling of archive masters on the fly. API reports `NOASSERTION`; `LICENSE.txt` (1,870 B) read — MIT. **A permissive, standards-compliant image server at 308 stars.** |

**A permissive archive-image delivery stack exists, is standards-based, and has almost no
constituency.** Cantaloupe (MIT, 308★) plus OpenSeadragon (BSD-3) plus Mirador (Apache-2.0) is a
complete, ownable IIIF product that a cultural-heritage, publishing or broadcast-archive client can
deploy and extend without any disclosure obligation — the direct contrast with Immich's 120,170
stars under AGPL.

### Page layout, prepress and the desktop darkroom

These are applications, not services — the systems a design desk or print operation already runs.
**All of them are copyleft**, which is fine for deployment on staff machines and fatal for a
productised fork.

| Platform | Repo | License | Stars | Last push | Role |
|---|---|---|---|---|---|
| Krita | [KDE/krita](https://github.com/KDE/krita) | GPL-3.0 | 10,812 | 2026-11-26 | Professional digital painting and illustration — the production tool for original editorial artwork. |
| GIMP | [GNOME/gimp](https://github.com/GNOME/gimp) | GPL (**with an explicit plug-in exemption**) | 6,627 | 2026-11-26 | Raster retouching. **The exemption is the commercially useful part:** its LICENSE states that arbitrarily-licensed programs such as GIMP plug-ins do not automatically assume the GPL merely by invoking (or being invoked by) GIMP procedures. **A proprietary GIMP plug-in is explicitly contemplated** — so "automate the retouching desk with a closed plug-in" is a legitimate engagement shape. |
| Scribus | [scribusproject/scribus](https://github.com/scribusproject/scribus) | GPL-2.0-or-later | 659 | 2026-11-26 | **The only open professional page-layout application** — the InDesign substitute. Exports PDF/X-1a, PDF/X-3 and PDF/X-4 with an embedded ICC profile defining the intended press condition. Requires Ghostscript for EPS/PS import and print preview (a documented beginner stumbling block). Reported stable **1.6.6** and preview **1.7.3**, both 2026-04-13; 1.6.6 added MSVC 2026 project files. |
| darktable | [darktable-org/darktable](https://github.com/darktable-org/darktable) | GPL-3.0 | 13,508 | 2026-11-26 | The RAW darkroom, now with an opt-in AI subsystem (5.6, June 2026). See `repos/trending.md` pass 23. |
| RawTherapee | [Beep6581/RawTherapee](https://github.com/Beep6581/RawTherapee) | GPL-3.0 | n/a | — | The other major open RAW developer. **Default branch `dev`**; invisible to the search index. |
| CUPS | [OpenPrinting/cups](https://github.com/OpenPrinting/cups) | Apache-2.0 | 1,803 | 2026-11-25 | The printing system — queues, IPP, drivers. **The one permissive component in the physical-output path.** |

### How to choose, in one paragraph per engagement shape

- **"We need a picture archive we own and can sell."** `LibrePhotos` (MIT) or build on
  `Cantaloupe` + `OpenSeadragon` + `open_clip`. Do not start from Immich or PhotoPrism, however much
  better they look in a demo — AGPL will surface in the first legal review.
- **"We need the best internal photo tool, fastest."** Immich (AGPL-3.0), and say plainly in the
  proposal that it is an internal deployment, not a product base. Its CLIP search and mobile backup
  are genuinely ahead of everything permissive.
- **"We have a print operation."** Scribus + Ghostscript + Little-CMS, and treat the **Ghostscript
  AGPL question as a first-week decision**, not a detail: it is a 310-star AGPL project that Scribus
  depends on to turn a page into ink, with a commercial licence sold alongside.
- **"We already run Pimcore and were told it is open source."** Stop and read `LICENSE.md` on the
  `2026.x` branch. It is the POCL.

## The owned-channel & audience-relationship tier — added 2026-11-26 (pass 24)

Real, customisable platforms for the channel a publisher **owns**: the newsletter, the push
subscription, the on-site community, and the consent and profile store underneath them. This tier
entered the KB because the vocabulary probe found the string **`email` zero times in 20,389 lines** —
the KB had the audience-*measurement* platforms (pass 7) and none of the audience-*relationship* ones.

All rows verified 2026-11-26 (GitHub API; licence files read where the API reported nothing).

| Platform | Repo | License | Stars | Last push | What it is, and what to customise |
|---|---|---|---|---|---|
| **Ghost** | [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | **MIT** | 55,925 | 2026-11-26 | Publishing + memberships + subscriptions + newsletters in **one MIT codebase**. The shortest path from "we have articles" to "we have a paying, reachable audience". Customise: the members/tiers model, the newsletter template, webhooks into the client's CDP. |
| **Discourse** | [discourse/discourse](https://github.com/discourse/discourse) | GPL-2.0 | 48,117 | 2026-11-26 | The general-purpose community platform. Plugin API is excellent; copyleft, so run it as a service with SSO rather than forking it. |
| **Novu** | [novuhq/novu](https://github.com/novuhq/novu) | **MIT** (file read) | 40,432 | 2026-11-26 | Not a channel — the **orchestration layer over all of them**: one API for email/SMS/push/in-app, subscriber preference centre, digest batching. The piece that keeps "breaking news" from arriving three times on three channels. |
| **listmonk** | [knadh/listmonk](https://github.com/knadh/listmonk) | **AGPL-3.0** | 24,473 | 2026-11-26 | The default self-hosted newsletter manager: templates, segments by subscriber attribute, bounce processing. **AGPL — operate it, do not fork it into client code.** |
| **NodeBB** | [NodeBB/NodeBB](https://github.com/NodeBB/NodeBB) | GPL-3.0 | 15,254 | 2026-11-26 | Real-time forum. Lighter than Discourse, same copyleft posture. |
| **Mautic** | [mautic/mautic](https://github.com/mautic/mautic) | **GPL-3.0-or-later** (file read) | 11,123 | 2026-11-26 | The only platform here with real **campaign logic** — segments, drip, scoring, landing pages. Heavy (PHP), copyleft, and the right answer when the client's ask is lifecycle marketing rather than a newsletter. |
| **Postal** | [postalserver/postal](https://github.com/postalserver/postal) | **MIT** | 16,982 | 2026-11-20 | A complete mail-delivery platform the client **owns**: queues, per-domain DKIM, bounce/click webhooks, message tracing. The MIT answer to "we don't want to depend on SES/SendGrid". |
| **Mailu** | [Mailu/Mailu](https://github.com/Mailu/Mailu) | **MIT** (file read) | 7,642 | 2026-11-25 | Mail server as Docker images — the simplest self-hosted SMTP estate to stand up. |
| **Coral** | [coralproject/talk](https://github.com/coralproject/talk) | **Apache-2.0** (file read, © 2025 Vox Media) | **2,005** | 2026-11-26 | **The only commenting platform on earth built for newsrooms** — per-stream pre/post moderation, moderation queues, banned and suspect word lists, Slack integration, AI-assisted moderation, **publisher owns the audience data**, ad-free. Born Mozilla + Washington Post; maintained by Vox Media. **Apache-2.0 and pushed today: the best licence/fitness combination in this tier.** |
| **Keila** | [pentacent/keila](https://github.com/pentacent/keila) | **AGPL-3.0** | 2,269 | 2026-11-24 | Newsletter tool **built and hosted in the EU**. Name this first when an EMEA client's blocker is data residency. |
| **SendPortal** | [mettle/sendportal](https://github.com/mettle/sendportal) | **MIT** | 2,193 | 2026-10-22 | **The only permissively-licensed newsletter manager in the open set** — and it has 9% of listmonk's stars. The licence/adoption trade-off in this tier, in one row. |
| **Apache Unomi** | [apache/unomi](https://github.com/apache/unomi) | **Apache-2.0** | **382** | 2026-11-26 | **The only genuinely Apache-licensed customer data platform that exists.** ASF-governed profile and segment store, consent-aware by design. The permissive profile store under everything above. |
| **c15t** | [c15t/c15t](https://github.com/c15t/c15t) | **Apache-2.0** | 2,045 | 2026-11-26 | Headless consent manager with an optional `@c15t/iab` TC-string add-on. The consent UI a publisher can actually own. |

### ⚠️ This tier obeys this file's licence law — and supplies its cleanest proof

The law recorded across passes 4–8: **the pipeline and standards layer is permissive, the turnkey
platform layer is copyleft.** Here it holds, with a twist worth selling:

- **Transport and orchestration are permissive**: Postal (MIT), Mailu (MIT), Novu (MIT), react-email
  and MJML (MIT), Unomi and c15t (Apache-2.0).
- **List management — the turnkey platform — is copyleft**: listmonk (AGPL), Mautic (GPLv3+), Mailtrain
  (GPLv3), Keila (AGPL). The single MIT exception, SendPortal, has **9%** of the leader's adoption.
- **The two exceptions both have a funder.** Ghost (MIT, 55,925★) and Coral (Apache-2.0, 2,005★) are
  permissive *turnkey platforms* — and both exist because an organisation with a publishing business
  paid for them (Ghost Foundation; Mozilla + the Washington Post, now Vox Media). **Permissive
  platform software in media appears where a publisher funded it, not where a community formed.**

**Practical posture:** put the copyleft list manager behind a service boundary the client's
proprietary code calls over HTTP; keep the permissive layers (Postal, Novu, Unomi, Coral, c15t) in the
client's own build, where the differentiation is.

### Gap: there is no open publisher CRM, and the reason is the same as the royalty gap

Searched 2026-11-26 for a media/publisher-specific CRM or ERP under a permissive licence. **Nothing
exists.** The closest results are general-purpose: Dolibarr (Apache-2.0, general ERP), Open Mercato
(MIT, general), Flectra (GPLv3), Ever Gauzy (AGPLv3), and a "Cream CRM" aimed at media agencies whose
licence could not be established. Mautic is marketing automation, not a subscriber CRM.

This mirrors pass 5's finding that there is **no open rights-management or royalty platform**: the
systems that touch the **recurring charge and the subscriber record** are the ones nobody
open-sources, because they carry the money and the liability. A publisher subscriber CRM is a
build-on-Unomi engagement, not an adopt-a-platform one.

### Gap: no IAB-registered open-source CMP, and this one has a date attached

A publisher integrating the IAB TCF needs a **registered** CMP. None of the open options are
registered. `c15t` (Apache-2.0) and `iabtcf-es` (Apache-2.0, 156★) produce a valid TC string and a
consent UI; they do not produce standing in the framework. Against **TCF v2.3 mandatory since 1 March
2026** and **v2.4's website deadline of 23 October 2026**, this is the gap most likely to be
discovered late in an EMEA engagement. State it in week one.

### How to add the AI layer to this tier

The agent layer here is a measured near-zero (`agents/top.md` pass 24: best repo 915★ and dead 16
months), so **the AI work in this tier is an integration, not an adoption**:

1. **Coral + [unitaryai/detoxify](https://github.com/unitaryai/detoxify)** (Apache-2.0, 1,320★) — an
   open moderation assistant over the newsroom comment queue. Both Apache-2.0; **nothing currently
   wires them together.** Smallest unbuilt component in the plane.
2. **Unomi + the recommender stack** in `repos/foundations.md` — segments as features, consent state
   as a hard filter on activation.
3. **listmonk/SendPortal + an LLM editorial step** — generate the digest *draft* from the day's CMS
   output; never the send decision. See `compose/patterns.md` Pattern 24.1.
4. **parsedmarc + an ops agent** — the deliverability triage loop nobody has built (Pattern 24.3).

---

## The traffic, sales-order-to-air & billing tier — added 2026-11-26 (pass 25)

Real running systems for the commercial administration of linear and FAST inventory, and an honest
statement of where the tier stops. All rows verified 2026-11-26 (existence, canonical slug, stars,
forks, last push; licence files read where the API returned `NONE`/`NOASSERTION`).

### ⚠️ Correction to this file

Line ~94 of this file records `immstudios/nebula` as **ARCHIVED** and dead. The project is alive at a
new org: **[nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula)**, GPL-3.0, **332★**,
38 forks, pushed **2026-11-23**, in 24/7 broadcast use since 2012. The old entry is left in place
(this file's history is not rewritten); treat the row below as the current one.

| Component | Repo | License | Stars | Last push | Role |
|---|---|---|---|---|---|
| **Nebula** (the anchor) | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** | 332 | 2026-11-23 | **The platform to start from in this plane.** Broadcast automation + MAM for TV, radio and VOD: linear planning, scheduling, playout and asset management in one system. Python + React; worker and (deprecated) desktop client in sibling repos. GPL-3.0 ⇒ deploy unmodified behind a service boundary and integrate over its API. |
| AzuraCast | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | **AGPL-3.0** | **4,118** | 2026-11-25 | **New to this KB.** Self-hosted web radio management suite, turnkey installers for the full stack — the most widely adopted broadcast-operations platform in the plane. Station, playlist and scheduling operations; **no rate cards, no invoicing.** AGPL ⇒ unmodified, integrate over HTTP. |
| Rivendell | [ElvishArtisan/rivendell](https://github.com/ElvishArtisan/rivendell) | **GPL-2.0** (read from `COPYING`, 17,992 B; API says `NONE`) | 250 | 2026-08-26 | Professional radio automation. **Read its README before proposing anything in this plane:** it imports schedules from *third-party traffic and music scheduling systems* — the reference open platform assumes the traffic system is **somebody else's proprietary product.** |
| LibreTime | [libretime/libretime](https://github.com/libretime/libretime) | AGPL-3.0 | 941 | 2026-11-22 | Already catalogued above (pass 5). Radio automation/scheduling, maintained Airtime fork. |
| 9eye | [9eye9/9eye](https://github.com/9eye9/9eye) | **AGPL-3.0** | 2 | 2026-11-26 | The **only** open system that models traffic as such: layouts → scheduling → frame-accurate playlists → **clients, deals, campaigns and spot booking** → playout XML export, with an MCP server and agents under a per-action approval table. **Seven days old; as-run, BXF and billing are roadmap.** Evaluate for its design; do not propose as a client core yet. |
| BEAMS | [efeone/beams](https://github.com/efeone/beams) | **MIT** (lowercase `license.txt`, 1,069 B) | 21 | 2026-04-30 | **Not what the name suggests, and the row that would have become wrong data.** A Frappe/ERPNext app whose README is four lines; characterised by reading its doctypes: `job_portal`, `roster`, `manpower_transaction_log`, `substitute_booking`, **`stringer_bill`**, `courier_log`, `vehicle_log_detail`, `fuel_card_log`, `key_log`, `visitor_log`, `security_patrol_log`, plus ERPNext's inherited `sales_order`/`sales_invoice`. So: a broadcaster **back-office** system — HR, rostering, fleet, security, and settling with freelance correspondents. **Not traffic, not ad sales.** Still notable as the only MIT-licensed broadcast-specific business app in 25 passes, and `stringer_bill` models an object no other repo here does. |
| adam-RMS | [adam-rms/adam-rms](https://github.com/adam-rms/adam-rms) | **AGPL-3.0** | 64 | 2026-11-17 | Rental/asset management for theatre, AV and broadcast: crew and kit booking. **Books the kit, not the airtime** — adjacent to this plane. Fork:star ratio 0.73 means people actually deploy it. |
| Kill Bill | [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | **5,870** | 2026-11-26 | The billing platform this plane has to borrow, because no broadcast-specific open one exists. Invoices reconciled spots; carries makegood obligations as credits. Permissive ⇒ the client owns the integration. |
| Aureus ERP | [aureuserp/aureuserp](https://github.com/aureuserp/aureuserp) | **MIT** | **12,301** | 2026-11-24 | **New to this KB.** Laravel ERP with invoicing/accounting — the permissive accounting back end when the client will not adopt a Java billing platform. |

### Where this tier stops — state this before a proposal, not during it

There is **no open-source broadcast traffic-and-billing system.** The tier above covers *what airs*
(Nebula, AzuraCast, Rivendell, LibreTime) and, in one seven-day-old repo, *what was booked* (9eye).
Nothing covers **proving it aired and collecting for it**:

- `broadcast as-run reconciliation` → **0 GitHub results**; `spot booking advertising` → **0**.
- 9eye's own roadmap lists *as-run and reconciliation*, *BXF export* and *sales and billing* as **not
  built**.
- The only as-run repo that exists is unlicensed, undocumented and dead since **2016**.
- `makegood`, `pre-empt`, `affidavit`, `post-log` → **0 hits** anywhere in this KB or inside 9eye.

**Never promise a broadcaster an "all open source" order-to-cash stack.** The defensible proposal is
the one a third-party build-vs-buy analysis independently reaches (see `intel/market.md` pass 25):
**keep the incumbent traffic core (WideOrbit, Marketron, Imagine LandmarkOSI) and build the
cross-platform order and reconciliation layer around it** — which is permissively licensable,
client-owned, and the subject of Patterns 25.1 and 25.2.

---

## Carbon & sustainability platforms for screen production — added 2026-11-26 (pass 26)

**This section has an unusual shape, and the shape is the finding.** Every other plane in this KB offers
at least one startable open platform — PeerTube, Owncast, Strapi, OpenMRS-equivalents. Here there is
**none**. Every system a media client actually uses to discharge its carbon obligation is a **closed web
tool run by a private body or a public agency**, and `film production carbon footprint` returns **zero**
GitHub repositories. So this section catalogues the incumbents you must **integrate with and feed**,
rather than platforms you can fork — and that reframing is the sellable work (Pattern 26.3).

### The tools that carry the mandate

| Platform | Owner / region | Access | Status | What it is |
|---|---|---|---|---|
| **BAFTA albert** toolkit + certification | BAFTA (UK, used internationally) | Closed web tool; free to productions | **The enforced standard.** BBC makes certification mandatory for all new commissions and recommissions of TV broadcast content; ITV requires certification plus the on-screen end-board logo as a delivery item; Channel 4 requires productions to use albert tools to measure and report | Carbon calculator plus a certification process awarding stars. **Not a legal obligation — a commissioning condition**, which is why it binds harder than most statutes in this KB |
| **albert Next Generation Toolkit** | BAFTA | Closed | **In transition, and this is a dated trigger.** albert's own figures put the closure of the current toolkit at **16 December 2026**; one industry guide says 17 December (**conflict recorded, not resolved** — confirm against albert directly before planning). The BBC stated a new version with a redesigned carbon calculator would launch 16 September 2026 | A rebuilt calculator replacing the current one. **Any integration built against the current toolkit has a known expiry date** |
| **MEDIA Carbon Calculator** | European Commission / Creative Europe MEDIA (EMEA) | **Free**, sign-in via **EU Login** | Launched **13 February 2026** at the European Film Market, Berlinale | The first EU-backed single tool for calculating the footprint of live-action projects. Follows the **GHG Protocol**, covering **Scope 2 and Scope 3** including transport, waste, business travel and purchased goods. Explicitly does **not** replace national calculators. Presented by Florian Reimann of **Yamdu** — a production-management vendor already listed in this file, which is the integration path |
| **Carbon'Clap** + Ecoprod label | EcoProd collective (France, founded 2009) | Free / membership | Established national standard | The French film and TV carbon calculator, with a shared label reference framework |
| **Green Film** | Trentino Film Commission (Italy) | Tool + certification | Active; present at the EFM, 12–18 February 2026 | A sustainability rating tool, a certifying label and a partner network. The Italian counterpart to albert, and the one with the strongest festival-market presence |
| **Green Production Guide / PEAR** calculator | **Sustainable Entertainment Alliance** (major studios; US + Canada) | **Free** for US productions | The de facto North American toolkit | Studio-backed toolkit and carbon calculator. ⚠️ **Naming correction for this KB:** the body is the *Sustainable Entertainment Alliance*; "Sustainable Production Alliance" is the former name and still circulates widely |
| **DIMPACT** | Carnstone + University of Bristol, with media members (Global) | **Membership** | The reference tool for streaming-side reporting | Models energy and emissions across data centres, networks and user devices for digital media services. The Carbon Trust work built on DIMPACT produced the sector's most-quoted figure: **~55 gCO2e per hour** of video streaming in Europe. DIMPACT's own representatives concede that consistent measurement across media supply chains remains unsolved |
| **Greening of Streaming** — REM platform, **OWL**, **LESS Accord** | Industry body (Global) | Membership | Active; **OWL** presented as a live measurement bench for streaming **and AI workloads** | Takes a hardware-measurement approach — smart-meter-based real-world energy measurement at scale — against DIMPACT's modelling approach. The **LESS Accord** is the cross-industry effort to standardise how the sector measures at all |
| **Accedo Ecoflow / Ecoflow X** | Accedo (Global) | Commercial | Active | Streaming-application energy efficiency tooling, named alongside LESS Accord and DIMPACT in the 2026 standardisation effort |
| **Sustainable Screens Australia** | Industry body (APAC) | Free tools + training | Active | **Partnered with BAFTA albert and localised its carbon calculator for Australia**; launched the country's first Sustainability Supervisor training programme in 2025, backed by Netflix and Screen Australia. The clearest instance in APAC of albert's methodology travelling |
| **Globo — Guia de Produções Verdes** | Grupo Globo (LATAM) | Internal | In force since 2023 | Broadcaster-wide green production guide: fleet electrification, replacing generators on live programmes. The largest single LATAM adopter and it is self-authored, not certified |
| **Set Neutro** (Eccaplan) · **Set Sustentável** · **A.L.I.C.E.** (Publicis Production) | Private vendors (LATAM, Brazil) | Commercial | Active | Offsetting seals and campaign-emissions mapping. Set Sustentável reports **>650 t CO2** offset via Carbonext; Publicis Production has used A.L.I.C.E. to map campaign emissions since 2023. **Note the category: these sell offsetting and measurement services, not certification against a public standard** |

### What is open, and where it sits

| Layer | Open option | Licence | Verdict |
|---|---|---|---|
| Production footprint (the mandated task) | **None** | — | `film production carbon footprint` = **0 repos**. Integrate with albert / MEDIA Carbon Calculator; do not propose replacing them |
| Streaming/delivery footprint | [co2.js](https://github.com/thegreenwebfoundation/co2.js) + [grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | Apache-2.0 code, **CC-BY-SA + ODbL data** | Viable and permissive **after** the ODbL/DRM gate is cleared (Pattern 26.1) |
| Render / transcode energy | [cats](https://github.com/GreenScheduler/cats) + [carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) + [Deadline plugin](https://github.com/BreakTools/deadline-energy-cost-calculator) | **MIT** throughout | The one place in this plane where a complete permissive stack exists (Pattern 26.2) |
| Infrastructure energy | [kepler](https://github.com/sustainable-computing-io/kepler), [scaphandre](https://github.com/hubblo-org/scaphandre), [powerapi](https://github.com/powerapi-ng/powerapi) | Apache-2.0 / BSD-3 | Mature and permissive |
| Corporate / CSRD reporting | [esrs-xbrl-parser](https://github.com/aimabel-ai/esrs-xbrl-parser) | **ISC** | Thin and dormant 23 months; the best-starred alternative has **no licence** |
| Embodied hardware carbon | [boaviztapi](https://github.com/Boavizta/boaviztapi) | **AGPL-3.0** | Real, institutional, **copyleft** |

### The build-vs-buy line for this plane

**Never propose replacing albert, the MEDIA Carbon Calculator, PEAR or DIMPACT.** Two of them are
commissioning conditions, one is an EU instrument with EU Login identity, and the fourth owns the
sector's only widely-cited emissions figure. Nothing about them is a technology problem that an open
build solves, and a client who fails certification because a bespoke tool disagreed with albert has been
actively harmed.

The defensible proposal is the **evidence layer around them**: pull the data these calculators demand out
of the systems that already hold it — the production-management platform (**Yamdu**, Croogloo, SetHero,
StudioBinder, all already catalogued in this file), the payroll and accounting system, the render farm,
the CDN logs — assemble it into a submission-ready pack, and keep the per-asset numbers the client owns
and the certifier never sees. That layer is permissively licensable, client-owned, and the subject of
**Patterns 26.1 through 26.5**.

## The production-finance platform layer — added 2026-11-26 (pass 27)

**The structural fact for this plane.** There is **no open-source vertical platform for media
finance** — `ERPNext media production` and `film production ERP` return **zero usable projects**
(5 results, all 0★, all unlicensed). What exists is the horizontal ERP/accounting layer, which is
large, mature, actively maintained and in two cases **permissively licensed at the framework level**.
This is the Odoo-for-ERP / OpenMRS-for-healthcare position the KB asks for, and in media finance it
is **unoccupied**: the customisation is an industry chart of accounts plus a cost-report shape, not a
new platform.

| Platform | Repo | Licence — read where the API was unclear | Stars / Forks | Last push | What it gives a production-finance build |
|---|---|---|---|---|---|
| **ERPNext** | [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | 41,661★ / 13,646f | 2026-11-26 | Full ERP: GL, AP/AR, purchase orders, projects, timesheets, multi-currency, multi-company. The general ledger posts automatically from every submitted transaction. **The strongest starting point in the tier** — and its framework is separately MIT |
| **Frappe Framework** | [frappe/frappe](https://github.com/frappe/frappe) | **MIT** | 11,164★ / 5,561f | 2026-11-26 | The platform ERPNext is built on, and **permissive**. A production-accounting app can be built as a Frappe app and stay MIT-compatible; this licence split is the most useful fact in this section |
| **Odoo** (Community) | [odoo/odoo](https://github.com/odoo/odoo) | **LGPL-3.0** — API said `NOASSERTION`; `LICENSE` (43,529 B) read: *"Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE, Version 3"* | 56,124★ / 34,425f | 2026-11-26 | Analytic accounting is the key module: cost centres per production, per episode, per department. ⚠️ Community only — **Odoo Enterprise is separately licensed**, and the two are routinely confused in client conversations |
| **Dolibarr** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | GPL-3.0 | 7,903★ / 3,634f | 2026-11-26 | Lighter ERP/CRM with accounting, projects and expense reports. Realistic for a single production company or a regional studio rather than a group |
| **Apache OFBiz** | [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | 1,151★ / 771f | 2026-11-26 | The only **fully permissive** ERP framework in the tier, with a real accounting module. Lower adoption and a steeper build, but no copyleft question ever arises — the right answer when the deliverable must ship closed |
| **Firefly III** | [firefly-iii/firefly-iii](https://github.com/firefly-iii/firefly-iii) | AGPL-3.0 | 25,348★ / 2,415f | 2026-11-26 | Personal/small-entity finance manager with a strong API. Useful as a **cashflow and petty-cash surface** for a single production, not as a group ledger. ⚠️ AGPL |
| **LedgerSMB** | [ledgersmb/LedgerSMB](https://github.com/ledgersmb/LedgerSMB) | GPL-2.0 — `LICENSE` (12,339 B) read | 579★ / 178f | 2026-11-25 | Double-entry accounting/ERP with a long operational history. Dependable, unfashionable, genuinely open |
| **GnuCash** | [Gnucash/gnucash](https://github.com/Gnucash/gnucash) | GPL-2.0-or-3.0 — `LICENSE` (19,423 B) read: *"mutually-compatible set of licenses … GNU General Public License, Version 2, or (at your option) Version 3"* | 4,429★ / 1,010f | 2026-11-26 | Desktop double-entry with proper accounting semantics. Its real value here is as a **reference implementation of a chart of accounts**, not as a deployment target |
| **EspoCRM** | [espocrm/espocrm](https://github.com/espocrm/espocrm) | AGPL-3.0 | 3,674★ / 1,060f | 2026-11-26 | The CRM half: financier, sales-agent, distributor and co-producer relationships — the pipeline that *precedes* the ledger. ⚠️ AGPL |
| **Kitsu / Zou** | [cgwire/kitsu](https://github.com/cgwire/kitsu) · [cgwire/zou](https://github.com/cgwire/zou) | AGPL-3.0 (both) | 779★ / 190f · 203★ / 148f | 2026-11-26 (both) | Production tracking with real man-day and bid data — the **operational source of truth a cost report must reconcile against**. Already catalogued in this file for the production plane; it is listed again because it is the join point for Pattern 27.5 |
| **CineSpend** | [ChrisTempel/CineSpend](https://github.com/ChrisTempel/CineSpend) | **MIT** | 8★ / 1f | 2026-10-06 | The only open film **budgeting** app, ten currencies, macOS-only. Unchanged since pass 17: prior art and a data-shape reference, **not** a base to build a client platform on |
| **Open Shot Designer** | [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | **GPL-3.0** — API said `NOASSERTION`; `LICENSE` (35,809 B) read: GPL-3.0-or-later | 47★ / 9f | 2026-11-26 | Production-planning suite (scheduling, call sheets). Now the **best-starred** open production-planning tool found; pushed on measurement day. Carries no accounting, and GPL-3.0 constrains redistribution |

### 🚫 Not open source, despite appearing in every search

**[akaunting/akaunting](https://github.com/akaunting/akaunting) — 10,349★ — is licensed under the
Business Source License** (`LICENSE.txt`, 3,654 B, read in full: MariaDB BSL text, Licensor
"Akaunting, Inc.", with a limited Additional Use Grant). GitHub reports `NOASSERTION`. It is the
highest-starred licence trap in this knowledge base and it sits in the exact category a media-finance
engagement searches first. See `repos/foundations.md` pass 27 for the full reading.

### What to propose, and what never to propose

**Never propose replacing the production accounting system of record** where one is in place.
Movie Magic Budgeting, Showbiz, Wrapbook, Cast & Crew, GreenSlate and Entertainment Partners are not
merely incumbent — they are **wired into payroll, union reporting and the auditors' expectations**,
and in several jurisdictions the incentive auditor expects reports in their shapes. A client who
cannot produce an auditor-recognised cost report because a bespoke ledger disagreed with the payroll
company has been actively harmed, and the credit itself can be delayed or lost.

**The defensible proposal is the layer those systems do not occupy**: an **incentive-eligibility and
claim-evidence layer** that reads the budget, the ledger, the payroll export and the production
tracker, computes qualification per jurisdiction as versioned rules-as-code, and emits a
submission-ready claim pack with every number traceable to its source document. It is permissively
licensable end to end (Catala Apache-2.0 + Frappe MIT + ledger BSD-3 + Timefold Apache-2.0), the
client owns the rule sets, **no incumbent sells it**, and it is the subject of **Patterns 27.1–27.5**.

## Platforms that enforce age ratings — added 2026-11-26 (pass 28)

The question this section answers: **if a client needs a catalogue where every title carries the right
rating in every territory and the player acts on it, what real system can be customised?** The answer
is honest and slightly uncomfortable: the enforcement platforms are the self-hosted media servers,
and the vocabulary comes from the Linux desktop.

| Platform | Licence | Scale | What it gives you in this plane | The catch |
|---|---|---|---|---|
| **Jellyfin** | **GPL-2.0** | 59,787★ / 5,879f, pushed 2026-11-26 | The most complete open enforcement surface: **45 per-territory rating tables**, per-user profiles, rating ceilings, and a working parental-control UI. Already in this KB as a media server; **this is the first pass to place it as a ratings platform.** | GPL-2.0 — fine for a self-hosted client deployment, a decision to make deliberately for a product. And the string-matching defect in `repos/foundations.md` must be fixed before it is trusted across territories. |
| **Seerr** | **MIT** | 13,359★ / 1,169f, pushed 2026-11-26 | Request and discovery layer in front of Jellyfin/Plex/Emby, with **per-user maximum movie and TV rating ceilings and an unrated-titles toggle**. Ratings are centralised in one constants file, which makes a territory-aware refactor tractable. | MIT and active — **the best-licensed starting point in the plane.** Its predecessor Overseerr is archived; do not start there. |
| **Kodi** (`xbmc/xbmc`) | **NOASSERTION** on the API (GPL-2.0 in practice) | 21,551★ / 6,692f, pushed 2026-11-26 | The client-side player with the widest device reach, where a rating has to actually gate playback. | Resolve the licence from the tree, and apply pass 8's rule: for a native stack, the licences that bind are those of the **linked** libraries, not the repo. |
| **AppStream / Flathub** | **LGPL-2.1** | 283★ / 147f, pushed 2026-11-24 | Not a media platform — **the vocabulary and the territory mapping.** This is where OARS becomes a per-country ladder. Treat it as the reference implementation to port, not a dependency to adopt. | A games/apps ladder, and a lossy projection of each board's real one. See the measured rung loss for AR and AU. |
| **Nebula** (`nebulabroadcast/nebula`) | already in this KB (pass 25) | — | The broadcast MAM/playout system where a rating has to reach the schedule and the on-air compliance log. | Its rating field is a free-text metadata key, not a typed `(system, value)` pair — the same defect as everything else in the plane. |

### What does **not** exist, stated plainly so nobody promises it

There is **no open-source equivalent of a classification-submission system** — no open client for
lodging a title with ESRB, PEGI, USK, GRAC, CERO, the BBFC or Brazil's ClassInd, and no open
implementation of the IARC questionnaire that Google Play, the Microsoft Store and Nintendo use to
issue ratings across territories from one self-declaration. `IARC age rating` returns **two
repositories, both at 0 stars**. The allocation of the certificate is the closed step, exactly as the
registry allocation was the closed step for ISRC and ISWC in pass 5 and for CPT and MedDRA in the
healthcare KB.

**So the honest architecture for a client is a hybrid:** OARS/AppStream for the declared criteria and
the territory mapping, Seerr/Jellyfin for enforcement, the board's own submission process for the
certificate, and **a typed `(system, value)` store of your own in the middle**, because nothing in the
open estate provides one. That middle piece is the billable work, and it is small.

## The interactive & branching-story tier — added 2026-11-26 (pass 29)

This tier answers one question: **if a client wants a branching experience in production next
quarter, what existing system do we customise?** All rows verified 2026-11-26 (`git ls-remote` plus a
licence read).

| Platform | Repo | Licence | Stars | What it is, and who runs it |
|---|---|---|---|---|
| **H5P** (content types) | [h5p/h5p-branching-scenario](https://github.com/h5p/h5p-branching-scenario) · [h5p/h5p-interactive-video](https://github.com/h5p/h5p-interactive-video) | **MIT** | 36★ / 267★ | The de-facto platform for branching scenarios in learning, onboarding, museum and brand experiences. Decision trees over video, with scoring. |
| **H5P** (host — PHP) | [h5p/h5p-php-library](https://github.com/h5p/h5p-php-library) | **GPL-3.0** | 156★ | The core runtime/host. ⚠️ Different licence from the content types above. |
| **H5P** (host — Node/TS) | [Lumieducation/H5P-Nodejs-library](https://github.com/Lumieducation/H5P-Nodejs-library) | **GPL-3.0** | 207★ | The host a web team would actually pick. Also copyleft. |
| **H5P in Moodle / WordPress** | [h5p/moodle-mod_hvp](https://github.com/h5p/moodle-mod_hvp) · [h5p/h5p-wordpress-plugin](https://github.com/h5p/h5p-wordpress-plugin) | GPL-3.0 / platform-GPL | 160★ / 77★ | The two deployment routes that need no new infrastructure. Moodle is GPL already, so the host licence costs nothing there. |
| **Twine** | [klembot/twinejs](https://github.com/klembot/twinejs) | **GPL-3.0** | 2,964★ | The authoring platform the client's writers may already know (it is taught in schools and newsrooms). Use it as a tool; do not embed it. |
| **Twine, headless** | [tmedwards/tweego](https://github.com/tmedwards/tweego) · [videlais/extwee](https://github.com/videlais/extwee) · [klembot/chapbook](https://github.com/klembot/chapbook) | BSD-2 / MIT / MIT | 169★ / 44★ / 103★ | The permissive half: compile Twine stories in CI and ship them inside your own product. |
| **Ren'Py** | [renpy/renpy](https://github.com/renpy/renpy) | MIT (docs-tree grant) | 7,065★ | The commercial visual-novel platform. Ships to Windows/macOS/Linux/Android/iOS/web from one script. |
| **WebGAL** | [OpenWebGAL/WebGAL](https://github.com/OpenWebGAL/WebGAL) | MPL-2.0 | 4,054★ | Browser-native VN platform, CN-origin, bilingual. The right pick when the deliverable is a URL. |
| **Godot + dialogue stack** | [godotengine/godot](https://github.com/godotengine/godot) + [dialogic](https://github.com/dialogic-godot/dialogic) + [godot_dialogue_manager](https://github.com/nathanhoad/godot_dialogue_manager) + [godot-ink](https://github.com/paulloz/godot-ink) | **all MIT** | 120,887★ / 6,194★ / 4,005★ / 793★ | The only **fully-MIT** authoring-to-shipping chain in this plane, across desktop, mobile, console and web. |
| **RDK Lightning** | [rdkcentral/Lightning](https://github.com/rdkcentral/Lightning) · [rdkcentral/Lightning-SDK](https://github.com/rdkcentral/Lightning-SDK) | Apache-2.0 | 204★ / 138★ | The TV/set-top app framework. This is the *only* open answer to "and how does it run on the operator's box?". |
| **BBC StoryPlayer** | [bbc/storyplayer](https://github.com/bbc/storyplayer) | **GPL-3.0** | 19★ | Broadcaster-grade object-based media player plus the Object Based Media Schema. Public-service R&D, still pushed this month, and the only broadcaster-shaped runtime that is open. |
| **BBC Audio Orchestrator** | [bbc/audio-orchestrator](https://github.com/bbc/audio-orchestrator) | **GPL-3.0** | 11★ | Companion-device orchestrated audio. A prototype, and the only one. |
| **OpenFMV** | [Comedian1926/OpenFMV](https://github.com/Comedian1926/OpenFMV) | MIT | 241★ | Local-first editor for interactive video and branching scenes; the project is new in 2026. The best permissive starting point for branching *video* specifically. |

### This tier does **not** obey this file's licence law — and that is the finding

Every earlier tier in this file bent one way: permissive at the edges, copyleft in the middle. Here it
is **split by role**: the *authoring* tools are copyleft (Twine GPL-3.0, H5P hosts GPL-3.0,
StoryPlayer GPL-3.0) while the *runtimes and formats* are permissive (ink, Yarn, Godot, Ren'Py,
Lightning, OpenFMV). The practical consequence is the opposite of the usual advice: **adopt the
copyleft tools as tools** — nobody ships Twine to a customer — **and build the shipped artefact on
the permissive runtimes.** A proposal that embeds an authoring UI is a GPL conversation; a proposal
that embeds a player is not.

### Gap: there is no open interactive-experience *delivery platform*

There is no interactive equivalent of PeerTube or Owncast — nothing that stores, versions, serves,
measures and A/B-tests a branching experience. The pieces exist separately (a player, a story format,
an analytics pipeline from pass 7) and nothing joins them. Note that **the market retreated from this
category**: Netflix withdrew its interactive catalogue in stages ending 2025-05-12, citing the
technology as "limiting". So the honest reading is not "an obvious product is missing" but **"the
platform shape failed once already"** — which is why `compose/patterns.md` pass 29 points the same
components at learning, brand experience, CTV and AI characters instead.

---

## Pass 30 (2026-11-26) — platforms for answer-engine discovery & referral measurement

### ⛔ The platform refusal, stated first

**There is no open-source "AI visibility platform" in the sense this file normally means the word** —
no Odoo, no OpenMRS, no Moodle for this plane. Searched and measured. What exists is three tiers, and
the shape of the tiering is the commercial finding:

| Tier | What's in it | Licence reality |
|---|---|---|
| **Permissive, self-hostable, general-purpose** | `umami` (MIT, 40,403★), `goaccess` (MIT, 21,158★), `lissy93/web-check` (MIT, 35,661★) | ✅ Buildable. But **none of them is about AI discovery** — they are analytics and inspection tools you must *extend* into this plane. |
| **Copyleft analytics** | `matomo` (GPL-3.0, 22,064★), `plausible` (AGPL-3.0, 29,945★), `matomo-org/device-detector` (LGPL-3.0) | ⚠️ Matomo is the most *customisable* platform here and the most licence-constrained. AGPL on a hosted service is the hard one. |
| **Purpose-built for AI visibility** | `loamly` (MIT, **21★**, dormant since 2026-01-28); a handful of WordPress plugins (RowanWeb Bot Traffic, Referenced, Crawlantix, BotSieve) | ❌ Not a platform tier. Several plugins ship data to an external service on a token, which is a **data-governance question before it is a feature question**. |
| **Proprietary** | Ahrefs Bot Analytics, Cloudflare Attribution Business Insights, Semrush AI Visibility Toolkit, AthenaHQ, Rankscale, Writesonic | 🔒 Closed. These define what buyers expect the category to do. |

**The consequence for a Globant engagement is unusually clean:** in most planes this KB records, the
advice is "customise the incumbent open platform." Here the incumbent open platform **does not
exist**, and the two permissive bases (`umami`, `goaccess`) are generic. So this is a **build**
engagement on permissive foundations, not a customisation engagement — and it is one of the few
planes in this KB where that is the honest recommendation rather than a sales preference.

### Where the discovery metadata is actually emitted — the CMS tier

The platforms that decide whether a media client is machine-readable are the ones already recorded in
this file: **WordPress** and **Drupal** (both carry `llms.txt` modules/plugins — note pass 30's
finding that the file is a measured dud before installing one), plus the headless tier. The practical
point: schema.org markup, news sitemaps and clean main-content extraction are **CMS template work**,
not a separate product. `schemaorg/schemaorg` (Apache-2.0, 6,320★, already in this KB) and
`ekalinin/sitemap.js` (MIT, 1,710★) are the artefacts; the CMS is where they ship.

### The one platform-shaped gap worth naming

**A publisher-side "answer-engine ledger" product does not exist in open source**: one place that
joins (a) crawler hits from logs, (b) chatbot referrals, (c) Google Search Console generative-AI
impressions, and (d) human sessions, into a single weekly view with an explicit, honest statement of
what is **unmeasurable**. Every component is permissive and available (`goaccess`,
`crawler-user-agents`, `umami`), the demand is evidenced by the proprietary tier's existence, and the
integration is the product. See `compose/patterns.md` pass 30, pattern **P17**.

⚠️ One hard dependency is **unverified**: whether Search Console's generative-AI data is reachable
through the **Search Console API** or only the UI could not be confirmed — `developers.google.com`
does not resolve from this session (outside the allowed network domains). Treat the API as **not
confirmed**; scope the first iteration around a manual export and say so in the proposal.

## The live-event, show-control & stagecraft tier — added 2026-11-27 (pass 31)

These are the "Odoo for live events": complete, installable systems that a venue, touring production
or installation already runs, and that an AI layer can sit on top of. **The licence shape of this tier
breaks the rule that holds elsewhere in this file** — the KB's standing finding is *permissive at the
pipeline, copyleft at the platform*, and here the single most complete platform, QLC+, is
**Apache-2.0**. It is the clearest counter-example in the whole KB, and it is the reason this plane is
worth leading with commercially.

| Platform | Repo | Licence | Stars | What it replaces | AI layer to add |
|---|---|---|---|---|---|
| **QLC+** | [mcallegari/qlcplus](https://github.com/mcallegari/qlcplus) | **Apache-2.0** | 1,593★ | An entry/mid-tier lighting console (dot2, Onyx-class) | Cue generation from a script or audio; natural-language patching. `lights-pi` already bridges MCP→QLC+ |
| **Bitfocus Companion** | [bitfocus/companion](https://github.com/bitfocus/companion) | MIT + CLA | 2,376★ | Proprietary control-surface middleware | Agent-authored button pages per show; anomaly alerts on device state |
| **Chataigne** | [benkuper/Chataigne](https://github.com/benkuper/Chataigne) | GPL-3.0 | 1,718★ | QLab-class cueing for installations and museums | Sensor→state-machine authoring; the agent writes the state machine, a human approves it |
| **xLights** | [xLightsSequencer/xLights](https://github.com/xLightsSequencer/xLights) | GPL-3.0 | 768★ | Pixel-show sequencing suites | Music→sequence generation; this is the one place the agent layer already has traction (32★, 10 forks) |
| **Falcon Player (FPP)** | [FalconChristmas/fpp](https://github.com/FalconChristmas/fpp) | ⚠️ GPL-2 + LGPL-2.1 + **CC-BY-ND** | 747★ | Dedicated show-playback appliances | **Read the licence manifest before any client work** — some components may not be modified at all |
| **Open Lighting Architecture** | [OpenLightingProject/ola](https://github.com/OpenLightingProject/ola) | LGPL-2.1 (in `COPYING`) | 773★ | Proprietary protocol-conversion boxes | The integration substrate: one daemon between an agent and every DMX transport |
| **Linux Show Player** | [FrancescoCeruti/linux-show-player](https://github.com/FrancescoCeruti/linux-show-player) | GPL-3.0 | 314★ | QLab (macOS-only, proprietary) for sound playback | Cue-list generation from a script; auto-levelling |
| **BlenderDMX** | [open-stage/blender-dmx](https://github.com/open-stage/blender-dmx) | GPL-3.0 | 291★ | Proprietary pre-visualisation (WYSIWYG-class) | Pre-vis from an MVR scene; render a look before the rig is built |
| **MapMap** | [mapmapteam/mapmap](https://github.com/mapmapteam/mapmap) | GPL-3.0 | 731★ | MadMapper / Resolume-class mapping | Automated surface calibration; content fitting |
| **WLED** | [wled/WLED](https://github.com/wled/WLED) | **EUPL-1.2** | 19,132★ | Proprietary LED controllers | Scene generation; but note the EU-law copyleft before embedding |

### How to add the AI layer in this tier

The integration seam is unusually clean, and it is the reason this plane is a good first engagement:
**QLC+ exposes a web API, OLA exposes a daemon, and both speak sACN/Art-Net.** An agent never has to
touch a fixture directly — it writes to a console or a daemon that already knows how to. That is the
opposite of the generative-media planes, where the agent *is* the pipeline.

Sequence it: (1) agent proposes, (2) console holds the authoritative show file, (3) a human programmer
reviews in pre-vis, (4) the rig executes. The reviewable artefact in step 2–3 is **MVR**
([python-mvr](https://github.com/open-stage/python-mvr), MIT) — treat it exactly as this KB treats
`.otio` in the editorial handoff.

### Gaps in this tier — stated as gaps

- **There is no open venue-operations platform.** Ticketing has open options already recorded in this
  file from pass 19; **crewing, scheduling, equipment inventory and stage management do not** —
  `stage management`, `front of house` and `touring` were absolute zeros across 1.9 MB of this KB
  before this pass, and the search produced no open platform for any of them. The industry runs on
  spreadsheets and proprietary SaaS. This is the largest unserved platform gap found in this plane.
- **Ride and attraction control is not open and should not be proposed as such** — safety-rated PLC
  engineering with injury liability. See `repos/foundations.md`.
- **Fixture data is registration-gated** (GDTF Share account, per-manufacturer terms). The platform is
  free; the data that makes it useful is not. Resolve this before quoting any live-event build.

## The device, TV-platform & middleware tier — added 2026-11-27 (pass 32)

Added 2026-11-27 (pass 32). These are the runnable systems on the *endpoint* side of the plane — the
TV OS, the broadcast middleware and the reference clients a client engagement can actually start
from and put an agentic layer on. All verified 2026-11-27; licences read from file where the GitHub
API returned `NOASSERTION`/`NONE`.

### The regional middleware — and this is the part that is **MIT, by design**

Every region runs a *different* interactive-TV stack, each with its own open reference
implementation. A pan-regional client needs all four; none of them was in this KB before this pass.

| Platform | Repo | Licence | Stars | Last push | Region & role |
|---|---|---|---|---|---|
| **ORB (Open Red Button)** | [OpenRedButtonProject/orb](https://github.com/OpenRedButtonProject/orb) | **Apache-2.0** | 24★ | **2026-11-19** | **EMEA.** The only open-source HbbTV stack: JS + C++ over Android WebView/Chromium and RDK/WPE. Launched by Ocean Blue Software (2021); vendor claims it is the only mass-deployed open HbbTV solution. ⚠️ Production needs browser patches, platform integration and DRM — commercial support exists. |
| **HbbTV Reference Application** | [HbbTV-Association/ReferenceApplication](https://github.com/HbbTV-Association/ReferenceApplication) | MIT | 90★ | 2026-03-03 | **EMEA.** The association's own reference app. MIT — unusually open for a broadcast body. |
| **DVB-I Reference Client** | [DVBProject/DVB-I-Reference-Client](https://github.com/DVBProject/DVB-I-Reference-Client) | MIT | 74★ | **2026-11-17** | **EMEA/Global.** Built by Sofia Digital for the DVB Project. Back end generates/edits **service lists**; front ends are an **HbbTV OpApp** and an **Android PWA**. The single best starting point for an IP-linear channel product. |
| **DVB-I Central Service Registry** | [DVBProject/DVB-I-Reference-CSR](https://github.com/DVBProject/DVB-I-Reference-CSR) | MIT | 14★ | 2025-09-23 | **EMEA/Global.** Service-list discovery registry — the piece that makes DVB-I work across territories. |
| **Hybridcast Connect SDKs** | [nhkrd/hyconet4j](https://github.com/nhkrd/hyconet4j) (Java) · [nhkrd/antwapp4hc](https://github.com/nhkrd/antwapp4hc) (TV emulator) · [nhkrd/hyconet.js](https://github.com/nhkrd/hyconet.js) · [nhkrd/node-red-contrib-hyconet](https://github.com/nhkrd/node-red-contrib-hyconet) | **MIT** (all four) | 15★ / 21★ / 7★ / 7★ | 2021-11-17 / 2021-11-17 / 2020-09-29 / 2020-09-30 | **APAC (Japan).** NHK's own reference implementations of Hybridcast Connect (IPTVFJ STD-0010/0011, standardised Sep 2018). ⚠️ **All four dormant 5+ years** — see the warning below. |
| **Ginga** | [TeleMidia/ginga](https://github.com/TeleMidia/ginga) | **GPL-2.0** | 53★ | 2024-11-25 | **LATAM (Brazil).** PUC-Rio's implementation of the Ginga standard (ITU-T H.761, ABNT NBR 15606). The application layer of Brazil's **TV 3.0 / DTV+**. ⚠️ GPL-2.0, and 2 years since last push. |
| **OpenBA NextGen TV** | [openBA-NextGenTV/OpenBA-NextGenTV](https://github.com/openBA-NextGenTV/OpenBA-NextGenTV) | **MIT** | 15★ | **2022-09-21** | **North America.** Sinclair's open-sourced ATSC 3.0 broadcast application. ⚠️ **Dormant 4.2 years** — the NA region's only open broadcast-app artefact, and nobody has touched it. |
| **node-hbbtv** | [fraunhoferfokus/node-hbbtv](https://github.com/fraunhoferfokus/node-hbbtv) | **LGPL-3.0** | 51★ | 2025-03-07 | **EMEA.** Fraunhofer FOKUS' feature-complete HbbTV 2.0 **companion-screen** implementation, incl. a polyfill for web apps. ⚠️ LGPL — dynamic linking is fine, static bundling is not. |
| **HbbPlayer** | [Samsung/HbbPlayer](https://github.com/Samsung/HbbPlayer) | MIT | 61★ | **2018-06-26** | **EMEA.** Samsung's HbbTV media player, open-sourced then abandoned 8.4 years ago. Reference only. |

**⚠️ The pattern to brief a client on: the regional middleware is permissive and dormant.** Nine of
the twelve repos above are MIT or Apache-2.0 — standards bodies license openly because they want
adoption. But **six of them have not been pushed in over a year, and three are 4–8 years cold.**
The NA artefact (`openBA`) and the whole APAC Hybridcast toolchain are the extreme cases. These are
**specifications with reference code attached, not maintained products.** Budget to adopt and
maintain the code, not to depend on it — and read each one as evidence of what the standard requires
rather than as a supported SDK.

### The TV operating systems and consumer media platforms — **and here the licence flips to copyleft**

| Platform | Repo | Licence | Stars | Last push | Role |
|---|---|---|---|---|---|
| **webOS Open Source Edition** | [webosose/build-webos](https://github.com/webosose/build-webos) | **Apache-2.0** (declared in README; **no licence file**) | 732★ | 2025-04-01 | LG's open TV OS build layer. The only open TV *operating system* of a top-3 vendor. Pair with [`enactjs/enact`](https://github.com/enactjs/enact) (Apache-2.0, 347★) for the app layer. |
| **RDK Services** | [rdkcentral/rdkservices](https://github.com/rdkcentral/rdkservices) | Apache-2.0 | 44★ | 2026-11-18 | The operator set-top stack (Thunder plugins) — Comcast/Sky lineage. With [`ThunderJS`](https://github.com/rdkcentral/ThunderJS) (Apache-2.0, 6★) for JS control. |
| **Jellyfin** | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | **GPL-2.0** | 59,790★ | 2026-11-26 | The free media system — server + API, with clients on every TV platform. The largest platform in this tier by two orders of magnitude. |
| **Kodi** | [xbmc/xbmc](https://github.com/xbmc/xbmc) | **GPL-2.0-or-later** (read from `master/LICENSE.md`, 290 B) | 21,552★ | **2026-11-27** | The media-centre application; the de facto reference for TV-UI navigation patterns. Pushed the day of this pass. |

**📌 This tier confirms `intel/trends.md` trend 4 ("permissive at the pipeline, copyleft at the
platform") and adds a sharper rule.** The split here is not pipeline-vs-platform, it is
**standards-body-vs-product**: the four regional broadcast stacks written by standards bodies and
public broadcasters (DVB, HbbTV Association, NHK, Sinclair) are **MIT**, while every consumer
*product* in the tier (Jellyfin GPL-2.0, Kodi GPL-2.0+, Ginga GPL-2.0, node-hbbtv LGPL-3.0) is
**copyleft**. → For a client deliverable that must stay proprietary, the regional reference clients
are the safe starting point and the media platforms are not. ORB (Apache-2.0) is the one place where
a *platform-grade* implementation is also permissive, which is why it matters out of proportion to
its 24 stars.

### ⛔ Gaps in this tier, stated as gaps

- **There is no open Roku platform.** Roku OS is closed; the open ecosystem is *tooling only* —
  [`rokucommunity/brighterscript`](https://github.com/rokucommunity/brighterscript) (MIT, 212★,
  pushed 2026-11-27), [`roku-deploy`](https://github.com/rokucommunity/roku-deploy) (MIT, 60★),
  [`roku-debug`](https://github.com/rokucommunity/roku-debug) (MIT, 19★),
  [`vscode-brightscript-language`](https://github.com/rokucommunity/vscode-brightscript-language)
  (MIT, 132★). All four MIT, all pushed within a week of this pass, all community-run with **no
  vendor backing**. For the #1–#2 TV OS in the United States, the entire open toolchain is ~423
  stars maintained by volunteers.
- **There is no open Tizen platform either** — only [`Samsung/Wits`](https://github.com/Samsung/Wits)
  (Apache-2.0, 125★, 2026-05-12), Samsung's own hot-reload tool for Tizen web apps.
- **The HbbTV conformance test suite is not open at all**: licensed only to member companies and
  tracked in a members-only SVN repository. A client needing certified HbbTV output must buy
  membership or use a registered test centre — budget for it.

---

## Pass 33 addendum (2026-11-27) — monitoring, watching & archiving platforms

> Verified 2026-11-27: existence via `git ls-remote`, licence by reading the file, last commit via
> shallow clone. No star counts this pass (API scoped to session repos — see `agents/top.md` pass 33).

**The procurement fact for this plane:** unlike every other plane in this file, **the permissive
options here are the good ones**. The copyleft tier is real but avoidable, and the one self-hostable
product that calls itself "media intelligence" is both AGPL-3.0 and a single-maintainer project.

### ✅ Permissive — embed freely in a client deliverable

| Platform | Licence | Last commit | What it is |
|---|---|---|---|
| [dgtlmoon/changedetection.io](https://github.com/dgtlmoon/changedetection.io) | **Apache-2.0** (11,381 B) | **2026-11-27** | Self-hosted web-page change detection with notifications (email, Slack, Discord, Telegram, webhooks). **The "watch this page" primitive** — competitor newsrooms, regulator pages, rival press rooms, pricing pages. Committed on the day of this pass. The single most reusable platform on this plane. |
| [miniflux/v2](https://github.com/miniflux/v2) | **Apache-2.0** (10,173 B) | 2026-11-26 | Minimalist, single-binary feed reader with a clean API. **The permissive feed-ingestion service** — the Apache-licensed answer where FreshRSS and RSSHub are AGPL. |
| [RSS-Bridge/rss-bridge](https://github.com/RSS-Bridge/rss-bridge) | **Unlicense** (public domain) | 2026-11-25 | Generates feeds for sites that publish none. Public domain — no obligations whatsoever. Licence found only in `UNLICENSE`; see the probe correction in `agents/top.md` pass 33. |
| [huginn/huginn](https://github.com/huginn/huginn) | MIT (1,097 B) | **2026-11-27** | Self-hosted agent system for watching and acting on events — the permissive orchestration layer between collection and alerting. Committed the day of this pass. |
| [ArchiveBox/ArchiveBox](https://github.com/ArchiveBox/ArchiveBox) | MIT (1,069 B) | 2026-11-26 | Self-hosted web archiving. **MIT, which makes it the clearance-safe archive tier** — contrast browsertrix-crawler below. |
| [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | 🔴 **`MIT AND OpenLDAP AND BUSL-1.1`** (SPDX read from `LICENSE`, 468 B, 2026-12-26) — **this cell said `MIT` until pass 163** | 2026-11-26 | Fast typo-tolerant search. The retrieval surface over a clippings corpus when OpenSearch is heavier than needed. |
| [ranahaani/GNews](https://github.com/ranahaani/GNews) | MIT (1,068 B) | 2026-10-25 | Google News query client. ⚠️ Small library, and see the **14-edition duplication trap** in `compose/patterns.md` pattern 51 before using it to compute anything. |

### ⚠️ Copyleft — useful, but keep out of the shipped artifact

| Platform | Licence | Last commit | Note |
|---|---|---|---|
| [FreshRSS/FreshRSS](https://github.com/FreshRSS/FreshRSS) | **AGPL-3.0** (34,522 B) | **2026-11-27** | Mature self-hosted aggregator, very actively maintained. Run as a separate service; do not link into a deliverable. |
| [DIYgod/RSSHub](https://github.com/DIYgod/RSSHub) | **AGPL-3.0** (34,522 B) | **2026-11-27** | Feeds for "anything", with a very large adapter library — operationally the most capable collector here, and the most licence-constrained. |
| [searxng/searxng](https://github.com/searxng/searxng) | **AGPL-3.0** (34,519 B) | 2026-11-26 | Self-hosted metasearch; a discovery tier for finding mentions search APIs will not return. |
| [webrecorder/browsertrix-crawler](https://github.com/webrecorder/browsertrix-crawler) | **AGPL-3.0** (34,522 B) | 2026-11-26 | High-fidelity WACZ crawling — better capture quality than ArchiveBox, worse licence. **If the archive must ship inside the product, use ArchiveBox (MIT); if it is an internal service, use this.** |
| [Scognamiglio1969/radar-intelligence](https://github.com/Scognamiglio1969/radar-intelligence) | **AGPL-3.0** (34,522 B) | 2026-09-17 | **The only self-hostable platform that positions itself as "media intelligence / social listening"** — an open alternative to Talkwalker/Brandwatch. ⚠️ Single maintainer, ~2 months quiet, AGPL. Recorded because it is the category's *only* entrant, not because it is ready. |

### ⛔ The institutional gap — the world's largest public media monitor has no repo

**Europe Media Monitor (EMM)**, run by the European Commission's **Joint Research Centre**, tracks
**~20,000 news sites, ~500,000 pages per day, in 80 languages across 150 countries**, with
clustering, multi-label classification, cross-script name-variant matching and topic
detection/tracking, and now integrates LLMs. It partners with WHO on the EIOS epidemic-intelligence
initiative. Public applications at `media-monitor.europa.eu`.

**It is not open source.** There is no repository to clone, fork or build on — it is an institutional
system with public web applications and a research contact address. Searched on 2026-11-27 for a JRC
EMM code repository; **none exists publicly.**

This is the informed gap of the pass: **Europe operates the most capable multilingual media
monitoring system in the world and publishes none of its code**, while the EMEA market simultaneously
demands digital sovereignty and self-hosting (DPP European Media Trends 2026). An EU-resident,
self-hosted monitoring stack assembled from the Apache/MIT substrate above is therefore a *build*,
not a *procurement* — see `intel/market.md` → Opportunities by region → EMEA.

### ⛔ And the category that genuinely does not exist

There is **no open-source implementation of AMEC's Integrated Evaluation Framework** — the industry's
own measurement standard (see `intel/trends.md` pass 33). The framework is free to use and the
standard is settled; **no repo implements it.** Searched 2026-11-27: the open-source results for
"PR measurement dashboard" are overwhelmingly GitHub *pull-request* dashboards, which is a naming
collision, not a market. `pr-radar` (MIT, 6 days old) is the only thing in the vicinity.

---

## Pass 34 addendum (2026-11-27) — the ad-integrity, verification & consent platform tier

Verified 2026-11-27. The question this tier answers: **what can a client actually run, self-hosted,
to check that the ads it bought or sold were real, authorised, viewable and safely placed?**

### What you can self-host today

| Platform | Repo | License | Stars | Last push | What it gives a client |
|---|---|---|---|---|---|
| **Prebid Server** | [prebid/prebid-server](https://github.com/prebid/prebid-server) | Apache-2.0 | 595 | 2026-11-26 | The real-time auction, self-hosted. **The only permissively-licensed, production-grade auction platform in open source** — and the place where a supply-chain (`schain`) policy can actually be *enforced* rather than reported on, because you own the code path. |
| **Prebid.js** | [prebid/Prebid.js](https://github.com/prebid/Prebid.js) | Apache-2.0 | 1,619 | 2026-11-27 | The client-side half; pushed on the day of this pass. |
| **Matomo** | [matomo-org/matomo](https://github.com/matomo-org/matomo) | GPL-3.0 | 22,066 | 2026-11-27 | Self-hosted analytics with real bot exclusion. The client owns the counting party — the single most useful structural change available to a publisher on this plane. Copyleft: deploy, do not embed. |
| **Jitsu** | [jitsucom/jitsu](https://github.com/jitsucom/jitsu) | **MIT** | 5,142 | 2026-11-26 | Scriptable event ingestion. **The permissive choice in this tier.** |
| **PostHog** | [PostHog/posthog](https://github.com/PostHog/posthog) | MIT Expat except `ee/` | 41,180 | 2026-11-27 | Product analytics; usable permissively if `ee/` is avoided. |
| **CrowdSec** | [crowdsecurity/crowdsec](https://github.com/crowdsecurity/crowdsec) | MIT | 15,814 | 2026-11-25 | Deployed as the pre-bid GIVT gate: crowdsourced malicious-IP intelligence, free, updated continuously. **The highest-leverage unused component on this plane.** |
| **OWASP CRS + Coraza** | [coreruleset/coreruleset](https://github.com/coreruleset/coreruleset) / [corazawaf/coraza](https://github.com/corazawaf/coraza) | Apache-2.0 / Apache-2.0 | 3,376 / 4,061 | 2026-11-27 / 2026-11-26 | Rules plus an embeddable engine — put traffic filtering *inside* the ad server. |
| **ALTCHA** | [altcha-org/altcha](https://github.com/altcha-org/altcha) | MIT | 2,923 | 2026-11-20 | Proof-of-work human check that does not export user data to a US vendor — the EMEA-safe CAPTCHA. |
| **Ads.txt Manager (WordPress)** | [10up/ads-txt](https://github.com/10up/ads-txt) | GPL-2.0 | 61 | 2026-11-24 | For the very large population of publishers whose CMS is WordPress, this is the entire declaration-management product, maintained, free. |
| **Cookie Consent + iabtcf-es** | [orestbida/cookieconsent](https://github.com/orestbida/cookieconsent) + [InteractiveAdvertisingBureau/iabtcf-es](https://github.com/InteractiveAdvertisingBureau/iabtcf-es) | MIT + Apache-2.0 | 5,786 + 156 | 2026-11-22 / 2026-11-03 | A self-hosted consent UI plus the official TCF encoder. ⚠️ **Read the limit below before quoting this as a CMP.** |

### ⛔ The three things you cannot self-host, and why — read before scoping

This is the procurement core of the plane. Each of these is blocked by an **accreditation**, not by a
licence or a missing repository.

1. **An MRC-accredited invalid-traffic number.** The Media Rating Council accredits IVT measurement,
   and accreditation distinguishes **GIVT** (general — bots, spiders, datacenter traffic; *required*
   for accreditation) from **SIVT** (sophisticated — hijacked devices, falsified impressions, ad
   stacking; MRC *strongly recommends* removing it but does not mandate it for accreditation).
   HUMAN's platform was accredited for both GIVT and SIVT under the IVT 2.0 addendum per an MRC letter
   of **2026-04-14**. **You can compute GIVT yourself from the permissive substrate above. You cannot
   make the resulting number accredited.** When a client says "we need IVT measurement", establish
   first whether they need the *number* or the *accreditation* — the costs differ by orders of magnitude.
2. **In-app and CTV viewability.** The OM SDK **JavaScript** clients are Apache-2.0 and self-hostable.
   The **native** library (iOS / Android / CTV) is a Tools Portal download governed by Tech Lab's OM
   SDK **compliance programme**; v1.5 (June 2024) is the current line and CTV format support was
   expanded on **2026-11-10**. Web: build it. App and CTV: integrate the certified SDK, usually via
   an ad SDK that already embeds it.
3. **A valid TCF consent string in production in the EU.** A CMP must be **registered with IAB Europe
   and issued a CMP ID** for its string to be accepted by the framework. `orestbida/cookieconsent`
   (5,786★, MIT) is the most-starred consent UI in open source and **is not a registered CMP**;
   `iabtcf-es` gives you the codec, not the registration. ⚠️ A self-hosted consent stack is a correct
   and defensible build for GDPR *consent capture* and a wrong one if the requirement is literally
   "emit a TCF string our SSPs will honour."

### ⛔ And two tiers that have no platform at all

- **Brand safety / suitability: no open-source platform exists.** Not a thin market — a zero. 465
  repositories match `brand safety` and none is a brand-safety tool (`agents/top.md` pass 34). The
  **IAB Content Taxonomy** that such a platform would classify against is **CC BY 3.0 and free**
  ([InteractiveAdvertisingBureau/Taxonomies](https://github.com/InteractiveAdvertisingBureau/Taxonomies),
  229★, 2026-10-27) — so the vocabulary is available and nobody has built the classifier. Meanwhile
  **GARM, whose Brand Safety & Suitability Framework the whole industry still uses, was discontinued
  by the WFA in August 2024 and the X/WFA settlement reportedly commits the WFA never to revive it or
  anything similar.** The framework in universal use has **no maintaining body.** For a consultancy
  this is an opportunity with a caveat: there is no standards body to certify an implementation
  against, so the deliverable must be the client's *own documented policy*, not a claim of conformance.
- **Supply-path optimisation: no platform, open or otherwise, in open source.** 53 repositories match
  the term and all are logistics or crypto. Prebid Server is the only place the work can be done,
  because it is the only auction you can modify.

### The honest shape of a self-hosted ad-integrity stack, 2026

Permissive and real: **Prebid Server (Apache-2.0) + CrowdSec (MIT) + OWASP CRS/Coraza (Apache-2.0) +
crawler-user-agents (MIT) + Matomo or Jitsu for first-party counting + iabtcf-es (Apache-2.0) for the
consent codec + SPO-sellers-json-crawler (Apache-2.0) for the declaration graph.** That stack gives a
client GIVT filtering it controls, a supply graph it can audit, an auction it can police and a count it
owns. It does **not** give an accredited number, in-app viewability, a TCF registration or a
suitability verdict — and a proposal that is clear about that line will survive procurement better
than one that is not.

---

## Pass 35 addendum (2026-11-27) — the graphics-desk platform tier (**the rigs are open; the thing newsrooms pay for is not**)

### ⛔ The correction this pass exists to make: **Datawrapper is not open source, and 2026 guides still say it is**

Every newsroom-tooling guide surfaced this pass describes Datawrapper as open source — one data
journalist's 2026 toolkit says verbatim that it "is open-source but offers cheap paying options for
hosting." **Verified 2026-11-27, that is false**, and the evidence is in the org itself:

| Repo | License | Stars | Last push | State |
|---|---|---|---|---|
| [datawrapper/datawrapper](https://github.com/datawrapper/datawrapper) | **no `LICENSE` file at all** (API: `NOASSERT`; raw fetch of `LICENSE`/`LICENSE.md`/`COPYING` on `main` and `master`: **not found**) | 1,465 | 2025-03-30 | active — but the description reads *"Utility functions developed for Datawrapper."* **This is not the application.** |
| [datawrapper/chart-core](https://github.com/datawrapper/chart-core) | MIT | 10 | 2021-09-06 | **ARCHIVED** |
| `datawrapper/frontend` | none | 10 | 2021-09-06 | **ARCHIVED** |
| `datawrapper/api` | none | 12 | 2021-09-08 | **ARCHIVED** |
| `datawrapper/orm` | none | 4 | 2021-09-06 | **ARCHIVED** |

The four repositories that constituted the self-hostable product were **all archived within three
days of each other in September 2021**. The 1,465-star repo that still carries the product's name is
a utility library with no licence grant. **You cannot self-host Datawrapper in 2026**, and a proposal
that assumes otherwise fails at the first architecture review.

**The proof that this gap is real and priced — and it is the best single artifact found this pass:**
ABC Australia publishes its entire graphics desk under MIT, and also maintains
[abcnews/interactive-datawrapper-scrollyteller](https://github.com/abcnews/interactive-datawrapper-scrollyteller)
(MIT, 2026-11-16) — **an MIT-licensed wrapper whose only job is to put a closed SaaS chart inside
their open scrollyteller.** The most open desk in the world still rents the embed. That is the
market gap stated by someone who had every incentive to close it.

Also proprietary, for the avoidance of a scoping error: **Flourish** (Canva-owned; no repo — and the
most-named tool in a LATAM survey of investigative and data journalists) and **Highcharts**
(12,502★, `license.txt` → `shop.highcharts.com`, no `LICENSE` file).

### ✅ The newsroom desk rigs you can actually adopt — all permissive, all verified

These are complete, opinionated *platforms* for producing and publishing graphics, in the same sense
Odoo is a platform for ERP: a running system you customise, not a library you call.

**ABC Australia (`abcnews`) — 231 repos, and the most active open graphics desk on earth.**

| Repo | License | Stars | Last push | Role in the rig |
|---|---|---|---|---|
| [abcnews/odyssey](https://github.com/abcnews/odyssey) | **MIT** | 22 | **2026-11-26** | The story-format engine the rest plugs into. |
| [abcnews/odyssey-scrollyteller](https://github.com/abcnews/odyssey-scrollyteller) | **MIT** | 114 | 2022-06-08 | Scrollytelling sections inside an Odyssey story. Stable, not dead — `odyssey` carries the churn. |
| [abcnews/scrollyteller](https://github.com/abcnews/scrollyteller) | **MIT** | 36 | 2023-02-27 | The React component form. |
| [abcnews/svelte-scrollyteller](https://github.com/abcnews/svelte-scrollyteller) | **no licence field** | 6 | **2026-11-25** | "Scrollytelling, but in Svelte" — the direction of travel, and **unlicensed**. Ask before you ship it. |
| [abcnews/chart-builder](https://github.com/abcnews/chart-builder) | **MIT** | 3 | **2026-11-27** | A chart scrollyteller. **Pushed today.** |
| [abcnews/interactive-isobands](https://github.com/abcnews/interactive-isobands) | **MIT** | 0 | 2026-11-26 | Gridded data → isobands; the weather/climate map primitive. |
| [abcnews/components-dataviz](https://github.com/abcnews/components-dataviz) | **no licence field** | 0 | 2026-11-26 | The shared dataviz components — and the shared components are the unlicensed ones. |
| [abcnews/palette](https://github.com/abcnews/palette) | **no licence field** | 1 | 2026-11-24 | ABC News colour palettes. Design tokens, no grant. |
| [abcnews/d3-layout-narrative](https://github.com/abcnews/d3-layout-narrative) | **MIT** | 194 | 2016-04-05 | XKCD-style narrative charts. Their most-starred artifact, and a decade old. |

**Read the licence column before the star column.** The *libraries* are MIT; the *design system*
(`palette`, `components-dataviz`) and the newest framework work (`svelte-scrollyteller`) carry **no
licence at all**. A desk that publishes everything can still leave the shared pieces ungranted —
which is exactly the part an integrator wants to reuse.

**NPR (`nprapps`) — 212 repos; the rig lineage, MIT throughout.**

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [nprapps/interactive-template](https://github.com/nprapps/interactive-template) | **MIT** | 70 | **2026-11-25** | The current Node template for news apps and interactive pages. The live one. |
| [nprapps/dailygraphics-next](https://github.com/nprapps/dailygraphics-next) | **MIT** | 72 | 2026-09-03 | The daily-graphics rig, 2.0. |
| [nprapps/dailygraphics](https://github.com/nprapps/dailygraphics) | **MIT** | 294 | 2024-02-13 | The original rig — **4× the stars of its successor.** Read that as adoption inertia, not as a recommendation. |
| [nprapps/pym.js](https://github.com/nprapps/pym.js) | **MIT** (1,047 B `LICENSE`, `package.json` v1.3.2, both raw-verified; stars/push **not retrievable** — see `repos/foundations.md`) | n/a | n/a | Responsive iframes. The humble piece that makes an embedded chart resize in someone else's CMS. |
| [nprapps/copytext](https://github.com/nprapps/copytext) | **MIT** | 224 | 2018-06-12 | A spreadsheet as a native object — **the pattern that lets an editor change story copy without a deploy.** Old, small, and the single most copied idea in news apps. |
| [nprapps/mapturner](https://github.com/nprapps/mapturner) | **MIT** | 107 | 2018-10-20 | CLI for generating TopoJSON for maps. Stale, still the shortest path. |

**The New York Times (`newsdev`) — 71 repos, Apache-2.0, and ageing.**

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [newsdev/ai2html](https://github.com/newsdev/ai2html) | **Apache-2.0** (`LICENSE.md`, 582 B, © 2011–2021 NYT; API: `NOASSERTION`) | 969 | 2025-10-22 | Illustrator artwork → responsive HTML/CSS. **The single most consequential newsroom graphics tool ever released**, and the reason hand-drawn annotation survives on mobile. Also an accessibility lever: it emits live text, not a flattened image. |
| [newsdev/archieml-js](https://github.com/newsdev/archieml-js) | **Apache-2.0** (`LICENSE`, 577 B, © 2015 NYT) | 215 | 2021-11-12 | Parser for ArchieML — structured text an editor can write **on deadline** without breaking a build. Five years since a push; the format is finished. |
| [newsdev/archieml.org](https://github.com/newsdev/archieml.org) | — | 84 | 2025-06-25 | The spec hub. |
| [newsdev/elex](https://github.com/newsdev/elex) | **Apache-2.0** (586 B) | 169 | 2022-09-07 | **ARCHIVED.** Wrapper for the AP v2 Elections API. The election plane's one open client, abandoned. |

**The Pudding and the standalone libraries.**

| Repo | License | Stars | Last push | Role |
|---|---|---|---|---|
| [the-pudding/svelte-starter](https://github.com/the-pudding/svelte-starter) | **MIT** | 475 | 2026-11-05 | The visual-essay starter the current generation of interactive work is actually forked from. |
| [the-pudding/data](https://github.com/the-pudding/data) | **MIT** | 1,085 | 2026-11-19 | Published data behind their stories — the "show your work" norm, as a repo. |
| [russellsamora/scrollama](https://github.com/russellsamora/scrollama) | **MIT** | 6,013 | 2025-11-13 | `IntersectionObserver` scrollytelling. **The category standard**, 6k★, one maintainer. |
| [ZeitOnline/scrolleo](https://github.com/ZeitOnline/scrolleo) | **MIT** | **9** | **2026-11-26** | Zeit Online's vanilla-JS modernisation of Scrollama: no dependencies, ESM-only, real TypeScript types. **Nine stars, pushed yesterday** — the only new EMEA entrant found in this plane. |
| [NUKnightLab/TimelineJS3](https://github.com/NUKnightLab/TimelineJS3) | MPL-2.0 | 3,238 | 2026-11-16 | Spreadsheet → interactive timeline. Knight Lab, still maintained after a decade. |
| [idyll-lang/idyll](https://github.com/idyll-lang/idyll) | **MIT** | 2,044 | 2023-02-04 | Explorable explanations as markup. 2,044★ and three years idle — **the warning in this tier**: a beloved format tool with no institution behind it stops. |
| [google/scrollytell](https://github.com/google/scrollytell) | Apache-2.0 | 65 | 2022-02-12 | **ARCHIVED.** |
| [Quartz/Chartbuilder](https://github.com/Quartz/Chartbuilder) | **MIT** | 2,095 | **2017-09-13** | Quartz's chart tool: 2,095 stars, untouched for nine years. The clearest evidence that *newsroom-built chart products die with the newsroom's funding* — and the reason the hosted-embed gap persists. |

**Publisher platforms, for the record** (whole-site, not graphics-specific):
[guardian/frontend](https://github.com/guardian/frontend) (**Apache-2.0**, resolved from 723 B
`LICENSE`; 5,896★, 2026-11-26) and
[guardian/dotcom-rendering](https://github.com/guardian/dotcom-rendering) (**Apache-2.0**, 277★,
2026-11-26) — the Guardian publishes its production website stack, which no other major publisher
does. Useful as a reference architecture; it is not a chart tool.

## Pass 36 addendum (2026-11-27) — the 2D animation platform tier (**two permissive bases, and the one platform that matters is AGPL**)

A "vertical solution" in this plane means a system a studio can stand up, customise and put AI on top
of — the animation equivalent of Odoo for ERP or OpenMRS for health records. All URLs confirmed
`git ls-remote` 2026-11-27.

| Platform | Repo | Licence | ★ | What it replaces commercially | Customisation reality for a studio engagement |
|---|---|---|---|---|---|
| **OpenToonz** | https://github.com/opentoonz/opentoonz | **BSD-3-Clause** | 8,386 | Toon Boom Harmony (seat-licensed) | **The strongest base in the plane.** Full 2D production suite, descended from the Toonz line used at Studio Ghibli; BSD-3 means a studio may fork it, add proprietary AI, and ship the binary. Plugin SDK plus a scripting layer. Note `LICENSE.txt` carves out `thirdparty/`, the MyPaint brushes and Tahoma2D-derived portions — resolve those before redistributing |
| **Tahoma2D** | https://github.com/tahoma2d/tahoma2d | **BSD-3-Clause** | 699 | Harmony + Dragonframe (stop motion) | The OpenToonz fork that adds stop-motion capture and a friendlier default UI. Same permissive terms, smaller community: pick it when capture matters, OpenToonz when community size does |
| **Krita** | https://github.com/KDE/krita | GPL-3.0 | 10,816 | Photoshop + TVPaint (for paint/FBF) | The tool artists already have open. GPL-3: **deliver it unmodified and put the AI in a plugin** — which is exactly what `krita-ai-diffusion` (10,960★) and `KritaToXDTS` (6★) do. The plugin route is proven here, not theoretical |
| **Synfig Studio** | https://github.com/synfig/synfig | GPL-3.0 | 2,480 | Harmony (cut-out/rigged) | Vector tweening and bone rigging for cut-out series work. GPL-3; same plugin-not-fork rule |
| **Pencil2D** | https://github.com/pencil2d/pencil | GPL-2.0 | 1,930 | Flash/Animate-era hand-drawn tools | The lightest entry; good for rough/animatic stages and for training programmes |
| **Blender** (Grease Pencil) | https://github.com/blender/blender | GPL-2.0-or-later | 22,610 | Harmony + After Effects, partially | 2D strokes living in a 3D scene graph — the practical answer for 2D/3D hybrid series. Agent-reachable today via `mcp-for-blender` (MIT, 35,944★) |
| **Natron** | https://github.com/NatronGitHub/Natron | GPL-2.0 | 5,777 | Nuke, After Effects (comp) | Node-graph compositing for the finishing line; OpenFX plugin host, so third-party effects carry their own terms |
| **Kitsu** (CGWire) | https://github.com/cgwire/kitsu | **AGPL-3.0** | 779 | ShotGrid / Autodesk Flow, ftrack | **The production-tracking platform of record for animation studios**, and the licence that most often surprises a delivery team: AGPL-3.0 reaches network use. Stand it up as a service the client operates; do not link it into a product, and do not embed its code in a closed web app. Agent access now exists via `kitsu-mcp` (MIT, 2★, created five weeks ago) |
| **Toonflow** | https://github.com/HBAI-Ltd/Toonflow-app | **MIT** | 22,960 | Proprietary AI storyboard/short-drama suites | The newest kind of entry in this tier: an **MIT-licensed AI production platform** (script → storyboard → assets → image/video) rather than a drawing tool. Built for China's 短剧/漫剧 vertical-video market; treat its model dependencies as separate licence questions |
| **Jellyfish** | https://github.com/Forget-C/Jellyfish | **Apache-2.0** | 7,353 | Same category | Script breakdown, storyboarding and character-consistency management as a workbench |

### What there is no platform for

Three functions in a real 2D studio have **no open platform at all**, and each is a priced seat in
every commercial pipeline:

1. **The exposure sheet / timing sheet as a system.** Six repos exist worldwide, summing to 32★
   (`repos/foundations.md` pass 36, tier 5), and the public XDTS spec is frozen at November 2018.
   There is no multi-user, revisioned, studio-wide timesheet system — the closest thing is
   `lunafuse/vdts-editor`, a **single HTML file at 0★**.
2. **Scene/shot assignment and retakes at unit scale.** Kitsu tracks tasks; the retake loop
   (the drawing comes back with a supervisor's correction, N times) is handled in commercial tools or
   spreadsheets. Measured: `animation production tracker` returns **50 results**, and after Kitsu the
   list is `CyclopsVFX-Unity` (18★, last push 2017) and `kitsu-mcp` (2★).
3. **2D asset/library management for drawn elements** — levels, palettes, reusable cycles. The MAM
   tier already in this KB (pass 4) is built for video essence, not for a palette-linked cel level.

Each of those is a buildable engagement for a studio with OpenToonz's BSD-3 base and a Kitsu service
alongside it — and the first one is the only chance in this KB to help *define* the interchange rather
than implement someone else's.

## The consumer-products & brand-licensing plane — platforms (pass 37, 2026-11-27)

The structural fact for a client engagement: **the open-source platform layer in this plane stops at the
storefront and the product catalogue.** Commerce is a solved, permissively licensed problem with tens of
thousands of stars. Everything that makes a product *licensed* — the style-guide distribution, the art and
product approval workflow, the licensee portal, the royalty statement, the audit trail — has no open
implementation at all. Globant builds that layer on top of these, or it builds it against an incumbent's API.

### Platforms that can carry licensed-product work today

| Platform | Licence | Stars / forks | Last push | What it covers, and the gap it leaves |
|---|---|---|---|---|
| [frappe/erpnext](https://github.com/frappe/erpnext) | GPL-3.0 | 41,679★ / 13,652f | **2026-11-27** | Full ERP: items, BOM, suppliers, sales orders. Royalty accrual per licensee is a custom DocType — there is no licensing module. Copyleft: fine for a client-hosted deployment, not for a redistributed product |
| [medusajs/medusa](https://github.com/medusajs/medusa) | **MIT** (file-verified; API says NOASSERTION) | 37,443★ / 5,575f | 2026-11-26 | Headless commerce designed for agent/developer extension. The best permissive base for a licensed-merch DTC build |
| [bagisto/bagisto](https://github.com/bagisto/bagisto) | MIT | 28,422★ / 3,399f | 2026-11-25 | Laravel e-commerce **with multi-vendor marketplace** built in — the closest shape to a multi-licensee storefront |
| [saleor/saleor](https://github.com/saleor/saleor) | BSD-3-Clause | 23,612★ / 6,222f | 2026-11-23 | Composable headless commerce API; permissive and enterprise-grade |
| [spree/spree](https://github.com/spree/spree) | BSD-3-Clause | 15,855★ / 5,319f | 2026-11-26 | DTC + B2B + marketplace + omnichannel on Rails. B2B matters here: licensee wholesale is a B2B flow |
| [resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) | **BSD-3-Clause + trademark clause** (see note) | 96★ / 29f | **2026-11-27** | Mature DAM for brand/style-guide asset distribution to licensees. Permissive, but derivatives may not be called "ResourceSpace" — use "Powered by ResourceSpace" |
| [pwnera/artbucket](https://github.com/pwnera/artbucket) | **AGPL-3.0** | 34★ | **2026-11-24** | The only platform modelling per-asset licence terms, allowed channels, **territories**, embargo dates and last-day-of-use, with an **MCP server** for agent access. 34 stars: a bet, not an installed base |

### A platform to stop recommending without a licence review

[**pimcore/pimcore**](https://github.com/pimcore/pimcore) — 3,891★, 1,511 forks, pushed 2026-11-26 — is
the PIM/MDM/DAM that generic "best open source DAM" roundups still list, and on paper it is the natural
home for a licensed-product catalogue.

Its current licence, read from `2026.x/LICENSE.md` (the default branch is **`2026.x`**, not `master` or
`main`), is the **Pimcore Open Core License (POCL)**, last updated June 2025. POCL defines Open Core
Software as source that is *publicly available but not licensed out as open source software*, and sets the
default explicitly: **"if not provided for otherwise, a software element is Proprietary Software."**

Publicly readable, proprietary by default. It may still be the right engineering choice for a client who
buys a Pimcore subscription — it is not an open-source choice, and it must never reach a client deck as one.

### The incumbents that own the missing layer

These are proprietary, and they are the competition and/or the integration surface for anything Globant
builds here. Named because the market map needs them, not because they were evaluated.

| Vendor | Position |
|---|---|
| **Mymediabox** | Contracts, royalties, product approvals and digital assets in one suite; strong in publishing and entertainment licensing |
| **Flowhaven** | Licensing management on a CRM footing: contracts, approvals, royalties, partner collaboration |
| **Dependable Solutions** | Enterprise licensing and royalty management for brand owners, licensees, agents and media companies |
| **BrandComply / FADEL** | Rights and royalty administration with brand-compliance and asset-clearance modules |
| **Integra IP, Solve, WestEnd Software, Clarivate** | Further entrants in licensing/royalty administration and IP management |
| **MarqVision, Counterfake, Roboflow** | AI brand protection and counterfeit detection as a service — the commercial answer to this plane's empty judgment tier |

**The honest read for a client conversation:** every one of the vendors above sells the exact capability
the open-source world does not have. A proposal that claims an all-open-source licensing and royalty stack
is not deliverable. A proposal that builds approvals and royalty logic as Globant IP on top of a permissive
commerce base (Medusa, Bagisto, Saleor, Spree) plus a permissive DAM (ResourceSpace) **is**.

---

## The type & text-rendering tier — added 2026-11-27 (pass 38)

Real, deployable systems for the plane that renders language. All verified 2026-11-27.

| Platform | License | Repo | Stars | Last push | What you start from, and the constraint |
|---|---|---|---|---|---|
| **Typst** | **Apache-2.0** | [typst/typst](https://github.com/typst/typst) | 57,454 | 2026-11-26 | A complete typesetting system with a scripting language — templated long-form output (programme guides, catalogues, rate cards, EPG booklets, report packs). **The one platform in this tier you can fork into a product**: Apache-2.0, no copyleft, no service boundary needed. |
| **SILE** | **MIT** | [sile-typesetter/sile](https://github.com/sile-typesetter/sile) | 1,793 | 2026-11-14 | Typesetter built directly on HarfBuzz/ICU for **complex-script** work where LaTeX fails. MIT. Choose it over Typst when the job is Arabic, Indic or multi-script book work rather than templated layout. |
| **Fontsource** | **MIT** | [fontsource/fontsource](https://github.com/fontsource/fontsource) | 6,305 | 2026-11-09 | Self-hosting infrastructure for open fonts, as npm packages with per-subset files. **This is the platform answer to the EMEA font-CDN problem** — no third-party request, so no transfer to a US font host from a European page. |
| **Noto distribution** | **Apache-2.0** (site/tooling) | [notofonts/notofonts.github.io](https://github.com/notofonts/notofonts.github.io) | 324 | 2026-11-24 | The live Noto build and distribution system. The fonts themselves are **OFL-1.1**. The practical global fallback stack for any script you have not explicitly designed for. |
| **Fontspector** | **Apache-2.0** | [fonttools/fontspector](https://github.com/fonttools/fontspector) | 123 | **2026-11-27** | Font QA as a CLI, a Python module **and a WASM build** — so it runs in CI *and* in a browser-based review tool. Ships profiles for Google Fonts, OpenType, Microsoft and Adobe conventions. |
| **FontForge** | **GPL-3.0 as a whole** (`LICENSE`, 10,015 B) | [fontforge/fontforge](https://github.com/fontforge/fontforge) | 8,105 | 2026-11-23 | The open font editor. **Tool, never a component**: GPL-3.0 as a whole means you run it, you do not link it or embed it in a product. |
| **Vivliostyle** | **AGPL-3.0** | `vivliostyle/vivliostyle.js` | — | (pass 18) | Already in this KB. CJK vertical writing, ruby/furigana. **Network copyleft — behind a service boundary only.** |

### What this tier does *not* contain, stated as a gap

**There is no open-source font asset management system.** The capability a broadcaster or publisher
actually buys — a central font library with per-font licence terms, seat counts, which brand may use
which family, expiry, and an audit trail of who embedded what into which deliverable — is sold by
Monotype, Adobe and Extensis, and has **no open-source equivalent** in this plane. The nearest open
components are a font *library* (`google/fonts`), a font *host* (`fontsource`) and a font *validator*
(`fontspector`); none of them models a licence term or a seat.

This is the same shape as the gap recorded in pass 37 for licensee portals and in pass 5 for royalty
accounting, and it points the same way: **the licence-and-entitlement layer is where Globant builds IP,
because the open substrate underneath it is permissive, mature and free.** A font governance service
built on `fontspector` + `hyperglot` + a per-font licence record is a small, well-defined, sellable
artefact — and the measurements in `agents/top.md` show nobody has built it.

### The commercial layer, for the market map

| Vendor | What they sell that open source does not | Evidence |
|---|---|---|
| **Monotype / Adobe / Extensis** | Font asset management, seat compliance, and **broadcast/app embedding rights** | Foundry EULA tiers (see `intel/market.md`, North America) |
| **Commercial foundries generally** | Tiered licences: desktop, web, **app**, **broadcast** — priced separately | Multiple foundry EULAs read 2026-11-27: on-screen text for video/film/streaming is explicitly a separate Broadcast tier at several foundries; app/game embedding a separate Application tier |

**The consequence for any media pipeline, and it is the most sellable sentence in this pass:** OFL fonts
are not merely *cheaper* than commercial fonts for a pipeline that burns text into video or embeds a face
in a TV app — **they are the only ones whose terms a pipeline can satisfy programmatically at scale**,
because OFL has no per-seat, per-title or per-broadcast tier to count. The money saved is real; the
compliance risk avoided is the actual reason.

---

## Pass 39 (2026-11-27) — digitisation platforms: what to customise, and the one that is winning and closed

The repository platforms in this file (Islandora, Omeka, IIIF-based viewers) store and display scans.
The platforms below are specific to **newspapers and periodicals** — the backfile shape with the hardest
layout problem and the clearest commercial value.

| Platform | Licence | Stars | Last push | Customisable with AI on top? |
|---|---|---|---|---|
| [open-oni/open-oni](https://github.com/open-oni/open-oni) | Apache-2.0 (read) | 58 | 2026-09-15 | **Yes — the pick.** The open front end for digitised newspaper collections, descended from the Chronicling America application. Django; ALTO/METS-native. Small community (24 forks) but a real licence and a 2026 push. |
| [LibraryOfCongress/ndnp-open-ocr](https://github.com/LibraryOfCongress/ndnp-open-ocr) | **CC0 1.0** | 34 | 2026-10-24 | **Yes.** Not a platform but the batch pipeline beside one: re-OCRs existing scans into fresh ALTO XML + PDF, locally or in cloud. CC0 means no attribution obligation at all. |
| [OCR-D/ocrd_all](https://github.com/OCR-D/ocrd_all) | MIT | 73 | 2025-07-04 | **Yes**, for European print. The assembled German national toolchain; workflow-configurable. |
| [natliblux/nautilusocr](https://github.com/natliblux/nautilusocr) | GPL-3.0 | 56 | 2023-05-30 | **Only with care.** METS/ALTO in → improved METS/ALTO out, from the National Library of Luxembourg. Copyleft and dormant; read it for method, don't link it into a product. |
| **Veridian** | 🚫 proprietary (commercial) | — | — | **No.** And it is the one winning the flagship accounts — see below. |
| **Transkribus** (READ-COOP SCE, Austria) | 🚫 commercial; **models not open** | — | — | **No.** Credit-based pricing, free tier reported at ~50 pages/month. The usability benchmark competitors are measured against. |
| [ndl-lab/ndlocr-lite](https://github.com/ndl-lab/ndlocr-lite) | ⚠️ CC BY 4.0 + DINOv3-derived model | 1,440 | 2026-11-24 | **Desktop tool, not a platform** — but it is the only national library shipping its own engine as an installable app for Windows/Mac/Linux, CPU-only. |

### The uncomfortable fact to put on the table early

The largest success in this plane in 2026 runs on **closed software**. The Swiss National Library passed
**15 million digitised pages from more than 200 titles, the oldest from 1692**, with **article-level
segmentation** and free, registration-free full-text search (announced **2026-02-24**, admin.ch) — on the
**proprietary Veridian platform**.

Read that correctly, because it is the sales position for this whole plane: **the formats are open and
mandated (ALTO, METS), and the platform that delivers them best is not.** That is precisely the gap a
systems integrator fills. The honest pitch is not "open source replaces Veridian" — it is *"your
obligations and your data are in open formats; we build and own the pipeline that produces them, so the
platform above stays replaceable."* The one asset that migrates between platforms is a correct ALTO/METS
text layer; everything else is a rendering choice.

**Where no platform exists:** there is no open equivalent of Veridian's article-level segmentation
*product*. The components exist (`eynollah` for layout, `kraken`/Tesseract for recognition,
`ocr-fileformat` for conversion, `dinglehopper` for measurement) and the assembly is work — which is the
honest shape of a statement of work, not a shrink-wrapped claim.

## Pass 40 (2026-11-27) — platforms for the puzzles & games-desk plane

Real, runnable systems a studio can stand up and put AI on top of — the Odoo/OpenMRS/Moodle question
for this plane. All verified 2026-11-27 (`git ls-remote --symref`, `--bare --depth 1` clone for
last-push, licence file read for bytes).

### The honest headline: there is no Odoo here

The platform layer is **one community publishing site, several quiz hosts, and a proprietary vendor**.
There is **no open-source publisher games CMS** — nothing that does scheduling, archiving,
entitlement, metering-free embedding and editorial workflow the way a newsroom needs. That is the
gap AmuseLabs is paid $99/month and up to fill, and it is the most buildable product opportunity in
this plane.

| Platform | Licence (bytes) | Last push | What it is | AI layer a studio can add |
|---|---|---|---|---|
| [crosshare-org/crosshare](https://github.com/crosshare-org/crosshare) | **AGPL-3.0** (34523 B) | 2026-11-25 | The closest thing to a full open crossword platform: construction, publishing, play, stats. Active | Autofill and clue suggestion for constructors; difficulty prediction from solve telemetry |
| [lichess-org/lila](https://github.com/lichess-org/lila) | **AGPL-3.0** (34523 B) | **2026-11-27** | Production-scale puzzle-and-game platform serving millions, with [database](https://github.com/lichess-org/database) exports and [lichess-puzzler](https://github.com/ornicar/lichess-puzzler) generation | The reference architecture for rating, streaks and daily-item delivery. Read it before designing any daily-puzzle product |
| [dlareau/puzzlehunt_server](https://github.com/dlareau/puzzlehunt_server) | MIT (1070 B) | 2025-01-20 | Puzzle-hunt platform: teams, unlocking, hints, progress. **Permissive and event-shaped** | Automated hint escalation; difficulty pacing from team progress |
| [Ralex91/Razzia](https://github.com/Ralex91/Razzia) | MIT (1062 B) | 2026-11-25 | Self-hosted live quiz platform (Node/Docker). The most active permissive quiz host | Question generation from the day's articles; distractor quality scoring |
| [mawoka-myblock/ClassQuiz](https://github.com/mawoka-myblock/ClassQuiz) | MPL-2.0 (16725 B) | 2026-11-23 | Kahoot-style quiz platform (Svelte + Python). **MPL-2.0 is weak per-file copyleft** — can sit beside proprietary modules | Same, with the friendliest licence posture of the quiz hosts |
| [Sven65/Open-Kahoot](https://github.com/Sven65/Open-Kahoot) | MIT (1063 B) | 2024-04-13 | Self-hostable trivia with separate server and client. Idle 2+ years | Lighter starting point if the deployment must be fully permissive |
| [alexis-martel/Open-Crossword](https://github.com/alexis-martel/Open-Crossword) | GPL-3.0 (34888 B) | 2026-08-11 | Play and create crosswords in the browser | Thin: useful as a reference player, not as a platform |
| [caravaca-labs/puzzletide-cli](https://github.com/caravaca-labs/puzzletide-cli) | MIT (1070 B) | 2026-11-14 | Generates word-search, crossword and sudoku with **printable PDF output** and themed word banks | **The print edition.** The only verified permissive path from generated puzzle to page-ready PDF |
| **AmuseLabs PuzzleMe** | **Proprietary** | — | The incumbent: games CMS, embeddable player, free WordPress plugin, local-news consortium pricing | Not customisable at source. Listed because it is what a client is probably already paying for — and because its pricing is the cost baseline any build is measured against |

### Choosing between them — the licence decision that actually matters

- **AGPL-3.0 (`crosshare`, `lila`) is network copyleft.** Host a modified version and you owe its
  users the source of your modifications. For a publisher that wants its games layer to be a visible
  differentiator, that is a genuine constraint — and it is why, in this plane, the **assembly route
  from MIT parts** (`exolve` player + `puzpy`/`kotwords` formats + `blacksquare` construction, all in
  `agents/top.md`) is usually the better engagement shape than forking the one whole platform.
- **MPL-2.0 (`ClassQuiz`) is the pragmatic middle**: per-file copyleft, so modified MPL files stay
  open while proprietary modules alongside them do not.
- **MIT (`puzzlehunt_server`, `Razzia`, `puzzletide-cli`) is the only no-questions route**, and note
  which parts of the plane that buys you: hunts, live quizzes and print output — *not* a daily
  crossword publishing system, which does not exist permissively.

### What none of these solve

Scheduling and archive management across a year of dailies; subscriber entitlement and metering;
streaks and cross-game achievement state; editorial review queues for constructor submissions; and
**difficulty calibration**, which is the one genuinely hard product problem in the plane and is open
nowhere for crosswords (`dawsonbooth/sudoku-tools` grades sudoku, and that is the whole of it). A
studio that builds calibration against real solve telemetry owns something no repo and no vendor
currently sells.

## Pass 41 (2026-11-27) — content-protection platforms: what can be customised, and the layer that is structurally closed

The KB's Pattern 24 already draws the hard line at **DRM key issuance** (Widevine/PlayReady/FairPlay
require contracts; ClearKey is CI-only). This section maps the platform tier *around* that line for
the protection and enforcement plane, so a proposal knows which boxes are customisable.

| Platform / system | Repo or source | Licence | ★ | Pushed | Customisable with AI on top? |
| --- | --- | --- | --- | --- | --- |
| **C2PA reference stack** | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) + [c2patool](https://github.com/contentauth/c2patool) + [c2pa-python](https://github.com/contentauth/c2pa-python) | **dual MIT/Apache-2.0**, Apache-2.0, Apache-2.0 | 456 / 175 / 110 | 2026-11-26 | **Yes — this is the customisable base of the plane.** Sign on ingest, assert on export, verify in CI. No contract, no vendor, no per-seat fee. |
| **Soft Binding Resolution API** (the manifest-recovery service) | [deepmark/c2pa-soft-binding-stack](https://github.com/deepmark/c2pa-soft-binding-stack) (MIT), [iscc/iscc-c2pa-resolver](https://github.com/iscc/iscc-c2pa-resolver) + [iscc-c2pa-store](https://github.com/iscc/iscc-c2pa-store) (Apache-2.0), [Cognitive-Proof/c2pa-soft-binding-server](https://github.com/Cognitive-Proof/c2pa-soft-binding-server) (MIT) | **MIT / Apache-2.0** | 3 / 0 / 0 / 0 | 2026-11-24 … 2026-11-27 | **Yes, and it is the gap.** Only **13 of 80** registered algorithms have a live endpoint. Permissive reference implementations exist; the service does not. |
| **Acceptance-test harness for marks** | [Original-Pictures/soft-bindings-benchmark](https://github.com/Original-Pictures/soft-bindings-benchmark) (Apache-2.0), [beomjin-ahn/provsurvive](https://github.com/beomjin-ahn/provsurvive) (MIT) | **Apache-2.0 / MIT** | 0 / 2 | 2026-11-07 / 2026-11-14 | **Yes — adopt, do not rebuild.** This is the "does the mark survive re-encode" test a client will demand. castLabs argued at MonteVIDEO Tech Day (Jan 2026) that watermark testing is vendor-driven and needs open frameworks; these are them. |
| **Marking engines** | [videoseal](https://github.com/facebookresearch/videoseal) / [content-seal](https://github.com/facebookresearch/content-seal) / [audioseal](https://github.com/facebookresearch/audioseal) / [trustmark](https://github.com/adobe/trustmark) | **MIT** (AudioSeal incl. weights) | 829 / 243 / 808 / 191 | 2026-11-03 … 2026-11-10 | **Yes for the research models.** Note: `content-seal`'s own README says the deployed Meta system is *a custom proprietary implementation* — the repo is the research version. |
| **Packaging + key exchange** | [awslabs/speke-reference-server](https://github.com/awslabs/speke-reference-server) | Apache-2.0 | 123 | 2026-09-08 | Partly — SPEKE is the open *interface*; the key authority behind it is not. See Pattern 24. |
| **Multi-DRM licence issuance** | — | — | — | — | **No. Structurally closed.** The only open key server in the plane, [diegojfer/FairPlay-KSM](https://github.com/diegojfer/FairPlay-KSM) (GPL-3.0), has not been touched since **2020-04-21**. Contract or buy. |
| **Session-based forensic watermarking** (per-subscriber tracing) | — (vendors only: castLabs `session-v1`, NexGuard, Verimatrix, Irdeto-class) | proprietary | — | — | **No open implementation exists.** `forensic watermarking video` = 21 repos, **all 0–1★**. Integrate a vendor; own the evidence pipeline around it. |
| **Blocklist execution / takedown filing** | — (state systems: AGCOM Piracy Shield, Anatel) | n/a | — | — | **No, and it must not be.** A copyright blocklist is a legal instrument executed on a regulator's authority. Globant builds the detection, evidence and filing pipeline *into* it. |
| **Blocklist mechanism, as proof of feasibility** | [hagezi/dns-blocklists](https://github.com/hagezi/dns-blocklists) (GPL-3.0, 29,211★), [mullvad/dns-blocklists](https://github.com/mullvad/dns-blocklists) (GPL-3.0, 2,005★) | GPL-3.0 | 29,211 / 2,005 | 2026-11-27 / 2026-11-26 | **Reference only.** Same mechanism, different target (ads/malware). Cite to prove the engineering is routine; the obstacle is legal authority. |

**The honest shape of the platform tier in this plane:** of nine layers, **four are fully
customisable and permissive** (C2PA stack, resolution API, test harness, marking engines), one is a
half-open interface (SPEKE), and **four cannot be built at all** — licence issuance, session
forensic marking, blocklist execution and takedown authority. That 4/1/4 split is unusually
favourable compared with most planes in this KB, because the open half is exactly the half that
produces *evidence*, which is what the regulation now demands.

## Pass 42 (2026-11-27) — platforms for the archive-monetisation plane

### The one platform that actually has a sell-side, and the licence trap inside it

| Platform | Repo | Licence (as reported) | Licence (as verified) | Stars / forks | Last push |
|---|---|---|---|---|---|
| ResourceSpace | [resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) | `NOASSERTION` (GitHub API) | **BSD-3-Clause + a non-standard trademark clause** | 96★ / — | **2026-11-27** |

ResourceSpace is the open-source DAM with the longest history in the archive world (originally built
for Oxfam GB) and it is the **only** system found in this plane with a native sell-side artefact: a
**License Manager plugin** that tracks per-asset licences and copyright and supports *multiple
licences attached to one resource* — which is exactly the data shape a rights-managed catalogue needs.
It is alive, with commits landing the day of this pass.

**Now the trap, verified by shallow clone on 2026-11-27 rather than inferred:**

1. The GitHub API reports `NOASSERTION`, which naive tooling reads as "no licence."
2. `LICENSE`, `LICENSE.md`, `COPYING`, `COPYING.md` and `LICENCE` all return **404** on `master`.
3. `license.txt` returns **200** — and is **76 bytes** containing no grant whatsoever:
   *"Please see the "documentation/licenses" folder for all applicable licenses."*
4. That folder holds **30 files**, and **29 of them are other projects' licences**: DOMPurify
   (Apache-2.0), chart.js (MIT), date-fns, jQuery, jQuery-UI, jstree, leaflet, pdf.js, openseadragon,
   video.js, uppy, tinymce, WordPress, ICC colour profiles — **and `jquery-image-annotation.txt`,
   which is 29,880 bytes of GNU GPL v2.**
5. The actual grant for ResourceSpace's own code is the 30th file,
   `documentation/licenses/resourcespace.txt` (1,982 B): standard three-clause BSD, **plus a fourth
   clause** — derived projects *"may not use the registered trademark 'ResourceSpace', nor may
   'ResourceSpace' appear in their name, without prior written permission from Montala Limited"*,
   with *"Powered by ResourceSpace"* offered as the permitted phrasing.

**Why this is worse than the Chromaprint case in pass 8.** There, the licence was owned by the
*compilation* and no SPDX field could see it. Here the grant **exists and is permissive**, but it is
filed where no scanner looks, behind a pointer, among twenty-nine other people's licences — one of
which is copyleft. A scanner that globs the licence directory and takes the first or most common hit
returns **Apache-2.0 or MIT**: confidently wrong in both directions, missing both the trademark
restriction and the GPL-2.0 component.

**Two consequences that belong in a statement of work, not a footnote:**

- *Commercial:* a studio white-labelling an archive-licensing portal for a client **cannot name the
  product with "ResourceSpace"** and should plan on the *"Powered by ResourceSpace"* attribution.
  That is a branding decision made at architecture time, not at launch.
- *Engineering:* the bundled `jquery-image-annotation` component is GPL-2.0. Before shipping a
  derived binary, establish whether that component is in the deployed path.

**Reusable CI rule (generalises to all twelve industries, and extends pass 8's rule):** a 404 at the
licence path is never by itself proof that a licence is missing — and a **200** at the licence path is
never by itself proof that you have found the grant. Read the file. If it points somewhere, follow it;
if it points at a *folder*, assume the folder answers a different question than the one you asked, and
find the file that bears the project's own name.

### The rest of the platform layer: a measured near-zero

| Platform | Repo | Licence | Stars / forks | Last push | Verdict |
|---|---|---|---|---|---|
| Openverse | [WordPress/openverse](https://github.com/WordPress/openverse) | MIT | 828★ / 367f | 2026-11-27 | **Real, alive, production-grade** — but indexes *openly-licensed* media only. The licence-aware discovery half of the plane, with the paid half absent by design. |
| Stax | [aramadan0096/Stax](https://github.com/aramadan0096/Stax) | **none** | 8★ / 1f | 2026-07-26 | Self-hosted manager for mass-production stock footage and VFX assets. Honest about scope, but **8 stars and no licence file** — with no grant, default copyright applies: all rights reserved. **Do not build on it.** |

Already indexed in this KB and reusable here rather than re-listed: **Phraseanet** (GPL-3.0 — built
for photo and press agencies, with an advanced rights-management module and Lightbox validation
workflows), **Pimcore**, **MediaCMS** and the PIM/DAM entries from earlier passes. Phraseanet is the
closest *architectural* match to an agency catalogue; its GPL-3.0 grant makes it a separately-deployed
service in any proposal, not a library to embed.

**The platform-selection conclusion for this plane:** there is no platform to select. ResourceSpace
(+ its License Manager) or Phraseanet carries the catalogue and the per-asset rights data; Openverse
shows how licence-aware search should behave; and the quote, the rate card and the sale are a bespoke
build every time. Any vendor claiming an end-to-end open-source clip-licensing platform should be
asked for the repository URL — this pass measured the field and there isn't one.

## Composition-side platforms — lyrics, songbooks, score capture & karaoke — added 2026-11-27 (pass 43)

Real, customisable systems on the **song** side rather than the recording side. Licences were read
from files, not taken from GitHub's field; existence confirmed by `git ls-remote`. Note before you
plan anything: **every maintained platform in this table is copyleft.** The permissive options in
this plane are libraries, not platforms.

| Platform | Repo | Licence | Stars | What it is | How to build on it |
|---|---|---|---|---|---|
| **Audiveris** | https://github.com/Audiveris/audiveris | AGPL-3.0 | 3,019 | The reference optical-music-recognition desk: printed score → MusicXML, with a correction UI | The score-capture back end for a digitisation service. **AGPL-3.0 reaches a hosted service** — run it as a batch tool behind a queue and keep your own code separate, or budget for the obligation |
| **LRCLIB** | https://github.com/tranxuanthang/lrclib | MIT | 2,314 | The server (Rust/Axum/SQLite) behind lrclib.net — a free synced-lyrics API and corpus | The only permissive *platform* here. Self-host for lyric lookup; pair with `ctc-forced-aligner` to time your own catalogue. **The code is MIT; the lyrics are not** — see the rights note below |
| **TuxGuitar** | https://github.com/helge17/tuxguitar | LGPL-2.1 (`docs/LICENSE`) | 1,666 | Tablature editor and player; reads and writes Guitar Pro files | LGPL permits linking from a proprietary app if you keep the library replaceable — the most commercially flexible platform in the table. Guitar-Pro-format interop is its real asset |
| **alphaTab** | https://github.com/CoderLine/alphaTab | MPL-2.0 | 1,951 | Notation **and tablature** rendering + playback for web, .NET and Android | The display layer for any score or tab product. MPL-2.0 is file-level copyleft: your files stay yours, changes to theirs go back |
| **UltraStar Deluxe** | https://github.com/UltraStar-Deluxe/USDX | GPL-2.0 | 1,320 | The karaoke game engine, plus the UltraStar song format that the whole hobby ecosystem writes to | Pushed the day of this pass. Use the **format** as your interchange target even if you write your own player — that is where the content is |
| **Performous** | https://github.com/performous/performous | GPL-2.0-or-later | 650 | Karaoke/band game with live pitch detection; reads UltraStar songs | Scoring and pitch feedback are the reusable parts. Pairs with `basic-pitch` (p12) for analysis |
| **ChordPro** | https://github.com/ChordPro/chordpro | **Artistic-2.0** | 549 | Reference implementation of the ChordPro songbook format → PDF/HTML | Songbook publishing at scale: chords + lyrics in plain text, rendered to print. **Artistic-2.0 is new to this KB — send it to licence review** |
| **Vocaluxe** | https://github.com/Vocaluxe/Vocaluxe | GPL-3.0 | 343 | Karaoke game in the UltraStar lineage, multi-player scoring | Party/venue deployments; shares the USDX song format |
| **Quelea** | https://github.com/quelea-projection/Quelea | GPL-3.0 | 207 | Live **lyric and song projection** for venues and services | 161 forks on 207 stars — a 0.78 ratio, the mark of a user base that deploys rather than stars. Treat the fork count as the adoption signal here |

### The rights note that governs every row above

**Displaying lyrics in time with music is a licensed act.** The synchronisation/reprint right sits
with the music publisher, not the recording owner — a different counterparty from the one a media
client usually has a deal with. So:

- A permissive **code** licence says nothing about the **words**. `LRCLIB` is MIT and its README
  contains **zero** mentions of licence, copyright, DMCA or takedown for the corpus it serves —
  checked, not assumed. `LyricsGenius` is MIT code over a third party's API and words.
- This is the **sixth** confirmation of this KB's content law, first recorded for healthcare's CPT
  codes and then for MedDRA: *the regulator or the format creates the obligation; the licence on the
  **content** decides whether open source can discharge it.*
- **Never scope a lyrics product as "open source end to end."** The pipeline is open; the words are
  cleared, per territory, from publishers.

### Informed gap — stated rather than filled

**OpenLP**, the largest open lyric-projection application, is **not on GitHub**; searching by name
returns only forks, converters and unrelated church-display projects. No row is written for it rather
than pointing a client at a fork. **`openlyrics/openlyrics`**, the XML interchange standard for song
lyrics, carries **no licence file** (nine names checked on `master`, control test passed) and has been
dormant since **2022-02-20** — use the published RelaxNG schema as a specification; do not vendor it.

## Pass 44 (2026-11-27) — the IP broadcast plant layer: **no turnkey platform exists, and for once that is not a licence problem**

Verified 2026-11-27 (existence, stars, last push, licence-file read where the API said `NOASSERTION`).

This file's standing finding is that M&E has no permissively-licensed turnkey platform comparable to
Odoo. **The IP-plant layer is a different and sharper case: there is no turnkey platform at any
licence.** A broadcast facility's control system is assembled from a registry, a controller, a
transport library and a timing daemon — and the integration *is* the product. That is good news for a
systems integrator and bad news for anyone hoping to configure their way out of the work.

| Platform | Licence | Repo | Stars | Last push | Stack | Use case |
|---|---|---|---|---|---|---|
| open-media-platform | Apache-2.0 | [infantilo/open-media-platform](https://github.com/infantilo/open-media-platform) | 12 | 2026-11-26 | — | **The only permissive whole-platform attempt in this plane**: standards-first and modular, implementing AMWA NMOS IS-04/05/08/12/14. At 12★ it is a reference architecture to learn the shape from, not a dependency to stake a programme on. |
| bobistudio | GPL-3.0 | [bob-integration/bobistudio](https://github.com/bob-integration/bobistudio) | 18 | 2026-11-22 | Docker | Broadcast orchestrator for ST 2110 pipelines on the **MXL shared-memory bus**, with NMOS IS-04/05/07/09/12/14, BCP-002/007-03/008, SAP/SDP, Ember+, TSL 5.0 and SNMP. **Beta.** The most complete orchestrator found — and GPL-3.0, so run it as a separate process and integrate over its interfaces. |
| easy-nmos | Apache-2.0 | [rhastie/easy-nmos](https://github.com/rhastie/easy-nmos) | 93 | 2026-10-13 | Docker Compose | **The lab platform, and the one to start every engagement on.** Registry, virtual node and the AMWA testing tool in one compose file — a working NMOS facility on a laptop with no broadcast hardware. |
| strom | Apache-2.0 | [Eyevinn/strom](https://github.com/Eyevinn/strom) | 81 | 2026-11-27 | GStreamer | Media pipeline engine with a visual web GUI. Permissive, pushed the day of this pass, and the realistic processing layer beside a 2110/MXL plant. |
| pipeline-controller | MIT | [infantilo/pipeline-controller](https://github.com/infantilo/pipeline-controller) | 6 | 2026-10-27 | GStreamer | 2110-ready channel-in-a-box. MIT, 6★ — a pattern to copy, not a platform to buy. |
| EBU LIST (pi-list) | GPL-3.0 | [ebu/pi-list](https://github.com/ebu/pi-list) | 134 | 2026-10-16 | C++/JS | The validation platform EBU members actually use on 2110 facilities. **Deploy unmodified as a service and integrate over its API** — modify it and the GPL follows your changes. |
| Director | GPL-3.0 | [borealsystems/Director](https://github.com/borealsystems/Director) | 34 | 2023-05-30 | — | Facility-scale broadcast orchestration and control. **Self-describes as not actively maintained** — listed only so it is recognised and ruled out when a search surfaces it. |

### How this layer joins the platforms already in this file

`Sofie` (MIT, the broadcast automation platform this file calls its most consequential entry) and
`Nebula` (GPL-3.0 MAM and playout) both sit **above** this plane: they decide what goes to air.
NMOS and MXL decide **how the essence moves between the boxes that make it**. They are complementary,
and the join is the valuable part of an engagement — a Sofie rundown whose takes resolve to IS-05
connections on a real 2110 fabric is the single most differentiated build available in this KB's
broadcast territory (see `compose/patterns.md` pattern 89).

### ⛔ The procurement warning specific to this layer

- **"NMOS-compliant" is not one claim.** It is at least six (IS-04, IS-05, IS-07, IS-08, IS-09,
  IS-12), and **IS-06 is formally deprecated**. Ask which specifications, at which versions, and make
  the answer machine-checkable with `AMWA-TV/nmos-testing` before signing anything.
- **The analysis tool you will need is copyleft.** There is no permissive, maintained 2110 analyser
  (see `repos/foundations.md`). If the deliverable includes commissioning evidence, plan for EBU LIST
  behind a service boundary from day one rather than discovering the constraint at delivery.
- **Do not promise a configuration-only delivery.** With no turnkey platform at any licence, every
  honest proposal in this plane is an integration proposal.


## Pass 45 (2026-11-27) — platforms for the public-warning & emergency-alerting plane

All rows verified 2026-11-27 (`ls-remote` existence, `search/repositories` metadata, licence files
read over the raw channel).

**The layer summary, stated first because it is unusually blunt: there is exactly one permissively
licensed platform in this plane, and it has 37 stars.**

| Platform | Licence | Repo | Stars | Forks | Last push | What you get, and the constraint |
|---|---|---|---|---|---|---|
| **Sahana Eden** | **MIT** | [sahana/eden](https://github.com/sahana/eden) | 37 | 59 | **2026-11-27** | Rapid-application-development kit for humanitarian and emergency management — organisations, resources, incidents, shelters, requests. **MIT and active on the day of this pass.** 59 forks to 37 stars: the signature of a platform deployed and localised per country rather than admired. **The Odoo-equivalent of this plane, except small.** Expect to build, not to configure. |
| **Ushahidi** | AGPL-3.0 (file read) | [ushahidi/platform](https://github.com/ushahidi/platform) | 734 | 511 | **2026-11-27** | Crowdsourced crisis mapping and incident collection — SMS, email, web and social intake onto a map. The most deployed platform here (511 forks). **AGPL-3.0: a hosted instance for a client is a network-use trigger.** Keep it as a separate service with its source offer honoured; never link into it. |
| **OpenBroadcaster (obplayer)** | AGPL-3.0 | [openbroadcaster/obplayer](https://github.com/openbroadcaster/obplayer) | 144 | 54 | 2026-09-23 | Community-radio playout **with emergency-alerting support built in.** In this KB since pass 8 as a playout tool and **never previously identified as the only project that both airs programming and handles alerts.** For a community or regional broadcaster this is the single closest thing to a turnkey answer. AGPL-3.0. |
| **eas-station** | **AGPL-3.0** | [KR8MER/eas-station](https://github.com/KR8MER/eas-station) | 24 | 6 | **2026-11-23** | Station-side platform for **monitoring, broadcasting and verifying NOAA and IPAWS alerts.** The most directly relevant open project to the FCC rules now in force, maintained days before this pass, and copyleft. |
| **CAPCreator / CAPCollector** | BSD-3-Clause | [CAPTools/CAPCreator](https://github.com/CAPTools/CAPCreator) · [CAPTools/CAPCollector](https://github.com/CAPTools/CAPCollector) | 19 / 16 | 16 / — | 2026-07-21 / **2015-06-02** | The authoring tool is alive and permissive; **the server that authenticates, signs, aggregates and forwards is permissive and eleven years dead.** Together they are the clearest statement of this plane's shape, and the Collector is this KB's top revival candidate. |
| **IFRC Alert Hub** | **none** | [IFRC-Alert-Hub/Alert-Hub-CAP-Aggregator](https://github.com/IFRC-Alert-Hub/Alert-Hub-CAP-Aggregator) | 2 | — | 2024-04-05 | Red Cross / Red Crescent CAP aggregation. **No licence file** (absence verified against a 200 README) — so it is a reference to read, not a dependency. |
| **WMO RA-I aggregator** | **none** | [wmo-raf/cap-aggregator](https://github.com/wmo-raf/cap-aggregator) | 1 | — | **2026-11-25** | WMO Regional Association for Africa: aggregate CAP 1.2 from multiple feeds. Active two days before this pass, **unlicensed.** |

### ⛔ The procurement warnings specific to this layer

- **There is no permissive turnkey alerting platform, at any size.** The one MIT platform
  (Sahana Eden) is a development kit; everything operational is AGPL-3.0 or unlicensed. Every honest
  proposal in this plane is an **integration proposal with a copyleft service boundary** designed in
  from day one.
- **"Unlicensed" is the dominant licence of the aggregation layer, and three separate public bodies
  did it.** WMO's Africa office, the IFRC and Parks Australia each shipped a CAP aggregator with no
  licence. Default copyright applies: all rights reserved. Read them for design, copy nothing.
- **Never let an alerting platform claim to be the originator.** Origination requires a credential
  issued by a state authority (IPAWS COG in the US, IDAP in Brazil, the national competent authority
  under EECC Art.110 in the EU). Ask, in the first meeting, **"are you an authorised originator, or
  a disseminator?"** — the whole architecture follows from the answer, and no platform choice changes
  it.
- **Do not accept "CAP-compliant" as an answer.** Ask which version (1.1 or 1.2), whether
  **signatures** are validated, and which **profile** (CAP-CP for Canada, the national profile
  elsewhere). Of all libraries measured in this pass, one mentions XML signatures and it has 0★.
- **The life-safety path is not a place for the hobby stack.** `cuppa-joe/dsame` disclaims
  life-safety use in its own README and `multimon-ng` calls its EAS decoder alpha. They belong in
  **monitoring and verification** — which, after the FCC's 2026 rules, is itself a billable
  deliverable.

## Pass 46 (2026-11-27) — platforms for the radio delivery plane: **the turnkey layer is excellent and entirely copyleft, and the layer that matters commercially has no platform at all**

Verified 2026-11-27 (GitHub `search/repositories`; licences read where the API said `NOASSERTION`).

### The turnkey radio platforms — real, customisable, and not one of them is permissive

| Platform | Repo | Licence | Stars | Last push | What you get |
|---|---|---|---|---|---|
| AzuraCast | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | **AGPL-3.0** | 4,118 | **2026-11-27** | Self-hosted web radio suite with turnkey installers: library, scheduling, Icecast/SHOUTcast serving, listener stats, DJ streaming. The most complete out-of-the-box answer, and pushed the day of this pass. |
| LibreTime | [libretime/libretime](https://github.com/libretime/libretime) | **AGPL-3.0** | 940 | 2026-11-22 | Already in this KB (pass 5). The maintained Airtime fork: automation, scheduling, playout. |
| OpenBroadcaster | [openbroadcaster/observer](https://github.com/openbroadcaster/observer) | **AGPL-3.0** | 188 | 2026-11-13 | Automation, scheduler, media library and player manager for community radio/TV and IPTV. Includes emergency-alerting support (see pass 45). |
| DABcast | [DABodr/DABcast-diffusion-software](https://github.com/DABodr/DABcast-diffusion-software) | **AGPL-3.0** | **0** | **2026-11-25** | Web interface for a DAB+ multiplex built on ODR-mmbTools. **The only platform-shaped thing in the DAB+ layer, and it has zero stars.** |
| rAudio | [rern/rAudio](https://github.com/rern/rAudio) | **none** | 441 | **2026-11-27** | Raspberry Pi audio appliance incl. DAB radio and internet radio. 441★, actively developed, **no licence file** — not usable in client work. |

**The licence decision that actually matters here.** Every maintained radio platform in existence is
**AGPL-3.0**. For a broadcaster running it as internal infrastructure that is harmless. For a client who
wants to **offer radio-as-a-service to third parties over a network**, AGPL-3.0's network clause is
triggered and the modified source must be offered to users. This is the single most common way a radio
engagement goes wrong at the contract stage. **Establish on day one whether the deployment is
"our station" or "our product for other stations" — the answer selects the entire stack.**

### What has no platform at all: the car dashboard

There is **no platform, open or turnkey, for hybrid-radio metadata delivery.** What exists is:

- **`ebu/radiodns-manager`** (GPL-3.0, 15★) — the EBU built the right thing: one manager for RadioVIS,
  RadioEPG and Service Following. It has been **dormant since 2023-05-01 with 89 open issues.**
- **`ebu/content-manager`** (LGPL-3.0, 8★) — the EBU's visual production tool for hybrid-radio content.
  **Dead since 2017-03-01.**
- Everything else is a library of 4–28 stars (`repos/foundations.md`).

**The commercial layer is proprietary and it is not a licence problem, it is an ownership problem.**
Two platforms sit between a station and a car screen:

| Platform | Who owns it | Commercial model | Reach |
|---|---|---|---|
| **DTS AutoStage** | Xperi (proprietary) | **Free to radio stations**; the **carmakers** pay Xperi to license it | In-car audience measurement from **6 million vehicles daily**, across **300+ US local markets**; new **Broadcaster Portal** launched at NAB 2026 |
| **RadioDNS** | Open standard, RadioDNS Ltd | Membership; stations self-host or use providers (Radioplayer, Aiir) | Self-reported **2.5M+ cars** (Audi, VW, Porsche, BMW), "thousands of stations"; Radio World describes **"limited take-up by car manufacturers"** |

**The measured incentive, and it is the number to put in front of a broadcaster.** Townsquare reports
that before it began supplying now-playing metadata, **each of its stations showed only a 0.5 share in
DTS AutoStage.** Radio World's framing of the whole layer: *"Visual Display Is a Cost of Doing
Business."* A station that does not feed the dashboard is not merely plainer-looking — it is
**under-measured**, and under-measurement prices its advertising.

### ⛔ Procurement warnings specific to this layer

- **Every maintained radio platform is AGPL-3.0.** There is no permissive alternative to evaluate. Do
  not let a proposal imply one exists.
- **Do not promise to own the in-car data.** AutoStage's measurement is Xperi's asset and the OEM pays
  for the integration. A client can **supply** that platform and **read its portal**; it cannot replace
  it. Scope the feed and the normalisation, never the panel.
- **"RadioDNS support" is not one capability.** It is RadioVIS (slideshow), RadioEPG/SPI (schedule) and
  Service Following (handover between FM/DAB/IP) — three ETSI documents with three different maintenance
  states, and the only live open implementation covers **RadioVIS alone**
  (`bbc/node-radiovis-stomp-server`, 13★). Ask which of the three a vendor means, and ask for an SPI XML
  sample during evaluation.
- **`rAudio`'s 441 stars are a trap.** Active, popular, unlicensed. Default copyright applies.
- **Informed gap:** `radiodns.org` is outside this session's network policy, so **RadioDNS membership
  fees and commercial terms are unverified.** Treat as "not investigated, not assumed free" — the same
  posture pass 8 recorded for DDEX.

---

## Pass 47 (2026-11-27) — platforms for the weather desk: **the data and model layers are customisable open systems; the on-air layer is a closed-vendor market with no open equivalent**

The gradient in this plane is the inverse of pass 5's rights gradient, and it is the finding to carry
into an engagement. In pass 5, **declaring** a right was easy (permissive, active), **honouring** it was
dormant and **settling** it was literally zero. Here the first two steps are *healthy* and the last one
is empty:

| Step | What it does | State of open source |
|---|---|---|
| **1. Access & decode** | Pull GRIB2/NetCDF/radar, decode, grid | **Healthy and permissive** — Apache-2.0 / BSD-3 / MIT, institutionally maintained (ECMWF, Unidata, DOE, WMO) |
| **2. Model & nowcast** | Run or fine-tune a forecast, extrapolate radar | **Healthy and permissive** — MIT (Aurora), Apache-2.0 (anemoi, WeatherNext, NeuralGCM), BSD-3 (pysteps, FourCastNet) |
| **3. Put it on air** | Branded on-air graphics, OTT/app presentation | **Zero.** No open-source on-air weather graphics package exists. |

**Why step 3 is empty is not a tooling gap — it is a product fact.** The deliverable at step 3 is
*brand*: station look, talent workflow, sponsor integration, certified severe-weather presentation.
Capability is commoditised; presentation is the differentiator stations pay for. That is why the
proprietary market is crowded and healthy while open source stops dead.

### Open platforms a studio can legally build on

| Platform | Licence (verified) | Repo | What it is, and what it is for |
|---|---|---|---|
| **AWIPS II (Unidata community edition)** | **MIT** (`LICENSE`, 1 068 B) | [Unidata/awips2](https://github.com/Unidata/awips2) | The **forecaster workstation** lineage used by the US NWS — display, product generation, data ingest. The Odoo/OpenMRS-equivalent of this plane: a complete operational system, MIT, customisable. Start here for anything resembling a meteorologist's desk. |
| **wis2box** | **Apache-2.0** (`LICENSE`, 11 357 B) | [wmo-im/wis2box](https://github.com/wmo-im/wis2box) | WMO's WIS2 node in a box — ingest, validate, publish and subscribe to national observational data. **89 of the 116 operational WIS2 nodes worldwide run it (76 %, as of 2026-06-30).** The way a national broadcaster or met service joins global data exchange. |
| **Open-Meteo** | code **AGPL-3.0** (34 522 B); data CC BY 4.0 | [open-meteo/open-meteo](https://github.com/open-meteo/open-meteo) | Self-hostable forecast API. The pragmatic app/widget backend — **but AGPL-3.0 reaches networked use**, so a closed SaaS wrapper is not available; self-host for internal use or take a commercial subscription. Free hosted tier is non-commercial only. |
| **Supercell Wx** | **MIT** (`LICENSE.txt` on the **`develop`** branch, 1 081 B) | [dpaulat/supercell-wx](https://github.com/dpaulat/supercell-wx) | Live and archive **NEXRAD Level 2/3 radar plus alerts**, desktop-grade rendering. The most capable **permissive** radar renderer located in any pass, and the only realistic open starting point for a severe-weather display. |
| **LibreWXR** | **AGPL-3.0** (`LICENSE`, 34 523 B) | [JoshuaKimsey/LibreWXR](https://github.com/JoshuaKimsey/LibreWXR) | Web-based radar renderer with configurable dBZ noise floor, speckle removal and tile-cache warming for smooth animation. Genuinely broadcast-adjacent in intent; **AGPL-3.0 rules it out of a closed product**. |
| **Open-Meteo weather map layer** | **GPL-2.0** (`LICENSE`, 18 090 B) | [open-meteo/weather-map-layer](https://github.com/open-meteo/weather-map-layer) | Renders forecast fields as raster tiles for MapLibre GL JS. **Note the licence differs from its own parent project** (AGPL-3.0 core vs GPL-2.0 here) — two copyleft licences inside one GitHub org; resolve per repo, never per org. |
| **CasparCG Server** | **GPL-3.0** (`LICENSE`@`master`, 35 147 B) | [CasparCG/server](https://github.com/CasparCG/server) | Already in this KB since pass 8 as playout. It is **the bridge to air** for this plane: the one open graphics/playout engine that can take a rendered weather scene to SDI/NDI. Invoked as a separate process over AMCP/OSC, so its GPL-3.0 does not reach your own code. |

### The closed on-air market, named — so a proposal does not promise an open alternative that does not exist

Verified as active vendor products in 2026: **Chyron Weather** (2.3 released Feb 2026, 2.4 released
Jun 2026), **Vizrt Viz Weather**, **The Weather Company** (Max, Max Storm, **Max Engage**), **Baron
Weather** (radar processing + broadcast graphics), **Ross Video** (Raiden, XPression), **Brainstorm
AstonWeather**, **MetService Weatherscape XT**, **DTN WSI TruView Max**, **Metra Weather**,
**AccuWeather Media Solutions**, **Xweather MapsGL**.

There is no open-source peer to any of them. A search for open broadcast weather graphics returns
radar *viewers* (Supercell Wx, LibreWXR), a *tile layer* (open-meteo/weather-map-layer, 6-star
experiments like `fbrosda/weather-maps`) and general map renderers — **no on-air template system, no
talent-facing touchscreen, no sponsor/branding layer, no playout integration.**

**The honest studio position:** build steps 1 and 2 on permissive open source and treat step 3 as
either (a) integration into the station's existing proprietary graphics system via data hand-off, or
(b) a custom build on MapLibre/deck.gl/Cesium fronting CasparCG. Do not scope "replace Chyron with
open source" — nothing in the world currently does that.

## Pass 48 (2026-11-27) — the post-publication plane: the CMS and platform layer

Real, customisable systems that touch corrections, unpublishing and subject requests. The honest summary:
**no CMS in open source models a legal unpublishing.** What exists is *scheduling* (editorial convenience)
and *subject-data export/erasure* (privacy plumbing). The gap between them is the product.

| Platform | Repo | License | ★ | Pushed | What it covers, and where it stops |
|---|---|---|---|---|---|
| **Strapi — Publisher plugin** | https://github.com/pluginpal/strapi-plugin-publisher | **MIT** | 83 | 2026-11-25 | Schedules publishing **and unpublishing** of any content type in Strapi. The closest a mainstream headless CMS comes to this plane — and it is a *calendar*, not a legal workflow: no request record, no decision, no reason code, no audit of when de-indexing took effect |
| **Magento 2 GDPR** | https://github.com/opengento/magento2-gdpr | **MIT** | 147 | 2025-07-23 | Customer-facing erasure and export with configurable privacy rules. E-commerce, not editorial — but the **best-built erasure UX in open source**, and worth reading as the reference implementation a newsroom product should imitate |
| **WordPress GDPR data-request forms** | https://github.com/audrasjb/gdpr-data-request-form | GPL-2.0 | 23 | **dead 2020-03-07** | Front-end personal-data export/erasure forms on top of WordPress core's own GDPR tools. Relevant because **WordPress core already ships export/erasure primitives** that most publishers never surface; the plugin that surfaced them has been dead for six years. GPL-2.0 — cannot be linked into a closed product |
| **rtbf.ir** | https://github.com/rtbf-ir/rtbf.ir | **Apache-2.0** | 218 | **2026-11-27** | The highest-starred RTBF repo on GitHub: a curated **directory of account-deletion links** for Persian web services. Not an engine. Listed so nobody mistakes the star count for capability |
| **laravel-gdpr-dsar** | https://github.com/jeffersongoncalves/laravel-gdpr-dsar | **MIT** | 2 | 2026-11-24 | GDPR Arts. 15–22 for Laravel: identity check, the **one-month deadline with Art. 12(3) extension**, automatic export and erasure. Two stars, and the only artefact found that encodes the statutory clock |
| **dsar-warden** | https://github.com/MrLouisWright/dsar-warden | **MIT** | 2 | 2026-11-04 | Assembles an Art. 15 export bundle from CSV/JSON/JSONL and checks it: subject matching, secrets removed, **third-party data flagged**, identity verification, deadline. Zero deps, SARIF output, GitHub Action |
| **elabftw-gdpr** | https://github.com/harrytyp/elabftw-gdpr | **MIT** | 4 | 2026-11-23 | A CLI that answers DSARs for one specific application's user data. Included as evidence of the fragmentation pattern: after `fides` archived, this is the shape the space took |

**What to tell a publisher:** the reusable parts are `magento2-gdpr`'s UX, `dsar-warden`'s bundle
checks and `laravel-gdpr-dsar`'s statutory clock. Nothing here knows what a *news archive* is — that an
article has a URL that must keep resolving, a search-engine footprint that must stop, and a public-interest
defence that must be recorded. That is the build.

## Pass 49 (2026-11-27) — the local & community news plane: **the one plane where the turnkey platform exists, is fundable, and is GPL by inheritance**

Unlike most planes in this file, local news *does* have deployable turnkey platforms. The catch is
structural rather than accidental: they are **WordPress derivatives**, so they inherit WordPress's
GPL-2.0 and there is no permissive equivalent — the same shape as the ERP market, where Odoo's
copyleft core defines the licence of everything built as a module inside it.

| Platform | License | Repo | ★ / forks | Last push | What it is |
|---|---|---|---|---|---|
| **Newspack** (live code) | **GPL-2.0** | [Automattic/newspack-workspace](https://github.com/Automattic/newspack-workspace) | 28 / 21 | **2026-11-27** | Automattic's publishing + revenue platform for small and mid-sized local newsrooms. Founded March 2019 with Google News Initiative money |
| **Newspack** (deployable bundle) | **GPL-2.0** (file read: WordPress `license.txt`, "Copyright 2011-2026") | [OpenProducer/newspack-platform](https://github.com/OpenProducer/newspack-platform) | 17 / 5 | 2026-11-26 | The full platform bundle — what you actually deploy |
| **Largo** | **GPL-2.0** (`trunk/license.txt`, 15,410 B) | [INN/largo](https://github.com/INN/largo) | metadata unavailable (see `repos/trending.md`) | HEAD `04e55ed` | The Institute for Nonprofit News WordPress theme for member newsrooms. Default branch `trunk` |
| **Alaveteli** | **AGPL-3.0-or-later + MIT carve-out** (file read, 36,128 B) | [mysociety/alaveteli](https://github.com/mysociety/alaveteli) | 421 / 209 | 2026-11-26 | Turnkey Freedom-of-Information request platform, designed to be stood up per jurisdiction |
| **MuckRock** | **AGPL-3.0** | [MuckRock/muckrock](https://github.com/MuckRock/muckrock) | 124 / 30 | 2026-11-24 | FOI filing, tracking and publishing at scale |
| **Councilmatic** | **MIT** | [datamade/django-councilmatic](https://github.com/datamade/django-councilmatic) | 26 / 16 | 2026-11-19 | Django app behind the `*.councilmatic.org` council-tracking sites. **The one permissive platform here** |
| **Querido Diário** | **MIT** | [okfn-brasil/querido-diario](https://github.com/okfn-brasil/querido-diario) + [API](https://github.com/okfn-brasil/querido-diario-api) + [frontend](https://github.com/okfn-brasil/querido-diario-frontend) | 1,429 / 492 | 2026-10-12 | Municipal-gazette platform: scrapers, FastAPI service, search UI. **Permissive, complete, and the plane's world leader** |
| **PlanningAlerts** | **GPL-2.0** (file read, 18,147 B) | [openaustralia/planningalerts](https://github.com/openaustralia/planningalerts) | 117 / 54 | 2026-11-26 | Development-application alerts per address — a civic-notification platform |
| **morph** | **AGPL-3.0** | [openaustralia/morph](https://github.com/openaustralia/morph) | 483 / 82 | **2026-11-27** | Hosted scraping-as-a-service. AGPL means running it as a service for a client triggers the network clause |

### The procurement fact for this plane

**The two layers have opposite licences, and that is the architecture.** The gathering layer is
permissive (MIT/Apache/BSD/CC0: `city-scrapers`, `civic-scraper`, `pupa`, `python-legistar-scraper`,
`querido-diario`, `ocd-division-ids`), while the publishing and hosted-service layer is copyleft
(GPL-2.0 WordPress derivatives, AGPL-3.0 civic services). So:

- **Build the agent and gathering layer as a separate, permissively-licensed service.** It is where the
  differentiation is, and it stays yours.
- **Integrate with the CMS over its REST API, never as a plugin inside it.** A plugin compiled into a
  GPL-2.0 WordPress tree inherits GPL-2.0. The REST boundary is the licence boundary.
- **Treat AGPL platforms as hosted-service obligations, not shipped-code obligations.** mySociety
  chose AGPL *because* the deliverable is a website (quoted in `repos/foundations.md`). Standing up
  Alaveteli or morph for a client is exactly the case the network clause was written for.
- **`Automattic/newspack-plugin` is ARCHIVED (2026-08-18).** Starting there is the single most likely
  mistake in this plane, because it is the URL the funder and CMS-directory pages still cite.

### The one priced number in this layer

Newspack's managed service is tied to **3–6% of publisher revenue** (Google News Initiative CMS
directory listing), while the plug-ins themselves are GPL and self-hostable with no licence fee.
Google's News Initiative put **$1.2M** into building it (Google blog); a funding round reported at
**$2.4M** total included other partners (WP Tavern). That is a real revenue-share benchmark for a
local-news platform, and it is the number to argue against when a client asks why they should build.

---

## Pass 50 (2026-11-27) — platforms for the talent, casting & performer-consent plane

The pattern this file exists to record — a real, running system you deploy and add an agentic layer to,
the way Odoo works for ERP or OpenMRS for healthcare — **has exactly one instance in this plane, and it
was not built for media.**

| Platform | Repo | License | Stars / Forks | Last push | What it is, and what customising it actually means |
|---|---|---|---|---|---|
| **OpenCATS** | [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | **Dual: MPL-2.0 + "CATS Project" (2007)** — LICENSE.md, 43,228 B | 789★ / 332f | 2026-11-26 | Applicant tracking system and recruitment CRM, in continuous development since **2009**. The only platform-shaped, adopted, deployable system in the plane. **The Odoo of this plane is a staffing ATS** — it models candidates, pipelines, submissions and search, which maps surprisingly well onto a talent roster. It models nothing about sides, availability holds, guild tiers, residual liabilities or likeness consent. Those are the agentic layer you add |
| **Frappe HRMS** | [frappe/hrms](https://github.com/frappe/hrms) | ⚠️ **GPL-3.0** | 9,123★ / 2,909f | 2026-11-27 | Mature open HR and payroll — taxation, attendance, leave, salary structures, on the Frappe/ERPNext stack. **The only credible substrate for a production-payroll or residuals build.** Copyleft, so deploy it for the client rather than embedding it in a proprietary deliverable, and budget for the fact that guild agreements are not in it |
| **Opengate** | [opengateapp/opengate](https://github.com/opengateapp/opengate) | ⚠️ **GPL-3.0** (35,148 B) | 1★ / 1f | 2026-11-03 | Production management as one synced project: screenplay, breakdown, stripboard, calendar, **call sheets**, storyboards, mood boards. Young (created 2026-10-17) and copyleft, but it is the only artefact covering the call-sheet workflow end to end |
| **Method Schedule** | [method-production-suite/method-scheduling](https://github.com/method-production-suite/method-scheduling) | **Dual MIT / Apache-2.0** | 1★ / 1f | 2026-11-21 | Local-first scheduling desktop app plus a CLI and — the valuable part — **an open file format** for a schedule. Permissive, so it is the one piece here that can be embedded in a client deliverable without licence friction |
| **Profitshare** | [gravy42/profitshare](https://github.com/gravy42/profitshare) | **MIT** (1,068 B) | 0★ / 1f | 2026-11-20 | Film budgeting, stripboard and profit-share modelling with a **SAG-AFTRA low-budget tier check at rates effective 7/1/2026**, California payroll fringes and the DIC cap uplift. Imports Movie Magic and Final Draft. Its own README is explicit that it **does not replace a payroll company, a SAG-AFTRA signatory rep or an attorney** — quote that limitation rather than discovering it |

### Honest read for an engagement

**There is no casting platform to customise.** The nine purpose-built casting repositories measured in
`agents/top.md` are all at 0 stars and eight of the nine carry no licence, which rules out every one of
them as a base regardless of code quality. A casting engagement is therefore either **OpenCATS bent
toward talent** (adopting a compilation licence and a 2009 data model) or a build.

**The platform risk here is inverted from the rest of this file.** Elsewhere in `media-kb` the mature
platforms are media-native and the gap is the agent layer. In this plane the mature platforms
(`OpenCATS`, `frappe/hrms`) are **generic business software**, permissive media-native tooling is
weeks old at 0–1 stars, and the thing a production actually pays for — booking a performer, recording
their consent, and settling what is owed — has no deployable system anywhere.

## Transmission-side platforms — real systems you can deploy and customise, added 2026-11-27 (pass 51)

The pattern of the last several passes has been "mature platforms exist but are generic business
software, and the media-native tooling is weeks old at 0★." **This plane breaks that pattern in both
directions**: the platforms here are entirely media-native — nobody writes a transport-stream
multiplexer for any other industry — and several have been in production use for fifteen years. What
they lack is not maturity but **a permissive licence and a living maintainer**.

| Platform | Repo | Licence (verified) | Pushed | Deployable as | Customisation surface for AI |
|---|---|---|---|---|---|
| **TSDuck** | https://github.com/tsduck/tsduck | **BSD-2-Clause** (`LICENSE.txt` read) | 2026-11-24 | A real, documented, cross-platform product (Linux/Windows/macOS/BSD) with 1,103★, Debian/FreeBSD packages and a NetActuate marketplace appliance | **The best integration point in the plane.** `tsp` is a plugin pipeline, so an analysis or decision model drops in as a plugin stage: continuity-error and PCR-jitter classification, automatic PSI/SI conformance repair, SCTE-35 splice validation. BSD-2 means Globant IP stays Globant's. **Audit `OTHERS.txt` before shipping a binary** — the build pulls proprietary Dektec DTAPI. |
| **DVBlast** | https://github.com/videolan/dvblast | GPL-2.0 | 2026-11-07 | VideoLAN-maintained, built for unattended 24×7 operation; the core of a custom IRD or ASI gateway | Service-level monitoring and alarm generation at the demux edge. Does **no** transcode and **no** remux by design — don't size it as a mux. |
| **OpenCaster** | https://github.com/aventuri/opencaster | GPL-2.0 | **2024-05-04** | Debian-packaged mux + playout suite; **DSM-CC object carousels for HbbTV**, which is the interactive-TV delivery path and has no permissive alternative | Playlist/schedule automation and carousel assembly. **Stale since May 2024 and its commercial descendant (Avalpa Broadcast Server) is where maintenance went** — scope a fork, or buy the commercial build. |
| **5G-MAG Reference Tools** | https://github.com/5G-MAG/rt-mbms-modem | **AGPL-3.0** (modem and `rt-mbms-tx`) | 2026-11-24 | The only end-to-end open 5G Broadcast stack: transmitter, modem, FLUTE carousel, Android middleware, 5GMS application function/server | The credible EMEA greenfield. **AGPL-3.0 on the transmit path is the hard constraint** — an AGPL network service obliges source release to its users. Settle this before architecture, not after. |
| **SPLAT!** | https://github.com/hoche/splat | **GPL** (`COPYING` read) | — | Debian-packaged terrain coverage tool, the de-facto free option for ITM studies | Batch coverage runs, site-candidate scoring. Two real limits: output is **path loss, not dBµV/m**, and **GPL** — so a hosted planning service built on it is a licence decision. Existence verified by `ls-remote`; **not in the GitHub search index, so no star/push figures are quoted here.** |
| **NTIA/ITS Propagation Library** | https://github.com/NTIA/itm | **17 U.S.C. §105 + express worldwide grant** (`LICENSE.md` read) | 2026-11-24 | Not an application — a **maintained library with test-data repos, Python wrappers and a published wiki**, refreshed in a coordinated sweep 2026-11-24 | **The cleanest licence position in the plane and the right base for a hosted coverage service in North America.** Effectively public domain, with an express ex-US grant, so no copyleft obligation on the service you wrap around it. |
| **itmlogic** | https://github.com/edwardoughton/itmlogic | **MIT** (`LICENSE` read) | 2025-05-14 | Pip/conda-installable Python ITM, JOSS-published, 73★ | **The only permissive propagation engine available.** For a Python/ML coverage pipeline this is the one row in the table with no licence friction at all. Implements the **North American** model only. |

### The honest gap in this table

There is **no deployable open platform** for:

- **ATSC 3.0 service delivery** — `gr-atsc3` has no ROUTE/DASH stack and cannot reach a retail set;
  `libatsc3` still has no canonical repository.
- **Advanced ISDB-T** — nothing, at any star count, in any licence.
- **Brazil's TV 3.0 / DTV+** — nothing implements the mandated stack, and its codec layer
  (VVC + LCEVC) has open reference implementations that **expressly grant no patent rights** (pass 8).
- **ITU-R-model coverage prediction as a product** — the models exist as research code under a
  non-OSI notice; **no packaged, supported, permissive implementation exists for P.1546 or P.1812.**

Against the KB's running comparison: in the talent plane (pass 50) the mature platforms were generic
business software and the media-native tools were weeks old at 0★. **Here the mature platforms are
media-native and fifteen years old, and the blocker is the licence and the maintainer count.** That is a
much better starting position for an integrator — and a much worse one for anyone who needs a vendor
to call at 03:00 when a transmitter drops off air.

## Pass 52 (2026-11-27) — restoration platforms: **the deployable systems are hosts, and the domain expertise is in four commercial suites**

Verified 2026-11-27. This plane breaks the usual shape of this file. In most planes the question is "which
platform do we deploy and extend". Here the open platforms are **hosts** — they run somebody else's
filters — and the actual restoration knowledge sits in proprietary suites with no open equivalent.

### Deployable open platforms — real systems you can stand up and extend

| Platform | Repo | Licence | Stars | Last push | What you get |
|---|---|---|---|---|---|
| **Natron** | [NatronGitHub/Natron](https://github.com/NatronGitHub/Natron) | **GPL-2.0** | 5,778 | **2026-11-27** | A full node-graph compositor and **OFX host**. Runs `Advanced-Dirt-Removal` (MIT) as a plugin. This is the closest thing to a free restoration workstation. |
| **VapourSynth** | [vapoursynth/vapoursynth](https://github.com/vapoursynth/vapoursynth) | **LGPL-2.1** | 2,138 | **2026-11-23** | The scriptable frameserver. Every serious restoration chain in the hobbyist/archival world is a Python VapourSynth script. **LGPL** — the licence that makes Pattern 119 workable. |
| **DJV** | [grizzlypeak3d/DJV](https://github.com/grizzlypeak3d/DJV) | **BSD-3-Clause** | 1,180 | **2026-11-27** | Review and approval playback at full bit depth for DPX/Cineon/EXR sequences. The piece a client notices immediately. |
| **vrecord** | [amiaopensource/vrecord](https://github.com/amiaopensource/vrecord) | **CC-BY-4.0** | 206 | 2026-11-01 | A complete, documented tape-capture station. **For tape, not film** — and that asymmetry is the point of this plane. |
| **JHOVE / jpylyzer** | [openpreserve/jhove](https://github.com/openpreserve/jhove) · [openpreserve/jpylyzer](https://github.com/openpreserve/jpylyzer) | **NOASSERTION** (both) | 204 / 82 | 2026-09-16 / 2026-10-21 | Format validation for the preservation and access copies. |

Pass 4's **Archivematica** remains the preservation workflow wrapper around all of the above; nothing in
this pass replaces it.

### ⛔ The commercial suites — named, because pretending they are replaceable loses the engagement

There is **no open-source equivalent** of any of these. They hold the motion-compensated repair knowledge,
the operator UI and the throughput:

| Suite | Vendor | Region | Note |
|---|---|---|---|
| **DIAMANT-Film** | HS-ART Digital | **EMEA** (Austria) | The reference restoration suite: dust-busting, stabilisation, de-flicker, paint/retouch. |
| **PFClean** | The Pixel Farm | **EMEA** (UK) | The other established end-to-end restoration system. |
| **VIVA** | Algosoft | — | Automated restoration, positioned on throughput. |
| **MTI Film** | MTI Film | **North America** | Restoration software and services (DRS/Cortex). |

**Note the regional fact buried in that table: two of the four leading restoration suites are European
SMEs.** For an EMEA engagement this is not a competitive threat, it is the integration partner list —
see `intel/market.md`.

**DaVinci Resolve** deserves a line of its own: it is **not open source**, but it has a free tier, it is
already on the client's machines, and it is the **OFX host that `Advanced-Dirt-Removal` explicitly
targets**. For a pilot, "MIT plugin inside the free tier of the tool you already run" is a far shorter
path to a demo than standing up Natron.

### What this means for an integrator

The honest pitch in this plane is **not** "we will replace DIAMANT with open source". It is: *we will
build the triage, orchestration, provenance and QC layer around whichever repair engine you license, and
we will keep your masters in open formats so you are never locked to that engine again.* Every piece of
that is permissive (OpenImageIO, OpenColorIO, OpenEXR, DJV) and every piece of it is work the suites do
badly, because they are single-operator desktop tools in a world where an archive has 40,000 cans.

---

## The security & resilience platform tier — added 2026-11-27 (pass 53)

> The Odoo/OpenMRS question for this plane: **which running systems can a client stand up and an agent sit
> on top of?** All licences read from the file on 2026-11-27; stars are GitHub's rounded display values.

| Platform | Licence (file, bytes) | Repo | Stars (rounded) | Self-host | What it replaces | Agentic layer to add |
|---|---|---|---|---|---|---|
| **Wazuh** | **GPL-2.0**, with **AGPL-3.0-or-later** for `src/engine/` (`LICENSE` 26,121 B) | https://github.com/wazuh/wazuh | 17.9k | Yes, fully | Splunk / Sentinel / QRadar at the SIEM-XDR layer | **MCP bridge exists today**: `gensecaihq/Wazuh-MCP-Server` (MIT) or read-only `Letos01/Mcp-wazuh` (MIT) |
| **OpenCTI** | **Apache-2.0** (`LICENSE`, 20,097 B); **EE is not open source** | https://github.com/OpenCTI-Platform/opencti | 10.5k | Yes | Commercial TIPs (ThreatConnect, Anomali) | Embedded MCP server shipped with 6.8; the standalone `xtm-mcp` is **archived** |
| **Graylog** | **SSPL v1** (`LICENSE`, 30,608 B) — **not OSI-approved** | https://github.com/graylog2/graylog2-server | 8.2k | Yes | Log management tier of a SIEM | **Do not wrap in a managed service** — pick Wazuh for that engagement |
| **MISP** | **AGPL-3.0** (`LICENSE`, 34,520 B) | https://github.com/MISP/MISP | 6.7k | Yes | Commercial indicator feeds and sharing portals | `MISP/misp-mcp` exists from the official org but **ships no licence file** |
| **Velociraptor** | **AGPL-3.0** (`LICENSE`, 26,863 B) | https://github.com/Velocidex/velociraptor | 4.5k | Yes | Commercial EDR's forensic/IR function | VQL is already a query language — the natural thing for an agent to emit |
| **Malcolm** | **Apache-2.0** (`LICENSE.txt`, 865 B) | https://github.com/idaholab/Malcolm | 497 | Yes | Commercial NDR for OT networks | Built to ingest Zeek + Suricata + PCAP; **the best fit for a ST 2110 plant** |
| **Security Onion** | **No licence file at 11 probed names** (README serves; control request passes) | https://github.com/Security-Onion-Solutions/securityonion | not captured | Yes | An all-in-one monitoring distribution | **Resolve the licence before proposing it** — absence of a root licence file is not a permissive grant |
| **Keycloak** (already tabled) | **Apache-2.0** | https://github.com/keycloak/keycloak | 38,060★ (earlier pass) | Yes | Okta / Entra ID for internal estate | **AMWA's own IS-10 guidance uses Keycloak as the authorization server** — see the plant recipe |
| **OpenBao** | **MPL-2.0** (`LICENSE`, 15,958 B) | https://github.com/openbao/openbao | 9.3k | Yes | HashiCorp Vault, now **BUSL-1.1** | Secret brokering for agents that hold credentials |

### The platform honest-pitch for this tier

**There is no media-specific security platform, and this pass verified that rather than assuming it.**
`MovieLabs/CSAP` does not exist as a repository (README 404 on `main` and `master`); the only
broadcast-specific authorization server, `bbc/nmos-auth-server`, is **archived (2025-03-25) at 11 stars**;
and **no open-source implementation of either control framework exists** — not for the MPA Content Security
Best Practices (v5.3.1, assessed through the member-gated TPN+ platform) and not for **EBU R 143 v3.0**
(March 2025) *even though R143 is a free public PDF with a free official controls-assertion spreadsheet*.

So the pitch is **not** "we will deploy the media security platform". It is: *we will run the horizontal
stack the rest of the world uses — Wazuh or Zeek plus OpenCTI — and we will do the two things that are
genuinely media-specific:* **(1)** map its evidence onto the framework your studio customers or your EBU
tender actually ask for, and **(2)** teach it the plant's own vocabulary (NMOS/ST 2110 control traffic,
PTP timing, playout and MAM access patterns), which no horizontal vendor's default ruleset contains.

### What this tier must not be sold as

- **A certification.** TPN **no longer issues programme certificates**; a Shield records that an assessment
  and remediation update were completed, and **each content owner still makes its own risk decision**.
  Selling "we will get you TPN certified" misdescribes the programme.
- **A compliance product built on AGPL/SSPL components.** See the licence column. Operating is fine;
  embedding is a counsel question.
- **A substitute for backups.** The cheapest, most permissive software in this plane — `restic`
  (BSD-2-Clause, **37.5k★**, the most-starred repo in the entire pass) — is what determines whether a
  broadcaster returns to air. Lead with it.

## Pass 54 (2026-11-27) — the live-commerce & shoppable-content plane: **the one plane in this KB with no vertical platform at all**

> The Odoo question for this plane — *what running system do we start from and add an agentic layer to?* —
> has, for the first time in 54 passes, **no answer**. That is the finding, and it is stated here with the
> measurements rather than left as a thin section.

### What does exist, and is worth starting from

| Platform | Repo | Licence (file read 2026-11-27) | Stars / forks | Last push | What it gives you |
|---|---|---|---|---|---|
| **TUILiveKit** | [Tencent-RTC/TUILiveKit](https://github.com/Tencent-RTC/TUILiveKit) | **MIT** — `LICENSE` (1,078 B) | 148 / 109 | **2026-11-27** | The only permissive, vendor-maintained **interactive live SDK** aimed explicitly at live-shopping and social-entertainment rooms. Fork ratio 0.74 — unusually high, i.e. people are actually building on it. |
| **oba-live-tool** | [qiutongxue/oba-live-tool](https://github.com/qiutongxue/oba-live-tool) | **MIT** — `LICENSE` (1,287 B); API says `NOASSERTION` | 1,819 / 346 | 2026-11-26 | A working **multi-platform seller console** (Douyin 小店, 巨量百应, Douyin 团购, Xiaohongshu, WeChat Channels, Kuaishou 小店, Taobao). The closest thing to a running live-commerce operations product in open source — **and it only speaks to Chinese platforms.** |
| **digital-human-livestream** | [l11223/digital-human-livestream](https://github.com/l11223/digital-human-livestream) | **Apache-2.0** — `LICENSE` (11,344 B) | 169 / 35 | 2026-02-14 | An assembled **AI-anchor product**: LiveTalking + LLM dialogue + danmaku interaction + content-safety filter + web admin. The nearest thing to a deployable system in the plane. |
| **openpartner** | [getcoherence/openpartner](https://github.com/getcoherence/openpartner) | **MIT** — `LICENSE` (1,081 B) | 18 / 11 | 2026-11-25 | Affiliate/creator attribution with Stripe Connect payouts. **The entire permissive settlement layer.** |

**Carried forward, not re-listed:** the **commerce base** is `medusajs/medusa` (**MIT**, file-verified) or
`saleor/saleor` (BSD-3-Clause), both recorded in pass 37; the **streaming base** is `SRS` (MIT) or
`OvenMediaEngine` (Apache-2.0) from pass 8. Those two bases plus the four rows above **are** the stack. There
is no product that ships them pre-joined.

### ⚠️ The platform this plane's obvious search recommends, and why you must not deploy it

**[WWBN/AVideo](https://github.com/WWBN/AVideo)** — 2,115★ / 1,013f, **pushed 2026-11-27**, a mature
self-hosted live-streaming and VOD platform. It is the single most plausible "start here" answer, a web
search summary described it as **MIT**, and that is wrong.

`LICENSE` (1,155 B) read in full: the **JSON licence**, MIT-shaped, with the clause

> *"The Software shall be used for Good, not Evil."*

**This is not an OSI licence.** Debian's consensus is that the clause is a *"trivially-clear violation of
DFSG §6"*; Debian ships a dedicated Lintian error tag for it, **`license-problem-json-evil`**, and Fedora
also classes it non-free. The defect is not that the clause is unusual — it is that **"Evil" is undefined
while "Software" is defined**, so the scope of the grant cannot be determined, and no client's counsel can
sign off on a redistribution. SPDX does carry an identifier (`JSON`), which is exactly why an SBOM scan will
report "a licence was found" and raise nothing.

**Rule for the twelve industries:** a licence that *reads* permissive and *is* catalogued by SPDX can still be
undeployable. The disqualifying clause was seven words long and sat between two paragraphs of ordinary MIT text.

### ⛔ The refusal, with four independent measurements

**No open-source live-commerce vertical platform exists.** Not "none is good" — none exists:

| Probe | Result | What the top of the list is |
|---|---|---|
| `livestream ecommerce` | **36 results total** | Top repo **18★**; nothing above 20 stars. |
| `woocommerce live stream` | **3 results** | Top is an unrelated self-hosted music platform (1★). The one on-topic repo, `htrxuan/live-shopping-stream-woocommerce-wordpress`, has **0 stars and no licence file.** |
| `live auction platform` | 537 results | An **IPL cricket auction simulator** (49★) and student full-stack exercises. No sellable platform. |
| self-described *"headless shoppable video platform"* | 1 repo | `KodaStream` (41★) — **proprietary, non-commercial, all rights reserved.** |

**Why this matters commercially.** In every other plane this KB has measured, the honest answer to a client is
*"start from this running system and add AI."* Here the honest answer is *"there is no system; the components
are permissive and excellent, and the assembly is the engagement."* **That is a more valuable thing to be able
to say with evidence than a platform recommendation would have been** — and it is only sayable because the
licence files were read and the result lists were read rather than their totals. It is also a materially
different proposal: integration and compliance work, priced as such, with no vendor lock-in story and no
upstream to inherit.

---

## Compositing & matchmove platforms — the customisable hosts (pass 55, 2026-11-28)

The "Odoo question" for this plane: which **real, adopted systems** can be bent, rather than replaced, with
AI on top. The answer is unusual here — the adopted hosts are **copyleft**, and the integration contract is
a **plugin ABI**, not a fork.

| Platform | Repo | Licence (read today) | Stars | Last push | Replaces | How AI goes on top |
|---|---|---|---|---|---|---|
| **Blender** (Motion Tracking workspace) | https://github.com/blender/blender | **GPL** (`COPYING`) | **22,627** | **2026-11-27** | PFTrack, SynthEyes, 3DEqualizer | The only **free, adopted** camera-solve and object-track UI. Add-ons are GPL by Blender's own policy — so ship the model as a **service the add-on calls**, not as add-on code. |
| **Natron** | https://github.com/NatronGitHub/Natron | **GPL-2.0** | 5,778 | **2026-11-27** | Nuke, After Effects | Node-graph compositor **and OFX host**. Load a permissive roto node across the OFX ABI; the host's GPL does not reach your plugin. |
| **OpenCV** | https://github.com/opencv/opencv | **Apache-2.0** | **91,749** | **2026-11-27** | — | Not a UI: the substrate your own tool is built from when no host fits. |
| **Sammie-Roto 2** | https://github.com/Zarxrax/Sammie-Roto-2 | **GPL-3.0** | 525 | **2026-11-27** | Mocha, Silhouette (partially) | The plane's most-adopted purpose-built roto GUI. **GPL-3.0 — read it as a reference implementation and a staffing benchmark, not as a product core.** |
| **ComfyUI** | (already in this KB — **GPL-3.0**, ~75k★) | **GPL-3.0** | — | — | — | The de-facto graph runner the roto nodes target (`Comfy-Pro-Alpha-Generator`, GPL-3.0, 58★). Same GPL caution. |
| **OpenFX (ABI)** | https://github.com/AcademySoftwareFoundation/openfx | **BSD-3-Clause** | 594 | 2026-11-11 | — | **The integration contract.** The one permissive thing in this row, and the reason the rest is usable. |

**The platform conclusion, stated plainly: there is no permissive adopted host in this plane.** Blender is
GPL, Natron is GPL-2.0, ComfyUI is GPL-3.0, Sammie-Roto 2 is GPL-3.0. This is the **inverse** of the pattern
in most planes of this KB, where the host is permissive (Strapi MIT, Ghost MIT, Owncast MIT) and the
specialism is thin. Here the host is mature *and* copyleft.

**So the architecture is forced, and it is the same one Pattern 119 reached for film restoration:** keep the
proprietary value in **your own permissively-licensed service**, and reach the artist through a
**standardised boundary** — an **OFX plugin**, a local HTTP service the Blender add-on calls, or a
headless batch node. Do not fork Blender. Do not vendor Natron. Do not build your client's product *inside*
a GPL-3.0 application and discover the obligation at delivery.

**One platform note that is a buying signal, not a licence note.** `LiveActionAOV`
(https://github.com/lettidude/LiveActionAOV, **BSL 1.1**, 70★, pushed **2026-11-27**) takes live-action
plates in and emits **Nuke-ready AOVs and Cryptomatte** using SAM 3 + ViTMatte. BSL 1.1 is **not open
source**, but its Additional Use Grant permits free production use by **individuals and organisations under
10 people** — so it is free for a freelancer and **chargeable for a studio or for Globant**. It is worth
watching precisely because it is the only project in the plane that has drawn the right *output* boundary:
**mattes as AOVs into the compositor the client already runs.** Its licence makes it a design reference, not
a dependency.

## The creative-production & brand-asset platform layer — pass 56 (2026-11-28)

The pattern this KB keeps finding holds here too: **the customisable open platform exists, but it sits one
layer below where the client thinks the product is.** Nobody ships an open "creative automation platform".
Several people ship the design surface, the token compiler and the ad server underneath one.

| Platform | Repo / home | Licence (**read from file**) | ★ | What it is, and what you customise on top |
|---|---|---|---|---|
| **Penpot** | https://github.com/penpot/penpot | **MPL-2.0** | **62,834** | Self-hostable design & prototyping tool with **design tokens**. The **Odoo of this plane**: the open authoring surface a brand-template system can be built into. Pushed 2026-11-27 |
| **Style Dictionary** | https://github.com/style-dictionary/style-dictionary | **Apache-2.0** | **4,899** | Compiles one brand-token source into CSS, iOS, Android, Figma and render-pipeline outputs. **The brand-compliance layer that actually enforces, because it compiles rather than advises** |
| **Tokens Studio** | https://github.com/tokens-studio/figma-plugin | **MIT** | 1,633 | Token authoring where designers already work; feeds Style Dictionary |
| **Revive Adserver** | https://github.com/revive-adserver/revive-adserver | **GPL-2.0** | 1,526 | A real, maintained open ad server (pushed 2026-11-27). **Copyleft** — fine self-hosted for a client, a licence conversation if you redistribute |
| **Chitralekha** | https://github.com/AI4Bharat/Chitralekha | **MIT** | 118 | Video **transcreation** platform — transcription, translation, voice-over for Indic languages. The only verified open platform in this plane aimed at transcreation |
| **MediaCMS** | https://github.com/mediacms-io/mediacms | **AGPL-3.0** (read from `LICENSE.txt`) | **5,200** | Video/media CMS, pushed 2026-11-27. **AGPL** — network copyleft; fine self-hosted, a hard conversation for a SaaS build |

**Six platforms, every licence verified this pass.** And one removal that matters more than any addition:

### ⛔ Pimcore — already recorded in this KB, independently re-confirmed, and it now bites this plane too

**This is not a new finding and should not be presented as one.** `agents/top.md` already carries Pimcore's
**Pimcore Open Core Licence (POCL)**, including the detail that `LICENSE.md` 404s on `master` and `main`
because the default branch is **`2026.x`**. **What this pass adds is independent corroboration from a
different source** — a general CMS/DAM reference stating Pimcore **abandoned its open-source platform for
version 12 and moved to the proprietary POCL licence in 2025**.

**Why it matters here specifically:** Pimcore is the combined **CMS + DAM + PIM** that brand and commerce
engagements reach for, which is exactly the shape of an ad-creative-production engagement. The existing
POCL note lives in the agents file, where a brand-studio proposal will not look.

**The honest replacement set, because there is no single one:** **Penpot** for the authoring surface,
**Style Dictionary** for brand tokens, **Nextcloud** or object storage for asset custody, and the
`repos/foundations.md` pass-56 substrate for render. ⛔ **This is an assembly, not a product**, and a
proposal should say so rather than imply a Pimcore-shaped drop-in exists.

### Two platform-layer gaps, measured and stated rather than left silent

- **DAM with a verified permissive licence was not found this pass.** The DAM candidates that surfaced
  (**Phraseanet**, **Nextcloud** — both already named in this KB) came back **without licence information in
  this pass's results**, and neither was licence-verified from a file in this session. **Do not quote either
  licence on the strength of this pass.** The one DAM-adjacent system that *was* verified here is
  **MediaCMS**, and it is **AGPL-3.0** — neither MIT, Apache nor BSD.
- **No open newsroom-to-ad-creative bridge exists.** **Superdesk** (already in this KB) is the open newsroom
  CMS, and **its licence was not confirmed in this pass's results either** — flagged in earlier passes and
  still unverified. Nothing found connects an editorial system to brand-templated commercial creative.
  That join is **build work**, and `compose/patterns.md` Pattern 135 is where it is specified.

## Pass 57 (2026-11-28) — character-animation platforms: **the deployable systems are all copyleft, and the permissive layer is a model, not a platform**

> Measured 2026-11-28. Licences read from the file. `huggingface.co` and `*.is.tue.mpg.de` were refused
> `403` under this session's egress policy; claims depending on them are marked `†`.

**The platform shape of this plane is unusual and worth stating before the table.** In most planes in this
KB the deployable platform is copyleft and the *libraries* are permissive. Here the same is true, but the
copyleft platform is not a compromise — **Blender is the industry-standard host for rigging and animation
in its own right**, not an open substitute for something better. The decision is therefore not "which
platform", it is **where the client's own code lives relative to it**.

| Platform | Repo | Licence (**read**) | ★ | Last push | What it is, and how to customise it |
|---|---|---|---|---|---|
| **Blender** | [blender/blender](https://github.com/blender/blender) | **GPL** (`COPYING`, 302 B pointer) | 22,634 | **2026-11-28** | The host for rigging, skinning, retargeting, animation editing and render. **Rigify** (procedural rig generation) ships in-tree. Customise via **Python add-ons and the command-line/headless path** — add-ons that import `bpy` are GPL-derived, so keep proprietary logic in a **separate process or service** and drive Blender as a tool. Pushed today |
| **FreeMoCap** | [freemocap/freemocap](https://github.com/freemocap/freemocap) | **AGPL-3.0** (34,523 B) | 10,923 | 2026-11-14 | The most-adopted end-to-end markerless capture *system*: synchronised consumer cameras → 3D motion. **AGPL network copyleft** — if a client's users reach it over a network, the client's modifications become disclosable. Deploy unmodified as an internal capture station; do not build product features inside it |
| **MakeHuman** | [makehumancommunity/makehuman](https://github.com/makehumancommunity/makehuman) | **AGPL code + separate asset terms** (3,598 B) | 1,669 | 2024-08-19 | Parametric human mesh and base-character generator with a Blender bridge. Dormant 2 years. **Its licence file separates code terms from bundled-asset terms explicitly** — the plane's licensing problem, documented honestly by the project itself |
| **Pose2Sim** | [perfanalytics/pose2sim](https://github.com/perfanalytics/pose2sim) | **BSD-3-Clause** (1,521 B) | 892 | 2026-11-27 | The one **permissive deployable pipeline**: multi-camera markerless capture into OpenSim. Biomechanics-oriented rather than character-oriented, but it is the only system here a client can embed without copyleft or model gating. Pushed yesterday |
| **UniVRM / VRM** | [vrm-c/UniVRM](https://github.com/vrm-c/UniVRM) | **MIT** (1,134 B) | 3,433 | 2026-10-19 | Not a platform but the **interchange layer** any avatar platform should adopt: a glTF-based avatar format whose per-model licence carries usage and personality permissions in the file† |
| **MHR** | [facebookresearch/MHR](https://github.com/facebookresearch/MHR) | **Apache-2.0** (11,358 B) | 919 | 2026-11-26 | The permissive **model** the whole stack can be rebuilt on. Listed here because in this plane the strategic choice is a model, not a platform |

### ⛔ What does not exist in this plane, stated explicitly

- **There is no open-source character-animation *production management* platform** — no open equivalent of
  ShotGrid/Flow, Ftrack or Kitsu-for-animation-specific rig and shot tracking at the performance layer.
  (`CGWire/kitsu` is already recorded in this KB from the production-management pass and remains the closest
  thing; it tracks shots and tasks, **not rigs, takes or capture sessions**.)
- **There is no open mocap *session and consent* manager.** Given that Mexico now requires contractual terms
  for AI use of a performer's image and voice, and Korea, China and the proposed Danish bill all require
  labelling or consent, this is the clearest unbuilt product in the plane. See
  `compose/patterns.md` Pattern 139.
- **The commercial capture vendors have no open counterpart at all** for marker-based stage capture,
  facial head-rigs or real-time on-set solving. Open source covers **markerless, camera-based** capture
  only. Any engagement that assumes a volume stage is buying hardware and closed software, and the open
  layer begins **after** the solve.

## Pass 58 (2026-11-28) — FX-simulation platforms: **the only two applications this plane runs on are GPL-2.0 and proprietary, and the open pipeline layer migrated away from its own star base**

The pattern this KB keeps finding — permissive libraries, copyleft or closed *systems* — is sharper
here than anywhere, because in this plane the *application* is the product. An FX simulation is set up
in Houdini or Blender. There is no third option.

### The two applications

| Platform | Repo / source | License | Stars / forks | Last push | What it means for an engagement |
|---|---|---|---|---|---|
| **Blender** | [blender/blender](https://github.com/blender/blender) | **GPL-2.0** | 22,635★ / 3,703f | **2026-11-28** | ⚠️ **Read the licence situation carefully, because it is not what the repo appears to say.** `COPYING` is a **302-byte pointer, not a licence** — it says only *"Blender uses the GNU General Public License… Please read this file for the full license. doc/license/GPL-license.txt"*. That file, read today, is **GNU GPL Version 2, June 1991** (17,992 B) — **not GPL-3.0**, which is how Blender is routinely mis-cited. The pointer also closes the door explicitly: ***"Apart from the GNU GPL, Blender is not available under other licenses."*** No dual licence, no commercial exception, nothing to negotiate. The GitHub API reports `NOASSERTION` for all of this. |
| **SideFX Houdini** | *no public repo* | **Proprietary, per-seat** | — | — | The industry-standard FX application: fluids, pyro, destruction, crowds. Everything in this plane's agent layer with "houdini" in its name is a bridge into software the client licenses per seat. ⚠️ **Commercial terms and tier pricing were not verified in this session** (`sidefx.com` not fetched) — treat as *not investigated, not free*. |

**The consequence for delivery:** Globant can build and ship the *bridge* (MIT), the *solver service*
(Apache/MIT/BSD — see `repos/foundations.md`), and the *scene data* (OpenUSD/Alembic/OpenVDB). Globant
cannot ship either application. **Design the licence boundary as a process boundary**, from the start.

### The open pipeline layer that wraps them

| Platform | Repo | License | Stars / forks | Last push | Note |
|---|---|---|---|---|---|
| **AYON** | [ynput/ayon-launcher](https://github.com/ynput/ayon-launcher) | Apache-2.0 | **55★** / 29f | 2026-11-26 | The current generation of the open VFX/animation pipeline. Apache-2.0 and actively developed. |
| **OpenPype** | [ynput/OpenPype](https://github.com/ynput/OpenPype) | MIT | **301★** / 118f | **2024-09-18** | ⚠️ **Read-only.** Its own description: *"OpenPype has been surpassed by AYON and is now read only."* **The migration cost the project 82% of its visible following**: the MIT predecessor holds 301★, the Apache-2.0 successor 55★. A star-ranked search for "open source VFX pipeline" still surfaces the archived one first. **Do not start a client on OpenPype.** |
| **Kitsu** | [cgwire/kitsu](https://github.com/cgwire/kitsu) | **AGPL-3.0** | 780★ / 190f | 2026-11-27 | Production tracking for animation/VFX — shot lists, tasks, review. The most-adopted open option, and **AGPL-3.0**: deploy unmodified and integrate over its API, or the client's own code becomes disclosable. |
| **Zou** | [cgwire/zou](https://github.com/cgwire/zou) | **AGPL-3.0** | 203★ / 148f | 2026-11-27 | Kitsu's API server. Same AGPL constraint; note the **unusually high fork:star ratio (0.73)** — people are modifying this, which is exactly the activity AGPL-3.0 governs. |
| **Rez** | [AcademySoftwareFoundation/rez](https://github.com/AcademySoftwareFoundation/rez) | Apache-2.0 | 1,102★ / 369f | 2026-11-26 | Package/environment resolution. **The most-starred permissive pipeline component, and the least glamorous.** |
| **OpenCue** | [AcademySoftwareFoundation/OpenCue](https://github.com/AcademySoftwareFoundation/OpenCue) | Apache-2.0 | 1,010★ / 273f | 2026-11-23 | Render-farm management. Permissive and alive. |
| **tik_manager4** | [masqu3rad3/tik_manager4](https://github.com/masqu3rad3/tik_manager4) | GPL-3.0 | 197★ / 20f | 2026-09-08 | Project/asset management across DCCs. GPL-3.0. |
| **PlumberManager** | [hasielhassan/PlumberManager](https://github.com/hasielhassan/PlumberManager) | GPL-3.0 | 98★ / 15f | 2026-09-05 | Pipeline diagramming/documentation. GPL-3.0. |

**Read the licence column down this table.** The permissive entries (Rez, OpenCue, AYON) are
*infrastructure* — packages, farms, launchers. Everything that holds **production judgment** — what the
shots are, who is assigned, what state a task is in (Kitsu/Zou), how the project is structured
(tik_manager4) — is **AGPL-3.0 or GPL-3.0**. The sixth independent confirmation of this KB's structural
law, now in the pipeline layer: *the closer the code gets to the decision, the harder the licence gets.*

### The simulation add-ons that artists actually use

| Platform | Repo | License | Stars / forks | Last push | Note |
|---|---|---|---|---|---|
| **FLIP Fluids** (Blender) | [rlguy/Blender-FLIP-Fluids](https://github.com/rlguy/Blender-FLIP-Fluids) | **GPL-3.0** | 1,996★ / 212f | 2026-11-10 | The best open liquid simulator usable by an artist rather than a programmer — and **GPL-3.0 on top of GPL-2.0 Blender**. Commercially sold as a paid add-on while the source remains GPL: a working business model worth studying, and a hard redistribution limit. |
| **FluidX3D** | [ProjectPhysX/FluidX3D](https://github.com/ProjectPhysX/FluidX3D) | `NOASSERTION` | 5,389★ / 481f | 2026-11-26 | Lattice-Boltzmann CFD, very fast, very active. ⚠️ Licence reported `NOASSERTION` and **not read in this pass** — verify before use; it is not on the safe list until someone reads the file. |
| **Mantaflow** (in Blender) | *bundled in `blender/blender`* | **GPL-2.0 via Blender** | — | — | Blender's built-in smoke/fire/liquid solver. `Mantaflow` had **0 hits** in this KB before this pass. It ships inside Blender, so it inherits Blender's terms — there is no separately licensed way to take it. |

## On-set & production-planning platforms — the customisable layer — added 2026-11-28 (pass 59)

Real systems that run a production office or a set, and that can carry AI on top. All `ls-remote`-verified.

| Platform | Repo | License | Stars / forks | Last push | What it runs, and where AI attaches |
|---|---|---|---|---|---|
| **Open Shot Designer** | https://github.com/koosoli/OpenShotDesigner | **GPL-3.0** (API reports `NOASSERTION`; `main/LICENSE` is the 35,809 B full GPL text) | 48★ / 9f | 2026-11-27 | **The most complete open on-set system found, and the only one with a continuity log.** Browser-based planning suite: lined script, floor plan, shot list, storyboard, equipment manifest, scheduling, call sheets, cast/crew, budget, locations, task board, logistics, rigging, power — plus an **on-set continuity log that exports as DaVinci Resolve clip metadata**. v1.5.1. That export is the one place in this plane where a set-floor record reaches post as structured data. ⚠️ **GPL-3.0: Globant can deploy and modify it, but a derivative distributed to a client inherits copyleft.** A separate fork, `mengpeiwen18-del/OpenShotDesigner`, exists per `ls-remote` but is not in the search index, so no figures are claimed for it. |
| **Open Gate** | https://github.com/opengateapp/opengate | **GPL-3.0** | 2★ / 1f | 2026-11-03 | Screenplay → breakdown → stripboard → calendar → call sheets, storyboards and mood boards in one synced project, with PDF generation for shooting schedules and call sheets. Created 2026-10-17; the name is a stated working title. **Early, but it is the only open tool covering the script-breakdown-to-stripboard path.** |
| **awesome-davinci-resolve** | https://github.com/Greenysmac/awesome-davinci-resolve | **CC0-1.0** | 436★ / 28f | 2026-09-07 | Not a platform — a curated index of Resolve plugins and tooling, community-curated by r/colorists and r/davinciresolve. **CC0 means the list itself is reusable as a data source**, which makes it the cheapest available map of what already exists before building anything for Resolve. |
| **film-tool-hub** | https://github.com/timmcglinchey/film-tool-hub | **none found** — 10 filenames × 2 branches | 0★ / 0f | 2026-11-27 | Printable script-supervisor pack: a take log pre-printed with the day's planned shots plus a per-scene continuity sheet (PR merged 2026-11-20). ⛔ **No licence → not buildable on.** Recorded for one reason: **in 2026 the state of the art for script supervision is still paper**, and this repo is evidence of it. |

### ⛔ What has no open vertical at all on this plane

- **No open DIT / offload platform.** The six offload tools in `repos/foundations.md` are single-purpose
  utilities, not systems: none manages a shoot's worth of cards, drives, report history or chain of
  custody across days. The commercial layer (Silverstack, ShotPut Pro, OffShoot, YoYotta) has no open
  counterpart, and that is the largest vertical-shaped hole in this plane.
- **No open camera-to-cloud platform.** C2C is now built into RED, Fujifilm, Panasonic and recent Canon
  cinema bodies†, and every destination for it is proprietary (Frame.io, Moxion). Searched directly: no
  open C2C ingest target exists.
- **No open dailies platform.** Colorfront Express Dailies and Resolve's own dailies path have no open
  equivalent; `offshoot-resolve-dit` builds a Resolve timeline but depends on Resolve Studio, a paid
  product, and on OffShoot Pro to do the copy.
- **The honest composite:** on this plane the realistic Globant posture is **AI and automation on top of a
  commercial offload floor**, not a replacement of it. The one agent that exists already assumes exactly
  that shape.

† = secondary source (vendor and trade guides, not price- or spec-verified this pass).

## Lighting, lookdev & rendering platforms — the customisable layer — added 2026-11-28 (pass 60)

Real, running systems on this plane that a studio can install and that an agentic layer can sit on top
of — the renderer equivalent of Odoo for ERP. All verified 2026-11-28.

| Platform | Repo / home | Licence | Stars | Last push | What you get, and what you can add AI to |
|---|---|---|---|---|---|
| **MoonRay** | [OpenMoonRay/openmoonray](https://github.com/OpenMoonRay/openmoonray) | **Apache-2.0** | 4,763★ / 322f | 2026-11-16 | A **production** path tracer with a Hydra delegate (`hdMoonRay`) and distributed rendering, proven on feature animation at DreamWorks. The only install-and-run production renderer on this plane that a client can own outright. Add AI at shader authoring and at sampling policy, not at the integrator. |
| **Blender + Cycles** | [blender/cycles](https://github.com/blender/cycles) | **Apache-2.0** (Cycles standalone) / **GPL-2.0+** (Blender app) | 686★ / 163f | 2026-11-16 | The whole DCC, free, with the renderer available **separately under Apache-2.0**. **The licence split is the usable fact: ship Cycles inside a proprietary service; ship Blender only as a separate GPL application.** Alpha support for rendering Gaussian splats is arriving in the commercial DCCs this cycle.† |
| **LuxCore** | [LuxCoreRender/LuxCore](https://github.com/LuxCoreRender/LuxCore) | **Apache-2.0** | 1,354★ / 178f | 2026-11-26 | A physically based GPU/CPU renderer with an active maintainer base — the realistic permissive alternative when MoonRay's scale is not needed. |
| **OSPRay / OpenVKL / Embree** | [RenderKit/ospray](https://github.com/RenderKit/ospray) | **Apache-2.0** | 1,107★ / 201f | 2026-10-14 | A rendering *service* for very large data (volumes, scientific, archviz at scale) rather than a DCC. The natural back end for a browser-delivered render API. |
| **xSTUDIO** | [AcademySoftwareFoundation/xstudio](https://github.com/AcademySoftwareFoundation/xstudio) | **Apache-2.0** | 784★ / 135f | 2026-11-20 | DNEG's review and playback application, now ASWF-governed — the **lookdev review** step. The highest-leverage place to put an agent on this plane, because it is where humans make the approve/reject decision that everything upstream is optimising for. |
| **Filament** | [google/filament](https://github.com/google/filament) | **Apache-2.0** | 20,807★ / 2,322f | 2026-11-25 | Real-time PBR for device and web delivery. Where a lookdev result has to be *shown* to a client interactively rather than rendered offline. |
| **OpenUSD + Hydra** | [PixarAnimationStudios/OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) | **TOST 1.0** — modified Apache-2.0, permissive | 7,683★ / 1,488f | 2026-11-25 | Not a renderer: **the socket**. One scene, many render delegates (`hdStorm`, `hdEmbree`, `hdMoonRay`, Arnold, Radeon ProRender). This is the integration point that makes the rest of the table interchangeable. |

**Seven real platforms. No placeholder rows.**

### The commercial incumbents, and what is honestly known about them

The paid tier of this plane is **Autodesk Arnold, Pixar RenderMan, SideFX Karma/Solaris, Maxon Redshift,
Chaos V-Ray/Vantage and Foundry Katana**. Trade reporting this cycle has Houdini 21 adding alpha Gaussian-splat
rendering in Karma XPU, Katana 9 adding `UsdSuperLayer` and an alpha Hydra 2 viewer, Chaos Vantage 3 adding
USD and MaterialX support with AI material generation, and Redshift 2026.3 shipping Hydra/USD updates.†

**None of these were price- or licence-verified this pass and no figures are quoted for them.** What *is*
verified and matters commercially: **Autodesk's Hydra delegate for Arnold is Apache-2.0 open source
(`Autodesk/arnold-usd`, 287★, pushed 2026-11-26) while the renderer it drives is proprietary.** That is the
shape of the whole paid tier — **the connector is open, the kernel is not** — and it is good news for an
engagement, because it means the integration work is on open ground even when the renderer is bought.

### The honest gap in this table

There is **no open source equivalent of Katana** — no permissive *lighting and look-development
application*, the tool a lighting TD actually spends the day in, with light rigs, looks, collections and
per-shot overrides as first-class objects. The plane has permissive **renderers** (MoonRay, LuxCore,
Cycles), a permissive **interchange** (MaterialX, OpenUSD), a permissive **review** tool (xSTUDIO) and
permissive **kernels** (Embree, OIDN) — and nothing permissive in the authoring seat between them.
Houdini Solaris and Katana own that seat commercially. **Searched and absent, recorded so a later pass
reads this as measured rather than unexamined.** It is also the clearest build-vs-buy opening on the
plane: the surrounding pieces are all Apache/BSD and already speak USD to each other.

† = secondary source (trade press, reached via search; not price- or spec-verified this pass).

---

## 📝 Pass 61 (2026-11-28) — language-quality platforms: what a studio can self-host between the CMS and the writer

> The CMS layer was covered in earlier passes (Superdesk, Wagtail, Ghost, Strapi). This section covers the
> **language-service layer that plugs into them** — deployable systems, not libraries. All rows verified
> 2026-11-28; licences read from file where the API was absent or partial.

| Plataforma | Repo | Licencia | Stars / forks | Last push | Por qué empezar aquí |
|---|---|---|---|---|---|
| **LanguageTool Server** | [languagetool-org/languagetool](https://github.com/languagetool-org/languagetool) (`languagetool-server` module, verified present in the tree) | **LGPL-2.1** (`COPYING.txt`, 26,432 B) | 15,314★ / 1,609f | **2026-11-28** | The self-hostable HTTP grammar service. **36 language modules.** Deploy as a separate process and the LGPL boundary is clean — see the pattern in `compose/patterns.md` |
| **Vale** | [vale-cli/vale](https://github.com/vale-cli/vale) | **MIT** | 6,445★ / 245f | **2026-11-27** | Single binary, no account, no service. The house-style enforcement platform: **the rules are the product, and they are yours** |
| **Vale in CI** | [vale-cli/vale-action](https://github.com/vale-cli/vale-action) | MIT | 259★ / 57f | **2026-11-21** | Turns house style into a required check on the content repo |
| **Vale in the editor** | [vale-cli/vale-ls](https://github.com/vale-cli/vale-ls) | MIT | 132★ / 15f | **2026-11-12** | LSP server: rules appear where the writing happens, not in a report after |
| **Microsoft style pack** | [vale-cli/Microsoft](https://github.com/vale-cli/Microsoft) | MIT | 114★ / 56f | **2026-11-23** | A complete, openly licensed published style guide — **use it as the structural template for a client house style** |
| **Google style pack** | [vale-cli/Google](https://github.com/vale-cli/Google) | MIT | 98★ / 25f | **2026-11-23** | The second reference implementation; differs from Microsoft's enough to show what a house-style delta looks like |
| **Red Hat deployment** | [redhat-documentation/vale-at-red-hat](https://github.com/redhat-documentation/vale-at-red-hat) | MIT | 56★ / 73f | **2026-11-27** | A worked **enterprise** Vale deployment, maintained. The fork ratio (73f / 56★ = **1.30**) says it is copied more than it is starred — the signature of something people actually run |
| **harper** | [Automattic/harper](https://github.com/Automattic/harper) | **Apache-2.0** | 18,015★ / 856f | **2026-11-28** | Grammar as a local service/LSP — no text leaves the building, which is what makes it sellable to a newsroom with source-protection duties |
| **Weblate** | [WeblateOrg/weblate](https://github.com/WeblateOrg/weblate) | **GPL-3.0** | 6,188★ / 1,391f | **2026-11-28** | Translation platform with **glossary/terminology management** — the only maintained open home for the client's controlled vocabulary. Copyleft: deploy it, do not embed it |
| **Translate Toolkit** | [translate/translate](https://github.com/translate/translate) | **GPL-3.0** | 989★ / 357f | **2026-11-28** | Format conversion and terminology checks between editorial and localisation |
| **LibreOffice dictionaries** | [LibreOffice/dictionaries](https://github.com/LibreOffice/dictionaries) | **`NONE` at root**; per-language (pt_BR = LGPL-3 + MPL) | 579★ / 327f | **2026-11-27** | The dictionary supply for every language a studio has to support |
| **textlint** | [textlint/textlint](https://github.com/textlint/textlint) | MIT | 3,223★ / 174f | **2026-11-28** | The plugin host for CJK and for any rule that needs a parser rather than a regex |

**Twelve verified platforms.** Nine pushed within eight days of this pass.

### The one open "media company house style" in existence, and it is abandoned

[ics-creative/textlint-rule-preset-icsmedia](https://github.com/ics-creative/textlint-rule-preset-icsmedia)
— **MIT, 22★ / 6f, last push 2023-03-15 (~45 months dormant)** — is the editorial rule set of ICS MEDIA, a
Japanese media publication, shipped as executable rules. It is the only example found this pass of a
**media organisation publishing its own house style as code**. The counterpart on the technology side is
maintained by three companies and pushed last week.

**That asymmetry is the vertical-platform finding of this pass:** every piece of the copy desk a studio
needs is open, self-hostable and alive — the engines, the CI harness, the editor integration, the
terminology store — and the one artefact that would make it a *newsroom* copy desk rather than a
documentation copy desk, the house style itself, is either paywalled (AP, Chicago†) or a dormant 22-star
repository. **The platform layer is finished; the content layer is the engagement.**

### Searched and absent on the platform layer

No open **house-style compiler** exists — nothing that reads a style manual and emits Vale or LanguageTool
rules. `terminology checker glossary` returns **3 repos, 0★, 0★, 0★**, and `copy desk editorial` returns
**3 repos, all 0★**. Weblate's glossary is the closest maintained thing and it is a translation tool, not
an editorial one. Recorded as measured, not unexamined.

† = secondary source (trade press, publisher rate card) reached via search; `www.chicagomanualofstyle.org`
is outside this session's allowed network domains (DNS refusal, not a 404), so pricing is a lead.


---

## Pass 62 (2026-11-28) — real platforms on the reader-facing page-experience plane

Platforms that a publisher actually runs, customisable with AI on top, on the plane between the CMS and the
reader. The KB already holds the CMS tier (Strapi, Ghost, Directus, PeerTube, MediaCMS). **This is the tier
below it, which was absent.** Verified 2026-11-28.

### Publishing platforms a newsroom can run and own

| Platform | Repo | Licencia | Stars | Last push | Fit for a media engagement |
|---|---|---|---|---|---|
| Hugo | https://github.com/gohugoio/hugo | Apache-2.0 | 90,577★ / 8,576f | 2026-11-27 | **Best fit for a large archive.** Rebuilds a 200k-article site in minutes; Apache-2.0; single Go binary, so the client's ops burden is near zero |
| Astro | https://github.com/withastro/astro | **MIT** (read from file) | 64,271★ / 3,940f | 2026-11-28 | **Best fit for a new build.** Ships zero JavaScript by default — the islands model matches an article page, whose job is to be read, not to be an app |
| Next.js | https://github.com/vercel/next.js | MIT | 143,742★ / 32,656f | 2026-11-28 | The default where the client wants app-like features and has a React team. The perf budget must be defended deliberately here, not inherited |
| Eleventy | https://github.com/11ty/eleventy | **MIT** (read from file) | ~20.1k★ / 595f | active | The newsroom microsite and data-project workhorse: election trackers, interactive investigations, one-off landing pages |
| Jekyll | https://github.com/jekyll/jekyll | MIT | 51,799★ / 10,302f | 2026-10-13 | Lowest-risk option for a small newsroom with no JavaScript team |
| Nuxt | https://github.com/nuxt/nuxt | MIT | 61,119★ / 5,836f | 2026-11-27 | The Vue-side equivalent of Next.js |

### Production front-ends published by actual broadcasters and newspapers

Not templates — **the running code of major news sites, openly licensed.** There is no equivalent of this
anywhere else in the media stack, and it is the most under-used asset on this plane.

| Platform | Repo | Licencia | Stars | Last push | What it gives an engagement |
|---|---|---|---|---|---|
| BBC Simorgh | https://github.com/bbc/simorgh | **Apache-2.0** (`master/LICENSE`) | 1,720★ / 282f | 2026-11-28 | A React news front-end proven in **40+ languages on low-end devices over poor networks**, including RTL scripts. The reference design for any non-Western-European audience |
| Guardian dotcom-rendering | https://github.com/guardian/dotcom-rendering | Apache-2.0 | 277★ / 37f | 2026-11-27 | The live rendering layer of theguardian.com, including how a reader-revenue publisher structures article rendering and ad slots |
| Guardian frontend | https://github.com/guardian/frontend | **Apache-2.0** (read from file) | 5,896★ / 571f | 2026-11-27 | A decade of real publisher performance and ad-layout decisions, in public, still pushed daily |

**Why this matters commercially:** a client asking "how should our article page be built" can be answered
with two production systems serving hundreds of millions of readers, under Apache-2.0, rather than with a
vendor deck. **277 stars on `dotcom-rendering`** against that level of consequence is the most inverted
stars-to-importance ratio recorded in this KB.

### Self-hosted measurement, as an alternative to a monitoring contract

| Platform | Repo | Licencia | Stars | Last push | Replaces |
|---|---|---|---|---|---|
| sitespeed.io | https://github.com/sitespeedio/sitespeed.io | MIT | 5,056★ / 633f | 2026-11-26 | A commercial synthetic-monitoring subscription. MIT, self-hosted, dashboards included |
| Lighthouse CI (+ server) | https://github.com/GoogleChrome/lighthouse-ci | Apache-2.0 | 7,166★ / 735f | 2026-11-17 | The "performance regression caught in review" workflow, with its own history server |
| Grafana Faro | https://github.com/grafana/faro-web-sdk | Apache-2.0 | 1,154★ / 140f | 2026-11-27 | A separate RUM vendor, where the client already runs Grafana |
| boomerang | https://github.com/akamai/boomerang | **BSD-3-Clause** (`LICENSE.txt`) | ~1.9k★ / 290f | active | A hosted RUM beacon. Yahoo!→SOASTA→Akamai lineage; genuinely BSD despite the vendor ownership |
| Unlighthouse | https://github.com/harlan-zw/unlighthouse | MIT | 4,969★ / 184f | 2026-11-24 | Per-URL auditing, for sites with more than a handful of templates |

**And the one that is not an option:** `catchpoint/WebPageTest` is **PolyForm Shield 1.0.0** — a
*non-compete* source-available licence, plus **14 months without a push** (2025-09-19). Fine for internal
use and client delivery; **not** a base for a Globant performance product. Read `LICENSE.md`; the GitHub
API reports only `NOASSERTION`.

### Consent management — a required, render-blocking dependency

In EMEA a CMP is not optional, and it loads before the content. Open options, all verified:

| Platform | Repo | Licencia | Stars | Last push | Note |
|---|---|---|---|---|---|
| CookieConsent | https://github.com/orestbida/cookieconsent | MIT | 5,785★ / 506f | 2026-11-22 | The strongest open option: MIT, actively pushed, no SaaS dependency |
| tarteaucitron.js | https://github.com/AmauriC/tarteaucitron.js | MIT | 1,060★ / 374f | 2026-11-27 | Built around CNIL expectations — the most regulator-shaped of the four |
| Klaro | https://github.com/kiprotect/klaro | **BSD-3-Clause** (read from file) | 1,526★ | 2025-03-27 | **20 months stale.** Deployable, not maintainable |
| iabtcf-es | https://github.com/InteractiveAdvertisingBureau/iabtcf-es | Apache-2.0 | 156★ / 101f | 2026-11-03 | The official TCF consent-string codec. **156 stars** for the library the entire European programmatic market depends on — the same "the standard has no installed base" shape recorded for ISCC in pass 5 |

**Informed gap, stated explicitly:** there is **no independent 2026 CMP latency benchmark.** Vendors claim
12–50 ms; third-party reviews report 150–300 ms for named products†; nobody neutral has measured them
comparably. **Do not quote a CMP latency figure to a client.** Measure it on their pages with
`sitespeed.io`, before and after, and treat the result as the only number that exists.


---

## Recorded-music platforms — distribution, label back office & catalogue custody — added 2026-11-28 (pass 63)

Real, installable systems for the recording side of the music business. All verified 2026-11-28 (existence
by `git ls-remote`, licence by raw channel across nine filenames with shallow-clone fallback, stars from the
repository page — **the GitHub REST API returns HTTP 403 for non-session repos in this environment**).

| Platform | Repo | Licence (verified) | Stars | Stack | What it replaces |
|---|---|---|---|---|---|
| **Stardust Distro** | https://github.com/daddykev/stardust-distro | **MIT** (`LICENSE`, 1073 B) | 15 | Node / npm-installable | The distributor's sending side: catalogue → DDEX ERN → DSP delivery. The open analogue of a DistroKid/CD Baby back end. |
| **Stardust DSP** | https://github.com/daddykev/stardust-dsp | **MIT** (`LICENSE`, 1073 B) | 7 | Node / npm-installable | The *receiving* side: ingests ERN deliveries into a searchable catalogue with a streaming front end. Rare and valuable — **both ends of the same handshake under the same licence**, so a delivery can be tested end to end without a DSP partner. |
| **DDEX Workbench** | https://github.com/daddykev/ddex-workbench | **MIT** (`LICENSE`, 1065 B) | 20 | Web UI + API | ERN 3.8.2 / 4.2 / 4.3 validation as a service. The conformance gate before delivery. |
| **Label Royalties** | https://github.com/wrklst/indie-label-royalty-management | **MIT** (`LICENSE`, 1085 B) | 4 | Laravel + React, self-hosted | The independent label's back office: per-payee percentage splits, accounting periods, **payouts capped at what is payable**. In production at an independent Berlin label. **The only properly licensed, production-used royalty system found on this plane.** |
| **Django Music Publisher** | https://github.com/matijakolaric-com/django-music-publisher | **MIT** (`LICENSE` 1077 B + `LICENSE.rst` 1119 B) | 98 | Django | Music **publishing** admin: metadata, batch CWR work registration, royalty processing. **Publishing side (pass 43's plane), not the recording side** — listed here only because engagements routinely need both and the two are constantly conflated. |
| **beets** | https://github.com/beetbox/beets | **MIT** (`LICENSE`, 1080 B) | 16,000 | Python + plugins | Catalogue custody and identifier matching over a master inventory. The spine to build on. |
| **MusicBrainz Picard** | https://github.com/metabrainz/picard | **GPL-2.0** (`COPYING.txt`, 17,984 B) | 5,400 | Qt desktop | Tagging against the MusicBrainz database. **Copyleft — run it, don't embed it.** |

### The gap in this table, stated so it does not read as coverage

There is **no open platform for DDEX MEAD or PIE** — the descriptive/party enrichment standards. Not a weak
one; none. The only artefact is an *issue* ([`labelkit#226`](https://github.com/epsilon-records/labelkit/issues/226))
on a repo verified at **0★, no licence, no description**. That matters commercially because **Spotify's
AI-credits disclosure beta carries its AI declarations in MEAD fields†** and the EU AI Act's
machine-readable-marking deadline for pre-existing systems is **2026-12-02†**. A label that must declare AI
involvement has a regulatory obligation, a DSP that reads MEAD, and **nothing open to write it with**.

**Also absent, and worth naming:** no open platform exists for neighbouring-rights registration or
reconciliation against SoundExchange (US) or PPL (UK). The collecting bodies match on **ISRC**†, and a
recording distributed under one ISRC but registered at the body under another creates a parallel-entry
problem that stalls payment†. That reconciliation is a real, well-bounded build with no incumbent open tool.

### Buy-versus-build read for an engagement

Adopt-and-configure: **beets** (catalogue), **ddex-workbench** (validation), **stardust-distro/dsp**
(delivery, both ends). Read-then-write: **wrklst** for the payable-cap logic, which is the hard part of
royalty accounting and is already solved there. Greenfield: **MEAD/PIE writing** and **neighbouring-rights
reconciliation**. Price those last two as new build, not integration — that is the single most common
mis-scope on this plane.

† = secondary source (trade press, vendor or practitioner blog), reached via search only and not verified
against the primary source from this session.

## Claim-verification platforms — the fact-checking desk a studio can self-host — added 2026-11-29 (pass 64)

Real, customisable systems on the post-publication claim-verification plane, in the sense this file uses the
word (Odoo for ERP, OpenMRS for healthcare, Moodle for education): **something a client can stand up,
configure and put AI on top of** — not a library.

### 1. Meedan Check — **the Odoo of this plane**

**Stack:** [meedan/check](https://github.com/meedan/check) (131★, dev environment) +
[check-api](https://github.com/meedan/check-api) (21★) + [check-web](https://github.com/meedan/check-web)
(26★) + [pender](https://github.com/meedan/pender) (10★, URL archiving) +
[alegre](https://github.com/meedan/alegre) (15★, similarity/claim matching) +
[presto](https://github.com/meedan/presto) (1★, model serving) +
[fetch](https://github.com/meedan/fetch) (1★, ClaimReview emission).
**Licence: MIT on all seven**, each `LICENSE`/`LICENSE.txt` read by bytes 2026-11-29.
**Six of the seven pushed 2026-11-27**; `check` pushed 2026-09-23.

A collaborative media-annotation platform: tiplines in, claims clustered by similarity, verdicts written by
humans in a workflow, sources archived so the verdict outlives the page, output emitted as schema.org
ClaimReview. **This is the only complete, permissive, actively-maintained vertical platform on this plane
in any region**, and it is the correct starting point for any verification-desk engagement.

*Where AI goes on top:* `alegre` is already the claim-matching seam, and `presto` is already the
model-serving seam — so an LLM triage stage (rank incoming claims by checkworthiness, draft the evidence
summary, never the verdict) drops in without forking the platform. Keep the verdict human: that boundary is
what the plane's own institutions sell.

### 2. The Tattle stack — the APAC platform, and a licence decision

**Stack:** [tattle-made/feluda](https://github.com/tattle-made/feluda) (**GPL-3.0**, 97★, pushed
2026-10-19) + [tattle-made/Uli](https://github.com/tattle-made/Uli) (**GPL-3.0**, 58★, pushed 2026-11-17).
`kosh-v2` (3★) **has no `LICENSE` file on `main`, `master` or `develop`** — verified 404 this pass; treat
the archive component as unavailable.

Multi-lingual, multi-modal content analysis built for Indian-language media, plus datasets. Genuinely
active. **Copyleft, which is the whole point of mentioning it here**: see pattern 164 in
`compose/patterns.md` for the API-boundary deployment that keeps GPL-3.0 out of a client's product.

### 3. InVID-WeVerify verification plugin — the desk tool, not the platform

[AFP-Medialab/verification-plugin](https://github.com/AFP-Medialab/verification-plugin) — **MIT** (c. 2024
AFP Medialab, read by bytes), 54★ / 3f, pushed **2026-11-27**, with
[InVID-Translations](https://github.com/AFP-Medialab/InVID-Translations) (MIT) pushed 2026-11-24.

A browser extension, not a server platform — a "Swiss army knife" of video/image verification tools
(keyframes, reverse search, magnifier, metadata, geolocation) for journalists, fact-checkers and
human-rights defenders. **EMEA (AFP, France).** Deploy it alongside Check rather than instead of it: Check
holds the record, the plugin is what the verifier's hands actually use.

### 4. The regulator-facing pair (EMEA) — ingest the obligation without taking the copyleft

- [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database)
  — **GPL-2.0**, 55★, pushed 2026-11-27. The Commission's own Statement-of-Reasons database.
- [transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader)
  — **Apache-2.0** (read by bytes), 1★, pushed 2026-09-14. **New to this KB this pass.**

The pairing is the useful part: the authoritative dataset is published by a public body under GPL-2.0, and
the permissive tool that ingests it is published by a third party. A client ingesting regulator data should
depend on the Apache-2.0 downloader, not vendor the GPL-2.0 application.

### 5. What is **not** here, stated explicitly

- **LATAM has no platform on this plane.** The region's only ClaimReview-specific project,
  [chequeado/claim-review-plugin](https://github.com/chequeado/claim-review-plugin), is a WordPress plugin
  with **0★, no `LICENSE` file on `main`/`master`/`trunk` (all three 404 this pass), last pushed
  2025-01-27**. Its sibling automation project has been **renamed by its own maintainer** to
  [chequeado/chequeabot-legacy](https://github.com/chequeado/chequeabot-legacy) (MIT, 15★, last push
  2025-05-27) — the word *legacy* is Chequeado's, not ours.
- **Two of this plane's major institutional networks publish no code at all.** `org:efcsn` returns HTTP
  422 *"the listed users and repositories cannot be searched either because the resources do not exist…"*
  (the European Fact-Checking Standards Network has no GitHub organisation) and `org:AfricaCheck` returns
  **zero repositories**. For a plane whose product is institutional trust, the institutions are not the
  code publishers — Meedan, AFP and Full Fact are.
- **No open-source consumer of ClaimReview was located in any region.** Searched `claimreview`,
  `fact check tools api`, `MediaReview`. An informed gap, not an absence of search.

## Preservation & archive-storage platforms — what to customise, and what is closed — added 2026-11-29 (pass 65)

The pattern this KB looks for in a vertical platform (an Odoo, an OpenMRS, a Moodle: a real system a client
already runs, which AI can be layered onto) **exists on this plane, but it stops at ingest.** Every open
platform below manages *accession, description and access*. **None of them manages the storage tier beneath
itself, and none provides custody proof over time** — which is why the commercial table that follows is not
competition to displace but integration surface to plan around.

### Open platforms you can deploy and extend

| Platform | Repo | Licence (read as bytes) | Weight | What it actually gives a media archive | Boundary |
|---|---|---|---|---|---|
| **Archivematica** | [artefactual/archivematica](https://github.com/artefactual/archivematica) | **AGPL-3.0** (34,519 B) | 529★, pushed 2026-11-28 | OAIS-conformant SIP→AIP pipeline: format identification, normalisation, PREMIS metadata, **fixity at ingest**. The field's default. | **AGPL — operate for the client, never embed.** Fixity *at ingest* is not custody *over time*: that is the gap Pattern 166 fills. |
| **AtoM** | [artefactual/atom](https://github.com/artefactual/atom) | **AGPL-3.0** (34,519 B) | 309★, pushed 2026-11-25 | Standards-based archival description and public access (ISAD(G), ISAAR). The access face of the above. | AGPL — same boundary. |
| **Fedora** | [fcrepo/fcrepo](https://github.com/fcrepo/fcrepo) | **Apache-2.0** (10,836 B) | 255★, pushed 2026-11-27 | Durable repository core, **with an `fcrepo-persistence-ocfl` module** — OCFL-backed persistence under a permissive licence. | ✅ **The cleanest licence/architecture pairing in this tier.** Apache-2.0 means it can sit inside a Globant deliverable. |
| **Invenio** | [inveniosoftware/invenio](https://github.com/inveniosoftware/invenio) | **MIT** (1,068 B) | 663★, pushed 2026-06-29 | Repository framework (the InvenioRDM lineage), modular, MIT throughout. | ✅ **The only MIT platform here** — the one that can be productised rather than hosted. New to this KB. |
| **iRODS** | [irods/irods](https://github.com/irods/irods) | **BSD-3-Clause** (1,615 B) | 487★, pushed 2026-11-10 | Data virtualisation across heterogeneous storage under one namespace, metadata catalogue, and an **event-driven rule engine**. | ✅ The rule engine is the reason to pick it: **policy-driven tiering and scheduled fixity without writing an orchestrator.** New to this KB. |
| **Islandora** | [Islandora/islandora](https://github.com/Islandora/islandora) | **GPL** (18,092 B) | — | Drupal-based repository front end; large cultural-heritage install base. | GPL — operate. |
| **CLAMS appliance** | [clamsproject/clams-python](https://github.com/clamsproject/clams-python) | **Apache-2.0** (11,374 B) | 6★, pushed 2026-11-09 | The AI layer **built for AV collections**: ASR, on-screen text, scene detection and captioning as swappable apps emitting MMIF. | ✅ permissive, but **the appliance currently supports only locally mounted folders**† — plan the storage mount, not an S3 URL. |

### The commercial tier — name it so nobody proposes forking it

The storage-management layer a broadcast archive actually buys is **entirely proprietary**. Searches for an
open project combining S3 intake, LTFS tape and policy tiering at petabyte scale returned **no such
project**; the pieces exist separately (see `repos/foundations.md` pass 65) and the integration is the
product being sold.

| Product | What it does | Why it matters to a Globant engagement |
|---|---|---|
| **Archiware P5 Archive** | Archives objects arriving over an **S3 interface** onto LTO/LTFS, managing tapes, drives and libraries† | The reference shape of the integration. If a client runs it, the AI layer goes *beside* it, reading the catalogue. |
| **SFS Media SF-Archive V3** | Tiers content across LTO, disk, object and public cloud on customer-defined rules, and **acts as an S3 endpoint so a MAM writes to the archive directly**† | The "MAM writes to S3, software decides the tier" pattern. Build against its S3 face. |
| **Atempo Miria** | Petabyte-to-exabyte media archive movement using **LTFS, TAR and S3-compatible** formats† | Open *formats* under a closed mover — which is the escape hatch: the tapes stay readable. |
| **IBM Spectrum Archive** | LTFS-based tiering of cold data from Spectrum Scale to tape† | Enterprise path for clients already on IBM storage. |
| **Spectra Logic / Sony Optical Disc Archive** | Tape libraries; optical archive media† | Hardware tier. ODA is a *format* commitment — check end-of-life before designing around it. |

**The one durable rule for this tier:** insist on an **open container format on the medium** — LTFS or TAR on
tape, plain objects with BagIt or OCFL layout on disk. Every product above can write one. A client whose
archive is in a vendor's proprietary container has bought a migration project they do not know about yet;
a client whose archive is LTFS + BagIt can change vendors with `rclone` (MIT) and the LTFS reference
implementation (BSD-3-Clause).

### Repository certification — real, demanded, and with no tooling at all

A three-tier trust framework exists and clients in cultural-heritage and public-media procurement are asked
for it, yet **no open-source tooling for any tier was located**:

| Tier | Scheme | Shape | Cost / cycle |
|---|---|---|---|
| Entry | **CoreTrustSeal** | Self-assessment with peer review | **€3,000** administrative fee; ~3-year renewal cycle† |
| Middle | **nestor seal (DIN 31644)** | External audit, EMEA-anchored | — |
| Top | **ISO 16363** | Full external audit by a certified body | ~4-year cycle per older sources† |

A 2026 *Data Science Journal* comparative study finds the three share foundational preservation requirements
and values while differing in implementation detail.† **The gap is the deliverable:** mapping a client's
actual storage, manifests and fixity records onto a CoreTrustSeal self-assessment is consulting work with a
fixed, published price point on the other side of it — and nobody has automated the evidence collection.

† = secondary source, search-surfaced only; `lto.org`, `ndsa.org`, `dpconline.org`, `ocfl.io` and
`eur-lex.europa.eu` all fail DNS under this session's egress policy.

## Sign-language access platforms — what a broadcaster can self-host, and what must be bought — added 2026-11-29 (pass 66)

This plane has **no Odoo**. There is no open platform that takes a programme in and returns a signed
version with workflow, review and delivery attached. What exists is a set of **components** (recorded in
`repos/foundations.md` for this pass) plus three delivery surfaces. Stated plainly so no proposal implies
a platform that does not exist.

### The one platform-grade, permissive, deployable thing

| Platform | License | Repo | Last push | What it does, and why it is the anchor |
|---|---|---|---|---|
| **Able Player** | **MIT** *(verified by reading `LICENSE` bytes 2026-11-29 — the GitHub API reports `NOASSERTION` for this repo)* | [ableplayer/ableplayer](https://github.com/ableplayer/ableplayer) | 2026-11-25 | The accessible HTML5 player, and **the only production-grade component in this KB that natively carries a sign-language track** — a second synchronised video player alongside the main one, plus audio description via a described `<source>` or a WebVTT `descriptions` track. 837★, pushed four days ago. Already recorded by pass 3 for the EAA player-UI duty; recorded again here because it is the **delivery end of the entire pass-66 pipeline**. MIT, so it embeds directly in client code. |

**The architectural consequence:** Able Player expects a **signed video track**. Everything upstream in
this plane exists to produce that file. So the integration question on any engagement is never "can we
play signing" (solved, MIT, 837★) but "who produces the track, and under what licence" — which is where
the `pose-to-video` NonCommercial gate decides the whole shape of the proposal.

### Authoring and notation surfaces — self-hostable, tiny, MIT

| Platform | License | Repo | Last push | Note |
|---|---|---|---|---|
| **SignMaker** | **MIT** | [sutton-signwriting/signmaker](https://github.com/sutton-signwriting/signmaker) | 2026-10-26 | Browser tool to create and edit signs in FSW/SWU. The closest thing to a **CMS field editor** for signed content. 8★. |
| **SignWriting web components** | **MIT** | [sutton-signwriting/sgnw-components](https://github.com/sutton-signwriting/sgnw-components) | 2026-07-04 | Drop-in custom elements — the realistic route to putting signed text into an existing publishing stack (pass 62's PHP/JS world) without rebuilding it. 7★. |
| **SignWriting word processor** | **MIT** | [sign-language-processing/signwriting-word-processor](https://github.com/sign-language-processing/signwriting-word-processor) | 2026-05-10 | "Google Docs but for SignWriting." 3★. A prototype, not a product — say so in a proposal. |
| **Sign Puddle (local viewer)** | NONE *(no licence)* | [sutton-signwriting/signpuddle-local](https://github.com/sutton-signwriting/signpuddle-local) | 2025-06-28 | Read-only local viewer for Sign Puddle dictionary data. Sign Puddle is the field's long-standing dictionary corpus; **this viewer carries no licence**, so treat as reference only. |

### ⛔ The commercial surfaces — not self-hostable, and the client may already be talking to them

| Vendor / product | Status | What to know |
|---|---|---|
| **"Rylo Translate" / sign.mt** ([sign/translate](https://github.com/sign/translate), 801★) | **Source-available, not open source.** CC-BY-NC-SA-4.0 free tier (individuals, non-profits, education); **separate paid commercial licence** for for-profit entities. © Nagish Inc. | The most visible sign-language translation product with public source. For a Globant client engagement this is a **licence to negotiate**, and the same company owns the four CC-BY-NC repos that gate the open pipeline's render step. One counterparty controls both the product and the bottleneck. |
| **G&L (Globalization & Localization)** | Commercial | At **IBC2026**, CEO Alexander Leschinsky presented AI-powered sign language for live and on-demand streaming — i.e. the mandate-driven commercial offer now exists in the broadcast market. Leschinsky also warned publicly that pulling this work toward AI risks **drawing scarce human interpreters away from interactive legal and medical settings**. Useful in a proposal: the vendor itself frames the constraint. |
| **Lenovo + CESAR (Brazil)** | Commercial / R&D | Libras-to-text-and-voice translation built with the CESAR innovation centre in Recife, trained on **thousands of hours of anonymised video contributed by deaf Libras users**. Lenovo's team states the tool is intended to bridge communication gaps, **not to replace people learning Libras**. The reference deployment to cite for LATAM. |

### 🔍 Verified negatives — searched for, and genuinely absent

Recorded because an informed gap is information and silence is not:

- **No open VLibras.** Brazil's VLibras is the state-backed Libras service most often named in LATAM
  accessibility conversations. A GitHub `search/repositories` query for `vlibras` in name/description on
  2026-11-29 returned **no repository of that name at all**. Whatever is deployable there is not reachable
  as an open repo.
- **No signing-workflow platform.** No equivalent of Superdesk (pass 11) or Moodle for commissioning,
  reviewing, versioning and delivering signed content. Review is the real operational cost on this plane —
  a signed track has to be checked by a Deaf reviewer — and **no open tool models that review step**.
- **No permissive renderer.** Stated again here because it is a platform-level absence, not a library gap:
  the only maintained pose→photorealistic-video path in the plane is NonCommercial.
- **The notation toolchain tops out at 8★.** This is a components story with maintainer-concentration
  risk, and should be quoted as integration work against small upstreams, never as "adopt a platform."

## The national joint-industry measurement programmes — the real running systems on the Halo stack (pass 67, 2026-11-30)

This is the Odoo-equivalent question for the measurement plane: **what is already running that a studio
can add an agentic layer to?** The answer is not a product — it is **two national joint-industry
programmes built on the same Apache-2.0 code**, plus one hybrid framework and one governance process.

| Programme | Market | Region | Built on | Status measured 2026-11-30 | What is customisable |
|---|---|---|---|---|---|
| **Origin** (ISBA) | United Kingdom | EMEA | WFA Halo framework + Blueprint for Cross-Media Measurement | **The first market to implement Halo.** Moved to "expanded availability" after beta covering **linear TV, online video and online display**; a further pilot tested adding **direct mail**. Funded by **69 stakeholders: 45 brand owners, the top six agency holding groups, and Google, Meta, Amazon and TikTok**. Coverage reported at **~70% of UK adspend**. | Reporting, planning and activation on top of the Halo Reporting API. The measurement methodology itself is governed by the JIC, not by a vendor. |
| **Aquila** (ANA LLC) | United States | North America | WFA Halo framework (the **US implementation**, second market after Origin) | Aims at **deduplicated reach and frequency across all digital and broadcast media**. Reported expanding beyond linear, CTV and online video toward "any and all other media formats"; partnered with **Samba TV** for streaming video. One source projected large-client adoption roughly doubling to ~70 within a year. ⚠️ **A confirmed launch date was not located and reported dates are inconsistent — treat timelines as approximate.** | Same shape as Origin: the agentic and reporting layer is open to build on; the currency is not yours to define. |
| **CIM ONE** (UBA) | Belgium | EMEA | CIM's own hybrid framework (**not** stated to be Halo) | In development: combines previously separate studies, panels and data sources into **one hybrid system**. | Recorded as the comparison case — a national hybrid that is *not* a Halo instantiation. Do not assume Halo where a market built its own. |
| **ISA cross-media measurement** | India | APAC | Halo framework, with **Origin and Aquila as explicit reference points** | The Indian Society of Advertisers has worked the problem for **~3 years through a dedicated sub-committee** and is working with industry partners toward a system; plans to widen the stakeholder group. **Governance exists; no code located in the WFA org for this market.** | Earliest-stage of the three Halo markets — the point at which a studio can shape the implementation rather than report on it. |

**The shared substrate under the two live programmes, and it is not open:** both Origin and Aquila are
reported to run on a **Kantar Media consumer panel** with **Accenture providing the technology layer**,
over **the same WFA open-source code**. So the stack is: open methodology and open code, **commercial
panel**, **commercial systems integrator**. A proposal that implies the open licence removes the panel
or the SI is wrong.

🔴 **The repos name the markets, and only two markets have code.** The WFA org contains
`us-pilot-event-templates`, `us-pilot-synthetic-data-gen`, `uk-pilot-event-templates` and
`uk-pilot-synthetic-data-gen` — **the US and UK programmes have published event templates and synthetic
data generators; no other market has.** `local-market-configuration` (pushed **2026-11-26**, four days
before this pass) is the mechanism by which a new market instantiates the framework, and its existence
is the clearest signal the plane is expanding market by market.

### ⛔ What has no open vertical at all on this plane

- **No open currency and no certified rating.** The WFA states explicitly that Halo is **not a finished
  measurement tool** and **does not define a single standardised currency**. This KB's standing refusal
  holds.
- **No LATAM programme located.** See `intel/market.md` — stated there as a measured gap with the
  searches named.
- **No open panel.** Every live programme buys the panel. There is no open-source equivalent, and the
  cardinality and virtual-people repos are methods for *combining* panel and census data, not
  replacements for the panel.

## The open NLE layer — what a post house can actually self-host and customise — added 2026-12-01 (pass 68)

The edit bay's equivalent of "Odoo for ERP" is the **non-linear editor**, and unlike most planes in this
KB there are five of them that are real, mature and in daily production use. **All five are copyleft.**
Licences below were read by bytes, not taken from the API.

| Platform | Repo | License | Stars / forks | Last push | Customisation verdict |
|---|---|---|---|---|---|
| **Shotcut** | [mltframework/shotcut](https://github.com/mltframework/shotcut) | **GPL-3.0** (35,147 B read) | 15,843★ / 1,594f | 2026-12-01 | The most-adopted open NLE. Qt, cross-platform. Fork it and your product is GPL-3.0. Use as **reference and test target**. |
| **Kdenlive** | [KDE/kdenlive](https://github.com/KDE/kdenlive) | **GPL-3.0** (34,670 B read) | 6,226★ / 598f | 2026-11-30 | KDE-backed, the most featureful; proxy workflows, multicam. Same copyleft constraint. Strongest **institutional backing** of the five. |
| **OpenShot** | [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) | `NOASSERTION` → **GPL-3.0** (`COPYING`, 33,310 B read) | 6,863★ / 865f | 2026-11-29 | Simpler, well-documented, Python-scriptable UI layer. API's `NOASSERTION` is a false negative. |
| **Flowblade** | [jliljebl/flowblade](https://github.com/jliljebl/flowblade) | **GPL-3.0** | 3,112★ / 208f | 2026-11-30 | Linux-only, film-style trimming. Also MLT-based. |
| **Blender (VSE)** | [blender/blender](https://github.com/blender/blender) | `NOASSERTION` → **GPL** | 22,847★ / 3,745f | 2026-12-01 | The Video Sequence Editor inside Blender. ⚠️ **OTIO import/export is still open WIP PRs** from GSoC 2026 — do not plan on it as shipped. |
| ⛔ **Olive** | [olive-editor/olive](https://github.com/olive-editor/olive) | GPL-3.0 | 9,169★ / 623f | **2024-12-05** | **Do not start here.** 9,169★ and **~24 months dormant**. It is the one most often recommended in roundups as "the modern open NLE". |
| ⛔ **Cinelerra-GG** | [cinelerra-gg/cinelerra-gg](https://github.com/cinelerra-gg/cinelerra-gg) | **NONE** | 18★ / 1f | **2021-12-23** | Dead 5 years and never carried a licence file. |

### The recommendation, and it is the inverse of this file's usual advice

On most planes this file says *start from the vertical platform and add an agentic layer on top*. **Here,
do not fork the vertical platform.** The reason is purely licensing:

- **Every open NLE application is GPL-3.0** (or plain GPL for Blender). Forking one makes the delivered
  product copyleft — unacceptable for most Globant engagements, and unnecessary.
- **The engine beneath Shotcut, Kdenlive and Flowblade is [mltframework/mlt](https://github.com/mltframework/mlt),
  and it is LGPL-2.1** (COPYING, 26,521 B read). LGPL permits **linking** from proprietary code. That is
  the one industrialisable entry point into this layer.
- So: **link MLT, drive the NLEs, fork neither.** Automation is delivered as a service that reads and
  writes editorial interchange (`.otio`, CMX3600 EDL, AAF) and renders through MLT or FFmpeg — not as a
  patched editor binary.
- ⚠️ **FFmpeg's licence is a build-time choice**, not a fixed fact: an LGPL-2.1+ build is linkable, a
  `--enable-gpl` build is not. Pin and document the configure flags, or the compliance position is
  undefined.

### What must still be bought

- **The professional NLEs themselves.** Avid Media Composer, Adobe Premiere Pro and DaVinci Resolve are
  proprietary, and they are where finishing actually happens. No open NLE substitutes for them in a
  broadcast or feature finishing chain, and nothing in this pass suggests otherwise.
- ⛔ **A trap specific to this layer's search results:** the top GitHub hit for `avid media composer` is
  [BoundaryLouseDisplay/avid-media-composer-enterprise](https://github.com/BoundaryLouseDisplay/avid-media-composer-enterprise)
  — 429★, **0 forks**, **no licence**, description a download pitch. It is not an Avid project and not
  software to evaluate. Any reference architecture naming it is compromised.
- **No open conform/reconform system exists.** `conform automation broadcast` = **0** repos;
  `change list conform editorial` = **0**; the only conform toolkit on Earth is
  [hug0-l/conformkit](https://github.com/hug0-l/conformkit) (MIT, **1★**, alpha). This is a build, not a buy
  — and not a fork either, because there is nothing to fork.

## The royalty-integrity layer — what can be self-hosted, and what must be bought — added 2026-12-01 (pass 69)

The plane: artificial streaming, stream manipulation and royalty leakage. This is the **thinnest vertical
tier this KB has recorded**, and the reason is structural rather than accidental — see `intel/trends.md`.

### The one running, self-hostable, permissive thing

| Platform | Repo | Licence — byte-read | ★ | Last push | What it is |
|---|---|---|---|---|---|
| DDEX Workbench | [daddykev/ddex-workbench](https://github.com/daddykev/ddex-workbench) | MIT — 1,065 B / `01efc14b4701` | 20★ | 2026-11-21 | A deployable validation **service** with web UI and API for ERN 3.8.x / 4.2 / 4.3 — not a library |

### Self-hostable, but copyleft — run it, query it, do not vendor it

| Platform | Repo | Licence — byte-read | ★ | Last push | Constraint |
|---|---|---|---|---|---|
| MusicBrainz Server | [metabrainz/musicbrainz-server](https://github.com/metabrainz/musicbrainz-server) | **GPL-2.0-or-later** — `COPYING.md` 16,805 B / `b0bcb5fc0e50` | 1,120★ | 2026-11-30 | The recording/artist identity database. Deploy as a separate service behind an API boundary |
| AcoustID Server | [acoustid/acoustid-server](https://github.com/acoustid/acoustid-server) | MIT — 1,057 B / `1235c998c9f8` | 93★ | 2026-12-01 | Fingerprint lookup service. MIT itself — but it is fed by `chromaprint`, which ships as **LGPL-2.1 as a whole** |

### The label-side ledger — real, MIT, and a 0★ seedling

| Platform | Repo | Licence — byte-read | ★ | Last push | Note |
|---|---|---|---|---|---|
| royalty-ledger | [nickbitzis/royalty-ledger](https://github.com/nickbitzis/royalty-ledger) | MIT — 1,067 B / `08d2a7833894` | 0★ | 2026-11-11 | Label/publisher royalty accounting: store + society report ingestion, ISRC and fuzzy matching. The only open artefact on the *receiving* side of the chain |

**Honest reading:** 0★ and one author. This is not a platform to deploy for a client next quarter; it is
a correctly-aimed starting point, and the ISRC-plus-fuzzy-matching core is exactly the component a
leakage engagement needs. Treat adopting it the way the automotive KB treated `pyaaf2`: a cheap,
visible open-source position in the precise market you are selling into.

### ⛔ The commercial tier — name it, because the client is probably already talking to them

| Vendor | What it holds | Why it cannot be forked |
|---|---|---|
| **Beatdapp** | Stream-fraud detection at DSP scale; the vendor Spotify is reported to work with | Proprietary. No source. Its moat is **access to per-stream logs**, not its algorithm |
| **Pex** | Content identification and attribution at upload scale | Proprietary |
| **Music Fights Fraud Alliance** | Cross-platform fraud intelligence sharing — Spotify, Amazon Music and SoundCloud reported as members | A **membership body**, not software. There is nothing to self-host |

### 🔍 Verified negatives on this vertical — searched for and genuinely absent

Each is written down because an informed gap is information and silence is not:

- **There is no "Odoo for royalties."** No open-source, deployable, multi-tenant royalty-accounting
  platform was found — nothing of the OpenMRS/Moodle/Odoo class. The largest candidate found anywhere in
  the search was a 0★ single-author ledger.
- **No self-hostable stream-fraud detection platform.** The only detection artefact that exists
  (`Tianyi-2000/streaming-fraud-detection`) is a pipeline with **no licence** — see `agents/top.md`.
- **No open implementation of the DSR side** of DDEX, so no vertical can close the loop between what a
  distributor delivered and what it was paid for.
- **No open artefact for the IFPI Streaming Integrity Initiative's "share fraud indicators" commitment**
  (launched 2026-09-14, 27 signatories): the commitment exists, the interchange format does not.

### The recommendation

Do **not** propose displacing Beatdapp or Pex. Their advantage is custody of per-stream logs that a
third party cannot obtain, so an open reimplementation would be structurally blind. Sell instead on the
side where the *client* holds the evidence: their own delivered catalogue, their own DSR statements,
their own contracts and splits. That is where `royalty-ledger`, the MIT ERN tier and
`ddex-workbench` are load-bearing, and it is where the four recipes P179–P182 in `compose/patterns.md`
are aimed.

---

## The feed-governance platform tier — added 2026-12-02 (pass 70)

Real, running systems on the recommender / feed-governance plane, with an honest split between what can
go into a client deliverable and what cannot. Verified **2026-12-02**.

| Platform | Licence (bytes read) | Repo | ★ | Forks | Last push | What you get, and the catch |
|---|---|---|---|---|---|---|
| **DSA Transparency Database** | **code GPL-2.0** (15,170 B `ead06c5e9b24`) / **data CC BY 4.0** | [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | 55 | 10 | **2026-11-29** | The European Commission's live statements-of-reasons database — a running production system with a public bulk-dump feed. **Take the data (CC BY 4.0 + DOI citation), not the GPL-2.0 Laravel app.** |
| **Gorse** | **Apache-2.0** (11,356 B `43070e2d4e53`) | [gorse-io/gorse](https://github.com/gorse-io/gorse) | 9,941 | 932 | **2026-12-02** | A recommender **service** (REST/gRPC), already in this file from pass 7 and **re-measured here, not re-entered**. Still the one permissive drop-in engine on the plane. |
| **Data Donation Module (DDM)** | GPL-3.0 (35,823 B `230184f60bae`) | [uzh/ddm](https://github.com/uzh/ddm) | 29 | 5 | **2026-11-04** | A deployable Django platform for running data-donation studies: consent flow, upload, extraction, per-project config. **The only maintained audit-side platform in existence — and GPL-3.0, so it is a research instrument, not a product component.** |

### Why this tier is three rows and not ten

This is the thinnest platform tier recorded in this KB, and the reason is structural rather than
accidental. A platform on this plane needs **observations of what users were actually served**. Those
observations are held by the platform under audit, and the only lawful routes to them are:

1. **Be the platform** (first-party instrumentation) — which is the only route that scales, and is where
   recipes **P51** and **P52** in `compose/patterns.md` are aimed.
2. **Be a vetted researcher** under DSA Article 40 — accreditation granted by a Digital Services
   Coordinator **to an institution, not an individual**. The first documented request was rejected on
   **five of seven criteria**, one of them proof of vetted-researcher status itself.
3. **Recruit a donor panel** — which is what DDM does, and a panel is an institution with ethics
   approval and recruitment costs, **not a repository you fork**.

Route 3 is why the data-donation tier died rather than merely shrank: the repository was never the hard
part. `uvacw/osd2f` (AGPL-3.0, the Open Source Data Donation Framework) is **archived**;
`mozilla-extensions/regrets-reporter` has **no licence file at all** and has not been touched since
2023-11-28 with 41 issues open; `tracking-exposed/facebook` and `tracking-exposed/trex` are both
**archived**.

**Do not propose displacing the auditors or the vetted-researcher institutions.** Their advantage is
accreditation and panels, which a fork cannot supply. Sell instead on the side where the *client* holds
the evidence: **their own feed, their own logs, their own ranking configuration.** That is where
`x-algorithm` (Apache-2.0), `RecBole` (MIT) and the client's own telemetry are load-bearing, and it is
where the four recipes **P50–P53** in `compose/patterns.md` are aimed.

## The automated-QC platform tier — added 2026-12-02 (pass 71)

**The shape of this layer is unusual for this KB, and it decides the sales motion.** On most planes the
question is "which open platform do we customise". Here there are **two separable layers with opposite
answers**: the *conformance* layer has a genuinely self-hostable, permissive platform you can build a
business on, and the *broadcast-delivery QC* layer is held by four commercial suites that exist
precisely because an approved-device list stands in front of one of the checks. Propose the first.
Integrate with, rather than replace, the second.

### Self-hostable and permissive — the real platforms

| Platform | Repo | Licence (bytes, sha256-12) | Deployment shape | What you customise with AI on top |
|---|---|---|---|---|
| **MediaConch** | [MediaArea/MediaConch_SourceCode](https://github.com/MediaArea/MediaConch_SourceCode) | **BSD-2-Clause** 1,328 B `c2b1fbf114d3`, live 2026-11-30 | CLI, GUI and **server mode**; a hosted instance exists as MediaConch Online | **This is the Odoo of this plane.** Policies are **XML documents you author and version-control**, so "does this file conform" becomes a reviewable artefact rather than a vendor setting. The AI layer that earns money is *policy authoring*: turn a written delivery spec (a PDF from a broadcaster or an archive) into a MediaConch policy, and turn failures back into plain-language remediation steps. Permissive, so the policy library is yours. |
| **MediaInfo** | [MediaArea/MediaInfo](https://github.com/MediaArea/MediaInfo) | **BSD-2-Clause** 1,328 B `a8f0db97f62d`, live 2026-12-01 | library / CLI / GUI, embeddable | The identification layer under every report. Embed rather than rebuild. |
| **QCTools** | [bavc/qctools](https://github.com/bavc/qctools) | **GPL-3.0 + BSD subpart**, licence only as `License.html` 11,258 B `28fffc453c89`, live 2026-11-24 | analyst desktop application | Waveform/vectorscope/signalstats review for an operator. **Copyleft — it is a tool you deploy for a client's staff, not code you link into a proprietary product.** Get legal sign-off before it touches a deliverable. |
| **dvrescue** | [mipops/dvrescue](https://github.com/mipops/dvrescue) | 1,553 B `1f5d32d4ce23`, live 2026-11-30 | CLI + GUI, capture-time | QC at the moment of tape transfer, where a defect is still attributable to the transfer and can be re-run. Build the triage agent that decides *re-capture or accept*. |
| **IMF tooling** | [Netflix/photon](https://github.com/Netflix/photon) · [IMFTool/IMFTool](https://github.com/IMFTool/IMFTool) | Apache-2.0 11,343 B `26be8d78f6dc` · GPL-3.0 35,147 B `8ceb4b9ee5ad` | library · desktop app | Package-level validation and CPL versioning. Photon is the permissive one and the one to embed. |
| **AS-11 / MXF** | [bbc/bmx](https://github.com/bbc/bmx) | `COPYING` 1,555 B `2df685fb22b1` (BBC), 2025-09-29 | library + CLI tools | The open implementation of the **UK** delivery wrapper. The substrate for any EMEA pre-delivery gate. |

### The commercial incumbents — name them correctly, because you will integrate with them

| Product | Vendor | Position on this plane |
|---|---|---|
| **BATON** | Interra Systems | File-based, AI/ML-assisted QC shipping **distributor test plans** (Netflix, iTunes, DPP, CableLabs, ARD-ZDF). Implements PSE against **ITU-R BT.1702, Ofcom and NAB-J** guidance. Custom enterprise pricing. |
| **Vidchecker / Qualify QC** (and Vantage) | Telestream | File-based QC that **auto-corrects** levels, loudness and gamut and re-encodes a compliant file. The correction step, not just detection, is what the licence buys. |
| **Pulsar** | Venera Technologies | On-premise automated file QC across audio, video, container and metadata, including HDR, 4K, **IMF/DCP** and ABR/VOD. |
| **ICE** | Marquise Technologies | Mastering/QC for IMF and DCP packaging workflows. |
| **Harding FPA** | Cambridge Research Systems / Whitedot Scientific | **The PSE gate itself.** Proprietary implementation of Ofcom's guidelines. Analysed content cannot be cleared for UK TV advertising without passing a PSE test, and Clearcast handles ad clearance. |

### ⛔ PEAT is not an open-source option, and recording it as one is a costly error

**PEAT** (Photosensitive Epilepsy Analysis Tool, Trace R&D Center, University of Maryland) is free to
download and is widely described as open source. Measured accurately:

- it is **open source *except for a proprietary analysis engine***;
- **that engine (PSEe) is copyright Cambridge Research Systems Ltd** — the **Harding FPA vendor**, i.e.
  the incumbent that the open tier would have to displace;
- and its terms **prohibit using it to assess material commercially produced for television broadcast,
  film, home entertainment or gaming** — precisely the work an AI Studios engagement is paid for;
- Trace states a fully open successor is planned; it has not shipped.

⇒ **Do not propose PEAT to a client and do not carry it as open supply.** The genuinely permissive PSE
artefact on this plane is [`electronicarts/IRIS`](https://github.com/electronicarts/IRIS)
(**BSD-3-Clause**, 1,508 B `bf08b9f24b0e`) — published by a **game** publisher, because games have no
approved-device list — with a Python port at
[`tokoroten/iris-pse-detection`](https://github.com/tokoroten/iris-pse-detection) (MIT 1,088 B
`3271429c8b61`). Both are usable; both are dormant (2025-01-14 and 2026-01-22), so budget maintenance.

### The platform that is missing, and it is the sellable one

**There is no open platform that runs the EBU QC Test Items as a suite and emits a broadcaster-shaped
report.** The test catalogue is published (EBU Tech 3363 → `qc.ebu.io`), the UK specs explicitly accept
**any** tool that runs those tests, and the individual measurements all exist in FFmpeg and in the
permissive scanners measured this pass. What does not exist is the assembly: test selection per
delivery spec, tolerances, pass/fail roll-up, and a report a broadcaster's QC desk will accept. The
specs accept **PDF** today and say **XML** will be encouraged once the EBU and DPP standardise it —
and a **human "eyeball" QC report is still required alongside** the automated one. **So the product is
not "replace the QC operator"; it is the evidence bundle that makes the operator fast and the delivery
auditable.** That is recipe **P54**, and it is the strongest single build on this plane.

## The rights-clearance platform tier — added 2026-12-04 (pass 72)

**What this tier is.** On this plane the "platform like Odoo" is not one system but three layers: the
**collections platform** that holds the objects (already covered by earlier passes), the **register**
that publishes legal status, and the **official portal** that is the statutory counterparty. The
register layer is the one that can be self-hosted today, and it is the one nobody has written about.

### Self-hostable registers — real systems, running in production

| System | Operator / repo | Licence | What you get |
|---|---|---|---|
| **SDNNT** (Seznam děl nedostupných na trhu) | National Library of the Czech Republic — [NLCR/SeznamDNNT](https://github.com/NLCR/SeznamDNNT) | **GPL-2.0** | **A national out-of-commerce works register, in production, with the source open.** Java/Maven `cz.inovatika.sdnnt` v1.1.3.3, Solr-backed, Dockerised, with an `installation/` tree. Implements the DSM Art. 8–11 workflow including granularity of works and an extended review workflow. **Copyleft: deploy and modify freely, do not embed in a proprietary product.** |
| **CommonsDB** (3 components) | [declaration-engine](https://github.com/CommonsDB/commonsdb-declaration-engine) **Apache-2.0** · [registry-viewer](https://github.com/CommonsDB/commonsdb-registry-viewer) **MIT minus `public/`** · [iroh-service](https://github.com/CommonsDB/commonsdb-iroh-service) **MIT *or* Apache-2.0** | **Permissive throughout** | A complete, permissively licensed register: signed-declaration ingest (ISCC + W3C VC v2 + RFC 3161), a Next.js explorer, and a Rust `registryd` that serves the whole dataset to any reader node over iroh p2p from a 2 vCPU / 4 GB VM. **The only permissive register stack on the plane — but see the scope limit below.** |
| **Europeana / Metis** | [europeana/metis-framework](https://github.com/europeana/metis-framework), [corelib](https://github.com/europeana/corelib), [api2](https://github.com/europeana/api2) | **EUPL-1.2** | The aggregation and publication pipeline for European heritage metadata, with the **EDM** rights-statement model and a rights-filtered search API. The reference for carrying legal status across institutions at scale. |

**⚠️ The scope limit that decides which register you pick, and it is not in any vendor material.**
`commonsdb-declaration-engine` enforces a closed enum of **204 allowed `rightsStatement` values, all
of them `creativecommons.org`** (read from `packages/functions/src/ingest.ts`, not the README, which
claims 208). **It therefore cannot record an orphan work, an out-of-commerce work, or
`InC-RUU`.** CommonsDB is a *commons* register — it publishes what is already free. **If the client's
problem is clearance, the permissive stack does not fit and SDNNT's GPL-2.0 does.** This is the single
most consequential sentence in this section.

### The official portals — the statutory counterparty, per region

| Portal / scheme | Jurisdiction | Status |
|---|---|---|
| **EUIPO Out-of-Commerce Works Portal** | EU (DSM Arts. 8–11) | Live since **7 June 2021**. Information must be published **6 months before use**, giving rightsholders the opt-out window. EUIPO **does not adjudicate ownership or infringement**. Not itself an opt-out instrument. |
| **EUIPO Orphan Works Database** | EU (Dir. 2012/28/EU) | The EU-wide register. **Orphan status recognised in one Member State is recognised in all** — the single most valuable property of the regime for a multi-country archive. |
| **UK Orphan Works Licensing Scheme** | UK (IPO) | Post-Brexit the UK is outside the EU exception; UK institutions use the domestic licensing scheme instead. |
| **Unmanaged Works Licensing System** | Japan (Agency for Cultural Affairs) | **New track opened ~1 April 2026** alongside the existing orphan licence. Triggered where contact information is unpublished **or the owner does not respond within 14 days**; a designated review organisation sets compensation; **maximum 3-year term**, renewable. ⚠️ Sources differ on the exact commencement date — verify against the Agency before quoting. |
| **Copyright Board of Canada, s.77** | Canada | Operational and the only NA mechanism with public numbers: **441 applications opened, licences covering more than 12,640 works.** |

### Proprietary — what is actually being sold here

| Product | Vendor | Note |
|---|---|---|
| **Orphan Works Hub** | Orphan Works Hub (UK) | Commercial diligent-search and rights-clearance service for cultural heritage institutions; holds Cyber Essentials certification. **The clearest evidence that the diligent-search step is a paid service, not a product you can buy as software.** |
| **Liccium** | Liccium (CommonsDB consortium member) | Declaration app built on ISCC. **Publishes `liccium/docs` and `liccium/tos-cloud` with no licence file and no engine** — documentation and terms only. The consortium's commercial member contributes no open code. |

### Why the demand exists, in the regime's own assessment

The EU's own **review of the Orphan Works Directive** found it **"too costly", with the result that
many cultural heritage institutions were not able to use it.** That is the demand signal for this
plane stated by the regulator rather than by a vendor: the right exists, the procedure is lawful, and
the per-work cost of exercising it is what stops adoption. **Everything on this plane is a cost-per-work
problem, which is exactly what automation addresses** — and the agent tier that would address it is
empty (`diligent search copyright` → **0 repositories**).

## The media-ownership & state-advertising platform tier — added 2026-12-04 (pass 73)

**The platforms on this plane are state registers, not products.** There is no commercial or open
"media ownership compliance" platform to customise; what a client integrates with is whichever
national register binds them. Each one is a different system with a different interface and no shared
schema — which is the plane's central fact, restated as an integration problem.

### The statutory registers — the real platform layer, by jurisdiction

| Jurisdiction | Register / instrument | Status as reached this pass | Machine-readable? |
|---|---|---|---|
| **Germany** | **KEK** *Medienvielfaltsmonitor* (`medienvielfaltsmonitor.de/api/v1/`) | Live, with a **JSON API** — described by the only party using it as **undocumented**. RSF reports the database **lacks key data**, including total annual state-advertising amounts | **De facto yes, officially no** — UUID-keyed JSON, no published schema, data copyright KEK |
| **Greece** | **Law 5308/2026** (adopted June 2026) | Establishes an **electronic national ownership database** for all media service providers established in Greece; disclosure required by **end of June 2026** | Not established by this pass; a country report describes **no unified machine-readable database** linking control across sectors |
| **Finland** | **Traficom** ownership database | Providers submit; Traficom maintains and publishes | Not established |
| **Ireland** | **Media Regulation Bill** (proposed) | Would put a database on a **statutory** basis with mandatory update notification; **Coimisiún na Meán** already funds databases **not yet tied** to the EMFA requirement | Not established |
| **France** | Existing authority database | Covers **only terrestrial-authorised TV and radio** and does **not** yet include all Art. 6(2) information | Not established |
| **Bulgaria** | — | Reported as **not having designated** an Art. 6(2) authority as of April 2026 | n/a |
| **Austria, Belgium, Cyprus, Denmark, Spain** | — | Listed by RSF among member states **without** an Art. 6 database one year after applicability | n/a |
| **Australia** | **ACMA** Register of Media Ownership and Control; Register of Foreign Ownership of Australian Assets | Operating. Foreign interests **≥2.5%** notify ACMA; **≥10%** registers as a foreign-ownership holding. An ACMA report **recommended** raising 2.5% → 10% (a recommendation, not law) | Not established |
| **Japan** | **MIC** broadcast licensing | Licence applicants declare **foreign shareholding** and notify changes. Cross-ownership broadly unregulated, except one group holding all terrestrial TV, radio and a newspaper where no other mass media exists | Not established |
| **United States** | **FCC Forms 323 / 323-E**, filed in **LMS** | **Biennial filing waived.** Public Notice **DA 25-671** (29 July 2025) waived it for **18 months**, new deadline **1 June 2027 "or until further notice"**. Event-driven (non-biennial) filings on transfer, assignment or grant **continue** | LMS is a structured e-filing system — **the most mature ownership-filing platform on the plane, and the one currently switched off** |

**Two of these deserve naming as platform facts, not country facts.** The **FCC's LMS is the only
mature, structured, decades-old ownership-filing platform on this plane anywhere in the world — and
its periodic obligation is suspended.** And **KEK is the only register with a working machine-readable
interface — and it is undocumented and its data is copyright-reserved.** The plane's two best
platforms are each disabled in a different way: one legally, one contractually.

### The adoptable standard — and nobody on this plane has adopted it

**BODS** ([`openownership/data-standard`](https://github.com/openownership/data-standard), **schema
under Apache-2.0**, 85★, pushed 2026-11-10) is a published, versioned, machine-readable standard for
exactly the facts Art. 6(2) requires, with a validator, an RDF mapping, a visualisation library and a
worked national-API mapping beside it.

**No EU media regulator has adopted it.** That is not an inference from silence: `beneficial ownership
media` returns **11 repositories and every one is irrelevant** (a video editor, a Facebook app, a
healthcare business plan). **The standard and the duty exist in the same jurisdiction, in the same
decade, and have never been connected.** Pointing one at the other is the single highest-leverage
move available on this plane, and it is Recipe 188.

### Measured: no media platform, ERP or CMS produces ownership or state-advertising disclosure

Mandated vertical search run and reported honestly: **no media-focused ERP or CRM under MIT or
Apache was found.** The general estate is the usual one and its licences are the usual blockers —
**Odoo (AGPL-3.0 / dual-edition), ERPNext (GPL-3.0), Dolibarr, Apache OFBiz (Apache-2.0)** — and
none of them has an ownership-disclosure or state-advertising-reporting module. This continues the
pattern enterprise 36 recorded for Pillar Two: **the open ERP layer does not produce regulatory
filings, on any plane this fleet has measured.** Fifth industry, same result.

**Declared gap:** OFBiz and Dolibarr were **not** searched module-by-module for a government-spend
disclosure extension. Their absence here is uninvestigated, not demonstrated.

### What the obligated party actually has to produce — and why no platform helps

For **Art. 25**, the artefact is the weakest-specified in this KB's experience: each public authority
publishes its own state-advertising spend on **"an easily accessible section of its website"**,
annually. There is no form, no schema, no central register and no index of who must publish.

A real example found in the wild makes the point better than the regulation does: a German research
centre published its **Art. 25(2)** disclosure as **an ordinary news item on its own website**. The
artefact is an HTML page. **Across the EU's national and subnational authorities that is many
thousands of HTML pages with no common structure and no directory — and that, precisely, is why
there is no platform, no aggregator, and no open-source tool: there is nothing with a format to
build against.**

## The political-advertising compliance platform tier — added 2026-12-05 (pass 74)

**The "Odoo question" for this plane — what can a client self-host and customise? — has an answer
this time, and it is a new failure mode for this file.** Pass 71 found the entry level occupied by a
gated spec; pass 72 found the code all on the register side; pass 73 found the entry level held by no
one because the duty had no format. **Here the entry level exists, is genuinely good, and is
*younger than the obligation it serves* — the two candidate platforms were pushed in June and
December 2026, and neither is permissively licensed.**

| Platform | Repo | Licence (bytes read) | Pushed | Self-hostable? | What you get |
|---|---|---|---|---|---|
| **Adclare** | [`lukashanes/adclare.eu`](https://github.com/lukashanes/adclare.eu) | **EUPL-1.2** (13,618 B) | **2026-12-01** | Yes, explicitly ("open source, self-hosted") | **127 files.** Per-advert controlled record; required TTPA data; file attachments; **QR labels**; transparency notices; **audit log with a dedicated `protect_audit_logs` migration**; hashed invitation tokens; candidate/campaign/admin layers; **i18n via `src/app/[locale]`**; DPA and subprocessor pages; Turnstile; `SECURITY.md`; `GOVERNANCE.md` naming an official release model and stating forks are not official releases |
| **OpenTTPA** | [`Goseimyr/openTTPA`](https://github.com/Goseimyr/openTTPA) | **GPL-3.0** (35,149 B) | 2026-06-03 | Yes (Next.js / Vercel / Supabase) | **102 files.** Org + campaign model; the full TTPA metadata form including **funding, calculation method, connection to a political process, targeting/delivery, consent withdrawal and reporting channel**; public transparency page at `/t/[slug]`; **QR endpoint at `/api/qr/[slug]`**; Supabase Auth with email verification and RLS migrations |

### Read the licences before the features, because here they decide the engagement

**Neither platform is in Globant's preferred set, and the two licences fail differently:**

- **EUPL-1.2 (Adclare)** is a copyleft licence with an explicit compatibility list (GPL, AGPL, EPL,
  MPL and others) and — uniquely among copyleft licences — **a network-use trigger**: making the work
  available as a service counts as distribution. **For a SaaS compliance product this is the strict
  case, not the lenient one.** Adclare's own `GOVERNANCE.md` reinforces it by declaring that forks
  may publish builds but they are not official releases.
- **GPL-3.0 (OpenTTPA)** has no network trigger, so **a hosted service built on it does not by itself
  oblige source release** — but any modified *distributed* build does.

**⇒ The honest recommendation, and it inverts the usual advice in this file.** For a client who wants
a **self-hosted, self-operated** TTPA record system, **recommend Adclare and comply with the EUPL** —
it is the better-built of the two and the licence cost is the client's, not Globant's. For a client
who wants Globant to **run** the service, **neither is a safe base**: EUPL's network trigger reaches
the hosted case, and building on GPL-3.0 to run a managed service invites the same argument. **The
billable object on this plane is not the platform. It is the record model, the obliged-party index
and the integration into the client's existing ad stack.**

### The platform that the regulation actually requires, and nobody can build against yet

The counterpart to these two is the **European Repository for online political advertisements**,
built by the Commission. **Commission Implementing Regulation (EU) 2026/818, adopted 2026-04-09**,
prescribes a **common data structure, standardised metadata, standardised authentication and a common
API**, and its annex provides that **only onboarded users may submit**. The repository has been
available **for voluntary use since 2026-10-12**; **the official deployment date has not been
announced**, and the repository obligations attach only from deployment. An industry analysis notes
that **the regulation does not yet publish the actual API documentation.**

**So the plane has a mandated central platform with a specified interface that cannot be coded
against.** That is why the two repos above implement **notices and QR codes** — the parts of TTPA
that are addressable today — and **neither implements submission.** There is nothing to submit to.

### ⛔ What does not exist on this plane, stated explicitly

There is **no** Odoo-equivalent: no mature, permissive, self-hostable political-ad compliance
platform, and **no module for one in any general platform.** **Apache OFBiz, Dolibarr and the
Frappe/ERPNext ecosystem were not searched module-by-module for political-ad or electoral-compliance
modules** — that is an uninvestigated gap, not a demonstrated absence, and it is the third
consecutive media pass to declare it. `Superdesk` (Sourcefabric) remains the leading open newsroom
platform but **its licence was not read this pass and it has no political-ad compliance surface.**

## The journalist-safety & incident-register platform tier — added 2026-12-05 (pass 75)

**Measured result first, because it is the sixth consecutive industry with the same answer: no open
ERP, CRM or CMS produces a journalist-safety incident record, and none has a module for one.** The
general estate is unchanged and blocked in the usual way — Odoo (AGPL-3.0 / dual), ERPNext (GPL-3.0),
Dolibarr, Apache OFBiz (Apache-2.0) — and a search for a media or human-rights ERP under MIT/Apache
returned nothing usable. **Enterprise 36 measured this for Pillar Two, media 73 for ownership and
state advertising, and it holds here.** ⚠️ **Declared gap, not a proven absence:** OFBiz and Dolibarr
were **not** searched module-by-module, for the third pass running.

**What *does* exist is a documentation-and-casework tier, and it is genuinely customisable.** These
are real systems a studio can put AI on top of, which is what this file is for:

| Platform | Repo | ★ | **Licence read in file** | Pushed | What it is, and what it would carry here |
|---|---|---|---|---|---|
| **Uwazi** (HURIDOCS) | [`huridocs/uwazi`](https://github.com/huridocs/uwazi) | 331 | **MIT** (1,073 B, sha `862e2a9e1636`) | **2026-12-05** | A web platform for building and sharing **document collections with entities, relationships and evidence attached** — purpose-built for human-rights casework. **MIT and pushed today: the single best permissive starting point on this plane.** A SLAPP docket or an Art. 4 complaint file is exactly its native shape |
| **Wagtail** | [`wagtail/wagtail`](https://github.com/wagtail/wagtail) | **20,780** | BSD-3-Clause *(API)* | **2026-12-05** | The Django CMS **the U.S. Press Freedom Tracker is actually built on**. Permissive, so the surface can be reused even though the Tracker itself is AGPL |
| **Ushahidi** | [`ushahidi/platform`](https://github.com/ushahidi/platform) | 735 | ⚠️ `NOASSERTION` *(not read — see note)* | 2026-11-27 | The original crowdsourced **incident mapping and verification** platform. Structurally the closest thing to an off-the-shelf alert register |
| **Aleph** (OCCRP) | [`alephdata/aleph`](https://github.com/alephdata/aleph) | **2,522** | MIT *(API)* | 2026-02-20 | Entity search across documents and datasets. **Pushed nine months ago** — recorded as the slowest-moving platform in this tier |
| **Timesketch** | [`google/timesketch`](https://github.com/google/timesketch) | **3,464** | **Apache-2.0** (11,358 B, sha `cfc7749b96f6`) | 2026-11-26 | Collaborative forensic **timeline** analysis. **Apache-2.0 and maintained** — the platform MVT output should land in, and the only permissive analysis surface in the tier |

**Five platform rows, because five were verified. All five `ls-remote` alive 2026-12-05.**

⚠️ **Honesty note that qualifies this whole tier.** Four of these five were **already named in this
KB** before this pass (`uwazi` 18 prior hits, `wagtail` 14, `ushahidi` 7, `Aleph` 22 — all from pass
20's investigative-journalism plane). **They are re-cited here with fresh measurements and a new
purpose, not presented as discoveries.** Only `google/timesketch` is new to this KB (**0 prior
hits**). ⚠️ `ushahidi/platform`'s `NOASSERTION` signature is left **unresolved**: pass 74 proved that
signature resolves in opposite directions inside one organisation in one week, so it is an absence of
information and must be opened and read per instance. That read was not performed and is logged as an
open task rather than inferred.

### ★★★ Why there is no platform to buy, and what that means commercially

**The AI-on-top opportunity here is not a platform gap — it is a schema gap.** Every platform above
can store an incident; **none of them agrees with any other on what an incident is.** The Council of
Europe Platform, the U.S. Press Freedom Tracker, CPJ and RSF each publish a register with its own
taxonomy, and **nothing located in this pass maps any one of them to any other.** Meanwhile **EMFA
Art. 4 requires each member state to designate an independent authority that issues an opinion within
three months of a journalist's spyware complaint** — a 27-way obligation with no common record format
specified anywhere.

So the shape of the engagement is: **take Uwazi (MIT) or Wagtail (BSD-3) as the surface, imitate
`ooni/spec` (BSD-3-Clause) as the formal model for the schema, and sell the mapping layer.** The
proof that the ingest side is already being attempted is in `agents/top.md` Tier 4 — **four separate
cron-driven aggregators, all of them unlicensed**, built in parallel by people who cannot licence
their output. **That duplication is the market.** Recipes in `compose/patterns.md` **P196–P199**.

⛔ **And the hard commercial limit, stated up front.** `AssoEchap/stalkerware-indicators` (407★,
139,284 KB) is the indicator feed the entire detection tier consumes and it has **no licence file at
HEAD**. `mvt-project/mvt` (16,296★) carries **MVT License 1.1**, which is not an OSI licence. **No
detection product can be assembled from this plane's components on permissive terms** — the MVT
condition is satisfiable by procedure (see `agents/top.md`), but the indicator feed needs a
**negotiated grant from AssoEchap**, and that is a conversation, not a build task.

## The legal-aid, court-forms & case-record platform tier — added 2026-12-06 (pass 76)

The platform question on this plane is unusual: **the customisable system exists, is MIT-licensed and
is actively maintained — and the vertical module that the plane needs has never been written.** That
inverts the usual finding, which is a missing platform.

| Platform | Licence (read first-hand) | Stars / forks | HEAD | What it is, and what you would build on it |
|---|---|---|---|---|
| [jhpyle/docassemble](https://github.com/jhpyle/docassemble) | **MIT** (`LICENSE.txt`, 1,085 B, sha `3bbc8701dbf9`) | 1,021★ / 324f | 2026-12-04 | The Odoo of legal aid: a guided-interview and document-assembly expert system, widely deployed by US legal-services organisations. **Customise with an interview, exactly as you would customise an ERP with a module.** ⚠️ Already in this KB (6 prior hits) — re-cited with fresh measurements. |
| [SuffolkLITLab/docassemble-AssemblyLine](https://github.com/SuffolkLITLab/docassemble-AssemblyLine) | **MIT** (`LICENSE`, 1,110 B, sha `76733a421de5`) | 75★ / 17f | 2026-12-05 | The module framework on top of it: pre-built questions, branding swap, court-form scaffolding. This is where a UPEPA interview would live. |
| [freelawproject/courtlistener](https://github.com/freelawproject/courtlistener) | **AGPL-3.0** (`LICENSE.txt`, 35,140 B, sha `8dffdd1473e6`) — API reports `NOASSERTION` | 1,082★ / 294f | 2026-12-05 | The US docket, opinion and oral-argument corpus with an API. The system of record to join against; do not rebuild it. |
| [mysociety/alaveteli](https://github.com/mysociety/alaveteli) | **AGPL-3.0 + documented MIT carve-out** (`LICENSE.txt`, 36,128 B, sha `c20f65f39ea3`) | 423★ / 209f | 2026-12-03 | Records-access platform deployed in many countries. ⚠️ Licence and byte count **already held in this KB**; re-confirmed, not discovered. |
| [openlegaldata/oldp](https://github.com/openlegaldata/oldp) | **MIT** (`LICENSE`, 1,077 B, sha `7d2a9a05d1db`) | 164★ / 27f | 2026-12-04 | Open Legal Data Platform — the permissive stack for publishing and searching case law, built for Germany and the permissive counterpart to CourtListener. |

**Five platforms, all real, all `ls-remote`-alive at publication.**

### The ERP/CRM question, answered for the seventh consecutive industry

**No open ERP, CRM or CMS produces a legal-threat record, a special-motion filing or a press-freedom
incident, and none has a module for any of them.** Odoo (AGPL/dual), ERPNext (GPL-3.0), Dolibarr and
Apache OFBiz (Apache-2.0) were checked at the product level as in previous passes. ⚠️ **OFBiz and
Dolibarr are still not searched module-by-module — a fourth consecutive pass carrying that debt, and
it should either be paid or formally retired as not worth paying.**

### What is actually missing, and it is not a platform

**It is one module and one schema.**

- **The module:** a UPEPA special-motion interview on AssemblyLine. Seventeen states share one
  statutory text, so it is written once. `docassemble anti-SLAPP` → **0**;
  `docassemble defamation` → **0**, inside an ecosystem of **1,483 repositories** (Pattern 200).
- **The schema:** a claimant-keyed legal-threat record that joins suits across jurisdictions.
  `legal threat tracker journalism` → **0**. The US Press Freedom Tracker's taxonomy is the nearest
  reference implementation and it is organised by *incident against a journalist*, not by *claimant
  across journalists* — which is precisely the join that makes forum-shopping visible (Pattern 201).

★ **This tier therefore reverses the standing advice. On most planes the instruction is "budget to
write the ingest and storage layer; you will only reuse the schema and the front end" (pass 75). Here
the platform, the storage and the front end are all reusable and permissive — and the schema is the
thing that does not exist. Budget for the schema and the module; reuse everything else.**

## The circulation, round-planning & returns platform tier — added 2026-12-06 (pass 77)

> **Read this first: on this plane there is no platform to adopt, and that is not the usual sentence.**
> On most planes the KB reports "no open platform exists, so build". Here **the hard half is a solved,
> permissive, actively maintained commodity** — eight engines, all pushed within 48 hours of this pass
> — and the missing half is a **domain schema** small enough to write in an engagement's first sprint.

### What exists, by layer

| Layer | Best open option | Licence | Stars | Adopt? |
|---|---|---|---|---|
| **Road network + distance/time matrices** | [Project-OSRM/osrm-backend](https://github.com/Project-OSRM/osrm-backend) | **BSD-2-Clause** (1,297 B, sha `df207517bc08` raw) | 8,270★ | ✅ Yes — ship it |
| **Alternative engine, time-aware costing** | [valhalla/valhalla](https://github.com/valhalla/valhalla) | **MIT** (resolved by hand: `LICENSE.md` 44 B → `COPYING` 1,135 B) | 6,518★ | ✅ Yes — the dawn-window case |
| **Round building (VRP solver)** | [VROOM-Project/vroom](https://github.com/VROOM-Project/vroom) | **BSD-2-Clause** | 1,935★ | ✅ Yes — multi-depot, time windows, skills |
| **Copy allocation / newsvendor optimisation** | [google/or-tools](https://github.com/google/or-tools) | **Apache-2.0** (+ a second MIT grant in the same file — attribute it) | 14,504★ | ✅ Yes |
| **Python-first VRP for a credible demo** | [PyVRP/PyVRP](https://github.com/PyVRP/PyVRP) | **MIT** | 744★ | ✅ Yes |
| **Carrier/shift rostering** | [TimefoldAI/timefold-solver](https://github.com/TimefoldAI/timefold-solver) | **Apache-2.0** | 1,890★ | ✅ Yes (already in this KB from pass 27) |
| **Desktop round planning with printable sheets** | ODL Studio (Open Door Logistics), built on [graphhopper/jsprit](https://github.com/graphhopper/jsprit) | jsprit **Apache-2.0**; ⚠️ **ODL Studio's own licence NOT verified by bytes this pass** | jsprit 1,842★ | ⚠️ Verify before quoting |
| **Purpose-built newspaper routing engine** | [itinero/routing](https://github.com/itinero/routing) | **Apache-2.0** | 233★ | ⛔ **No — last push 2024-02-03** |
| **The circulation domain itself** | [woulongplum/newspaper-route-manager](https://github.com/woulongplum/newspaper-route-manager) | **MIT** (author's own grant) | **0★** | ✅ As a **reference schema**, not as a platform |

### ⛔ What does not exist, stated plainly

- **No open circulation system.** `circulation management newspaper` → **2** repositories on GitHub,
  both student work, neither licensed.
- **No open returns/unsold model.** `newspaper returns unsold` → **0**. `sale or return newsagent` →
  **0**. `draw management` → **0**. `copy allocation retail` → **0**.
- **No open implementation of any circulation-audit artefact, anywhere.** `ABC circulation report
  publisher` → **0** · `AAM publisher statement` → **0** · `IVW Auflage` → **0** ·
  `OJD diffusion presse` → **0** · `circulation audit newspaper format` → **0** ·
  `audited circulation data` → **0**. **Six precise queries, six zeros.**
- **No open implementation of any per-copy subsidy declaration.** `aide au portage` → **0** ·
  `portage presse declaration exemplaires` → **0** · `Zustellfoerderung` → **0** ·
  `subvention presse exemplaires` → **0**.
- **No ERP/CRM module.** Odoo, ERPNext, Dolibarr, Apache OFBiz checked at product level.
  ⚠️ **OFBiz and Dolibarr still not searched module-by-module — fifth consecutive pass carrying this.**

### 🔴 The commercial reading, and it reverses the advice of the last two passes

Pass 76 ended: *"the platform, the storage and the front end are all reusable and permissive — and the
schema is the thing that does not exist. Budget for the schema and the module; reuse everything else."*
**Pass 77 is the same shape with the engine swapped in for the platform, and it is now a pattern rather
than a coincidence: two consecutive planes where the deliverable is a data model.**

★ **But there is a difference that changes the pitch.** On pass 76's plane nothing was being bought,
because the work was billable hours. **Here the work is already being bought — as commercial SaaS.**
The LATAM last-mile market alone surfaced **SimpliRoute (Chile), Drivin, QuadMinds, Pin it TMS,
Chazki, Envíame, Logístiko, Routal and AntsRoute** in 2026 comparison pieces, and one of those
comparisons notes that **automated route optimisation sits behind paid add-on modules**, which it
frames as a barrier for smaller operators. ⇒ **The competitor is not Excel and not a billable hour:
it is a per-vehicle, per-month subscription that prices out the exact operator who needs it most — a
dealer running one depot and thirty rounds.** **That is the wedge: the engine is free, so the
subscription is margin on a schema. Sell the schema plus integration, priced per depot.**

### What a buildable platform looks like, concretely

**Three tables and a gate, on top of a permissive engine:**
1. **`stop`** — subscriber or outlet, geocoded, with hold/vacation windows, access notes, and a
   substitution rule. ⇒ This is what `woulongplum/newspaper-route-manager` models (配達先) and what
   nothing else does.
2. **`round`** — ordered sequence, carrier, depot, start window, **and a change history**
   (変更履歴 — the one field every other repository on the plane omits, and the one an auditor and a
   complaint both resolve against).
3. **`settlement`** — copies out, copies returned, per-copy rate, and the declaration the money is
   paid against (per-copy subsidy in FR/AT/CH, commission on cover price in India, audited average
   qualifying sale everywhere).
4. **The gate** — nothing is declared to a regulator, an auditor or a subsidy office without a human
   confirming it, because a per-copy claim is a financial statement.

⇒ **Everything numbered 1–3 is yours to write. Everything under it (matrices, solver, rostering) is
BSD-2 / MIT / Apache-2.0 and was pushed this week. See Patterns 204–208.**

## The performing-rights, cue-sheet & royalty-distribution platform tier — added 2026-12-06 (pass 78)

> **Read this first: there is exactly ONE adoptable open platform on this plane, and one individual
> owns the copyright in it.** That is a different sentence from both of the last two passes. Pass 76
> and pass 77 each reported "the engine is a permissive commodity, the schema is the deliverable".
> Here **the platform itself exists and is permissive** — and the risk has moved from *build* to
> *concentration*.

### What exists, by layer

| Layer | Best open option | Licence | Stars | Adopt? |
|---|---|---|---|---|
| **Publisher back office (end to end)** | [matijakolaric-com/django-music-publisher](https://github.com/matijakolaric-com/django-music-publisher) | **MIT** (162 normalised words, verified by bytes) | **98★ / 61 forks** | ✅ **Yes — this is the one.** Works + writers + CWR output + royalty processing, actively pushed 2026-11-08 |
| **CWR grammar / parsing & validation** | [weso/CWR-DataApi](https://github.com/weso/CWR-DataApi) | **MIT** (162 normalised words) | 42★ / **37 forks** | ✅ Yes — the most-forked thing on the plane |
| **CWR generation** | [musicmetadata/cwr2](https://github.com/musicmetadata/cwr2) | **MIT** | 1★ | ✅ Yes — generation, not just reading |
| **Distribution leg (CRD)** | [musicmetadata/edi](https://github.com/musicmetadata/edi) | **MIT** | 7★ | ✅ Yes, with eyes open — thin, and the only open handle on CRD |
| **Territory / share arithmetic** | [musicmetadata/territories](https://github.com/musicmetadata/territories) | **MIT** | 10★ | ✅ Yes — load-bearing, unglamorous |
| **US bulk works data (MLC BWARM)** | [arod1213/mlc-reader](https://github.com/arod1213/mlc-reader) | ⛔ **NONE** | 1★ | ⛔ **No — unlicensed.** The most useful artefact on the plane, and unusable as found |
| **PHP route** | [aporia-records/APORIA-Works-Registration](https://github.com/aporia-records/APORIA-Works-Registration) | **GPL-3.0** (35,141 B canonical) | 16★ | ⚠️ Reference only — copyleft, and frozen since 2018 |
| **Cue-sheet capture from a locked edit** | [buildwithtolu/cueclear](https://github.com/buildwithtolu/cueclear) | **MIT** | 0★ | ✅ As a **reference pipeline**, not a product |
| **Agentic entry point** | [AENDYSTUDIO/ndp-mcp](https://github.com/AENDYSTUDIO/ndp-mcp) | **MIT** | 0★ | ⚠️ Promising shape, zero adoption, not wired to any society's intake |
| **CMO / society back office** | **nothing** | — | — | ⛔ **Does not exist.** See below |

### ⛔ What does not exist, stated plainly

- **No open collecting-society back office, anywhere.** `collecting society management system` → **1**
  repository and it is a school electronics project. `performance royalty distribution system` → 10
  and **the top three are repositories whose entire content is a copy of the GPL text**.
  `royalty accounting open source` → 7 and **the top three by stars (235★, 98★, 53★) are copies of the
  Bee Movie script** — a known GitHub junk cluster. **Four queries, zero systems.**
- **No licensed music-publishing platform besides the one above.**
  `music publishing administration platform` → **4** repositories. Three are alive, dated 2026, and
  **all three carry no licence file in five variants** (positive control `README.md` = 200 on all
  three, so this is measured, not blind): [blueprintmediatech/RAYPUB](https://github.com/blueprintmediatech/RAYPUB),
  [nigeriavevo5-gif/veylora-platform](https://github.com/nigeriavevo5-gif/veylora-platform),
  [biggraybeatz/smgpub-enterprise-platform](https://github.com/biggraybeatz/smgpub-enterprise-platform).
  **0★ each. Unusable, but they show the demand is being felt.**
- **⚠️ No ERP module — and this pass PAYS the standing ERP item for its own plane rather than
  carrying it a sixth time.** Measured directly: `dolibarr royalty module` → **0** ·
  `odoo royalty management` → **0** · `odoo music publishing` → **0** · `ofbiz royalty` → **0** ·
  `odoo rights management music` → **0** · `erpnext royalty` → **1**, and that one is
  **`erpnext-mining-mineral-royalty-etp-transit-pass` — a MINING royalty engine.**
  ⇒ ***!!! **A FOURTH HOMONYM FAMILY ON THIS PLANE, AND IT LIVES INSIDE THE ERP VOCABULARY: IN
  ERP-LAND "ROYALTY" MEANS A MINERAL-EXTRACTION PAYMENT, NOT AN AUTHOR'S SHARE. ANY FLEET PASS THAT
  CENSUSES ERP MODULES FOR "ROYALTY" ON A MEDIA PLANE WILL RETURN MINING SOFTWARE AND READ IT AS
  COVERAGE** !!!*** 📌 **Scope note, so the register stays honest: this retires the ERP question for
  the *performing-rights* plane only. The *circulation*-module question inherited from pass 77 is a
  different query set and is NOT paid here.**

### 🔴 The commercial layer — and this is why the open layer is empty

The capability on this plane is not missing from the world. It is **owned**, and during 2026 it
**consolidated into the rights bodies themselves**:

| Platform | Owner | Position |
|---|---|---|
| **Soundmouse** | ⚠️ **BMI** — agreement announced 2026-05-19, acquired **from Orfium**, closed June 2026 | Cue-sheet generation and management. BMI states it will run it as an independent company and remain "one of its biggest clients"; **Todd Horvath** (BMI President/COO) oversees it, **David McIninch** is GM. Funded from operating cash, stated **not to affect royalty distributions** |
| **Music Reports** | independent | Cue-sheet management, analytics, distribution, and **automated reporting of usage to PROs** |
| **Orfium** | independent (seller of Soundmouse) | Rights-tech platform; retains the rest of its stack |
| **ACRCloud** | independent | Fingerprint-based broadcast monitoring; **generates cue sheets for PROs automatically** rather than from manual logs |
| **Cue Sheet Solutions / CueTrak** | independent | Supervisor-side and extended-scope cue-sheet reporting (live events, branded content) |

⚠️ **Every row in this table is a named platform located through trade press and, for the BMI/Soundmouse
deal, BMI's own newsroom. None of their licences, prices or contract terms were read. Treat as a
market map, not as procurement data.**

### The reading for an engagement

**Adopt `django-music-publisher` and the two MIT libraries under it; do not attempt the society side.**
The publisher/producer side of this plane has a permissive, maintained, end-to-end starting point —
which is rarer in this KB than the star count suggests. The society side has **no open platform, a
nine-month statutory clock, and an incumbent vendor layer that a PRO now owns.** The sellable position
is **the client's own filing quality**, not a replacement for the society's system.

## The production health, safety & welfare platform tier — added 2026-12-07 (pass 79)

> **Read this first: there is no adoptable open platform for this plane, and the gap is not a missing
> engine — it is a missing adapter.** Pass 78 could name one permissive end-to-end platform
> (`django-music-publisher`) and say "adopt it". **Here the honest answer is: adopt a generic
> industrial EHS platform and build the film layer yourself, because the film layer does not exist in
> any licence, at any star count, in any language.**
>
> `film production safety` returns **four repositories on all of GitHub.** That is the whole supply.

### What exists, by layer

| Layer | Best open option | Licence | Stars | Adopt? |
|---|---|---|---|---|
| **EHS platform, redistributable** | [SafetyMP/Autonomous-EHS-Management](https://github.com/SafetyMP/Autonomous-EHS-Management) | **Apache-2.0** (10,831 B, verified by bytes) | 9★ / 6 forks | ✅ **Yes — this is the one** when the client must own and redistribute the code. Incidents, CAPA, audits; pushed 2026-11-29 |
| **Corrective-action / risk method engine** | [Open-Industry-System/OpenQMS](https://github.com/Open-Industry-System/OpenQMS) | **MIT** (1,066 B) | **24★ / 11 forks** | ✅ Yes — **FMEA + 8D/CAPA + SPC**, the most maintained thing on the plane (2026-12-06) |
| **Self-hostable EHS on a cheap stack** | [coreaxiskkdutt/ehsbase](https://github.com/coreaxiskkdutt/ehsbase) | **MIT** (1,071 B) | 3★ | ✅ Yes for a small production-services client — PHP, deployable anywhere |
| **US recordkeeping (29 CFR 1904)** | [arshdwani/recordable](https://github.com/arshdwani/recordable) | **MIT** (1,067 B) | 0★ | ✅ Yes, with eyes open — tiny, but it is *in Jira*, where coordinators already live |
| **Near-miss → SIF precursor analytics** | [Ppoloju/SIH-SIF-Precursor-Detection](https://github.com/Ppoloju/SIH-SIF-Precursor-Detection) | **MIT** (1,269 B, file named `License`) | 2★ | ✅ Yes — the only thing that makes an incident register pay for itself |
| **Film-specific safety binder** | [swapnilajagunde2005-rgb/set-safe](https://github.com/swapnilajagunde2005-rgb/set-safe) | **MIT** (1,077 B, **21 `CR`**) | **0★** | ⚠️ **The only film-specific licensed option in the world, and it is one author at 0★.** Read it, do not stake a delivery on it |
| **Script → schedule (where hazards get a date)** | [opengateapp/opengate](https://github.com/opengateapp/opengate) | **GPL-3.0** (35,149 B canonical) | 2★ | ⚠️ **Run alongside, never fork.** Copyleft, and the stripboard is the join key you want |
| **Production planning, most-starred** | [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | **GPL-3.0**, valid — API `NOASSERTION` is a false alarm | **56★ / 12 forks** | ⚠️ Reference and arm's-length integration only — copyleft |
| **MIT pre-production host for a safety module** | [kazim-45/openframe](https://github.com/kazim-45/openframe) | **MIT** (1,067 B) | 6★ | ✅ **Yes — the cheapest permissive place to put the film safety layer**, precisely because it has none |
| **Brazilian NR-1 psychosocial agent** | [leandropericles/hr-nr1-mental-health-agent](https://github.com/leandropericles/hr-nr1-mental-health-agent) | 🔴 **MIT grant + method carve-out** | 1★ | ⛔ **No.** The code is MIT; the **"metodologia FAII"** it implements is explicitly excluded from the grant |
| **Multilingual crew incident reporting** | [aikitpete/multilingual-ehs-reporting-llm](https://github.com/aikitpete/multilingual-ehs-reporting-llm) | ⛔ **PolyForm Strict 1.0.0** | 0★ | ⛔ **No — not open source.** No distribution, no modifications. Exactly the right idea, unusable |
| **The call sheet** (the safety briefing's carrier) | [jjcxdev/callsheet](https://github.com/jjcxdev/callsheet) and four others | ⛔ **NONE — 5 of 5 unlicensed** | 0–1★ | ⛔ **No.** The most useful artefact on the plane and not one implementation can be redistributed |
| **Brazilian NR corpus** | [rrsarq/normas-regulamentadoras-sst](https://github.com/rrsarq/normas-regulamentadoras-sst) | ⛔ **NONE** (channel control: `master/README.md` = 200) | **7★** | ⛔ Not as a dependency. **7★ is the highest engagement of any Brazilian row** — the demand signal is for the *regulations as data*, and nobody licensed them |

### The licence shape of this layer — and it is a new shape for this KB

**Six of the seven genuinely useful artefacts on this plane are blocked by a licence rather than by
missing code.** Two copyleft (GPL-3.0 × 2), one PolyForm Strict, one MIT-with-carve-out, five
unlicensed call-sheet generators, one unlicensed regulation corpus. **The permissive, adoptable set is
entirely generic industrial EHS.**

⇒ **The sellable position is not a platform. It is the adapter**: the mapping from a film production's
own artefacts — script breakdown, stripboard, call sheet, shooting day — onto a generic EHS engine's
hazard, assessment and corrective-action model. **That adapter is roughly a sprint of work, it is
unblocked by any licence because you write it, and nothing like it exists in any region.**

### The reading for an engagement

**Adopt `Autonomous-EHS-Management` (Apache-2.0) or `OpenQMS` (MIT) as the engine; write the film
adapter; keep `opengate` and `OpenShotDesigner` at arm's length for their stripboards.** Do not promise
a client an off-the-shelf set-safety system — **there is one in the world, it is MIT, and it has zero
stars.** The defensible claim is that Globant can produce the *named statutory artefact* — California's
final safety evaluation report, the UK's recorded significant findings, Korea's 작업계획서, Brazil's
PGR psychosocial inventory — from data the production is already generating.

## The advertising clearance & copy-approval platform tier — added 2026-12-08 (pass 80)

> The platform question on this plane is unusual, so read the architecture before the table: **in two
> EMEA countries the "platform" is not software a client buys — it is a private body a client submits
> to.** Clearcast (UK) and the ARPP (France) are the systems of record for whether an ad may air, and
> neither sells a licence. That changes what a vertical platform even means here.

### What exists, by layer

| Layer | System | Who runs it | Licence / access | What it is, and what it means for a build |
|---|---|---|---|---|
| Broadcast pre-clearance, UK | **Clearcast** | Private company owned by the major UK broadcasters | Proprietary; submission portal behind login | The system of record for UK TV copy. **In September 2026 it launched `iClear`, an AI tool co-created with Northell that assesses scripts and assets against the CAP Code, plus `allClear`, a human review service.** |
| Broadcast pre-clearance, France | **ARPP** (`arpp.tv`) | Professional self-regulatory body | Proprietary; `express` and `premium` submission tiers | Mandatory avis before any TV/SMAd airing. 24–72 h. Verdict `favorable` / `à modifier` / `à ne pas diffuser`. |
| Post-hoc adjudication, UK | **ASA** | Self-regulatory, statutory backstop via Ofcom/CMA | Public rulings | Publishes adjudications; **is scaling AI-assisted monitoring to find non-compliant ads without waiting for a complaint**. |
| AI-label compliance, EU | **`discloai`** | Independent, open core | **MIT SDK** + hosted audit backend | The only permissive platform-shaped piece. SDK renders and logs; the **audit log and DPO report are the product**. |
| Platform ad review | **TikTok / Meta / Google ad review** | The platforms | Proprietary, policy-only | A **third gate type**: neither state nor self-regulatory body, and the only one with an open-source helper (`marcelfelixbaur/online-ad-compliance`, MIT). |
| Category qualification, China | **CAC / SAMR + platform metadata checks** | State, executed by platforms | Statutory | Platforms verify the implicit metadata label **on upload** — the gate is enforced inside the distribution platform, not at the advertiser. |

### 🥇 The finding that should change how this tier is pitched

**The gatekeeper became the vendor.** Clearcast — the body whose approval is the thing being sold — now
ships `iClear`, its own AI pre-assessment against the CAP Code (September 2026).

⇒ **This is the SECOND instance of this mechanism in this KB within three passes.** Pass 78 measured a
collecting society **buying the vendor layer outright** on the music performing-rights plane. Pass 80
measures a clearance body **building** it. Different plane, different region, different financing — same
structural move: **the institution that owns the duty's interface integrates forward into the tooling.**

🔴 **The commercial consequence is blunt and must be said to any client before a proposal:** on this
plane the incumbent is not a software vendor to be displaced, it is **the authority whose verdict is the
deliverable**, and it has already taken the obvious product. **A build that competes with `iClear` on
"will this pass the CAP Code?" is competing with the body that decides.** What is *not* taken, and
cannot be, is everything the gatekeeper has no authority over: the **cross-jurisdictional** question
(Clearcast has no view on §17610 or the CAC), the **evidence/retention** question, and the
**machine-readable mark**.

### The licence shape of this layer

Consistent with this file's standing law — **no permissively-licensed turnkey platform exists**, and
here the reason is sharper than usual: the mature systems are not products at all but **adjudicating
bodies**. The open layer is a **web component and an SDK**, one tier below platform. The deepest domain
code on the plane (`augusding/ad-review-agent`, China) **carries no licence**, and the most-starred
(`ekaterina-ya/lastminute_legal`, Russia) is **AGPL-3.0** — engines copyleft or unlicensed, glue MIT,
**for the fourth consecutive measurement in this KB.**

### The reading for an engagement

1. **Do not sell "automated clearance" in the UK or France.** The verdict belongs to Clearcast/ARPP and
   Clearcast now sells the pre-assessment. Sell the **pre-submission screen that reduces resubmissions**,
   which `compose/patterns.md` P221 builds, and say plainly that it is not a clearance.
2. **Sell the cross-jurisdiction matrix**, which no gatekeeper will ever build: one creative, N gates,
   and the **union** of their constraints (`P222`).
3. **Sell the evidence layer.** The `discloai` author's own framing — *"the audit trail is the product;
   the badge is table stakes"* — is the correct read, and it is the same retention/ownership gap the
   `financial` and `healthcare` KBs have both declared open.

## The sports-rights, listed-events & live-sports platform tier — added 2026-12-09 (pass 81)

**This tier closes a gap this file recorded and never measured.** Line 1158 of this file states *"No
open-source sports rights-management or avails system… nothing in it is sports-aware"*, and line 1143 states
that the live-sports broadcast layer *"which every regional broadcaster needs, is served by hobby projects."*
Both are now measured, and **both are confirmed** — with one correction: the *delivery* layer is not hobby
projects, it is three MIT servers with 62,000 stars between them. It is the *rights* layer that is empty.

### The delivery substrate — permissive, enormous, and the surprise of this pass

All verified 2026-12-09 (existence by `git ls-remote`, metadata by `search/repositories`).

| Platform | Licence | ★ | Forks | Default branch | Last push | What it gives you |
| --- | --- | --- | --- | --- | --- | --- |
| https://github.com/ossrs/srs | **MIT** | 29,493 | 5,701 | **`develop`** | 2026-12-07 | Real-time media server: RTMP/SRT/WebRTC/HLS, clustering. Production-grade origin for a live sports feed. |
| https://github.com/bluenviron/mediamtx | **MIT** | 20,872 | 2,512 | `main` | 2026-12-09 | Media-over-QUIC / SRT / WebRTC / RTSP / RTMP server and proxy. The most protocol-complete permissive option. |
| https://github.com/owncast/owncast | **MIT** | 11,740 | 1,207 | **`develop`** | 2026-12-09 | Self-hosted live streaming **with chat**, turnkey. The fastest route to a working free-to-air-equivalent stream. |
| https://github.com/DDVTECH/mistserver | **Unlicense** | 521 | 158 | `master` | 2026-12-07 | OTT-oriented streaming toolkit with web UI and API. **Unlicense = public domain dedication**; permissive, but some clients' counsel treat it as unfamiliar rather than safe. |
| https://github.com/Open-Streaming-Platform/open-streaming-platform | **MIT** | 172 | 36 | `master` | 2024-11-09 | Multi-user streaming platform (Flask + nginx-rtmp). **A GitHub mirror; the primary is `gitlab.com/osp-group/flask-nginx-rtmp-manager`, and both are at the same commit `c80df07` — the mirror is faithful, the project is simply quiet.** |
| https://github.com/AzuraCast/AzuraCast | **AGPL-3.0** | 4,137 | 768 | `main` | 2026-12-08 | Self-hosted radio management with scheduling and playout. **AGPL-3.0 — the network-use clause makes this the wrong base for a hosted client deliverable.** |

⇒ **Correction to this file's own line 1143: the live-delivery layer is NOT hobby projects.** A regional
broadcaster can stand up a compliant free-to-air-equivalent live path on MIT code today. **The hobby-project
claim was right about the wrong layer.**

### The rights layer — measured empty, which is the commercial finding

`gh api search/repositories` on 2026-12-09: **`sports rights management` → 4 repositories, maximum 0★**
(`MainSolutionApS/SportsLadder`, `EnricoPiccin02/Web-Application-Programming-Project`,
`prathm7181/psychic-memory`, `Nagdibyendu/ProfNag` — a leaderboard tool, a student web-app project, a
piracy-risk note and an unrelated personal repo). **`listed events broadcasting` → 5. `anti-siphoning` → 3.
`blackout restrictions broadcast` → 0.**

⚠️ **And one of those four is not even code.** `prathm7181/psychic-memory` is indexed live by
`search/repositories` (`total=1`, pushed 2026-04-06) but `git ls-remote` returns **0 refs**, with positive
controls in the same run returning 1. The tell is in the search response itself: **`size: 0`** — a
repository created and never pushed to. ⇒ **The honest count for `sports rights management` is three
repositories and one empty record. The plane is emptier than the census number says.**

**There is no open-source sports-rights, avails, eligibility or signal-sharing platform. Not a weak one — none.**
The proprietary tier that occupies it: **Rightsline**, **FADEL** (IP rights and royalty reporting),
**Imagen** (rights-managed video archives and licensing portals), **KORE Software** (sponsorship/rights
tracking inside a CRM, cited at 700+ organisations), **ONEcompact** (CRM for rights owners), and
**ScorePlay** (reported to have raised USD 13 M to automate media-rights distribution). None publishes an
avails or eligibility feature comparison, and all of it is closed.

### The licence shape of this tier — read before choosing

The pattern this KB has recorded on 20 planes repeats **with one inversion**:

- **Delivery/infrastructure: permissive and strong.** MIT at 29k, 20k and 11k stars. *Unusually* strong —
  on most planes the platform tier is the copyleft one.
- **Measurement/data: permissive and strong.** MIT/BSD/Apache/CC0 (`repos/foundations.md`, pass 81).
- **Standards: licence-defective.** All three IPTC sports repositories are unlicensed or seven years stale.
- **Rights/obligation: absent.** 4 repos, 0★.

⇒ **The plane is permissive at both ends and empty in the middle, and the middle is the only part the law
cares about.** That is a greenfield build on a solid substrate — the most favourable shape a studio can be
handed, and the opposite of pass 79's plane, where the substrate was the problem.

### The reading for an engagement

1. **Build the eligibility determination, not the player.** The feed is solved by `ossrs/srs` or
   `bluenviron/mediamtx` for free. What nobody has is the system that answers *"may we broadcast this
   fixture, in this territory, on this platform, exclusively?"* — see `compose/patterns.md` **P226-P228**.
2. **Do not sell "automated clearance."** Exactly as on pass 80's advertising plane, the determination
   belongs to a regulator (Ofcom) or a statutory broadcaster (Prasar Bharati). Sell the **pre-submission
   screen plus the evidence trail**; say plainly it is not the determination.
3. **Avoid `AzuraCast` for hosted client work** (AGPL-3.0 network clause) and raise `mistserver`'s
   **Unlicense** with counsel early — it is permissive, but it is the one licence on this tier a client's
   legal team is likely to have no policy for.
4. **Treat the delivery tier's `develop` default branches as an operational detail**: `ossrs/srs` and
   `owncast/owncast` both default to `develop`, so pinning "main" in a build script silently fails.

## The participations, residuals & royalty-reporting platform tier — added 2026-12-09 (pass 82)

The question this tier answers: **when a client must tell a performer, author or label what their work
earned, what real system can it be customised on?** Every licence below was read by bytes this pass; every
star and push date comes from one `search/repositories` batch on 2026-12-09.

### The customisable platforms — real systems, verified licences

| Platform | Repo | Licence (verified by bytes) | Stars / forks | Age | What it is, and what it is missing |
|---|---|---|---|---|---|
| **Django Music Publisher** | [`matijakolaric-com/django-music-publisher`](https://github.com/matijakolaric-com/django-music-publisher) | MIT — 1,077 B raw → 1,032 B norm | 98 / 61 | created 2018-07-22, pushed 2026-11-08 | **The Odoo of this plane.** Music metadata, **batch CWR works registration, royalty processing** and data distribution, on Django. 8 years old, 61 forks, 1 open issue. ⛔ Music publishing only — no audiovisual residuals model |
| **The Label Office** | [`wrklst/label-office`](https://github.com/wrklst/label-office) | MIT — 1,086 B raw → 1,032 B norm | 4 / 0 | created 2026-11-18, pushed 2026-12-07 | Laravel/Inertia/React back office for independent labels: **imports distributor statements, splits income by contract**, handles Zebralution, Bandcamp and neighbouring-rights report formats. ⚠️ Three weeks old, already renamed once (`T112`), 0 forks |
| **Stardust Distro** | [`daddykev/stardust-distro`](https://github.com/daddykev/stardust-distro) | MIT — 1,073 B raw → 1,032 B norm | 15 / 9 | pushed 2025-09-03 | npm-installable **distribution** platform — the upstream that emits the deliveries a statement later reconciles against |
| **Stardust DSP** | [`daddykev/stardust-dsp`](https://github.com/daddykev/stardust-dsp) | MIT — 1,073 B raw → 1,032 B norm | 7 / 6 | pushed 2025-09-03 | npm-installable **DSP** — lets a studio stand up the *paying* side in a test rig, which is how you validate a reporting pipeline without a real platform's data |
| **DDEX Workbench** | [`daddykev/ddex-workbench`](https://github.com/daddykev/ddex-workbench) | MIT — 1,065 B raw → 1,032 B norm | 20 / 4 | pushed 2026-11-21 | DDEX **validation** platform, web UI + API — the conformance gate to put in front of any statement feed |
| **DDEX Suite** | [`daddykev/ddex-suite`](https://github.com/daddykev/ddex-suite) | MIT — 1,073 B raw → 1,032 B norm | 72 / 4 | pushed 2026-11-27 | High-performance DDEX XML **builder and parser** with native bindings, 42,076 KB — the library layer under all of the above |
| **DDEX for Ruby** | [`sshaw/ddex`](https://github.com/sshaw/ddex) | ⛔ **NO LICENCE FILE** — 11 paths × 2 branches probed; `search/repositories` agrees (`NONE`) | 61 / 42 | created 2013-07-15, pushed 2025-12-07 | 12-year-old DDEX serializer with 42 forks. **The plane's second-most-adopted library and a client cannot legally use it.** Ask the maintainer for a licence before designing it in |

### ⚠️ The concentration this table hides

**Six of the seven rows belong to two accounts.** `daddykev` owns four of them (★122 across five on-plane
MIT repositories); the rest are single-maintainer projects with 0–61 forks. There is no foundation, no
consortium and no vendor behind any of it. ⇒ **Name the bus factor in the proposal.** The mitigation is
cheap and real: all six licensed rows are MIT, so a fork is permitted and costs nothing but ownership.

### ⛔ What does not exist in this tier, stated plainly

There is **no open-source audiovisual participations-and-residuals platform.** Not a weak one — none.
`participations residuals` returns two repositories and both are false positives (petroleum engineering; a
student statistics project); `residuals film television`, `profit participation film`,
`performer remuneration` and `rights management audiovisual` all return **exact zero**, against a working
negative control. There is no OpenMRS, no Moodle and no Odoo of film residuals.

⇒ **For an audiovisual engagement this tier supplies the *shape* and none of the *code*: take
`django-music-publisher`'s contract-and-split model and `ddex-workbench`'s validation gate as the reference
architecture, and build the residuals model. `compose/patterns.md` P231–P235 are written that way.**

### The reading for an engagement

1. **Music client, publishing side** → start from `django-music-publisher`. It is the only maintained,
   permissive, multi-year system on the plane that already does CWR registration and royalty processing.
2. **Music client, label side** → `label-office` is the right shape and three weeks old. Fork it, expect to
   own it, and budget accordingly.
3. **Audiovisual client** → there is nothing to customise. Price new build, and use the open stack only for
   the validation and ingest layers.
4. **Any client** → do not put `sshaw/ddex` in a delivery without a licence grant, however convenient its
   42 forks make it look.

---

## Pass 83 (2026-12-09) — legal-deposit & archiving platforms: real running systems, and the one that is actually workflow software

All rows verified **2026-12-09** (existence by `git ls-remote`, stars/SPDX/`pushed_at` by
`gh api search/repositories`, licence by **reading the file**). These are the Odoo-equivalents
of this plane — systems a national library, broadcaster or publisher group already runs, that
an agentic layer can be built on top of.

| Platform | Repo | ★ / forks | Licence, MEASURED | Last push | What it actually is | Can Globant build on it? |
|---|---|---|---|---|---|---|
| **NetarchiveSuite** | `github.com/netarchivesuite/netarchivesuite` | 23 / **24** | **LGPL-2.1-or-later**, declared in 816 B of prose; badged NOASSERTION | 2026-12-03 | The only purpose-built **national legal-deposit curation suite**. Co-owned by the Royal Danish Library, the National Library of France and the Austrian National Library. Harvest definitions, scheduling, bit-preservation, QA. | 🟡 **Yes, with care.** LGPL permits dynamic linking and keeps modifications to the suite itself open. Get the grant confirmed in writing — the licence is a hand-written statement, not canonical text. |
| **W3ACT** | `github.com/ukwa/w3act` | 21 / — | **Apache-2.0** (10,464 B, complete and operative, reflowed; `sha256ns=f6393a6d0d2b`) | 2024-01-30 | **The closest thing to legal-deposit workflow software that exists in the open.** The UK Web Archive's target selection, licensing/permission and curation tool — it carries the NPLD crawl-permission model. | 🟢 **Yes — best single starting point on the plane.** Apache-2.0, operative sections verified. ⚠️ ~2 years since last push: budget for dependency work. |
| **Shine** | `github.com/ukwa/shine` | 44 / — | **Apache-2.0** (11,357 B, `sha256ns=ddacef491153` — authoritative text minus trailing newline) | 2020-06-03 | SOLR-powered exploration UI over a web archive. The researcher-facing front end of the UK Web Archive. | 🟡 **As a reference design.** Permissive and clean, but 2020 — treat as a blueprint for a modern search layer, not as a dependency. |
| **ArchiveBox** | `github.com/ArchiveBox/ArchiveBox` | 29,181 / 1,648 | **MIT, 1,070 B — canonical exactly** | 2026-12-09 | Self-hosted archiving platform: URLs in, WARC + PDF + screenshot + full text out. Docker-native. | 🟢 **Yes, unreservedly.** The plane's only large-community permissive platform, pushed today. The default choice for a client-side archive. |
| **OpenWayback** | `github.com/iipc/openwayback` | 532 / **319** | **Apache-2.0** (10,273 B, operative sections all verified present) | **2024-01-03 ⚠️** | The Java replay stack that many national libraries still run in production. 319 forks = deployed, not admired. | 🟡 **Only to integrate with an incumbent.** ~2 years stale and superseded by `pywb`/`wabac.js`. If the client already runs it, wrap it; do not start here. |
| **dpaviser QA tool** | `github.com/kb-dk/dpaviser-qa-tool` | 0 / — | **Apache-2.0** (11,358 B; `sha256ns=a049d520f910` — the `{}`-appendix variant, legally identical) | 2021-07-01 | Quality assurance for the **digital legal deposit of Danish newspapers**. A real deposit-QA implementation against a real national duty. | 🟡 **As a worked example.** 0★ and 2021, but it is the only open implementation of deposit-side QA found, and Apache-2.0. Read it, do not depend on it. |
| **MPT** (minimum preservation transfer) | `github.com/britishlibrary/mpt` | 14 / — | **Apache-2.0 — 11,358 B / 1,581 w / 202 l, BYTE-IDENTICAL to `apache.org`** | 2023-07-10 | The British Library's utility for staging files and calculating/validating checksums for preservation transfer — i.e. the **ingest-integrity step of a deposit**. | 🟢 **Yes.** Small, permissive, and the only row in this KB whose licence file is byte-identical to the issuing authority's own text. |
| **BagIt / Bagger** | `github.com/LibraryOfCongress/bagit-java`, `github.com/LibraryOfCongress/bagger` | 82 / 145 | **NOASSERTION** — `bagit-java` 3,236 B, `bagger` 40,873 B, both titled "License for BAGIT Library (BIL)"; US Government work | 2024-02-29 / 2023-01-09 | **BagIt** is the packaging-and-transfer format for handing a deposit to an institution. `bagger` is its desktop GUI. | 🟡 **Yes on the format, read the file on the code.** The format is a de-facto standard for deposit transfer. The 40,873 B composite licence file needs a lawyer's eye, not a badge. |
| **Concordia** | `github.com/LibraryOfCongress/concordia` | 175 / — | **NOASSERTION** — 1,327 B, **US Gov public domain (17 U.S.C. §105) + CC0 worldwide** | 2026-12-08 | Crowdsourced transcription/tagging platform, running in production as *By the People*. Pushed yesterday. | 🟢 **Yes — and it is the MOST permissive row in this table.** See `T123`: the NOASSERTION badge here means public domain, not risk. |
| **NPLD Player** | `github.com/min2ha/npld-player` | 0 / — | **MIT, 1,071 B** — `Copyright (c) 2021 UK Web Archive` | 2024-09-23 | A **locked-down browser for reading-room-only access to Non-Print Legal Deposit content** — the software embodiment of the UK 2013 Regulations' access restriction. | 🟡 **As the pattern, not the product.** 0★ and in a personal namespace, but it is the only open implementation of a *statutory access limitation* on this plane. |

**11 platforms, 11 real repos, every licence read.** No row in this table is a placeholder.

### The licence shape of this layer — read before choosing

🟢 **Unlike every creative plane in this KB, the PLATFORM layer here is permissive and the
CAPTURE layer is copyleft — the inverse of this file's standing finding.** The turnkey
systems (`ArchiveBox` MIT, `w3act`/`shine`/`mpt`/`dpaviser-qa-tool`/`openwayback` Apache-2.0)
are buildable; the modern capture engines (`browsertrix-crawler`, `archiveweb.page`,
`browsertrix`, `wabac.js` — all **AGPL-3.0**; `pywb` GPL-3.0) are not. 📌 **So the
architecture is forced, and it is a good architecture anyway: permissive platform + permissive
format libraries (`warcio` Apache-2.0, `py-wacz` MIT), with the AGPL crawler invoked as a
containerised subprocess across a process boundary. Never link it; never embed it in a
service you license to the client.**

### ⚠️ The gap this table makes visible

Every platform above sits on the **library's** side of the duty. **There is no open platform
for the party that OWES the deposit.** A publisher in Chile must push two copies within 30
days over FTP; a broadcaster in France is captured passively by INA; a US serial publisher
must respond to a demand notice; a UK publisher may apply for an embargo under Regulation 25.
**Not one of those four workflows has an open implementation** — `w3act` is the nearest, and
it models permissions from the *library's* point of view. 🔵 **That is the plane's commercial
opening, and it is stated as a measured absence, not a hunch: see `T120` (366× ratio) in
`agents/top.md` and the four mechanisms in `intel/market.md`.**

## Pass 84 (2026-12-09) — asset-level rights platforms: **real systems that already hold the metadata, and which of them you can legally build on**

The question for this plane is not "which DAM is best" but **which running platform already
parses IPTC/XMP, so that an opt-out or synthetic-content declaration can be enforced at the
point of ingest and publication**. All verified **2026-12-09**; licences byte-read.

| Platform | Repo | Licence (measured) | ★ | Forks | What it is | Build-on verdict |
|---|---|---|---|---|---|---|
| PhotoPrism | [photoprism/photoprism](https://github.com/photoprism/photoprism) | **AGPL-3.0** (33,824 B / 5,377 w / 646 l) | 40,528 | 2,349 | AI-powered photo library with full metadata indexing | 🔴 **AGPL — network copyleft. Fine for internal, hostile for a hosted client product** |
| Aves | [deckerst/aves](https://github.com/deckerst/aves) | **BSD-3-Clause** | 5,640 | 273 | Android gallery **and metadata explorer** (Flutter) | 🟢 **Permissive; the best mobile-side metadata inspector measured** |
| Apache Tika | [apache/tika](https://github.com/apache/tika) | **Apache-2.0** | 4,185 | 1,054 | Metadata/text extraction for 1,000+ formats | 🟢 **The ingest-side workhorse** |
| Damselfly | [Webreaper/Damselfly](https://github.com/Webreaper/Damselfly) | GPL-3.0 | 1,803 | 94 | Server-based photo management + indexing | 🟡 Self-hosted only |
| Openverse | [WordPress/openverse](https://github.com/WordPress/openverse) | **MIT** (1,066 B) | 1,017 | 400 | Search engine for **openly-licensed** media; monorepo | 🟢 **The reference model for licence-aware search at scale** |
| MetaWatch v2 | [iptc/metawatch](https://github.com/iptc/metawatch) | **MIT** | 0 | 0 | **IPTC's own** crawler measuring photo-metadata survival on news sites | 🟢 **Adopt as-is for a client baseline** |
| ODRL PAP | [SEAMWARE/odrl-pap](https://github.com/SEAMWARE/odrl-pap) | **Apache-2.0** | 16 | 6 | Compiles ODRL policy → **Rego for Open Policy Agent** | 🟢 **The enforcement point: policy becomes a runtime decision** |

### The one platform-level insight

⇒ ***!!! **THE MOST CAPABLE PLATFORM ON THIS PLANE (PhotoPrism, 40,528★) IS **AGPL-3.0**, AND
THE PERMISSIVE ONES ARE EITHER MOBILE CLIENTS (Aves), LIBRARIES (Tika) OR SEARCH FRONT-ENDS
(Openverse). THERE IS NO PERMISSIVELY LICENSED SERVER-SIDE DAM ON THIS LIST.*** !!!*** 📌
**Consequence for a studio: do not propose "fork a DAM". Propose a POLICY LAYER —
`odrl-pap` + Open Policy Agent for the decision, Tika for ingest parsing, `c2pa-rs` for the
signed declaration — that sits BESIDE whatever DAM the client already runs (including the
proprietary ones). That composition is fully permissive and does not inherit AGPL.**

⚠️ Previously covered in this KB and deliberately not repeated here: ResourceSpace, Pimcore,
Nuxeo, Phraseanet (see earlier passes; `ResourceSpace` scores **51** in this KB's own census).
⚠️ **The 2026 vendor landscape for ERP/CRM-style suites did NOT yield any MIT/Apache platform
combining DAM with business suites** — searched and not found; Apache OFBiz (Apache-2.0) is ERP
with no media-metadata layer, and AtroDAM/Phraseanet are GPL. **Stated as a measured negative
rather than left silent.**

## Pass 85 (2026-12-09) — catalogue & quota platforms: **real running systems that already hold the field the law counts, and the licence that decides whether you may deliver on them**

The "Odoo for ERP" equivalent on this plane is not a compliance product — **no compliance product
exists, open or otherwise, that this pass could find**. What exists is a mature catalogue-modelling
tier you can deploy today, plus the data services the regulator itself depends on.

### Tier 1 — deployable catalogue platforms (hold `production country` per title)

| Platform | Repo / home | Licence | ★ | Deployable today? | What it gives you on this plane | Delivery constraint |
| --- | --- | --- | --- | --- | --- | --- |
| **Jellyfin** | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | **GPL-2.0** | 60,315 | ✅ yes, mature | The most complete open library model: per-title production locations, editions, collections, and a user-facing catalogue to demonstrate *prominence* against | 🔴 Copyleft. Fine to **deploy and operate**; a modified distribution must be released |
| **Kodi** | [xbmc/xbmc](https://github.com/xbmc/xbmc) | **GPL-2.0** | 21,601 | ✅ yes, mature | Scraper framework + library schema — the reference for how nationality is actually populated | 🔴 Copyleft |
| **MediaCMS** | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | **AGPL-3.0** | 5,209 | ✅ yes | **The only one that models a SERVICE's own catalogue** rather than a private collection — the right starting shape for a VOD provider | 🔴 **AGPL: network use triggers the source obligation.** The most restrictive option here |
| **Radarr / Sonarr** | [Radarr/Radarr](https://github.com/Radarr/Radarr) · [Sonarr/Sonarr](https://github.com/Sonarr/Sonarr) | **GPL-3.0** | 14,973 / 17,995 | ✅ yes, mature | Film- and series-level catalogue **with acquisition state** — the closest open model to an avails-aware catalogue | 🔴 Copyleft |
| **Tvheadend** | [tvheadend/tvheadend](https://github.com/tvheadend/tvheadend) | **GPL-3.0** | 3,599 | ✅ yes | Channel + EPG model: the **linear-service** side of the same duty (broadcast quotas, not just VOD) | 🔴 Copyleft |

### Tier 2 — permissive pieces you may ship inside a client deliverable

| Component | Repo | Licence (byte-verified) | ★ | Use it for | Honest limit |
| --- | --- | --- | --- | --- | --- |
| **Frictionless** | [frictionlessdata/frictionless-py](https://github.com/frictionlessdata/frictionless-py) | **MIT** — 1,097 B | 862 | Declaring the catalogue extract as a typed Data Package and failing the build when a required field (e.g. `production_country`) is missing | Generic; knows nothing about audiovisual law |
| **iptv-org/epg** | [iptv-org/epg](https://github.com/iptv-org/epg) | **Unlicense** | 3,605 | Linear schedule acquisition for the broadcast-quota side | **No nationality field** |
| **Excludarr** | [haijeploeg/excludarr](https://github.com/haijeploeg/excludarr) | **MIT** — 1,075 B | 230 | A working reference for diffing your catalogue against a provider catalogue | Driven by third-party data |
| **AVMSD evidence scaffold** | [Double-FW/…-AVMSD-](https://github.com/Double-FW/The-Audiovisual-Media-Services-Directive-AVMSD-) | **MIT** — 1,066 B | 1 | **The package TEMPLATE**: dated legal status, typed duty routes, record schemas, a validator as the gate, `AGENTS.md` bounding agent authority | 🔴 Implements **Article 7**, not Article 13 |

🔴 **Do NOT build the assertion layer on [sodadata/soda-core](https://github.com/sodadata/soda-core)**
(2,469★). Its `main/LICENSE` is **Elastic License 2.0** (3,804 B, verified 2026-12-09) behind a
`NOASSERTION` badge, and ELv2 forbids providing the software to third parties as a managed
service — which is what a quota-reporting engagement is.

### Tier 3 — the data services the duty is actually audited against (neither open nor replaceable)

| Service | Operator | Openness | What it holds | Why it matters |
| --- | --- | --- | --- | --- |
| **LUMIERE VOD** | European Audiovisual Observatory (Council of Europe) | 🟡 Public, **Excel download, no API found**; page states it is **"managed on a best-effort basis"** | 68,000+ European films, 30,000+ European TV season titles, 1,200–1,300 VOD catalogues across 31 countries | **The reference directory for the European-works denominator** |
| **VOD Dashboard** | European Audiovisual Observatory | 🟡 Excel download | Aggregate catalogue shares: **46%** European works of films + TV season titles on VOD (2024 data) vs **32%** for **EU27** works at 1 June 2024 — **two definitions, not comparable** | The published numbers a client's own figure will be read against |
| **JustWatch** | JustWatch (private) | 🔴 Commercial | Live catalogue composition per service per country | 🔴 **The 2025 Observatory report's catalogue charts are sourced from JustWatch** — the regulator's own measurement rides a private spine, and the only open code on this plane is client code for it |
| **Tela Brasil** | Brazilian public sector | 🟢 Free to view | 500+ free Brazilian films; launched **30 May 2026** | A state-built *supply-side* answer to a quota rather than a reporting duty — the only one of its kind measured on this plane |

⇒ 🥇 **The platform conclusion for an engagement: deploy Tier 1 to hold the catalogue, ship Tier 2
as the client's own licensed deliverable, and treat Tier 3 as the thing you must reconcile against
but cannot buy your way out of.** The client cannot purchase its compliance number, cannot
reproduce the regulator's, and must defend its own — which is a recurring measurement engagement,
not a licence sale.

## Pass 86 (2026-12-09) — trust & safety platforms: **the first time this KB can name a self-hostable, Apache-2.0, end-to-end vertical platform with named production users on the very plane a regulator audits**

The M&E equivalent of Odoo-for-ERP on this plane is **ROOST**: two Apache-2.0 systems that split
cleanly into the machine half and the human half of a removal-order pipeline. Both were byte-read
on 2026-12-09 and both carry **canonical** Apache-2.0 (sha256ns `ddacef491153`, 11,357 B / 1,581 w / 201 l).

| Tier | Platform | Repo | License | Stars | Customisable with AI on top? | Honest limit |
|---|---|---|---|---|---|---|
| **Tier 1 — adopt** | **Osprey** (rules engine + investigation console) | [roostorg/osprey](https://github.com/roostorg/osprey) | Apache-2.0, canonical | 518 | ✅ Yes — rules are written in its own language (**SML**) and extended with **user-defined functions**; a UDF is the natural place to call a classifier or an agent | No statutory clock. No per-order evidence record. Originated at Discord, so its primitives are chat/social events, not broadcast assets. |
| **Tier 1 — adopt** | **Coop** (review & moderation console) | [roostorg/coop](https://github.com/roostorg/coop) | Apache-2.0, canonical | 155 | ✅ Yes — REST **and** GraphQL APIs; routing and automatic enforcement are configurable | Created 2026-02-06, so **ten months old**. Its own README calls it "undergoing active development". |
| **Tier 2 — template** | Coop integration package | [roostorg/coop-integration-example](https://github.com/roostorg/coop-integration-example) | Apache-2.0, canonical | 4 | — | A reference package, not a product. |
| **Tier 2 — substrate** | Hasher-Matcher-Actioner (in Meta's monorepo) | [meta/ThreatExchange](https://github.com/meta/ThreatExchange) | **BSD-3-Clause by byte-read**, badge NOASSERTION | 1,422 | ✅ Yes — HMA is designed to be driven by your own match/action policy | ⚠️ Monorepo: I read the **root** `LICENSE` only and did **not** check for per-subdirectory licences, which is the normal case for monorepos (`G86-10`). |
| **Tier 3 — the thing you must reconcile against, and cannot buy** | The **GIFCT shared hash database** | — (not a repository) | Membership terms **not verified** | — | — | 🔴 **`G86-9`: whether a Globant-built system can obtain GIFCT membership or database access is the commercial hinge of this plane and I did not establish it.** The software is free; the *corpus* may not be reachable. |
| **⛔ Not adoptable** | Pigeon (open-weight safety models → Coop/Osprey) | [roostorg/pigeon](https://github.com/roostorg/pigeon) | **No licence file at 8 paths** | 2 | — | The bridge between the licensed engines and the open-weight models is the **one unlicensed repo in the organisation**. |

### Why this tier shape is different from every previous pass

Every compliance plane this KB has measured ended with "the adoptable pieces sum to 0★ and 0
forks". **This one does not.** Osprey + Coop + the integration example = **677★ / 138 forks of
canonical Apache-2.0**, pushed within 24 hours of this pass, with production users named in their
READMEs (Bluesky, Discord, Matrix.org / Notion, Kyodo, Musubi, UpScrolled — **self-declared,
`G86-5`**).

⇒ **The engagement is therefore not "build the moderation platform". That is done, it is free, and
a client who buys it from a vendor is overpaying.** The engagement is the layer above it:

1. the **per-jurisdiction statutory clock** (1 h EU / 3 h India / 24 h Australia / no order needed in Brazil / 48 h US for the *other* content class),
2. the **evidence record** that survives a regulator asking "prove this specific order was met",
3. the **routing** that applies the right clock to the right content class in the right country.

None of the three exists in any repository measured this pass. **That is the whole opportunity, and
it is a recurring measurement-and-defence service, not a licence sale** — the same conclusion
this KB reached on the quota plane in pass 85, arrived at from an entirely different direction.

## Pass 87 (2026-12-09) — findability platforms: **real running systems that already hold the channel order — and the one category that does not exist anywhere, which is the product**

> The Odoo-equivalents for this plane are media servers and DVB backends: systems that already model a
> channel list, a channel *number*, and an EPG. The prominence obligation is a constraint **on an ordering
> these systems already compute**, which is why they are the right place to prototype.

| Platform | ★ | Licence | Last push | Why it is the right starting point | Copyleft risk for a client build |
|---|---|---|---|---|---|
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | 60,319 | GPL-2.0 | 2026-12-08 | A complete, self-hostable media server with its own client UIs on **Android TV, Fire TV, Roku, webOS and Tizen** — the same five surfaces the regulators name. Prototype an ordering policy here and you can see it on the actual devices. | 🔴 GPL-2.0. Fine for an internal audit rig; **do not fork it into a client-branded product** without review. |
| [tvheadend/tvheadend](https://github.com/tvheadend/tvheadend) | 3,599 | GPL-3.0 | 2026-12-07 | Models **LCN** (logical channel number) natively — the oldest prominence instrument there is, and still the one Italy's regime is built on. | 🔴 GPL-3.0. |
| [Chinachu/Mirakurun](https://github.com/Chinachu/Mirakurun) | 798 | **Apache-2.0** | 2026-11-24 | Japan's ISDB tuner server. **Permissive**, and the APAC-native half of the stack. LICENSE byte-read: 11,558 B = canonical + CRLF (`T160`). | 🟢 Apache-2.0. |
| [l3tnun/EPGStation](https://github.com/l3tnun/EPGStation) | 651 | **MIT** | 2026-12-05 | The recording/EPG front end that runs on Mirakurun. **1,068 B canonical MIT.** Together with Mirakurun this is the only fully permissive end-to-end channel+EPG stack measured on the plane. | 🟢 MIT. |
| [DVBProject/DVB-I-Reference-Client](https://github.com/DVBProject/DVB-I-Reference-Client) | 74 | **MIT** | 2026-11-17 | The reference implementation of **DVB-I service lists** — the standardised way to *publish* a channel list, including its order, to a TV. If a regulator ever demands a machine-readable channel ordering, this is the format it will be in. | 🟢 MIT. |
| [DVBProject/DVB-I-Reference-CSR](https://github.com/DVBProject/DVB-I-Reference-CSR) | 14 | **MIT** | 2025-09-23 | The Central Service Registry: how a device *discovers* which service lists exist. | 🟢 MIT (canonical, 1,070 B — this pass's control file). |
| [paulhiggs/dvb-i-tools](https://github.com/paulhiggs/dvb-i-tools) | 13 | **BSD-2-Clause** | **2026-12-09** | A **validator** for service lists and content-guide queries. Pushed on the day of this pass. 🥇 **The only compliance-shaped tool on the plane, and it validates the *document*, never the *screen*.** | 🟢 BSD-2. |
| [HbbTV-Association/ReferenceApplication](https://github.com/HbbTV-Association/ReferenceApplication) | 90 | **MIT** | 2026-03-03 | The broadcast-app surface where an EMEA "red button" prominence requirement actually lands. ⚠️ File is `LICENCE`, not `LICENSE`. | 🟢 MIT. |
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 333 | GPL-3.0 | 2026-11-28 | Broadcast MAM + playout automation, EBU Core catalogue. ⚠️ **Resolves an open question: web sources could not state its licence — it is GPL-3.0, measured.** | 🔴 GPL-3.0. |
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 5,209 | **AGPL-3.0** | 2026-12-05 | Video CMS with its own catalogue and featured/front-page ordering. ⚠️ **Also resolves an unknown: AGPL-3.0, measured — the network-copyleft case, the single worst licence class for a hosted client deliverable.** | 🔴🔴 AGPL-3.0. |
| [5G-MAG/rt-dvb-i-service-list-registry](https://github.com/5G-MAG/rt-dvb-i-service-list-registry) | 0 | NOASSERTION | 2026-10-21 | The newest service-list registry implementation. ⚠️ **Bespoke "5G-MAG Public License (v1.0)" (`T165`) — not SPDX, needs legal review.** | ⚠️ Unknown class. |

### 🔴 The category that does not exist — and it is the product

Searched and **not found, anywhere, under any licence**:

1. **A prominence auditor.** Point it at a device, get back "required app `iview` found at row 1, position 3;
   required app `10` NOT VISIBLE without scrolling; evidence: `screenshot-2026-12-09.png`".
   Nearest existing thing: `paulhiggs/dvb-i-tools`, which validates a **service-list XML document** — a
   different object from the **rendered home screen** the regulator actually looks at.
2. **A jurisdiction rule-pack.** The Australian five-app set, the UK's designated-app list and tile-position
   test, Germany's §84 ranked public-value list, Canada's outcome metrics — as data, versioned, diffable.
   **No repository holds any jurisdiction's required-app list in machine-readable form.**
3. **A device-farm harness that is not archived.** The only platform-vendor harness,
   `rokudev/automated-channel-testing`, is **archived** (`archived: true`, 87★).

⇒ **The whole opportunity is here, and it is the same conclusion this KB reached on the quota plane (pass 85)
and the dose plane in healthcare (`c28`), arrived at from a third direction: the deliverable is a recurring,
defensible MEASUREMENT SERVICE, not a licence sale.** The substrate to build it is permissive and alive
(MIT/BSD/Apache: DVB-I client, dvb-i-tools, Mirakurun, EPGStation, Appium, PaddleOCR). The rig is
`compose/patterns.md` `Pattern 258`; the rule-pack is `Pattern 263`.

## Pass 88 (2026-12-09) — ad-eligibility platforms: **the two ends are real, self-hostable and licensed at opposite poles — and the product in the middle does not exist in any forge, under any licence**

### Real running systems you can customise, verified 2026-12-09

| Platform | What it is | Licence | ★ | Self-host | Where it sits on this plane |
|---|---|---|---|---|---|
| **[Open Food Facts](https://github.com/openfoodfacts/openfoodfacts-server)** (Product Opener) | A 3M+ product food database with the nutrient-profile arithmetic built in, plus `robotoff` for prediction | **AGPL-3.0** (code) / **ODbL** (data) | 1,225 | ✅ | **The only open system on earth that already computes a nutrient-profile score from a nutrition panel at scale.** This is the plane's Odoo. |
| **[beCPG](https://github.com/becpg/becpg-community)** | Open-source PLM for food, beverage and cosmetics: formulation, nutrition calculation, labelling, regulatory | **LGPL-3.0-or-later** (read from a 701 B notice; GitHub shows NOASSERTION) | 33 | ✅ (Alfresco-based) | Where a manufacturer's own formulation data lives — i.e. the authoritative input to the eligibility decision, upstream of any public catalogue. |
| **[Prebid Server](https://github.com/prebid/prebid-server)** | Server-side header-bidding auction | **Apache-2.0** | 596 | ✅ | **The enforcement point.** A per-jurisdiction eligibility module belongs here, as a request-time filter on `bcat`/`cattax`. |
| **[Prebid.js](https://github.com/prebid/Prebid.js)** | Client-side auction | **Apache-2.0** | 1,624 | ✅ | Enforcement for owned-and-operated inventory; also where a publisher-side block list is testable. |
| **[Revive Adserver](https://github.com/revive-adserver/revive-adserver)** | Direct-sold ad serving, campaign & daypart scheduling | **GPL-2.0** | 1,528 | ✅ | The only open platform that natively models **dayparting** — which is exactly the shape of the UK 9pm watershed and Korea's 17:00–19:00 window. Copyleft, and a 2000s architecture. |
| **[IAB Tech Lab Taxonomies](https://github.com/InteractiveAdvertisingBureau/Taxonomies)** | Content / Ad Product / Audience taxonomies | **NONE — no licence file on any branch** | 231 | n/a (data) | The category vocabulary. Not a platform; included because every platform above expects it and none of them can lawfully redistribute it with confidence. |

### 🔴 The category that does not exist — and it is the product

**There is no open-source platform, anywhere, that takes (product, creative, audience, jurisdiction, time)
and returns a lawful/unlawful verdict with an evidence trail.** Measured, not assumed: eleven quoted queries
returning zero (see `agents/top.md` pass 88), including `"blocked advertiser categories"` → 0 and
`"ad product taxonomy"` → 0.

What exists instead is a **three-piece hand assembly**:

1. **Score the product.** Open Food Facts (AGPL) or beCPG (LGPL) for the nutrition panel → `Reyanda/uknpm`
   (0★, no licence) for the UK NPM arithmetic, or re-implement the regional threshold yourself.
2. **Classify the creative and the placement.** `IABTechLab/iab-mapper` (BSD-2-Clause) +
   `gbesse/jev-brandsafety` (MIT) for context; nothing open for creative-level product-category detection.
3. **Enforce.** Prebid Server (Apache-2.0) `bcat` on programmatic; Revive (GPL-2.0) dayparting on direct-sold;
   nothing at all for broadcast traffic systems (see pass 25 — that plane's platforms are proprietary).

🔵 **The licence geography of that assembly is the constraint, not the code.** Step 1 is **AGPL or LGPL or
unlicensed**, step 3 is **Apache-2.0 or GPL-2.0**. A hosted eligibility service built on Open Food Facts
code is a network service over AGPL software. The ODbL **data** is separately and additionally restrictive:
a derived database must be shared alike. ⇒ **For client delivery, call Open Food Facts over its API or use
the Apache-2.0 Dart client rather than vendoring Product Opener, and keep the regional arithmetic in your
own clean-room module — which is also the only piece a client will want to own.**

### What a vertical build looks like, concretely

- **Publisher / broadcaster (UK, EMEA):** Prebid Server + an eligibility module + the ASA/CAP definitions as
  rules-as-data. The 250-employee threshold in the UK regulations means the *advertiser's* headcount is an
  input — so the module needs an advertiser register, not just a product score.
- **Retail media network (LATAM):** the determinant is the **warning seal**, not a score — Chile and
  Argentina gate on "does this product carry ≥1 seal", which is a **boolean already printed on the pack**
  and already in Open Food Facts for many SKUs. Cheaper to implement than the UK NPM, and it is the same
  boolean in both countries.
- **Platform / marketplace (APAC):** Korea's and Singapore's duties attach to **time windows** and
  **beverage grade** respectively; Revive's daypart model or a scheduling layer is the fit, and
  `SE0831/yakkihou-checker` (MIT) is the only existing open starting point for Japanese ad-copy screening.

## Pass 89 (2026-12-09) — age-assurance platforms: **the only white-label age-verification system in the world is published by a regulator, and it is copyleft**

> Real, running systems to start from and add an agentic layer on top — the M&E equivalent of Odoo for ERP
> or OpenMRS for healthcare. All verified 2026-12-09 (existence, stars, licence byte-read where needed).

### Real running systems you can customise, verified 2026-12-09

| Platform | Repo | ★ | Licence | What it gives you on this plane | Customisation posture |
|---|---|---|---|---|---|
| **EU Age Verification App** | [eu-digital-identity-wallet/av-app-android-wallet-ui](https://github.com/eu-digital-identity-wallet/av-app-android-wallet-ui) | 310 | **EUPL-1.2** | A complete, government-blessed white-label age-proof app: 18+/16+/15+ thresholds, EUDI-Wallet architecture, zero-knowledge-style attribute release | **Fork and brand it — but EUPL reciprocity follows the fork.** Deploy as a distinct app, not as library code inside a client product |
| **EU AV technical specification** | [eu-digital-identity-wallet/av-doc-technical-specification](https://github.com/eu-digital-identity-wallet/av-doc-technical-specification) | 99 | **CC-BY-4.0** | The normative spec: issuance, presentation, relying-party integration | **The buildable artefact. Implement from the spec in any licence you like, attribute the Commission.** |
| **Jellyfin** | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | 60323 | GPL-2.0 | A media server with per-user **parental rating** limits and user policy already modelled — the closest existing hook for an age gate in an M&E stack | Extend over its REST API / plugin boundary; keep new code out of the GPL tree |
| **PeerTube** | [Chocobozzz/PeerTube](https://github.com/Chocobozzz/PeerTube) | 15476 | AGPL-3.0 | Federated video with NSFW flagging and a real plugin system | Plugin API is the integration point; AGPL makes an in-tree module a disclosure event |
| **Owncast** | [owncast/owncast](https://github.com/owncast/owncast) | 11740 | **MIT** | Self-hosted live streaming with webhooks and an admin API — **the one permissive, currently-maintained platform on this plane** | **Start here for anything proprietary.** MIT, Go, pushed 2026-12-09 |
| **Mastodon** | [mastodon/mastodon](https://github.com/mastodon/mastodon) | 50702 | AGPL-3.0 | A federated social server inside Australia's minimum-age scope and the proposed EU KIDS Act's scope | Out-of-process service + API; do not vendor code in |
| **AgeCheck SDKs** | [agecheck/agecheck-agegate](https://github.com/agecheck/agecheck-agegate) | 0 | **Apache-2.0** (11,357 B verified) | A working browser-side age gate and server SDKs (Node, PHP) | **Apache-2.0 and genuinely permissive — but they only speak to one commercial vendor's API.** Useful as a reference client, not as an independent system |

### 🔴 The category that does not exist — and it is the product

Searched and **not found**, as a measured absence rather than silence: **there is no open-source
age-assurance EVIDENCE system.** Nothing in the census of 19 on-plane repositories provides:

- a **per-check provenance record** (method used, threshold applied, confidence, timestamp, outcome) that
  survives the check without retaining the biometric;
- a **retention attestation** — machine-checkable proof that images were destroyed inside the window a
  licence or a regulator requires (Brazil's ANPD, `BetterAgeVerify`'s own §1.1 one-second rule);
- a **regulator-facing export** — the pack Ofcom, eSafety or the ANPD actually asks for;
- an **age-signal receiver** for the North American model, where the bracket arrives from the app store
  or OS and the media service's job is to consume, log and defend it.

That last one matters commercially: **North America's duty-holder is not the media service.** Texas
SB 2420 and its siblings push the first check to the app store and the OS, so the media company's artefact
is a *receiver and a log*, not a verifier. **No open repository implements that receiver.**

### What a vertical build looks like, concretely

- **EMEA engagement:** implement `av-doc-technical-specification` (CC-BY-4.0) as a relying-party
  integration; run the EU app unmodified as the user-side credential; put the evidence layer — which does
  not exist yet — in your own repository. **Deadline pressure is real: the Commission's April 2026
  recommendation asks Member States to have the app available by 2026-12-31, 22 days after this pass,
  and it is NON-BINDING**, so the honest client message is "your users may not have the app yet; design
  for a fallback".
- **LATAM engagement (Brazil):** ECA Digital bars self-declaration outright and wants verification at
  every access, with ANPD inspection from January 2027. The only open code written for this law is
  `matefs/adult-age-face-check` — **6 ★ and no licence file at 8 probed paths**, so it is a reference to
  read, not a dependency to ship. Build the evidence pack first; it is what the inspection asks for.
- **APAC engagement (Australia):** the next phase extends age assurance to messaging, gaming, search and
  hosting. If the client runs Nextcloud or Mastodon, the licence forces an out-of-process design.
  **Budget the documentation deliverable explicitly** — the only fine levied so far was for documents.
- **North America engagement:** build the **age-signal receiver and its audit log**; do not build a
  verifier. Owncast (MIT) is the only platform here you can wrap without a copyleft conversation.

## Pass 90 (2026-12-09) — redress platforms: **the only self-hostable system on Earth with a working user-facing appeal flow is Mastodon, it is AGPL-3.0, and its data model covers half the duty**

> Real running systems to start from, in the Odoo/OpenMRS sense. All rows verified 2026-12-09: existence by `git ls-remote`, stars and dates by batched `search/repositories`, licences by reading the file body, and — for the appeal flow specifically — **by reading the application source, not the README.**

| Platform | Repo | Licence | ★ | Has a user-facing appeal? | What you would actually start from |
|---|---|---|---|---|---|
| **Mastodon** | https://github.com/mastodon/mastodon | AGPL-3.0 | 50,702 | ✅ **Yes — verified in source** | `appeals` table, `Appeal` model, `Disputes::AppealsController`, approve/reject with deciding-account recorded, creation-time eligibility window. The only one. |
| **Discourse** | https://github.com/discourse/discourse | GPL-2.0 | 48,182 | ❌ No appeal object | The most mature **review queue** in open source: flag types, agree/disagree/ignore, moderation history, staff actions. The reviewer half of the duty, not the appellant half. |
| **Zulip** | https://github.com/zulip/zulip | **Apache-2.0** | 26,409 | ❌ No | ⭐ The only permissive platform at this scale. Team chat, so narrower as a media product — but the only substrate here that a proprietary deliverable may absorb. |
| **Lemmy** | https://github.com/LemmyNet/lemmy | AGPL-3.0 | 14,709 | ❌ No | Mod log + report queue, federated removal semantics. Good audit-trail primitives. |
| **Synapse (Matrix)** | https://github.com/element-hq/synapse | AGPL-3.0 | 4,864 | ❌ No | Reports and an admin API; redress would be built above it. |
| **Draupnir** | https://github.com/the-draupnir-project/Draupnir | **NONE — no licence file at 13 paths × 3 branches** | 258 | ❌ No | The dedicated moderation platform for Matrix, actively pushed (2026-12-09) and **commercially unusable until it carries a licence.** |
| **DSA Transparency Database** | https://github.com/digital-services-act/transparency-database | GPL-2.0 (at `LICENCE.txt`) | 55 | n/a — it is the **receiving end** | The regulator's own Laravel implementation of the statement-of-reasons store. Run it to test your SoR output against the real server rules. |
| **open-safety-tw toolkit** (3 repos) | `open-safety-tw/coastguard-framework`, `/moderation-audit-toolkit`, `/small-platform-agent-sop` | MIT | 0★ each | ❌ No | **APAC (Taiwan).** Explicitly aimed at *small-platform* trust & safety — the segment the DSA hits hardest and the big vendors ignore. All three pushed the same day, 2026-08-02, and untouched since; treat as a published position, not a maintained product. |

### What this table means for an engagement

**The duty splits cleanly into two halves and open source has exactly one of each, under incompatible licences.**

- The **reviewer** half (queue, triage, decision record) is best served by **Discourse**, GPL-2.0.
- The **appellant** half (the user contests, a human decides, the outcome is logged) exists only in **Mastodon**, AGPL-3.0.
- Nothing open source joins them, and nothing open source emits the **Art. 17 statement of reasons** — that is `afkzonagroup/rationale` (Apache-2.0, 0★), a bare SDK with no UI.

⇒ **The honest recommendation: the integration is the product.** There is no platform to customise here the way an ERP engagement customises Odoo. A redress engagement is: take a platform's existing decision log, add the three columns Mastodon's schema is missing (legal ground, automated-vs-human, content-decision join), and wire the SoR emitter. Everything in that sentence is verified above.

⚠️ **Licence warning, stated plainly because it decides the engagement shape.** Both halves are copyleft, and the appellant half is **AGPL-3.0** — network copyleft. Hosting a modified Mastodon as a service obliges you to offer the modified source to its users. For a client who needs the appeal flow *and* a closed codebase, the measured options are: build on **Zulip (Apache-2.0)** and write redress from scratch, or build on **`rationale` + `eu-dsa` (Apache-2.0 / MIT)** and accept that you are starting from 0★ components. There is no third option on this plane as of 2026-12-09.

## Pass 91 (2026-12-09) — minutage & traffic platforms: **the only open-source TV traffic system with ad booking is AGPL-3.0, it ships an MCP server, and its best-known slug is a RENAME REDIRECT**

The Odoo-equivalent question for this plane is: *is there a running system that already books advertising
into a schedule, so an agentic layer only has to measure it?* **There is exactly one, and it is new.**

| Platform | Repo (current slug) | Licence (as read) | ★ | Last push | What it covers on this plane |
|---|---|---|---|---|---|
| **9eye** — broadcast scheduling & TV traffic | [9eye9/9eye](https://github.com/9eye9/9eye) | **AGPL-3.0** — `LICENSE` 34,523 B / 5,535 w / 661 l | 2★ | 2026-11-26 | Media catalogue → layouts → scheduling → **frame-accurate playlists** → **ad booking** → playout export, **plus an MCP server**. Sales/billing (prices, ad rates, invoices) is **roadmap, not shipped**. |
| **Nebula** — MAM + broadcast automation | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** — `LICENSE` 35,141 B (canonical) | 333★ | 2026-11-28 | Asset management and playout automation for TV/radio/VOD, EBU Core metadata, web UI. The schedule side of the duty. |
| **Rivendell** — radio automation | [ElvishArtisan/rivendell](https://github.com/ElvishArtisan/rivendell) | **GPL-2.0** — `COPYING` 17,992 B (`59 Temple Place` variant) | 253★ | 2026-12-04 | Radio playout **with as-run logging** — the artefact the whole plane is measured from. |
| **LibreTime** — radio scheduling | [libretime/libretime](https://github.com/libretime/libretime) | **AGPL-3.0** | 945★ | 2026-12-08 | Scheduling + playout + logs for radio, where Mexico's **40%** and Brazil's **25%** ceilings bite. |
| **CasparCG Server** — playout | [CasparCG/server](https://github.com/CasparCG/server) | **GPL-3.0** | 1,117★ | 2026-11-11 | Graphics/playout engine; the thing a break is played out of. |
| **Companion** — device control | [bitfocus/companion](https://github.com/bitfocus/companion) | **composite** — `LICENSE.md` 7,059 B opening `### PART 1: The MIT License (MIT)` | 2,389★ | 2026-12-08 | Operator control surface. **Multi-part licence file — read all parts before shipping.** |
| **Phraseanet** — DAM | [alchemy-fr/Phraseanet](https://github.com/alchemy-fr/Phraseanet) | **GPL-3.0** + 273 B custom header (35,414 B vs canonical 35,141 B) | 277★ | 2026-12-09 | Asset side, AI indexing, video chaptering. |
| **ResourceSpace** — DAM | [resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) | 🔴 **`license.txt` is a 76 B POINTER**: *"Please see the documentation/licenses folder"* | 101★ | 2026-12-09 | Widely deployed DAM. **Its licence is not in its licence file.** Resolve before use. |

### 🔴 The slug warning, because this one would have gone into a client deck

The web result that found this platform names **`github.com/mrtero22/9eye`**. That URL **works** — `git
ls-remote` resolves it and `raw.githubusercontent.com` serves its `LICENSE` — but the repository's current
name is **`9eye9/9eye`**, and the two licence files are **byte-identical (34,523 B, `md5raw eb1e647870ad`)**
because *both instruments follow GitHub's rename redirect.* 📌 **Cite `9eye9/9eye`. A redirect that works
today is not a slug that will work in a year, and `mrtero22/9eye` 422s in `search/repositories` — which is
the only instrument that can tell you.**

### 🥇 What the platform layer means for a build

⇒ ***!!! **EVERY system on this plane is COPYLEFT — AGPL-3.0, GPL-3.0, GPL-2.0, LGPL-2.1 — WITHOUT
EXCEPTION, while every MEASUREMENT library (`libebur128`, `pyloudnorm`, `scte35-js`, `mp4ff`, `MediaInfo`,
`Prebid.js`) is MIT, BSD or Apache-2.0. Pass 89 and pass 90 found the same shape; this is the third
consecutive plane where it holds.** !!!***

📌 **So do not fork the platform. The as-run log, the playlist export and the SCTE-35 stream are all
FILES AND FEEDS with stable formats. A proprietary compliance product reads them from outside and never
links the copyleft code — which is exactly why this plane is sellable and the platform planes are not.**
⚠️ **The one exception to watch: `9eye` is AGPL-3.0 and ships an MCP server. If a client's agent talks to
that MCP server over a network, AGPL §13 is the clause to read before anything is promised.**

## Pass 92 (2026-12-09) — platforms for the news-remuneration plane: **there is no vertical platform for this duty, and the honest substitute is a self-hosted analytics platform plus a licence decision**

### Real, customisable platforms that can carry this workload

Every row is a running system a client can deploy and extend, not a library. Licences byte-read
2026-12-09; branch named because this pass proved branch resolution is where the probe fails.

| Platform | Licence (byte-read) | Branch | What it is | Fit for a remuneration engagement |
|---|---|---|---|---|
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | ⛔ **GPL-3.0** (35,146 B) | `6.x-dev` | The most complete self-hosted web-analytics platform in open source; plugin architecture, raw-log import, per-URL reporting | **Best functional fit, worst licence fit.** Plugins are derivative works under GPL-3.0; fine for a client's internal deployment, not for a redistributed Globant product |
| [plausible/analytics](https://github.com/plausible/analytics) | ⛔ **AGPL-3.0** (34,523 B) | `master` | Privacy-first analytics, Elixir, self-hostable | **Avoid for a hosted evidence portal.** AGPL §13 reaches users interacting over a network — exactly what a publisher-facing portal is |
| [umami-software/umami](https://github.com/umami-software/umami) | **MIT** (1,093 B) | `master` | Privacy-first web and product analytics, Next.js + Postgres | **The permissive platform choice.** 40,690★, actively pushed 2026-12-08. Extend freely, redistribute freely |
| [Open-Web-Analytics/Open-Web-Analytics](https://github.com/Open-Web-Analytics/Open-Web-Analytics) | ⛔ **GPL-2.0** (18,071 B, file `LICENCE`) | `master` | Long-running PHP analytics platform | Legacy option only; GPL-2.0 and a smaller community |
| [allinurl/goaccess](https://github.com/allinurl/goaccess) | **MIT** (1,110 B, file `COPYING`) | `master` | Real-time log analyser, terminal + HTML reports | **The evidence-grade reader.** Operates on the access log itself, which is the record a regulator can actually compel |
| [bruce-afruz/arpp](https://github.com/bruce-afruz/arpp) | **MIT** (1,071 B) | `main` | Protocol + reference implementation for signed rights manifests and agent-use receipts | Not a platform yet — a protocol with test vectors. Treat as the receipt format, not the system |

### ⚠️ The media ERP/CRM question, searched this pass and answered honestly

The mandated vertical search (`open source platform media ERP CRM MIT Apache`) returned **no
media-industry ERP or CRM under a permissive licence.** What exists is general-purpose:

| Candidate | Licence as reported | Status for this KB |
|---|---|---|
| Open Mercato | **MIT** | The only clearly-MIT option covering both ERP and CRM; general-purpose, not media-specific |
| Dolibarr | **Apache-2.0** (as listed on GitLab) | General ERP/CRM; licence not byte-verified this pass |
| Gauzy | ⛔ **AGPL-3.0** | ERP/CRM/HRM; copyleft |
| Odoo | Dual-edition | Licence terms differ by edition; **not verified this pass — do not quote** |

🔴 **Declared gap:** none of these four licences was byte-read this pass; they are as-reported by the
search sources. Only the six platform rows in the first table were byte-verified. **Do not put the
ERP/CRM licences in a client deck without re-measuring them.**

### 🔵 What a client actually buys on this plane

Not a platform. The three hard regimes (see `agents/top.md`) want three disjoint artefacts, and in all
three cases the deliverable is **a recurring, auditable report defensible to a named authority** —
the ATO in Australia, the CRTC/collective in Canada, Arcom in France. That is the same deliverable
shape healthcare `T99` measured in an NHS tender: **extraction + analysis + report, recurring and
defensible before an inspector, which is a service with margin rather than a licence.** The platform
rows above are inputs to it; the margin is in the attestation, not the dashboard.

## Pass 93 (2026-12-09) — platforms for the classification plane: **the only platform tier that matters here is an ACCREDITED one, it has exactly four members worldwide, all proprietary — and the open platforms that hold the catalogue model a national rating as two integers**

🔴 **Read this before proposing an open platform on this plane.** On every other plane in this KB the
question is "which open platform can we customise". Here there is a prior question: **is the thing
accredited?** Australia's scheme recognises **four approved classification tools** and an unapproved
classifier cannot be used for self-classification at all. **There is no open-source member of that list
and no published route for one to join it.**

### Tier 1 — the accredited tier (proprietary, closed, and it is the only tier with legal effect)

| Tool | Scope of its approval | Owner | Why it matters to a Globant engagement |
|---|---|---|---|
| **IARC Global Rating Tool** | mobile and online computer games | International Age Rating Coalition (the national boards jointly, incl. **ClassInd Brazil**) | A **questionnaire → multi-territory labels** engine that already does the crosswalk for games. It is the existence proof that the crosswalk is buildable, and it is **governed by the regulators themselves**. |
| **Netflix Classification Tool** | online films and TV series | **Netflix** — an obligee | Second instance in four passes of an obligee owning its own compliance instrument. |
| **Amazon Classification Tool** | films and TV series | **Amazon** — an obligee | Approved under the Stage 1 reforms; Amazon's own testing reported **95% agreement** with Classification Board decisions. |
| **Spherex Classification Tool** | films and TV series, updated to cover theatrical, home entertainment and streaming | Spherex (independent vendor) | **The only independent vendor in the accredited tier** — and therefore the only commercial precedent for a non-obligee winning approval. Markets age ratings and advisories for **200+ countries and territories** (company claim). A customer case study reports **classification time halved and cost down 50%**. |

🔵 **The independent vendor is the one to study, not the platforms.** Spherex is also the vendor behind
**New Zealand's OFLC Assisted Classification Pilot (1 July – 30 September 2026)**, in which the vendor
supplies analysis and *"never a classification"* and the OFLC keeps the decision. ⇒ **That is the shape of
a legitimate services business on this plane: accredited or regulator-contracted ANALYSIS, with the
verdict left where the statute put it.**

### Tier 2 — the open platforms that actually hold the catalogue (customisable, but blind to the duty)

| Platform | Licence | ★ | What it gives you | What it cannot do |
|---|---|---|---|---|
| [`jellyfin/jellyfin`](https://github.com/jellyfin/jellyfin) | **GPL-2.0** | 60,328★ | A complete media server with a real `ParentalRating` entity, per-user access policy and rating-based library filtering — the reference data model for a catalogue | 🔴 **First-party verified today: `ParentalRatingScore(int score, int? subScore)` — a rating is TWO INTEGERS and there is NO content-descriptor field.** It cannot represent "16, for violence and drug references" at all |
| [`xbmc/xbmc`](https://github.com/xbmc/xbmc) (Kodi) | **GPL-2.0** | 21,603★ | The client-side counterpart; the Kijkwijzer-consuming add-on (`plugin.video.vrt.nu`) proves national descriptors can be carried to a UI | Same single-scalar model; descriptors arrive as artwork, not as data |
| [`mediacms-io/mediacms`](https://github.com/mediacms-io/mediacms) | **AGPL-3.0** | 5,208★ | A full video CMS with upload, review and publish states — the natural place to put a classification gate before publication | 🔴 **AGPL-3.0: unembeddable in a closed client product** |
| [`owncast/owncast`](https://github.com/owncast/owncast) | **MIT** | 11,741★ | **The only permissive platform at scale in this tier**; self-hosted live video | Live, single-channel, no catalogue or rating model to extend |
| [`libretro/libretro-database`](https://github.com/libretro/libretro-database) | **CC-BY-SA-4.0** | 1,505★ | Redistributable game metadata including rating fields | 🔴 **Share-alike attaches to the DATA** — a derived ratings table inherits it |

⚠️ **The licence shape of this tier is the constraint to state in any proposal.** The two platforms with a
real rating model are **GPL-2.0**; the CMS is **AGPL-3.0**; the only **MIT** platform at scale has no
catalogue. **For a closed deliverable, the honest option set is Owncast plus net-new code, or GPL/AGPL
platforms deployed as a service the client operates — not linked into a proprietary product.**

### Tier 3 — the state systems you integrate with, not platforms you install

| System | Region | What it is | Integration reality |
|---|---|---|---|
| **CLASSIND** electronic petition system | LATAM (Brazil) | The Ministry of Justice's own submission system; **classification is mandatory for all sites and platforms distributing content**, with rules split between prior analysis and self-classification | The 2026 Classind refresh introduced **self-classification symbols prefixed `A`** (`AL`, `A10`…) that are **provisional until the Ministry confirms the official rating** — so the catalogue must carry a *two-state* rating, which no open platform models |
| **IARC** questionnaire | Global | Store-level questionnaire producing many national labels at once | Already wired into Google Play, Nintendo and Microsoft stores; **Brazil's ClassInd participates**, so the Brazilian seal can be produced by the store questionnaire |
| **CNMC co-regulation code** | EMEA (Spain) | A **common 7-level age system with content descriptors** — *Especialmente recomendado para la infancia*, **TP, 7, 12, 16, 18, X** — in force **10 September 2026** for four years | Applies to television, on-demand services **and influencers** (*usuarios de especial relevancia*); CNMC handles complaints and sanctions, and a public complaint form is to be provided |
| **KMRB** OTT self-rating | APAC (Korea) | Statutory self-rating under **Article 50-4**, in force since **June 2023**, with the Board empowered to **reclassify** content a platform rated too leniently | The reclassification power makes **defensible evidence per decision** the real deliverable, not the label |

🟢 **The composition that follows from this tier, in one line:** the duty is discharged by an **accredited
tool or a state system**, the catalogue lives in a **GPL platform with a two-integer rating model**, and
the gap between them — a typed per-territory taxonomy with descriptors, provenance and a provisional/final
state — is **net-new, unaccredited, and nobody's property**. That is `compose/patterns.md` **P293–P298**.

## Pass 94 (2026-12-10) — platforms for the access-services plane: **the duty lands on the PLAYER, every player that matters is open source, and four of the five biggest wear a licence badge that is simply wrong**

**Why this tier is different from every other plane in this file.** On the classification, redress,
remuneration and age-assurance planes, the duty landed on a *platform* and the open platforms were
copyleft. Here the European Accessibility Act's operative words — access services must be **"fully
transmitted with adequate quality for accurate display, synchronised with sound and video"**, and **"users
must be able to control them"** — describe **playback**, not cataloguing. ⇒ **The system under the duty is
the player, and the player tier is overwhelmingly permissive once the badges are read rather than trusted.**

### The tier the EAA actually regulates

| Platform | Region of duty it serves | License (as READ this pass) | Stars | Last push | Why it is the system under the duty |
|---|---|---|---|---|---|
| [videojs/video.js](https://github.com/videojs/video.js) | Global | **Apache-2.0** (short-form notice, 870 B; badge says `NOASSERTION`) | 40,304 | 2026-12-10 | The most-deployed open web player; its text-track and caption-settings UI *is* the "user must be able to control them" requirement |
| [video-dev/hls.js](https://github.com/video-dev/hls.js) | Global | **Apache-2.0** (short-form notice, 1,338 B; badge says `NOASSERTION`) | 17,088 | 2026-12-10 | HLS playback including segmented WebVTT — where "synchronised with sound and video" is won or lost |
| [shaka-project/shaka-player](https://github.com/shaka-project/shaka-player) | Global | **Apache-2.0** (badge correct) | 8,295 | 2026-12-09 | The reference DASH/HLS player with **native IMSC/TTML rendering** — the only one in this table that renders the broadcast subtitle standard itself |
| [Dash-Industry-Forum/dash.js](https://github.com/Dash-Industry-Forum/dash.js) | Global | **BSD-3-Clause** in the DASH-IF's own wording (1,785 B; badge `NOASSERTION`; ⚠️ default branch **`development`**) | 5,557 | 2026-12-09 | The DASH reference player, and the one a European broadcaster's engineers will already be running |
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | Global | **GPL-2.0** 🔴 copyleft | 60,344 | 2026-12-09 | The catalogue side: the most-starred self-hostable media system, and the place a quota would have to be *computed* |
| [xbmc/xbmc](https://github.com/xbmc/xbmc) (Kodi) | Global | **GPL-2.0** 🔴 copyleft | 21,605 | 2026-12-10 | The living-room client, including subtitle add-on ecosystems |

🔵 **The composition this tier dictates, in one line:** a closed deliverable can sit **inside** the
permissive player tier (Apache-2.0, BSD-3) and must sit **beside** the copyleft catalogue tier (GPL-2.0).
That is the opposite of the arrangement every other regulated plane in this file forced.

### The authoring and conformance tier — real running systems to start from

| System | Region | License | Stars | What it is, and what it is missing |
|---|---|---|---|---|
| [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | Global | **MIT** | 15,273 | The access-services equivalent of Odoo on this plane: a turnkey, permissive, actively-developed authoring system. ⚠️ **It authors files; it does not measure a catalogue** |
| [TypesettingTools/Aegisub](https://github.com/TypesettingTools/Aegisub) | Global | **BSD-3 + MIT + BSDL + MPL-1.1 in ONE file** | 2,086 | Professional timing and typesetting. 🔴 **Cannot be vendored wholesale — MPL-1.1 rides along in `universalchardet/`** |
| [URUWorks/TeroSubtitler](https://github.com/URUWorks/TeroSubtitler) | Global | **MPL-2.0** | 476 | Cross-platform editor; file-level copyleft, so usable **alongside** closed code |
| [GSA/openacr](https://github.com/GSA/openacr) + [openacr-editor](https://github.com/GSA/openacr-editor) | **North America (built) → APAC (now required)** | **US-Government public domain + CC0 1.0** | 129 + 27 | 🥇 **A machine-readable Accessibility Conformance Report and an editor for it.** India's MIB made an ACR a mandatory filing in **February 2026**; this is the only open schema for one, and it is in the worldwide public domain |
| [Mentra-Community/MentraOS](https://github.com/Mentra-Community/MentraOS) | Global | **Apache-2.0** | 2,485 | Smart-glasses OS with live captions — the most-starred permissive live-captioning system, and **not a broadcast product**: it is where the star count on this plane misleads |
| [abb128/LiveCaptions](https://github.com/abb128/LiveCaptions) | Global | **GPL-3.0** 🔴 | 1,817 | Desktop live captioning. ⚠️ **Last push 2025-02-27 — the only large fossil in this tier** |

### What does NOT exist in this tier, stated as an absence with its probe

🔴 **There is no platform anywhere that computes an access-services quota over a catalogue.** Probes:
`"subtitling quota"` **0**, `"audio description quota"` **0**, `"access services" subtitling` **1** (and
that one is an API-profile stub, not a system), `"captioning compliance"` **1** (`aarav1656/cuepass`, MIT,
0★, which measures a *buyer's* style guide and not a regulator's quota). ⇒ **Every obligated broadcaster
and streamer in five jurisdictions computes this number today, and not one of them does it with open
source. That absence is the product, and it is the subject of `compose/patterns.md` P299.**

🟢 **The honest substitute to propose this quarter**, in the shape this file has used since pass 92: **a
permissive player (Apache-2.0 / BSD-3) + a permissive authoring tool (MIT) + the public-domain ACR schema
+ a quota-and-quality meter written net-new.** Three of the four exist and are free; the fourth is the
engagement.

## Pass 95 (2026-12-10) — platforms for the subscriber-lifecycle plane: **for once the vertical platform EXISTS, is MIT, is pushed daily and already owns the whole lifecycle — the gap is not the platform, it is that no platform models a JURISDICTION**

**The shape of this layer, in one sentence.** Unlike almost every regulated plane this KB has worked, a
studio does not have to invent the system under test: a publisher's subscriber lifecycle is a solved,
permissively-licensed, actively-developed product category. **What no product in the category models is
*which country's rules the exit path must satisfy*.**

| Platform | Repo | License | ★ | Last push | What it gives you on this plane |
|---|---|---|---|---|---|
| **Ghost** | [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | **MIT** | **56,019** | **2026-12-10** | 🥇 **The Odoo of this plane.** A complete publishing platform whose core object *is* the membership: tiers, trials, Stripe-backed recurring charges, member portal, self-service cancellation. **MIT**, so a studio can fork it, instrument it and ship the result closed. **This is the system under test for every recipe in `compose/patterns.md` P305–P310.** |
| **Kill Bill** | [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | 5,887 | 2026-12-10 | The billing substrate when the client already has a front end: plans, trials, proration, dunning. **The renewal event — the thing a notice duty attaches to — is a first-class object here**, which is exactly what you need to emit a dated reminder. |
| **Lago** | [getlago/lago](https://github.com/getlago/lago) | **AGPL-3.0** | 10,987 | 2026-12-10 | The most-starred open billing engine, and **off the table for a closed deliverable**. Worth naming to the client precisely so they do not discover the licence after the pilot. |
| **flexprice** | [flexprice/flexprice](https://github.com/flexprice/flexprice) | **AGPL-3.0** | 6,872 | 2026-12-10 | Same category, same licence problem. |
| **Meteroid** | [meteroid-oss/meteroid](https://github.com/meteroid-oss/meteroid) | **AGPL-3.0** | 1,387 | 2026-12-10 | Markets itself as "actually open-source" rather than open-core — **and is still AGPL, which is the licence, not the marketing.** |
| **UniBee** | [UniBee-Billing/unibee](https://github.com/UniBee-Billing/unibee) | **AGPL-3.0** | 237 | 2026-11-29 | Subscription management, AGPL. |
| **Odoo (Subscriptions)** | [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ badge `NOASSERTION`, open-core (LGPL community / proprietary Enterprise) | 56,427 | 2026-12-10 | The ERP comparison this file exists to make. Recurring billing and subscription lifecycle inside a broader ERP; **the split-edition licence is the thing to check before promising a deliverable.** |
| **boolbul-cancel** | [miaciastudio/boolbul-cancel](https://github.com/miaciastudio/boolbul-cancel) | **AGPL** (badge `NOASSERTION`; file read) | 1 | 2026-12-05 | The only thing in the world shaped like a *cancellation-flow product*. Self-described open-core, AGPL, one star. **Its existence is the proof the category is forming; its licence is why it cannot be the answer.** |

### The consent/preference tier, which is where a media company's own code already lives

| Platform | Repo | License | ★ | Last push | Note |
|---|---|---|---|---|---|
| Guardian CMP | [guardian/consent-management-platform](https://github.com/guardian/consent-management-platform) | **Apache-2.0** | 30 | 2026-12-06 | 🔵 **A newspaper maintaining its own permissive consent platform in public.** The precedent to cite when a broadcaster asks whether anyone in media actually open-sources this layer. |
| AppNexus CMP | [appnexus/cmp](https://github.com/appnexus/cmp) | **Apache-2.0** | 83 | 2022-12-09 | Reference implementation; dormant. |
| 68publishers CMP | [68publishers/consent-management-platform](https://github.com/68publishers/consent-management-platform) | ⚠️ **bespoke "'68 Publishers Development License"** | 65 | 2026-11-19 | Alive and well-built, and **the licence is one nobody has reviewed.** Keep out of a client stack until counsel reads 2,439 bytes. |
| ConsentOS | [ConsentOS/consentos](https://github.com/ConsentOS/consentos) | ⚠️ **Elastic License 2.0** | 26 | 2026-10-24 | Self-hosted, "privacy-first", **source-available not open source.** |

### ⚠️ The gap, stated precisely

**Ghost, Kill Bill and the four AGPL engines together give you: a plan, a renewal date, a charge, a portal
and a cancel endpoint. Not one of them gives you:**

1. **A jurisdiction field on the subscriber** that selects which exit rules apply.
2. **A renewal-notice scheduler with a statutory lead time** — Mexico requires at least **five natural
   days** before an automatic renewal; the UK draft regime requires reminder notices before each renewal,
   given **separately** from cooling-off and end-of-contract notices.
3. **A cancellation path that can be proven** — no event log shaped as evidence that the exit took the same
   medium, the same number of steps, and offered no retention interstitial.
4. **Any model of a prescribed button.** Germany's `§ 312k BGB` requires a cancellation button and a
   confirmation page whose content the BGH has now treated as **exhaustively fixed by statute**; Argentina
   requires a *botón de baja*. **A census of `"Kündigungsbutton"` returns ZERO repositories on Earth, and
   `"botón de baja"` returns ONE.**

🟢 **The honest substitute to propose this quarter**, in the shape this file has used since pass 92:
**Ghost (MIT) or Kill Bill (Apache-2.0) as the system of record + a jurisdiction table written net-new + a
notice scheduler written net-new + a cancellation-path conformance harness written net-new.** **One of the
four exists, is free, and is pushed daily. The other three are the engagement** — and unlike most planes in
this KB, the client can see the first one running on their own content before signing anything.

## Pass 96 (2026-12-10) — vertical platforms under the measurement plane: **every customisable platform on this plane is copyleft, and I checked rather than assuming**

**What this file is for.** The KB's rule is that AI sits on top of a real system that a client already
runs — Odoo for ERP, OpenMRS for health records, Moodle for learning. On the audience-measurement plane the
question is: *what platform holds the content and the delivery logs that a measurement system reads?*

### The platforms, licences read first-hand

| Platform | Repo | License | ★ | Default branch | Last push | What it is, and the AI layer that fits on it |
|---|---|---|---|---|---|---|
| **MediaCMS** | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | **AGPL-3.0** | 5,209 | `main` | 2026-12-09 | Self-hosted video/media portal — the closest open analogue of a streaming service. Holds the catalogue, the player and the **view events**: the census-side input a measurement system needs. AI layer: enrichment, auto-tagging, and the **delivery-log exporter** that feeds a Halo requisition. |
| **Nebula** | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** | 333 | ⚠️ `develop` | 2026-11-28 | Open broadcast automation + MAM for TV/radio/VOD: scheduling, playout, asset management. Holds the **as-run log** — the seller's side of every ratings dispute. AI layer: as-run↔schedule reconciliation, which is the arithmetic a currency audit actually performs. |
| **Superdesk** | [superdesk/superdesk](https://github.com/superdesk/superdesk) | **AGPL-3.0** | 761 | ⚠️ `develop` | 2026-12-10 | Newsroom platform (headless CMS + editorial workflow), from Sourcefabric. Holds publication metadata and timestamps. AI layer: attribution of audience to desk/section, the publisher-side reporting unit. |
| **Umami** | [umami-software/umami](https://github.com/umami-software/umami) | **MIT** (`eaf9b7a559ea`/859) | 40,716 | `master` | 2026-12-10 | Not a vertical platform but the **only permissively licensed census collector at scale**. In practice this is the one piece of this table a studio can embed in a closed deliverable. |
| **Matomo** | [matomo-org/matomo](https://github.com/matomo-org/matomo) | **GPL-3.0** | 22,098 | ⚠️ **`6.x-dev`** | 2026-12-10 | The incumbent self-hosted analytics platform, with the plugin architecture most clients already know. Copyleft; deployable as a system the client runs, not as code a studio ships. |

### 🔴 The finding, and it is a licence finding rather than a capability finding

**Three of the three customisable vertical platforms on this plane are copyleft** — `mediacms-io/mediacms`
AGPL-3.0, `superdesk/superdesk` AGPL-3.0, `nebulabroadcast/nebula` GPL-3.0. **There is no Odoo here**:
no permissively licensed, customisable media platform turned up on this plane at any star level.

📌 **The consequence is a delivery-model consequence, and it is worth saying plainly to a client.** On this
plane a studio has two lawful shapes and they are not interchangeable:

1. **Deploy-and-configure.** The client runs MediaCMS / Superdesk / Nebula themselves; the studio
   configures, operates and extends it as **separate** Apache-2.0 or MIT services that talk to it over
   HTTP. Copyleft obligations attach to the platform the client runs, not to the studio's own code.
2. **Build-and-ship.** The studio ships code. Then the platform layer is **off the table entirely**, and
   the usable substrate is exactly the permissive set from `agents/top.md`: the **WFA Halo stack
   (Apache-2.0)**, **Umami (MIT)**, and the **MIT sensor tier** (`audioseal`, `dejavu`, `audfprint`).

⚠️ **Do not let a proposal straddle these two.** AGPL's network clause reaches a service the client's
users reach over a network, which is the normal deployment shape for every platform in the table above.

### 🪦 What I searched for and did not find, stated explicitly

I searched for a permissively licensed vertical platform on this plane under the brief's own vertical
query shape (`open source platform media broadcast MIT Apache MAM playout newsroom CMS self-hosted 2026`)
and found **none**. Candidates checked and rejected on licence: MediaCMS (AGPL-3.0), Superdesk (AGPL-3.0),
Nebula (GPL-3.0). Candidates checked and **not resolvable in this environment**: `ebu/pyebucore` and
`Icecast/icecast-server` both returned **`ERR rc=1`** from `search/repositories?q=repo:` — **unmeasured,
and recorded here as unmeasured rather than dropped silently.** The commercial newsroom/playout systems
that dominate this market (Avid MediaCentral, CGI OpenMedia) are **not open source** and are out of scope
for this file by its own definition.

## Pass 97 (2026-12-11) — vertical platforms under the election-airtime plane: **the platform tier is 7/7 copyleft with zero exceptions, one of the seven hides a GPL-2.0-ONLY grant in its Debian packaging, and NOT ONE of the seven models an electoral airtime quota — the thing all four regulators actually mandate**

The customisable systems on this plane are **broadcast automation and playout platforms**, because they are
what holds the *as-run log* — the primary record of what actually went out over the air, which is the
evidence every one of the four regional duties is ultimately about. All licences below were read from
bytes this pass, not taken from a badge.

### The platforms, licences read first-hand

| Platform | Repo | ★ | Licence | Pushed | What it gives an airtime engagement |
|---|---|---|---|---|---|
| **AzuraCast** | https://github.com/AzuraCast/AzuraCast | 4,139 | **AGPL-3.0** | 2026-12-08 | Full radio automation + station management; play history API is the as-run feed |
| **Tvheadend** | https://github.com/tvheadend/tvheadend | 3,602 | **GPL-3.0** | 2026-12-09 | DVB/IPTV capture back end — the off-air monitoring leg, which is how you observe a station you do not own |
| **CasparCG Server** | https://github.com/CasparCG/server | 1,117 | **GPL-3.0** | 2026-11-11 | Broadcast graphics and playout; emits playout logs |
| **LibreTime** | https://github.com/libretime/libretime | 946 | **AGPL-3.0** | 2026-12-09 | Community-radio scheduling and automation; the Airtime lineage |
| **MythTV** | https://github.com/MythTV/mythtv | 776 | **GPL-2.0** | 2026-12-10 | Long-horizon scheduled off-air recording across many channels |
| **Rivendell** | https://github.com/ElvishArtisan/rivendell | 253 | 🔴 **GPL-2.0-ONLY** (code) + **GFDL-1.3** (docs), both declared only in `debian/copyright` | 2026-12-04 | The radio automation system real stations run; its log is the primary record of what aired |
| **OpenBroadcaster** | https://github.com/openbroadcaster/observer | 188 | **AGPL-3.0** (34,523 B) | 2026-12-07 | Community-broadcast automation with as-run logging, built for public-access obligations |

⇒ 🔴 **SEVEN PLATFORMS, SEVEN COPYLEFT LICENCES, NO EXCEPTION.** This is the first plane in 97 passes where
the platform tier contains **not one** permissive option at **any** star level. Pass 96 found the same
shape and had to reach for MediaCMS/Superdesk/Nebula; here the set is larger, more active (six of seven
pushed inside the last month) and **uniformly** copyleft.

### 🔴 The Rivendell trap, because it is the one that will actually bite

GitHub reports **no licence** for Rivendell and all five canonical paths 404. The grant lives in
**`debian/copyright`** and reads **"version 2 as published by the Free Software Foundation"** with **no
"or any later version"**. ⚠️ **GPL-2.0-only is incompatible with GPL-3.0 and AGPL-3.0**, which is five of
the other six rows in the table above. 📌 **So a proposal that "integrates Rivendell and Tvheadend" is not
merely copyleft-encumbered, it may be unlawful as a combined work. Keep them in separate processes talking
over a documented interface, and say so in the SOW.**

### ⚠️ The gap, stated precisely — and it is the same gap in all four regions

**Not one of the seven platforms has any concept of a political actor, a party, a candidate, an entitlement
or a quota.** They model *programmes*, *carts*, *playlists* and *log entries*. What the four regulators
mandate is an **entitlement ledger**:

| Region | The ledger the law requires | Does any platform above model it? |
|---|---|---|
| North America | Per-candidate rate and time record in the **OPIF political file**, with LUC rebate arithmetic | ❌ no |
| EMEA | **Speaking time per political actor per daypart**, excluding 00:00–05:59 since 2026-10-01, reported fortnightly to Arcom | ❌ no |
| APAC | **45 min base per recognised party per broadcaster** (India §39A), allocated by draw of lots | ❌ no |
| LATAM | **48 min/day** of `pautas` (Mexico) · **70 min/day** split 90/10 by Chamber seats (Brazil) · **30–40 min/day** franja (Chile) | ❌ no |

📌 **THE DELIVERY SHAPE, AND IT IS PASS 96'S DISTINCTION APPLIED: this is a DEPLOY-AND-CONFIGURE plane for
the platform and a BUILD-AND-SHIP plane for the ledger.** The client runs the copyleft automation system
themselves; the studio builds the entitlement ledger and the measurement service as **separate** MIT /
Apache-2.0 processes that read the platform's log over HTTP. Copyleft attaches to what the client deploys,
not to what the studio ships. ⚠️ **A single-binary deliverable that links any of the seven is off the
table, and AGPL's network clause reaches the normal deployment shape of four of them.**

### 🪦 What I searched for and did not find, stated explicitly

Searched with this plane's own vocabulary and found **nothing** at any star level:
`broadcast automation playout as-run log` → **0 repositories**;
`electoral propaganda monitoring` → **0**; `political airtime monitoring` → **0**;
`tiempos de radio y television INE` → **0**; `propaganda eleitoral gratuita` → **0**;
`franja electoral` → **1 repository on GitHub in total**; `pauta electoral` → **1 unquoted, 0 quoted**.
Two invented negative controls returned **0**. ⇒ **There is no open-source electoral-airtime platform, and
there is no open-source module for one inside any existing broadcast platform.** The commercial systems
that serve this market in practice — and the university consortia Mexico's INE contracts under
`INE/CG350/2026` — are **not open source**, and what the universities use is **not published at all**,
which is a procurement gap rather than a software gap (`G97-5`).

## Pass 98 (2026-12-11) — vertical platforms under the media-ownership transparency plane: **there IS a reference implementation of the thing the law asks for, it is AGPL-3.0, and it has not been touched in two years**

The pattern on this plane is unusual for this KB. Normally the vertical platform does not exist and
the recommendation is to assemble one. Here **the exact system EMFA Article 6 describes — a
transnational beneficial-ownership register — has been built, published and demonstrated.** The
problem is its licence and its pulse, not its absence.

| Platform | Repo | Stars | Licence (read from bytes) | Branch | Pushed | Customisable as… |
|---|---|---|---|---|---|---|
| **OpenOwnership Register** | `github.com/openownership/register` | 21★ | **AGPL-3.0** (34,523 B / `2cd0fb7883a3`) | **`master`** | **2024-10-30** | 🥇 **The reference implementation of a national/transnational ownership register** — a demonstration register over UK, Denmark and Slovakia data. **This is what an Art. 6(2) authority is being asked to stand up.** ⚠️ **Two years stale and AGPL: fork it as a service, do not vendor it, and budget for the staleness.** |
| **Aleph** | `github.com/alephdata/aleph` | **2,526★** | **MIT** (grant 1,020 B / `fe2a9817987f`) | **`develop`** | 2026-02-20 | **The investigative data platform.** Ingests documents + structured data, cross-references entities, serves search over the lot. **The most permissive heavy platform on the plane — the one to customise for a client-facing ownership workbench.** |
| **CKAN** | `github.com/ckan/ckan` | **5,175★** | **AGPL-3.0**, declared in a **2,504 B short-form notice** (`Trend 327`) | `master` | **2026-12-11** | The open-data portal layer: publish the register as a dataset catalogue with an API, harvesting and versioning. Actively developed (pushed today). **AGPL — separate deployment.** |
| **CoVE** | `github.com/OpenDataServices/cove` | 47★ | **AGPL-3.0+**, recovered from `setup.py` classifiers | **`live`** | 2026-09-02 | **Convert / Validate / Explore for open standards — i.e. the BODS conformance checker.** The validation gate in front of any register you build. ⚠️ Branch `live`. |
| **OpenRefine** | `github.com/OpenRefine/OpenRefine` | **12,176★** | **BSD-3-Clause** (grant 1,423 B / `70435d703f5e`) | `master` | **2026-12-11** | The reconciliation workbench for the dirty half of this job: **outlet name → legal entity**. Permissive, huge, maintained. |
| **OpenAleph lakehouse** | `github.com/openaleph/ftm-lakehouse` | 10★ | **AGPL-3.0** (byte-identical to `register`) | `main` | 2026 | Archive/storage standard for FollowTheMoney data at volume. |

### What does NOT exist, stated plainly

- **No media-specific ownership platform.** `"media ownership"` = **21 repos, 21 owners, 5★ ceiling,
  86% at zero stars**; `"media pluralism"` = **0**; `"cross-media ownership"` = **0**;
  `"media ownership monitoring"` = **0**. There is no Odoo-equivalent for this plane and nothing is
  close to becoming one.
- **No concentration-threshold engine.** Nothing computes whether a transaction breaches a cap.
  `"ownership cap"` returned 2 repos and **both are university `Capstone` projects** (`Trend 333`);
  `"concentration limit"` returned 12 and **0 were on-plane**.
- **No EMFA compliance tracker.** The duty binds 27 member states, is **in force since 2025-08-08**
  for providers, is **widely unmet**, and **no software anywhere tracks who has complied.**

📌 **THE RECOMMENDATION.** Stand up **Aleph (MIT)** as the workbench and **CKAN (AGPL, separate
service)** as the publication surface; use **CoVE** as the BODS validation gate and **OpenRefine** for
outlet→entity reconciliation; take **`openownership/register`** as the *design* for the register and
expect to rewrite rather than upgrade it. **Then build the two things nobody has: the
outlet→legal-entity mapping and the threshold check.** That is the whole product, and the licence
line runs exactly where `Trend 324` puts it — **permissive pipeline inside the client, copyleft
platforms beside it.**

## Pass 99 (2026-12-12) — vertical platforms under the AI-content disclosure plane: **seven real, customisable platforms and 174,000★ between them, and NOT ONE can answer "which label does this asset need in this country" — the customisation target is unambiguous and it is the same one in all seven**

Everything below is a **real, deployable, customisable system** verified live this pass
(`git ls-remote --exit-code`), with its licence **read from bytes**, not from the GitHub badge — which
was wrong or absent on **four of the seven**.

### The platforms that can carry a credential

| platform | vertical role | licence (from bytes) | ★ | AI-on-top customisation |
|---|---|---|---|---|
| [**nuxeo/nuxeo**](https://github.com/nuxeo/nuxeo) | content-management platform for business applications | **Apache-2.0** — 9,977 B / `193068e46019` | 709 | 🥇 **The recommendation.** The only **permissive** platform in the set, so a duty layer built on it is vendorable and resellable. Extend the document model with a per-asset disclosure record. |
| [**superdesk/superdesk**](https://github.com/superdesk/superdesk) | end-to-end **newsroom** creation, curation, production and publishing | **AGPL-3.0** — 33,447 B / `9beab70a2fed` | 761 | The best *editorial* fit on the plane — Art. 50(4)'s "substantive human editorial review" exemption is literally a newsroom workflow state. ⚠️ **Network copyleft: deploy at arm's length, keep the duty layer a separate service.** |
| [**alchemy-fr/Phraseanet**](https://github.com/alchemy-fr/Phraseanet) | digital asset management (PHP) | ⚠️ badge `NOASSERTION` → **AGPL-3.0**, 34,243 B / `f4204b616461` | 277 | Asset-level provenance fields; same copyleft caveat. |
| [**TryGhost/Ghost**](https://github.com/TryGhost/Ghost) | independent publishing, memberships, newsletters | **MIT** — 1,020 B / `fe2a9817987f` | 56,021 | Permissive and simple. Right for a publisher-side **visible-label** deliverable; no asset pipeline. |
| [**pimcore/pimcore**](https://github.com/pimcore/pimcore) | PIM / MDM / DAM / DXP / commerce | 🔴 **no root licence file on the default branch — UNREADABLE** | 3,897 | ⚠️ **Do not put this in a proposal until the grant is located (`G99-6`).** Technically the richest asset model in the set; legally unquotable today. |
| [**directus/directus**](https://github.com/directus/directus) | headless CMS over an existing database | 🔴 badge `NOASSERTION` → **"Monospace Sustainable Core License, Version 1.0"**, 4,481 B | 39,005 | **Permitted** for a client's own internal system; **prohibited** for anything that is a *Competing Use*, and **you may not circumvent the licence key**. Read the four quoted clauses in `repos/trending.md` before proposing it. |
| [**strapi/strapi**](https://github.com/strapi/strapi) | headless CMS | ⚠️ badge `NOASSERTION` → **MIT Expat, EXCEPT everything under an `ee/` directory** (Enterprise) | 73,618 | Fine on the Community Edition. 🔴 **The carve-out is by DIRECTORY PATH, so "is Strapi MIT?" has no single answer — it depends which files you ship.** |

### The purpose-built tools that are NOT platforms but are the pieces you bolt on

| tool | licence | ★ | why it belongs in a vertical build |
|---|---|---|---|
| [contentauth/c2patool](https://github.com/contentauth/c2patool) | **Apache-2.0** (+MIT, dual) | 184 | The sign/inspect/validate CLI. Shell out to it from any of the seven platforms above. |
| [IntelLabs/atlas-cli](https://github.com/IntelLabs/atlas-cli) | **Apache-2.0** | 24 | Manifest lifecycle management, scriptable. |
| [Security4Media/c2pa-video-player](https://github.com/Security4Media/c2pa-video-player) | **Apache-2.0** | 7 | Drop-in **viewer-facing** trust display for video — the "explicit label" surface. |
| [ShieldMnt/invisible-watermark](https://github.com/ShieldMnt/invisible-watermark) | **MIT** | 1,994 | The implicit/embedded label. |
| [facebookresearch/content-seal](https://github.com/facebookresearch/content-seal) | **MIT** | 245 | Implicit label across audio, image and video in one framework. |

### 🪦 What does NOT exist, stated plainly so it cannot be mistaken for coverage

- 🔴 **No vertical platform — open source or otherwise — implements the labelling duty.** Searched
  the DAM/CMS/newsroom space directly; the three "self-hosted DAM" repositories that surfaced by name
  (`sebastienrousseau/cloudcdn.pro` 6★, `oskarc/AssetHub` 3★, `scervera/d-cubby` 0★) are **too small
  to propose** and none mentions provenance. **The gap is the jurisdiction→label decision and the
  audit record, in all seven platforms equally.**
- 🔴 **No "AI labelling" vertical product exists as open source.** `"AI label" compliance` = **20**
  repositories, `GB 45438` (China's **mandatory national standard**) = **16**, and
  `digitalSourceType` = **6**. There is nothing to fork.
- 🔴 **No LATAM-origin platform or tool on this plane.** Nth consecutive pass; recorded as a measured
  absence, not as an inference.
- ⚠️ **No MEA platform, regulation or tooling measured at all** (`G99-9`) — this is a declared blank,
  not coverage.

📌 **THE VERTICAL INSTRUCTION: pick the platform by its LICENCE, not by its feature list, because
every one of the seven is missing the identical feature.** The duty layer you build is the same
~400 lines of policy table and evidence log whichever you choose — so choose the one whose grant lets
you keep selling it. **That is `nuxeo` (Apache-2.0) for a product, `superdesk` (AGPL, at arm's
length) for a newsroom engagement, and `Ghost` (MIT) for a publisher front end.** ⚠️ **Not
`directus`, if the deliverable is anything you intend to productise.**

## Pass 100 (2026-12-12) — platforms for the right-of-reply & rectification plane: **no CMS on Earth ships a corrections workflow, and Spain's pending bill is about to make that a product gap with a legal deadline attached**

### The measured platform gap

| platform | ★ | licence | default branch | corrections / right-of-reply workflow? |
|---|---|---|---|---|
| [`TryGhost/Ghost`](https://github.com/TryGhost/Ghost) | 56,025 | **MIT** | `main` | 🔴 **None.** Best licence on this list; fewest extension points. |
| [`WordPress/WordPress`](https://github.com/WordPress/WordPress) | — | GPL-2.0 | `master` | 🔴 **None in core.** Would have to come from a plugin; **none found by query.** |
| [`wagtail/wagtail`](https://github.com/wagtail/wagtail) | 20,734 | **BSD-3-Clause** | `main` | 🔴 **None.** Permissive and Django-native ⇒ **the cheapest place to BUILD one.** |
| [`superdesk/superdesk`](https://github.com/superdesk/superdesk) | 761 | **AGPL-3.0** | **`develop`** | 🔴 None. End-to-end newsroom production; ⚠️ **AGPL — arm's length only.** |
| [`strapi/strapi`](https://github.com/strapi/strapi) | 73,624 | **NOASSERTION** | **`develop`** | 🔴 None. ⚠️ Licence not a plain OSI grant — re-read before productising. |
| [`directus/directus`](https://github.com/directus/directus) | 39,006 | **NOASSERTION** | `main` | 🔴 None. ⚠️ Pass 99 recorded its **Competing Use** prohibition. |
| [`plone/Plone`](https://github.com/plone/Plone) | 277 | NOASSERTION | **`master`** | 🔴 None. |
| [`mediacms-io/mediacms`](https://github.com/mediacms-io/mediacms) | 5,208 | AGPL-3.0 | `main` | 🔴 None. Video/media, relevant for AVMSD Art. 28's **broadcast** scope. |

**8 rows, 8/8 live. The corrections column is zero across every one of them.** ⇒ 📌 **This is the
clearest unoccupied product niche this KB has found in 100 passes: a duty binding in the EU since
1989, with a dedicated federal statute in two LATAM countries and a standing tribunal in Korea, and
not one of the eight major open publishing platforms implements it.**

### 🥇🥇🥇 Why that gap acquires a price in 2026: Spain wrote the first machine-implementable spec on this plane

⚠️ **All of the following is SECONDARY** (government press release, legal press, law-firm notes).
**No BOE, BOCG or Congreso page was read in primary** (`G100-1`).

Spain's **Proyecto de Ley Orgánica Reguladora del Derecho de Rectificación** — approved by the
Consejo de Ministros **2026-01-13**, published in the **BOCG 2026-01-30**, amendment window to
**2026-02-18**, replacing **LO 2/1984** — is the first instrument anywhere on this plane that
specifies something a developer can build:

1. **A free, visible intake channel** that digital media must provide to receive requests. ⇒ *an
   endpoint and a form.*
2. 🥇 **A bidirectional link pair:** publish the rectification **at a new URL with prominence
   ("relevancia semejante") comparable to the original**, AND place **next to the original item a
   clarifying notice linking to the rectifying text.** ⇒ *a persistent two-way reference between two
   content objects — exactly what a CMS data model either has or does not.*
3. **Clocks:** request window **7 → 10 days** for traditional media, **20 days** for digital media
   and **influencer accounts**.
4. **Scope extension:** influencers are brought in, and **AI-generated images are addressed** — which
   wires this plane directly into pass 99's labelling plane.

⇒ 🥇🥇 **Point 2 is the artefact `Trend 148` says is missing everywhere else. It is not a
machine-readable manifest like C2PA, but it is a CONCRETE, TESTABLE CONTENT-MODEL REQUIREMENT, and no
CMS on the list above satisfies it today.** 📌 **This is a PROSPECTIVE TEST the next `media` pass can
score: if Spain's bill passes with a commencement date, `Trend 148` predicts open-source supply
should appear on this plane for the first time. If the tier stays at one repo after commencement, the
law needs the stronger form — "machine-readable" rather than merely "specified".** ⚠️ **Status as of
this pass: a PROYECTO, not law. I could not confirm its December 2026 parliamentary state. Do not
sell it as in force.**

⚠️ **Source conflict, declared (`G100-2`):** one secondary source reports the request window as
**7 days** and a December **17th** approval; the Spanish-language sources consistently report
**10 days / 20 days digital** and a **2026-01-13** approval. **I use the latter and flag the
conflict rather than averaging it.**

### What to actually deploy

**`wagtail` (BSD-3-Clause) is the recommendation**, and it is a licence-driven call: it is the only
permissive, Django-native platform on the list, so the bidirectional-link content model and the
intake endpoint can be built as first-class page types and **shipped to the client as their own
code**. **`Ghost` (MIT)** is the better licence but the worse extension surface. **`superdesk`
(AGPL-3.0, branch `develop`)** is the right newsroom engine and must stay at arm's length.
⚠️ **Not `strapi` or `directus` for anything you intend to productise** — both are `NOASSERTION` and
Directus carries a Competing Use prohibition (pass 99).

## Pass 101 (2026-12-13) — the enforcement layer: real platforms where a territory rule is actually applied, and what each one's licence lets you sell

On this plane the "vertical platform" is **the thing that serves or refuses the stream**. All rows
verified 2026-12-13 (existence, stars, push, `default_branch`, licence badge; licence **bytes** read
where the sweep covered it).

### The edge — where the territory decision is enforced at request time

| platform | ★ | licence | last push | default branch | fit for a portability build |
|---|---|---|---|---|---|
| [`envoyproxy/envoy`](https://github.com/envoyproxy/envoy) | **29,373** | **Apache-2.0** | 2026-12-13 | `main` | 🥇 **Best permissive fit.** Native geo filtering + external-authz, so the residence decision can be an out-of-process call you own and log. |
| [`traefik/traefik`](https://github.com/traefik/traefik) | **66,032** | **MIT** | 2026-12-12 | `master` | 🥇 **Most permissive of all.** Plugin middleware for country rules; easiest to ship as a client-owned component. |
| [`apache/trafficserver`](https://github.com/apache/trafficserver) | **2,004** | **Apache-2.0** | 2026-12-12 | `master` | Caching proxy with plugin hooks — the choice when the client already runs a CDN-grade cache. |
| [`haproxy/haproxy`](https://github.com/haproxy/haproxy) | **7,062** | **NOASSERTION** (GPL-2.0 + LGPL exception — **read it**) | 2026-12-11 | `master` | Mature ACL/map-file geo routing. ⚠️ **Badge is NOASSERTION: do not assume.** |
| [`varnishcache/varnish-cache`](https://github.com/varnishcache/varnish-cache) | **4,034** | **NOASSERTION** (BSD-2-Clause in practice — **read it**) | 2026-02-16 | `master` | VCL is the most expressive policy language here. ⚠️ **Push is 2026-02-16 — 10 months.** |
| [`leev/ngx_http_geoip2_module`](https://github.com/leev/ngx_http_geoip2_module) | **1,145** | **BSD-2-Clause** | 🔴 **2024-04-02** | `master` | 🔴 **The canonical nginx answer, and it is a 2.7-year-old fossil.** If the client is on nginx, this is the risk line in the estimate. |

### The service — platforms that would carry the obligation if a client ran one

| platform | ★ | licence | last push | why it matters here |
|---|---|---|---|---|
| [`jellyfin/jellyfin`](https://github.com/jellyfin/jellyfin) | **60,457** | **GPL-2.0** | 2026-12-11 | The reference self-hosted media server. **Copyleft ⇒ fine to operate, constrained to productise.** |
| [`owncast/owncast`](https://github.com/owncast/owncast) | **11,751** | **MIT** | 2026-12-10 | 🥇 **The permissive one.** A live streaming server you can fork and sell. |
| [`Chocobozzz/PeerTube`](https://github.com/Chocobozzz/PeerTube) | **15,473** | **AGPL-3.0** | 2026-12-11 | Federated video. **AGPL ⇒ network copyleft; the managed-service model is the problem, not the code.** |

### The compliance artefact layer — RFC 8805, and it is the only place the obligee's own data lives

| repo | ★ | licence | last push | role |
|---|---|---|---|---|
| [`massimocandela/geofeed-finder`](https://github.com/massimocandela/geofeed-finder) | **111** | **BSD-3-Clause** (1,523) | 2026-10-27 | 🥇 **Ceiling of the whole on-plane tier.** Discovers geofeeds linked from RPSL. |
| [`massimocandela/geofeed-validator`](https://github.com/massimocandela/geofeed-validator) | **9** | **BSD-3-Clause** (1,523) | 2026-10-27 | Validates an RFC 8805 file. |
| [`maxmind/mm-geofeed-verifier`](https://github.com/maxmind/mm-geofeed-verifier) | **17** | **Apache-2.0** (11,358) | 2026-12-07 | 🥇 **Verifies a geofeed AND diffs it against an MMDB** — the reconciliation step. Published by the commodity vendor. |
| [`ipanalytics/GeoFeed-Harvester`](https://github.com/ipanalytics/GeoFeed-Harvester) | **5** | **MIT** (1,087 → **859**) | **2026-12-12** | Harvests geofeeds from RIR data. **Pushed the day before this pass.** |
| [`anexia-it/geofeed-validator`](https://github.com/anexia-it/geofeed-validator) | **6** | **AGPL-3.0** (34,520) | 2026-03-18 | Second validator. **AGPL — do not embed in a hosted product.** |
| [`tmobile/tmus-geofeed`](https://github.com/tmobile/tmus-geofeed) | **36** | **Apache-2.0** (11,357) | 2026-07-15 | 🥇 **A carrier publishing its own geofeed under a PERMISSIVE licence** — the reusable worked example. |
| [`Verizon/verizon-geofeed`](https://github.com/Verizon/verizon-geofeed) | **12** | **NOASSERTION** (2,354) | 2026-11-24 | Second carrier. Licence needs a read. |
| [`Netflix/nflx-geofeed`](https://github.com/Netflix/nflx-geofeed) | **27** | 🔴 **NONE at 9 paths** | 2026-10-16 | 🔴 **The only STREAMING provider on the plane, and it is unlicensed.** Cite it as evidence of practice; **do not copy it.** |

⇒ 📌 **The buildable stack is `traefik` or `envoy` (MIT / Apache-2.0) + `maxmind/mmdbwriter` for a
territory map + `mm-geofeed-verifier` for reconciliation. Every piece of that is permissive. The
only unlicensed thing on the plane is the one artefact a media company published.**

---

## Pass 102 (2026-12-16) — platforms on the net-neutrality & traffic-management plane: **the deployable system here is a national regulator's measurement stack, and it is the Odoo of this plane**

This file's test is "a real system you can stand up and customise with AI on top". On this plane
exactly **two** such systems exist, both complete, both permissive, and **both built by public
institutions**. A third is closed and wrapped by the community; a fourth is published and abandoned.

### 1. 🥇 The RTR / Open-Nettest stack — **a complete, self-hostable, Apache-2.0 regulatory measurement platform**

The Austrian regulator (**RTR**) published its own certified Art. 4(4) measurement tool as open
source, and the pieces compose into a full product:

| layer | repo | licence | ★ | last push |
|---|---|---|---|---|
| test engine | https://github.com/rtr-nettest/open-rmbt | Apache-2.0 | 79 | 2026-08-17 |
| test server | https://github.com/rtr-nettest/rmbt-server | Apache-2.0 | 20 | 2026-11-04 |
| mobile client | https://github.com/rtr-nettest/open-rmbt-android | Apache-2.0 | 40 | **2026-12-05** |
| browser client | https://github.com/rtr-nettest/rmbtws | Apache-2.0 | 14 | 2026-10-01 |

**Why it is the Odoo of this plane:** it is the only stack where **engine + server + mobile + web**
are all present, all permissive, all maintained inside the last five months, and **already accepted
by a regulator as evidence**. BEREC's reference tool specification **BoR (17) 179** states the code
**should be open source**, and Specure's Open Nettest — which grew out of this same codebase — claims
deployment in **fifteen countries** (🔴 **vendor claim, NOT independently verified**).
📌 **Customisation surface for a studio: the measurement is solved and the EVIDENCE PRODUCT is not.
Everything above the probe — the complainant's file, the regulator's procedural form, the
longitudinal "significant, continuous or regularly recurring" determination — is greenfield.**

### 2. The Measurement Lab stack — **Apache-2.0, and the one with the data behind it**

| layer | repo | licence | ★ |
|---|---|---|---|
| server | https://github.com/m-lab/ndt-server | Apache-2.0 | 139 |
| consumer UI | https://github.com/m-lab/mlab-speedtest | Apache-2.0 | 90 |
| Go client | https://github.com/m-lab/ndt7-client-go | Apache-2.0 | 56 |
| containerised probe | https://github.com/m-lab/murakami | Apache-2.0 | 56 |

**Choose M-Lab over RTR when the engagement needs the DATASET and the longitudinal series; choose RTR
when it needs a tool a European regulator will already accept as certified.** They are not
competitors — M-Lab is the research substrate, RTR is the regulatory instrument.

### 3. 🔴 Breitbandmessung (Germany) — the closed platform with a community wrapper

The **Bundesnetzagentur** treats Breitbandmessung as its certified Art. 4(4) monitoring mechanism and
**does not publish the code**. What exists openly is third-party automation around the official
binary: `fabianbees/breitbandmessung-docker` (**GPL-3.0, 84★, pushed 2026-11-06**) automates the
official "Messkampagne", plus `NCHagelstein/BreitbandmessungToMQTT` and two forks of
`shiaky/breitbandmessung` (🔴 **no licence**). 📌 **The wrapper has MORE stars than Austria's actual
regulator code. Where an institution withholds, the community builds scaffolding around the
withholding — and that scaffolding is GPL, unlicensed, and legally fragile to ship to a client.**

### 4. 🔴 MisuraInternet (Italy) — published, then abandoned

`fondazionebordoni/misurainternet-speedtest` (**GPL-3.0, 1★**) and `-ui` (**GPL-3.0, 0★**) —
**Fondazione Ugo Bordoni**, which operates MisuraInternet for **AGCOM**. **Last pushed February and
March 2019.** ⇒ **Same duty as Austria, same instinct to publish, opposite outcome.** 📌 **This is
why `R102-1` is stated as "legal effect PLUS an institution that sustains it": the enabling produced
code in both countries and only one of them is alive seven years later.**

### 5. ISP-side and adjacent platforms

- **`LibreQoE/LibreQoS`** — **GPL-2.0** *(verified by bytes, 18,092 B)*, **732★**, pushed
  **2026-12-12**. Self-hosted traffic-management and network-operations platform **for ISPs**, using
  CAKE and `fq_codel`. 🔴 **Adjudication declared: this is the regulated CONDUCT, not an audit of it.
  GPL-2.0 makes it a deployment, not a component of a proprietary product.**
- **`RIPE-NCC/ripe-atlas-software-probe`** (GPL-3.0, 369★) + **`ripe-atlas-tools`** (GPL-3.0, 219★) —
  the measurement fabric for the **interconnection** half of the plane: who reaches whom, by what
  path, with what latency. **The right instrument for a peering or transit dispute; the wrong one
  for a consumer speed complaint.**
- **`tohojo/flent`** (**GPL-3.0 by bytes**, 511★) and **`heistp/irtt`** (GPL-2.0, 240★) — latency
  under load. 🔴 **Adjacent, not on-plane: they test a path, not a hypothesis of discrimination.**

### What does NOT exist, declared as a blank

🔴 **There is no open platform for: an Art. 4(4) complaint workflow; traffic-management policy
conformance review against the BEREC Guidelines; zero-rating tariff auditing in any of the four
jurisdictions that regulate it; or IP-interconnection dispute preparation. Four named gaps, measured,
with zero repositories between them.**

## Pass 103 (2026-12-16) — real platforms on the ticket-resale & bot-exclusion plane

**What a client can actually deploy, and under what terms.** This plane's platform arm was partly
censused by pass 19; this section adds the **resale-control** dimension and corrects the licence of
the leading stack.

| Platform | Repo / site | License (verified by bytes) | Stars | Deployable for a client? | Resale-control capability |
|---|---|---|---|---|---|
| **pretix** | https://github.com/pretix/pretix | ⚠️ AGPL-3.0 **+ four §7 Additional Terms**, 51,854 B | 2,599 | ⚠️ **Not under the §13 exception** — Additional Term 1(d) excludes using pretix to sell services executed by third parties, i.e. the agency pattern. Needs a commercial licence or full AGPL §13 compliance. | Strongest of the open stacks: ticket personalisation, transfer control, order-level limits. Vendor also sells a hosted service (`pretix.eu`). |
| **alf.io** | https://github.com/alfio-event/alf.io | GPL-3.0, 35,120 B | 1,638 | ⚠️ Copyleft, but **no §7 attribution rider** and **no anti-SaaS carve-out** — for a self-hosted client deployment this is the *less* encumbered of the two mature stacks. | Named-attendee tickets, check-in control, per-category limits. |
| **Hi.Events** | https://github.com/HiEventsDev/Hi.Events | ⚠️ AGPL-3.0 + §7(b) attribution (file `LICENCE`) | 4,232 | ⚠️ Attribution term must be preserved in a client-facing deployment (already recorded at §1121). | Event management and ticket sales; resale control is not a headline feature. |
| **pretixscan** (Android / iOS / desktop) | https://github.com/pretix/pretixscan-android | **Apache-2.0**, 11,358 B | 41 | ✅ **Yes, cleanly.** | 🥇 The door. **Permissive, and therefore the one place in the stack where identity-bound entry and resold-ticket re-binding can be customised for a client without a licence negotiation.** |
| **stellar-seat** | https://github.com/Stellar-Soroban/stellar-seat | **Apache-2.0**, 10,292 B | 21 | ✅ Yes, but it is small and young. | Resale is a first-class, rule-constrained on-chain operation — the only open stack where the *cap* can live in the transfer rule itself. |

**5 rows, 5 real platforms, 5 licences read as bytes.**

🥇 **THE STRUCTURAL POINT FOR A STUDIO, AND IT IS THE OPPOSITE OF THE USUAL ADVICE.** On most planes
this KB censuses, the permissive layer is the *engine* and the copyleft layer is the *application*.
**Here it is inverted: the sale engine is copyleft with riders, and the permissive code is the
scanning client at the door.** ⇒ **The deployable architecture is therefore not "fork the ticket
shop" but "keep the shop as supplied and put the regulated logic at the door and in a sidecar"** —
which is why `compose/patterns.md` `P70` wires the duty into the Apache-2.0 scan client and an
external service rather than into the AGPL core.

🔴 **The honest gap: not one of these five implements a single one of the three duties the 2026
statutes impose.** No resale-price-cap enforcement, no all-in fee disclosure at first display, no
purchase-limit attestation or incident reporting. **Every open ticketing platform on Earth predates
the 2026 regulatory wave and none has caught up with it** — a client asking "which open platform makes
me compliant with the UK cap or Brazil's decree?" must be told: **none, today.** That is the opening,
and it is a build, not an integration.

### What the commercial market has that the open market does not

Bot exclusion is **bought, not built** — it is a commodity sold by CDN and bot-management vendors
(virtual waiting rooms, device attestation, residential-proxy detection), which is exactly the
precondition pass 101's `R101-1` names for an open supply of ~0. **The open-source world supplies the
attack and the commercial world supplies the defence, and the statute lands on the party that must
buy the defence.** That asymmetry is the single most quotable sentence available for a ticketing
engagement, and it is measured in `agents/top.md` at **878 : 1**.

---

## Pass 104 (2026-12-16) — the publisher stack this duty actually lands on

> The video-viewing-records duty does not land on a "privacy platform". It lands on **the CMS, the
> player, the commenting system and the analytics install a publisher already runs**. These are the
> systems a Globant engagement will find in place, so their licences decide what can be modified.
> All rows verified this pass; licence bytes read where the API returned `NOASSERTION`.

| Platform | Repo | Licence (verified) | ⭐ | Forks | s:f | Last push | Role on this plane |
|---|---|---|---|---|---|---|---|
| **Wagtail** | [wagtail/wagtail](https://github.com/wagtail/wagtail) | ✅ **BSD-3-Clause** | 20,754 | 4,765 | 4.36 | 2026-12-15 | Django CMS. 🥇 **The ONLY permissively-licensed platform in this table, and therefore the only one a client's proprietary consent logic can be built directly into.** If a publisher stack is being chosen rather than inherited, this is the choice that keeps the egress gate in-process. |
| **Matomo** | [matomo-org/matomo](https://github.com/matomo-org/matomo) | **GPL-3.0** | 22,100 | 2,951 | 7.49 | 2026-12-16 | Self-hosted analytics. **The standard answer to "stop sending viewing data to a third party"** — self-hosting removes the *disclosure to a third party* that the VPPA, the APPI and the ANPD guidance all turn on. 🔴 GPL-3.0: deploy it, do not embed it. |
| **MediaCMS** | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 🔴 **AGPL-3.0** | 5,213 | 992 | 5.25 | 2026-12-15 | Full video and media CMS. **AGPL reaches across the network**, so a hosted service built on it inherits the obligation — the single most consequential licence fact for a SaaS-shaped engagement. |
| **Coral** | [coralproject/talk](https://github.com/coralproject/talk) | ✅ **Apache-2.0** — API said `NOASSERTION`; **552 B** reading `Copyright 2025 Vox Media, Inc / Licensed under the Apache License, Version 2.0` | 2,012 | 374 | 5.38 | 2026-12-15 | Vox Media's commenting platform. 📌 **A metadata-only census would have discarded a 2,012★ Apache-2.0 publisher asset.** Commenting is an identified-user surface sitting on the same page as the video, so it is inside the duty's blast radius. |
| **Superdesk** | [superdesk/superdesk](https://github.com/superdesk/superdesk) | 🔴 **AGPL-3.0** | 760 | 235 | 3.23 | 2026-12-16 | End-to-end news creation, production and curation — the only system here built around **editorial production** rather than pages. Attractive to independent and non-profit outlets precisely because there is no enterprise licence cost; **the cost is the AGPL instead.** |
| **Owncast** | [owncast/owncast](https://github.com/owncast/owncast) | ✅ **MIT** | 11,760 | — | — | — | Self-hosted live streaming. Already recorded in this file; **re-verified at 11,760★ MIT this pass** because on this plane "self-hosted" is a compliance posture, not just a cost posture. |
| **Oryx (SRS Stack)** | [ossrs/oryx](https://github.com/ossrs/oryx) | ✅ **MIT** | 905 | — | — | — | All-in-one live streaming and WebRTC. Re-verified at 905★ MIT. Same argument as Owncast. |

### 🔴 The licence shape of the publisher stack, stated plainly

**Permissive: Wagtail (BSD-3), Coral (Apache-2.0), Owncast (MIT), Oryx (MIT).
Copyleft: Matomo (GPL-3.0), MediaCMS (AGPL-3.0), Superdesk (AGPL-3.0).**

📌 **The split is not random and it is useful: the permissive half is the GENERIC layer (a CMS, a
comment widget, a stream server) and the copyleft half is the MEDIA-SPECIFIC layer (an editorial
production system, a video CMS, an analytics suite).** This is the same law `repos/foundations.md`
records for M&E generally — *the pipeline and standards layer is permissive, the turnkey platform
layer is copyleft* — and this pass confirms it a second time on a completely different plane.
⇒ **The reusable consequence: the closer a platform is to the industry's actual workflow, the more
likely its licence forbids building a product on it. Budget for the AGPL conversation in the
discovery phase, not in legal review.**

### The self-hosting argument, which is this plane's real vertical play

🥇 **Every regime censused this pass turns on a disclosure to a THIRD PARTY.** The VPPA prohibits
*disclosure*; APPI Article 31 governs *provision to a recipient*; the Telecommunications Business
Act governs *external transmission*; the ANPD's legitimate-interest route collapses the moment data
is *combined with other tracking*. 📌 **Self-hosting the analytics does not mitigate the risk — it
removes the element of the offence.** Matomo (GPL-3.0, deployed not embedded) or Umami (MIT, already
in `agents/top.md` at 40,690★) on the publisher's own infrastructure converts a four-jurisdiction
compliance problem into an infrastructure problem, **and the infrastructure problem is one a studio
can quote with confidence while the compliance problem is one no vendor can honestly fix.**
🔴 **It is not free: the publisher loses the vendor's benchmarking cohort and its ad-tech
integrations, and someone must now run the thing. Say both halves.**

---

## Pass 105 (2026-12-16) — assistive listening: the platforms are SILICON and an RTOS, not applications

**The customisable systems on this plane are not products a venue logs into.** There is no Odoo here,
no OpenMRS, no Moodle. The platform layer is **an Apache-2.0 real-time operating system and four
chip-vendor reference designs**, and that is the whole of it.

| platform | what it is | licence | why it is the platform |
|---|---|---|---|
| **[Zephyr RTOS](https://github.com/zephyrproject-rtos/zephyr)** (17,367★) | Linux Foundation RTOS | **Apache-2.0** | **The only complete open LE Audio host stack on Earth**: BAP, CAP, broadcast source and sink, scan delegator, broadcast assistant. Pushed **2026-12-16** |
| **[BlueZ](https://github.com/bluez/bluez)** (1,200★) | the Linux Bluetooth stack | **GPL-2.0** | The gateway/appliance path. ⚠️ Copyleft — architectural decision, not a detail |
| **[google/liblc3](https://github.com/google/liblc3)** (266★) | the LE Audio codec | **Apache-2.0** | Mandatory. Android ships it; Zephyr uses it |
| **Espressif ESP32-P4 / C6 / C3** | silicon + reference code | MIT / Apache-2.0 | Cheapest credible path to a working broadcast source or receiver |
| **Infineon PSoC Edge + CYW55512** | silicon + reference code | **Apache-2.0** | Full-duplex LE Audio with Auracast in one reference |
| **STMicroelectronics STM32WBA** | silicon + reference code | ⚠️ per-component manifest | Broadcast-assistant reference; licence is **per file**, not per repo |

### 🔴 The honest shape of an engagement here — and it is not a software engagement

**Everything above sits BELOW the client's problem.** A cinema chain, a theatre, an airport or a
broadcaster does not need an LC3 encoder; it needs *this* auditorium to be compliant and verifiable.
⇒ **The deliverable is INTEGRATION and COMMISSIONING, with a thin greenfield layer on top:**

1. **Receiver-count compliance calculator** — ADA **Table 219.3** scales receivers to seating
   capacity (201–500 seats: 2 + 1 per 25 over 50; 501–1,000: 20 + 1 per 33 over 500), with **≥ 25 %
   and no fewer than two** hearing-aid compatible, and a **documented exception where an induction
   loop serves all seats**. Multi-auditorium sites under common management may compute from building
   totals **provided every receiver works with every system**. **Nothing open implements this.**
2. **Broadcast commissioning kit** — `AstraeusLabs/web-broadcast-assistant` (WebUSB, no install) plus
   `axute/auracast-bau-qr-code` for the posted join code. Both real, both thin, **one unlicensed**.
3. **Dual-path evidence pack** — see `compose/patterns.md` Pattern P105-2. The jurisdictions disagree
   about **which sense** hearing access is routed through, so a single global design fails.

### ⚠️ The thing to tell the client before they buy anything

🔴 **The venue installation standard does not exist yet.** Center for Hearing Access puts
**IEC 60118-17** — latency, sound quality, connectivity — at **December 2027**; a separate vendor
guide names **IEC 63087** on a different schedule. **The two sources name different documents, so
the schedule is published here as contested and must be checked against IEC directly.** Until one
publishes, **nobody can state whether a given installation will conform.**

🔴 **And no technology is "ADA certified", Auracast included.** HLAA is explicit that the ADA does not
rate assistive listening technologies — **the deployment is what gets judged.** The 2010 Standards
name induction loops, infrared and FM *as examples*, which is the origin of most of the confusion a
client will arrive with. 📌 **So the compliance artefact is not a product datasheet; it is a
commissioning record for that room. That is a services deliverable, and it is defensible.**

⚠️ **Do not propose ripping out loops.** 2026 deployments at Lincoln Center's David Geffen Hall, the
Asolo Theater and two Albuquerque venues **added Auracast alongside existing loops**. Hearing-loss
organisations expect coexistence for **at least ten years**, and **as of October 2026 iPhones cannot
join an Auracast broadcast unaided.** Equal Access Audio's default — **a loop for telecoil users plus
Auracast for phones, earbuds and newer hearing aids** — is the defensible recommendation, and the
replacement framing in vendor blogs is not supported. ⚠️ **Cost claims ($5,000–$75,000+ for a loop,
"under an hour" Auracast installs) come from vendor-leaning sources with no cited basis and are
reproduced here as UNVERIFIED.**

## Pass 106 (2026-12-16) — the poll-publication plane: **the registers ARE the platform, and the survey platforms everyone would reach for are the ones a studio cannot resell**

**The plane has no vertical application.** There is no Odoo of electoral polling, no OpenMRS of
survey disclosure. What exists is (a) **four state registers that behave like platforms** — public,
queryable, authoritative — and (b) **general survey platforms** that collect the data the registers
describe. A studio engagement here composes the two. Licences below are read **from bytes**; three of
the four platform rows are reported wrongly by the GitHub API.

### Tier 1 — the state registers, treated as the platform layer

| register | jurisdiction | what it serves | access | open client |
|---|---|---|---|---|
| **PesqEle** (TSE) | Brazil | Every registered poll with contractor, cost, funding origin, sampling plan, weighting, margin of error and the warranting statistician's CONRE number | Public on the TSE portal once filed | [conre3/pesqEle](https://github.com/conre3/pesqEle) — MIT |
| **Commission des sondages** notices | France | Pollster, client, sample size, interview dates, **full question wording**, margin-of-error statement | Published online; **anyone may consult the notice once the poll is published** | [nsppolls/sondages-commission-index](https://github.com/nsppolls/sondages-commission-index) — no licence |
| **sondaggipoliticoelettorali.it** | Italy | Deposited polls, pre-publication | Public site | [fraba/scrape_sondaggipoliticoelettorali.it](https://github.com/fraba/scrape_sondaggipoliticoelettorali.it) — no licence, dormant since 2017 |
| **NESDC** register | South Korea | Registered election surveys | Public | [YangSeungWon/polis-korea](https://github.com/YangSeungWon/polis-korea) — MIT, pushed 2026-12-16 |

🔴 **Two of the four clients carry no licence at all, and the Italian one has been dormant for nine
years. A studio that needs the Italian register must expect to rewrite the client, not adopt it.**

### Tier 2 — the survey platforms that can be customised with AI on top

| platform | ★ | licence — **BY BYTES** | API reports | pushed | fit for this plane |
|---|---|---|---|---|---|
| [LimeSurvey/LimeSurvey](https://github.com/LimeSurvey/LimeSurvey) | 3,822 | **GPL-2.0** (49,469 B) | 🔴 `NOASSERTION` | 2026-12-16 | The closest thing to a standard open survey platform; **GPL-2.0 means a derivative distributed to a client is copyleft** |
| [surveyjs/survey-library](https://github.com/surveyjs/survey-library) | 4,950 | **MIT** | `MIT` | 2026-12-16 | 🥇 **The only permissive row.** Form/questionnaire rendering a studio can embed and resell without copyleft obligations |
| [kobotoolbox/kpi](https://github.com/kobotoolbox/kpi) | 191 | **AGPL-3.0** (34,488 B) | `AGPL-3.0` | 2026-12-16 | Field data collection with strong offline support; **AGPL reaches across the network — hosting it for a client is distribution** |
| [getodk/collect](https://github.com/getodk/collect) | 809 | **Apache-2.0** (`LICENSE.md`, 10,494 B) | 🔴 `NOASSERTION` | 2026-12-16 | 🥇 Android offline field collection, **permissive**; the natural client for in-person poll fieldwork in LATAM and APAC |
| [formbricks/formbricks](https://github.com/formbricks/formbricks) | **13,396** | 🔴 **SPLIT LICENCE — open core with an enterprise carve-out** | 🔴 `NOASSERTION` | 2026-12-16 | **The most-starred platform here and the one to be most careful with** |

### 🔴 The formbricks finding, stated plainly because 13,396 stars will otherwise decide it

`formbricks/formbricks`'s `LICENSE` (35,154 B) opens:

> `Copyright (c) 2024 Formbricks GmbH` · *Portions of this software are licensed as follows:* ·
> *All content that resides under the `apps/web/modules/ee` directory of this repository … is
> licensed under the license defined in `apps/web/modules/ee/LICENSE`.*

📌 **This is the same shape pass 103 found in `pretix/pretix` (AGPL-3.0 plus four §7 Additional
Terms) and pass 44 found in `cerr/CT_SwallowingAndChewing_DeepLabV3` (prose GPL plus a no-commercial
rider): a repository that reads as open at the top level and carries a commercially-reserved
directory inside it.** Third occurrence in four passes ⇒ **open-core-by-directory is not an exception,
it is a standing pattern in star-ranked platform results, and the API flags it only as
`NOASSERTION`.** 🔴 **Pick `surveyjs` or `getodk/collect` when the deliverable must be resold;
pick `formbricks` only after reading `apps/web/modules/ee/LICENSE` for the specific engagement.**

### What a vertical solution on this plane actually looks like

Not a product — **a jurisdiction-parameterised compliance service** wrapped around the registers:
field collection on **getodk/collect** (Apache-2.0) or **surveyjs** (MIT), a **ROPF**-shaped record of
the mandated disclosure, a filing adapter per jurisdiction, and an embargo calendar. The build is
small; the value is that **nobody has built it once, let alone four times.** See
`compose/patterns.md` for the wiring.

## Pass 107 (2026-12-16) — the court-reporting-restriction plane: the platforms that actually run

**The customisable systems on this plane are not media systems. They are STATE PUBLICATION
PLATFORMS** — the national services that publish court output, each of which has already solved the
anonymisation gate and is the natural integration point for anything a newsroom needs.

| Platform | Jurisdiction | What it is | Openness | AI layer Globant can put on top |
|---|---|---|---|---|
| **Judilibre** | France | The Cour de cassation's open-data service for judicial decisions; search + API via the state **PISTE** gateway. Over **2 million** decisions published, per the court's own open-data project director | **Data under Licence Ouverte 2.0**; 🔴 **the pseudonymisation code itself is NOT published as a usable codebase** — `Cour-de-cassation/moteurNER` is a communication page with no licence file. ⚠️ A third-party AI directory labels the anonymisation "open source", which **conflicts** with the official licence terms; the official terms govern | A restriction-aware reader over the API: `glitchr-omnisense/omnilex-judilibre` (MIT, 1,068 B) already does filtered search, whole-decision fetch, link graph and **"what changed since a date"** — the diff hook is what a monitoring product needs |
| **Apertus + Hack Apertus** | Switzerland | Switzerland's publicly-funded open LLM, plus a 2026 hackathon that ran a track on court-decision anonymisation | Model public; two Apache-2.0 hackathon artefacts (`velum`, `redacta-apertus`) | **Sovereign, air-gapped anonymisation** — both artefacts are explicitly offline/air-gapped, which is the deployment shape a court or a broadcaster's legal desk will accept |
| **PISTE** | France | The French state's API gateway through which Judilibre is consumed; publishes its own open-data CGU | Terms public (`CGU_open_data_V8`) | Nothing to build — it is the credential and rate-limit layer every French integration passes through. Budget for it |
| **e-justice registers (Ukraine)** | Ukraine | The national register of court decisions, the corpus behind `ua-court-pseudonymizer` (**44,758** 2024 decisions) and `uk_legal_faker` | Register public; the two clients carry **no licence** and **MIT** respectively | Synthetic-data generation for testing a pseudonymiser without touching real case data — `uk_legal_faker` generates case-declined names, real street addresses and РНОКПП/passport/IBAN patterns. ⚠️ **That is a re-identification-adjacent capability and belongs behind an approval gate** |

### 🔴 The comparators this pass did NOT verify, named so the gap is visible

**CanLII** (Canada), **CourtListener / RECAP** (Free Law Project, US), **Rechtspraak.nl**
(Netherlands) and **BAILII** (UK/Ireland) are the obvious peers of Judilibre and the places a
restriction-aware product would plug in. **A dedicated search for how each handles anonymisation
returned nothing substantive on any of the four.** They are listed here as **UNVERIFIED** and as the
first errand for pass 108 — not as findings. 📌 **An informed gap is information; silence looks like
coverage.**

### What is NOT a platform here, and it matters commercially

🔴 **There is no platform, anywhere, that publishes reporting-restriction ORDERS as data.** The UK's
own November 2026 *PPT v ITN & Guardian* order illustrates what such a platform would have to carry:
it binds the public at large including online publication, it requires the court file to be marked so
that non-parties requesting copies are bound by its terms, it gives three witnesses cipher identities
(`CA`, `CB`, `CC`), and it **lifts automatically on first publication by either defendant of
allegations identifying the claimant**. **That last clause is a machine-readable state transition on a
legal object, and no register anywhere records it.** ⇒ **the (b) category of this plane's census is
empty because the data source it would mirror does not exist.**

## Pass 108 (2026-12-16) — the self-bound regulator's stack is the platform, and it is MIT

Pass 107 looked for a platform on this plane and found none, concluding that category (b) is empty
because the data source it would mirror does not exist. **That remains true for (b). What the
organisation sweep adds is that a full, live, permissively licensed PLATFORM does exist for category
(c) — it simply never appears under the duty's vocabulary, because its owner describes it as a
publishing service rather than as a compliance tool.**

### The UK Find Case Law stack — the only end-to-end, maintained, permissive platform on this plane

Owner: **The National Archives**, the body that publishes every judgment of the courts of England and
Wales. Every component MIT; most pushed **2026-12-16**.

| Component | Repo | Licence | ★ / forks | Last push | Role in the pipeline |
|---|---|---|---|---|---|
| Judgment parser | [nationalarchives/tna-judgments-parser](https://github.com/nationalarchives/tna-judgments-parser) | MIT | 15★ / 10 | **2026-12-16** | converts and parses incoming court judgments |
| Citation enrichment | [nationalarchives/ds-caselaw-data-enrichment-service](https://github.com/nationalarchives/ds-caselaw-data-enrichment-service) | MIT | 26★ / 2 | **2026-12-16** | annotates judgment citations |
| Public frontend | [nationalarchives/ds-caselaw-public-ui](https://github.com/nationalarchives/ds-caselaw-public-ui) | MIT | 18★ / 9 | **2026-12-16** | the public Find Case Law site |
| Service documentation | [nationalarchives/ds-find-caselaw-docs](https://github.com/nationalarchives/ds-find-caselaw-docs) | MIT | 16★ / 7 | **2026-12-16** | high-level service docs |
| **Anonymisation** | [nationalarchives/dr2-court-document-package-anonymiser](https://github.com/nationalarchives/dr2-court-document-package-anonymiser) | MIT (`LICENCE`, 1,105 B) | **0★** / 1 | 2026-01-20 | **the suppression step** |

🔴 **Note the star distribution inside one organisation, under one licence, with one funder: the
components that PRODUCE output carry 15–26★ and the component that REMOVES content carries 0★.** That
is the controlled version of pass 107's `107-P12` claim — same owner, same licence, same recency,
differing only in function. 📌 **A suppression component cannot be demonstrated, so it cannot be
starred. Anyone sizing this plane by popularity will conclude the anonymiser does not exist, which is
precisely the error pass 107 made.**

⚠️ **`108-P5`/`108-P6` tested whether that starvation replicates and it does NOT**: at the
`Cour-de-cassation` account, `moteurNER` — the pseudonymisation engine — is **20★, third of twelve**
repositories. 📌 **Refinement: the suppression component starves for stars only where anonymisation is
not the institution's flagship public commitment. France's judgment open-data programme IS famous for
its pseudonymisation, so the stars follow the POLICY'S renown rather than the code's reuse. Two
state publishers, opposite star patterns, same function — stars measure fame, not function.**

### The French judicial pseudonymisation stack — the deepest permissive component set anywhere

| Component | Repo | Licence | ★ | Role |
|---|---|---|---|---|
| Pseudonymisation library | [Cour-de-cassation/juritools](https://github.com/Cour-de-cassation/juritools) | MIT (1,069 B) | 6★ | pseudonymises JURINET and JURICA decisions |
| Pseudonymisation API | [Cour-de-cassation/pseudonymisation-api](https://github.com/Cour-de-cassation/pseudonymisation-api) | MIT (1,074 B) | 3★ | service wrapper |
| Human-review annotation tool | [Cour-de-cassation/label](https://github.com/Cour-de-cassation/label) | MIT (1,069 B) | 26★ | the review UI — ⚠️ now split into `label-back` / `label-front` |
| Search / consultation API | [Cour-de-cassation/judilibre-search](https://github.com/Cour-de-cassation/judilibre-search) | 🔴 none | 31★ | the JUDILIBRE public API |
| State AI-lab API | [etalab-ia/pseudo_api](https://github.com/etalab-ia/pseudo_api) | MIT (1,069 B) | 19★ | Etalab's pseudonymisation API |
| State AI-lab demo UI | [etalab-ia/pseudo_app](https://github.com/etalab-ia/pseudo_app) | MIT (1,069 B) | 11★ | Etalab's demo front end |

📌 **This is the one jurisdiction on Earth where a studio can assemble engine + API + human-review UI
from permissively licensed state code and owe nobody a licence fee.** 🔴 **The gap in it is
`judilibre-search` (31★, the most-starred repo in the court's account) which carries NO licence file —
so the SEARCH layer, and only the search layer, is unusable. An integrator must supply its own.**

### What is still genuinely absent, restated after replication

- **Category (a)** — "may this newsroom name this person today?" — **still zero artefacts worldwide**,
  across both pass 107's duty-vocabulary sweep and this pass's organisation sweep. **Two independent
  query classes, same answer. This is the firmest absence in the KB.**
- **Category (b)** — a register of reporting-restriction orders to mirror — **still zero, and still
  because the source does not exist.** No jurisdiction publishes its restriction orders as data.
- **Category (d)** — jigsaw-identification detection across published items — **one artefact
  worldwide** ([TadeoBA/colombian-court-pii-audit](https://github.com/TadeoBA/colombian-court-pii-audit),
  MIT, 1,134 B, 0★, 2026-12-11), which audits residual identifiers in already-anonymised Colombian
  Constitutional Court rulings. 🔴 **The doctrine is live in LATAM case law — Brazil's STJ has held
  that concealing name and face is insufficient where photographs and a mother's name still permit
  identification — and the world's only tool for it is a zero-star repository by an individual.**


## Pass 109 (2026-12-16) — disclosure platforms: what exists, what is a stub, and the layer no one ships

**The customisable systems a studio could put AI on top of, on the paid-promotion disclosure plane:**

| system | licence | what it actually is | can a studio build on it? |
|---|---|---|---|
| [ajayyy/SponsorBlock](https://github.com/ajayyy/SponsorBlock) + its server API | **GPL-3.0** (35,147 B) | the plane's only real **platform**: a crowd-sourced segment database, a submission/voting pipeline, a reputation system against bad submitters, and clients on browser, TV, mpv and Android | ⚠️ **Readable, not incorporable into a proprietary deliverable.** GPL-3.0 is copyleft per WORK. Use it as the **specification of a segment schema and a vote-weighting design**, and as a data source under its API terms — not as a dependency you ship |
| [hanydd/BilibiliSponsorBlock](https://github.com/hanydd/BilibiliSponsorBlock) | 🔴 **NO LICENCE FILE** | the same platform rebuilt for Bilibili, 6,702★, independently maintained | 🔴 **No.** 6,702★ and no grant of any kind. **Second-largest asset on the plane and legally unusable** |
| [std-microblock/SponsorSkipperNet](https://github.com/std-microblock/SponsorSkipperNet) | **MIT** (1,087 B) | **local audio-only detection across streaming platforms** — 191 MB, no crowd database required | 🥇 **Yes, and it is the best permissive asset on the plane.** 204★, pushed 2026-12-14 |
| [El28231/ad-disclosure-check](https://github.com/El28231/ad-disclosure-check) | **MIT** (1,078 B) | the only artefact anywhere that **scores disclosure clarity** rather than locating an ad | ⚠️ **Yes, but it is 14 KB and 0★.** It is a seed, not a system. **Its existence proves the idea is thinkable and its size proves nobody has built it** |
| Platform-native paid-partnership labels (X, Instagram, TikTok, YouTube) | **proprietary** | the labels the duty is discharged through in practice | 🔴 **No open interface.** Four on-plane artefacts exist only to *read or hide* these labels from the rendered page (`x-paid-partnership-hider`, `x-paid-partnership-blocker`, `insta-sponsor-fetch`, `launch-xray`) — **the label is scraped because it is not served** |

🔴 **The missing layer, stated plainly because it is the engagement: there is no open system anywhere that
takes a published item, decides whether a material connection exists, decides whether the applied label
discharges the duty in a named jurisdiction, and writes an auditable record of that determination.**
Every regime in `intel/market.md` for this pass turns on exactly that determination. **The census has
26 artefacts and none of them records a decision.**

📌 **And the plane's own vocabulary explains the hole.** The supply is named for **segments**
(`sponsor-skip`, `SponsorBlock`, `恰饭`) because it was built by viewers who wanted the ad gone. The
duty is named for **identifiability** (`advertisement`, `commercial collaboration`, `#publi`,
`广告`) because it was written by regulators who wanted the ad *marked*. **The same object, two
vocabularies, and the tooling sits entirely on the viewer's side of it.**

⚠️ **Comparison to the platforms this KB holds for other planes, so the thinness is calibrated, not
asserted:** the FOI plane has `alaveteli` (AGPL-3.0, 423★, 162 MB) and `froide` (MIT, 413★) — **real
multi-tenant systems with deployments in many countries**. The disclosure plane's largest *permissive*
asset is 204★ and 191 MB of model weights. 📌 **It is not that this plane has no code. It is that this
plane has no PLATFORM under a licence a studio can ship.**

---

## Pass 110 (2026-12-16) — the platform layer under comics localisation, and the join nobody has made

**The question this section answers.** The 55 artefacts in `agents/top.md` are *tools*: they take a
page in and give a page out. A client engagement needs a *system* — a library that holds the volumes,
a workflow that routes them, a translation memory that keeps terminology consistent across 200
chapters, and a reader that serves the result. **Those platforms exist, they are mature, they are
mostly permissive — and none of them is wired to the comic pipeline.**

| Platform | Repo | Licence (byte-verified where marked) | ★ | What it is, and the AI layer it is missing |
|---|---|---|---|---|
| **Komga** | https://github.com/gotson/komga | **MIT** | 6,934 | 🥇 **The best customisation target on this plane.** A media server for comics, manga, BDs and magazines with a **REST API**, OPDS and Kobo sync. MIT, pushed daily. It already models series, volumes, chapters, pages and reading progress — **the exact object graph a localisation pipeline needs and every tool above re-invents as a folder of PNGs** |
| **Kavita** | https://github.com/Kareadita/Kavita | **GPL-3.0** | 12,310 | Larger, faster, richer reading server covering comics, manga and books. **GPL — a hosted derivative is fine, a proprietary fork is not.** Choose Komga when the client wants to own the code, Kavita when they want the features |
| **Mihon** | https://github.com/mihonapp/mihon | **Apache-2.0** | 26,251 | **The largest artefact in this whole section.** Android manga reader with a plugin/extension architecture. Permissive. **The obvious delivery surface for on-device translation — and `LemonMTL`/`koharu` are the obvious engine. Nobody has joined them** |
| **Weblate** | https://github.com/WeblateOrg/weblate | **GPL-3.0** | 6,210 | Web localisation platform with translation memory, glossaries, QA checks, review workflow and version-control integration. **It is the missing middle of every pipeline above: the tools translate a page and forget it; Weblate remembers the terminology across the series** |
| **Tolgee** | https://github.com/tolgee/tolgee-platform | 🔴 **MULTI-LICENCE MONOREPO — BYTES (11,865 B); the API field says `NOASSERTION`. Apache-2.0 by default, with `ee/` and `webapp/src/ee` under a SEPARATE enterprise licence** | 4,173 | Developer-friendly localisation platform. 📌 **A seventh licence-metadata disagreement, and a new shape: the split is PER DIRECTORY, like MPL-2.0's per-file copyleft. An integrator who vendors the repo wholesale ships the enterprise directories too** |
| **Calibre** | https://github.com/kovidgoyal/calibre | **GPL-3.0** | 26,764 | Ebook management with a mature conversion and metadata pipeline. Relevant where the deliverable is a distributable EPUB/CBZ rather than a served library |
| **LabelPlus** | https://github.com/LabelPlus/LabelPlus | **GPL-2.0** | 284 | **The plane's only interchange format** — see `repos/foundations.md`. The format a workflow platform should read and write if it wants the existing translation groups to adopt it |

### 🔴 The join that does not exist, stated precisely

Every one of the 55 localisation tools treats a chapter as **a directory of images**. Every one of the
platforms above treats it as **a modelled entity with an API**. 📌 **There is no artefact anywhere in
this census that connects them.** Concretely, none of the following exists as open source:

- a **Komga or Kavita plugin** that sends a volume through a translation pipeline and writes the
  result back as a new language edition of the same series;
- a **Weblate or Tolgee connector** that treats extracted balloon text as translatable units, so that
  a 200-chapter series keeps one glossary and one translation memory instead of 200 independent runs;
- a **Mihon extension** that calls an on-device engine, although both the reader (Apache-2.0, 26,251★)
  and the engine (`koharu`, Apache-2.0, 7,046★) are permissive and actively maintained.

🔴 **This is the single most buildable deliverable the pass found, and it is buildable precisely
because the two halves are permissive: Komga (MIT) + koharu (Apache-2.0) + Weblate's API. The
copyleft concentration measured on this plane sits in the TOOLS, not in the PLATFORMS.**

### ⚠️ Gaps in this section, declared rather than padded

- **OmegaT**, the established open-source CAT tool, **was not tabled**: it is not hosted on GitHub
  under a canonical organisation and the handles searched returned only unrelated third-party plugins
  (`miurahr/omegat-pdic`, `havet/TMX2Moses`). **Searched, not found here, and therefore not published
  with a guessed URL.**
- **No publisher-side editorial or rights platform** (the equivalent of Odoo for ERP or OpenMRS for
  healthcare) was found for comics. The licensing, territory and royalty administration that a manga
  publisher actually runs on is **entirely proprietary**, and this pass found no open counterpart.
  **Searched on rule, party and product handles; declared as a genuine absence.**


---

# Pass 111 (2026-12-16) — fanwork archives: the one real platform, and the monopoly that is the market structure

**The Odoo-equivalent question for this plane has an unusual answer: the platform exists, it is
excellent, it is GPL-2.0, and essentially nobody self-hosts it.**

| Platform | Repo | Licence | ★ | What it is | Customisation surface |
|---|---|---|---|---|---|
| **OTW-Archive** | [otwcode/otwarchive](https://github.com/otwcode/otwarchive) | **GPL-2.0** (18,046 B) | 2,490 | The full archive platform: works, chapters, series, collections, pseuds, **a human-curated tag hierarchy**, challenge/exchange machinery, and a **per-environment `robots.txt` carrying AI-crawler reservations**. Rails. | Large and real — 917 forks, active CI, deploy workflows in-tree. 🔴 **GPL-2.0: a derived service must publish its source.** |
| **Fictioneer** | [Tetrakern/fictioneer](https://github.com/Tetrakern/fictioneer) | **GPL-3.0** (35,149 B) | 197 | A web-fiction **theme for WordPress** — chapters, series, reading progress, content warnings. The realistic route for a publisher who already runs WordPress. | High. Inherits the whole WordPress ecosystem. GPL-3.0, consistent with WordPress itself. |
| **kiption** | [Hyperion360/kiption](https://github.com/Hyperion360/kiption) | MIT (API field) | 1 | Self-hosted fiction archive, declared as a modern maintainable clone of the eFiction/Fictioneer/Wattpad class. | Unknown — **one day old at census**. Listed because it is the only permissive self-hosting candidate, not because it is ready. |
| **not-ao3** | [ssskay/not-ao3](https://github.com/ssskay/not-ao3) | GPL-2.0 (API field) | 0 | Turns PDFs, EPUBs, articles and Markdown into a **static site laid out like the archive**. | A publishing skin, not a platform. Useful as a reading-experience reference. |

🥇🥇 **THE MARKET STRUCTURE IS THE FINDING, AND IT IS THE OPPOSITE OF EVERY OTHER PLANE IN THIS KB.**
Elsewhere this KB reports fragmented supply and no platform. Here there is **one platform, one
corpus, one nonprofit operator, and a tooling ecosystem that exists entirely to get works OUT of it**:
of the strict top 10, **one hosts and seven export**. 📌 **`R111-V`: where a single nonprofit operates
the only corpus, the open-source ecosystem around it is an EXIT ecosystem. The commercial opportunity
is not to compete with the host — it is to serve the parties who need the corpus's SHAPE (tagging,
moderation, consent) without needing its CONTENT.**

**What this means for an engagement — and the honest version is a refusal plus a redirect.**

- ✅ **Buildable and clean:** the *tag-hierarchy and reader-experience pattern* is the transferable
  asset. A publisher or platform wanting a UGC fiction community can take `otwarchive`'s **information
  architecture** (a curated, synonym-folded tag graph with wranglers — a two-decade-refined solution to
  a problem every UGC platform has) and implement it on their own stack. **The architecture is a
  design, and designs are not copyleft.**
- ✅ **Buildable and clean:** a **consent and reservation layer** for a client's own UGC corpus, modelled
  on what the archive ships in-tree (see `compose/patterns.md`, Pattern 111.1).
- ⛔ **Not buildable:** anything whose input is **this** corpus. Hundreds of thousands of individual
  pseudonymous rightholders, an operator that expressly prohibits scraping for commercial generative-AI
  training, and **no licence on any of it**. There is no clearance budget that buys this. 🔴 **This
  pass does not publish a workaround and does not treat the prohibition as a technical obstacle.**

🔴 **Genuine absences, searched and declared.** **No open rights-administration or
author-remuneration platform** for UGC fiction exists — the royalty, contest and adaptation-option
machinery that Wattpad and WEBTOON run on is **entirely proprietary**; searched on rule, party and
product handles. **No open tag-wrangling tool** separable from `otwarchive` was found
(`kaerstyne/ao3-wrangling-scripts`, GPL-3.0, 16★, last pushed 2021, is a userscript collection, not a
system). **No open moderation platform** for this content class was found, which matters because
Brazil's Decree 12,880/2026 and China's labelling regime both bear on exactly this surface.

---

## Pass 112 (2026-12-16) — platforms of the realtime caption-production layer

**The question this plane answers for a studio:** when a client must caption live output —
a broadcast, a parliamentary session, a court, a lecture, a stadium — **what can be deployed and
customised, rather than written?**

### The deployable platforms, licence read from bytes

| Platform | Repo | Licence (BYTES) | What it actually is | Customisation surface |
|---|---|---|---|---|
| **Plover** | `github.com/opensteno/plover` | **GPL-2.0**, 17,984 B | The plane's Odoo: an engine with a real plugin API, 316 forks, pushed 2026-12-10 | Python plugin entry points; dictionary formats; machine protocols |
| **Dotterel** | `github.com/nimble0/dotterel` | **GPL-2.0**, 18,092 B | Android IME — the only mobile deployment target on the plane | Theory/dictionary swap; Android IME surface |
| **Stenogotchi** | `github.com/Anodynous/stenogotchi` | **AGPL-3.0**, 34,523 B | Appliance pattern: Raspberry Pi presenting as a Bluetooth keyboard | Device profile; output target |
| **Typey Type** | `github.com/didoesdigital/typey-type` | **AGPL-3.0**, 34,523 B | Operator training platform with progress data | Drill sets; the dictionary it trains against |
| **LS.DIT** | `github.com/bilo1967/LS.DIT` | 🔴 **NO LICENCE FILE** | Remote live subtitling + respeaking, interpreter↔room, **DIT – Università di Bologna** | 🔴 **None safely — no grant exists** |
| **ploverstream** | `github.com/balshetzer/ploverstream` | **GPL-2.0**, 18,047 B | The only caption-delivery server; **33-byte README** | Undocumented; read the source |
| **Semo-e** | `github.com/Sinseiki/Semo-e_keyboard` | **CC-BY-SA-4.0**, 20,137 B | Korean steno layout, documented in Korean | Layout and combination rules |

🔴 **The platform comparison a client will ask for, answered honestly: there is no Odoo here.**
`Plover` is the only artefact on the plane with the three properties a platform needs — a plugin API,
a contributor base (316 forks) and current maintenance (pushed 2026-12-10). **Everything else is
either a dictionary, a keyboard, a textbook, or a single-author tool.** 📌 **The plane has ONE
platform and forty-five accessories.**

### 🔴 What is NOT here, and it is the half the engagement needs

| Missing layer | Status | Consequence for a deliverable |
|---|---|---|
| Broadcast caption encoding (CEA-608/708, EBU-TT-D, TTML, SCTE) | **ZERO artefacts** — four searches, all 0 | The last mile to air is **custom work, every time** |
| Caption-quality measurement (accuracy rate, latency, NER model) | **No artefact found** | The metric regulators judge by **cannot be measured with open code** |
| ASR + human hybrid (respeaking with correction) | **One unlicensed app** (`LS.DIT`) | The workflow the industry is moving to has **almost no open code** |
| Operator certification / credential tracking | **No artefact found** | Staffing and compliance records stay in spreadsheets |
| Vendor output protocols | **Input bridged** (`plover-stenograph`), **output absent** | The operator **owns the writer and rents the encoder** |

📌 **`R112-12` restated as a platform fact: this plane reverse-engineers the vendor's INPUT protocol —
`opensteno/plover-stenograph` drives Stentura Protégé, Fusion, Élan Mira, Cybra, Diamanté, Wave and
Luminex writers over USB and Wi-Fi — and emits NOTHING toward the vendor's output format. A studio
integrating live captions into a broadcast chain is not customising a platform; it is building the
bridge that nobody has built.**

🔴 **And the bridge that does exist carries NO LICENCE FILE.** `opensteno/plover-stenograph` is the
single most strategically useful artefact on the plane for an engagement — it is the only open code
that talks to the hardware working captioners already own — and it has **no licence file on 6
filenames × 2 branches**, with a fork:star ratio of **1.00**. 📌 **The most useful artefact and the
least shippable artefact are the same artefact. That is the engagement's central fact, and it is a
LEGAL finding, not a technical one.**

---

## Pass 113 (2026-12-16) — publishing & scheduling platforms a studio can actually customise

The plane's real systems, read as **deployable platforms** rather than as repositories — the Odoo /
OpenMRS / Moodle question applied to owned-channel publishing.

| Platform | Repo | Licence | Customisation verdict for a client deliverable |
|---|---|---|---|
| **Postiz** | `gitroomhq/postiz-app` | **AGPL-3.0** | The market leader and the **one a studio most often cannot ship**. AGPL reaches over network use, so a client-branded hosted deployment triggers source provision. Viable as **client-owned self-hosting the studio configures**; not viable as studio-licensed product. |
| **Mixpost (Lite)** | `inovector/mixpost` | **MIT** | 🟢 **The default permissive base.** Laravel/PHP, self-hosted, Facebook Pages + X + Mastodon + Bluesky in Lite. Fork, white-label and ship. Paid editions add the rest of the networks — **check which tier a needed connector sits in before quoting.** |
| **Easel** | `ZJU-REAL/Easel` | **Apache-2.0** | 🟢 **The best permissive base on the plane and the right one for any APAC engagement** — Xiaohongshu, Douyin, Zhihu, Bilibili. Python, 890 forks, university-affiliated. For a Western engagement, its **trend-discovery and performance-learning loop** is the reusable part. |
| **BrightBean Studio** | `brightbeanxyz/brightbean-studio` | AGPL-3.0 | 10+ platforms, open-core. Same AGPL constraint as Postiz. |
| **TryPost** | `trypostit/trypost` | AGPL-3.0 | Explicitly built **for AI agents and the teams behind them** — the clearest statement of where the plane is going. |
| **Social Media Agent** | `langchain-ai/social-media-agent` | **MIT** | 🟢 Not a platform — a **LangGraph reference implementation with a human approval gate.** The approval gate is the component regulated and brand-sensitive clients actually require, and it is MIT. |
| **matrix** | `kebenxiaoming/matrix` | **Apache-2.0** | ⚠️ UI automation, no README. The only route to Douyin/Kuaishou/视频号/Xiaohongshu — and a **compliance decision**, not a technical one. |

🔴 **THE PLATFORM QUESTION ON THIS PLANE IS NOT WHICH CODE — IT IS WHO HOLDS THE DEVELOPER APPS.**
Postiz's own README publishes the self-hosted-vs-cloud comparison, and the row that matters reads:
cloud gets **"Pre-approved apps for every channel, ready to use"**, self-hosted gets **"You create your
own developer apps on each platform and go through [review]"**; analytics self-hosted *"requires your own
app credentials with analytics scopes"*; and *"Postiz does not collect, store, or proxy API keys or
access tokens from users."* 📌 **The paid tier is not selling software — the software is AGPL and free.
It is selling ACCESS: pre-approved platform apps, which is the one asset open source structurally cannot
ship.** ⇒ **`R113-6` confirmed from the vendor's own comparison table.**

**What that means for a quote, concretely.** From this pass's sweep (⚠️ **vendor blogs and trackers, not
primary platform documentation — contrast against the platforms' own pricing pages before contracting**):
**X** moved new developers to **metered pay-per-use** during 2026 (reported per-post prices disagree at
$0.01–$0.015, with **$0.20 for a post containing a URL** agreed across sources); **Meta** charges no
usage fee but gates publishing behind **App Review + Business Verification**, limits Instagram publishing
to professional accounts at **100 API posts per account per rolling 24 h**; **LinkedIn**'s Community
Management API development tier is capped at **500 calls per app / 100 per member per day**, with broader
access requiring **Marketing Developer Platform partnership** (reported at **3–6 months** to approve);
**TikTok** requires a developer audit and **YouTube** meters uploads by daily quota. 🔴 **A URL-bearing
post on X at $0.20 means a 50-post-a-day client channel carries a platform bill before a line of the
studio's code runs — and the studio cannot negotiate it. Put it in the SOW as a client-borne pass-through
cost, named per platform, or it will be discovered in month two.**

🔴 **The missing vertical component, stated plainly.** Every platform publishing API requires a
**publicly fetchable media URL**, and **not one open artefact on this plane ships media hosting**.
The gap is being filled by operators with throwaway public repositories (see `repos/foundations.md`),
which puts **pre-publication brand creative on a public host with no licence**. 📌 **In a client
engagement, object storage with signed, expiring URLs is not an optional nicety on this plane — it is the
first thing to build, because the alternative that operators reach for by default is an embargo leak.**

---

## Pass 114 (2026-12-16) — customisable platforms on the script-delivery plane

The Odoo/OpenMRS question for this plane is: **which artefact is a platform a studio can build a client
deliverable on top of, rather than an app a client would merely use?** Four qualify, and they qualify for
different reasons.

| Platform | Repo | Licence (BYTES) | Why it is a PLATFORM and not just an app | Customisation surface |
|---|---|---|---|---|
| **QPrompt** | https://github.com/Cuperino/QPrompt-Teleprompter | GPL-3.0 (35,142 B) | The only free prompter with a **hosted translation workflow** and a maintained cross-platform build (Linux/Windows/macOS/Android) | Qt/QML — skinnable UI, scriptable scroll engine. 🔴 **GPL-3.0: a proprietary client fork cannot be shipped closed** |
| **PrompterOne** | https://github.com/managedcode/PrompterOne | **MIT** (1,069 B → 1,020 B) | **.NET 10 + Blazor**, browser-first, and explicitly a *"rehearsal and live presentation studio"* — it already models sessions, not just text | C#/Blazor components; drops into an existing ASP.NET estate. **The permissive platform pick for an enterprise newsroom** |
| **Imaginary Teleprompter** | https://github.com/ImaginarySense/Imaginary-Teleprompter | GPL-3.0 (35,141 B) | Web core + separate Electron shell (`Imaginary-Teleprompter-Electron`), i.e. **the architecture is already split** for embedding | HTML/JS prompter core reusable inside another web app; GPL-3.0 constrains redistribution |
| **scrollocue** | https://github.com/soxofaan/scrollocue | **MIT** (1,072 B → 1,020 B) | A **jQuery plugin**: the only artefact built to be embedded in a page the studio already owns | ~260 B README, tiny surface, trivially portable. Stalled since 2024-05 — **fork it, do not depend on it** |

### 📌 The platform gap this plane actually has, and it is not a prompter

**Nothing here manages the SCRIPT.** Every artefact above opens a file or a text box. The script's real
home in a newsroom is the rundown, and this KB has already censused that layer — **Superdesk**
(`repos/foundations.md`, newsroom CMS) and the EPG/rundown artefacts of earlier passes. 🔴 **Not one
prompter on this plane reads a rundown, a newsroom CMS or an NRCS feed.** The single artefact that
treats script storage as solved does it by **living inside someone else's editor**:
`lumetrium/obsidian-teleprompter` (GPL-3.0) is a prompter plugin for Obsidian.

⇒ **The sellable integration is the one nobody has built: rundown → prompter.** An engagement that wires
`PrompterOne` (MIT, .NET) to an existing newsroom CMS over its own API delivers the piece every studio
and broadcaster re-improvises by copy-paste, and it can be shipped under a permissive licence. 📌 **This
is the plane's clearest build opportunity precisely BECAUSE the display problem is already solved ten
times over and the plumbing is solved zero times.**

### ♿ Accessibility — measured, and the result is worse than "thin"

Among the strict on-plane **top 10**, **ZERO** document right-to-left text layout or vertical CJK
(縦書き) rendering **for the prompted script**. ⚠️ **Two artefacts would be miscounted as supporting it by
any keyword-matching census, and the distinction is the whole point:**

- `olerast67/voice-teleprompter-android` lists **Hebrew and Arabic** — as **offline ASR speech packs**,
  i.e. languages it can *listen to*, not scripts it can *lay out*.
- `LumoRez07/Flow` lists **Turkish and Arabic** — as **UI translations**, i.e. the chrome around the
  script, not the script.

📌 **Localising the chrome is not localising the content. A prompter that cannot render an RTL or
vertical script is unusable for the broadcast it was localised for, and on this plane that is 10 out of
10.** 🔴 **For a studio this is the plane's largest unserved requirement and it is a genuine
differentiator: Arabic-language and Japanese broadcast prompting has no open implementation at all.**

---

# Pass 115 (2026-12-16) — deployable platforms on the gig-execution plane

> Real, running systems a studio could stand up for a client this week, with the licence read from the
> bytes. **The honest headline: on this plane there are exactly three, and the two best are copyleft.**

## The three that can actually be deployed

| Platform | Repo | Licence (BYTES) | ★ | Deployment shape | What you get | What it costs you |
|---|---|---|---|---|---|---|
| **GigChain Keys** | [xDarkzx/GigChain-Keys](https://github.com/xDarkzx/GigChain-Keys) | **GPL-3.0** (35,149 B) | 34 | Desktop app — Windows 10/11, macOS Apple Silicon, Linux AppImage/.deb | The whole rig: setlist with per-song VST3/VST2 sounds, chords and lyrics sized to read from the keys, a click, tempo per song, MIDI clock in/out, backing tracks with up to eight stems routed to separate outputs | **GPL-3.0**, and a **public alpha** whose README warns setlist file formats may change between versions |
| **stagerig** | [dguedry/stagerig](https://github.com/dguedry/stagerig) | **GPL-3.0** (35,149 B) | 16 | Linux plugin host | A live-performance plugin host for keyboards and audio | **GPL-3.0**; Linux only |
| **Akkoord** | [stronk-dev/Akkoord](https://github.com/stronk-dev/Akkoord) | 🥇 **Unlicense** (1,212 B) | 0 | **Single Go binary + SQLite, no external services** | Chord sheets, setlists, rehearsal planning, a song library and session recordings, self-hosted | **Dutch-language interface**; 0★, so no community to lean on |

🥇 **`stronk-dev/Akkoord` is the most commercially usable artefact on the entire plane and it has zero
stars.** A **public-domain dedication** imposes nothing at all — no attribution, no copyleft, no notice
— and it ships as **one Go binary with SQLite and no external dependencies**, which is the easiest
deployment shape in this census by a wide margin. 📌 **A studio evaluating this plane on stars would
rank it last of twenty-eight and would be wrong. The only work it needs is internationalising a Dutch
UI, which is a week, against the alternative of a GPL obligation or a from-scratch build.**

## What does NOT exist here, stated plainly

**There is no Odoo for this plane.** There is no permissively-licensed, multi-tenant, maintained
platform that a band, a venue or a tour could adopt as a system of record. The comparison this KB uses
across industries does not have a candidate here:

| The usual comparator | On this plane |
|---|---|
| Odoo (ERP), OpenMRS (healthcare), Moodle (education) — permissive or at least mature copyleft, multi-tenant, with an ecosystem | **Nothing.** The largest artefact is a 634★ backing-track generator (LGPL-2.1); the most complete is an eleven-week-old GPL public alpha; the most usable is a 0★ Go binary with a Dutch UI |
| A standard data format to migrate between vendors | **Nothing.** Six artefacts, six private formats, zero importers (see `repos/foundations.md`) |
| A hosted open-core option | **Nothing.** Not one artefact on the plane offers a paid cloud tier |

🔴 **The absence of any open-core business model on this plane is itself the explanation for its
shape.** Pass 113 derived its laws where the integration boundary is a remote metered API and a vendor
has a reason to keep a repository alive. **Here nobody is monetising anything**: no artefact has a paid
tier, no artefact has a cloud, and `GigChain-Keys` advertises *"Free forever, no ads, no account"* as a
selling point. 📌 **This is why artefacts stall rather than pivot, and why licence hygiene is poor: there
is no commercial counterparty anywhere on the plane to whom a licence would matter. Compare the
prompter plane (pass 114), which reached the same conclusion from a null integration boundary — two
different absences, one shared consequence.**

## The adjacent platforms a client will ask about, and the line drawn around them

Recorded as **census decisions**, not silently dropped:

| Artefact | Decision | Reason |
|---|---|---|
| [ntworm/rc-setlist](https://github.com/ntworm/rc-setlist) (9★) | **On-plane, UNUSABLE** | PolyForm **Noncommercial** 1.0.0 by bytes. It is the only setlist tooling for **Ableton Live**, the DAW most touring playback rigs actually run — and a client deliverable may not touch it. |
| [jwilkins/booth](https://github.com/jwilkins/booth) (32★, `NOASSERTION`) · `kckDeepak/AI-DJ-Mixing-System` (67★, MIT) | **ADJACENT, not on-plane** | A DJ set is an ordered performance, but there is no band, no click played *to* anyone and no per-song patch. Classified out to keep the plane crisp; flagged here because a client who says "setlist" sometimes means a DJ rig. |
| `DaiMoO-Studio/AnyBacking` (9★, AGPL-3.0) | **EXCLUDED per the sealed restraint** | Its purpose is **vocal removal from commercial recordings** to make sing-along tracks, not a band rehearsing its own material. Excluded as sealed, and **no technique from it is reproduced.** |
| `Selbi182/SetlistFmToSpotifyPlaylist` (50★, MIT) · `leopic/chronicles` · `alexdanilowicz/Setlist-Visualizer` | **OFF-PLANE — the fan-archive limb** | These record what an audience *heard*; the plane is about what a performer *does*. See `intel/trends.md` for why that distinction is load-bearing in Japanese. |
| `sandiz/rs-manager` (55★) · `xlzipx/clone-hero-chart-manager` (50★) | **OFF-PLANE — rhythm games** | Rocksmith and Clone Hero setlists are game content. |
| `mlenzen/collections-extended` (47★, Apache-2.0) | **OFF-PLANE — homograph** | A Python `setlist` is a data structure (unique list / indexed set). |
| `mattasolik-design/nmc-public-assets` | **OFF-PLANE — worship, already censused** | Church social-post graphics. The house-of-worship presentation plane was censused by an early pass (`OpenLP` 10, `FreeShow` 8). |

## Pass 116 addendum (2026-12-17) — the location & permitting platform layer: **120+ film offices run on proprietary SaaS and the open-source alternative does not exist**

This is the Odoo question for the location-and-permit plane, and the answer is the bluntest in this file:
**there is no open-source film-office platform at all.** The layer is served by a small number of
proprietary vendors, and the institutions buying them are **public bodies** — which is what makes the gap
commercially interesting rather than merely unfortunate.

| Platform | Vendor / owner | Open? | What it does | Status |
|---|---|---|---|---|
| **Reel-Scout** | Reel-Scout, Inc. (US) | 🔴 **Proprietary** | Film-office platform: **location library**, production tracking, crew and vendor directories, reporting | Its site claims **120+ film offices worldwide**; a trade award is listed for 2026. ⚠️ **Category-leader claims are self-reported vendor marketing, not independent** |
| **Location Pro** | Location Pro (US) | 🔴 **Proprietary** | Location scouting, directory management, **permit workflows with multi-agency routing**, project tracking | Active; sold to commissions and agencies |
| **FilmApp** | FilmApp | 🔴 **Proprietary** | Municipal permitting: producers apply for **road closures, pyrotechnics and state-park access through one digital interface** | Named by a third-party guide alongside Reel-Scout; ⚠️ **no first-party source found in this pass — flagged, not asserted** |
| **Film Permits** | film-permits.com | 🔴 **Proprietary** | Permit service | Active |
| **Royal Film Commission – Jordan portal** | RFC Jordan (public body) | 🔴 Not published | Unified online portal for **filming permits and location-scouting requests** | 🥇 Commission reports pilot turnaround fell from **~10 working days to under 5**. ⚠️ **A pilot result, explicitly not a guaranteed timeline** |
| **Filmar em Portugal simulator** | Portugal Film Commission (public body) | 🔴 Not published | Simulator for **filming licence / authorisation requests** | Active |
| **LOCATE** | Hellenic Film Commission (public body) | 🔴 Not published | Digital application system for filming in Greece | Runs **February–October**; 🔴 **for 2026, exceptionally, April–October** |
| **NYC permit system + Hot Spot Map** | NYC MOME (public body) | 🔴 System closed, 🟢 **DATA open** | Online permit application; applicants check the **Film Office Hot Spot Map** before applying | Active; MOME states it continues to *simplify applications and eliminate unnecessary permitting burdens* |

### 🥇🥇 The structural fact worth selling

**Four of the eight rows above are PUBLIC BODIES that commissioned bespoke digital permit systems, and
not one of them published the code.** Each built the same object — an application form, a multi-agency
routing table, a status tracker and a location library — against a *different* legal regime, and each
paid for it alone.

📌 **This is the clearest reusable-public-good gap this file has recorded.** The plane's regimes differ in
their *content* (what you must attach, who must countersign) but are **identical in their SHAPE**: intake
→ route to the agencies with jurisdiction → collect approvals → issue → log. **A permissively-licensed
reference implementation of that shape, with the jurisdiction's rules as data rather than as code, is a
product that eight buyers in this table would each have preferred to a bespoke build.**

🟢 **The honest substitute to propose this quarter**, in the shape this file has used since pass 92:
**do not propose a platform.** Propose the **jurisdiction rule-pack** — the per-city routing table and
attachment schedule expressed as data — on top of `ducvuathuduc/sitescout-agent`'s MIT geospatial engine
(`repos/foundations.md`) and `16arsal/chicago-filming`'s tool-call shape. The platform is the part the
commissions already bought; **the rule-pack is the part none of them can buy, because it is the part that
is different in every city.**

⚠️ **Vendor-claim hygiene: every "industry benchmark", "global leader" and "120+ offices" figure in the
table above comes from the vendor's own marketing. They are published because they size the layer and
marked because nothing independent corroborates them.**


---

## Pass 117 (2026-12-17) — the choreography & dance-notation plane: the vertical platforms, and the honest answer about what to customise

🔴 **The headline for this section is a negative, and it is the most useful thing on the page: there is
no Odoo here.** No OpenMRS, no Moodle, no mature multi-tenant platform with a plugin API and a community
that a studio can customise on top of. **The plane's 43 repositories contain no system with more than
52 stars, no system with more than 21 forks, and nothing that has ever had a release cadence.** An
engagement that assumes a customisable incumbent will spend its first month discovering there is none.

### What actually exists, in the three tiers that matter for a build decision

**Tier 1 — formats and specifications (adopt these; they are the durable part).**

| Artefact | Licence (BYTES) | What it specifies | Verdict |
|---|---|---|---|
| [stepnote-dev/stepnote-spec](https://github.com/stepnote-dev/stepnote-spec) | **AGPL-3.0**, 34,523 B | Plain-text notation for dance footwork: grammar, schemas, conformance | 🥇 **The most complete open specification on the plane.** ⚠️ AGPL on a *spec* repo is unusual and legally awkward — a specification is not normally the kind of work AGPL contemplates. **Implement the format; do not vendor the repo** |
| [seolith-llc/stepjson](https://github.com/seolith-llc/stepjson) | **CC-BY-4.0**, 18,657 B | Machine-readable dance steps as keyframe poses on a normalised grid | ✅ **Correct instrument for a data format.** Attribution only. **The safest format to standardise a client's corpus on** |
| [dancescores/LabanLite](https://github.com/dancescores/LabanLite) | **CC0-1.0**, 7,048 B | Compact ASCII-safe format inspired by Labanotation | ✅ **Public domain.** Use freely, including as the on-disk format of a proprietary product |

**Tier 2 — editors and engines (the closest thing to a platform; all encumbered or stale).**

| Artefact | Licence | Pushed | Platform-ness |
|---|---|---|---|
| [catachresis-colloquium/Reflexive-Choreographic-Studio](https://github.com/catachresis-colloquium/Reflexive-Choreographic-Studio) | MPL-2.0 + CC-BY-SA-4.0 by pointer | 2026-12-15 | A browser score editor with a deterministic core. **The only thing resembling an application.** File-level copyleft |
| [stepnote-dev/stepnote-js](https://github.com/stepnote-dev/stepnote-js) | AGPL-3.0 | 2026-12-11 | Parser + model + SVG renderer + playback + editors. **A real stack.** Network copyleft kills SaaS |
| [microsoft/LabanotationSuite](https://github.com/microsoft/LabanotationSuite) | MIT | 2024-12-20 | GUI + corpus + robot export. **Permissive and the only forked asset — but two years cold** |
| [furylynx/MAE](https://github.com/furylynx/MAE) | GPL-3.0 | 2020-01-06 | Movement analysis engine. Six years cold |

**Tier 3 — the unmigrated incumbent, which is not on GitHub at all.** **LabanWriter** (Dance Notation
Bureau / Ohio State University) is the canonical Labanotation editor of the field. It returns **one**
GitHub repository and that repository is a third-party MCP reimplementation. 📌 **The incumbent platform
of this vertical is desktop software distributed outside the open-source index. "No open platform" and
"no platform" are different claims, and only the first one is true here.**

### The adjacent platforms a real engagement would actually sit on

Because the plane has no vertical platform of its own, the practical architecture borrows from two
neighbouring verticals that **do** have mature permissive systems — both already censused by this KB:

| Need | Borrow from | Licence | Why it fits |
|---|---|---|---|
| Score rendering, engraving, notation UI conventions | **Lilypond / Frescobaldi** — the route [`nerdofthedance/Nerd-of-the-Dance`](https://github.com/nerdofthedance/Nerd-of-the-Dance) (MIT) already takes | GPL family | Music notation has solved staff layout, spacing and engraving. Dance notation is a vertical score with the same typesetting problems |
| Pose extraction feeding the notation layer | **MediaPipe** — the route [`shaharlondon/Movement-notation`](https://github.com/shaharlondon/Movement-notation) takes | Apache-2.0 | Permissive, maintained, and the input side of every notation pipeline here |
| Cultural-heritage archive, catalogue and public access | **the folkogon pattern** — [`gberonja/folkogon`](https://github.com/gberonja/folkogon) | 🔴 no licence file | A Croatian folklore platform spanning notation to interactive tools. **The design is the asset; the code is unlicensed** |

🔴 **The licence-sanitation finding, carried over from `healthcare` `c44` and reconfirmed here: 24 of 43
on-plane repositories (55.8 %) ship no licence file at all.** On this plane that is compounded by three
further states — a policy file pointing at stubs pointing at the web, a bespoke source-available licence
whose text lives in another repository, and a 40-byte `LICENSE` that is a bare copyright notice with no
grant. 📌 **The first week of an engagement here is legal triage, not architecture.** And unlike
`healthcare`, **writing from scratch is cheap**, because the formats are small and three of them are
openly specified.

### Recorded as census decisions, not silently dropped

- **`thegetty/scores`** (Getty Research Institute) is on-plane and is **not** a platform: it is the source repository of a digital book, with its figure images in a **private** submodule under publication-only third-party licences, and a `LICENSE` that reserves rather than grants.
- **Dance-game and rhythm-game engines** (`diegoperea20/OpenJustDance`, `benank/everyone.dance`, the maimai DX / Stepmania / osu! cluster) are **excluded**: they score performance against a chart, they do not represent choreography symbolically. They are also the dominant semantic capture agent for `dance score` and for the Chinese probe `舞谱` — see `intel/trends.md`.
- **No standards body, professional association or trade organisation on this plane publishes a maintained permissively-licensed repository.** `Dance Notation Bureau` **0** · `Benesh Institute` **0** · `Laban Bartenieff` **0** · `ICKL` **74 repositories, 0 on-plane** (all handle contamination). **Probed with a positive control; the zeros are measurements, not silence.**

## Pass 118 (2026-12-17) — sports broadcast graphics & officiating: **the platform layer, and the middle that pass 19 called empty**

> All rows verified 2026-12-17: existence via `raw.githubusercontent.com` (HTTP 200, status checked
> before bytes), metadata via `search/repositories`, licence by **reading the file**.

Pass 19 recorded this layer as *"scoreboard overlay utilities (permissive, tiny) … the middle is
empty"* (this file, line 1133). **The middle is no longer empty — it filled in 2026 around the EBU's
OGraf specification — and the tiny permissive utilities are still there and still maintained.**

### The customisable platforms — the M&E analogue of Odoo / OpenMRS / Moodle for this plane

| Platform | Repo | Licence (bytes) | ★ / forks | Last push | What you get, and what you add AI to |
|---|---|---|---|---|---|
| **NodeCG** | https://github.com/nodecg/nodecg | **MIT** 1,121 B | 1,314★ / 166f | **2026-12-17** | A broadcast-graphics *runtime*: bundles, a dashboard for operators, and browser-source graphics. **The platform to build a studio product on** — permissive, large, and pushed today |
| **SPX-GC** | https://github.com/TuomoKu/SPX-GC | **MIT** 1,077 B | 444★ / 100f | 2026-06-16 | A finished, operator-ready **graphics control client** for HTML and OGraf templates. Closest thing on the plane to a turnkey product you may modify and resell |
| **CasparCG Server** | https://github.com/CasparCG/server | **GPL-3.0** 35,147 B | 1,118★ / 330f | 2026-11-11 | The playout engine (SVT). ⚠️ **GPL-3.0 → drive it as a separate process over AMCP, which is how Sofie does it.** Do not link |
| **Sofie** | https://github.com/Sofie-Automation/sofie-core | **MIT** 1,094 B | 352★ / 63f | 2026-12-15 | NRK's full studio automation: rundowns, device control, playout orchestration. **MIT at the core, and it drives the GPL playout across a process boundary — the licensing pattern to copy** |
| **OGraf** | https://github.com/ebu/ograf | **MIT** 1,090 B | 158★ / 18f | 2026-12-02 | Not a platform — **the interchange specification** both of the above are converging on. Build templates once, run them in several engines |
| **TeleScore** | https://github.com/JumpShot-Interactive/TeleScore | **AGPL-3.0** 34,523 B | 74★ / 17f | 2025-02-10 | Flexible multi-sport scoring and timing, PyQt. ⚠️ **AGPL — network copyleft; unusable in a hosted client product without releasing source** |
| **ScoreSight** | https://github.com/royshil/scoresight | **MIT** 1,110 B | 164★ / 28f | 2026-12-12 | **OCR of the venue's existing physical scoreboard** from a camera. 📌 **The integration shortcut on this plane: it needs no data deal with the league** |

### The utility layer pass 19 found, re-measured — and it is alive

| Utility | Repo | Licence | ★ / forks | Last push | Note |
|---|---|---|---|---|---|
| fly-scoreboard | https://github.com/mmlTools/fly-scoreboard | **GPL-2.0** 18,045 B | 12★ / 10f | 2026-11-28 | Pass 19 recorded it; **still maintained three years on** |
| streamn-scoreboard | https://github.com/StreamnDad/streamn-scoreboard | **GPL-2.0** 17,984 B | 9★ / 1f | 2026-11-28 | Youth hockey; writes state to text files for any overlay |
| Froggi | https://github.com/obfedder/Froggi | **MIT** 1,092 B | 12★ / 1f | 2025-05-14 | Single Rust binary, self-hosted, portable |
| wrestling_scoreboard | https://github.com/Oberhauser-Dev/wrestling_scoreboard | **MIT** 1,057 B | 6★ / 0f | 2026-12-15 | Flutter; scoreboard **and** competition management |
| LiveLT | https://github.com/migillett/LiveLT | **MIT** 1,072 B | 5★ / 0f | 2025-05-23 | Lower-third generator |
| Cricket-Live-Stream | https://github.com/BridestoweBelstoneCC/Cricket-Live-Stream | **GPL-3.0** 35,149 B | 4★ / 3f | **2026-12-16** | Grassroots cricket: scorebar **and instant replay** |
| ystv-sports-graphics | https://github.com/ystv/ystv-sports-graphics | **Apache-2.0** 9,793 B | 3★ / 0f | 2026-05-02 | York Student Television's own stack |

### 🔴 The procurement hazard, stated for a studio to act on

**Searching `broadcast graphics` on GitHub by stars puts three malware-distribution fronts in the top
ten** (ranks 8–10, 170–175★, 0 forks, impersonating Vizrt Viz Artist, Ross XPression and CasparCG).
**Ten family members confirmed, all sharing a byte-identical 724 B `LICENSE` (md5 `270ff95917b7`).**
📌 **Any engagement that starts with "find the top open-source broadcast graphics projects" needs a
fork-count and licence-byte check before a single clone. The cheapest sufficient filter found this
pass: `forks == 0` AND `stars > 100` AND `created < 30 days ago` — it caught all ten with no false
positives among the 25 legitimate repositories censused.**

⚠️ **No third-party code from any repository in this file was executed — 41st consecutive pass, and it
is policy, not caution about this particular family.** The GitHub Pages download targets the family
links to were **not fetched**, deliberately.

## Costume, wardrobe & props platforms — the customisable layer — added 2026-12-17 (pass 119)

🔴 **The structural finding, and it is the one a studio should hear first: on this plane the CRAFT has
real platforms and the DEPARTMENT has none.** There is mature, installed, customisable software for
drafting a garment. There is essentially nothing for running a costume shop — fittings, multi-character
continuity, breakdown-to-build tracking, rental, returns, doubles and damages. **That asymmetry is the
engagement.**

### Group 1 — Pattern CAD: the real, customisable incumbents

| Platform | Repo | Licence | ★ / forks | What it is | Customisation route |
|---|---|---|---|---|---|
| **Seamly2D** | [FashionFreedom/Seamly2D](https://github.com/FashionFreedom/Seamly2D) | **GPL-3.0** | 1,083★ / 195f | Parametric CAD patternmaking, desktop, actively maintained (pushed 2026-12-14). The plane's Odoo-equivalent | ⚠️ **GPL-3.0 desktop app: a derivative distributed to a client must ship source.** Integrate at the FILE boundary (its pattern format), not by linking |
| **FreeSewing** | [freesewing/freesewing](https://github.com/freesewing/freesewing) | **MIT** | 492★ / **337f** | A monorepo of NPM packages: parametric patterns as composable JS designs, with a core library | 🥇 **The permissive one, and the only platform here a studio can embed and relicense freely.** ⚠️ **20 months stale — fork risk is real, but 337 forks and a 1.46 star:fork ratio say the community is genuine** |
| **GarmentCode** | [maria-korosteleva/GarmentCode](https://github.com/maria-korosteleva/GarmentCode) | **MIT** | 564★ / 104f | Patterns expressed as a modular PROGRAM rather than a drawing | 🥇 **Patterns-as-code is the only representation on this plane an agent can reason over.** The natural substrate for a generative costume tool |
| **pdfstitcher** | [cfcurtis/pdfstitcher](https://github.com/cfcurtis/pdfstitcher) | **MPL-2.0** | 192★ / 28f | Stitches tiled PDF patterns, edits line properties | **MPL is copyleft PER FILE**, so a proprietary module alongside it is viable where GPL-3.0 would not be. 📌 **The least glamorous and most-used tool on the plane** |
| **FashionCraft** | [opopina/fashioncraft](https://github.com/opopina/fashioncraft) | **MIT** | 124★ / 22f | 2D draft → sew → GPU drape, Rust + egui, pushed 2026-12-14 | Young but permissive and fast-moving; a credible base if Seamly2D's copyleft blocks a deal |

### Group 2 — Props and wardrobe operations: one real system, and it has zero stars

| Platform | Repo | Licence | ★ | What it is |
|---|---|---|---|---|
| **phil/stockroom** | [parler-haut-interagir-librement/stockroom](https://github.com/parler-haut-interagir-librement/stockroom) | **MIT** | **0★** | 🥇 **"A props stockroom: nested containers, items, a journal of every movement, and per-event load lists"** — nested containers (room → shelf → crate), items counted in bulk or tracked individually, a full movement journal, built for *"a troupe, a convention or a school"*. **Shipped as both an application and a reusable Symfony bundle** ([`stockroom-bundle`](https://github.com/parler-haut-interagir-librement/stockroom-bundle), MIT) |
| **pny-inventory-app** | [vraj-parmar/pny-inventory-app](https://github.com/vraj-parmar/pny-inventory-app) | 🔴 **NONE** | 0★ | "Props and costumes desk for a community festival: check-out, returns, end-of-day counts and race-safe stock", Next.js. **Right scope, legally unusable** |
| **props-inventory** | [blackbeardred/props-inventory](https://github.com/blackbeardred/props-inventory) | 🔴 **"All rights reserved"** | 0★ | A `LICENSE` file that grants nothing. Listed so nobody else spends a call discovering that |
| **wardrobe** | [wardrobe-hq/wardrobe](https://github.com/wardrobe-hq/wardrobe) | **AGPL-3.0** | 29★ | Self-hosted clothing management *"for your personal wardrobe or commercial store"* — the only one that even gestures at a commercial inventory. ⚠️ **AGPL reaches across the network: hosting it for a client triggers source obligations** |
| **wardrowbe** | [Anyesh/wardrowbe](https://github.com/Anyesh/wardrowbe) | **MIT** | 937★ | Self-hosted AI wardrobe management. **Consumer closet, not a costume department** — the most-starred thing the word "wardrobe" returns, and it is adjacent, not on-plane |

📌 **`stockroom` is the design to copy and it is MIT, which means a studio can take the data model —
nested containers, per-item provenance, per-event load lists — and build the production layer on top
without a licensing conversation. That is the single most actionable sentence on this plane.**

### Group 3 — The physics layer underneath, and it is the strong one

[`st-tech/ppf-contact-solver`](https://github.com/st-tech/ppf-contact-solver) (**Apache-2.0**, 4,665★,
ZOZO Inc., Japan) is a production-grade contact solver; [`omegaiota/DiffCloth`](https://github.com/omegaiota/DiffCloth)
(MIT, 439★) is **differentiable**, which is the path from *simulate a garment* to *fit a simulation to
what the camera actually saw*; [`openfashion-labs/ac9_cloth_retopo`](https://github.com/openfashion-labs/ac9_cloth_retopo)
(GPL-3.0, 90★) converts **CLO / Marvelous Designer meshes back into flat pattern shape**, which is the
bridge between the proprietary tools costume departments actually license and the open stack above.

### 🔴 What does NOT exist, probed and published as absences

Each of these was searched; a positive control is given beside it so the zeros are legible rather than
indistinguishable from a broken query.

- 🔴 **No open costume-shop management system of any kind.** `costume shop` → the top ten by stars is
  Halloween retail, a costume-rental college project and four hits that are the word *custom*
  misspelled. **Positive control: `wardrobe management` → 937★ head, so the query mechanism works.**
- 🔴 **No fitting-scheduling, costume-continuity or costume-breakdown tool.** `costume design` returns
  one dead 2018 project (`Armorsmith-Designer`, 6★, no licence) and one 2020 rental prototype
  (`Ocnus`, 3★, MIT) in its entire top ten.
- 🔴 **No institution on this plane publishes code.** `USITT` → no USITT-published repository;
  `OISTAT` → **100 % noise, all competitive-programming tooling** (`oistatement`, `OIstation` — *OI* is
  Olympiad in Informatics); `Society of British Theatre Designers` → **0 results**;
  `theatre technology institute` → **0 results**; `costume society` → 1 result, a vandalised spam repo.
  📌 **But USITT publishes a SPECIFICATION — USITT ASCII — and an individual implemented it
  ([`claudeheintz/lxascii`](https://github.com/claudeheintz/lxascii), BSD-3-Clause, 3★). See
  `intel/trends.md` on the specification-hygiene law.**
- ⚠️ **NOT SEARCHED, declared rather than implied: no native-language probe was run on this plane in
  Japanese (`衣装`), Chinese (`戏服`), Korean, Spanish (`vestuario`), Portuguese (`figurino`), French
  (`costumier`) or German (`Kostümbild`).** **`figurino` and `vestuario` are the highest-value unprobed
  handles** — Brazil and Mexico both have large costume-producing industries, and this pass has no
  measurement of either. **Reported as unprobed, not as absent.**

### Festival submission & programming platforms — pass 120 (2026-12-17): the vertical where every incumbent is closed and every open option is a conference tool

**The commercial layer — all proprietary, and the regional split is the point.** None of these has an
open-source counterpart; this is the clearest "buy or build, never fork" vertical the KB has censused.

| platform | operator / region | model | what it is |
|---|---|---|---|
| **FilmFreeway** | **North America** (Canada) | Proprietary; free for filmmakers to browse, festivals pay | 🥇 **The category-dominant submission rail.** The platform of record for most of the English-speaking circuit **and for much of LATAM** — ANIMA LATINA (Buenos Aires) and ÍCARO (Centroamérica) both name it as their *sole* channel† |
| **Withoutabox** | **North America** (Amazon / IMDb) | Discontinued | The predecessor FilmFreeway displaced. Named here because its death is why one platform now holds the rail |
| **Festhome** | **EMEA** (Spain, Barcelona) | Proprietary; free accounts for festival staff | 🥇 **The second rail, and it is the one LATAM festivals actually mandate.** Festival de Cine Latinoamericano de Rosario (Argentina) and 3 Margens (Triple Frontera) both route submissions through it — the latter *"exclusivamente … no se aceptarán inscripciones por ningún otro medio"*† |
| **MoviBeta** | **EMEA** (Spain) | Proprietary, paid for filmmakers | A third Iberian platform. Not free to submitters† |
| **Promofest / Submittable** | **EMEA** (Spain) | Proprietary | Distribution company operating a submission service† |
| **FilmFest Platform** | **EMEA** (France) | Proprietary | The staple for small and mid-range French-speaking festivals† |
| **Docfilmdepot** | **EMEA** | Proprietary | Documentary-specific submissions† |
| **WFCN** | Global | Free for filmmakers and for no-fee festivals | The free-tier entrant† |
| **Eventive** | **North America** | Proprietary SaaS | Virtual/hybrid festival screening, ticketing and audience analytics; publisher of the 2026 *Resurgence of Film Festivals* white paper† |
| **Forensic-watermarking vendors** | Global | Proprietary, per-asset pricing | A whole f6s software category of AI "self-training invisible watermark" and crawler products for screener leak tracing†. 🔴 **This is the category `facebookresearch/videoseal` (MIT, 839★) competes with for free** |

**The open layer — and every single entry was built for a conference, not a festival.**

| platform | repo | licence (bytes) | ★ | what it gives a festival |
|---|---|---|---|---|
| **Indico** | [indico/indico](https://github.com/indico/indico) | **MIT** (1,101 B → 859) | 2,142★ | 🥇 **The recommended substrate.** Abstracts/calls, review workflows, programme committees, timetabling, registration, rooms. CERN-maintained, permissive, daily commits |
| **Open Source Event Manager** | [openSUSE/osem](https://github.com/openSUSE/osem) | **MIT** (1,082 B → 859) | 930★ | CFP → review → programme → tickets → sponsors, in one Rails app. 506 forks |
| **frab** | [frab/frab](https://github.com/frab/frab) | **MIT** (1,198 B → 859) ⚠️ bundling notice | 730★ | Scheduling and speaker coordination from the CCC lineage. **The only permissive option whose licence the API mislabels** |
| **pretalx** | [pretalx/pretalx](https://github.com/pretalx/pretalx) | 🔴 **AGPL-3.0 + 2,699 B rider** | 966★ | The closest functional match to submission → review → schedule. **Copyleft: deploy as a service, do not embed** |
| **pretix** | [pretix/pretix](https://github.com/pretix/pretix) | 🔴 **AGPL-3.0 + 17,331 B rider** | 2,599★ | Box office and entry control; **its own description names festivals**. Same copyleft constraint, larger rider |
| **HotCRP** | [kohler/hotcrp](https://github.com/kohler/hotcrp) | **BSD-style (Kohler/UC)** (1,540 B) | 446★ | Blind review, conflicts of interest, reviewer assignment, scoring rubrics — **a jury engine under another name** |
| **OpenReview** | [openreview/openreview-py](https://github.com/openreview/openreview-py) | **MIT** (1,067 B → 859) | 277★ | Programmable review workflows via API — the only agent-drivable option |
| **DCP-o-matic** | [cth103/dcpomatic](https://github.com/cth103/dcpomatic) | GPL-2.0 | 175★ | **Prior art, pass 10.** The canonical DCP authoring tool — what a festival receives and projects |

🔴 **THE GAP, STATED AS A SENTENCE A CLIENT CAN ACT ON: there is no open-source film-festival
submission platform. Not a weak one — none.** `festival submission management` returns **4 repositories
in the entire index**, the best at **1★**; `film submission tracker filmmaker` returns **0**; a
dedicated web search for an open FilmFreeway alternative returned **only proprietary products**†.
**Every option above is either a closed platform or a conference tool wearing a festival's job.**

⚠️ **The honest caveat on this whole section.** Every row marked † comes from festival guidance pages,
filmmaker trade blogs, platform marketing or a software directory. **No festival's own regulations were
fetched in their original form this pass**, and the platform-exclusivity clauses quoted above are taken
from festival announcement pages and FilmFreeway/Festhome listings rather than from signed rules.
**Verify against the official entry page before any client commitment.**

## Pass 121 addendum (2026-12-17) — the make-up, hair & prosthetics platform layer: **the customisable system this plane needs is a production tracker, and the one that exists is AGPL**

The brief for this file is *real systems that can be customised with AI on top* — the Odoo / OpenMRS /
Moodle shape. **On this plane there is no vertical system at all: no make-up department platform exists,
open or closed** (`121-P1`, held — one artefact on earth, 0★, unlicensed). **So the platform layer has
to be borrowed, and these are the four real systems to borrow from.**

| platform | licence | ★ / forks | pushed | what it really is | how make-up sits on it |
|---|---|---|---|---|---|
| [cgwire/kitsu](https://github.com/cgwire/kitsu) | 🔴 **AGPL-3.0** | 801 / 197 | **2026-12-17** | **Collaboration platform for animation and VFX productions** — the open ShotGrid/Flow alternative, with assets, shots, tasks, review and casting breakdowns, in real studio use | **The correct host for make-up continuity.** A character look is an *asset* with versions, a scene is a *shot*, and a look-per-scene assignment is exactly Kitsu's asset-to-shot casting relation. 🔴 **AGPL: a hosted service built on it triggers the network clause — this is a deployment-model decision, not a licence footnote. Taken as given, it is the single most load-bearing artefact in this entry** |
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | 153,111 | 2026-12-26 | Node-graph runtime for diffusion models, the de-facto artist-facing surface | **The delivery vehicle.** Two make-up nodes already exist — `smthemex/ComfyUI_Stable_Makeup` (**Apache-2.0**) and `ywythu/ComfyUI_SHMT` (**MIT wrapper around a NON-COMMERCIAL model** ⚠️). A make-up pipeline shipped as ComfyUI nodes needs no new UI |
| **Blender** | GPL-2.0-or-later | — | — | 3D modelling, sculpting and retopology | **The only real prosthetic-appliance path.** Scan → sculpt the appliance onto the performer's scanned face → flatten for mould. 🔴 **Nothing on this plane automates this and no open tool is specific to it** |
| **AliceVision / Meshroom** | MPL-2.0 | — | — | Photogrammetry pipeline | **Turns a phone-camera turntable of a performer's head into the mesh Blender needs** — the open substitute for a commercial 3D head scan. MPL is copyleft **per file**, so a wrapper around it stays proprietary while edits to its own files do not |

📌 **The honest shape of a make-up engagement, therefore: Kitsu carries the DATA, ComfyUI carries the
MODELS, Blender and Meshroom carry the PHYSICAL craft, and the make-up logic is the part you write.**
🔵 **That is a genuinely cheap position — four mature systems, no vertical incumbent to displace, and
the only competitor is a spreadsheet and a digital camera.** 🔴 **And it is cheap because the department
has never been served: the absence of an incumbent is the opportunity AND the warning, since nobody has
validated that this department will adopt software at all.**

⚠️ **Scope marks.** Kitsu's metadata was verified live this pass by
`gh api search/repositories -f q=repo:cgwire/kitsu` (**AGPL-3.0, 801★, 197 forks, pushed 2026-12-17**).
**ComfyUI, Blender and AliceVision were NOT re-censused this pass** — they are named here as the
platform context and their licences are stated from general knowledge, **not from bytes read in this
run**, unlike every repository in `agents/top.md`. **Verify before any client commitment.**

## Pass 122 (2026-12-17) — the transportation & picture-vehicle plane: **three real platforms to customise, and the ERP module nobody in film uses**

**The customisable systems on this plane, read from bytes, in the Odoo/OpenMRS/Moodle sense — real
production systems that AI can be layered onto rather than research code.**

| Platform | Owner | Licence (resolved from bytes) | What it already does | Why it is the right base |
|---|---|---|---|---|
| **Traccar** | traccar (open governance) | **Apache-2.0** | GPS tracking server, **200+ device protocols**, geofencing, trip/stop detection, reports; self-hosted or managed | 🥇 **The plane's Odoo. Permissive, pushed 2026-12-17, and it already speaks to whatever tracker is in a production truck. Nothing else on the plane needs to be written from scratch at the device layer** |
| **Fleetbase** | Fleetbase | 🔴 **AGPL-3.0** | Modular "logistics & supply chain operating system": orders, drivers, routing, fleet-ops console, extensions API | **The most complete product here and the most constrained. Internal studio deployment is fine; a HOSTED offering triggers network copyleft.** Its extension API is the cheapest route to a film-specific module |
| **Odoo — `addons/fleet`** | Odoo S.A. | **LGPL-3.0** — `LICENSE` 43,529 B, sha `abc09dad5f84`; **API says `NOASSERTION`** | Manifest read by bytes: *"Manage your fleet and track car costs"*, category `Human Resources/Fleet` — vehicles, leasing, insurance, contracts, services, costs | 🔵 **Already censused in this KB for other planes; this pass reads its fleet module specifically. The accounting and cost side of a transport department is SOLVED here and in LGPL, which is the friendliest copyleft on the plane** |
| **OpenRemote fleet-management** | OpenRemote Inc. | 🔴 **AGPL-3.0** — `LICENSE.txt` **155,036 B**, sha `f8487cf5436a`; **API says `NOASSERTION`** | Fleet/telematics layer over an IoT asset platform | A fallback if an asset-management substrate is wanted beneath the fleet layer. Same AGPL constraint |
| **ERPNext** | Frappe | 🔴 **GPL-3.0** | Full ERP; the Frappe app ecosystem includes `efeone/beams` (**MIT**), the broadcaster back-office **already censused at `verticals/solutions.md:1504`**, whose doctypes include `vehicle_log_detail`, `fuel_card_log` and `key_log` | 🥇 **The only place in open source where production vehicle logs are already modelled for a MEDIA organisation — found by `seal_v2` before this pass's census, on this KB's own shelf** |

📌 **The gap this table makes visible: every row is competent at *the vehicle* and no row knows anything
about *the shoot*. None models a picture vehicle as a dressed, continuity-bound prop, a unit move against
a shooting schedule, or a driver call time derived from a call sheet. That join — and only that join — is
what a studio engagement would be building.**

### The commercial layer, and it is suppliers rather than software

**There is no proprietary "transportation department platform" to compete with either.** What exists is a
**vehicle-supply trade**, and it is a referral market, not a software market:

- **North America:** Movie Picture Cars and Picture Vehicle Rentals both issued June-2026 releases
  advertising nationwide picture-car fleets across the US, Canada and the UK; **M.K. Picture Car Services**
  (Toronto) supplies period and unusual vehicles. **Sony Pictures' own transportation department runs a
  named fleet — eight 15-passenger Ford E-350 vans, eight trailers and 84 power units plus tractors.**
- **EMEA:** **Enterprise** states it works with the transportation teams at Pinewood, Shepperton and
  Warner Bros. UK; **Motorhouse Hire** has supplied the industry since the 1970s; a UK supplier advertises
  a **400+ vehicle "fully compliant" fleet** — ⚠️ *"compliant"* here means roadworthiness and driving-time
  law, which is the constraint identified in `intel/trends.md`. German picture-vehicle supply appears on
  **Crew United** listings rather than through any platform.
- 🔴 **All supplier claims in this section are VENDOR SELF-DESCRIPTION from marketing pages and trade
  directories. No pricing, no fleet audit and no independent verification was obtainable. They are leads,
  not data, and are marked so.**

🔴 **`122-P12` HOLDS: no studio, no transport union and no picture-vehicle supplier has a maintained
permissive repository.** `teamsters`, `ht399`, `local399`, `local817`, `amptp`, `iatse`,
`cinemavehicles`, `picturecarwarehouse`, `studiopicturevehicles` **do not exist as GitHub accounts** (9 of
10 return a `422` "resources do not exist"). 📌 **`local155` DOES exist — and READING it, per the
`shiseido` discipline pass 121 established, it holds `local155/local` and `local155/1`, both 0★, both
empty, both 2025, no description and no licence. A private individual, not Teamsters Local 155.**


---

## Pass 123 (2026-12-17) — the water-unit platform layer: Signal K is the Odoo of this plane

**Plane:** marine & water units / picture boats.

**The customisable real systems on this plane, and which of them can carry AI on top:**

| Platform | Licence | Role | Can Globant build on it? |
|---|---|---|---|
| **[Signal K server](https://github.com/SignalK/signalk-server)** (454★, Apache-2.0, 10,172 B verified) | **Apache-2.0** | The **open marine data standard and server**: normalises NMEA 0183 / NMEA 2000 / AIS into JSON over HTTP and WebSocket, with a plugin architecture | ✅ **YES — this is the platform.** Permissive, plugin-extensible, actively pushed (2026-12-12). An AI layer attaches as a Signal K plugin without touching anyone's copyleft |
| **[OpenCPN](https://github.com/OpenCPN/OpenCPN)** (1,534★) | **GPL-2.0** (bytes UNRESOLVED) | The chartplotter a vessel runs: S-57 vector ENC + BSB raster display, GPS input | 🔴 **NO for product.** Reference implementation and a thing to *interoperate with*, never to link |
| **[OpenPlotter](https://github.com/openplotter/openplotter-settings)** (95★) | **GPL-3.0** | The Raspberry-Pi marine distribution assembled around Signal K | ⚠️ **Deployment target, not a codebase.** Ship a Signal K plugin that *runs on* OpenPlotter; do not fork OpenPlotter |
| **[Subsurface](https://github.com/subsurface/subsurface)** (3,243★, 18,092 B GPL verified) | **GPL-2.0** | The canonical dive-log: dive computer import, profile analysis, the de-facto dive record schema | 🔴 **NO for product** — but its **data model is the thing to copy conceptually**, and schema ideas are not copyrightable expression |
| **[BoatOS](https://github.com/bigbrainlabs/BoatOS)** (26★) | **GPL-3.0** | Offline navigation, AIS, engine monitoring, logbook and weather on a Pi | ⚠️ Copyleft; useful as the *evidence* that the offline-first architecture is viable on cheap hardware |
| **[StudioBinder, Yamdu, SetHero, Croogloo](https://www.studiobinder.com/)** *(already catalogued in this file)* | **Proprietary SaaS** | Production management: call sheets, schedules, breakdowns | ❌ Closed. **And none of them models a water unit, a tide window or a dive plan** — the gap this pass is actually about |

📌 **The Odoo-shaped answer for this plane is Signal K**, and the comparison is exact: an Apache-2.0 server
with a plugin API, a real installed base, and a surrounding ecosystem of copyleft front-ends that a
customiser should interoperate with rather than absorb. **`verticals/solutions.md` exists to name that
platform per plane, and on the water it is not ambiguous.**

### 🔴 The gap that is a product, not a complaint

**No platform in this table — open or closed — joins the production side to the water side.** A water-unit
day needs, in one artefact: the call sheet, the tide and weather window, the non-film vessel traffic in the
shooting box, the safety-diver gas and decompression envelope, and the signed safety talk. **Five systems,
five formats, and the join is done on paper by a marine coordinator.** The open pieces for four of the five
exist and are permissively licensed (Signal K, GasPlanner, `vessel-traffic-mcp`, `chartiles`); the fifth —
the production record — exists only as one MIT Claude skill with 1★
([travisoberlander/film-production-manager](https://github.com/travisoberlander/film-production-manager)).
📌 **That is a greenfield build on a permissive base with a named regulatory artefact as its output. Price
it as new build, not as integration.**

## Pass 124 (2026-12-18) — the set-construction platform layer: **the drafting standard is proprietary, the one open tool is a plug-in to it, and the shop-management tier does not exist**

**The question this file exists to answer — "what real system can we customise with AI on top?" — has three
different answers on this plane, and one of them is "none".**

### Tier A — the drafting platforms the department actually runs on (all proprietary)

| Platform | Status | Role on the plane | AI/customisation surface |
|---|---|---|---|
| **AutoCAD** | 🔴 Proprietary | **The construction-drawing standard.** Set construction drawings ship as 2D AutoCAD | 🥇 **`U-C4N/Autocad-MCP` (MIT, 625★)** is the permissive agent bridge — see `agents/top.md` |
| **SketchUp + LayOut** | 🔴 Proprietary | Covers most smaller builds; the art department's modelling default | 🥇 **`OpenCutList` (GPL-3.0, 645★)** is a SketchUp extension — the open tool is a *plug-in to a closed host* |
| **Vectorworks Spotlight** | 🔴 Proprietary | Theatrical & event work: scenery and lighting plot in one document | No open agent bridge found |
| **Rhino + Grasshopper** | 🔴 Proprietary | Parametric, fabrication-ready scenic geometry | Grasshopper is the parametric habit the open stack has to displace |

### Tier B — the open platforms that can replace or flank Tier A

| Platform | Repo | Licence (bytes) | ★ | Customisable with AI on top? |
|---|---|---|---|---|
| **FreeCAD** | [FreeCAD/FreeCAD](https://github.com/FreeCAD/FreeCAD) | ⚠️ LGPL-2.1 | 36,673 | 🥇 **Yes, and it is the only open host with a mature agent ecosystem** — 4 independent MCP servers censused |
| **Blender** | [blender/blender](https://github.com/blender/blender) | ⚠️ GPL (API `NOASSERTION`) | 23,879 | Yes — `mcp-for-blender` (GPL-3.0, 39,725★), `blender-skills` (MIT, 8,438★) |
| **build123d** | [build123d/build123d](https://github.com/build123d/build123d) | **Apache-2.0** | 4,163 | 🥇 **Yes, and it is the permissive one.** Code-CAD: the model IS source, so an agent's output is diffable and reviewable |
| **Speckle** | [specklesystems/speckle-server](https://github.com/specklesystems/speckle-server) | 🔴 Apache-2.0 **+ EE carve-out** | 870 | Partly — the collaboration/workspace modules are **not** Apache |
| **IfcOpenShell** | [IfcOpenShell/IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell) | ⚠️ LGPL-3.0 | 3,079 | Yes, for anything that needs BIM/IFC interchange |

### Tier C — shop management, scheduling, labour and materials budget

🔴 **THIS TIER IS EMPTY, AND THE EMPTINESS IS MEASURED, NOT ASSUMED.** There is no Odoo, no OpenMRS, no
Moodle for a scene shop. Measured this pass, every probe read rather than counted:

| Probe | Count | What reading it showed |
|---|---|---|
| `set construction scheduling film` | **0** | True zero |
| `art department film in:name` | **0** | True zero |
| `theatre scenery software` | **0** | True zero |
| `theatrical rigging open source` | **0** | True zero |
| `stagecraft in:name` | 197 | 🔴 **Read top 12: ZERO are theatre stagecraft.** CI/CD "stage" pipelines, LLM slide tools, a Claude Code plugin, ticketing. One 3★ Unity theatre toy from 2021 |
| `scenic in:name` | 1,796 | 🔴 **Read top 8: ZERO are scenic art.** A JAX vision library, Rails DB views, an Elixir UI framework, a gene-regulatory-network package (×3), an autonomous-driving scenario DSL |
| `iatse in:name` | 26 | 🔴 **Read ALL 26: ZERO are union-published.** Ukrainian surnames (`Iatsenko`, `Iatsentyi`), `IATSeg` (image segmentation), `IATSearch`, student mockups. **Every one is 0★** |
| `esta tsp entertainment in:name` | **0** | 🔴 The ANSI-accredited standards body for this industry publishes **nothing** |

📌 **The three genuinely union-adjacent artefacts that do exist — an IATSE 478 member-tools repo, a Local 16
stewards' payroll macro, a Local 856 work-activity logger — are 0★, unlicensed, single-author scaffolding.
The craft's software exists only as individual members' private workarounds.** 🥇 **Third consecutive
industry in which no union or standards body publishes a single open repository** (pass 123: marine;
`healthcare c44`: IDDSI/ASHA/ESSD). **This is now a structural law of below-the-line work, not a finding.**

🥇 **THE BUILD DECISION, IN ONE SENTENCE.** The only maintained tool that does the carpenter's real job
(`OpenCutList`) is **GPL-3.0 inside a proprietary host**, so Globant cannot ship it and cannot extend it
cleanly — **which makes the materials/cut-list/load tier the one genuinely greenfield, permissively-buildable
opportunity on this plane**, with `build123d` (Apache-2.0) as the geometry spine and `SVGnest`/`DeepNestPort`
(MIT) as the nesting engine. **Price it as new build on a permissive base, not as integration.**

---

## Pass 125 (2026-12-19) — catering & craft service: **Tier C is empty again, and the incumbent has no repository**

Tiering is by **what a client engagement may actually ship**, not by popularity. Every licence below was read
from bytes on the measured `default_branch`.

### Tier A — permissive, buildable, shippable to a client

| Platform | Licence | ★ | What it already does | The AI layer to add |
|---|---|---|---|---|
| **[grocy](https://github.com/grocy/grocy)** | **MIT** (1,096 B) | 9,782 | Stock by location, batch + expiry tracking, products, units, chores, barcode intake | **Expiry-risk and shortfall forecasting across a shoot calendar.** This is the craft-truck inventory problem with the data model already built |
| **[Chicago/food-inspections-evaluation](https://github.com/Chicago/food-inspections-evaluation)** | **MIT** (read from bytes; API wrongly says NOASSERTION) | 476 | A city government's model predicting *critical* violations from inspection history | **Vendor qualification scoring**: rank candidate caterers in a shooting location by predicted critical-violation risk |
| **[openrecipeformat](https://github.com/techhat/openrecipeformat)** | **Apache-2.0** (by reference) | 153 | A recipe interchange spec that names `critical_control_point` | The interchange format between a menu agent and a HACCP log. ⚠️ Unmaintained since 2022-10 |
| **[haccp-log](https://github.com/InGarlicBreadWeTrust/haccp-log)** | **MIT** (1,077 B) | 0 | Stdlib-only cold-chain log, time-temperature-abuse detection, SHA-256 audit chain, no network | **The audit substrate.** Zero dependencies and zero egress make it the one component that survives a studio security review unmodified |

### Tier B — real systems, customisable with AI on top, but the client must accept copyleft

| Platform | Licence | ★ | Note |
|---|---|---|---|
| **[Odoo](https://github.com/odoo/odoo)** | **LGPL-3.0** | 56,569 | **The plane's ERP.** Purchase + Inventory + Lunch + Restaurant/POS already model supplier → stock → meal → settlement. Default branch is **`20.0`**, not `main` |
| **[Mealie](https://github.com/mealie-recipes/mealie)** | **AGPL-3.0** | 14,196 | Recipes, meal plans, shopping lists, full API. Default branch **`mealie-next`** |
| **[Hi.Events](https://github.com/HiEventsDev/Hi.Events)** | **AGPL-3.0** | 4,233 | Head-count, check-in, per-attendee ordering. Licence file is spelled **`LICENCE`**; default branch **`develop`** |
| **[Foodsoft](https://github.com/foodcoops/foodsoft)** | **AGPL-3.0** | 362 | Group ordering and order cycles, maintained since 2009 — the closest thing to a crew-feeding settlement engine |
| **[OpenHACCP](https://github.com/krautdawg/openhaccp)** | **AGPL-3.0** | 0 | 🇩🇪 **Four days old.** The only artefact that ships **limit values with their legal basis** and an inspector-ready PDF. Names `Catering, Kantine` in its own scope |

### Tier C — film-specific set catering / craft service

🔴 **EMPTY. Measured, not assumed.** Eight GitHub probes, four market-language probes and nine web searches
returned **zero** open-source artefacts modelling an on-set craft-service or film-catering operation.

**The incumbent is proprietary and has no repository** (⚠️ **reported; `crafty.film` is refused by this
environment and was not verified live**)**:** **[Crafty Film](https://crafty.film/)** — crew order
from their phones, the craft-service provider receives orders in a web app, with order and inventory
management and ready-notifications. There is no open equivalent, no fork, and no standard it implements.

📌 **Fifth consecutive plane in this KB where Tier C is empty while Tier A/B are rich. That is no longer a
finding about catering — it is the structural shape of below-the-line film crafts, and it is the reason
this studio sells services rather than products into them.**

### ⛔ Do not build on

| Platform | ★ | Why |
|---|---|---|
| [TandoorRecipes/recipes](https://github.com/TandoorRecipes/recipes) | 8,784 | **Commons Clause.** Bars *"fees for hosting or consulting/support services"* **by name** — the prohibited act is our billing model |
| [databricks.../lakehouse-industry-data-models](https://github.com/databricks-industry-solutions/lakehouse-industry-data-models) | 259 | **"DB license"** — usable only in connection with Databricks Services. Its `restaurants/` schemas are excellent and unusable elsewhere |
| [O-Nics/haccp](https://github.com/O-Nics/haccp) | 0 | README asserts MIT · manifest declares `"license": ""` · no licence file. No grant |
| [intel-retail/storewide-loss-prevention](https://github.com/intel-retail/storewide-loss-prevention) | 1 | Kitchen food-safety CV use case with **no grant anywhere** |


## Pass 126 (2026-12-23) — animal performers & wrangling: **Tier C is empty for the fourth consecutive plane, and the most production-ready platform on the plane is NON-COMMERCIAL by a bespoke NGO licence**

✅ **`126-P5` CONFIRMED in all four regions.** There is **no open-source vertical platform for animal
talent, animal booking, on-set welfare records or humane-certification compliance** — nothing that stands
to this plane as Odoo stands to ERP or OpenMRS to healthcare. Searched: `animal talent`, `animal casting`,
`humane certification`, `camera trap data management platform`, `animal shelter management`,
`film production management open source`, plus `hi`/`th`/`vi`/`tl` probes. **What exists is adjacent and
addresses a different referent.**

### What is actually there, and why each one is the wrong shape

| Platform | Repo | License (read from bytes) | Stars | What it really is |
|---|---|---|---|---|
| **Animl** | [tnc-ca-geo/animl-frontend](https://github.com/tnc-ca-geo/animl-frontend) | 🔴 **"The Nature Conservancy Limited License"** — bespoke, **901 words**, `4297b006fa9b` | 27 | The most production-ready camera-trap platform in the census. **Perpetual, worldwide, derivative works allowed — and expressly NOT for "any commercial, promotional, endorsement, advertising or merchandising use."** The API reports `NOASSERTION`; the bytes report a prohibition |
| OpenGate | [opengateapp/opengate](https://github.com/opengateapp/opengate) | ⚠️ **GPL-3.0** (5,644 w) | 2 | 🥇 Free film production management with **screenplay, breakdown and stripboard** — and **script breakdown is precisely where an animal requirement enters a production.** The right insertion point, the wrong licence, two stars |
| trapir | [hhandika/trapir](https://github.com/hhandika/trapir) | **MIT** (169 w) | 0 | Cross-platform camera-trap data management. Small and permissive — the only forkable base here |
| PawPath | [xiaoyixuan0308-cyber/pawpath-shelter-management](https://github.com/xiaoyixuan0308-cyber/pawpath-shelter-management) | **MIT** (170 w) | 154 | Shelter and adoption workflows. **Referent is rescue, not performance** — an animal to be rehomed, never an animal under direction |
| Hospitium | [ninetwentyfour/Hospitium](https://github.com/ninetwentyfour/Hospitium) | 🔴 **NO LICENCE FILE** | 37 | Rescue/shelter management, unmaintained since 2021-07-19 and ungranted |
| RefuPet / petsync | [hackapet-project/petsync_web_V2](https://github.com/hackapet-project/petsync_web_V2) | ⚠️ **AGPL-3.0** (5,535 w) | 6 | Web shelter platform; AGPL makes it a poor base for a hosted client deliverable |

### 🥇🥇 The procurement sentence for this plane

**An engagement on this plane buys an integration, never a platform.** The only permissive bases are a
0★ data-management app and the observation stack in `repos/foundations.md`; the only platform that behaves
like a product (**Animl**) **cannot be used commercially**, and the only tool that sits where the work
actually begins (**OpenGate**'s script breakdown) is **GPL-3.0 with two stars**. 📌 **Globant's billable
unit here is the join between a permissive observation stack and a greenfield compliance record** — see
`compose/patterns.md` pass 126.

🔵 **`NOASSERTION` resolved by bytes once again changed the verdict, not merely the label** (pass 125's
debt 3, fifth plane running): Animl's `NOASSERTION` hides an explicit commercial prohibition, which is the
difference between a reference architecture and a legal problem. **A licence audit that trusts the API
field would have shipped it.**

## Pass 127 (2026-12-23) — grip, rigging & dolly: **Tier C is empty for the fifth consecutive plane, but for the FIRST time the proprietary incumbent is a mature, dominant product**

✅ **`127-P3` CONFIRMED.** There is **no open-source vertical platform for grip equipment management,
rigging documentation, lift planning or on-set work-at-height compliance** — nothing standing to this plane
as Odoo stands to ERP, OpenMRS to healthcare or Moodle to education. Searched: `stage rigging`,
`rigging plot`, `truss calculator`, `camera crane`, `grip truck`, `c-stand` (unprobeable, see
`agents/top.md`), plus Spanish `slider camara`, `dolly camara`, `grua camara`, `maquinista cine`.

🥇🥇🥇 **And here this plane breaks the pattern of the last four.** On carpentry (124), catering (125) and
wrangling (126) Tier C was empty *and so was the market* — the incumbent had no product and often no
repository. **On this plane the incumbent is excellent.**

| Platform | Licence | What it is | Shape |
|---|---|---|---|
| **Vectorworks Braceworks** | 🔴 Proprietary add-on | Models entire rigging systems in 3D — trusses, hoists, loads — with structural analysis of the rigged result | **Tier D, and it is the category king.** The drafting standard of the industry |
| **SkyCiv** | 🔴 Proprietary, cloud, 14-day trial | Cloud structural analysis, marketed explicitly for **event rigging** | Tier D |
| **RigMechanix** (SourceForge) | ⚠️ **Licence unverified — not on GitHub, not `ls-remote`-gateable** | *"Rapid safety analysis of 1D and simple 2D rigged structures"* with an expandable truss and beam database | 🥇 The **nearest open-source fit on Earth**, and this KB cannot verify its licence through any channel it trusts |
| **StageBuilder Pro** | 🔴 Proprietary, free-to-use, browser | Stage plot builder | Tier D |
| [`nebulabroadcast/nebula`](https://github.com/nebulabroadcast/nebula) | ⚠️ **GPL-3.0**, 333★, pushed 2026-12-18 | MAM + broadcast automation in 24/7 use since 2012 | Adjacent tier: it manages the *output*, never the equipment |
| [`tiezhu996/stage-rigging-cue-interlock`](https://github.com/tiezhu996/stage-rigging-cue-interlock) | 🔴 **NO LICENCE FILE** | The most product-shaped rigging-safety application found — **and it is an agent-evaluation fixture** (21 `bugNNN_red`/`green` branches, 0★) | **Tier F: the fixture tier.** Shaped like a product, usable by nobody |

### 🥇🥇 The procurement sentence for this plane, and it is the inverse of pass 125's and 126's

**On the last three planes the advice was "there is nothing to buy, so build." Here it is "there is
something excellent to buy, and it is closed — so integrate, do not rebuild."** Braceworks already solves
the hard part (structural analysis of a rigged truss system), it is embedded in the drafting tool every
designer already runs, and no open-source project is within reach of it.

📌 **Where the open layer wins is BELOW and BESIDE it, never against it:**

- **Below** — [`JWock82/PyNite`](https://github.com/JWock82/PyNite) (**MIT**, 807★, pushed 2026-12-19)
  gives load cases and load combinations in Python, which is what you need to *automate* a check, not to
  *draw* one. Braceworks is interactive; PyNite is scriptable. **That is the gap and it is permissive.**
- **Beside** — nothing in Tier D produces the one artefact every region's safety regime actually demands:
  **the record that a competent person inspected this rig, on this date, against this limit.** Braceworks
  proves the design; **no product proves the day.**

🔵 **`NOASSERTION` and `NONE` again decided rather than labelled:** the two most product-shaped artefacts
on the plane (`digitalbird01/DigitalBird-Camera-Slider`, 119★, *"Professional level DIY Camera Motion
Control System"*, and the cue-interlock fixture) both carry **no licence file at all**. Sixth consecutive
plane on which reading the bytes changed the verdict rather than the metadata.

## Pass 128 (2026-12-24) — animatronics, creature effects & puppetry: **Tier C is empty for the SIXTH consecutive plane, and the incumbent this time is a 2009-era Windows application nobody has replaced**

### Tier A — the craft tool (choreograph a mechanism)

| Platform | Licence | Shape | Verdict for client work |
|---|---|---|---|
| **Visual Show Automation (VSA)** | 🔴 **Proprietary, Windows-only** | The category incumbent for animatronic choreography | **Dominant by default, not by quality.** Named in community discussion as the benchmark since at least 2009; no successor found. 🔴 **Reported from search extracts — the vendor's own site was not opened** (`128-G3`) |
| [Springwald/AnimatronicWorkbench-AWB](https://github.com/Springwald/AnimatronicWorkbench-AWB) | ✅ **MIT by the bytes** (API: `NOASSERTION`) | Desktop editor + thin clients to choreograph animatronic movements | 🥇 **The only open artefact in this KB that is product-shaped for this craft.** 10★, pushed 2026-11-15, actively developed, and carries an SBOM. **The realistic open starting point** |
| [mcallegari/qlcplus](https://github.com/mcallegari/qlcplus) | ✅ **Apache-2.0** | DMX / Art-Net / sACN / **OSC** show control | 🥇🥇🥇 **1,615★, pushed 2026-12-23.** Not animatronics — but it is the mature, permissive, *maintained* timeline-and-transport layer, and animatronic controllers already accept its protocols |

### Tier B — the protocol and transport layer

| Platform | Licence | Role |
|---|---|---|
| [OpenLightingProject/ola](https://github.com/OpenLightingProject/ola) | **LGPL-2.1** (read from `COPYING`, 26,436 B) | Translates between every DMX transport. Deploy as a separate process; do not link |
| **Generic Pan-Tilt (MIT Media Lab)** | Reported open-source; **licence NOT verified** (`128-G4`) | Two-axis motion platform for entertainment and research, **DMX512-A** with modular payloads. 🔴 **Project page not opened; no repository located this pass — recorded as unverified, not as a row to build on** |
| [x42/libltc](https://github.com/x42/libltc) | **LGPL-3.0** | Linear timecode — locks a creature move to the camera roll |

### 🔴 Tier C — shop management, scheduling, labour and materials budget: **EMPTY, sixth consecutive plane**

**Seven probes, all phrases quoted (`3050-R6`), all true zeros:**

| probe | `total_count` |
|---|---|
| `"creature shop" management` | **0** |
| `"prop shop" inventory` | **0** |
| `"animatronic maintenance"` | **0** |
| `"servo inventory"` | **0** |
| `"puppet rehearsal"` | **0** |
| `"creature fabrication"` | **0** |
| `"fx shop" scheduling` | **0** |

Plane-level context: `"creature effects"` = **1** repository on Earth; `"creature shop"` = **1**.

📌 **Sixth consecutive plane with a rich Tier A/B and an empty Tier C** (123 wardrobe-adjacent, 124
carpentry, 125 catering, 126 wrangling, 127 grip, 128 animatronics). 🥇 **That is no longer a per-plane
observation. The open-source world builds the CRAFT'S INSTRUMENT and never the CRAFT'S BUSINESS — a
maker will publish the thing that moves a servo and will not publish the thing that tracks whose servo
it was, what it cost and when it was serviced.** 🔑 **For Globant this is the single most repeatable
product opening in six passes: the business layer of a physical craft is unoccupied in both directions —
no open tool and, except for the choreography incumbent, no closed one either.**

🔴 **One honest caveat on the "empty" verdict (`3050-R2`):** these are **probe zeros**, and this pass
proved its own fleet-prescribed verification instrument returns a uniform false negative. A zero means
*GitHub's repository index returns nothing for this phrase*, not *the artefact does not exist*. The
nearest counterexample is already in Tier A's neighbourhood: **`eurofurence/fursuit-reg-tool` (MIT, 3★,
pushed 2026-12-18) is a real registration-and-management system** — it just manages **convention
attendees rather than shop jobs**, and no Tier C probe would ever have surfaced it.

## Pass 129 (2026-12-25) — set lighting & the electrical department: **Tier C is NOT empty for the first time in seven planes — it holds five storefronts, and every one of them is 0★ and unlicensed**

Six consecutive planes (124–128) returned Tier C — the *business* layer of a physical craft — as a set of
true zeros. 🔴 **This pass breaks that streak, and the way it breaks matters more than the streak.**

### Tier A — the platform layer that exists and can be built on

| Platform | Repo | Licence (bytes) | Stars | Last push | What it is |
|---|---|---|---|---|---|
| QLC+ | [mcallegari/qlcplus](https://github.com/mcallegari/qlcplus) | **Apache-2.0** (10,173 B `COPYING`) | **1,617★** | 2026-12-23 | Cross-platform lighting-control desk. 🔴 **Pass 31's plane, not this one** — it controls fixtures, it does not plan, power or inventory them |
| Open Lighting Architecture | [OpenLightingProject/ola](https://github.com/OpenLightingProject/ola) | **LGPL-2.1** (26,436 B `COPYING`; API says `NOASSERTION`) | 775★ | 2026-10-14 | The protocol router — "the travel adaptor for the lighting industry". Also pass 31's |
| Direct Light | [oukeming64-tech/direct-light](https://github.com/oukeming64-tech/direct-light) | **MIT** (1,066 B) | 92★ | 2026-09-05 | 🥇 **The one customisable system actually on this plane.** Front-end only, no backend, MIT, with a documented plan-package export format |

### Tier C — the shop floor: lighting-package inventory, prep, rental return, power planning

**Probed 2026-12-25, every phrase in quotes (`3050-R6`), every non-zero READ (`127-R4`):**

| Probe | Total | What was behind it |
|---|---|---|
| `"lighting package" rental` | **0** | True zero |
| `"cable ramp"` | **0** | True zero |
| `"power distribution" entertainment` | **0** | True zero |
| `"amperage" calculator lighting` | **0** | True zero |
| `"electrical load" calculator film` | **0** | True zero |
| `"lamp inventory"` | **7** | 🔴 **Zero film.** Lighthouse lamps (maritime), mining cap lamps, **salt lamps**, a VIIRS satellite simulator |
| `"equipment rental" film lighting` | **2** | Two same-owner SEO pages (`hwong0809/beijing-…`, `/china-film-equipment-rental`), 0★, no licence — species 6 |
| 🥇 `"gear rental" film` | **5** | **Five REAL film gear-rental systems.** See below |

**The five, read individually — this is the tier, in full:**

| Repo | Licence | Stars | Last push | What it is |
|---|---|---|---|---|
| [daniels-project-space/db-cinema-v2](https://github.com/daniels-project-space/db-cinema-v2) | **none** | 0★ | **2026-12-25** | Standalone transactional film-gear rental storefront — **pushed the day of this pass** |
| [shridharshini-12/lensrent](https://github.com/shridharshini-12/lensrent) | **none** | 0★ | 2026-11-18 | Camera & film gear rental platform |
| [elkirkmo/grip-app](https://github.com/elkirkmo/grip-app) | **none** | 0★ | 2026-11-02 | Front end for a production house's gear rentals |
| [smbale/neomovie-os](https://github.com/smbale/neomovie-os) | **none** | 0★ | 2026-08-30 | Low-budget indie-film production hardware/software stack |
| [Dplaksya/waxwing-on-set](https://github.com/Dplaksya/waxwing-on-set) | **none** | 0★ | 2026-05-28 | A Toronto gear-rental van's site |

🥇🥇🥇 **`129-R5` — Tier C changed STATE, not size, and the new state is worse for a buyer.** For six planes
the finding was *nobody has built the business layer*. Here **five people have built it, within the last
seven months, and all five shipped it with 0★ and NO LICENCE FILE.** 📌 **"Absent" and "present but
unadoptable" look identical in a count and are opposite in an engagement:** an absent tier is a
greenfield build; this tier is **five existing codebases a client cannot legally use**, which is a
*licensing* conversation, not a *build* conversation. 🔑 **For Globant the opening is unchanged but the
pitch inverts: the gap is not imagination, it is that nobody who builds this ever adds a LICENSE file.**

🔴 **Honest caveat (`3050-R2`):** these are probe results. `"gear rental" film` = 5 means GitHub's
repository index returns five for that phrase — the craft's real shop-floor software is overwhelmingly
proprietary SaaS, which no GitHub probe can see at all.

### The incumbent, and the gap that is genuinely empty

The category incumbents here are **proprietary and unchallenged**: lighting-plot drafting is **Vectorworks
Spotlight** and **WYSIWYG**; rental/inventory is **Flex Rental Solutions** and **Rentman**; photometrics is
**Lightwright**. 🔴 **`129-G3`: none of these was verified this pass — they are named from craft
discussion in search extracts, no vendor page was opened.** The genuinely empty square is the join:
**nothing open connects a lighting plan to a power plan to a load calculation**, even though
`129-R1`'s general-trade calculators compute every number such a join would need.

## Pass 130 (2026-12-25) — stunts, pyrotechnics & practical special effects: **the hazard-specific business layer is a TRUE ZERO, while the generic one next to it is the same unadoptable shelf pass 129 found — so Tier C's state is a property of the CUT**

### The probes, with their totals

| Tier-C probe | Total | What is there |
|---|---|---|
| `explosives magazine inventory` | **0** | 🔴 **True zero.** Nothing, at any licence |
| `explosive inventory management` | **0** | 🔴 **True zero** |
| `safety certification tracking crew` | **0** | 🔴 **True zero** |
| `permit expiry tracking compliance` | **4** | Generic document-expiry trackers (`hwf-expiry-tracker` MIT, `fleet-doc-expiry-vault` MIT) — **0 on-plane**, no permit or licence semantics |
| `equipment rental management film` | **4** | All **0★**: `Film_Equipment_Rentals`, `cinegear-rental`, `film-equipment-warehouse-mini-program` (GPL-3.0), `equipped` |
| `film production equipment rental` | **6** | All **0–1★**, incl. two Beijing/China rental storefronts — **none stunt- or SFX-specific** |

### 🥇🥇🥇 `130-R10` — TIER C'S EMPTINESS IS A PROPERTY OF THE CUT, NOT OF THE PLANE

`130-P3` predicted that pass 129's broken streak would stay broken: **≥ 1 real on-plane running system,
0 of them permissively licensed.** The outcome is **SPLIT, and the split is the finding**:

- **Cut the plane at the HAZARD** — magazine stock, explosive consumption logs, shot permits, competence
  certification — and Tier C is a **true zero on three of three probes**. The streak *resumes*.
- **Cut it at the adjacent GENERIC film-rental layer** and you get exactly pass 129's `129-R5` state:
  real storefronts, all 0–1★, licence absent or copyleft, **present but unadoptable**.

📌 **So pass 129's "Tier C changed state, not size" and passes 123–128's "Tier C is empty" are both
true, of different cuts of the same territory.** 🥇 **This reproduces pass 126's law — the licence
constant is a property of the CUT, not of the unit — on a completely different quantity.** The rule
generalises past licences: **any census statistic of a craft plane inherits the boundary the pass drew,
and a streak counted across passes that drew different boundaries is not a streak.**

### 🔴 The commercially important blank, and the law that creates it

**There is no software anywhere for the armourer's custody chain.** `armorer firearm film` → **0**.
`prop weapon tracking` → **2**, one of which is a `surviv.io` HTML dump and the other farm spam
(`130-R2`).

**And every region's law demands exactly that artefact:**

- **North America** — California's enacted set-safety regime requires permitted armorers, firearms
  training and federal documentation, and prohibits live ammunition on sets bar narrow exceptions. The
  **ATF explosives user permit** governs acquisition, storage and use; **squibs are listed as explosives
  in federal regulation**.
- **EMEA** — London's code of practice requires a **licence holder or Registered Firearms Dealer present**
  for any live-firing weapon; the West Midlands code requires **an armourer present** for firearms or
  offensive weapons.
- **APAC** — pyrotechnicians hold a state licence with a **Special Effect Display endorsement**, and must
  **notify the regulator** of each display.
- **LATAM** — Mexico's **SEDENA** and Brazil's **Exército / SFPC** authorise per-activity, with Brazil
  naming *"empregar PCE em cenografia"* as a prohibited act absent authorisation.

📌 **Four regions, four regulators, one shared requirement: a per-item, per-person, per-event record of
custody and competence. Zero open systems produce it.** 🥇 **This is the clearest Tier-C commercial blank
this KB has recorded, because unlike an unsized market it has a NAMED legal trigger in every region.**

### What exists adjacent, and can be bent to the job

| Platform | Licence | Why it is the realistic base |
|---|---|---|
| [`ASLS-org/cueOS`](https://github.com/ASLS-org/cueOS) | **GPL-3.0**, 35,149 B, 10★ | Show-control on Cortex-M4 with real cue structures. 🔴 **GPL-3.0 and embedded — a client product built on it inherits copyleft; it is a reference design, not a base** |
| [`Ailurus98/openpyro-studio`](https://github.com/Ailurus98/openpyro-studio) | **GPL-3.0**, 34,674 B | A **Blender extension**: 3D fireworks show designer. The only open *design-time* pyro tool found |
| [`ThingEngineer/ApexPyro`](https://github.com/ThingEngineer/ApexPyro) | **Apache-2.0**, 10,947 B | 🔑 **The one permissively-licensed firing controller with continuity checking.** The adoptable base for anything that must prove a circuit was verified before it fired |

**Odoo-class verdict for this plane: there is no Odoo here.** Pass 130 searched for one and reports its
absence with the probes above rather than nominating a platform that does not serve the craft. The nearest
*adoptable* substrate is **`ApexPyro` (Apache-2.0)** at the device layer and **`OpenSquib` (CC0-1.0)** at
the initiator layer — neither of which is a business system, and both of which are named here so the next
pass does not re-discover them as a Tier-C finding they are not.

## Pass 131 (2026-12-25) — platforms for the script-supervision & continuity plane: **there is no Odoo here, the nearest base is a GPL-3.0 planning suite, and the only open spec for the craft's downstream deliverable belongs to a streamer**

**What a platform would have to do on this plane:** hold a scene/shot/take identity triple, line a script
against coverage, carry per-take notes with timecode, and emit the documents the craft is contractually
and (in one region) statutorily obliged to produce — the continuity report, the as-broadcast script, the
dialogue list.

### The Odoo-class verdict, stated with its probes

**There is no Odoo here**, and the probes are printed so the next pass re-tests rather than inherits:
`script continuity app film` → **0** · `dialogue list timecode transcription` → **0** ·
`spotting list subtitle` → **0** · `CCSL combined continuity` → **0** · `as-broadcast script` → **3,
none on plane**. The nearest candidates are not business systems:

| Platform | Licence (byte-read) | Why it is the realistic base — and its catch |
|---|---|---|
| [`koosoli/OpenShotDesigner`](https://github.com/koosoli/OpenShotDesigner) | 🔴 **GPL-3.0**, 35,809 B, **67★**, pushed 2026-12-24 | **The only running system that lines a script.** Planning suite naming script supervisors explicitly: lined script, shot list, floor plan, storyboard, equipment manifest. 🔴 **GPL-3.0 — a client product built on it inherits copyleft. It is a reference design and an evaluation target, not a base** |
| [`UniversalScheduleStandard`](https://github.com/UniversalScheduleStandard/UniversalScheduleStandard) | **CC BY 4.0**, 13,754 B, 19★ | 🔑 **The data model, not the app.** An open proposal for transporting breakdowns and schedules — the only standards-shaped asset adjacent to the craft, and permissively licensed. **Adopt the schema, build the app** |
| [`Netflix/ttal-dapt-conv`](https://github.com/Netflix/ttal-dapt-conv) | **Apache-2.0**, 11,343 B, 0★ | 🔑 **The one permissive tool on the downstream deliverable**, and it maps a streamer's internal **TTAL** to the **W3C DAPT** profile of TTML2. **The open standard exists at the far end of the pipeline and nowhere at the near end** |
| [`ctonick/LinedBinder`](https://github.com/ctonick/LinedBinder) | **MIT**, 1,069 B, 0★, 2026-12-23 | The only permissive lined-script implementation in existence. 🔴 **macOS-only and self-described "(unsupported)" two days after publication** |
| [`timmcglinchey/film-tool-hub`](https://github.com/timmcglinchey/film-tool-hub) | 🔴 **no licence file** | **INHERITED.** The printable pack — take log, continuity form. **Still the honest state of the art: the platform layer of this craft is paper** |

### What the buyer's spec actually demands — read this before designing anything

The **as-broadcast script is a private standard, not a public one**, and the published shape of it comes
from Netflix's Partner Help Center **Dialogue List Style Guide**, which calls the Dialogue List *"the
as-broadcast script"* and requires:

- a **three-tab Excel file** — transcription, change log, project info;
- transcription columns running **In-Timecode → Annotations**, including **Burned-In Subtitle** and
  **On-Screen Text**, timed to the **final** version of picture;
- a revision table setting the previous version beside the current one with a description of the change,
  **versioning from 1.0, +.1 per delivery**;
- **no logos, identifiers or fulfilment-partner credit** anywhere in the file.

📌 **That is a schema, a diff format and a version policy — i.e. a specification a tool could target
directly — and no open tool targets it.** 🔴 **It is also a per-buyer spec: the dubbing deliverable is a
different format (TTAL) from the same buyer, which is why `ttal-dapt-conv` exists at all.**

### Tier C — the commercial blank, and this time it has a NEW legal trigger

**Zero open systems produce a continuity report, an as-broadcast script or a CCSL.** What changed in 2026
is the reason a client will pay for one:

- **EU AI Act Article 50 transparency obligations apply from 2 August 2026**, reaching any producer
  worldwide whose content is foreseeably disseminated in the EU, with a **creative carve-out** that
  concedes an intrusive label *"may undermine the experience of a film"* — i.e. **the disclosure has to be
  carried in the paperwork rather than burned into the picture**.
- Studios are reported to require **internal disclosure of AI-assisted workflows and human oversight of
  creative decisions** as a condition of using the tools at all.
- **India requires the delivery of the full shooting script with dialogues to the state board** (see
  `intel/market.md`, APAC) — the only jurisdiction found where the craft's own document has a statutory
  consequence.

🥇 **Three duties, one document.** Per-shot AI disclosure, per-shot studio governance and a per-film
statutory deposit all need the same artefact: **a per-take record that says what was shot, how, and with
what.** The script supervisor's log is the only document in production that is already per-take.
🔴 **And the open tier that would carry it is ten repos summing to 79★, six of them unlicensed.**

## Pass 132 (2026-12-25) — platforms for the unit-stills, publicity & EPK plane: **there is an Odoo here, it is called a DAM, and every one of them is copyleft or unlicensed**

### The Odoo-class verdict, stated with its probes

**Unlike pass 131 — where the answer was "there is no Odoo here" — this plane HAS a platform class: the
Digital Asset Management system.** It is the right shape (a running system, customisable, with an asset
model, rights fields and a publishing workflow) and it is genuinely open source. 🔴 **What it is not is
permissive.**

| Platform | Licence | Shape | Verdict for Globant |
|---|---|---|---|
| **ResourceSpace** | **GPL-3.0** | Full DAM, IPTC/XMP-native, used by newsrooms and museums | 🔴 **Closest functional fit on this plane, and copyleft.** Usable for a client-hosted deployment, not as a product base |
| **Pimcore** | GPL-3.0 / commercial dual | DAM + PIM + CMS, enterprise-grade | 🔴 Dual-licensed — the open edition is copyleft, the permissive path is a purchase |
| **AtroDAM** | **GPLv3** (the only licence the search channel stated explicitly) | DAM on a PIM core | 🔴 copyleft |
| **Phraseanet** | GPL-3.0 | DAM with press-distribution features — **the closest to a publicity desk** | 🔴 copyleft |
| **Nuxeo / Islandora / TACTIC / Razuna** | mixed, none verified permissive | Content repositories and archive platforms | ⚠️ **Licences NOT verified in this pass.** Named as candidates, not as findings |

🔴 **Stated as a limit, not a result: the search channel returned no MIT/Apache DAM at all, and did not
state a licence for most of the candidates above.** **Only `AtroDAM`'s GPLv3 was explicit in-channel.**
The others are carried at the licence this KB has recorded previously or as **unverified**, and a
successor should read each `LICENSE` file before any of them is proposed to a client.

### 🥇🥇🥇 `132-R7` — the two standards that would carry a performer's approval into the file BOTH exist only as PDFs

This is the commercially decisive finding of the pass, and it closes a loop pass 84 opened.

| Standard | What it would do on this plane | Repositories |
|---|---|---|
| **IPTC Photo Metadata Standard** | Defines the caption, credit, `Rights Usage Terms` and `Digital Source Type` fields a still travels with | **0** — pass 84 censused all **21** IPTC repositories and found *"NO repository for the photo metadata standard itself"* |
| **PLUS** (Picture Licensing Universal System) | **The international standard for embedding a LICENCE — who may use this image, for what, until when — inside the image** | 🔴 **0.** `PLUS picture licensing universal system` → **TOTAL = 0 repositories** |

🥇 **PLUS is the one standard on Earth designed to express exactly the duty this plane turns on, it is
referenced by IPTC and by the stock-photo industry, and it has no code anywhere on GitHub.** 📌 **Pass 84
explained a vocabulary with no machine-readable home getting no implementations. Pass 132 measures the
second instance and it is the stronger one: IPTC's standard at least has an organisation with 21 repos
around it. PLUS has nothing.** ⇒ **The write path for a performer's approval does not exist as code
because the two specifications that define it do not exist as code.**

### Tier C — the commercial blank, and who is already selling into it

🔴 **The blank is not empty of VENDORS, and that is new for a craft plane in this KB.** Search surfaced
working commercial products for exactly this duty — **talent photo approval and kill-rights workflow**
(`imageapprovals.com`, `reelstorage.com`, and `getsupers.com`, which embeds publication credits and
embargo notices in companion JSON). 🔴 **All are vendors, all are closed, and the numbers they publish
about the craft are marketing material** — see `intel/trends.md` for how this pass handled their figures.

⇒ **The gap is precisely stated: the duty is real, the buyers exist, commercial products exist, the
standards exist as PDFs, and the open tier is ZERO.** 🥇 **That is the most favourable Tier C reading of
any craft plane in the last eight passes — pass 130 found a hazard duty with no vendors, pass 131 found a
continuity duty with no vendors. This plane has demand and no open supply.**

### What exists adjacent, and can be bent to the job

**`ResourceSpace` (GPL-3.0) + `Ashampoo/kim` (Apache-2.0) + `repomonkey/PhotoScribe` (MIT)** is a
deployable approval desk today — copyleft at the platform layer and permissive at both the write layer
and the captioning layer. 🔴 **The copyleft sits in the part a client HOSTS rather than the part Globant
SHIPS, which is the only reason this is a recommendation and not a dead end.** Wiring in
`compose/patterns.md`.

## Pass 133 (2026-12-25) — platforms for the assistant-editing, conform & turnover plane: **there is no Odoo here either, and the nearest thing to one is a vendor mirror that grants nothing**

Pass 132 found a genuine platform tier (DAMs) and reported every one of them copyleft or unlicensed.
**This plane is worse: the platform tier is a PROPRIETARY product with an open plug-in surface.**

| Platform | Repo / home | Licence | ★ | What it is on this plane |
|---|---|---|---|---|
| 🔴 **Autodesk Flow Production Tracking** (ex-ShotGrid) | [fajarngo/autodesk-flow-production-tracking](https://github.com/fajarngo/autodesk-flow-production-tracking) (third-party mirror) | 🔴 **NOASSERTION** | 380 | the de-facto production tracker of the industry — **proprietary, subscription, and the 380★ repository is not Autodesk's** |
| **ShotGrid Toolkit apps** | [shotgunsoftware/tk-shotgun](https://github.com/shotgunsoftware/tk-shotgun) *(+ `-folders`, `-launchfolder`, `-launchpublish`)* | 🔴 **NOASSERTION** | 13 / 5 / 4 / 3 | the vendor's own plug-in layer: **open source code, no SPDX grant** |
| **Kitsu** (CGWire) | `cgwire/zou` · `cgwire/kitsu` | 🔴 **AGPL-3.0** | — | the one genuinely open production tracker; ⛔ **AGPL makes it unusable as an embedded component in client work** |
| **Kitsu integrations** | [EstienneG/kitsu-mcp](https://github.com/EstienneG/kitsu-mcp) · [huikku/tracker-mcp-hub](https://github.com/huikku/tracker-mcp-hub) | ✅ **MIT** | 3 · 4 | 🥇 **the agent bridge onto the tracker exists and is permissive — it is the AGPL core underneath it that is the problem** |

### 🥇 `133-R5` — the platform question on this plane has a different shape, and it is better news than it looks

📌 **Every previous craft plane asked "is there an Odoo?" and answered no. This plane should not ask it.**
The assistant editor's "platform" is **the NLE** — Avid Media Composer, Premiere, Resolve — and all three
are proprietary and are not going to be replaced. **What matters commercially is not an open platform but
an open INTERCHANGE, and that exists and is permissive: OTIO (Apache-2.0, 2,185★, Academy-governed) plus
`pyaaf2` (MIT) plus the adapter set.**

🥇 **So the Globant-relevant reading inverts the usual one.** On pass 132's plane the business layer was
copyleft and therefore closed. **Here the business layer is proprietary and therefore irrelevant — you do
not replace the NLE, you sit beside it and read its files.** 🔴 **And the file-reading layer has no
copyleft problem at all: Apache-2.0 and MIT throughout.** 📌 **This is the cleanest licence posture of any
craft plane in the last eight, and it is a consequence of the Academy Software Foundation existing.**

🔴 **The one real platform risk is maintenance, not licence:** `pyaaf2` (the AAF layer, 179★) last pushed
**2024-11-25**, `otio-avb-adapter` (the Avid-bin layer) last pushed **2022-07-10**. **The formats Avid
actually ships are read by two libraries that nobody has touched in two years.**

## The sound-post platform layer — added 2026-12-25 (pass 134)

> The M&E equivalent of Odoo for this plane is a **DAW**: a real, running system a studio already uses,
> which an agentic layer can be added to rather than replacing. All rows verified 2026-12-25 (existence by
> `git ls-remote`, licence by **reading cloned bytes**).

| Platform | Repo | License | ★ | Last push | Customisable with AI on top? |
|---|---|---|---|---|---|
| 🥇 **SoundCraft** | https://github.com/storytold/soundcraft | **Apache-2.0 + MIT (dual, both read)** | 4,894 | 2026-12-25 | 🥇🥇🥇 **Yes, and this is the exception that matters** — a clean-room DAW under a *permissive* licence, pushed the day of this pass |
| Ardour | https://github.com/Ardour/ardour | **GPL-2.0-or-later** (API: `NOASSERTION`) | 5,554 | 2026-12-24 | ⚠️ Yes via **process boundary only** — it is the professional-grade option and the licence forbids embedding |
| JUCE | https://github.com/juce-framework/JUCE | **dual GPL/commercial** (API: `NOASSERTION`) | 9,276 | 2026-12-22 | ⚠️ Yes, **with a paid licence** — the plugin substrate under most of the industry's tools |
| OpenTimelineIO | https://github.com/AcademySoftwareFoundation/OpenTimelineIO | Apache-2.0 | 2,185 | 2026-12-18 | ✅ Yes — carried from earlier passes; the one timeline interchange both picture and sound can read |
| Matchering | https://github.com/sergree/matchering | GPL-3.0 | 2,789 | 2026-12-24 | ⚠️ Service boundary only — reference-based mastering |
| VoiceStudio | https://github.com/debpalash/VoiceStudio | 🔴 **AGPL-3.0** | 135,328 | 2026-12-25 | 🔴 **No** — network copyleft; see `agents/top.md` |
| OLAAF | https://github.com/dmajorsound/OLAAF | GPL-2.0 (**17,711 B, read**) | 1 | 2026-12-24 | ⚠️ AAF import **for Reaper** — the only AAF bridge into a non-Avid DAW, and copyleft |

### 🥇🥇🥇 The licence shape of THIS layer inverts the one pass 133 found next door

Pass 133 closed the picture-side conform plane with *"the cleanest licence posture of any craft plane in
the last eight… a consequence of the Academy Software Foundation existing."* **One plane over, on the
sound side of the same turnover, the posture is the opposite:**

| | Picture side (pass 133) | 🔴 Sound side (this pass) |
|---|---|---|
| Interchange layer | Apache-2.0 (OTIO, ASWF-governed) | Apache-2.0 (**the same OTIO**) |
| Format readers | MIT (`pyaaf2`, 179★) | 🔴 **LGPL-2.1 and bespoke-zlib** (OMF) |
| Platform layer | Apache-2.0 / MIT throughout | 🔴 **GPL-2.0, GPL-3.0, AGPL-3.0, dual-commercial** |
| Most-adopted artefact | MIT | 🔴 **AGPL-3.0** |

📌 **The discriminant is not the craft and not the region — it is whether a foundation governs the
layer.** OTIO is permissive on both sides *because ASWF governs it*. The moment the plane leaves
foundation-governed interchange and reaches a **running application**, the sound side is copyleft and the
picture side is not. 🥇 **`SoundCraft` is the single counter-example, it is 2026-vintage, and it is
described by its own authors as clean-room** — which is what it takes to produce a permissive DAW at all.

🔴 **Practical consequence for an engagement, stated plainly:** a sound-post product that must *embed* a
timeline engine has **exactly one** permissive option (`SoundCraft`, 4,894★, young). Everything
battle-tested on a real dub stage is reachable **only across a process boundary** — which is an
architecture decision that has to be made on day one, not discovered at integration.

---

## Pass 135 (2026-12-25) — the foley & SFX-recording plane: **there is no vertical platform for this craft, and the nearest thing to one is a Japanese GPL tool**

> Verified this pass by `git ls-remote` + clone-read licence. The Odoo/OpenMRS question for this plane —
> *"what running system do we customise?"* — has a short answer and it is uncomfortable.

| Platform | Repo / site | Licence (read) | ★ | What it covers | Verdict for an engagement |
|---|---|---|---|---|---|
| **SoundBot** | [Huckrick/SoundBot](https://github.com/Huckrick/SoundBot) | **GPL-3.0** (35,149 B, canonical) | 73 | OSS sound-effects **library manager**: offline search, waveform edit, VST3, **Wwise write-back** | 🟡 The only end-to-end system on the plane. **Copyleft** — fine as a tool the client runs, not embeddable in a proprietary deliverable. |
| **UCS (the standard)** | [universalcategorysystem.com](https://universalcategorysystem.com) | **public-domain initiative**, v8.2.1 (Mar 2026) | — | The taxonomy and filename/metadata convention the whole industry files against | ✅ **Adopt unconditionally.** It is the one layer with no licence friction and near-total vendor adoption (Sound Ideas converted its entire catalogue). |
| **ucs-sfx-tools + EnvSound-UCS** | [JunWooBeck/ucs-sfx-tools](https://github.com/JunWooBeck/ucs-sfx-tools) | 🔴 **CC-BY-SA-4.0** | 2 | Rule-based tag→UCS relabeling, conflict resolution, stratified merge/split; **58,057-clip unified dataset** | 🟡 **Use to normalise, do not embed.** ShareAlike reaches derivative works. |
| **Ardour** | [Ardour/ardour](https://github.com/Ardour/ardour) | **GPL-2.0+** | — | The battle-tested DAW a foley stage would actually run | 🟡 Reachable **only across a process boundary** (see `ardour-mcp`, `Pattern 368`). Unchanged from pass 134. |
| **Woosh** | [SonyResearch/Woosh](https://github.com/SonyResearch/Woosh) | Apache-2.0/MIT code, 🔴 **CC BY-NC 4.0 weights** | 425 | SFX foundation model | 🔴 **Not deployable commercially as released.** The non-commercial term is on the weights, which is the part that matters. |

🔴 **The honest finding, stated plainly: this plane has no Odoo.** There is no open vertical that runs a
foley stage the way OpenMRS runs a clinic or Moodle runs a course. What exists is (a) a **standard** that is
public domain and universally adopted, (b) **two 1-kB MIT utilities** that implement a slice of it, and
(c) a **GPL library manager written in Japanese**. ✅ **That is not a gap in the search — eight craft and
deliverable nouns were probed in five languages, with positive controls in every batch.**

📌 **What this means commercially, and it is the opposite of a disappointment.** On a plane with no
incumbent platform, the integration surface is the **metadata**, not the application. UCS is free to adopt,
the vendors have already converted to it, and the client's own library is the asset. **The product is a
normaliser and a rights ledger over a library the client already owns** — which is buildable from the two
MIT utilities without inheriting anyone's copyleft, and which is exactly what the regional duties measured
in `intel/market.md` this pass turn out to require.

---

## Pass 136 (2026-12-25) — the walla, loop-group & crowd-voice plane: **no platform exists, and the one that comes closest is copyleft and Chinese-named**

**`136-P7` HIT: there is no commercial crowd-voice platform, service or application anywhere.** The
commercial tier of this plane is **library licensing** — Sound Ideas Walla Series (US$295, 425 royalty-free
broadcast WAVs), Sound Ideas Crowds & Applause 606, Travsonic Walla Collection Vol. 1–2 on Artlist, A Sound
Effect's SB100 Crowd Walla (US$50), and a Unity Asset Store collection. **There is nothing to add an agentic
layer on top of, because there is no application underneath.**

### What exists instead — the customisable systems actually adjacent to this plane

All rows: existence by `git ls-remote --exit-code` (known-absent control correctly reported ABSENT),
metadata by `search/repositories` with a `repo:` qualifier, licence read from a clone and classified by
grant clause with `licence_law3.py`. Stars point-in-time 2026-12-25.

| Platform | Licence (read) | ★ | Last push | What it is, and what it would take |
|---|---|---|---|---|
| [lid664951-crypto/transcriptionist-v3](https://github.com/lid664951-crypto/transcriptionist-v3) | **GPL-2.0** 🔴 | 109 | 2026-02-13 | 音译家 — an AI **sound-effects library manager** carrying UCS label data. The closest thing on Earth to a crowd-library application. 🔴 **Copyleft: a Globant derivative is publishable, not proprietary.** |
| [acendan/reascripts](https://github.com/acendan/reascripts) | **MIT** ✅ | 41 | 2026-09-08 | REAPER scripting suite with **UCS language tables** (`UCS_us.txt`, `UCS_se.txt`). The DAW-side integration point — REAPER is the loop-group stage's common recorder. |
| [Wavefront-Labs/skills-library](https://github.com/Wavefront-Labs/skills-library) | **Apache-2.0** ✅ (11,358 B EXACT) | 1 | 2026-12-20 | Not a platform — **the craft's method, written as machine-readable skills** with frontmatter, tags and cited sources. The spec an agent would follow. |
| [olewave/fa-bench](https://github.com/olewave/fa-bench) | **Apache-2.0** ✅ (11,358 B EXACT) | 36 | 2026-12-24 | Phone/word **timestamp-accuracy benchmark on TIMIT + Buckeye under babble noise** — the measuring stick for "is this crowd bed intelligible?" |
| [remsky/Kokoro-FastAPI](https://github.com/remsky/Kokoro-FastAPI) | **Apache-2.0** ✅ (11,357 B EXACT) | 5,836 | 2026-12-24 | OpenAI-compatible TTS serving wrapper — the deployment shell a 30-voice bed runs inside. |

**Five rows, five verified licences, no header row, no example row, no padding.** 🔴 **One of the five is
GPL-2.0 and it is the only one that is an application;** the four permissive ones are a benchmark, a
scripting suite, a documentation corpus and a serving wrapper. ✅ **This is the same license shape this file
records for M&E generally: the permissive layer is pipeline and standards, the turnkey layer is copyleft.**

### 🥇 The integration surface, and a seller confirmed it without meaning to

The Unity Asset Store walla collection is listed as **"UCS Categorized & Soundminer Metadata tagged."**
📌 **The commercial crowd-library tier has already adopted the Universal Category System** — the standard pass
135 measured as the plane's public-domain substrate (`Pattern 369`, `135-G2` still open on its terms at
source). ✅ **Confirmation from a party with no stake in this KB's thesis: on a plane with no incumbent
application, the integration surface is the METADATA, not the software.**

### What a Globant engagement actually builds here

**Not a crowd generator.** The client already owns crowd beds — they sit in the **M&E (Music & Effects)
stem** of every title in the catalogue, and every dubbed language version is laid over that same stem, which
is why the craft's own documentation describes the job as *"splitting tracks so the M&E stays usable."*

✅ **The product is a UCS-normalised, per-clip PROVENANCE AND CONSENT LEDGER over the M&E crowd beds a client
already owns** — buildable from `acendan/reascripts` (MIT) + `brettbuddin/ucsrename` and `jmrsound/ucs-tools`
(both MIT, catalogued pass 135) without inheriting anyone's copyleft, measurable with `olewave/fa-bench`
(Apache-2.0), and specified by `Wavefront-Labs/skills-library` (Apache-2.0).

🔴 **And it is the artefact that the regional duties in `intel/market.md` actually require**: California's
audio-ad disclosure from 1 January 2027 needs a per-asset synthetic/not-synthetic claim; SAG-AFTRA's
background-replica consent needs a per-performer consent record; Korea's Art. 31 and China's deep-synthesis
measures need machine-readable labels at render time; and Mexico's 14 May 2026 reform needs proof that the
cloning right was never granted by the contract. **One ledger, four duties. The crowd bed itself is not the
deliverable — the evidence about it is.**

---

## Pass 137 (2026-12-25) — the dialogue-editing & M&E / split-track plane: **there is no platform, and the only end-to-end implementation on Earth is one person's GPL-3.0 restoration of a 1984 TV series**

**Plane:** dialogue editing & the M&E / split-track deliverable. Sealed in
`compose/predictions_pass137.md` (`3a9e7ab`).

### The platform layer, measured

🔴 **There is no vertical platform for this plane — no open-source dialogue-editing application, and
no open M&E-preparation system.** The craft is performed inside **proprietary DAWs** (Avid Pro Tools,
Steinberg Nuendo, REAPER, DaVinci Resolve Fairlight), none of which is open source and none of which
this KB can recommend as a substrate.

| Candidate | Licence (read) | ★ | Verdict for a Globant engagement |
|---|---|---|---|
| [Miguel-Herrero/Audio-remaster](https://github.com/Miguel-Herrero/Audio-remaster) | **GPL-3.0 (35,149 B, canonical)** | 1 | 🥇 **The only end-to-end M&E pipeline found on this plane** — and 🔴 **copyleft: do not embed.** See below. |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | **AGPL-3.0** | 90,960 | 🔴 **Network copyleft.** The largest media-agent platform on GitHub and **unusable as an embedded component**; deploy unmodified and integrate over its API, or not at all. |
| [Fraunhofer-IIS/mpeghdec](https://github.com/Fraunhofer-IIS/mpeghdec) | **BESPOKE — copyright royalty-free, NO patent licence** | 102 | 🔴 **Budget for a Via LA patent licence before shipping to Brazil or Japan.** See `repos/foundations.md` `137-R3`. |
| [bbc/bmx](https://github.com/bbc/bmx) | **BSD-3-Clause (1,555 B)** | 88 | ✅ **Embed freely.** The AS-11 UK DPP writer. |
| [alexeymohr/FinalPass](https://github.com/alexeymohr/FinalPass) | **MIT (1,068 EXACT)** | 1 | ✅ **Embed freely.** The delivery-QC layer, with buyer specs as YAML. |

### 🥇 The one complete implementation, and why it is worth reading even though it cannot be used

**`Miguel-Herrero/Audio-remaster`** (GPL-3.0, 1★, pushed 2026-12-20) rebuilds the **Spanish audio of
*Sherlock Holmes* (1984)**: it extracts the audio from a DVD and a Blu-ray, **separates the Spanish
dialogue from the DVD**, lays it over **the music and effects from the Blu-ray**, corrects the frame
rate, syncs, sets loudness, generates a REAPER project, renders and muxes an MKV — **every step
resumable and reproducible**, with design notes versioned at `v1.0.0` → `v2.0.0`.

📌 **That is the entire M&E workflow of this plane, implemented, by one person, for one television
series.** 🔴 **And it is GPL-3.0 — Globant cannot embed it.** ✅ **But it is the plane's best available
specification of the workflow in executable form, and reading it is free.** It is also the honest
answer to "is anyone actually doing this in open source": **yes, once, as archival restoration, not as
production tooling.**

### 🔴 The warez tier — this plane's noise floor is NOT pass 136's, and it is worse

Pass 136 named the **Bee Movie copypasta** floor (`136-R4`). **It does not appear on this plane at all.**
What appears instead, and dominates a star-sorted search, is **pirated-commercial-software lures**:

| Rank-by-stars result | ★ | Licence | What it actually is |
|---|---|---|---|
| `morganting23/steinberg-nuendo-14` | 401 | NOASSERTION | **Nuendo 14 "free download"** |
| `patel-oksana-7/audio-ease-altiverb-7` | 265 | NOASSERTION | **Altiverb 7 "free download"** |
| `theonephilip9-design/premiere-pro-for-windows-basic` | 109 | NONE | **Premiere Pro "free download"** |
| `Daindronestorm17454/iZotope-RX-...-Advanced` | 23 | NONE | **iZotope RX 11 "free download"** |
| `iZotope-RX-12-Standard/.github` | 0 | NONE | an org shell for the same |

🔴 **Four of the top ten results for this plane's own craft nouns are lures for the exact proprietary
tools the craft uses, and they out-star every genuine artefact on the plane by two orders of
magnitude** (401★ vs FinalPass's 1★). ✅ **The mechanism is new and worth naming: on a craft plane the
lure impersonates THE CRAFT'S OWN TOOLCHAIN, so the more precisely you name the craft, the more
lures you get.** 🔴 **Nothing from these repositories was fetched, executed or installed, and no row of
this KB cites them as a finding.** Added to the result-filter apparatus (`Pattern 377`, step 4) as the
**warez floor**, distinct from the Bee Movie floor and the installer farm.

### What a Globant engagement actually builds here

**Not a dialogue editor, and not a separator.** The client's dialogue editors already exist and their
DAWs are already bought. What does not exist — at the client or in open source — is **proof that the
deliverable is correct before it is shipped.**

✅ **The product is a GATED M&E / SPLIT-TRACK ACCEPTANCE SERVICE**: every stem set checked against the
buyer's spec *as data*, with the phase-null and dialogue-bleed tests run automatically and a signed
report attached to the delivery. Buildable today from **`alexeymohr/FinalPass` (MIT)** +
**`bbc/bmx` (BSD-3-Clause)** + the **Apache-2.0 craft specification** in
`Wavefront-Labs/skills-library`, **without inheriting anyone's copyleft** — the full recipe is
`Pattern 379`.

🔴 **And it is what the regional duties in `intel/market.md` require**: Mexico's Art. 29 needs proof a
dub was performed by a person; New York's ad-disclosure carve-out turns on whether a synthetic voice
was *translation* or *performance*; AS-11 UK DPP needs the M&E track layout declared correctly or the
accessibility routing breaks on air. **One acceptance gate, and it is the same artefact in all four
regions — which is exactly what `137-P2` predicted and what the evidence below confirms.**

---

## Pass 138 (2026-12-25) — the ADR plane: the host application IS the vertical platform

Sealed in `compose/predictions_pass138.md` (`b32dd38`).

On this plane the "platform to start from and add an agentic layer on top" is not a web
application — it is **the DAW the ADR stage runs**. And the procurement shape of that layer is the
sharpest reproduction yet of this file's standing finding: **the host layer is copyleft, the layer
that extends the host is permissive.**

### The self-hostable hosts — every one copyleft or unresolved

| Platform | Repo | License | Stars | Last push | Fit for an ADR layer |
|---|---|---|---|---|---|
| Ardour | [Ardour/ardour](https://github.com/Ardour/ardour) | **NOASSERTION** (GPL-family) | 5,556 | 2026-12-24 | The only full DAW with a credible post-production feature set that can be self-hosted. 🔴 Copyleft: an ADR layer linked into it inherits the obligation. |
| Audacity | [audacity/audacity](https://github.com/audacity/audacity) | **NOASSERTION** (GPL-family) | 19,455 | 2026-12-25 | Editor, not a session host. No picture, no timecode-locked multitrack. Wrong tool for ADR. |
| Tenacity | [tenacityteam/tenacity](https://github.com/tenacityteam/tenacity) | **NOASSERTION** (GPL-family) | 841 | 2026-12-23 | Audacity fork; a mirror of a Codeberg repo that does not take PRs here. Same limits. |
| ossia score | [ossia/score](https://github.com/ossia/score) | **NOASSERTION** | 2,130 | 2026-12-25 | Interactive sequencer for intermedia art. Adjacent, not post. |
| Carla | [falkTX/Carla](https://github.com/falkTX/Carla) | **NONE** | 2,226 | 2026-11-12 | Plugin host. 🔴 **No licence file at all** at 2,226★. |

**Not one permissive host. Not one.** 🔴 **This is the fourth consecutive pass to confirm the
procurement fact this file was built around, and the first to confirm it for the DAW layer
specifically: M&E has no permissively-licensed turnkey platform, and the ADR plane has no
permissively-licensed host.**

### The hosts that are NOT open source — and which are the ones the craft actually uses

| Host | Open? | Scripting SDK | On-plane permissive tools found this pass |
|---|---|---|---|
| **Avid Pro Tools** | ❌ proprietary | ✅ **PTSL**, published | **5** — `ptulsconv`, `ProTools-Post-Swiss-Knife`, `ptreport`, `ProToolsText`, `py-ptsl` |
| **AviUtl2** (Japan) | ❌ freeware | ✅ plugin API | **1** — `aviutl2-afreco-rec` |
| **REAPER** | ❌ proprietary | ✅ ReaScript | **0** — four ADR tools found, **all four with no licence** |
| Ardour | ✅ GPL-family | ✅ Lua | **0** on-plane |

🥇 **`138-R2`, stated as the procurement rule it is: the question that predicts whether Globant can
build on a craft's tooling is not "is the craft open source" and not "is the host open source" — it
is "does the host publish an SDK."** 6/6 permissive where it does, 0/7 where it does not. **The
most *open* host on this table (Ardour) has zero on-plane tools; the most *closed* one (Pro Tools)
has five permissive ones.** 🔴 **n = 13, an observation and not a law. Falsifier: a permissively
licensed REAPER ADR tool, or an unlicensed Pro Tools one.**

### ✅ What to actually start from

**There is no platform to fork on this plane. There is a toolchain to assemble, and it is
permissive end to end:**

**`iluvcapra/py-ptsl` (BSD-3-Clause)** to drive the session → **`iluvcapra/ptulsconv` (MIT)** to
emit the ADR cue sheet, talent sides and supervisor pages → **`iluvcapra/wavinfo` (MIT)** +
**`iluvcapra/bwavfile` (MIT)** to read and write the take's provenance into the file itself →
**`iluvcapra/pycmx` (MIT)** to turn the cut into the cue list → gated by the **Apache-2.0 craft
specification** in `Wavefront-Labs/skills-library`. **Nobody's copyleft is inherited, and every
component was pushed inside the last three months except two, which are flagged stale above.**

🔴 **And what the buyer requires sits one remove away, not at source.** The Netflix delivery spec
was read this pass **as an Apache-2.0 mirror** (`skills/creative-arts/animation/encode-delivery/
netflix-delivery-spec.md`, 3,725 B, `status: draft`, `level: sme`), which names 5.1/Atmos
printmaster + stereo + **M&E** at 24-bit 48 kHz, dialogue-gated loudness, **dialogue lists as a
secondary deliverable**, and **"missing M&E fill" as a named QC failure**. ✅ **`137-G7` is
partially discharged after 138 passes — but the mirror cites two `backlothelp.netflix.com` URLs it
does not reproduce, and a draft SME skill is not the spec. The binding instrument in this KB's
largest region is still unread at source.**

---

## Pass 139 (2026-12-25) — the vertical platforms of the music-editorial plane, and **the one that is not a platform at all**

Sealed in `compose/predictions_pass139.md` (`226a8b2`). Licences read out of clones.

### Real, customisable systems with AI on top

| Platform | Repo | License | Stars | Last push | What it is, and what AI goes on top |
|---|---|---|---|---|---|
| **Ardour** | [Ardour/ardour](https://github.com/Ardour/ardour) | GPL-3.0 (badge `NOASSERTION`) | 5,556 | 2026-12-24 | The only open DAW with genuine post-production features: video timeline, varispeed, stem export, Lua scripting, OSC/MIDI control surfaces. 🥇 **Lua is the integration seam** — an agent can drive sessions without touching GPL source. 🔴 **Copyleft: deliver as an operated system or a scripted deployment, never as embedded code.** |
| **MuseScore** | [musescore/MuseScore](https://github.com/musescore/MuseScore) | GPL-3.0 (badge `NOASSERTION`) | 15,670 | 2026-12-25 | Notation + **MusicXML in/out** — the format in which a cue can be *re-fitted* rather than re-rendered. Plugin API. 🔴 Copyleft, same posture as Ardour. |
| **Mixxx** | [mixxxdj/mixxx](https://github.com/mixxxdj/mixxx) | GPL-3.0 (badge `NOASSERTION`) | 7,599 | 2026-12-24 | Beatgrid, key detection, cue points, **a scriptable controller layer in JavaScript**. The beatgrid engine is production-proven at scale. 🔴 Copyleft. |
| **CommandPost** | [CommandPost/CommandPost](https://github.com/CommandPost/CommandPost) | **MIT** | 575 | 2026-12-25 | 🥇🥇 **The permissive one, and the only one that lives where the craft lives.** Workflow automation for **Final Cut Pro**: marker handling, batch export, Lua-scriptable actions. **MIT means a client deliverable can embed it.** Pushed today. |
| **MarkerData** | [TheAcharya/MarkerData](https://github.com/TheAcharya/MarkerData) | **MIT** | 72 | 2026-12-10 | Marker extraction from FCP into structured data (CSV/JSON/Notion/Airtable). 🥇 **This is the permissive bridge from a spotting session to a database** — markers are how an editor's music notes leave the NLE. |
| **OpenTimelineIO** | [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | Apache-2.0 | 2,185 | 2026-12-18 | Not an application — **the interchange layer that lets the others disagree in writing.** ASWF-governed; the safest dependency on this plane. |
| **essentia** | [MTG/essentia](https://github.com/MTG/essentia) | AGPL-3.0 (`BESPOKE`) | 3,870 | 2026-11-18 | The deepest music-analysis stack (300+ descriptors, MusicNN models). 🔴 **AGPL reaches across the network: expose it as an internal analysis service, never in a client-facing product.** |

### 🥇🥇🥇 The "platform" of this plane is a folder of markdown, and it is MIT

**`QuantumMentor-tech/CineForge-Drirector`** — MIT, **0★**, 3,730 files, **2,205 templates**.
It is not a platform; it is **a data model for the craft**, and it is more complete than any
application listed above. Fields verified by reading the files out of a clone:

| Template | Fields that matter |
|---|---|
| `music-cue-record.md` | `cue_id`, `scene_id`, **`picture_version`**, `composition_id`, `arrangement_id`, `recording_asset_id_or_null`, `music_category` (**`diegetic` / `nondiegetic_underscore` / `song` / `source_to_score`**), `timing{origin,unit,start,end,status}`, **`dialogue_priority`**, `rights_status`, `motif_ids`, `transition_in_and_out` |
| `music-spotting-session.md` | `spotting_id`, `picture_version`, `session_type` (**`ai_planning_draft` / `human_spotting_session`**), `spotted_cues_and_silence_table{cue_code,scene,start,end,purpose,motif,dialogue_priority}` |
| `audio-stems-handoff.md` | `cut_version`, `timebase_fps`, **`stem_classification` (`true_discrete_stems` / `combined_mix_only_with_limitations`)**, `included_element_groups` (`dialogue`, `foley`, `hard_sfx`, `designed_sfx`, `creature`, `ambience`, `room_tone`, `music`, `m_and_e_localization`), `rights_refs`, `outstanding_defects` |
| `rights-reporting-cue-sheet.md` | `rights_sheet_id`, **`jurisdiction`**, `reporting_rows{title,composer,lyricist,publisher,PRO,usage_category,duration,ownership_pct}`, `isrc_iswc_if_assigned` |
| `temporary-audio-cue-sheet.md` | `temp_cue_id`, `track (A1–A6)`, `source_description`, `rights_status`, `timeline_start_and_end_frames`, **`replacement_required` (mandatory `true` for scratch assets)** |

🥇 **Four things this repository has that no application on this plane has.**

1. **`stem_classification`.** It distinguishes an **authored** stem from a **summed or
   separated** one. 28,587★ of separation tooling cannot tell a client which it produced.
2. **`picture_version` on every cue.** Music conform is a *version-difference* problem, and
   this is the only artefact found that keys the cue to the cut.
3. **`dialogue_priority` on each cue.** 🥇 **The single field that connects this plane to
   pass 137's dialogue stem** — the DX-vs-MX question, machine-checkable.
4. **`jurisdiction` on the rights sheet.** 🥇 **The field that makes this pass's four-region
   finding operable**: JASRAC, KOMCA, ECAD and the North American contract regime all key off
   exactly this, and the duty differs per territory (see `intel/market.md`).

🔴 **It also carries its own evidence discipline, which is worth more than its schema:**
*"never fabricate vocal ranges, LUFS/dBTP measurements, listening reviews, or legal
clearances; keep unexecuted fields `null`/`not_executed`/`NOT_OBSERVABLE`"*, and
`approval_status: AWAITING_CREATOR_APPROVAL` as the default on every record.

🔴 **Honest limits, stated.** 0 stars, one author, pushed 2026-12-16, repository name
misspelled upstream (`Drirector`), and **its templates are empty forms — a schema, not an
implementation.** Treat it as **a specification to implement against**, graded
**practitioner-authored, primary as to its own content and secondary as to the craft**
(`Pattern 385`). **It is not evidence that the craft agrees with it.**

### What is NOT here

🔴 **No open MAM or music-library system was found that models a cue.** The MAM tier
(ResourceSpace, Pimcore, EnterMediaDB, OpenBroadcaster) manages *assets*; none models the
**cue** — the thing a music editor actually tracks. **`139-G4`.**

🔴 **No permissive FCP/Avid/Resolve plug-in for music conform.** CommandPost and MarkerData
reach into FCP permissively, and **neither moves a cue when the picture changes.**

---

## Pass 140 (2026-12-25) — platforms for the booking/engagement plane: **a CORRECTION to the platform this KB told three passes to build on**

### 🥇🥇🥇 `Pattern 110` was built on a licence this KB never read. It is not NOASSERTION — it is a SPLIT licence

`Pass 50` catalogued **OpenCATS** as ⚠️ *NOASSERTION* and wrote `Pattern 110` — *"Casting on
OpenCATS: bend the only adopted platform rather than forking a 0★ repo."* **The repository's
`LICENSE.md` was read this pass, 43,229 B, and its first line settles it:**

> *"This application is available under two licenses.*
> *1) OpenCATS code is under **Mozilla Public License 2.0***
> *2) Original code from the 'CATS Project' circa 2007 is under **CATS Public License Version
> 1.1a** (a modified Mozilla Public License)"*

| Platform | Repo | License — **CORRECTED** | Stars / Forks | Last push | Created | Reading |
|---|---|---|---|---|---|---|
| OpenCATS | [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | 🥇 **MPL-2.0** + 🔴 **CATS Public License 1.1a** on 2007-era files (was published as *NOASSERTION*) | 803★ / 338f | 2026-12-22 | 2009-07-17 | **The only adopted ATS on this plane, and it is BUILDABLE.** MPL-2.0 is *file-level* weak copyleft: modified MPL files must be published, surrounding code need not be |

🔴 **What the correction changes, precisely — this makes the platform MORE usable, not less,
and it adds one engineering obligation:**

1. ✅ **MPL-2.0 is commercially workable** for a Globant engagement. "NOASSERTION" reads as
   *unknown, therefore do not touch*; MPL-2.0 reads as *build on it, publish your edits to
   its files*. **Three passes of unnecessary caution.**
2. 🔴 **But which grant binds a given file is knowable only from that file's own Exhibit A
   notice, never from `LICENSE.md`.** Any file inherited from the 2007 CATS codebase carries
   a **bespoke modified MPL**. **Budget a per-file provenance read before quoting** — it is
   cheap if planned and expensive if discovered at delivery.
3. 🥇 **This is a NEW licence class for this KB** — `140-R2`, the **split licence**. It is not
   pass 139's scope preamble: a scope preamble narrows *what one grant covers* (code yes,
   weights no); a split licence applies *two different grants by the provenance of the file*.
   Now gated in `compose/code/p140-casting-gate/licence_law7.py`.

### The rest of the platform tier, licences read

| Platform | Repo | License | Stars / Forks | Last push | What it is, and the bar |
|---|---|---|---|---|---|
| ChurchCRM | [ChurchCRM/CRM](https://github.com/ChurchCRM/CRM) | ✅ **MIT** (1,076 B, read) | 1,029★ / 707f | **2026-12-25** | People + families + groups + **volunteer roster + events**. 🥇 **The most adopted permissive people-roster platform reachable from this plane, and the one a Japanese film-commission extras register actually resembles** |
| Open Shot Designer | [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | 🔴 **GPL-3.0 (MODIFIED)** (35,809 B, read) — badge said *NOASSERTION* | 67★ / 14f | **2026-12-24** | Production planning for **directors, DPs, ADs and script supervisors** — the AD is the person who orders the background. **The most-starred on-plane production planner, pushed the day before measurement.** 🔴 Copyleft with a modified preamble: read before any derivative |
| Lancelot | [RoadToMythicGlory/lancelot-ai](https://github.com/RoadToMythicGlory/lancelot-ai) | 🔴 **AGPL-3.0** (34,019 B, read) | 5★ / 0f | 2026-11-07 | Self-hosted broadcast-operations ERP — **the only media-vertical ERP found.** 🔴 Network copyleft |
| Crewtavo | [jviars/crewtavo](https://github.com/jviars/crewtavo) | 🔴 **AGPL-3.0** (34,523 B, read) | 49★ / 23f | 2026-12-23 | Field-service management — jobs, dispatch, **timesheets**: booking a day's labour, in another industry. 🔴 Network copyleft |

🔴 **The two AGPL files differ by 504 B and BOTH are genuine** (one carries the *How to Apply*
appendix, one does not). **`140-R1`: for a long-form licence the byte count is not even a
checksum — it is a statement about which optional appendix the packager pasted.**

### 🔴 Gaps on the platform tier

- **`140-G4` — no vertical platform on Earth models the background VOUCHER.** OpenCATS tracks
  candidates and pipelines; ChurchCRM tracks volunteers and events; crewtavo tracks timesheets.
  **None holds the artefact that records a background performer's day** — in/out, bumps,
  wardrobe, mileage — **and that artefact is now the provenance record a distributor asks for**
  (see `intel/market.md`). **This is the build gap, and `Pattern 392` specifies it.**
- **`140-G5` — `Pass 50`'s own casting repositories do not reach the engagement record, and
  the measurement had to be made by CLONING because the channel lied.** `search/code` with a
  `repo:` qualifier returned **0 for five of six** pass-50 repositories — **and the control
  term `the` also returned 0 for the same five**, i.e. they are **not indexed for code search
  at all.** 🔴 **Five zeros would have been published as absences; the positive control caught
  it** (`134`'s rule, reproduced). Cloned instead: `jacobgwilliams/casting-site` (210 files) and
  `mojadollc/castingbackend` (145 files) read **0** for `voucher`, `day rate`, `timesheet`,
  `payroll`, `call time` and `call sheet`. **`140-P6` HIT — the carve-out holds.**
- 🥇 **And the clone produced the pass's sharpest captor:** in `casting-site`'s own schema the
  word **`availability` means CAP-THEOREM AVAILABILITY** — *"17. AVAILABILITY OVER CONSISTENCY"*.
  **In the plane's best data model, the performer's availability is not what "availability"
  means.** **`140-P4` HIT twice over** — in this KB (`avail` = the distribution avail of
  `Pass 16`, 447 local mentions, **0** about a performer) and inside the plane's repositories.

---

## Pass 141 (2026-12-25) — 🥇🥇🥇 **the vertical platform for the voucher is a CHURCH CRM, and this pass stopped asserting that and ran it**

`Pattern 392` step 2 named **`ChurchCRM/CRM`** as the base for the background-performer
engagement record on the strength of a description — *"it already models people, families,
groups, volunteers and events, which is a background holding area with the nouns renamed."*
**Pass 141 cloned it and loaded its schema.** The description was right about the nouns and
**wrong about the depth, in the platform's favour.**

### The platform, verified

| Platform | Repo | Licence (read) | Stars | Last push | Tables | What it really is for this plane |
|---|---|---|---|---|---|---|
| **ChurchCRM** | [ChurchCRM/CRM](https://github.com/ChurchCRM/CRM) | **MIT**, 1,076 B, grant verb confirmed | 1,029★ | pushed daily (clone taken 2026-12-25) | **87** (90 `CREATE TABLE` matches, 3 of them prose false-positives) | 🥇 **An 18-table volunteer scheduling subsystem that models the BOOKING LIFECYCLE** — not a roster with renamed nouns |
| **OpenCATS** | [opencats/OpenCATS](https://github.com/opencats/OpenCATS) | 🔴 **DUAL: MPL-2.0 + CATS Public License 1.1a** (declared in line 1 of `master/LICENSE.md`) | 803★ | — | — | `Pattern 392` step 1's base. **Re-graded this pass; see `repos/foundations.md`** |
| **Open Shot Designer** | [koosoli/OpenShotDesigner](https://github.com/koosoli/OpenShotDesigner) | 🔴 **BESPOKE**, 35,809 B, MIT verb absent | 67★ | 2026-12-24 | — | The only actively-developed production-planning suite with scheduling + call sheets. **Not verifiable as permissive** |
| **openframe** | [kazim-45/openframe](https://github.com/kazim-45/openframe) | **MIT**, 1,067 B | 7★ | 2026-10-22 | — | Pre-production suite. **The entire verified-permissive tier of this layer, at seven stars** |

### 🥇🥇🥇 What ChurchCRM already models, that pass 140 said nothing on GitHub does

Pass 140's headline was *"open source can synthesise a crowd and cannot engage one — nothing at
any star level under any licence BOOKS one."* **That holds for the craft corpus and is false for
the substrate.** Read from `src/mysql/install/Install.sql`:

| The booking concept this plane needs | Where ChurchCRM already has it |
|---|---|
| avail check → pencil → confirm → release | `volunteer_assignment_vasg.vasg_Status` — `enum('pending','accepted','declined','cancelled','substituted','completed')` |
| who booked them, and how | `vasg_Source` — `enum('coordinator','self_signup','substitute')`, plus `vasg_AssignedBy_per_ID` |
| the substitution chain (who replaced whom) | `vasg_Replaces_vasg_ID`, a self-referencing FK |
| the evidence trail of a performer's answer | `volunteer_response_vrsp` — response, **timestamp** and `vrsp_Channel enum('web','coordinator')` |
| call time / wrap time | `event_attend.checkin_date` / `checkout_date` |
| the crowd headcount a scene requires | `volunteer_requirement_vreq.vreq_MinCount` / `vreq_MaxCount` |
| who is cleared for a tier | `volunteer_qualification_vqal`, with `vqal_GrantedBy_per_ID` |

🥇 **The avail→pencil→confirm cycle, the substitution chain and a timestamped consent-adjacent
audit trail all exist, under other nouns, in an MIT repository with 1,029 stars that is pushed
daily.** 🔴 **`140-P5`'s literal limb survives on the craft channel and is overturned on the
substrate channel — and this KB could not have known that without loading the schema.**

### 🔴 And what it does NOT have, which is the whole commercial point

Measured over the cloned tree: `mileage` **0** hits in PHP and 0 in SQL · `wardrobe` **0 / 0** ·
`waiver` **0 / 0** · `pay rate` **0 / 0** · `consent` **4 PHP hits, none on-plane, 0 in SQL**.

**`141-P4` HIT.** The platform models **the roster and the day** and holds **nothing** that is a
*rate basis*, a *bump*, a *wardrobe reference*, a *mileage claim* or a *consent scope*.
🥇 **Which is the correct division of labour to sell against: the booking half is a solved,
MIT-licensed, actively-maintained problem, and the EVIDENCE half is the product.**

### What it cost to close the gap — run, not estimated

`compose/code/p141-voucher-build/` (`extract_ddl.py`, `build_voucher.py`, `schema_sqlite.sql`,
`output.txt`). Real DDL out of the real `Install.sql`, loaded into a real engine with foreign
keys **ON**, a real engagement inserted, and the voucher produced as a real query result.

**Total DDL to ship the voucher of record on an MIT base: 6 `ALTER TABLE … ADD COLUMN` + 1
`CREATE TABLE`.** Six of the twelve fields needed nothing at all.

🔴 **The prediction that this needed NO new table is REFUTED, and the reason is structural:**
`bumps[]` is a **repeating group**, and ChurchCRM's custom-field mechanism
(`src/ChurchCRM/Service/CustomFieldService.php:695`) executes
`ALTER TABLE \`$table\` ADD \`$column\` $columnType DEFAULT NULL` — **it adds COLUMNS**. A column
can hold a scalar; it cannot hold zero-or-more rate lines without fixing N or packing JSON, and
**the rate line is the thing a payroll auditor checks.** Full account in `Pattern 399`.

---

## Pass 142 (2026-12-25) — the platform question answered by BUILDING on it: **ChurchCRM + FilmCrewCodex is a shippable stack, and the gap between them is `revocation`**

Pass 141 established what the voucher of record costs on an MIT base: **6 `ALTER TABLE … ADD
COLUMN` + 1 `CREATE TABLE`** against `ChurchCRM/CRM`. Pass 142 ships the next layer and measures the
seam. Nothing here is proposed; all of it ran. Transcript:
`compose/code/p142-evidence-export/output.txt`.

### The stack, as built

| Layer | Platform | Licence (read) | What it supplies | What it cost |
|---|---|---|---|---|
| Record | [ChurchCRM/CRM](https://github.com/ChurchCRM/CRM) | MIT, 1,076 B | People, families, events, an **18-table volunteer subsystem** with a booking status machine | pass 141: 6 columns + 1 table |
| Notice | same | same | `Pattern 400`'s 48-hour scan notice | **+1 column** (`vasg_ScanNoticeAt`) — measured, not estimated |
| Vocabulary | [Michael2701/FilmCrewCodex](https://github.com/Michael2701/FilmCrewCodex) `fcc-provenance-consent` | **Apache-2.0**, 11,358 B, canonical | `fcc.consent_request@1` and `fcc.provenance_record@1` as **JSON Schema**, vendorable with `NOTICE` | 0 — vendored verbatim, provenance recorded |
| Signature | Python `cryptography` (Ed25519) | — | A 64-byte detached signature over canonical JSON | 0 |
| Validation | `jsonschema` | — | Both documents validate against the **real, vendored** schemas | 0 |

**Total new DDL across passes 141 and 142 to ship a signed voucher of record on an adopted MIT
base: 7 `ADD COLUMN` + 1 `CREATE TABLE`.** That is the number to quote in an engagement.

### What the build proved, and what it refuted

✅ **The consent document validates with ZERO invented terms.** 23 fields written, every one of them
a term the published Apache-2.0 vocabulary already defines.

🔴 **And that is not the same as the consent holding.** Of those 23 fields:

| Provenance of the value | Count | Fields |
|---|---|---|
| Read **from the database** | **3** | `project_id`, `valid_from`, `evidence_ref` |
| **Derived** from one string, `replica:none; stills:promo_only` | 11 | `likeness_kinds`, `alteration_types`, `excluded_purposes`, `uses`, `media`, `training`, `replica_assets`, … |
| 🔴 **The voucher cannot supply at all** | **9** | `request_id`, `identity`, `languages`, **`territories`**, **`valid_until`**, `post_mortem`, **`revocation`**, `status`, `runtime_record` |

**Two of the nine defaulted to the widest reading available:** `territories: ["worldwide"]` and
`valid_until: "2027-12-25"` — a guess. **`revocation` is REQUIRED by the schema and ChurchCRM has no
column for it anywhere.** A consent you cannot withdraw in the database is not a consent record; it
is a receipt. `Pattern 405`.

### The two-way vocabulary gap, measured in both directions

`compose/code/p142-evidence-export/vocab_gap.py`.

- **Direction A — voucher fields the vocabulary does not name: 9 of 13.** All but one are **money,
  time or wardrobe**; the vocabulary is a consent vocabulary and does not pretend otherwise. 🔴 **The
  exception is `scan_notice_at`.** `replica_assets[].kind` includes **`scan`**, so the vocabulary
  knows a scan is an artefact that can be held in custody — but there is **no term for when the
  person was told**. North America bargained a **notice period**; the vocabulary models **artefacts
  and permissions**, not **notice**.
- **Direction B — vocabulary terms with no column of their own: 21 of 24, of which 16 are
  REQUIRED.** 🔴 **Declared limit of that matcher, because this KB has published a typography
  measurement as a semantic one before:** it compares **column names**, not meanings. At least three
  of the 21 are really **packed into one TEXT column** — `vasg_ConsentScope` carries
  `likeness_kinds`, `alteration_types` and `excluded_purposes` as the string
  `replica:none; stills:promo_only`. **A term you must parse is not a term you can query.**

### Still no permissive production-planning platform (`141-G3`, second pass)

`141-G3` recorded that the `call sheet` layer has **no permissive platform**, with the only
verified-MIT entrant at 7★. **Pass 142 did not re-census that layer** (the shelf forbade a new craft
tier) and therefore **does not refresh the finding**. It stands as pass 141 left it, and the
recommendation is unchanged: **build the record on ChurchCRM, not on a 0★ production suite.**

## Pass 143 (2026-12-25) — the platform question for revocation: **the base needs no new platform, and the one thing it needs from the platform is a self-service DSR flow**

Pass 142 closed on **ChurchCRM + FilmCrewCodex** as a shippable stack with `revocation` as the gap.
Pass 143 built the revocation and can now answer what the **platform** layer has to supply.

### What revocation cost on the adopted MIT base

| Layer | Verified licence | What pass 143 added |
|---|---|---|
| [ChurchCRM/CRM](https://github.com/ChurchCRM/CRM) | MIT | **1 table (`consent_revocation_vrev`), 0 columns.** Predicted 1 table + 1 column; the status is derivable by `LEFT JOIN`. |
| [Michael2701/FilmCrewCodex](https://github.com/Michael2701/FilmCrewCodex) | **Apache-2.0**, 11,358 B | **Nothing.** `fcc.consent_request@1` already carries `revocation.how`, `revocation.effect_on_existing`, `revocation.revoked_on` and `replica_assets[].deletion_on_revocation`. **Zero invented terms** (`143-P3` HIT). |

🥇 **The vocabulary was ahead of the schema, and it had been for two passes.** Pass 142 recorded
`revocation` as "the one schema-required term with no column anywhere in the base" and ranked
building it first. Built, it turns out the **specification needed no extension at all** — only the
database did, and only by one table. **The cheapest debt on the shelf was the one labelled
🥇🥇🥇.**

### 🔴 The platform requirement that LATAM's statute creates, and no other region's does

Brazil's **LGPD Art. 8 §5** requires revocation by **"procedimento gratuito e facilitado"** — a free
and facilitated procedure. **This is a platform requirement with statutory force**, and it is the
only place in this plane's law where the *interface* is regulated rather than the right:

- A withdrawal behind a **support ticket**, an email to legal, or a countersigned form is
  **non-compliant in Brazil** in a way it is not in the EU, which grants the right without
  specifying the route.
- ChurchCRM supplies the member-facing self-service surface this needs. **That is now the strongest
  argument for the ChurchCRM choice** — stronger than the field overlap pass 141 chose it for.
- **Design against Brazil and every other region is satisfied by construction.** No region asks for
  more than Brazil does on procedure.

### What NO platform on this plane supplies

🔴 **A consent withdrawal, at all.** `143-P9` CONFIRMED: **no permissive repository on this plane
implements one.** The nearest candidate, `EcosystemNetwork/loar` (MIT), implements consent
**granting**; its 101 `revoke` hits are API keys and sessions. See `agents/top.md`.

🔴 **A status/revocation channel.** Pass 143's build needed a **signed status list** — a second
artefact a verifier consults, with a freshness rule — because a revoked consent cannot invalidate an
already-signed export from inside that export's own bytes (`Trend 530`). **No vertical platform
censused across 143 passes ships one**, and neither C2PA's reference implementation nor the CAWG
assertions define one for consent. **It is 244 B of signed JSON in this build**; it is also a
**service** with an availability obligation, and that is a line item, not a schema change.

### Still no permissive production-planning platform (`141-G3`, third pass)

`141-G3` recorded that the `call sheet` layer has **no permissive platform**, with the only
verified-MIT entrant at 7★. **Pass 143 did not re-census that layer** — the shelf forbade a new
craft tier for a third pass — and therefore **does not refresh the finding**. It stands as pass 141
left it. The recommendation is unchanged: **build the record on ChurchCRM, not on a 0★ production
suite.**

### 🔴 A caution about one platform-shaped repo in this pass's census

[GodingWal/VoxTree](https://github.com/GodingWal/VoxTree) presents as a voice-likeness platform with
consent-withdrawal pages, and is **proprietary** — a 1,188-byte `LICENSE` reading *"All rights
reserved… proprietary and confidential"*. It is **not a base to build on** and appears here only so
that a future pass does not rediscover it as a candidate. See `agents/top.md` and `Pattern 412`.

## Pass 144 (2026-12-25) — the platform question for Annex E: **there is no platform, the duty lands in the EXPORT STEP of platforms that already exist, and the one new entrant is GPL-3.0**

### The shape of this layer, measured rather than asserted

The mandated platform sweep for this pass asked for an Odoo-equivalent — a real, running,
customisable system — for AI-content labelling. **There is none, and the reason is structural
rather than a gap in the market:** the Annex E duty attaches to the moment a file is written, so
every implementation found this pass lives in an **export path**, not in a platform.

| Candidate | Licence | ★ | Verdict |
|---|---|---|---|
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 🔴 **GPL-3.0** | 333 | **New to this KB.** Broadcast MAM + playout automation — assets, folders, views, full-text search, metadata editing, watchfolder ingest. The closest thing to a real station in open source. ⛔ **GPL-3.0: deploy unmodified, integrate over its API, keep client code in a separate process.** |
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 🔴 **AGPL-3.0** | 5,220 | Self-hosted media portal, not a MAM. ⛔ Network copyleft. 🔴 Secondary sources this pass disagreed with each other (GPL-2.0 vs AGPL-3.0); the API says **AGPL-3.0**. |
| [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) | 🔴 **AGPL-3.0** | 1,761 | The **most-starred thing on this plane that actually writes the duty** — and it writes it with `ffmpeg -metadata` under Chinese-language keys. ⛔ AGPL, so it is a **reference for the shape**, never a base. |
| [wangzhishou/OneBox](https://github.com/wangzhishou/OneBox) | **Apache-2.0** | 1,310 | 🥇 **Not a platform — a library, and that is the recommendation.** The Annex E writer belongs in the export path of whatever platform the client already runs. |
| [ossrs/srs](https://github.com/ossrs/srs) / [owncast/owncast](https://github.com/owncast/owncast) | **MIT** / **MIT** | 29,541 / 11,780 | Unchanged and still the two permissive streaming bases. **SRS re-verified MIT this pass** against a roundup that called it GPL-2.0. |

### 🥇 The recommendation, and it is a change of layer rather than a change of platform

**Do not look for a labelling platform. Put the writer in the export step.** Of the five Annex E
implementations censused this pass, **four sit in an encoder, a muxer or a response handler** and
one sits in a caption pipeline — none is a system anyone administers. The buildable stack is:

> the client's existing MAM or CMS (whatever it is) → **OneBox's Apache-2.0 writer** in the render
> or publish step → the client's existing delivery.

That is a **three-day integration against a library**, not a platform migration, and it is the
cheapest compliance win in this KB. See `Pattern 415`.

### 🔴 The platform-shaped trap of this pass

[`3078024889/lingxi-quantum`](https://github.com/3078024889/lingxi-quantum) presents as a complete
media stack with a server-only AIGC labelling module and **writes all seven keys correctly** — and
carries **no licence file in any of 22 spellings on either branch**. It is 2★, pushed the day of this
pass. ⛔ **Read it and reimplement; do not copy a line.** It appears here only so that a future pass
does not rediscover it as a base.

### Still no permissive production-planning platform (`141-G3`, fourth pass)

`141-G3` recorded that the `call sheet` layer has **no permissive platform**. **Pass 144 did not
re-census that layer** — the shelf forbade a new craft tier for a fourth pass — and therefore
**does not refresh the finding**. It stands as pass 141 left it: **build the record on ChurchCRM,
not on a 0★ production suite.**

---

## Pass 145 (2026-12-25) — the customisable bases, and the first one this KB must now un-recommend

**Scope of this pass:** the platforms a studio would put an AI labelling / provenance layer *on top
of*, re-verified by licence bytes rather than by badge or by reputation.

| Platform | Licence (verified by bytes) | ★ | What it is | Customisable with AI on top? |
|---|---|---|---|---|
| [langgenius/dify](https://github.com/langgenius/dify) | ⛔ **"modified Apache 2.0" + commercial rider** (1,801 B) | 163,708 | LLM app / agent development platform — the most-deployed base of its kind | 🔴 **NO for the studio's core model.** Multi-tenant operation requires a commercial licence from the producer. A single-tenant, per-client deployment is permitted; **a hosted multi-client platform is not** |
| [aaif-goose/goose](https://github.com/aaif-goose/goose) | **Apache-2.0** (11,341 B, patent ✅) | 58,230 | Extensible agent runtime | ✅ **Yes** — the permissive substitute for the row above |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | **MIT** (1,134 B) | 86,785 | Multi-step research/creation harness | ✅ Yes |
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | **Apache-2.0** (10,763 B, patent ✅) | 113,753 | Generative video/frame studio | ✅ Yes |
| [AcademySoftwareFoundation/OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) | **Apache-2.0** (11,357 B, patent ✅) | 2,186 | Editorial interchange | ✅ Yes — the integration seam for an export-path duty |
| [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | **MIT OR Apache-2.0** | 470 | Provenance core | ✅ Yes — **take the Apache half for the patent grant** |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 🔴 **AGPL-3.0** (34,523 B) | 91,025 | AI video generation studio | ⚠️ Self-hosted internal use only; **network copyleft reaches a hosted service** |

### 🥇🥇 The un-recommendation, stated plainly

This KB's compose patterns have treated a **"platform + AI layer"** base as a licence-neutral choice.
**It is not.** The single most popular base on this plane — **163,708★** — carries a rider that bars
**precisely** the deployment shape Globant AI Studios sells: *one hosted platform, many client
tenants*. The restriction is not in the badge (`NOASSERTION`), not in the SPDX id, and not in any
roundup that lists the project as "Apache-2.0". **It is in the first 300 bytes of `LICENSE`.**

**The rule this yields for every vertical row in this file, going forward:** a platform is only a
"customisable base" for studio work once someone has read its `LICENSE` **for additional conditions**,
not merely identified its licence family. The screen is in
`compose/code/p145-annexe-reader/licence_law10.py`; the cheapest pre-screen is **badge
`NOASSERTION`**, which fired on **2 of 2** riders measured this pass.

### 🔴 Gap carried: `141-G3`, sixth pass unrefreshed

**No permissive production-planning platform** has been found for this industry in six passes.
Nothing on this plane changes that, and this pass did not probe for it. **Stated, not silently
dropped.**

---

## Pass 146 (2026-12-25) — the customisable bases, re-screened for riders, and the screen's own two defects

### 🥇🥇 The rider screen found no new rider, and that is a real answer

This pass sealed `P3`, predicting **≥ 2 further base-recommended repositories** would turn out to
carry conditions above a permissive text, after pass 145 found two. Re-running the `145-R2` screen
over the repositories this file recommends as **bases**: **zero new riders.** Pass 145's `dify` /
`agent-hub` finding looks **local**, not systemic — stated here because a refuted prediction is the
cheapest true thing this KB produces.

🔴 **But the screen raised two candidates and both were its own defects**, so the clean result is
reported together with the instrument's error rate:

| Repo | Screen said | Verified truth | The screen's defect |
|---|---|---|---|
| [authzed/spicedb](https://github.com/authzed/spicedb) | 🔴 rider | ✅ **Apache-2.0, clean** (11,342 B, **under** canonical 11,357 B) | the marker `may not use` is **canonical Apache-2.0 boilerplate** |
| [directus/directus](https://github.com/directus/directus) | ⛔ no licence file (8 spellings) | 🔴 **bespoke licence — already correctly recorded in this file since pass 99** | the file is at **lowercase `license`** |

### 🥇 The bases, re-verified this pass

| Platform | Licence (bytes, by grant verb) | Repo | ★ | Safe as a base? |
|---|---|---|---|---|
| **Ghost** | **MIT** (1,064 B) | [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | 56,021 | ✅ **Yes.** Still the cleanest publishing base in this file. |
| **Komga** | **MIT** (1,074 B) | [gotson/komga](https://github.com/gotson/komga) | — | ✅ Yes — media library/server. |
| **Subtitle Edit** | **MIT** (1,070 B) | [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | — | ✅ Yes — subtitle/caption tooling. |
| **SPX-GC** | **MIT** (1,077 B) | [TuomoKu/SPX-GC](https://github.com/TuomoKu/SPX-GC) | — | ✅ Yes — broadcast graphics control. |
| **c2pa-rs / c2pa-python** | **MIT (1,082 B) OR Apache-2.0** | [contentauth/c2pa-rs](https://github.com/contentauth/c2pa-rs) | 470 / 114 | ✅ Yes, **at the licensee's option** — take the Apache half for the patent grant. |
| **Mozilla Hubs** | ⚠️ **MPL-2.0** (16,725 B) | [Hubs-Foundation/hubs](https://github.com/Hubs-Foundation/hubs) | — | ⚠️ **Qualified.** File-level share-alike: modified MPL files stay MPL. Usable as a base, **not** as a silent fork. 🔴 **This KB's grant-verb law classifies MPL as `OTHER` — it has no rule for weak copyleft.** |
| **AzuraCast** | 🔴 AGPL-3.0 (34,282 B) | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | — | 🔴 No for a product; fine for a client's own deployment. |
| **Directus** | 🔴 **Monospace SCL 1.0** (4,481 B, lowercase `license`) | [directus/directus](https://github.com/directus/directus) | 39,005 | 🔴 **No.** Competing Use prohibited; licence-key circumvention forbidden. **Unchanged since pass 99 and re-verified today.** |

### 🔴 The platform-shaped trap of this pass

[`datacendia/decision-governance-infrastructure`](https://github.com/datacendia/decision-governance-infrastructure)
(**CC BY 4.0, 1,241 B; badge `NOASSERTION`; 1★; pushed 2026-04-09**) presents as governance
*infrastructure* and supplies **4 of the 6** results this plane returns for Africa/Middle East. It is
**prose under a documentation licence** — `DCII_Framework_v2.1.md`, `primitive-specifications.md`,
`GLOBAL-REGULATORY-EQUIVALENCE.md`. ⚠️ **Nothing to deploy.** Cite it as a source, never schedule it
as a component, and note that a region's entire apparent coverage here is **one vendor's white paper
set**.

### 🥇 The vertical question this plane actually raises

There is **no platform on this plane at all** — no Odoo, no OpenMRS. What exists is a **field**
(seven keys in a registered XMP namespace), five disagreeing writers, and **zero assets in the wild
that carry it**. The customisable base for an AI-labelling engagement is therefore **not a platform**:
it is `contentauth/c2pa-rs` for provenance plus **a container-aware writer you build**, because —
measured this pass — the container decides what can be written at all, and **MPEG-TS can carry
nothing**.

### 🔴 Gap carried: `141-G3`, seventh pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass; the plane was the
labelling implementation layer. Declared rather than silently dropped.

---

## Pass 147 (2026-12-25) — the platforms that would carry the duty, and the licence wall in front of all of them

The carriage plane's verticals are the **broadcast MAM / automation** and **newsroom** systems — the
places a provenance obligation would actually be administered. All verified 2026-12-25 by bytes on
the **real default branch**.

| Platform | Licence (bytes, by grant verb) | Repo | ★ | Safe as a base? |
|---|---|---|---|---|
| **Nebula** — media asset management + broadcast automation, in 24/7 broadcast use since 2012 | 🔴 **GPL-3.0** (35,140 B) | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 333 | 🔴 **No for vendoring.** The closest open equivalent to a commercial MAM, and the natural host for a provenance ledger — but copyleft. Deploy and integrate **across a process/API boundary**; do not link. Default branch **`develop`**. |
| **Superdesk** — end-to-end news creation, production, curation and distribution | 🔴 **AGPL-3.0** (34,519 B) | [superdesk/superdesk](https://github.com/superdesk/superdesk) | 762 | 🔴 **No for a hosted multi-tenant product.** AGPL reaches network use. Already named in this KB as the host for the **Art. 50(4) editorial-responsibility ledger** — that remains the right design and the wrong licence for a SaaS shape. Default branch **`develop`**. |
| **Owncast** — self-hosted live streaming + chat | **MIT** (1,072 B) | [owncast/owncast](https://github.com/owncast/owncast) | 11,781 | 🥇 **Yes.** The only permissive **live platform** on this list. Provenance-blind today (`C2PA=0` under a path-filtered probe), which makes it the cleanest demonstrator for bolting the Qualabs signer onto a real origin. Default branch **`develop`**. |
| **SRS** — RTMP/WebRTC/HLS/SRT/GB28181 origin | **MIT** (1,086 B) | [ossrs/srs](https://github.com/ossrs/srs) | 29,541 | 🥇 **Yes**, and it is the volume default on this plane. Provenance-blind. Default branch **`develop`**. |
| **OvenMediaEngine** — sub-second WebRTC / LL-HLS origin | 🔴 **AGPL-3.0** (34,453 B) | [OvenMediaLabs/OvenMediaEngine](https://github.com/OvenMediaLabs/OvenMediaEngine) | 3,321 | 🔴 **No.** AGPL. **Renamed owner — the old `AirenSoft/` path still resolves via a silent redirect (`147-R3`).** |

🔴 **A row this KB did NOT write, and why.** A secondary source named **OpenBroadcaster** as an
open-source community radio/TV media-asset-management platform. `git ls-remote` on
`openbroadcaster/openbroadcaster` returns **ABSENT**. The organisation is real — `openbroadcaster/mapping`
(GPL-3.0, 10★) exists — but the platform repository under that name does not. **It is recorded here as
a checked absence instead of a published 404.** 📌 Third consecutive pass in which a secondary roundup
named a repository that does not exist at the path given.

### 🔑 The licence picture of this plane, stated plainly

**Of the five platforms that could administer this duty, three are copyleft (GPL-3.0, AGPL-3.0 ×2) and
the two permissive ones are pure transport with no asset management at all.** The commercially usable
combination is therefore **not** "take a MAM and add provenance" — it is **"take a permissive origin
(Owncast or SRS), add the Apache-2.0 Qualabs signer after the packager, and validate in the player
with the MIT ARD bridge or the Apache-2.0 SVTA library."** Every component of that sentence was
verified by bytes this pass, and none of it requires a copyleft dependency.

### 🔴 Gap carried: `141-G3`, eighth pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass. Declared, not dropped.

---

## Pass 148 (2026-12-25) — the platform question this plane actually poses

The platform layer for AI-content labelling is now resolved into **three components, and only one of
them is a platform**:

| Component | What to use | Licence | Why |
|---|---|---|---|
| **Origin / packaging** | `shaka-project/shaka-packager` | **BSD** (3,167 B) | 2,687★, pushed 2026-12-19, permissive, and what broadcasters already run. **Use it unmodified.** |
| **Provenance signing** | `contentauth/c2pa-rs` → `sign_fragmented_files`, **after** packaging | **Dual MIT + Apache-2.0** | The reference implementation, and the only path whose hash model survives fragmentation. |
| **Policy / decision** | `johncrestani1/m3m3tic` `policies/{eu,cn,kr}/` | **Apache-2.0** (10,768 B) | Executable per-jurisdiction labelling rules. **Fork and audit; do not adopt.** |

🔑 **The sentence this pass changes.** Pass 147 concluded: *"take a permissive origin, add the
Apache-2.0 Qualabs signer after the packager, and validate in the player."* **That conclusion survives,
and pass 148 supplies the reason it was right** — the alternative was tried. Patching the packager to
preserve the manifest byte-for-byte is **87 lines**, applies cleanly, and yields an asset whose manifest
is present, byte-identical, signature-valid and **`Invalid`**. 🔴 **"After the packager" is not a
convenience. It is the only place a C2PA claim can be made, because the claim covers bytes the packager
has not written yet.**

### 🔴 What is still missing at the platform layer, stated as an absence

**No open platform renders Brazil's label.** TSE art. 9º-B specifies a **`rótulo` (marca d'água)** plus
**`audiodescrição`** for static images and a start-of-piece notice for audio — the most
engineering-ready labelling specification found in any region — and **nothing implements it**, including
the 20-jurisdiction policy repository found this pass, whose `policies/br/` holds only a consumer-code
disclosure rule. 🥇 **The visible-label renderer is an unclaimed, specified, cross-region build**: write
it to the Brazilian specification, sell it into EMEA and North America where the duty exists and its form
does not.

### 🔴 Gap carried: `141-G3`, ninth pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass. Declared, not dropped.

---

## Pass 149 (2026-12-25) — the platform question this plane poses: **there is still no platform, and this pass found the exact line of configuration that decides compliance inside the ones that exist**

Pass 144 established that the labelling duty lands in the **export step** of platforms that already
exist, not in a new platform. Pass 147 found the carriage layer unregulated. **Pass 149 locates the
decision precisely: it is the packager's segment-naming template.**

### What a vertical actually has to change

Every platform in this layer that delivers adaptive bitrate runs a packager, and the packager has a
naming template. The measurement in `repos/foundations.md` shows that the **same init-segment bytes**
are signable and validatable as `.mp4` and refused as `.m4s`. So for any platform in the table below,
the compliance work on this plane is:

1. **Sign AFTER packaging**, not before — pre-packaging signatures do not survive (`no JUMBF data
   found`, ffmpeg **exit 0**, measured on two of four profiles this pass).
2. **Name the init segment `.mp4`** — `-hls_fmp4_init_filename init.mp4` already does this for HLS;
   DASH's `-init_seg_name` defaults to `init-stream$RepresentationID$.$ext$` with `$ext$` = `m4s`.
3. **Re-read after every transform.** `ffmpeg` destroys the manifest silently in the profiles that
   carry it at all.

**That is a configuration change and a post-step, not a platform migration.** It is the cheapest
compliance deliverable this KB has measured in 15 passes — and it is cheap *because* pass 148 built the
expensive version first and proved it wrong.

### The licence wall in front of the platforms, unchanged and re-stated

The screen from pass 147 is not re-run this pass and is **declared, not refreshed**: the permissive
open source on this plane is the **pipeline and standards layer**, while the turnkey platform layer is
overwhelmingly copyleft. Nothing found this pass changes that shape. What changed is that the
**permissive layer now demonstrably contains a working, validating streaming signer** — dual
MIT/Apache-2.0, ★470 — so the thing a client must buy or build on top of a copyleft platform is
**smaller than this KB has been saying.**

### 🥇 The policy layer that no vertical ships

[`johncrestani1/m3m3tic`](https://github.com/johncrestani1/m3m3tic) (Apache-2.0, 10,768 B,
HEAD `1dd747d0d5aa`, **★0**) holds **20 jurisdictions of labelling and disclosure rules as executable
OPA/Rego**, including `eu/ai-act-article50-2026.rego`, `cn/deep-synthesis-ai-labeling.rego`,
`kr/ai-basic-act-2026.rego` and `kr/fair-labeling-disclosure.rego`. **No vertical platform in this file
ships anything of the kind.** This pass audited it rather than catalogued it, and found **four datable
factual errors** (see `intel/trends.md`) — which is the point: 🥇 **a 0-star repository with four
errors in it is still the most complete open policy substrate on this plane, and fixing four dates is a
day of work against building twenty jurisdictions from nothing.**

### 🔴 Gap carried: `141-G3`, TENTH pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass. Declared, not dropped.

---

## Pass 150 (2026-12-25) — the platform question, answered from the other side: 🥇🥇🥇 **the policy layer no vertical ships was found shipped — and HALF of it does not execute**

Pass 149 recorded *"the policy layer that no vertical ships"* as this plane's missing tier, and pass
148 catalogued [`johncrestani1/m3m3tic`](https://github.com/johncrestani1/m3m3tic) as **"executable
policy"** covering three of four regions. This pass **executed it**, which no previous pass did.

### 🔴 The measurement: 12 of 24 policies do not parse, and the shared helper does not compile

With `opa` **1.23.3** (released 2026-12-16), run over the repository's own `policies/` tree:

| Result | Count | Which |
|---|---|---|
| Parse clean under OPA 1.x | **12** | `ae`, `br`, `in`, `jp`, `kr`×2, `mlm`, `mx`, `ng`, `sa`, `sg`, `tr` |
| 🔴 **Parse FAIL** (Rego v0 syntax) | **12** | `_interface`, `brand`×2, `ca`, `ru`, `us`, `cn`×2, `au`, `eu`×2, `gb` |

Run again with `--v0-compatible`, which should rescue v0 syntax, **`policies/_interface.rego` fails to
COMPILE** — eight `args must not shadow input` errors. That file is the shared helper every policy
imports. **So the policy set cannot be executed as a set by either mode of current OPA**: not as v1
(half won't parse) and not as v0 (the helper won't compile). Individual v1-clean policy files do run —
this pass ran `ae/media-license.rego` and got a real deny with a real message.

🥇🥇🥇 **And the broken half is not a random half.** Sort the 12 non-parsing policies by region:

- **North America** — `us/ftc-endorsement-2024.1`, `ca/quebec-french-language`: **both broken**. `mx` works.
- **EMEA** — `eu/ai-act-article50-2026`, `eu/dsa-ad-transparency-2024`, `gb/asa-cap-code-ed12`,
  `ru/ord-erid-marking-347fz`: **all four broken**. `ae`, `sa`, `tr` work.
- **APAC** — `cn/deep-synthesis-ai-labeling`, `cn/advertising-law-absolute-terms`, `au/acl-section18`:
  **broken**. `in`, `jp`, `kr`×2, `sg` work.
- **LATAM** — `br/cdc-disclosure`: **works**. Nothing broken.

**The EU AI Act Article 50 policy and China's deep-synthesis labelling policy — the two instruments
this entire KB treats as the centre of the plane — are both in the non-parsing half.** The half that
runs is APAC-minus-China, LATAM, the Middle East and Africa. => **`150-R3`: "executable policy" is a
claim about a file, not about a runtime, and this KB made it for four passes without once running the
engine.** Pass 148's catalogue entry is **qualified in place**, not withdrawn: the policies exist and
are readable; they are not all runnable.

🥇 **A LATAM/Africa inversion, third consecutive plane.** The two regions with the fewest instruments
in this KB's own market map are the two with **zero** broken policies. Same shape as healthcare's
`3052-R5` and this KB's passes 147–148: the region recorded as thinnest is not the region that fails.

### What a vertical still has to change, restated with this pass's finding

No vertical on this plane ships a conformance gate. The configuration line that decides compliance is
now known exactly, and it is **not** in any vertical's settings UI:

```
ffmpeg -init_seg_name 'init-stream$RepresentationID$.mp4'   # not the default; the default breaks signing
```

A vertical that wraps ffmpeg — and [`KyaniteLabs/kinocut`](https://github.com/KyaniteLabs/kinocut)
★331 **Apache-2.0** (bytes, 10,732 B) is a guardrailed ffmpeg MCP server that does exactly this — can
set that flag **once, centrally, for every tenant**, and no tenant ever has to know. That is the
nearest thing to a platform-level remedy this plane has produced in 150 passes.

### The licence wall in front of the platforms, re-measured and unchanged in shape

| Platform-ish candidate | ★ | Licence by bytes | Verdict for Globant |
|---|---|---|---|
| [`dream-num/openworkspace`](https://github.com/dream-num/openworkspace) | 1,097 | Apache-2.0 (11,367 B) | ✅ usable; ships an `ai-disclosure` module in platform core |
| [`KyaniteLabs/kinocut`](https://github.com/KyaniteLabs/kinocut) | 331 | Apache-2.0 (10,732 B) | ✅ usable; the ffmpeg chokepoint |
| [`xixihhhh/clipforge`](https://github.com/xixihhhh/clipforge) | 1,762 | AGPL-3.0 (badge; not re-read by bytes this pass) | 🔴 licence-blocked despite being the most complete |
| [`axiomatic-systems/Bento4`](https://github.com/axiomatic-systems/Bento4) | 2,541 | **no licence file found, 22 spellings** | 🔴 blocked: nothing readable to rely on |
| [`gpac/gpac`](https://github.com/gpac/gpac) | 3,344 | LGPL (26,425 B) | ⚠️ usable as a separate process, not linked |

### 🔴 Gap carried: `141-G3`, ELEVENTH pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass. Declared, not dropped.

---

## Pass 151 (2026-12-26) — **the platform that implements the duty best is the one Globant cannot use, and the licence says so in two languages**

### The implicit-labelling platforms, with the commercial verdict first

| Platform | Stars | Licence, read from bytes | Verdict for a client engagement |
|---|---|---|---|
| [`xixihhhh/clipforge`](https://github.com/xixihhhh/clipforge) | 1,762 | 🔴 **AGPL-3.0** — `LICENSE` 34,523 B, verb `GNU AFFERO GENERAL PUBLIC LICENSE`; `NOTICE` 364 B states, in Chinese and English, that modification or redistribution **including provision as a network service** requires source disclosure under AGPL-3.0 | 🔴 **BLOCKED as a base.** The fullest GB 45438 implicit-labelling pipeline found — AIGC metadata via `ffmpeg -metadata` *and* a visible overlay, built for Douyin / Kuaishou publication. Network use triggers disclosure, so it cannot sit under a client SaaS. Usable as a **reference** for what the duty requires, and nothing more. |
| [`wangzhishou/OneBox`](https://github.com/wangzhishou/OneBox) | 1,311 | ✅ **Apache-2.0** — `LICENSE` 11,357 B, grant verb present, `NOTICE` 1,181 B, **no rider anywhere in the file** | ✅ **USABLE.** Its `XmpAigcPacket` is 5,076 B of dependency-free Kotlin that builds and parses the `TC260:AIGC` packet. **Covers PNG and JPEG only.** For video it gives a client nothing — which is the gap, stated. |
| [`dream-num/openworkspace`](https://github.com/dream-num/openworkspace) | 1,098 | ✅ **Apache-2.0** — `LICENSE` 11,368 B, `NOTICE` 1,114 B | ✅ **USABLE** as an integration pattern: it carries `platform/core/src/ai-disclosure.ts`, an admin skill and an ADR (`docs/decisions/0079-ai-content-disclosure.md`) for the duty. A **non-media** platform that productised a media-provenance obligation. |
| [`johncrestani1/m3m3tic`](https://github.com/johncrestani1/m3m3tic) | 0 | ✅ **Apache-2.0** — `LICENSE` 10,768 B | ⚠️ **HALF USABLE, and now precisely half.** 12 of 24 policies parse under OPA 1.23.3. The 11-entry `policy_registry` contains **only** policies that parse, so the registry can be trusted as a loadability manifest and **not** as a jurisdiction index. Ten of its graph's `policy_packs` names resolve to no package at all. |

**Four platforms, four licences read from bytes, two verdicts that reverse the obvious ranking.** The
1,762★ project is the one to avoid; the 1,311★ project is the one to build on; the 0★ project is the
one whose *structure* is worth copying even where its content does not run. `150-R2` holds for a
second pass: **on this plane, licence permissiveness and out-of-the-box conformance are
anti-correlated.**

### What a client engagement should actually start from, as of today

For **still images**: `wangzhishou/OneBox`'s `XmpAigcPacket`, Apache-2.0, lifted directly — it is the
only permissive Annex E writer this KB has located in eight passes of looking. Correct its envelope
first: Annex E b) requires `{"AIGC": {…}}` and OneBox writes the seven fields flat.

For **video**: nothing exists. Not in OneBox (PNG/JPEG only), not in ClipForge (AGPL, and its three
`ffmpeg -metadata` keys are not Annex E's key names), not in `c2pa-rs` (whose writer set excludes
`m4s`). The honest answer to a client is **build it**, and the standard does not tell you where to
put it — see `intel/trends.md`.

### 🔴 Gap carried: `150-G2`

[`axiomatic-systems/Bento4`](https://github.com/axiomatic-systems/Bento4) (2,541★) still has **no
licence file readable in 22 spellings**. Not re-probed this pass. Still blocked: nothing to rely on.

### 🔴 Gap carried: `141-G3`, TWELFTH pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass. Declared, not dropped.

---

## Pass 152 (2026-12-26) — where a propagator actually runs, and what to put it on

> **The architectural conclusion of this pass, stated for the platform layer.** Clause 6.1 a)
> elements **4) 内容传播服务提供者** and **5) 内容传播编号** are the **propagator's**, and clause 6.1 c)
> allows only **one** retained copy. So the propagator cannot be a sidecar bolted on after packaging —
> it must be a **read-merge-replace step inside the platform that already owns the asset.** That makes
> this a vertical-platform question, not a library question.

### Where the propagator step belongs, by platform layer

| layer | platform | licence | why the propagator goes here | state |
|---|---|---|---|---|
| **object store** | [volcengine/ve-tos-java-sdk](https://github.com/volcengine/ve-tos-java-sdk) (Apache-2.0, 15★) | ✅ permissive | `AIGCMetadata.java` already models all five elements, and the object store is the **last place that owns the whole file** before delivery. Arm C belongs here. | ✅ buildable |
| **mobile client** | [wangzhishou/OneBox](https://github.com/wangzhishou/OneBox) (Apache-2.0, 1,311★) | ✅ permissive | Writes the packet for PNG `iTXt` and JPEG `APP1`. **No in-place branch** — arm C must be added. | ⚠️ writer only |
| **production pipeline** | [jeffstric/ZJT](https://github.com/jeffstric/ZJT) (507★) | 🔴 **modified Apache-2.0 + riders** | The only platform that **enforces** the single-copy rule end-to-end, across png/jpeg/mp4/mov/mp3/wav, with post-write verification. | 🔴 **blocked: multi-workspace prohibition** |
| **desktop / CMS** | [provemark/c2pa-verifier](https://github.com/provemark/c2pa-verifier) (MIT, 1★) | ✅ permissive | Pure PHP — drops into WordPress/Drupal-class systems with no Rust toolchain. Read side only. | ⚠️ reader only |
| **detection duty** | [MatrixA/aicheck](https://github.com/MatrixA/aicheck) (248★) | 🔴 **AGPL-3.0** | China's rules and EMEA's Code of Practice both require a **detection** capability, not just marking. This is the only on-plane detector. | 🔴 blocked for client delivery |

### 🔴 The licence shape of this layer, restated after this pass

Earlier passes of this file recorded that in M&E the permissive open source is the **pipeline and
standards layer** while the **turnkey platform** layer is overwhelmingly copyleft. **On the provenance
plane the split is sharper and differently placed:**

* the **writer** is permissive (Apache-2.0, ×2);
* the **enforcer** is **source-available with a commercial trigger**;
* the **detector** is **AGPL-3.0** — and both EMEA's Code of Practice and China's rules require
  detection as a duty.

**So a client can be sold a conformant *writer* today and cannot be sold a conformant *platform*.**
The enforcement and detection halves are either blocked or absent, and that is the honest scope line
for an engagement on this plane.

### The deliverable this pass makes quotable

A **§ 1512 ingest audit**: walk a platform's image and video normalisation path and measure label
survival at every step. This pass measured `ffmpeg` and found **4 of 5 routine profiles destroy the
label at exit code 0**, with `-c copy` the only survivor. The instrument is published at
`compose/code/p152-singlecopy-gate/carriage_ny1512.py` and runs against any pipeline that can be
driven from a shell. **It is a two-week assessment with a named statute, a $25,000-per-violation
penalty and a mid-June-2027 date attached** — see `intel/market.md`, North America.

### 🔴 Gap carried: `150-G2`

[`axiomatic-systems/Bento4`](https://github.com/axiomatic-systems/Bento4) (2,541★) still has **no
licence file readable in 22 spellings**. Not re-probed this pass. **Now load-bearing:** it is the
ISOBMFF box-surgery library the propagator step needs in the container that carries commercial video.

### 🔴 Gap carried: `141-G3`, THIRTEENTH pass unrefreshed

Still **no permissive production-planning platform**. Not probed this pass. Declared, not dropped.

## Pass 153 (2026-12-26) — the platform question, asked of the pipeline instead of the product: **the § 1512 procurement matrix**

Pass 152's nomination 2 asked for the New York § 1512 exposure of the permissive readers a platform
actually runs, on the grounds that it *"converts a legal finding into a procurement checklist, which
is what a client buys."* Built as `compose/code/p153-boxlength/s1512_matrix.py` and run here.

**Why this is the vertical question.** § 1512 bars a platform from degrading provenance data "in
whole or in part" and — unlike California AB 853 — provides **no technical-feasibility defence**. So
a platform cannot answer with architecture; it has to answer with its pipeline. And **California
AB 853's large-online-platform duty is operative 2027-01-01, six days after this pass.**

### The matrix — a resize, the commonest platform transform

| pipeline | PNG default | PNG, preservation requested | JPEG default | JPEG, preservation requested |
|---|---|---|---|---|
| **Pillow 13.0.0** | 🔴 destroyed | ✅ survived | 🔴 destroyed | 🔴 destroyed |
| **ImageMagick `convert`** | 🔴 destroyed | 🔴 **destroyed even when asked** | ✅ survived | ✅ survived |
| **ffmpeg `scale`** | 🔴 destroyed | 🔴 destroyed | 🔴 destroyed | 🔴 destroyed |
| sharp (libvips) | ⬜ **NOT PROBED** — module absent | — | — | — |

**`153-P2` HIT (3 of 3 pipelines destroy).** **Second limb HIT and worse than predicted: all three
destroy even with preservation explicitly requested**, where the prediction asked for one.
**`153-P2a` HIT: 9 of 12 probed cases destroyed the label at exit 0 with empty stderr.**

**Controls, because an instrument that reports destruction everywhere may simply be blind:** the
reader finds the label in both labelled sources (positive), reports absent in both unlabelled bases
(negative), and **3 of 12 cases survived** — so the matrix discriminates.

### 🥇 `153-R6` — "does tool X preserve provenance" HAS NO ANSWER. It has a per-container answer, and the two tools' answers are MIRROR IMAGES.

* **Pillow** preserves PNG when asked and destroys JPEG when asked.
* **ImageMagick** preserves JPEG in **both** modes — including by **default** — and destroys PNG in
  both, *including when `-define png:include-chunk=all` explicitly asks for it*.

**A procurement checklist that tests one container per tool gets the wrong answer for the other.**
The matrix must be filled per (tool × container × mode), and this pass publishes it in that shape
because any flatter summary is false.

🥇 **And Pillow's one success is not Pillow's.** The PNG label survived only because the harness
re-attached `im.info` by hand through `PngInfo`. **The library's `.resize()` → `.save()` default
drops it: the preservation was the APPLICATION's, which means it is exactly the line of code a
platform's own engineers are responsible for and a vendor questionnaire will never surface.**

### `ffmpeg` on the video layer: 6 of 6, all silent

`153-P1b` HIT, and stronger than predicted. Every profile — `-c copy`, `-c copy -map_metadata 0`,
`+faststart`, `use_metadata_tags`, a full re-encode, and an explicit `-metadata AIGC=<label>` merge
attempt — **destroyed the label, at exit 0, with empty stderr, and the output still decoded.**
**`ffmpeg` is not a remedy on this plane in any invocation this pass could construct**; it is the
destroyer on both the image and the video layer.

### What a vertical would have to ship

There is **still no platform** that carries this duty, for the ninth pass running. What this pass
adds is that the gap is narrower and more specific than "no MAM does provenance": the missing
component is a **container-aware re-attachment step after every transform**, and the matrix above is
the acceptance test for it. **A two-week assessment that fills this table against a client's real
pipeline is sellable on 2027-01-01**, and Pattern 441 is that engagement.

---

## Pass 154 (2026-12-26) — the first platform on this plane that actually carries a regulatory duty, and it is not a MAM

For nine consecutive passes this file has recorded that **no vertical platform carries the provenance
duty**, and pass 153 narrowed the gap to a specific missing component: a container-aware
re-attachment step after every transform. That gap stands for the *media* platforms. **What changed
this pass is that a platform carrying a different limb of the same regulatory family turned out to
exist, to be running in production, and to be readable.**

### `digital-services-act/transparency-database` — the European Commission's Statement-of-Reasons platform

| field | value |
|---|---|
| repo | [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) |
| licence | 🔴 **GPL-2.0** |
| stars / pushed | 55★ / **2026-12-09** |
| stack | PHP / **Laravel** (blade views, queue workers, research API) |
| what it is | The DSA transparency database: platforms submit statements of reasons; the system stores, validates, publishes and exposes them via a researcher API and a public dashboard |

Path-classified rather than name-matched (`147-R4`): `resources/views/statement/create.blade.php`
(submission), `resources/views/explore-data/toolbox.blade.php` and `.../dashboard.blade.php`
(publication), `resources/markdown/api-documentation.md` and `.../research-api.md` (machine access),
`.../data-retention-policy.md` and `.../onboarding-documentation.md` (governance). **This is an
operating compliance platform, not a specification repository.**

**Why it belongs in this file.** It is the **Odoo-equivalent for a platform transparency obligation**:
a real, running, customisable system that an engagement can start from instead of greenfielding. Its
shape — structured submission, validation, retention policy, public dashboard, researcher API — is
exactly the shape of the duty Japan's amended Act imposes from **2027-03-01** and that **no vendor has
built for**. The architecture question *"what does a platform transparency report look like as
software?"* now has a published answer.

**Why it cannot simply be adopted.** GPL-2.0. For a client that will not ship copyleft, it is a
**reference design to read and reimplement**, not a dependency to fork into a product. That is a
materially different engagement — and a more expensive one — and it should be priced that way from the
first conversation rather than discovered in week three.

### The provenance-carriage matrix: ninth pass with no platform, and one row of it now filled in

The acceptance test published in pass 153 gains a measured row this pass, for the **fragmented /
CMAF** container that broadcast delivery actually uses:

| platform layer | writes label | survives transform | survives **packaging** | index stays valid |
|---|---|---|---|---|
| any MAM / vertical in this file | 🔴 none | 🔴 | 🔴 | 🔴 |
| hand-built arm C1 (this KB) | ✅ | ✅ | ✅ progressive | 🔴 **`tfra` breaks on fragmented** |
| hand-built C3 + `+faststart` | ✅ then 🔴 **destroyed** | — | — | — |
| **`+faststart` then C1** | ✅ | ✅ | ✅ | ✅ progressive; **fragmented untested at CDN** |

**The missing component is now named precisely enough to be a statement of work:** a packaging step
that re-attaches the label *after* `moov` is relocated, **and** corrects the absolute-offset boxes
(`tfra`, `iloc`, `stco`/`co64`) while leaving the relative ones (`sidx`, `saio`, `mfro`) untouched.
**That is a fortnight of engineering against a named acceptance test, and no platform in this file
does it.**


## Pass 155 (2026-12-26) — the platform question answered in the negative, and one real MAM found

The vertical search for this plane — `open source platform media ERP CRM MIT Apache broadcast asset
management` — returned **no platform that combines media asset management with the enterprise layer**,
and the two MAM candidates it did return are **both copyleft**:

| platform | repo / site | licence (read) | stars | last push | verdict for Globant |
|---|---|---|---|---|---|
| Nebula | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** (`LICENSE`, 35,141 B) | 333 | 2026-12-18 | real MAM + broadcast automation, in 24/7 use since 2012 — **copyleft, so integrate at the API, do not fork** |
| OpenBroadcaster | openbroadcaster.com | not read this pass | — | — | MAM for broadcasters and archivists; **licence unverified and therefore not asserted** |
| Apache OFBiz | the ERP side | **Apache-2.0** | — | — | the only permissive enterprise layer the search surfaced; no media-specific functionality |

**The honest answer is that this vertical does not exist as a single product**, and pairing a
copyleft MAM with a permissive ERP is an integration, not a platform. That is written down here
rather than filled with a plausible row.

🥇 **What this plane actually needs, and no platform in this file provides.** Japan's Article 28
report must be produced **from operational moderation data**, **partitioned by reason and measure
type on 19 of its 42 leaves**, filed **within two months of the publication year's end**, and be
**machine-readable**. Six of its sub-items count **AI-assisted** moderation and reversal
specifically. **No MAM, no CMS and no moderation platform in this KB emits that document** — and
the European Commission's own transparency platform, which is the closest running system on Earth,
covers **13 of the 42 leaves** and has **no redress surface at all**, so every appeal figure would
have to come from somewhere else.

**That is a precise statement of work rather than a gap:** an aggregation job over an existing
moderation pipeline, a 42-leaf schema with per-sub-item partitioning rules, a validator, and a
machine-readable filing artefact — **built against a schema that changes on 2027-03-01 and whose
subordinate instrument is currently out of step with its parent Act.** A reference implementation
of exactly that, with controls, is in `compose/code/p155-article28/`.

## Pass 156 (2026-12-26) — the platform question asked of the REGULATED PARTY: thirteen named companies, and a roster that moved twice in one year

Passes 153–155 asked the platform question of pipelines and of reference designs. This pass can ask
it of the only list that legally matters on this plane: **who is actually bound by Article 28.**
`155-G4` recorded that "the 13 designated providers are never named in anything read this pass" and
that the figure rested on a single press report. **The roster is named here.**

### The designated providers under 法第二十条第一項

Read from `incore-database/incore-database.github.io` `data/policies/3116.md` (9,735 B,
**unlicensed**) — a scrape of the 総務省 page this environment cannot fetch — with the 2026 round
from a mirrored ITmedia item (`oredakenonews/news-site`, **unlicensed**).

| # | designated provider | service(s) named | designation date |
|---|---|---|---|
| 1 | **Google LLC** | YouTube | 令和7年4月30日 (2025-04-30) |
| 2 | **LINEヤフー株式会社** | Yahoo!知恵袋, Yahoo!ファイナンス, LINEオープンチャット, LINE VOOM | 2025-04-30 |
| 3 | **Meta Platforms, Inc.** | Facebook, Instagram, Threads | 2025-04-30 |
| 4 | **TikTok Pte. Ltd.** | TikTok, TikTok Lite | 2025-04-30 |
| 5 | **X Corp.** | X | 2025-04-30 |
| 6 | **株式会社ドワンゴ** | ニコニコ — *less the services excluded by 施行規則 第8条第6項* | 令和7年5月29日 |
| 7 | **株式会社サイバーエージェント** | Amebaブログ | 令和7年5月30日 |
| 8 | **株式会社湘南西武ホーム** | 爆サイ.com | 2025-05 |
| 9 | **Pinterest Europe Limited** | Pinterest | 2025-05 |
| 10–13 | **ピクシブ** (pixiv), **note**, **ジェイスクエアード** (ガールズちゃんねる), 好き嫌い.com operator | — | **2026-08-31** |

**Two structural facts matter more than the names.**

1. 🥇 **The roster is not static.** During 2026 the 好き嫌い.com operator changed by business
   transfer: **株式会社したらば was designated and the individual operator's designation was
   REVOKED** under 法第20条第2項. A designation list is a *state*, not a constant — and an
   individual natural person has been designated alongside Google and Meta, which is the most
   striking fact on the list.
2. 🥇 **Entry 6 is defined by subtraction.** ドワンゴ is designated for ニコニコ *except* the
   services carved out by 施行規則 第8条第6項. **A compliance product cannot model "which platform
   is in scope" without modelling an ordinance paragraph that removes parts of one.**

**`156-P5` is therefore split.** Its first limb — the list can be named — **HIT**. Its second limb —
"the count is **not** exactly 13" — is **REFUTED**: 9 + 4 = 13, and the de-designation was matched by
a designation in the same transaction. But the reason the prediction was made stands: the figure is a
**snapshot**. It changed twice in nineteen months.

### What this means for a vertical platform

There is still **no MAM, no CMS and no moderation platform that ships Article 28 reporting** — third
consecutive pass of that negative. But the shape of the buyer is now precise, and it is unusual:

* **Thirteen named companies worldwide**, five of them US-headquartered, one of them a natural person,
  one of them a bulletin board run by a property company (株式会社湘南西武ホーム / 爆サイ.com).
* **Five of the thirteen have already been found in breach** and are on a three-monthly reporting
  cadence until 2027-04-30.
* The smaller designees — 爆サイ.com, ガールズちゃんねる, 好き嫌い.com, note, pixiv — have **no
  transparency-reporting function at all** and the same statutory duty as Google.

**That asymmetry is the engagement.** Google, Meta, X and TikTok already run DSA reporting and need a
*mapping*; the Japanese long tail needs the *whole thing* and cannot buy it anywhere. Pattern 453.

### 🥇 And the licence objection to building it has been removed

Every previous pass treated the specification's provenance as the risk. 著作権法 **第13条** items 一
and 二 place 法令 **and 告示** outside copyright, and the 指針 — with the **統一的な公表様式** the
Minister announced on 2026-12-15 — will be a 告示. **The official publication form, when it lands in
early January 2027, is free to implement, free to redistribute and free to embed in a product.** The
only encumbered artefact on this plane remains the Commission's GPL-2.0 platform, which nothing
requires touching.

## Pass 157 (2026-12-26) — the platform question asked of the FILING, and answered by a regulator's own template rather than by a product

For four passes this file has asked whether a platform exists to run this duty on, and answered no.
This pass the answer changes shape: **there is no vendor platform, and there is a regulator-issued
form that does the schema half of one.**

| "platform" | what it actually is | licence / rights | fit |
|---|---|---|---|
| **EU Commission harmonised templates** (Implementing Regulation, adopted 2024-11-04) | **Quantitative + Qualitative Templates, CSV and XLSX.** Collection from 2025-07-01; first harmonised reports Feb 2026; VLOPs/VLOSEs twice a year, others annually | the instrument is EU law — free to implement | 🥇 **the only fixed field set on Earth for this duty.** Build to it and adapt down |
| **Japan 統一的な公表様式** (announced 2026-12-15, 告示 early Jan 2027) | a **form** — field set and layout — so users and press can compare providers | 著作権法 13(二): 告示 **outside copyright**, free to implement and redistribute | 🟡 not yet published; **names no serialisation** (`157-P3`) |
| `krmayn/transparency-report-api` | narrative full-text search across jurisdictions | 🔴 **no licence file** | reference only — do not fork |
| **Nothing** | a product that ingests a provider's moderation logs and emits a conformant filing | — | 🔴 **the gap, now priced by an enforcement action** |

🥇🥇 **The platform insight of this pass, and it inverts the usual build order.** The EU template and
Japan's Article 28 are the same duty asked twice, and pass 155 measured the overlap at **13 of 42
leaves (30 %)**. But the EU side is the one with the **tighter** requirement — `8_automated_means`
demands accuracy, precision and recall **as decimals with the provider's own formula attached**
(TikTok filed 0.92 / 0.97 / 0.94 for Jan–Jun 2026), where Japan accepted a **banded global VVR of
0.11–0.15 %** from Google and no AI volumes at all. **So the harder specification is the one that is
already machine-readable, and the softer one is the one that got somebody punished.** A platform
built to the EU template holds a superset of the *numbers* and a minority of the *leaves*: the work
is not computing figures, it is **re-cutting them per 区分 and writing the 自己評価 prose** that has
no EU counterpart.

**The regulated party is the product's buyer, and the roster is known.** Thirteen designated
providers (pass 156, `155-G4` closed), of which **three have ever filed Article 28 statistics** — LY
Corporation, Google/YouTube and Meta. **TikTok and X publish only the qualitative Art. 21 criteria
and window pages: no statistics at all.** Ten of thirteen are therefore either silent or qualitative
only, **five were 勧告'd on 2026-07-24**, and the 2027-03-01 commencement adds a seventh statutory
item on top. That is the addressable market for this plane stated in companies rather than in dollars.

---

## Pass 158 (2026-12-26) — the platform layer is a FILING SURFACE, and it now has 85 known occupants

A "vertical platform" on this plane is not a CMS to bolt an agent onto. It is **the system that
emits a regulated filing**. Pass 158 counted the occupants for the first time.

### The EU harmonised template — the only running, mandated, machine-readable filing surface

| what | detail |
|---|---|
| instrument | Implementing Regulation **(EU) 2024/2835** |
| shape | fixed **11-section workbook**, tables 1–11, `.xlsx` / legacy `.xls` / `.zip` of per-section CSVs |
| sections | 01 report identification · 02 categories & names · 03 member-state orders · 04 notices · 05 own-initiative (illegal) · 06 own-initiative (T&C) · **07 appeals & recidivism** · **08 automated means** · **09 human resources** · 10 AMAR · 11 qualitative |
| measured occupants | **85 platforms**, non-VLOPs included |
| reference implementation | [`digital-services-act/transparency-database`](https://github.com/digital-services-act/transparency-database), **GPL-2.0**, 55★ — the Commission's own running platform |
| submission SDK | [`afkzonagroup/rationale`](https://github.com/afkzonagroup/rationale), **Apache-2.0**, 0★ — per-decision Art. 24(5) statements of reasons |
| harvest side | [`eu-dsa-transparency-db-sor-data-downloader`](https://github.com/transparency-in-content-moderation/eu-dsa-transparency-db-sor-data-downloader), **Apache-2.0** |

**The licence stack has three layers that disagree, and the disagreement is the architecture.**
The Commission's platform is **GPL-2.0** — fine to study, a decision to fork. Its *data* is CC BY
4.0. The permissive tooling around it (**Apache-2.0** on both the SDK and the downloader) is what a
studio can actually build on. **Build on the Apache-2.0 edges; treat the GPL-2.0 core as a
specification you read.**

### 🔴 What the 85 occupants prove about the template, against the obvious expectation

`LINE` (LY Corporation) files the workbook — 45,883 B, Art. 15, CY2025 — with **6 of 11 sections at
0 bytes**: 02, 06, **07 appeals & recidivism**, **08 automated means**, **09 human resources**, 10.
Six peer filers populate 08 and 09 in the same batch (wikipedia 5,389/2,766 B; reddit 5,593/1,056;
pinterest 10,908/4,905; vinted 10,172/1,172; linkedin 43,884/7,182; roblox 6,504/920), so the
emptiness is the filer's and not the extraction's.

🥇 **A mandated template does not cause the figures to exist. It makes their absence cost one
command to find.** That is the single most sellable sentence on this plane, and it decides the
product: **the deliverable is not a template-filler, it is the instrumentation that produces the
two sections everyone leaves empty.**

### The addressable surface, restated in companies rather than dollars

| jurisdiction | surface | occupants | shape |
|---|---|---|---|
| EMEA — EU | Reg. (EU) 2024/2835 harmonised template | **85 measured** (+ VLOPs on their own templates) | fixed, machine-readable, 11 sections |
| EMEA — Türkiye | Law 5651 Add. Art. 4 | platforms >1 M daily accesses from Türkiye | six-monthly, two request streams |
| EMEA — EU (terrorist content) | Reg. (EU) 2021/784 Arts. 7–8 | every host that acted + every Member State authority | annual, before 1 March |
| EMEA — EU (GPAI) | AI Act Art. 53(1)(d) | 26 Code-of-Practice signatories; **Meta the holdout** | AI Office template, banded figures |
| APAC — Japan | 情プラ法 Art. 28 | **13 designated**, of which **3 have ever filed** | free-form until the 統一的な公表様式; **7th item 2027-03-01** |
| APAC — Singapore | IMDA Code of Practice | **6 designated social media services** + **5 designated app distribution services** | annual filing + IMDA's own benchmarking report |
| APAC — Australia | BOSE transparency notices | whoever eSafety serves | periodic or one-off; civil penalties |
| APAC — Korea | Network Act Art. 64-5 / TBA Art. 22-5 | template filers + own-format filers | **six years of filings, 2020–2025** |
| North America | AB 2013 (in force), SB 942 (2026-08-02), RAISE Act (Mar 2026), NY Stop Hiding Hate (twice-yearly), TAKE IT DOWN (May 2026) | varies by statute | narrative PDFs; AB 587's tables **enjoined** |
| LATAM | — | **none in force outside Brazil** | bills only |

### 🥇 Singapore is the second enforcement regime on Earth on this plane

Pass 156 called Japan's 勧告 of 2026-07-24 the first enforcement action under a platform
transparency-**report** obligation. Singapore is now measured alongside it: IMDA published its
Designated-Social-Media-Services assessment on **2026-03-31**, flagging serious weaknesses in X's
measures against child sexual exploitation material; **TikTok and X were both warned and both said
they would appeal**; the next annual filings are due **2026-06-30**; and IMDA's first 2026
assessment, covering the **five designated app distribution services**, issued **2026-10-24** for
the period 2025-04-01 → 2025-12-31. **Two APAC regulators have now acted against named companies,
and neither action is mirrored in any repository this KB can reach.**

---

## Pass 159 (2026-12-26) — the filing layer as a vertical, measured against its own applicability rule

### 🥇🥇🥇 Pass 158's headline measured the applicability rule, not the filer

Pass 158 read `LINE`'s EU workbook — 6 of 11 sections at 0 bytes, including **08 automated means**
and **09 human resources** — and concluded *the emptiness is the filer's*, on the ground that six
peer filers populate 08 and 09 in the same batch. **The template itself refutes the framing.**
Section 09 carries **1,023 Applicability cells and 1,023 of them read `Only for VLOPs`**; section 10
reads `Only for VLOPs and VLOSEs` throughout. The 85-filer harmonised corpus is the **non-VLOP**
population. A section those filers are told not to fill is not evidence about them.

📌 **`159-R5`: an emptiness ranking computed without the instrument's own applicability column
ranks the applicability column.** Section-level, sections 09 (87.1 %) and 10 (85.9 %) look like the
two great failures of the regime. Both are **lawfully blank for almost every filer in the corpus**.

### 🥇🥇 Gated properly, the picture inverts — and it names companies

Scored only on rows the template marks `Only for VLOPs`, and only against the **five filers in this
corpus that appear on the Commission's designation list** (`vlop-dsa.json`):

| | §08 automated means | §09 human resources | §10 AMAR | §11 qualitative |
|---|---|---|---|---|
| **LinkedIn** | **180/192** ✅ | **27/27** ✅ | **28/28** ✅ | **5/5** ✅ |
| **Pinterest** | 0/15 🔴 | **25/25** ✅ | **28/28** ✅ | **5/5** ✅ |
| **Wikipedia** (Wikimedia Foundation) | 0/15 🔴 | **16/16** ✅ | **28/28** ✅ | **5/5** ✅ |
| **Reddit** (Reddit Netherlands B.V.) | 0/15 🔴 | **0/6** 🔴 | **0/4** 🔴 | **5/5** ✅ |
| **Roblox** (Roblox Corporation) | 0/15 🔴 | **0/6** 🔴 | **0/4** 🔴 | **0/5** 🔴 |

**Four of five designated VLOPs supply nothing in the automated-means limb. Roblox supplies
nothing in any of the four. Reddit supplies nothing in three of four.** LinkedIn is the only filer
in the corpus that answers all four, and it is the one whose product *is* an identity graph.

This is a materially stronger statement than "a template does not produce figures", and it is the
commercial one: **the gap is not spread across 85 filers, it is concentrated in a handful of named,
designated parties, on the limb that is about AI.**

### The honest emptiness ranking, applicability-gated and shape-aware

Rows marked `All` only — the rows every filer owes regardless of designation:

| rank | section | blank rate | applicable rows |
|---|---|---|---|
| 1 | 04 notices | 100.0 % | 91 ⚠️ |
| 2 | 03 member-state orders | 86.8 % | 118,737 |
| 3 | 05 own-initiative illegal | 71.7 % | 8,298 |
| 4 | 06 own-initiative T&C | 65.2 % | 10,529 |
| 5 | 08 automated means | 45.9 % | 883 |
| 6 | 07 appeals and recidivism | 14.3 % | 84 |
| 7 | 01 report identification | 4.4 % | 432 |
| 8 | 11 qualitative | 3.0 % | 596 |
| — | 02, 09, 10 | **no row marked `All`** | applicability-restricted throughout |

⚠️ **Read row 1 with its denominator.** Section 04's population lives under the
`Only for providers of hosting services` gate (**2,780 of 8,585 supplied**); the 91 rows marked
`All` are a residue, and a 100 % rate on 91 rows is not comparable to one on 118,737. 📌 **`159-R6`:
publish the denominator beside every rate, or the smallest bucket becomes the headline.**

Per applicability class across the whole corpus: `ALL` 23,225/139,650 supplied (16.6 %),
`HOSTING` 2,888/8,970 (32.2 %), `PLATFORM` 993/3,977 (25.0 %), `VLOP_ONLY` 769/4,200 (18.3 %).
**No class clears one third.** With `159-R3` (a blank is not a zero) this is a *measurement*
problem before it is a *compliance* problem — which is precisely what makes it sellable as
engineering rather than as enforcement.

### Platforms to build on, this plane

| Platform | Licence | Role |
|---|---|---|
| [johnou/dsa-transparency-report-generator](https://github.com/johnou/dsa-transparency-report-generator) | MIT | The Annex I **workbook writer**. Vendors the Commission's own 11 part-templates; MySQL → CSV |
| [afkzonagroup/rationale](https://github.com/afkzonagroup/rationale) | Apache-2.0 | The **per-decision** statement-of-reasons submitter — the limb the workbook has no column for |
| [bytepotato-ug/eu-dsa](https://github.com/bytepotato-ug/eu-dsa) | MIT | Node.js toolkit spanning both |
| [digital-services-act/transparency-database](https://github.com/digital-services-act/transparency-database) | GPL-2.0 | The Commission's own receiving platform — the conformance reference, **not** a component to ship |

### APAC regulators keep acting, and still nothing is mirrored in code

Unchanged from pass 158 and re-stated because it is the gap that matters: Japan's 勧告 of
2026-07-24, Singapore's IMDA warnings to TikTok and X, and Taiwan's Art. 42 DNS suspensions are
**three enforcement actions by three APAC regulators against named companies**, and this pass adds
the measurement that **none of them can be joined to the companies' own filings** (see
`intel/market.md`, APAC). `159-G4` carries.

## Pass 160 (2026-12-26) — the platform layer re-read as a LICENCE question, and two of the three top results are unusable

Previous passes asked this plane's platform question of the *filing surface*. This pass asks it of
the **product a studio would actually fork**, and the answer is dominated not by capability but by
licence. Three of the four most-starred self-hostable M&E platforms surfaced this pass **cannot be
used for proprietary client delivery**, and in two cases the blocking fact is invisible in the
GitHub badge.

| Platform | Licence, **as read from the file** | ★ | Customisable with AI on top? | Verdict for a Globant engagement |
|---|---|---|---|---|
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 🔴 **AGPL-3.0** (34,523 B) | 91,125 | Yes — agent-native by design | 🔴 **No, for hosted delivery.** AGPL's network clause reaches a SaaS deployment. Usable only as a separate process the client runs themselves, or under a commercial relicence from the holder. |
| [WWBN/AVideo](https://github.com/WWBN/AVideo) | 🔴 **JSON License** (1,155 B) — MIT **+** `used for Good, not Evil` | 2,113 | Yes — mature VOD/live platform, PHP | 🔴 **No.** Not OSI-approved, not FSF-free, rejected by Debian. **Reads as MIT to every automated licence check, including this KB's own prescribed one.** |
| [GML-MMGroup/AdCraft](https://github.com/GML-MMGroup/AdCraft) | 🔴 **Personal & Non-Commercial v1.0** (6,463 B) | 1,093 | n/a | 🔴 **No.** Commercial use prohibited in terms. Appears in "open source agentic AI" directories regardless. |
| [johnou/dsa-transparency-report-generator](https://github.com/johnou/dsa-transparency-report-generator) | **MIT** (1,066 B) | 0 | Yes — Java, 11 vendored templates | 🟢 **Yes.** Zero stars and the only one of the four a studio can fork, rebrand and ship. |

📌 **The ranking by stars and the ranking by usability are inverted on this plane.** 91,125★ → unusable;
2,113★ → unusable and *mislabelled*; 1,093★ → not open source; **0★ → the one you can actually ship.**
`158-R4` said a stars-ordered census is not coverage. This is the stronger form: **on a licence
question, stars-ordering is actively anti-correlated with the answer.**

### The filing surface, unchanged and re-stated

The 85 occupants measured in pass 159 are unchanged (935 CSVs, md5-identical replay). What this
pass adds is that **the corpus holding them carries no licence** and **the designation list behind
them names 30 services, not 5** — `AliExpress, Amazon, App Store, Bing, Booking.com, ChatGPT,
Facebook, Google Maps, Google Play, Google Search, Google Shopping, Instagram, LinkedIn,
Multi-Services, Pinterest, Pornhub, Reddit, Roblox, SHEIN, Snapchat, Stripchat, Temu, TikTok,
WhatsApp Channels, Wikipedia, X, XNXX, XVideos, YouTube, Zalando`. Only **five** of those 30 appear
as harmonised filers in the corpus, which is the gap between *designated* and *collected*, and it
is a gap in the corpus, not in the designation.

---

## Pass 161 (2026-12-26) — the platform layer, licences READ rather than badged

The M&E equivalents of Odoo/OpenMRS/Moodle: real running systems a studio can stand up and put an
agentic layer on. **Every licence below was read as bytes this pass, not taken from a badge or a
roundup**, and the conditions between grant and disclaimer were counted.

| Platform | Repo | Licence (read, bytes) | Stars | Push | Can Globant ship it? |
|---|---|---|---|---|---|
| **Nebula** — MAM + broadcast automation | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** (35,141 B) | 333 | 2026-12-18 | 🟡 **Deploy and integrate, do not embed.** The closest open MAM to a broadcast chain; copyleft forces the agent layer to sit *beside* it over the API, not inside it |
| **Firefly** — Nebula desktop client | [nebulabroadcast/firefly](https://github.com/nebulabroadcast/firefly) | **GPL-3.0** | 28 | 2026-12-02 | 🟡 Same constraint; useful as a reference client |
| **MediaCMS** — video CMS / portal | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | **AGPL-3.0** (33,902 B) | 5,220 | 2026-12-24 | 🔴 **AGPL — network copyleft.** Serving it to users triggers the source obligation. Highest-star open video platform and the one most often mis-sold as a product base |
| **OBPlayer** — community radio/TV playout | [openbroadcaster/obplayer](https://github.com/openbroadcaster/obplayer) | **AGPL-3.0** (34,521 B, `COPYING`) | 144 | 2026-09-23 | 🔴 AGPL |
| **PlayoutAutomation** — TV playout | [jaskie/PlayoutAutomation](https://github.com/jaskie/PlayoutAutomation) | **GPL-2.0** (18,047 B) | 225 | 2026-12-05 | 🟡 GPL-2.0 |
| **ComfyUI control plane** — agent handle on a render graph | [artokun/comfyui-mcp](https://github.com/artokun/comfyui-mcp) | **MIT** (1,087 B, **cond=1**) | 1,042 | 2026-12-26 | 🟢 **Yes.** MCP server + sidebar; fork, rebrand, ship |

### 📌 The structural finding, now measured four passes running

**Every system of record in M&E open source is copyleft, and every agent-layer component is
permissive.** Six platform rows above: five GPL/AGPL, one MIT — and the one MIT row is not a
platform at all, it is the *control plane over* a platform.

**That is the engagement shape, and it is not a compromise — it is the architecture the licences
force.** A studio does not fork MediaCMS or Nebula; it **deploys them unmodified** and sells the
permissive agent layer that drives them over their APIs. The copyleft obligation attaches to the
thing you did not modify, and the thing you bill for stays yours. `Pattern 471`.

### 🔴 `158-R1` honoured, and reproduced

A probe for `alchemy-studio/x` returned **HTTP 422 "the listed users and repositories cannot be
searched either because the resources do not exist **or you do not have permission to view them**"**.
That is the documented 422 ambiguity, verbatim from the API itself, and it is **not** evidence of
non-existence. No row was written from it.

## Pass 162 (2026-12-26) — **the statistics-ingest platform, and a fifth confirmation that the systems of record are copyleft**

### The platforms, re-verified this pass by reading the file

A roundup consulted this pass named **Nebula** and **OpenBroadcaster** as open source MAM/broadcast
platforms and **stated no licence for either**, saying only *"check the repository directly"*. Done:

| Platform | Repo | Licence (READ, bytes, file) | ★ | Push | Verdict for a studio |
|---|---|---|---|---|---|
| **Nebula** (MAM + playout) | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** (35,141 B, `LICENSE`) | 333 | 2026-12-18 | 🔴 Copyleft. **Deploy unmodified, sell the agent layer over its API** |
| **OpenBroadcaster** (community radio/TV) | [openbroadcaster/obplayer](https://github.com/openbroadcaster/obplayer) | **AGPL-3.0** (34,521 B, **`COPYING`**) | 144 | 2026-09-23 | 🔴 AGPL, and the file is named `COPYING` — a spelling a 6-name probe misses |
| **MediaCMS** | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | **AGPL-3.0** (33,902 B, `LICENSE.txt`) | 5,220 | 2026-12-24 | 🔴 AGPL — unchanged from earlier passes, re-confirmed |

📌 **Fifth consecutive pass: every vertical system of record in M&E is GPL or AGPL.** Three platforms,
three copyleft licences, zero exceptions. **This is not a sampling artefact any more; it is the shape
of the layer**, and `Pattern 471`'s engagement form — deploy unmodified, bill the permissive agent
layer over the API — holds without amendment.

### 🆕 The platform layer this pass actually needed, and it is permissive

The plane of this pass was **official statistics**, and it has a vertical platform of its own that
belongs in this file beside Odoo and OpenMRS:

| Platform | Repo | Licence (READ) | ★ | What it is | Why it is here |
|---|---|---|---|---|---|
| **Frictionless Data** | [frictionlessdata/frictionless-py](https://github.com/frictionlessdata/frictionless-py) | **MIT** (1,096 B, `LICENSE.md`) | 867 | Data-package spec + validator: `datapackage.json`, schema inference, constraint checking | 🥇 **The spec that `datasets/europe-business-ai-use` ships against** — and the reason `162-R1` exists, because it puts the licence in the **manifest** rather than a `LICENSE` file |

🥇 **This is the one layer in M&E where the system of record is MIT and the payload is the copyleft-ish
part** — exactly inverted from the broadcast layer above. A Frictionless data package is MIT tooling
around a **CC-BY** payload. **The obligation attaches to the number, not the code**, which is the
opposite of everything else in this file, and a studio that applies the Nebula engagement shape here
will get the licence analysis exactly backwards.

### 🔴 What is NOT in this layer, stated as a gap

A probe for an open source, permissively licensed platform combining **ERP, CRM and MAM** for media
returned **nothing**. The general-purpose CRMs that surfaced — **YetiForce**, **Krayin** — are not
media-specific and neither result carried a licence. 📌 **There is no Odoo for broadcast.** The
integration is the engagement: a copyleft MAM deployed unmodified, a permissive agent layer, and a
general-purpose ERP that knows nothing about rights windows. `162-G5`.

## Pass 163 (2026-12-26) — the DAM question, re-asked with a working probe

`162-G5` recorded that **there is no Odoo for broadcast**: no open source, permissively licensed
platform combining ERP, CRM and MAM for media. That stands. This pass re-asked the narrower question —
**is there a permissive DAM at all?** — with a probe whose zeros are now trustworthy, because the same
20-spelling instrument found licence files for 35 % of this KB's `UNKNOWN` stratum and returned a clean
zero for an invented repository.

| platform | repo | licence (badge + bytes READ 2026-12-26) | ★ | the honest verdict |
|---|---|---|---|---|
| **Serpent** | [dolag233/Serpent](https://github.com/dolag233/Serpent) | **MIT** — badge `MIT`; `LICENSE` **1,077 B**, grant verb present | 840 | 🟢 **Permissive, and genuinely a DAM** — cross-platform digital-asset and media management. 🔴 **It is not a MAM**: no rights windows, no avails, no proxy/transcode ladder, no EDL. It manages *assets*, not *entitlements*. |
| **ComfyUI** | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | **GPL-3.0** | 153,111 | 🔴 **Slug corrected this pass** — this row carried `comfyanonymous/ComfyUI`, a stale owner (`147-R3`). The licence was always right. |
| **Meilisearch** | [meilisearch/meilisearch](https://github.com/meilisearch/meilisearch) | 🔴 **`MIT AND OpenLDAP AND BUSL-1.1`** — SPDX read from `LICENSE`, 468 B | 60,326 | 🔴 **Licence cell corrected this pass.** It had **wrongly stated** a single permissive licence. Part of the work is **BUSL-1.1 Enterprise Edition**, and the **OpenLDAP** component (the LMDB/`heed` connector) is named in no other row of this KB. |

### 📌 What this means for an engagement, unchanged in shape and sharper in detail

The integration **is** the engagement, and pass 163 can now put a number on the demand side of it:
**60 % of Brazilian firms that use AI hired an external supplier to develop or adapt the solution**
(Cetic.br, *TIC Empresas 2025*, firms with 10+ employed, via mirror — `163-G2`). That is the only
figure in this KB denominated in **engagements** rather than in adoption, and it comes from the region
this KB had been placing last.

So the stack remains: a **copyleft MAM deployed unmodified** and integrated over its API, a
**permissive agent layer** sold beside it, a **general-purpose ERP that knows nothing about rights
windows** — and now a **permissive DAM (Serpent) for the asset tier**, with the explicit warning that a
DAM is not a MAM and the rights model is still the gap nobody has filled. `163-G4`.

---

## Pass 164 (2026-12-26) — the ERP question asked directly, and answered with a gap

This pass ran the vertical probe as prescribed (`open source platform media ERP CRM MIT Apache`) and
the honest result is a **gap, stated as a gap**:

🔴 **`164-G3` — there is no media-specific ERP or CRM under MIT or Apache-2.0.** Not "none found in
the top results": the search returned **only general-purpose business systems**, plus aggregator
directory pages. The M&E equivalent of Odoo-for-ERP or OpenMRS-for-healthcare **does not exist as a
permissive project**, and this KB has now looked for it across multiple passes. Everything media-shaped
in the platform tier is either copyleft (the MAM layer) or proprietary.

### What the probe did return, with licences read rather than listed

| platform | repo | licence (bytes, `wc -c`) | ★ / forks | pushed | verdict for a studio |
|---|---|---|---|---|---|
| **Open Mercato** | [open-mercato/open-mercato](https://github.com/open-mercato/open-mercato) | ✅ **MIT**, `LICENSE` **1,088 B** | 2,066 / 538 | **2026-12-26** | 🥇 **The find of this pass's vertical probe.** MIT business-app framework — CRM, quote automation, cost tracking. *Not* media-aware, which is the point: it is the permissive substrate a rights/windows model could be built **on top of** rather than beside. |
| **Dolibarr** | [Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr) | 🔴 **GPL-3.0**, `COPYING` **35,151 B** | 8,015 / 3,689 | **2026-12-26** | Mature ERP/CRM. **An aggregator listing published it as "Apache License 2.0" — it is not.** Deploy unmodified and integrate over its API; vendoring it makes your product copyleft. |
| **Odoo** | — | community edition **LGPL-3.0**, enterprise proprietary | — | — | Carried from earlier passes. The aggregator that surfaced it **declined to state a licence at all**, which for a dual-edition product is the one field that matters. |
| **Epesi BIM** | — | listed **MIT** by a directory; **not verified by bytes this pass** | — | — | ⚠️ **Listed, not measured.** Treated as a lead, not a row. |
| **Flectra** | — | **GPL-3.0** | — | — | Copyleft; same shape as Dolibarr. |

📌 **Two of the five licence facts in that table came from aggregator pages and one of them was
wrong.** The rule this KB keeps paying for: *a directory listing is a lead; only bytes are a licence.*

### The rights model is still the gap, and this pass can name what would close it

`163-G4` recorded that **a DAM is not a MAM and the rights model is the gap nobody has filled.** Pass
164 adds the missing half of that sentence: **there is now a permissive, actively-pushed business-app
framework (Open Mercato, MIT, pushed the day of this pass) that knows nothing about rights windows** —
so the gap is no longer "no substrate exists", it is "nobody has written the rights-window domain
model on top of a substrate that would accept it." That is a buildable thing, and it is the only item
in this file that is **both permissive and unclaimed**.

### A warning that belongs in the platform tier, not the agent tier

[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video) (**MIT**, 1,101 B, 6,605★,
pushed 2026-12-26) reproduces *"the visual styles of 100+ viral YouTube 3D & animation channels."* It
is permissive and it is the **cheapest likeness-and-provenance test case this KB has**: a studio that
wires it into a client pipeline inherits, in one step, the EU AI Act Art. 50 disclosure surface, New
York's synthetic-performer duty, Mexico's separate written performer agreement, and — from this pass —
**Brazil's Decree 12,880/2026** where the output reaches minors. 📌 **The licence is permissive; the
obligation attached to the output is not.** See `intel/market.md`, pass 164.

### Platform-tier rows carrying a repaired licence cell this pass

`meilisearch/meilisearch` is used in this file's search tier and was already correct here
(**`MIT AND OpenLDAP AND BUSL-1.1`**, SPDX read from `LICENSE`, 468 B). **The defective cell was in
`repos/trending.md:9074`, not here** — which is precisely `164-R2`: pass 163 repaired the rows it
found and the repo stayed wrong elsewhere. Repaired this pass.

---

## Pass 165 (2026-12-26) — the platform tier is copyleft, four for four, and the engagement shape follows from that

Every self-hosted media platform this pass could verify by bytes is copyleft. This is not a sample —
it is every platform the search surfaced that is alive and has a readable licence file.

| platform | repo | licence (bytes, title read) | ★ / forks | pushed | what it actually runs | how a studio may use it |
|---|---|---|---|---|---|---|
| **Nebula** | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 🔴 **GPL-3.0**, `LICENSE` **35,141 B** | 333 / 37 | 2026-12-18 | MAM, watchfolder ingest, ffmpeg proxy transcode, **linear playout scheduling**, HLS out via Conti, React UI | **Deploy unmodified.** The closest open equivalent to a commercial MAM+playout stack. |
| **MediaCMS** | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | 🔴 **AGPL-3.0**, `LICENSE.txt` **33,902 B** | 5,220 / 992 | 2026-12-24 | Video/audio/image/PDF CMS with publishing workflow | **Deploy + integrate over API.** AGPL §13 reaches network users — the normal consumption mode. |
| **LibreTime** | [libretime/libretime](https://github.com/libretime/libretime) | 🔴 **AGPL-3.0**, `LICENSE` **34,523 B** | 946 / 254 | 2026-12-25 | Radio scheduling, automation, live/pre-recorded playout | **Deploy unmodified.** Pairs with the radio obligations in `intel/market.md`. |
| **AzuraCast** | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | 🔴 **AGPL-3.0**, `LICENSE.md` **34,283 B** | 4,158 / 771 | 2026-12-25 | Turnkey web-radio suite incl. installer tooling | **Deploy unmodified.** The lowest-friction station-in-a-box here. |

📌 **The decision this table makes for an engagement.** There is **no permissive MAM, CMS or playout
platform in M&E** — the Odoo/OpenMRS/Moodle position is occupied here by **four copyleft systems**. So
the studio pattern in this vertical is *not* "fork a platform and brand it". It is:

1. **Deploy the platform unmodified**, as a service the client operates.
2. **Build the agentic layer as a separate, permissively licensed process** that talks to it over
   HTTP/API — the sixteen MIT/Apache agents in `agents/top.md` are all suitable, and none of them has
   to be linked into the platform.
3. **Keep the boundary auditable**, because AGPL-3.0 §13 turns "we modified it a little" into a
   source-disclosure duty toward every network user.

**The one platform-tier repo that is permissive is not a platform.**
[b-editor/beutl](https://github.com/b-editor/beutl) (**MIT**, 1,068 B, 1,265★) is a compositing
*application* a studio may genuinely vendor and rebrand — notable precisely because every comparable
editor at its level is GPL or proprietary.

### 🔴 The trap tier — popular, listed, and unusable commercially

| repo | ★ | badge | the file |
|---|---|---|---|
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | **91,157** | `AGPL-3.0` | **AGPL-3.0**, 34,523 B — *GNU AFFERO GENERAL PUBLIC LICENSE Version 3* |
| [GML-MMGroup/AdCraft](https://github.com/GML-MMGroup/AdCraft) | 1,094 | ⚠️ `NOASSERTION` | ⛔ ***PERSONAL AND NON-COMMERCIAL LICENSE Version 1.0, 2026*** — 6,463 B, bespoke |
| [charmbracelet/crush](https://github.com/charmbracelet/crush) | 29,872 | ⚠️ `NOASSERTION` | 🕐 **FSL-1.1-MIT** — 5,318 B; every use but a *Competing Use*, **converts to MIT on a schedule in the file** |

**All three are cases where the badge does not answer and only reading the file does** — two
`NOASSERTION`s and one where the badge is right but the star count invites a studio to skip the check.
`164-R7` and `161`'s finding that the expensive arm earns its keep exactly where the badge abstains.


## Pass 166 (2026-12-26) — the LOCALISATION platform layer: **the one M&E task a regulator has outlawed automating is the task with the healthiest permissive code**

The platform tier of this plane splits cleanly in two, and the split is by **licence model**, not by
capability.

| Platform | Repo | Licence (file, read 2026-12-26) | Stars | Last push | Shape |
|---|---|---|---|---|---|
| **Subtitle Edit** | [SubtitleEdit/subtitleedit](https://github.com/SubtitleEdit/subtitleedit) | **MIT** — `LICENSE` **1,071 B** | **15,466** | 2026-12-26 | 🥇 **The one genuinely permissive PLATFORM on this plane.** Desktop subtitle authoring, 200+ formats, OCR, waveform sync. Customisable and redistributable without conditions |
| **AYON** (server + web) | [ynput/ayon-backend](https://github.com/ynput/ayon-backend) · [ynput/ayon-frontend](https://github.com/ynput/ayon-frontend) | ⚠️ **FSL-1.1-ALv2** — **3,744 B** each; *Competing Use* barred, converts to **Apache-2.0** on the schedule in the file | 40 / 31 | 2026-11-25 | Production-tracking platform. **Source-available today**, permissive later. Deploy it; do not resell it as a service |
| **Texterify** | [txty-io/texterify](https://github.com/txty-io/texterify) | ⚠️ **BUSL-1.1** — **4,044 B**, *Additional Use Grant: **None*** | 203 | — | Localisation-string management. **The strictest grant in this table**: no additional use at all before the Change Date |
| **VideoLingo** | [Huanshere/VideoLingo](https://github.com/Huanshere/VideoLingo) | **Apache-2.0** — **11,357 B** canonical | **19,832** | 2026-12-26 | Not a platform but the most complete **pipeline** — cut, translate, align, dub. The practical base layer |

📌 **This is the first M&E plane in this KB whose platform tier is NOT uniformly copyleft.** Pass 165
measured the self-hosted media platforms at **four of four copyleft, three of four AGPL-3.0**, and
concluded there is *"no Odoo of media"*. On the localisation plane that conclusion does not hold:
**Subtitle Edit is MIT and is the reference implementation.** The constraint here is not copyleft —
it is **time-conversion** (`FSL`, `BUSL`), which is a *commercial* constraint on **reselling**, not a
*technical* constraint on **linking**. **For a client that deploys rather than resells, AYON is
usable today; for a client building a hosted localisation service, it is not.** That distinction has
to be made per engagement and cannot be read off an SPDX badge — all three non-MIT rows above carry
a badge of `NOASSERTION` or nothing at all.

🥇🥇🥇 **The regulatory inversion, and it is the headline of this plane.** **Mexico's Federal Law on
Cinema and the Audiovisual** (published **2026-05-22**) carries an **Article 29 barring AI-generated
dubbing** of foreign films and audiovisual works translated into Spanish or Mexico's national
languages, and the May 2026 Federal Labour Law reform extends protection explicitly to **dubbing
actors, voice-over artists and narrators**. **So the single M&E task with the healthiest permissive
open-source population this KB has measured — ~50 % permissive at a star floor of 10, 104 permissive
repos above 100★ — is the one task a LATAM regulator has moved to prohibit outright for an entire
content category.** Capability and permission are not only misaligned on this plane; they are
**inverted**. Elsewhere in M&E the duty exists and the permissive code does not (`165-G1` as pass 165
read it). Here the code exists in abundance and the **permission** does not.

**Engagement consequence.** For a Mexican theatrical or VOD release, the deliverable built on this
stack is **not** an AI dubbing pipeline. It is (a) **subtitling**, which Article 29 does not reach,
and (b) a **provenance record proving the dub was human-performed** — which is a rights-ledger
artefact, not a frame property (`Pattern 485`, LATAM limb). The same repos serve both; the output
that may legally ship is different.

## Pass 167 (2026-12-26) — the OWNERSHIP plane: **the platforms are placeable, the agents are not, and one statute tells you which half of a localisation platform you may ship**

**The vertical question this pass answers.** Pass 165 established there is **no Odoo of media** — every
self-hosted media platform verified was copyleft, four of four. This pass adds *where the platform
layer comes from* — and must immediately qualify the obvious explanation, **because this pass measured
it and it is false**.

The platform rows this KB has verified over 167 passes read as placeable by name (KDE in Germany,
Eyevinn in Sweden, Bitmovin in Austria) while **62.7 % of permissive AGENT owners cannot be placed at
all**. 🔴 **The tempting account — "institutions declare a home, individuals do not" — is REFUTED
inside the agent layer**: placement rate is **38.7 % for `Organization` owners (29/75)** against
**36.9 % for `User` owners (90/244)**, a gap of **1.8 points**, where `167-P4` predicted more than 20.
🥇 **Unplaceability is flat across owner type, so it is a property of the PLANE and not of individual
authorship.** The platform-versus-agent contrast is therefore **an observation this pass has not
measured** — the platform owners were never run through the oracle — and it is carried as
**nomination 2 for pass 168**, not as a finding.

### The DAM/MAM layer, re-checked — and a licence warning this KB should carry

The 2026 DAM round-ups name **ResourceSpace**, **Pimcore**, **Nuxeo**, **Phraseanet** and **TACTIC** as
"open source digital asset management". 🔴 **Treat "open source" in that sentence as unverified.** The
one licence fact the round-ups themselves surface is a **withdrawal**: **Pimcore's Community Edition
moved to POCL**, a vendor licence, not an OSI-permissive grant — so a platform this KB might have
reached for as a DAM substrate **is no longer safe to assume**. None of the five was file-verified this
pass and none is added as a row; they are listed here as **candidates with an explicit licence gap**
rather than catalogued as verified platforms. `167-G3`.

### Reading a platform's licence when it ships a `LICENSES/` directory

🥇🥇🥇 **The practical rule from `167-R7`, written where an integrator will hit it.** Two of the most
deployable media applications in this KB ship **both** a copyleft grant **and** a REUSE
`LICENSES/MIT.txt`:

| Platform | Operative grant (file-verified) | Also ships | What the second file is |
|---|---|---|---|
| [KDE/kdenlive](https://github.com/KDE/kdenlive) | **GPL-3.0**, `COPYING`, **34,670 B** | `LICENSES/MIT.txt`, 1,078 B | a **reference copy** for MIT-licensed files inside the tree, bound per-file by SPDX headers |
| [KDE/krita](https://github.com/KDE/krita) | **GPL-3.0**, `COPYING`, **35,147 B** | `LICENSES/MIT.txt`, 1,108 B | an **unfilled template** — *"Copyright (c) `<year>` `<copyright holders>`"* |
| [KhronosGroup/OpenXR-SDK](https://github.com/KhronosGroup/OpenXR-SDK) | **Apache-2.0**, `LICENSE`, **11,358 B** | `LICENSES/MIT.txt`, 1,108 B | same |

**The integrator's rule:** in a REUSE-compliant repository the **repository** grant is in `COPYING` or
`LICENSE`; `LICENSES/` is the **shelf of texts referenced by SPDX headers on individual files**.
🔴 **Reading the shelf as the grant turns a GPL-3.0 editor into an MIT one on paper and into a licence
breach in production.**

### The Mexican stack: the statute itself splits the platform in two

🥇🥇🥇 **The most actionable vertical finding of the pass, read verbatim from the statute** (two
independent mirrors, `intel/market.md`). The Ley Federal de Cine y el Audiovisual (**DOF 2026-05-22**)
does **two opposite things to the same platform**:

| Platform capability | Statute's treatment | Buildable with AI in Mexico? |
|---|---|---|
| **Dubbing** of foreign works into **any national language** (Spanish **and** the 68 indigenous languages) | Art. 29: *must* be performed by *personas trabajadoras artistas intérpretes o ejecutantes* | 🔴 **No.** The requirement is **who performs**, so no model satisfies it |
| **Subtitling** / `copiado` | a **separate act**, named separately in the incentive article | ✅ **Yes** — Art. 29 does not reach it |
| **Audiodescription + adapted subtitling for deaf/blind audiences** | expressly may be delivered *"a través de **herramientas tecnológicas** que permitan el acceso efectivo"* | ✅🥇 **Yes, expressly permitted by name** |
| **Indigenous-language dubbing** | **incentivised** by the same law (*"Realicen copiado, subtitulaje o doblaje a lenguas indígenas"*) **and** restricted by Art. 29 to human performers | 🔴 **Funded for humans, forbidden for machines** |

🥇 **So the compliant Mexican deployment is not a smaller dubbing platform — it is an ACCESSIBILITY
platform.** The same permissive cores (`WhisperLiveKit`, `PaddleSpeech`, `ffsubsync`, `SubtitleEdit`)
serve both; only the **output path** that may lawfully ship is different. Wire it as `Pattern 489`.

🔴 **`167-G2` — the Reglamento was not reached.** Article 29's neighbours defer to *"los términos que
establezca el Reglamento"*, and the law empowers an authority to *"**Autorizar** el doblaje en los
términos y casos previstos por esta Ley, su Reglamento y la normativa aplicable"*. **There is a state
authorisation route for dubbing and this pass cannot say what it requires** — which means the "no" in
the first row above may have a documented exception this KB has not read.

## Pass 168 (2026-12-26) — the PLATFORM-OWNERSHIP plane: **this file's own prose was the nomination, and measuring it refuted it — the platform layer is 72 % institutional and no more placeable than the agent layer**

🔴 **The claim under test was written in this file.** Pass 167 observed here that institutional
platforms *declare a home* (KDE/Germany, Eyevinn/Sweden) while **62.7 %** of permissive agent owners
could not be placed, and nominated the contrast for measurement because it *"is asserted in prose and
has never been counted"* — which is `166-R2`, a rule stated and not enforced. **It has now been
counted, over every repo-bearing row of this file, and the contrast is not there.**

| | agent layer (pass 167) | **platform layer (this file, this pass)** | nomination predicted |
|---|---|---|---|
| population | 319 owners | **746 owners** | — |
| placed | 119 (37.3 %) | **269 (36.1 %)** | — |
| **UNPLACED-BY-PROBE** | **200 (62.7 %)** | **477 (63.9 %)** | 🔴 **below 35 %** |

🥇🥇🥇 **`168-P1` HITS and the nomination's own falsifier fires by 28.9 points.** The nomination asked
for a share *"at least 28 points better"* than 62.7 %; the platform layer is **1.2 points worse**. **A
population statistic cannot inherit a claim made about an exemplar** — KDE and Eyevinn do declare a
home, and they are 2 of 746.

🔴 **My own rescue of the prose fails too.** I predicted (`168-P2`) that the asymmetry was real but
*scoped* to institutions, so that `type:org` owners would place above 50 %. Measured: **196 of 537 =
36.5 %**, against `type:user` **73 of 208 = 35.1 %** — a **1.4-point** split, reproducing pass 167's
**1.8 points** on a population **2.34× larger** and **structurally opposite**. `168-P3` is **refuted
decisively**, and the falsifier I wrote for it is the finding: **unplaceability is flat across owner
type on BOTH layers, so it is a property of GitHub, not of either plane.**

### 🥇🥇🥇 The asymmetry that IS there, on the axis nobody nominated

| layer | population | Organization | User | **Organization share** |
|---|---|---|---|---|
| Agent (pass 167) | 319 | 75 | 244 | **23.5 %** |
| **Platform (this file)** | 746 | **537** | 208 | **72.0 %** |

**A 48.5-point inversion in *who owns the code*, measured by a logically exhaustive partition rather
than a test oracle.** The platform layer is institutional; the agent layer is individually authored.
🥇 **This file's instinct was right and its variable was wrong** — the two layers differ enormously in
*constitution* and not at all in *disclosure*. **The procurement consequence is the opposite of what
"unplaceable" suggests:** a platform dependency is overwhelmingly likely to have an organisation
behind it (a foundation, a company, a public broadcaster) even when that organisation does not say
where it sits, and an organisation is who you can raise a licensing question with.

### The platform tier by licence, hardened this pass

| Platform | Repo | Licence (file-read, 2026-12-26) | Bytes | ★ | Owner | What you start from |
|---|---|---|---|---|---|---|
| MediaCMS | [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | **AGPL-3.0** | 33,902 | 5,220 | Org, UNPLACED-BY-PROBE | Video portal, channels, transcoding, DAM-lite |
| Nebula | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** | 35,141 | 333 | Org, EMEA (Czechia) | Broadcast MAM + playout automation, watchfolder ingest, proxy transcode |
| Ant Media Server | [ant-media/Ant-Media-Server](https://github.com/ant-media/Ant-Media-Server) | ⚠️ not determinable | — | 4,752 | Org, North America (US) | Sub-second WebRTC/LL-HLS delivery |
| Pimcore | [pimcore/pimcore](https://github.com/pimcore/pimcore) | ⚠️ not determinable | — | 3,903 | Org, EMEA (Austria) | DAM + PIM + headless CMS |
| Owncast | [owncast/owncast](https://github.com/owncast/owncast) | MIT | 1,073 | 11,782 | Org, North America (US) | Self-hosted live streaming, chat, federation |
| SRS | [ossrs/srs](https://github.com/ossrs/srs) | MIT | 1,086 | 29,542 | Org, North America (Canada) | RTMP/SRT/WebRTC origin and edge |
| Tero Subtitler | [URUWorks/TeroSubtitler](https://github.com/URUWorks/TeroSubtitler) | **MPL-2.0** | 16,725 | 476 | **User, LATAM (Uruguay)** | Subtitle authoring, timing, QC, translation |

🔴 **The standing procurement fact survives a further pass, and this pass tested the hardest case for
it.** A 2026 search for an MIT- or Apache-licensed **broadcast MAM** returned Nebula as the closest
fit with its licence unstated; read from the file it is **GPL-3.0**. **M&E still has no permissively
licensed turnkey platform comparable to Odoo.** The permissive tier remains narrow infrastructure
(`srs`, `owncast`) and the turnkey tier remains copyleft or source-available.

⚠️ **Two cells say "not determinable" and mean it precisely.** For `ant-media` and `pimcore` a
**35-path** file probe (7 spellings × 5 branches) found nothing **and** the GitHub badge independently
returns **`NOASSERTION`**. Per `164-R7` that is **not** a claim of non-permissiveness; it is a claim
that no licence sits at a standard path, which is what a procurement reviewer actually needs to know
before they ask the vendor. A secondary source names **POCL** for Pimcore's Community Edition; it is
recorded here as a lead, not as the licence, because no file was read.

### 🥇🥇 Tero Subtitler is the row this pass would not have found any other way

**It is the only LATAM-placeable owner in 746**, and of all the things a Uruguayan project could be,
it is a **subtitling** tool. Pass 167 read Mexico's Article 29 verbatim and confirmed it reaches
**`doblaje` only** — the incentive article treats *"copiado, **subtitulaje** o doblaje"* as three
separate acts. 🥇🥇🥇 **So the single placeable LATAM owner on this plane builds precisely the limb of
localisation that the region's strictest statute leaves lawful**, and it does so under **MPL-2.0**, a
file-level copyleft that permits proprietary combination — the one copyleft family on this page that
a studio can build a product around without relicensing it.

🔴 **And it is `type:user`, not an organisation**, which cuts against the composition finding above and
is reported rather than smoothed: the region's one placeable platform owner is an individual-account
project with 476★, not an institution.

---

## Pass 169 (2026-12-26) — the platform layer re-measured, and the one agentic platform big enough to matter is AGPL-3.0

Three turnkey platforms were re-measured from source this pass (existence by `git ls-remote`,
metadata by `search/repositories`, licence by reading the file where the badge was absent or
`NOASSERTION`), plus one new entrant.

| Platform | Repo | Licence | ★ | Last push | What it is |
|---|---|---|---|---|---|
| **OpenMontage** | [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 🔴 **AGPL-3.0** | 91,194 | 2026-12-24 | Agentic video production system — script→shotlist→assembly, localisation pipeline with subtitles and dubbing. **The largest project in this file by stars.** |
| **Nebula** | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 🔴 **GPL-3.0** | 333 | 2026-12-18 | Broadcast automation + MAM for TV, radio and VOD: watchfolder ingest, proxy transcoding, playout. Has run 24/7 multichannel services. |
| **OpenBroadcaster** | [openbroadcaster/observer](https://github.com/openbroadcaster/observer) | 🔴 **AGPL-3.0** | 188 | 2026-12-07 | Self-hosted MAM + playout + streaming automation for LPFM/IPTV, with a documented API and revocable media keys. |
| **OpenEdit** *(new)* | [veedstudio/open-edit](https://github.com/veedstudio/open-edit) | ✅ **Apache-2.0** (11,342 B read) | 1,896 | 2026-12-14 | VEED's agent-driven editing **pipeline**: transcription and captions built in. |

### The read for a studio engagement

🥇 **The copyleft finding this file has carried since pass 1 survives a fifth consecutive
re-measurement, and this pass puts a number on how much it costs.** The one agentic video platform
with real gravity — 91,194★, pushed two days before this pass — is **AGPL-3.0**, which is the
copyleft family that reaches a **network** service. A studio that extends OpenMontage and exposes it
to a client's users is in scope for source provision, which is a different conversation from
GPL-3.0's distribution trigger that Nebula carries.

✅ **`veedstudio/open-edit` is the only permissive entrant, and it is permissive because it is a
PIPELINE rather than a platform** — which is the same shape this KB has measured at the foundations
layer for 169 passes. **Permissive means fewer batteries included.** OpenEdit gives transcription and
captions under Apache-2.0; it does not give scheduling, rights windows, playout or an asset
catalogue, which is exactly what Nebula and OpenBroadcaster give under copyleft.

⚠️ **One vendor claim about OpenEdit is NOT confirmed and must be settled before it is a
dependency:** a VEED support page states the **renderer binaries are closed source under PolyForm
Shield 1.0.0**. The token `polyform` appears **0 times** across the repository's `README.md`
(46,411 B), `NOTICE` (1,083 B) and `LICENSE` (11,342 B). **If the split is real, the Apache-2.0 grant
covers the orchestration and not the thing that renders the frames** — which would make this a
pipeline you can fork and a renderer you must license. **Settle it with the vendor in writing.**

🔴 **And two of this file's own neighbours are mis-audited by this KB's gate, in the KB's favour.**
`Opencast/opencast` (**ECL-2.0**) and `maxprograms-com/Swordfish` / `OpenXLIFF` (**EPL-1.0**) are
each called `Apache-2.0` by the licence oracle, from the byte span alone, while **the rows published
on this page are correct**. See `repos/foundations.md` for the measurement. **ECL-2.0 and EPL-1.0 are
both permissive-enough to build on, but neither is Apache-2.0, and a procurement reviewer who checks
the oracle rather than the page will be told the wrong name for the licence they are signing off.**

## Pass 170 (2026-12-26) — the platform layer re-verified by file, and the one row where "non-commercial" was being published as "permissive"

| platform | licence (file-verified) | ★ | last push | what it is, and the constraint that actually binds |
|---|---|---|---|---|
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | ⛔ **AGPL-3.0** — `LICENSE.txt` **33,902 B**, Affero string present | 5,220 | 2026-12-24 | The most prominent self-hosted video/media CMS (video, audio, image, PDF; REST API). **Three directories gave three different licences** for it this pass — AGPL-3.0, GPL-3.0, GPL-2.0 — and only the first is right. AGPL reaches a hosted deployment |
| [LycheeOrg/Lychee](https://github.com/LycheeOrg/Lychee) | **MIT** — `LICENSE` 1,118 B, grant verb present | 4,347 | 2026-12-26 | Self-hosted photo management. Genuinely permissive and genuinely current, but it is a **gallery, not a MAM** — no ingest, no proxy generation, no rights metadata |
| [0xsline/OpenChatCut](https://github.com/0xsline/OpenChatCut) | ⛔ **AGPL-3.0** — `LICENSE` **34,523 B** | 3,817 | 2026-12-25 | Agent-native local-first multitrack editor. The **largest agentic editing platform with a real timeline**, and copyleft all the way through |
| [Opencast/opencast](https://github.com/Opencast/opencast) | **ECL-2.0** — `LICENSE` 11,340 B, title read, **not** inferred from bytes | 512 | 2026-11-20 | Lecture/event capture and automated publishing. Apache-derived and permissive — **re-confirmed this pass against an oracle that called it Apache-2.0 by length** |

### 🔴 The correction this layer most needed

[ebu/ebucore](https://github.com/ebu/ebucore) — the EBU's descriptive/technical metadata spec
(Tech 3293), still in active use — is governed by **CC BY-NC-SA 3.0**, stated in a `LICENSE.md` of
**386 B**. This KB's row has said so, with the byte count, for several passes. **This pass's oracle
classified it as `CC0`** — a *permissive* family — because `FAM`'s pattern was
`cc0|creative commons` and matched the words *"Creative Commons"* in a **CC BY-NonCommercial-ShareAlike**
notice.

⚠️ **For this layer that is the worst possible failure mode.** *NonCommercial* is the one word that
decides whether a vertical asset can enter a client engagement at all, and the family reader
deleted it. `170-R3` removes Creative Commons from the permissive set entirely and gives CC-BY-NC a
set of its own — **neither permissive nor copyleft, but stricter than both for a studio** — and
`170-R6` makes the gate **abstain** on all 76 Creative-Commons-bearing rows rather than guess a
variant the title line cannot carry.

**The standing finding of this layer is unchanged and now re-measured from files rather than
badges: the self-hosted media platform layer is copyleft.** Of the four platforms verified by file
this pass, **two are AGPL-3.0, one is ECL-2.0 and one is MIT — and the MIT one is a photo gallery.**
Permissive at the pipeline, copyleft at the platform, an eighth consecutive pass.

### The gap, restated with the Korean statute in hand

There is still **no open broadcast MAM**, and this pass adds a reason to want one: a compliant
Korean deployment needs a **disclosure surface** at the point of publication — ¶② marking for every
generative output, ¶③ clear notice for realistic synthetic sound/image/video, and the ¶③ artistic
branch for anything that is part of a creative work. That is a **publishing-layer** obligation, and
the publishing layer in open source is AGPL-3.0. **A studio that wants to ship a disclosure surface
on a permissive base has nothing to start from** — which is the strongest commercial reading this
KB has produced for the MAM gap in 170 passes.

## Pass 171 (2026-12-26) — the AS-OF plane: the Korean exemption relocates where a platform must sit

> **Read the as-of note at the top of this file first** — it was corrected this pass.

Pass 170 closed this file with the strongest commercial reading it had produced for the MAM gap:
a compliant Korean deployment needs a **disclosure surface at the point of publication**, the
publishing layer in open source is AGPL-3.0, and so *"a studio that wants to ship a disclosure surface
on a permissive base has nothing to start from."*

🔴 **The Enforcement Decree halves that problem, and the half it removes is the expensive one.**
제23조 ¶④(2) disapplies the transparency duty where the AI is used **only for the operator's internal
business purposes** (`인공지능사업자의 내부 업무 용도로만 사용되는 경우`). So:

| where the pipeline sits | Korean transparency duty | what the platform layer has to do |
|---|---|---|
| **Internal only** — previz, rough cuts, internal localisation, archive triage, QC | 🟢 **exempt under ¶④(2)** | **nothing.** Any licence works, copyleft included, because nothing is distributed or offered to third parties |
| **External provision** — anything published, hosted or supplied to a third party | 🔴 full duty: ¶① advance notice, ¶② marking, ¶③ clear notice | needs a disclosure surface at the publishing layer |

**The AGPL problem was never the duty; it was the deployment shape.** An internal studio pipeline on
an AGPL-3.0 platform triggers neither the Korean duty nor the AGPL network clause, because neither
reaches work that is not offered to third parties. **The two constraints have the same trigger**, and
a studio that keeps generative work internal is clear of both at once. That is a genuinely new and
usable boundary, and it comes from a text that was in force for eleven months before this KB read it.

### What the platform layer still does not have

The gap narrows but does not close. For **external** provision the obligation is unchanged, and this
pass re-verified the shape of the layer underneath it on the 50 most-cited repositories:

| platform | licence, re-read from the file 2026-12-26 | bytes | hostable as a product? |
|---|---|---|---|
| [mediacms-io/mediacms](https://github.com/mediacms-io/mediacms) | **AGPL-3.0** | 33,902 | 🔴 network clause reaches a hosted service |
| [superdesk/superdesk](https://github.com/superdesk/superdesk) | **AGPL-3.0** | 34,520 | 🔴 |
| [libretime/libretime](https://github.com/libretime/libretime) | **AGPL-3.0** | 34,523 | 🔴 |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | **AGPL-3.0** | 34,523 | 🔴 |
| [xixihhhh/clipforge](https://github.com/xixihhhh/clipforge) | **AGPL-3.0** | 34,523 | 🔴 and its `NOTICE` restates the clause in Chinese |
| [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | **GPL-2.0** | 18,014 | ⚠️ |
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** | 35,141 | ⚠️ |
| [matomo-org/matomo](https://github.com/matomo-org/matomo) | **GPL-3.0** | 35,146 | ⚠️ |
| [CasparCG/server](https://github.com/CasparCG/server) | **GPL-3.0** | 35,147 | ⚠️ the broadcast playout standard, and copyleft |
| [directus/directus](https://github.com/directus/directus) | **Monospace SCL 1.0** | 4,481 | 🔴 **Competing Use prohibited** — not a base |
| [hypit-ai/hypit](https://github.com/hypit-ai/hypit) | **modified Apache-2.0** | 3,299 | 🔴 multi-tenant operation and commercial redistribution both carved out |
| [TryGhost/Ghost](https://github.com/TryGhost/Ghost) | **MIT** | 1,065 | 🟢 and it is a blog CMS |
| [owncast/owncast](https://github.com/owncast/owncast) | **MIT** | 1,073 | 🟢 narrow: live streaming only |
| [ossrs/srs](https://github.com/ossrs/srs) | **MIT** | 1,086 | 🟢 narrow: a media server |

**Ninth consecutive pass: permissive at the pipeline, copyleft or source-available at the platform.**
Of fourteen platforms re-read from the file this pass, **three are permissive and all three are
narrow** — a blog CMS, a live-stream server and a media server. Nothing in the permissive column is a
publishing platform with a disclosure surface.

⚠️ **Two source-available licences, two different traps, and they are not interchangeable.** Directus
forbids **Competing Use** — making the software available to a party that competes with Monospace's
own commercial offering of it. Hypit forbids **multi-tenant operation** and **commercial
redistribution** while expressly permitting internal enterprise use and single-organisation render
backends. A studio can run Hypit for one client's own system and cannot run it as a service for many;
the Directus line is drawn at competition, not at tenancy. **Neither is readable from an SPDX
identifier, because neither has one.**

## Pass 172 (2026-12-26) — the UNTERMINATED-CLAIM plane: **the platform layer's licence traps are not mis-labelled, they are mis-BRANCHED — and the newest 11.7k★ entrant is source-available with Apache-2.0 in its grant sentence**

<!-- as-of-scope: BEGIN pass 172. Every row in this section was verified on 2026-12-26.
     This claim ENDS at the next '## ' heading and speaks for NO row written after it (172-P2). -->

| Platform | Repo | Licence — file-verified this pass | ★ | Verified | Region | What a studio may and may not ship |
|---|---|---|---|---|---|---|
| Pimcore (DAM / PIM / MDM / DXP) | [pimcore/pimcore](https://github.com/pimcore/pimcore) | 🔴 **POCL** — `LICENSE.md` **24,927 B** on branch **`2026.x`**; `composer.json` says `"license": "proprietary"` | 3,891 | 2026-12-26 | EMEA (Salzburg, Austria) | **Source-available, not open source.** This KB said so first; this pass confirms it on the correct branch and adds the manifest key as a second witness. Deliverable: integration and customisation **under a Pimcore commercial agreement**, never a redistributed fork. |
| ResourceSpace (DAM) | [resourcespace/resourcespace](https://github.com/resourcespace/resourcespace) | ⚠️ **BSD-3-Clause + a fourth trademark clause** — `documentation/licenses/resourcespace.txt` **1,982 B**; root `license.txt` is a **76 B pointer** | 96 | 2026-12-26 | EMEA (Montala Ltd, UK; © jointly with Oxfam GB and WWF International) | **Permissive on the code, restrictive on the NAME.** White-label delivery is fine. "ResourceSpace for ⟨client⟩" needs Montala's written permission; the licence offers **"Powered by ResourceSpace"** as the sanctioned phrase. |
| Bento4 (packaging / DRM toolchain) | [axiomatic-systems/Bento4](https://github.com/axiomatic-systems/Bento4) | 🔴 **GPL-2.0-or-later OR paid commercial** — `Documents/LICENSE.txt` **18,693 B** | 2,541 | 2026-12-26 | UNPLACED-BY-PROBE | Unchanged and re-confirmed byte-exact. Use the **tools** as tools; do **not** link the library into proprietary code without the commercial licence. |
| Popost (link→editable generative project) | [PopostAI/popost](https://github.com/PopostAI/popost) | 🔴 **Bespoke "Popost License"** — `LICENSE` **3,132 B**; Apache-2.0 **plus overriding additional terms** | 11,695 | 2026-12-26 | EMEA (CLIPCAT AI LTD) | **Internal tooling and single-organization deployments only.** §2a withholds hosted/managed/SaaS and any install where two or more outside parties hold a workspace, **paid or not**; §2b withholds supply for commercial gain; §1 makes forks non-commercial. |
| OpenAssetIO (asset-manager interop) | [OpenAssetIO/OpenAssetIO](https://github.com/OpenAssetIO/OpenAssetIO) | ✅ **Apache-2.0** — `LICENSE` **10,173 B** | 355 | 2026-12-26 | UNPLACED-BY-PROBE | Safe to build on and to redistribute. The one piece of this layer with no condition worth briefing a client about. |
| Serpent (MAM) | [dolag233/Serpent](https://github.com/dolag233/Serpent) | ✅ **MIT** — `LICENSE` **1,077 B** | 840 | 2026-12-26 | UNPLACED-BY-PROBE | Safe to build on. Young (created 2026-07-12) — treat as a starting point, not as infrastructure. |

**The gap this pass does NOT close.** This KB has recorded for many passes that **there is no open
broadcast MAM**. Nothing measured here changes that: the permissive end of the asset layer is
`OpenAssetIO` (an **interop standard**, not a system) and `Serpent` (five months old, 840★), while
every platform with the feature depth a broadcaster needs — Pimcore, ResourceSpace, Nebula
(GPL-3.0, 333★), MediaCMS (AGPL-3.0) — is either copyleft, source-available, or permissive-with-a-
clause. **The gap is unchanged and is said again rather than quietly dropped.**

**The branch lesson belongs to this layer specifically.** Two of the three "ungranted" repositories
in nomination 3 are **platforms**, and the one whose licence was wholly invisible —
`pimcore/pimcore` — hides it by naming its default branch **`2026.x`**. Enterprise platforms version
their trunk; agent repositories rarely do. **Any licence census aimed at the platform layer must
resolve `HEAD` per repository; a census aimed at the agent layer can almost get away with
`master|main`.** That asymmetry is a property of the layer, and it is `172-R2`.

<!-- as-of-scope: END pass 172. -->

## Pass 173 (2026-12-26) — the REDUNDANT-REMEDY plane: **the platform layer's default branch is a status field nobody reads — and the fix pass 172 prescribed for it loses more grants than it finds**

<!-- as-of-scope: BEGIN pass 173. Every row in this section was verified on 2026-12-26.
     This claim ENDS at the next '## ' heading and speaks for NO row written after it. -->

🔴 **`173-R3` — the headline of this pass for the platform layer, and it REFUTES the remedy
`172-R2` prescribed.** Pass 172 found `pimcore/pimcore`'s trunk is `2026.x` and concluded: stop
guessing `master|main|develop`, resolve `HEAD`. That instruction was published and never measured.
Pass 173 measured it, on **all 147** catalogued repositories whose trunk is none of those three —
the exact population the remedy was designed for — reading the same 12 spellings two ways:

| reader | grants found |
|---|---|
| found by **BOTH** | 114 |
| found **only by resolving HEAD** — what the remedy GAINS | **4** |
| found **only by guessing** — what the remedy LOSES | **7** |
| found by neither | 22 |

**Net −3.** A reader that resolves `HEAD` and reads only that branch is *worse* on this population
than the reader `172-R2` condemned. The seven it loses are not obscure:

| repository | trunk | grant the HEAD-only reader never sees |
|---|---|---|
| [ElvishArtisan/rivendell](https://github.com/ElvishArtisan/rivendell) | `v4` | `COPYING`, **17,992 B** |
| [SillyTavern/SillyTavern](https://github.com/SillyTavern/SillyTavern) | `release` | `LICENSE`, **34,523 B** |
| [Gnucash/gnucash](https://github.com/Gnucash/gnucash) | `stable` | `LICENSE`, **19,423 B** |
| [mealie-recipes/mealie](https://github.com/mealie-recipes/mealie) | `mealie-next` | `LICENSE`, **34,523 B** |
| [LibrePhotos/librephotos](https://github.com/LibrePhotos/librephotos) | `dev` | `LICENSE`, **1,067 B** |
| [vale-cli/vale-action](https://github.com/vale-cli/vale-action) | `reviewdog` | `LICENSE`, **1,079 B** |
| [xspanger3770/GlobalQuake](https://github.com/xspanger3770/GlobalQuake) | `announcement` | `LICENSE`, **1,069 B** (MIT, holder `xspanger3770`) |

The mechanism is plain once it is named: **a project whose default branch is a `release`, `stable`
or `dev` line often keeps its licence on the mainline only.** `GlobalQuake` is the sharpest case —
`announcement/LICENSE` is a **404** and `main/LICENSE` is a **200 at 1,069 B of MIT**. Applied
literally, `172-R2`'s remedy would have manufactured a "no licence file" verdict for a repository
whose MIT grant this KB has published, correctly, since pass 30. **The correct reader is the UNION,
and that is what `p173-redundant-terminator/licread2.sh` now does.**

The four the guesser loses are the `172-R2` cases, and they are real too:
`Security-Onion-Solutions/securityonion` (`3/main`, 3,787 B), **`pimcore/pimcore` (`2026.x`,
`LICENSE.md` 24,927 B)**, `pressbooks/pressbooks` (`dev`, `LICENSE.md` 35,147 B) and
`waylaidwanderer/FicSave` (`ficsave-2.0`, `LICENSE.md` 34,916 B).

**The platform-layer finding that no licence column and no star count can carry.**

| platform | ★ | trunk | what the trunk NAME asserts |
|---|---|---|---|
| [NanmiCoder/MediaCrawler](https://github.com/NanmiCoder/MediaCrawler) | **71,745** | **`deprecated`** | The project's own default branch says the project is **deprecated** — and this KB's row for it carries 71,745★, a verified "NO LICENCE FILE at 20 spellings", and **no word about its status**. Re-confirmed this pass: no grant at 21 spellings on the `deprecated` trunk either. |
| [rishirajrateria/consent](https://github.com/rishirajrateria/consent) | 0 | `claude/magical-wozniak-7dojwm` | An **unmerged agent working branch** serving as the repository head. Already carried correctly in this KB — a seventh reproduction of `172-R3`. |
| [tiezhu996/stage-rigging-cue-interlock](https://github.com/tiezhu996/stage-rigging-cue-interlock) | — | `bug010_green` | A **bug branch** as trunk, in a repository about **stage-rigging interlocks**. Nobody should take a safety-adjacent interlock from a project whose head is a bug branch. |
| [KaranRaikarK95/NEWMAG](https://github.com/KaranRaikarK95/NEWMAG) | — | `AcademicsProjects` | A coursework branch as trunk. For a layer where this KB has a standing broadcast-MAM gap, a repository called NEWMAG is tempting — and its trunk says what it is. |
| [zerodensity/ograf-studio](https://github.com/zerodensity/ograf-studio) | 81 | `stable` | A real broadcast-graphics vendor's AI-assisted authoring tool for the EBU OGraf spec, **AGPL-3.0 (34,523 B)** read on its `stable` trunk. |

> **The rule a studio should take from this.** In this catalogue the default branch is a **status
> field** — `deprecated`, `announcement`, `bug010_green`, `AcademicsProjects`, an agent's working
> branch — and it is the only field that is never faked, because the project sets it for its own
> engineering reasons and not for a reader. It costs **0.34 s** per repository to read it
> (`git ls-remote --symref`), it needs no API token and no rate limit, and **it is the cheapest
> maturity signal available on the platform layer.** 10 of the 11 rows the branch census flagged as
> possibly mis-licensed turned out to be **correct in this KB already**; the branch itself was the
> finding. Published as **`Pattern 503`**.

<!-- as-of-scope: END pass 173. -->

## Pass 174 (2026-12-26) — the ABSENT-EXEMPLAR plane: **the platform layer's licence risk is a CONTAINER problem — the obligation is in the Apache file, attached to a path**

> **As-of for this section: 2026-12-26**, bytes on the branch named. Stops at the next `## ` heading.

### What the Apache tail means when you customise a platform

`174-R4` measured that the composite-grant class lives in the **Apache byte tail**, not in MIT: of the
20 largest Apache-titled licence files in the committed oracle, **17 carry a second grant family and
10 bind one to a NAMED PATH**. For a studio that forks a platform rather than calling it, that is the
difference between a clean vendoring and an obligation nobody read.

| Platform / library | Headline grant | What else is inside the same `LICENSE` | What it means on a fork |
|---|---|---|---|
| [apache/tika](https://github.com/apache/tika) | Apache-2.0, `LICENSE.txt` 33,976 B | 🔴 **MPL-2.0 and EPL** sections, plus BSD and MIT | Weak copyleft on named bundled components — **file-level reciprocity if you modify those files**, none if you only call Tika |
| [shaka-project/shaka-player](https://github.com/shaka-project/shaka-player) | Apache-2.0, `LICENSE` 14,924 B | MIT, bound to a named vendored path | Clean. Keep the MIT notice with that path |
| [google/draco](https://github.com/google/draco) | Apache-2.0, `LICENSE` 13,898 B | MIT **and Unlicense**, per path | Clean; the Unlicense portion carries no notice duty at all |
| [rdkcentral/Thunder](https://github.com/rdkcentral/Thunder) · [rdkcentral/Lightning](https://github.com/rdkcentral/Lightning) | Apache-2.0 (15,660 B / 19,348 B) | MIT and BSD (Thunder); **CC0-1.0 and MIT** (Lightning) | Clean — and these are the set-top middleware most likely to be forked in an operator engagement |
| [hpcaitech/Open-Sora](https://github.com/hpcaitech/Open-Sora) | Apache-2.0, `LICENSE` 29,803 B | MIT (OpenAI CLIP), per path | Clean — **and already recorded by pass 141**, which is `174-R1` again |
| [apache/druid](https://github.com/apache/druid) | Apache-2.0, `LICENSE` 19,315 B | CC-BY — but **NOTICE-framed**, so `165-R12`: an attribution appendix, not a grant | No extra obligation |

📌 **The operational rule, and it is cheap: read the licence file's SIZE before you read its TITLE.**
An Apache-2.0 file at ~11.3 kB is the bare licence. One at 15–47 kB is a **container**, and what has
been appended to it is where the per-path obligations live.

### Two platform-layer corrections this pass

| Platform | This KB's standing cell | Corrected reading |
|---|---|---|
| [redpanda-data/redpanda](https://github.com/redpanda-data/redpanda) | BSL, found at `licenses/bsl.md` | ✅ cell correct — **and now also `"archived": true`, trunk `dev`, last push 2026-11-12.** 🔴 BUSL-1.1 is **not open source**; it converts on a date the file names. Do not plan an engagement on it without reading that date |
| [Automattic/newspack-migration-tools](https://github.com/Automattic/newspack-migration-tools) | *"no SPDX declared … licence unresolved, do not vendor yet"* | 🔴 **corrected: `composer.json` declares `GPL-3.0-or-later`.** The cell's practical advice stood, its reason did not — it is copyleft, not unlicensed. The newsroom-migration tooling an INN/Newspack engagement would reach for **cannot** go into a proprietary deliverable |

### The MAM / playout layer, and the gap over it — tenth consecutive pass

[`nebulabroadcast/nebula`](https://github.com/nebulabroadcast/nebula) (trunk **`develop`**, 53 rows
already in this KB) remains the only open-source stack that is MAM **and** playout together. Above it,
the agent layer measured this pass: `MAM broadcast agent` = **0**,
`"media asset management" AI agent` = **1**, against **19** platforms by name and **146** repositories
speaking **MOS**.

🥇 **`medcelerate/MOS-MCP` (MIT, 1,067 B, 2★) is the whole agent layer over this vertical.** The
composition that follows is therefore a build, and `Pattern 507` writes it down.

## Pass 175 (2026-12-26) — the PATH-BOUND-GRANT plane: **the 285 platforms this gate has WITHHELD for six passes, read at last — 262 grant below the preamble, 10 grant nothing at all, and all 23 exceptions are already published rows**

> **As-of for this section: 2026-12-26.** `169-R3` withholds from adjudication every repository whose
> licence file opens with a copyright line, on the ground that *"a preamble subordinates what follows
> and neither bytes nor structure can see it"*. **285 repositories have sat in that bucket for six
> passes and nobody read one.** This pass fetched all 285 primary licence files — **285 of 285, zero
> fetch failures** — and read them.

### First, nomination 3's question, answered with its controls printed

Nomination 3 guessed the missing grant was in a **second file with a family-named extension**
(`174-R5`'s `LICENSE.GPL`/`LICENSE.MPL`). **1,995 probes — 285 repositories × 7 spellings
(`.GPL`, `.MPL`, `.APACHE`, `.BSD`, `.LGPL`, `.AGPL`, `.MIT`) — on each repository's
`ls-remote`-resolved trunk.**

| | |
|---|---|
| hits | 🔴 **0 of 1,995** |
| **`175-P5`** | **HIT** — the nomination's bar was ≥ 20 |
| CONTROL **+** | `veraPDF/veraPDF-library@integration/LICENSE.GPL` → **200**, `LICENSE.MPL` → **200** |
| CONTROL **−** | same repo, `LICENSE.NOPE` → **404** |
| CONTROL on the population | `607011/sudokuplusplus@main/LICENSE` → **200**, `AI4Bharat/OpenHands@main/LICENSE.txt` → **200** |
| ⚠️ `175-D4` | **88 of the 1,995 returned `429`, not `404`** — the parallel sweep rate-limited itself and **manufactured 88 negatives**. Re-probed serially at 0.35 s: **88 of 88 → 404.** A `429` read as a `404` is `165-R14` committed by the instrument rather than by a host |

🥇 **`174-R5` is a `veraPDF` singleton across the withheld population**, and the channel limit is
stated rather than worked around: **`gh api repos/⟨slug⟩/contents` would make the spelling list
unnecessary and is `403` with a per-repository SCOPE message** (probed before the seal on two repos).
**The family-named-extension reader is irreducibly a guess list here.**

### Then the question nobody had asked: what IS in the 285?

| what the withheld file actually contains | n |
|---|---|
| a recognised grant **below** the copyright preamble | **262** |
| no recognised grant | **23** |

**The preamble does not subordinate. In 262 of 285 cases it is a copyright line sitting above a
standard grant** — **92 MIT, 87 BSD, 55 Apache-2.0, 11 AGPL-3.0, 5 ISC, 4 CC-BY, 3 MPL-2.0, 2 GPL-3.0**
and one each of Zlib, GPL-2.0 and LGPL. 🥇 **`169-R3` withheld 285 rows to avoid mis-stating a licence
and in doing so declined to state 262 licences that were plainly there.**

### The 23 exceptions, classified by reading every one

| class | n | repositories |
|---|---|---|
| 🟡 **grant BY REFERENCE** — names a real licence, does not quote it | **8** | `archivesspace/archivesspace` → **ECL-2.0**; `catchpoint/WebPageTest` → **PolyForm Shield 1.0.0** (source-available, not OSI); `duckduckgo/tracker-blocklists` and `duckduckgo/tracker-radar` → **CC BY-NC-SA 4.0**; `git-artes/gr-isdbt` → GPL by reference; `overte-org/overte` and `vircadia/vircadia-native-core` → **Apache-2.0**; `v-novaltd/LCEVCdec` → **BSD-3-Clause-Clear, patents expressly withheld** |
| 🟢 **full text, family absent from the detector** | **2** | `Kaoffie/steno_font`, `microsoft/Skeena-Indigenous-Typeface` → **SIL OFL 1.1** |
| 🟡 **bespoke source-available, full text present** | **2** | `NVlabs/instant-ngp`, `NVlabs/nvdiffrast` → **NVIDIA Source Code License** (1-way commercial) |
| 🔴 **explicit REFUSAL — no licence granted** | **10** | `aegitox/aegitox`, `atharvabankarsound/Gesture-foley`, `blackbeardred/props-inventory`, `eliem08/likeness-license`, `GodingWal/VoxTree`, `jorgedoiany/film-tax-credit-agent`, `lubomirbudin-glitch/mmmover`, `Ramo212121/diyarbakir-sinema-ofisi`, `RyanDsilva/segue`, `yahyarahhawi/Spotless-Film` |
| 🔴 **bare copyright line, no licence statement** | **1** | `thegetty/scores` — **40 B** |

### `175-P7` — the instrument broke four ways and **the KB is right wherever it accuses**

**All 23 are published catalogue rows.** That is the accusation, so it was checked row by row before
being written, and **the prose is right on 9 of the 11 that grant nothing.** This KB already publishes
`Gesture-foley` as *"🔴 PROPRIETARY … grants nothing"*, `props-inventory` as *"a `LICENSE` file that
grants nothing"*, `likeness-license` as *"🚫 All rights reserved"*, `VoxTree` as *"the most important
row in this table"*, `film-tax-credit-agent` with its 817 B quoted in full, `mmmover` as *"all rights
reserved — verified in the licence text"*, `diyarbakir-sinema-ofisi` as *"🔴 ALL RIGHTS RESERVED"* with
a **"Do NOT fork"** instruction, `segue` as *"State 5 — proprietary"*, and `thegetty/scores` as
*"`LICENSE` = 40 B, a BARE COPYRIGHT NOTICE with no grant"*.

🥇 **The two that are wrong are both `NOASSERTION`, and both come from the legacy hourly
auto-pipeline tables at the tail of the two trending files — not from any pass's curated rows.**
`aegitox/aegitox` reads `NOASSERTION` where its 998 B `LICENSE` says **"PROPRIETARY AND CONFIDENTIAL"**
with a *"TRANSPARENCY GRANT"* to read only; `yahyarahhawi/Spotless-Film` reads `NOASSERTION` where its
265 B file forbids *"use, copy, modify, distribute, sublicense, **train, deploy**"* — though that row's
own note correctly redirects to the MIT fork `dmitrizzle/spotless-film`.

⚠️ **`175-R3`, and it is the inverse of `164-R7`:** that rule says `NOASSERTION` is not a claim of
**non-permissiveness**. This one says **`NOASSERTION` is not a claim that the licence is UNKNOWN
either.** GitHub emits it precisely when its detector finds no SPDX match — **which is exactly what an
explicit refusal produces.** On 2 of 2 cases here, `NOASSERTION` meant **"no".**

🥇🥇 **The commercial reading, for a studio: a WITHHELD row is not a safe row, it is an UNCHECKED
row.** `make gate` prints `ACCUSATIONS: 0` over 5,158 rows while declining to adjudicate 285
repositories, **11 of which grant nothing at all and 10 of which say so in terms.** Withholding was
sold as caution; it is **deferral**, and it defers exactly the rows where the answer is "no".

## Pass 176 (2026-12-27) — the UNCOVERED-ROW plane: **the platform layer's worst licence shape is not copyleft and not source-available — it is a grant that points somewhere else**

> **As-of for this section: 2026-12-27.** Every licence below was read as a file this pass. No badge
> was used as a licence fact, in either direction (`164-R7`, and `175-R3` corrected — see
> `agents/trending.md`).

### The one new platform row, and it is a licence this KB already read correctly

| platform | licence — **file read** | ★ | pushed | what it is |
|---|---|---|---|---|
| [akaunting/akaunting](https://github.com/akaunting/akaunting) | 🔴 **BUSL-1.1** — `LICENSE.txt` **3,654 B**, *"License text copyright (c) 2020 MariaDB Corporation Ab"*, **Additional Use Grant limits production use** | **10,414** | 2026-12-18 | self-hostable accounting/ERP — the back-office layer of a small production company |
| [stukenov/broadcast-erp](https://github.com/stukenov/broadcast-erp) | **MIT** — `LICENSE` 1,070 B | 0 | 2026-12-02 | Laravel ERP **built for broadcast and media companies** |

⚠️ **Read these two together and the M&E platform problem is in one line.** The only
permissively-licensed thing in this industry that calls itself a *broadcast ERP* has **0 stars and one
fork**; the 10,414★ platform a studio would actually deploy is **BUSL-1.1 with production use
withheld**. **This is the same shape `repos/foundations.md` has recorded for 175 passes — permissive
at the pipeline layer, restricted at the turnkey layer — and the gap is now measurable in stars:
10,414 to 0.**

### 🥇🥇🥇 The licence shape this layer actually hides: a grant that is a POINTER

Nomination 4 predicted that sweeping for files which **name a licence they do not quote** would turn up
**≥ 40 of them** and **≥ 5 source-available licences** (PolyForm, BUSL, Elastic, SSPL, Commons Clause).
Measured over the oracle's 1,730 sub-1,500 B rows:

- **31 confirmed grant-by-reference** — under the nomination's own ≥ 40 bar.
- 🥇 **0 source-available licences among them**, against a ≥ 5 bar. **Not because they are absent from
  the catalogue, but because of a population boundary the nomination did not print:** the three
  source-available files this pass *did* find are **1,806 B (Prosperity), 3,654 B (BUSL), 5,361 and
  5,556 B (PolyForm)** — *every one of them LONGER than an MIT grant.* **A bespoke restrictive licence
  is a byte EXCESS, and the screen looks for a byte DEFICIT.** This is `175-P1`'s lesson exactly,
  reproduced one pass later on a different axis by the pass that sealed against it.
- 🔴 **8 of the 9 "pointer" candidates were `175-D1` false positives** — a URL inside the *copyright
  line* of an otherwise complete grant (`rclone/rclone`, `sveltejs/svelte`, `silnrsi/pysilfont`,
  `ETCLabs/OSCRouter`, `yasslab/konjak` and the three comScore SDKs). **The one real pointer among
  them is `video-dev/hls.js`** — 1,338 B naming Apache-2.0 without quoting it, in the most widely
  deployed HLS player on the web.

### What a pointer grant costs, in three real platform shapes

| shape | exemplar | what a reader that stops at the file concludes | what is actually true |
|---|---|---|---|
| **pointer to a sibling file** | `rdkcentral/Thunder`, `COPYING` = **7 B**, the literal string `LICENSE` | "no grant" | Apache-2.0 lives in `LICENSE`; the set-top-box middleware is permissive |
| **pointer to a URL** | `creator-assertions/*`, `license.md` **880 B** | "no grant" | **two** grants: W3C Patent Policy (2004) on the spec, Apache-2.0 on the code |
| **pointer to a licence agreement off-platform** | three comScore SDKs, **145–154 B**, *"Please refer to the license agreement document on the following URL"* | "no grant" | **correct — there is no open grant**, and the audience-measurement SDKs are licensed off GitHub |

🥇 **The third row is why this class cannot be waved through.** Two of the three shapes are benign
bookkeeping and the third is a genuine commercial boundary, and **all three are indistinguishable at
the byte level and at the title line.** The only reader that separates them is one that **follows the
pointer** — and in this session, every pointer that leaves GitHub is unreachable (`intel/market.md`).

> **Platform-layer gap, with its denominator** (`172-D2`): still **no permissively-licensed turnkey M&E
> platform comparable to Odoo**, a tenth consecutive pass. Probed this pass as *"open source media
> asset management platform MAM MIT Apache self-hosted 2026"* — **1 search, 0 permissive MAM
> platforms.** MediaCMS is reported as GPL-2.0, GPL-3.0 **and** AGPL-3.0 by three sources in one result
> set (a conflict in the SOURCES, not the file); ResourceSpace, Pimcore, Nuxeo and Phraseanet are all
> already catalogued here with their real licences read.

## Pass 177 (2026-12-27) — the UNREPRODUCIBLE-DENOMINATOR plane: **a bespoke source-available licence written in October 2026 arrives at 2,024★ under a `NOASSERTION` badge, and the platform layer's newest licence risk is now younger than the population that measured it**

> **As-of: 2026-12-27.** Licence read at the file over 85 generated spellings (`177-R2`).

### The row

| Platform | Licence — **file read** | Repo | ★ | Last push | What it is | What a studio may and may not do |
|---|---|---|---|---|---|---|
| **BaoCut** | 🔴 **source-available, NOT open source** — `LICENSE` **9,572 B**, *"BaoCut Community License, Version 1.0 — October 7, 2026"*; **no permissive grant verb at 85 spellings**; GitHub badge: `NOASSERTION` | [JimLiu/baocut](https://github.com/JimLiu/baocut) | **2,024** | 2026-12-26 | Agentic video editor — the fastest-growing editor-shaped project in this pass's probes | ✅ **Make client content with it**, including commercially; ✅ internal business use and modification. 🔴 **Do NOT ship it, or its code, inside a client platform, library or service** without a separate written licence from the licensor |

The licence's own text does the classification, and it does it in its second sentence:

> *"This is a source-available license. It permits commercial content creation and internal business
> use, but requires a separate written license to commercialize BaoCut itself or its code. The
> English text in this file is authoritative; summaries and translations do not change its terms."*

🥇🥇 **The boundary it draws is the one this layer keeps getting wrong, and it draws it explicitly.**
Section 1 separates **"Content"** — *"videos, audio, images, captions, documents, editable media
projects, and code that represents or renders those creative outputs"* — from the Software, and then
closes the obvious hole in the same breath: *"Copies of the Software or its implementation code used
to build a software product, library, platform, or service are **not Content** merely because they
were exported or generated using BaoCut."* **A studio engagement that outputs deliverables is
inside the grant. A studio engagement that outputs a platform is outside it.** That is a cleaner
statement of the line than most of the copyleft rows in this file manage, and it is still a
commercial boundary rather than an open grant.

### Why this row costs more than its licence family suggests

Pass 176 fixed a population of **26 bare `NOASSERTION` cells** and measured what the token means:
**9 permissive grants, 2 explicit refusals, 3 source-available licences**. **This licence did not
exist when that population was fixed** — it is dated **2026-10-07**, and the repository was pushed
**the day before this pass ran**. 🔴 **`175-D5` generalised: a licence-family table is not merely
assumed complete, it is assumed STATIC, and the platform layer is where new bespoke licences are
actually being authored.** A rate measured over a fixed population ages at the rate the population
is re-fixed, which in this KB is **once**.

> **Platform-layer gap, with its denominator** (`172-D2`): still **no permissively-licensed turnkey
> M&E platform comparable to Odoo** — an **ELEVENTH** consecutive pass. Probed this pass through the
> repository index rather than the web, which is a different instrument and the same answer:
> `search/repositories` for *`media asset management self-hosted pushed:>2026-11-01 stars:>=20`* →
> **`total_count: 0`**, and *`broadcast playout automation stars:>=20`* → **`total_count: 4`, of
> which 0 permissive** (`jaskie/PlayoutAutomation` **GPL-2.0** 225★ 2026-12-05;
> `nebulabroadcast/firefly` **GPL-3.0** 28★ 2026-12-02; and two unmaintained since 2022). ⚠️ `"MAM"`
> remains unusable as a probe (`171-R6`, **thirteenth pass**) — the query above spells it out.
> **The gap is real, it is eleven passes old, and the playout corner of it is copyleft rather than
> empty**, which is a different procurement problem from an absence.

## Pass 178 (2026-12-27) — the INHERITED-DENOMINATOR plane: **the platform layer's newest licence risk is an asset class, not a licence — and the mandated verticals probe returned four platforms this KB already holds**

<!-- as-of-scope: BEGIN pass 178 -->
**As-of: 2026-12-27.** Licence by file read; bytes by `stat`.

### The mandated probe, scored

`open source platform {industry} ERP CRM MIT Apache` named five platforms. **Four are already
held** — `Open Mercato` (5 occurrences), `Dolibarr` (31), `Cream CRM` (1), `Flectra`. The fifth,
*MyCompany ERP*, is a SourceForge project with no GitHub slug to verify and **is not published here**:
a row with no repository URL is not a finding (the quality bar this KB keeps). 🔴 **The probe
returned, as it has for three passes, general-purpose ERP/CRM with no M&E vertical.** The honest
statement is unchanged and is restated rather than re-discovered: **there is still no open-source
platform built for a media company's core business**, and the gap recorded at pass 2 stands.

### 🥇 The licence shape this layer should now be screened for

Pass 176 found the platform layer's worst shape was *a grant that points somewhere else*. Pass 177
found a bespoke source-available licence under a `NOASSERTION` badge. **This pass's is cheaper to miss
than either, because it is invisible to every classifier and every badge: a single permissive grant
with a named asset class carved out of it.**

| Platform / codebase | Badge & family | 🔴 What the file also says |
|---|---|---|
| [guardian/frontend](https://github.com/guardian/frontend) | Apache-2.0 | **The typefaces are not granted.** `Schwartzco, Inc., t/a Commercial Type` — *"may not be reproduced without permission"* |
| [opendataservices/cove](https://github.com/opendataservices/cove) | permissive | *"This license doesn't apply to the 360Giving theme and related assets (such as the logo)"* |
| [openownership/cove-bods](https://github.com/openownership/cove-bods) | permissive | *"… doesn't apply to the OCDS or BODS theme and related assets (such as the logo)"* |

🔑 **For a studio this is a build-configuration question, not a legal one.** The code is forkable; the
brand layer is not. Every one of these three is a **newsroom or civic-data front end** — exactly the
class a media client asks to be reskinned — and **the reskin is the part the licence already
requires.** `Pattern 522` turns it into a pre-fork checklist.

⚠️ **And it is a platform-layer problem specifically**, because a library has no theme. The carve-out
appears where there is a *brand*: fonts, logos, themes. **A licence screen that reads only the grant
verb will clear every one of them.**

### Playout — the layer that finally has permissive options, all four verified this pass

This KB's `## Broadcast automation & playout` section has carried **CasparCG** as effectively the only
open playout server. Four MIT-licensed controllers around it, all pushed in December 2026:

| Platform | Repo | Licence (file read) | ★ | Last push | Role |
|---|---|---|---|---|---|
| **TV playout backend** | [stukenov/tv-playout-backend](https://github.com/stukenov/tv-playout-backend) | **MIT** (`LICENSE`, 1,070 B) | 3 | 2026-12-02 | Schedule + playlist + as-run API |
| **CasparCG playlist automation** | [stukenov/casparcg-playlist-automation](https://github.com/stukenov/casparcg-playlist-automation) | **MIT** (`LICENSE`, 1,065 B) | 1 | 2026-12-02 | Drives CasparCG directly |
| **GlobalBroadcastAutomation** | [GlobalBroadcastAutomation/GlobalBroadcastAutomation](https://github.com/GlobalBroadcastAutomation/GlobalBroadcastAutomation) | **MIT** (`LICENSE`, 1,118 B by `stat`) | 0 | 2026-12-25 | Windows playout for small cable channels |
| ⛔ **broadcast-playout-engine** | [stukenov/broadcast-playout-engine](https://github.com/stukenov/broadcast-playout-engine) | 🔴 **badge says MIT; NO grant file at 85 cells or 7 subdirectories; `package.json` has no `license` field** | 2 | 2026-12-02 | **Do not fork pending a grant** |

⚠️ **All three granted rows are single-maintainer, sub-5★, and three months old at most.** They are
*starting points to read*, not production systems — and this KB says so rather than ranking them by
the star count that would hide it (`168-R4`).

### Gap, restated with its query and NARROWED — a NINTH pass, and this pass corrects its own first draft

⚠️ **This section's first draft said "there is still no open broadcast MAM" and cited a probe it had
not run.** Run, the probe refutes it, and the correction is published rather than the draft:

```
q = '"media asset management" broadcast pushed:>2026-01-01'   -> total_count = 2
q = '"media asset management" pushed:>2026-01-01'             -> total_count = 71   (control, must-hit)
```

| result | licence | ★ | last push | status here |
|---|---|---|---|---|
| [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | **GPL-3.0** | **333** | **2026-12-18** | **already held** — `repos/foundations.md:2964`, *"the anchor of this plane"*, 35 occurrences. ⚠️ **Freshness update: this KB carries 332★ / 2026-11-23; measured today it is 333★ / 2026-12-18.** |
| [Hoanganhvu123/mediaforge-mam](https://github.com/Hoanganhvu123/mediaforge-mam) | `NOASSERTION` | 0 | 2026-12-26 | new, unverified, **not published as a row** |

🔑 **So the gap is not "no MAM" — it is "no PERMISSIVE MAM", and that is the form a studio needs.**
Nebula is a real, maintained broadcast MAM and it is **GPL-3.0**: forkable for an internal deployment,
unusable as the base of a proprietary client product. **The gap this KB has recorded for nine passes
is a LICENCE gap, not an existence gap, and saying it the loose way for nine passes overstated it.**
`"MAM"` alone remains unusable as a probe (`171-R6`, **fourteenth**). The zero is never published
without its query, and this time the query had no zero to publish (`168-R5`, `171-R3`).
<!-- as-of-scope: END pass 178 -->

## Pass 179 (2026-12-27) — the UNFETCHED-BODY plane: **the platform layer's newest licence risk names Apache-2.0 in its own first paragraph and then overrides it**

<!-- as-of-scope: BEGIN pass 179 -->
**As-of: 2026-12-27.** Every row below has had its licence file read at the 135-cell space.

### The platform-layer finding: a licence that *cites* a permissive licence is not that licence

[`PopostAI/popost`](https://github.com/PopostAI/popost) — **11,809★, 728 forks, pushed 2026-12-24,
TypeScript, badge `NOASSERTION`** — is an agentic content studio that ingests links from ten-plus
platforms (TikTok, Instagram, YouTube) and regenerates the post. Its `LICENSE` is **3,132 B** and opens:

> Popost […] is made by **CLIPCAT AI LTD**. You may use, copy, modify and share Popost under the Apache
> License, Version 2.0 […] **together with the additional terms below. Where the Apache License and
> these terms differ, these terms apply.**

**Every family classifier in this KB returns `Apache-2.0` for that file, and all of them are wrong.**
The additional terms are the licence:

| § | what it does |
|---|---|
| 1 | self-hosting, internal use, client work and single-organisation deployment need no permission |
| **2(a)** | 🔴 **serving any party outside your organisation — hosted, managed or SaaS, or one install with two or more outside workspaces — needs a commercial licence, charged or not** |
| **2(b)** | 🔴 resale, fee-licensing or bundling into a product needs a commercial licence |
| **3** | 🔴 **brand lock: where Popost shows its name, logo or copyright to a user, you may not remove or change them** |
| 4 | what you generate is yours, commercial use included — no conditions |
| 5 | contributors agree the licensor may make the terms **stricter or more permissive** at will |

**For a studio engagement this is the decisive shape and it is not visible from the badge, the SPDX
field, or the first line of the file.** §1 permits exactly the pattern an agency uses for a client's own
deployment; **§2(a) prohibits the multi-tenant pattern an agency uses to serve several clients from one
install.** The dividing line is tenancy, not payment. `165-R1` — *a licence family decided by a mention* —
in its most expensive form yet: the mention is of a licence that genuinely applies, **underneath** terms
that genuinely override it.

⚠️ **`166-R3` adjacent but distinct.** A Change License (BSL) tells you *when* it becomes permissive.
This tells you nothing of the kind: §5 reserves the right to move the terms in **either** direction.

### Verified platform and infrastructure rows added this pass

| Platform | Repo | Licence (file read) | ★ | Last push | Why it is here |
|---|---|---|---|---|---|
| **FilmCraft** | [storytold/filmcraft](https://github.com/storytold/filmcraft) | **MIT OR Apache-2.0** (`LICENSE-MIT` 1,101 B + `LICENSE-APACHE` 10,174 B) | 20,378 | 2026-12-26 | The first open nonlinear editor at a scale that can anchor a post-production engagement. Pure Rust, 7,975 forks. |
| **AAMP (RDK)** | [rdkcentral/aamp](https://github.com/rdkcentral/aamp) | **Apache-2.0** (`LICENSE`, 15,157 B) ⚠️ trunk `dev_sprint_25_2` | 9 | 2026-12-26 | The player inside a large operator set-top estate. Permissive, and the only such row in this file for the STB layer. |
| **livesim2** | [Dash-Industry-Forum/livesim2](https://github.com/Dash-Industry-Forum/livesim2) | **BSD** (`LICENSE.md`, 1,786 B) ⚠️ badge `NOASSERTION` | 66 | 2026-12-26 | DASH-IF's own live-source simulator — the test harness a packaging engagement needs on day one. |
| **sheathe** | [vbasky/sheathe](https://github.com/vbasky/sheathe) | **MIT** (`LICENSE-MIT` 1,073 B); its `LICENSE-APACHE` is a **103 B pointer** | 19 | 2026-12-02 | Pure-Rust HLS/DASH/CMAF packager written against Shaka Packager as oracle — the permissive alternative in a layer dominated by Apache-2.0 C++. |
| **EAR Production Suite** | [ebu/ear-production-suite](https://github.com/ebu/ear-production-suite) | **GPL-3.0-or-later** (`LICENSE.TXT` 35,149 B) + `COPYRIGHT.TXT` 835 B naming **BBC, EBU and IRT** | 126 | — | Object-based (ADM) audio production for broadcast. 🔴 Copyleft — **not** a base for proprietary client work, but the reference implementation of the standard. |

### 🔴 The correction this pass owes its own file

Pass 178 corrected the nine-pass claim *"there is still no open broadcast MAM"* after finding
`nebulabroadcast/nebula` (GPL-3.0, 333★). **That correction stands and is not re-litigated here.** What
this pass adds is the licence shape behind it: the mandated verticals probe
(`open source platform media ERP CRM MIT Apache`) returned **Apache OFBiz, Odoo, Dolibarr and a
media-planning tool** — and **`MediaPlan` is the one name in all eight mandated probes with 0 prior
occurrences in these files**, while being a SourceForge listing with **no licence stated in the result**.
It is recorded as a **lead, not a row** (`168-R5`: a listing is not a repository), and it is the whole of
what eight web searches added to the platform layer this pass.
<!-- as-of-scope: END pass 179 -->

## Pass 180 (2026-12-27) — the platform layer answers the mandated ERP/CRM probe with **two MIT systems and a licence that is not what the directory says**

<!-- as-of-scope: BEGIN pass 180 -->
**As-of: 2026-12-27.** The mandated probe `open source platform media ERP CRM MIT Apache` returned, a
**fourth** consecutive pass, **no platform built for media companies that is also MIT or Apache**. What it
returned is general-purpose business software, and this pass records what that is worth rather than
rounding it up.

| platform | what the search result / directory claims | **licence file READ this pass** | usable as an M&E base? |
|---|---|---|---|
| **Odoo** ([odoo/odoo](https://github.com/odoo/odoo)) | *"two distinct editions"*, licence **not stated** in the result | **LGPL-3.0** — `LICENSE`, **43,529 B**, trunk **`20.0`** | Community edition only; LGPL-3 constrains linking |
| **Dolibarr** ([Dolibarr/dolibarr](https://github.com/Dolibarr/dolibarr)) | 🔴 GitLab's ERP category states **Apache-2.0** | 🔴 **GPL-3.0** — `COPYING`, **35,151 B**, trunk **`develop`** | 🔴 **The directory's field is wrong.** Copyleft |
| **Flectra** ([flectra-hq/flectra](https://github.com/flectra-hq/flectra)) | listed as **GPL v3 only** | ⚠️ **LGPL-3.0** — `LICENSE`, **43,529 B**, trunk **`3.0`** | Same terms as Odoo, which is what the file says |
| **Open Mercato** ([Open-Mercato/open-mercato](https://github.com/Open-Mercato/open-mercato)) | MIT, self-hosted, CRM | ✅ **MIT** — `LICENSE`, **1,088 B**, holder `Open Mercato contributors` | Plausible base; the cited six-week build is **non-media** |
| **Epesi** | MIT, categories CRM / ERP / Groupware | **not read** — SourceForge-hosted, no GitHub slug in the result | Carried as a **lead**, not a row (`168-R5`) |
| **MediaPlan** | carried from pass 179 | **not read** — SourceForge **listing**, no licence stated | Unchanged: still a listing, still not a repository |

### 🔴 Three claims in this section's first draft were wrong, and the corrections are published rather than the drafts

This pass drafted the table above from the **search results** and then read the files. `M4`/`AP-6`
require the correction, not the draft:

| drafted | measured | what the draft got wrong |
|---|---|---|
| *"Odoo Community is **LGPL-3**, Enterprise proprietary"* | `LICENSE` **43,529 B** says *"Odoo is published under the GNU LESSER GENERAL PUBLIC LICENSE"* | ✅ **correct, but it was carried, not read.** Now read |
| *"**Flectra** — GPL-3 only, copyleft, not a permissive starting point"* | 🔴 **LGPL-3.0**, and the file is **byte-identical to Odoo's at 43,529 B** | 🔴 **WRONG on the family.** The directory said GPL-3; the file says LGPL-3 |
| *"Dolibarr ships GPL-3.0"* | `COPYING` **35,151 B**, GPL-3 title line, **+2 B** over the 35,149 canonical | ✅ correct — **and it had been asserted before it was verified.** Now verified |

🥇🥇 **`180-R8` — a FORK's grant file names the UPSTREAM project, so "which project is this licence for?"
has the wrong answer in the file itself.** `flectra-hq/flectra` is an Odoo fork. Its `LICENSE` is **byte-for-byte
Odoo's**, opening *"For copyright information, please see the COPYRIGHT file. **Odoo** is published under
the GNU LESSER GENERAL PUBLIC LICENSE"*. A reader asking what Flectra is licensed under is answered with a
sentence about Odoo. **0 prior occurrences of this class in this KB**, and it is distinct from `173-R7`
(sibling repositories with byte-identical grants under the *same* holder) because here the holder named is
the **upstream competitor**.

🔴 **`180-R7` — a directory's licence field is a claim about a directory, not about a repository.** GitLab's
ERP category states **Apache-2.0** for Dolibarr; the file is **GPL-3.0**. This KB has catalogued Dolibarr for
32 passes. The difference between those two answers is the difference between *"fork it for a client"* and
*"do not"*, and **no badge, star count or category page settles it — only the file does** (`165-R1`).

🥇 **`172-R2` reaches its widest form in this section: not one of these four platforms is on `main`.**
`develop`, `20.0`, `3.0`, `main` — **two of the four default branches are VERSION NUMBERS.** A hardcoded
`main` would have read **one of four** and reported three absences; a `main`-or-`master` fallback would
still have read one.

### What the vertical layer actually gains this pass: a **delivery-conformance** substrate, not a platform

The platform question returns nothing media-shaped, but the key-exchange plane returns the layer a media
platform has to sit on. A broadcaster's packaging/DRM tier can now be assembled **entirely from read,
permissively-licensed files**:

| tier | component | licence (file READ this pass) |
|---|---|---|
| packaging | `quasarstream/python-ffmpeg-video-streaming` **863★** | MIT, 1,073 B |
| packaging (PHP) | `quasarstream/shaka-php` | MIT, 1,099 B |
| key exchange | `unifiedstreaming/pycpix` / `Axinom/cpix` / `google/cpix_cc` | MIT 1,052 B / MIT 1,071 B / Apache 11,357 B |
| key-exchange validation | `Axinom/cpix-validator` | MIT, 1,071 B |
| ad signalling | `futzu/cuei` (Go) / `dholroyd/scte35-reader` (Rust) | BSD-3 1,514 B / **Apache-2.0 OR MIT** |
| DRM diagnostics | `stuarthicks/mrd`, `KnugiHK/PyPSSH`, `feedsbrain/drm-tools` | MIT 1,069 B / MIT 1,062 B / **ISC 773 B** |
| provenance signing | `SSLcom/SSL-Provenance-SDK`, `IntelLabs/atlas-c2pa-lib` | Apache-2.0, both 11,357 B byte-canonical |

🔴 **The gap is not in the code, it is in the SPECIFICATION's own repository.** CPIX's normative home —
`Dash-Industry-Forum/CPIX` — **grants nothing at any of 135 spellings**, and neither does
`Dash-Industry-Forum/ClearKey-Content-Protection`. The implementations are permissive; the specification
repository is not licensed at all. **A studio security review asks for the spec's terms, and there are
none to show.**

### 🔴 The unlicensed-platform fact about this KB is unchanged, and now **twelve passes old**

`gmilano/media-kb` ships **no licence file**. It read **50 more licence files** this pass (39 bodies
committed) and grants nothing for its own 20,000-plus rows. Left for a human (`152-R0`, thirtieth pass).
<!-- as-of-scope: END pass 180 -->

## Pass 181 (2026-12-27) — the TITLELESS-GRANT plane: 🥇🥇🥇 **the platform layer holds the pass's only real accusation, and it is a row that says "listed as"**

<!-- as-of-scope: BEGIN pass 181 -->
**As-of: 2026-12-27.** Licence files read over `raw.githubusercontent.com` this pass; bodies committed
under `compose/code/p181-oracle-rebuild/bodies/`.

### 🥇🥇🥇 `flectra-hq/flectra` — the row pass 180 corrected in **prose** and left standing in the **table**

| What was checked | What it says |
|---|---|
| **Published cell**, `verticals/solutions.md:9237` | *"listed as **GPL v3 only**"* |
| **File read this pass** | `LICENSE`, **43,529 B**, title **`GNU LESSER GENERAL PUBLIC LICENSE`** |
| **Second file** | `COPYRIGHT`, **433 B**, no grant |
| **Trunk** | **`3.0`** — not `main`, not `master`, but a **version number** |
| **Verdict** | 🔴 **DISAGREES** — the cell names GPL-3, the file is **LGPL-3** |

🥇 **The one repository that produced this pass's only real accusation is also the one whose default
branch is a version number.** `172-R2` and `180-R7` meet in a single row: a cell that was *listed*
rather than read, on a repository that a `main`-or-`master` probe cannot even reach.

Pass 180 found this and published it as `180-R7`/`180-R8` — *"a directory stating the wrong licence
family for a 32-pass catalogue row"*, *"a fork whose grant names its upstream"*. 🔴 **But the correction
went into that pass's prose and the table cell was never touched**, so a reader of the platform table
still gets GPL-3 today. **It is the only accusation of 6 that survived being read** (see
`repos/foundations.md`), and it is a row whose cell says **"listed as"** — it rests on a directory,
not on a file. The cell is **corrected here, in the table, with the bytes attached.**

> ⚠️ **`180-R8` confirmed a second time, in a different family.** Flectra's 43,529 B file is
> **byte-identical to Odoo's** and still opens *"Odoo is published under the GNU LESSER GENERAL PUBLIC
> LICENSE"*. **A fork's grant file names its upstream**, and a classifier reading the title gets the
> family right while a reader gets the project name wrong.

### 🥇🥇 `181-P2` — the directory-field audit: **7 rows found, 1 real error, and the vocabulary cannot tell citing from debunking**

Sealed: *"≥ 6 catalogued rows cite a directory, a listing or a sibling rather than a file, **and ≥ 2
disagree with the file when read**."* **Clause 1 HIT at 7. Clause 2 REFUTED at 1.** Under this KB's
scoring rule — HIT only if every clause holds — **`181-P2` is REFUTED**, and the reason is worth more
than the prediction was:

| Row | Cell | Class | Read |
|---|---|---|---|
| `flectra-hq/flectra` | *"listed as GPL v3 only"* | directory | 🔴 **DISAGREES** |
| `langgenius/dify` | *"badge `NOASSERTION`; widely listed as Apache-2.0"* | directory | ✅ **the KB is DEBUNKING the directory, not resting on it** — the same row already publishes *"**Modified Apache 2.0**: multi-tenant operation barred"*, and the file (1,801 B) confirms it verbatim: *"a modified version of the Apache License 2.0, with the following additional conditions"* |
| `ynput/ayon-frontend` | *"Same licence as the backend"* | sibling | ✅ **verified true by checksum** — frontend and backend both `LICENSE` **3,744 B, identical md5**, `FSL-1.1-ALv2`, holder **Ynput s.r.o.** |
| `ngmisl/C2PAremover` | *"badge; file not read this pass"* | badge-only | ✅ correct, now read |
| `zeta-loop/subvela` | *"listed as preparing its first public release"* | — | ⚠️ **not a licence claim at all** |
| `TechSquidTV/Shoutify` | *"Listed as a WARNING, not a starting point"* | — | ⚠️ **not a licence claim** |
| `djyde/cusdis` | *"Recorded so a directory listing does not resell it"* | — | ⚠️ **not a licence claim** |

🥇 **`181-D7`: of 7 rows the vocabulary flagged as "resting on a directory", 3 are status prose, 2 are
this KB debunking a directory, 1 is a sibling claim that verifies by checksum, and 1 is a real error.**
A term list built from `listed as` / `per the directory` **cannot distinguish a row that cites a
directory from a row that exists to contradict one** — and the second kind is this KB's own output.
`Pattern 534` keys the class on **whether the cell carries bytes**, not on whether it carries a verb.

> 🥇 **The AYON pair is `173-R7`'s eighth reproduction and its cleanest**: two sibling repositories,
> one holder, **byte-identical grants**, and the sibling claim in the table is **true**. The legal-form
> suffix **`s.r.o.`** places the holder in **EMEA** (Czechia) — the one substitute for inferring region
> that `168-R7` permits and `180-R5` defined.

### 🔴 What the mandated platform search could not confirm, this KB already held — with the bytes

The pass's third mandated search (*"open source platform … MIT Apache"*) returned, in its own words,
*"no broadcast-focused MAM that is clearly MIT or Apache"* and left three licences unconfirmed. **All
three were already catalogued here, read, and none of them is permissive:**

| Platform | Search said | This KB already publishes |
|---|---|---|
| `openbroadcaster/observer` | licence not stated | **AGPL-3.0, 34,523 B**, pushed 2026-12-07 |
| `nebulabroadcast/nebula` | licence not stated | **GPL-3.0**, 333★ — the anchor of its plane since pass 178 |
| `mediacms-io/mediacms` | AGPL-3.0 | **AGPL-3.0, `LICENSE.txt` 33,902 B** |

🔴 **The permissive broadcast MAM does not exist, and this is now the fourth pass to measure it rather
than infer it.** `171-R6`'s *"`MAM` is not a probe"* holds a **seventeenth** time.

### 🔴 The unlicensed-platform fact about this KB is unchanged, and now **thirteen passes old**

`gmilano/media-kb` ships **no licence file**. This pass read **158 more licence files** (**all 158 bodies
committed** under `compose/code/p181-oracle-rebuild/bodies/`, so no later pass must take this one's
word for a licence text) and grants nothing for its own 20,000-plus rows. Left for a human (`152-R0`, thirty-first
pass).
<!-- as-of-scope: END pass 181 -->

---

## Pass 182 (2026-12-27) — the SHARED-SUFFIX plane: **the platform layer answers with a newsroom CMS surface from LATAM, and a DSP compiler whose published licence family is the wrong one**

### Real platforms customisable with AI on top — this pass's additions, licence READ

| Platform | Repo | Licence (bytes, READ) | Layer it occupies | What AI goes on top |
| --- | --- | --- | --- | --- |
| Megadraft | [globocom/megadraft](https://github.com/globocom/megadraft) | ✅ **MIT** — 1,096 B | The **editing surface** of a newsroom CMS (Draft.js model) | Inline agent: suggest headline variants, enforce a style guide, flag claims needing a source — inside the editor, against the document model rather than a screenshot |
| Megadraft mobile render | [globocom/react-native-draftjs-render](https://github.com/globocom/react-native-draftjs-render) | ✅ **MIT** — 1,098 B | The **publish** side of the same model | One content model, two renderers: an agent that rewrites for mobile length edits the **same** structure, not a second copy |
| Nebula | [nebulabroadcast/nebula](https://github.com/nebulabroadcast/nebula) | 🔴 **GPL-3.0** — 35,141 B, read | MAM + broadcast automation | Operate for the client, do **not** ship modified: deployment is not distribution |
| PlayoutAutomation | [jaskie/PlayoutAutomation](https://github.com/jaskie/PlayoutAutomation) | 🔴 **GPL-2.0** — read | Television playout | Same posture; GPL-2.0 has no network clause, so a hosted control plane beside it is defensible |
| OpenAssetIO | [OpenAssetIO/OpenAssetIO](https://github.com/OpenAssetIO/OpenAssetIO) | ✅ **Apache-2.0** — 10,173 B, read | Asset-resolution **interoperability standard** | The seam an agent should speak: resolve an asset reference once, and every DCC tool downstream agrees |
| Serpent | [dolag233/Serpent](https://github.com/dolag233/Serpent) | ✅ **MIT** — 1,077 B, read | Cross-platform digital asset / media manager | Permissive DAM: the only one in this table a studio may fork into a client deliverable |

### 🔴 The licence risk on this layer is the row that is STRICTER than its file

**[grame-cncm/faust](https://github.com/grame-cncm/faust)** — the DSP language compiler behind a large
share of open audio tooling — is catalogued by this KB as **GPL-2.0**. The only licence file reachable
at **19 spellings × 2 branches** is `master/COPYING.txt`, **27,544 B, READ**, and it states the **GNU
Lesser General Public License, version 2.1 or later**, holders **GRAME, Centre National de Creation
Musicale** and **INRIA**. `GNU GENERAL PUBLIC LICENSE` occurs **0** times in it.

| Posture | Under the published cell (GPL-2.0) | Under the file (LGPL-2.1) |
| --- | --- | --- |
| Link the compiler/runtime into a proprietary client deliverable | 🔴 Forbidden | ✅ **Permitted if dynamically linked**, with the §6 relink duty |
| Ship modifications **to the licensed work itself** | 🔴 Must publish | 🔴 Must publish — unchanged |
| Operate it as a hosted service for the client | ✅ Permitted | ✅ Permitted (no network clause in either) |

🥇 **The commercial consequence runs the unusual way.** Almost every licence error this KB has caught
cost a client *more* freedom than the file allowed. **This one costs less:** a studio reading the cell
would have ruled out a usable audio substrate it was entitled to link against. ⚠️ **Flagged for
reading, not withdrawn** — a repository may carry more than one grant (`173-R1`), and a human should
settle which governs the compiler versus the standard library.

### The ERP/CRM probe, answered where it is answerable

**[frappe/frappe](https://github.com/frappe/frappe)** — the framework under ERPNext — re-verified this
pass: ✅ **MIT, 1,118 B, read** (`master/LICENSE`), notice *Copyright (c) 2016-2018 Frappe Technologies
Pvt. Ltd.* **India, APAC.** It remains the permissive ERP spine for a media back office; the media
specifics (rights windows, residuals, royalty splits) are **still** what a studio writes on top, and
that layer is where the margin is.

🔴 **The platform layer still has no permissive MAM at scale.** Across 182 passes: `nebula` GPL-3.0,
`mediacms` AGPL-3.0, `jellyfin` GPL-2.0, `PlayoutAutomation` GPL-2.0. **The permissive entries are the
small ones** — `Serpent` (MIT, 840★) and the Globo components. **Operate copyleft, ship permissive, and
sell the measurement** remains the only honest posture on this plane.

## Pass 183 (2026-12-27) — the ORG-AXIS plane: 🥇🥇🥇 **the permissive platform layer this KB has declared missing for 183 passes exists, and it is sitting in broadcasters' own GitHub organisations**

**The standing posture on this plane, from pass 182:** *"The platform layer still has no permissive MAM
at scale — `nebula` GPL-3.0, `mediacms` AGPL-3.0, `jellyfin` GPL-2.0, `PlayoutAutomation` GPL-2.0; the
permissive entries are the small ones."* ⚠️ **That was true of what a ranked capability query returns.
It is not true of what a named organisation holds.**

| Platform | Repo | Licence (bytes, READ) | Region | What it actually is | Where the agentic layer goes |
| --- | --- | --- | --- | --- | --- |
| **Time Addressable Media Store** | [bbc/tams](https://github.com/bbc/tams) | ✅ **Apache-2.0** — 11,358 B, read (`main/LICENCE.md`) | EMEA | A **content-addressed store and API for time-based media** — flows, segments, timeranges. The nearest thing to a permissive MAM *specification*, from a public broadcaster | An agent that reasons over *timeranges* instead of files: "find every shot where X appears" becomes a range query, not a scan |
| **Grid** | [guardian/grid](https://github.com/guardian/grid) | ✅ **Apache-2.0** — 11,357 B, read (`main/LICENSE`) | EMEA | **A running image-management system at a national publisher** — ingest, crop, rights, usage tracking, search | Rights-aware generation: the usage-rights model is already there, so an AI crop/alt-text agent can be gated on it rather than bolted beside it |
| **Giant** | [guardian/giant](https://github.com/guardian/giant) | ✅ **Apache-2.0** — 11,357 B, read (`main/LICENSE`) | EMEA | Investigative platform over **unstructured** document sets: ingest, OCR, entity extraction, access control | The retrieval tier of a newsroom RAG stack that already has **per-collection permissions** — the part studios usually rebuild badly |
| **CoverDrop** | [guardian/coverdrop](https://github.com/guardian/coverdrop) | ✅ **Apache-2.0** — 11,357 B, read (`main/LICENSE.md`) | EMEA | **Source protection inside a consumer news app**: cover traffic, so that contacting a journalist is not itself observable | ⚠️ **The one row on this plane where an agent must NOT be added.** Published as a platform because a studio asked for "secure tips" should start here and stop here |
| **BRAVE** | [bbc/brave](https://github.com/bbc/brave) | ✅ **Apache-2.0** — 11,357 B, read (`master/LICENSE`) | EMEA | Basic Real-time AV Editor — preview, mix and route live A/V server-side | Show-control: an agent that re-routes sources on a cue sheet rather than a human on a vision mixer |
| **Autotune** | [voxmedia/autotune](https://github.com/voxmedia/autotune) | ✅ **BSD-3-Clause** — 1,491 B, read (`master/LICENSE`), *Vox Media, Inc.* | North America | Platform for **reusable news tools** — templated embeds a desk fills in without a developer | Generation into a TEMPLATE that already has an editorial review step, which is the cheapest provenance control there is |

🥇🥇🥇 **Four of the six are Apache-2.0 from two EMEA public-service and national publishers, and all
six are permissive.** For 183 passes this KB has told studios to *"operate copyleft, ship permissive,
and sell the measurement"* on this plane. **On the evidence of this pass that posture is now
optional**: `tams` + `grid` + `giant` is a store, an image system and a retrieval tier, all Apache-2.0,
all pushed within the last nine days (`grid` 2026-12-26, `tams` 2026-12-21, `giant` 2026-12-18).

🔴 **What has NOT changed, and should not be read as changed.** None of these is a **playout** or
**traffic/scheduling** system. `nebula` (GPL-3.0), `PlayoutAutomation` (GPL-2.0) and `xibo-cms`
(AGPL-3.0, **re-verified this pass by reading the file**) remain the only entries on those two layers,
and all three are copyleft. **The permissive gap moved from "asset management" to "playout and
traffic"; it did not close.**

🔴 **And the licence files do not say whose they are.** Nine of the eleven EMEA rows this pass verified
carry an **unfilled `[yyyy] [name of copyright owner]`** appendix. **A studio that needs to name a
counterparty — for a contribution agreement, a patent-grant question, or an indemnity — cannot get
the name from the grant file on this plane.** Get it from the organisation. `Trend 891`.

---

## Pass 184 (2026-12-27) — the ROSTER-AXIS plane: 🔴 **the platform layer is where the organisation axis is WEAKEST, and this pass publishes that as its finding rather than dressing infrastructure up as a vertical**

**The posture pass 183 set:** *"the permissive platform layer this KB has declared missing for 183
passes exists, and it is sitting in broadcasters' own GitHub organisations."* ⚠️ **That held for `bbc/tams`
and `guardian/grid`. It does not generalise.** Of the **279** organisation-owned repositories read this
pass, **37 (13.3 %)** are media-specific at all, and the platform-shaped subset is **smaller still**:
what a broadcaster's GitHub organisation mostly contains is **the infrastructure it runs its business
on**, not the media systems it broadcasts with. Those stay internal or vendor-supplied.

🔴 **Stated plainly, because a KB that pads this column is worse than one that admits it:** this pass
found **no new permissive MAM, no new playout system and no new newsroom CMS**. The standing entries
(`bbc/tams`, `guardian/grid`, `guardian/giant`, `voxmedia/autotune`) are unchanged and remain the
answer to the mandated ERP/CRM-equivalent probe. The rows below are **real, verified and useful** —
and they are **adjacent platforms**, labelled as such.

| Platform | Repo | Licence (bytes, READ) | ★ | Last push | Region | What it actually is |
| --- | --- | --- | --- | --- | --- | --- |
| **Document Viewer** | [nytimes/document-viewer](https://github.com/nytimes/document-viewer) | ✅ **Apache-2.0** — 10,844 B, read (`frontend/LICENSE`) | 313 | 2010-07-07 | North America | **The New York Times Document Viewer** — a running system for publishing and annotating source documents alongside a story ⚠️ last push 2010-07-07, the oldest row this pass publishes |
| **Library** | [nytimes/library](https://github.com/nytimes/library) | ✅ **Apache-2.0** — 11,355 B, read (`main/LICENSE`) | 1,189 | 2026-08-12 | North America | **A collaborative documentation platform powered by Google Docs** — a real editorial CMS surface where the authoring tool is the one the desk already uses |
| **Database As A Service** | [globocom/database-as-a-service](https://github.com/globocom/database-as-a-service) | ✅ **BSD-3-Clause** — 1,480 B, read (`master/LICENSE`), *2015, dbaas authors.* | 366 | 2023-06-19 | LATAM | **DBaaS the largest broadcaster in LATAM runs** — self-service provisioning for the data tier under a media estate |
| **Huskyci** | [globocom/huskyCI](https://github.com/globocom/huskyCI) | ✅ **BSD-3-Clause** — 1,485 B, read (`main/LICENSE.md`), *2018, Globo.com authors. All rights reserved.* | 597 | 2024-05-15 | LATAM | **Security tests inside CI**, from the same broadcaster — the gate a media pipeline runs before it ships |
| **Open Source Project Template** | [svt/open-source-project-template](https://github.com/svt/open-source-project-template) | ✅ **CC0-1.0** — 6,916 B, read (`main/LICENSE`) | 17 | 2022-05-30 | EMEA | **A public broadcaster's own open-source project template** — governance, licensing and contribution defaults, under CC0 |
| **Ngrinder** | [naver/ngrinder](https://github.com/naver/ngrinder) | ✅ **Apache-2.0** — 11,350 B, read (`develop/LICENSE`) | 2,097 | 2024-10-10 | APAC | **Enterprise-level performance testing platform** — the load-test tier for a streaming launch |
| **Arcus** | [naver/arcus](https://github.com/naver/arcus) | ✅ **Apache-2.0** — 11,358 B, read (`master/LICENSE`) ⚠️ placeholder UNFILLED | 317 | 2026-10-15 | APAC | **ARCUS — a memcached with lists, sets, maps and b+trees**, run at national-portal scale: the session and catalogue cache under a streaming front end |

🥇🥇 **`svt/open-source-project-template` (CC0-1.0, 6,916 B) is the row with the longest reach**, and it
is not a media system at all: it is **a public broadcaster's published defaults for releasing open
source** — licence choice, governance, contribution terms. ⚠️ **This KB has spent sixteen passes
observing that `gmilano/media-kb` ships no licence file for its own 22,804 table rows.** The template
that fixes that is now catalogued in it.

🔴 **Two rows carry a last push before 2024 and are published as evidence, not dependencies:**
`nytimes/document-viewer` (**2010-07-07**) and `naver/yobi`, which its own description calls
*"Deprecated"* and which is therefore **not** in the table above. ⚠️ **A deprecated platform is not a
starting point, and this KB has published one as a row before** (`180-R8`-adjacent).

⚠️ **The LATAM entries are both `globocom`**, as at pass 182 and 183. The index axis added **zero** LATAM
organisations across ~420 org names examined — **because the probe terms were English nouns**
(`Trend 903`), which is this pass's own gap and is nominated for 185 rather than left as silence.

## Pass 185 (2026-12-27) — the UNPUBLISHED-READ plane: 🥇🥇🥇 **the platform layer answers pass 184's weakest column, and it does it by completing a platform this file already held rather than by finding a new one**

**The posture pass 184 set:** *"the platform layer is where the organisation axis is WEAKEST"* — **13.3 %**
media-specific over 279 organisation-owned repositories, **no new permissive MAM, no new playout system,
no new newsroom CMS.** ⚠️ **That finding stands and this pass does not overturn it.** The mandated
ERP/CRM-equivalent probe returned the same four standing answers (`bbc/tams`, `guardian/grid`,
`guardian/giant`, `voxmedia/autotune`) and **no fifth**.

🥇🥇🥇 **What changed is a different thing, and a more useful one: the platform this file calls its most
consequential entry got its OPERATIONS TIER.** Sofie — *live studio & news automation, rundowns, show
styles, MOS/NRCS* — has been catalogued as `Sofie-Automation/sofie-core` since 2026-11-22. **Its
monitor and its end-to-end test runner live in `nrkno`, the broadcaster's own organisation, and had
never been catalogued.** ⚠️ **This is `185-F1` in miniature**: the platform was found 164 passes ago and
the parts that make it *operable* were two logins away the whole time. **A platform without its
monitoring and its acceptance tests is a demo.**

| Platform | Repo | Licence (bytes, READ) | ★ | Last push | Region | What it actually is |
| --- | --- | --- | --- | --- | --- | --- |
| **Sofie Monitor** | [nrkno/sofie-monitor](https://github.com/nrkno/sofie-monitor) | ✅ **MIT** — 1,153 B, read (`main/LICENSE`) | 0 | 2026-12-18 | EMEA | 🥇🥇🥇 **The monitoring tier of the one MIT platform this file calls its most consequential entry.** `Sofie-Automation/sofie-core` has been catalogued since 2026-11-22 as *live studio & news automation*; **its operations surface was not.** Pushed **2026-12-18** — the newest platform-layer row of the pass. |
| **Sofie E2E Test Runner** | [nrkno/sofie-e2e-test-runner](https://github.com/nrkno/sofie-e2e-test-runner) | ✅ **MIT** — 1,085 B, read (`main/LICENSE`) | 1 | 2025-12-15 | EMEA | 🥇🥇 **An end-to-end test runner and report browser for the same platform.** A rundown automation system that ships its own acceptance harness is one you can change without guessing — **this is the row that makes Sofie safe to customise**, which is the whole premise of this file. |
| **Pillarbox (backend + control plane)** | [SRGSSR/pillarbox-demo-backend](https://github.com/SRGSSR/pillarbox-demo-backend) | ✅ **MIT** — 1,064 B, read (`main/LICENSE`) | 3 | 2026-12-26 | EMEA | *"Lightweight backend for media management."* Paired with [`SRGSSR/pbctl`](https://github.com/SRGSSR/pbctl) (TUI client) and [`SRGSSR/pillarbox-monitoring-infra`](https://github.com/SRGSSR/pillarbox-monitoring-infra) (IaC) it is **a small, complete, MIT MAM-shaped surface** — the closest thing to a startable platform this harvest found. |

🔴 **Three rows, and the count is the finding.** Of **92** repositories read this pass, **3** are
platform-shaped — **3.3 %**, against **13.3 %** media-specific and **100 %** licence-hygienic. ⚠️ **The
organisation axis is excellent at finding CODE and poor at finding SYSTEMS, two passes running, and
that is now a measured property of the axis rather than a suspicion** (`Trend 904`).

⚠️ **The LATAM entries are unchanged at `globocom`, and this pass CHANGES WHY.** Passes 182, 183 and 184
recorded LATAM's permissive media substrate as *one organisation*. This pass's Spanish/Portuguese index
probe found **four more** — `globoi`, `Infoglobo`, `RedeGlobo`, `mediatechlab` — whose grant files name
*GLOBO COMUNICAÇÃO E PARTICIPAÇÕES S.A*, *Editora Globo*, *Rede Globo* and *MediaTech Lab -  Globo*.
🔴 **All four are the same conglomerate.** The substrate is not one login, it is five — **and it is still
one company.** None of the four is platform-shaped, so this file gains nothing from them; `intel/market.md`
does (`Trend 911`).


## Pass 186 (2026-12-27) — the PUBLICATION-DEBT plane: **one orchestration GUI, and four platform-shaped candidates that a read of the grant file disqualifies**

| Repo | Licence — **read from the file** | Stars | Last push | Region | What it is |
|---|---|---|---|---|---|
| [OwnZones/orchestration-gui](https://github.com/OwnZones/orchestration-gui) | ✅ **Apache-2.0** — 11,357 B, read (`main/LICENSE.md`) | 1★ | 2026-02-02 | EMEA | Production-orchestration GUI for live broadcast workflows (no repo description; role read from the Apache-2.0 body and the repo tree) |
| [FolhaSP/mosaico](https://github.com/FolhaSP/mosaico) | ✅ **GPL-3.0** — 35,149 B, read (`main/LICENSE.md`) | 18★ | 2025-12-03 | LATAM | 🎬 Open-source programmatic video composition framework with AI capabilities for Python |
| [dw-innovation/SPOT-mobile](https://github.com/dw-innovation/SPOT-mobile) | ✅ **AGPL-3.0** — 34,523 B, read (`main/LICENSE`) | 0★ | 2026-12-17 | EMEA | Android app for SPOT! Not necessary, but now possible for some reason! <3 |
| [captiv8io/captiv8-affiliate-tracking-journey-tag](https://github.com/captiv8io/captiv8-affiliate-tracking-journey-tag) | ✅ **Apache-2.0** — 11,544 B, read (`master/LICENSE`) | 1★ | 2026-06-10 | 🔴 **unplaced** (Apache appendix UNFILLED) | Captiv8 Affiliate Tracking journey tag for Google Tag Manager (Web) |
| [uol/geo-br](https://github.com/uol/geo-br) | ✅ **GPL-3.0** — 35,146 B, read (`master/LICENSE`) | 50★ | 2026-04-21 | 🔴 **unplaced** (grant file names the FSF) | A geolocation library developed in Python to retrieve the user's location in Brazil. |
| [deltafolha/voz_delas_folha](https://github.com/deltafolha/voz_delas_folha) | ✅ **GPL-3.0** — 35,149 B, read (`main/LICENSE`) | 0★ | 2022-11-17 | 🔴 **unplaced** (grant file names the FSF) | Ferramenta que analisa e monitora quantidade de mulheres citadas em textos. |
| [televisa-univision/video-playlist-service](https://github.com/televisa-univision/video-playlist-service) | 🔴 **no grant file** — 15 spellings probed, 0 hit | 0★ | 2019-09-11 | 🔴 **unplaced** (no grant file) |  |

🥇🥇 **`OwnZones/orchestration-gui` is the only genuinely platform-shaped find of this pass** —
**Apache-2.0, 11,357 B read** — a production-orchestration GUI for live broadcast workflows, from the
same **Edgeware AB** stack as the EFP family. ⚠️ **Its Apache appendix is UNFILLED**, so the platform
is placed by its siblings' MIT bodies, not by its own: **a placement carried by a sibling file is
weaker than one carried by the row's own file, and is marked as such here rather than averaged in.**

🔴 **`FolhaSP/mosaico` and `deltafolha/voz_delas_folha` and `uol/geo-br` are GPL-3.0 and their grant
files CANNOT place them.** All three name **the Free Software Foundation** — because the GPL prints
its own copyright line as part of the licence text. **They are Brazilian beyond reasonable doubt and
this KB will not write that in a region cell derived from a grant file, because the grant file does
not say it** (`186-F1`, `Pattern 555`).

⚠️ **`televisa-univision` holds two repositories, neither with any grant file, both last pushed in
2017–2019.** It is published as a measured absence: **the largest Spanish-language broadcaster in the
world has no permissive substrate on GitHub under that login**, and that is a fact about the region's
opportunity, not a gap in the probe — fifteen spellings were tried on both.

## Pass 187 (2026-12-27) — the PLACED-CELL plane: 🔴 **five platform-shaped repositories, and the honest finding is that THREE of them are deprecated by their own owners**

> **ZERO network calls** — every licence read from a body already committed to this repository.
> Region marked **`— org axis`** where `Pattern 551` cannot place the body (`186-F1`). Scoped to this
> table (`187-F1`).

| Repo | Licence — **read from the file** | Stars | Last push | Region | What it is |
|---|---|---|---|---|---|
| [guardian/swarmize](https://github.com/guardian/swarmize) | ✅ **Apache-2.0** — 11,351 B, read (committed body `LICENSE.txt`) | 158★ | 2020-07-17 | EMEA | A data-journalism platform: define a form, collect at scale, publish the result. The nearest open-source analogue to a newsroom crowdsourcing product |
| [naver/yobi](https://github.com/naver/yobi) | ✅ **Apache-2.0** — 46,785 B, read (committed body `NOTICE`) | 376★ | 2016-02-04 | APAC — org axis | Project-hosting software (issues, code review, wiki) — DEPRECATED by its owner; the licence is clean and the product is not maintained |
| [globocom/functions](https://github.com/globocom/functions) | ✅ **MIT** — 1,066 B, read (committed body `LICENSE`) | 49★ | 2026-05-04 | LATAM — org axis | DEPRECATED open-source serverless platform, published by Globo.com |
| [globocom/secdevlabs](https://github.com/globocom/secdevlabs) | ✅ **BSD** — 1,469 B, read (committed body `LICENSE.md`) | 982★ | 2024-09-25 | LATAM — org axis | A laboratory of deliberately vulnerable web and mobile apps for secure-development training |
| [globocom/globonetworkapi](https://github.com/globocom/globonetworkapi) | ✅ **Apache-2.0** — 40,221 B, read (committed body `LICENSE`) | 90★ | 2026-12-10 | LATAM | API automating IP network management and resource allocation — the network plane under a broadcaster's own CDN |

🔴 **`187-F6` — THE PLATFORM LAYER IS WHERE THE PUBLICATION DEBT PAYS WORST, AND THE REASON IS
STRUCTURAL.** Of the **100** rows this pass published, **5** are platform-shaped and **3 of those 5
are marked DEPRECATED by their own owners** (`naver/yobi` — *"Project hosting software -
Deprecated"*; `globocom/functions` — *"DEPRECATED: An Open Source Serverless Platform"*;
`guardian/swarmize` — last push **2020-07-17**). A media organisation open-sources a **library** it
intends to keep and a **platform** it has decided to stop running. 🔴 **The star count does not
distinguish them, and the description does** — which is `Trend 905` read from the opposite end: the
evidence is in the field nobody filters on.

🥇 **What survives the read, and is worth an engagement conversation:** `globocom/secdevlabs`
(**982★**, BSD, pushed 2024-09-25) is a working secure-development training lab, and
`globocom/globonetworkapi` (**90★**, Apache-2.0, pushed **2026-12-10**) is the live network-automation
plane under Globo's own delivery — **the freshest LATAM platform row in this KB and the only one
whose owner is still pushing to it.**
