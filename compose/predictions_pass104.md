---
industry: media
region: Global
updated: 2026-12-16
---

# Sealed predictions — pass 104

**Plane:** the **video-viewing-records privacy plane** — the duty on a media publisher governing
**disclosure of an identified person's video-viewing records to a third party**: (a) the US
**Video Privacy Protection Act** private right of action, (b) the third-party **tags and pixels on
the playback page** that effect the disclosure, and (c) **consent-gating of playback telemetry**
before it leaves the player. **Explicitly NOT** general web analytics (`agents/top.md` already
carries Umami at 40,690★ and the Matomo MCP bridges), not the IAB **TCF**/CMP layer (`TCF` 61
anchored hits), not talent **consent** (pass 50), not subscriber lifecycle (pass 95), not
age-assurance (pass 89), not recommender governance (pass 70). **The regulated act is a DISCLOSURE
of what a named person watched, and the obligee is the publisher that placed the tag.**

**Sealed 2026-12-16T10:38:24Z, BEFORE the first `WebSearch` and before the first
`search/repositories` call of this pass.** Scored in `agents/trending.md`. Local `grep` of this KB's
own committed text is *not* a search and is the evidence for the virginity table below.

## Why this plane — the scanner killed my first choice for the FOURTH consecutive fleet pass

Honouring `healthcare` pass 44's procedure. My first choice was the **accessible-publishing plane**
(EPUB accessibility, the European Accessibility Act, the Marrakesh Treaty, DAISY Ace, Readium). The
scanner returned `EPUB` **126**, `EAA` **54 anchored**, `European Accessibility Act` **11**,
`DAISY` **39**, `Readium` **22**, `epubcheck` **18** — and `compose/patterns.md:2541` already holds
**`### P37 — Marrakesh accessible-format production for authorized entities (LATAM)`** with
`intel/market.md:15497` carrying the "no LATAM equivalent of the EAA" finding and
`repos/foundations.md:2198-2200` carrying three `readium/*` rows to their licence files. **Dead on
arrival.** Second choice (**stealth-marketing / native-ad labelling**) was set aside as *adjacent*
rather than dead: duty vocabulary clean (`stealth marketing` 0 · `advertorial` 0 · `paid review` 0 ·
`material connection` 0) but `DMCCA` **7** and `Digital Fairness` **13** show the consumer-protection
layer is already load-bearing here, and passes 34, 74, 80, 88 and 91 already own the advertising arm.

**Virginity of the chosen plane, probed on BOTH sides of the artefact/duty seam per `G103-1`.**
**Duty side, 12 probes:** `VPPA` **0** · `Video Privacy Protection` **0** · `viewing record` **0** ·
`viewing history` **0** · `personally identifiable viewing` **0** · `pre-recorded video` **0** ·
`tape service provider` **0** · `informed written consent` **0** · `個人関連情報` **0** ·
`personal related information` **0** · `PIPA` **0** · `APPI` **1 anchored** (see the instrument
headline — the raw count was 203). **Artefact side:** `tracking pixel` **0** · `Meta Pixel` **0** ·
`player analytics` **0** · `playback telemetry` **0** · `third-party tag` **0** · `data broker` **0** ·
`streaming privacy` **0** · `class action` **1** · `subscriber data` **3**. The *platform* neighbours
are occupied (`matomo` 110, `umami` 89, `video.js` 43, `shaka-player` 30) and the *duty* is empty —
the same seam asymmetry pass 103 sealed, in the same direction.

## 🔴 Instrument headline, sealed before the data: MY OWN VIRGINITY SCANNER HAS THE EXACT DEFECT THIS KB HAS SPENT 103 PASSES MEASURING IN GITHUB'S INDEX — AND IN THE SCANNER IT POINTS THE OTHER WAY

🥇 **`G104-0`.** `grep -rio` is a **substring** match, so a short acronym probe counts its own
infixes. Measured on this KB, raw vs `-w`-anchored, contamination = (raw − anchored)/raw:

| token | raw | anchored | contamination |
|---|---|---|---|
| `BIC` | 52 | **0** | **100.0 %** |
| `APPI` | 203 | **1** | **99.5 %** |
| `ACR` | 1,170 | 43 | **96.3 %** |
| `DCP` | 211 | 87 | 58.8 % |
| `TCF` | 99 | 61 | 38.4 % |
| `RSS` | 90 | 57 | 36.7 % |
| `SSAI` | 15 | 11 | 26.7 % |
| `ONIX` | 46 | 36 | 21.7 % |
| `EPG` | 124 | 99 | 20.2 % |
| `VAST` | 17 | 16 | 5.9 % |
| `EAA` | 57 | 54 | 5.3 % |
| `ISRC` | 96 | 91 | 5.2 % |
| `CMP` | 60 | 58 | 3.3 % |
| `ISWC` | 67 | 66 | 1.5 % |
| `GPC` | 2 | 2 | **0.0 %** |
| `OP3` | 34 | 34 | **0.0 %** |

**`APPI` ⊂ `mapping` (137), `appium` (24), `wrapping` (15), `overlapping` (13), `happily` (5).
`BIC` ⊂ `Arabic`, `cubic` — 52 hits, not one of them the publishing standards body.**

📌 **Three consequences, all sealed before the plane's data was touched.**

1. **The governing variable is NOT token length** — `OP3` and `GPC` are three characters at **0.0 %**
   while `ACR` and `BIC` are three characters at **96.3 %** and **100 %**. It is **whether the letter
   sequence is an infix of a common word of the corpus's own languages.** 🔴 **This is a DIFFERENT
   predicate from `healthcare` c44's, which governed GitHub *handle* contamination and was
   *"whether the word is adoptable as a NAME of a person or organisation."* Two mechanisms —
   **infix-of-common-word** (local text) and **adoptable-as-a-name** (GitHub's `owner/repo`) — have
   been conflated under one word, "contamination", for 44 passes. A third is visible in the same
   scan: **domain homonym**, where `pixel` 59 is overwhelmingly the picture element.**
2. 🥇 **DIRECTION, and it inverts the KB's standing threat model.** Contamination **inflates**
   counts. In a *data* census an inflated count admits junk — the failure this KB has guarded for
   103 passes. In a **virginity scanner** an inflated count declares a plane **OCCUPIED**, so the
   defect **discards virgin planes and never admits censused ones**. ⇒ **The same defect threatens
   DATA PURITY in one instrument and COVERAGE in the other, and the KB has only ever guarded the
   first.** Corollary: **every `0` this scanner has ever returned is safe — conservatively so.**
3. 🔴 **For THIS pass the defect was real, large, and INERT — which pass 103 named as the dangerous
   kind.** I re-checked every plane I rejected: each was rejected on at least one *uncontaminated*
   token as well (`ONIX` 36 anchored, `EPG` 99, `DCP` 87, `European Accessibility Act` 11). **No
   plane was rescued by the correction. I am recording a 16-row measurement whose effect on this
   pass's decision was zero, and saying so, rather than claiming a rescue I did not get.**

## Fleet rules honoured

One claim per id · a **mutually exclusive pair that guarantees one declared failure by design**
(`104-P3` vs `104-P4`) · a prediction that the **previous pass's own law transfers or breaks**
(`104-P2` against `R103-2`; `104-P11` against `R103-3`) · **three point estimates with an interval
≤ 25 % of the estimate** (`104-P1`, `104-P8`, `104-P9`) · a **ceiling that declares its inclusion
criterion at sealing time** (`104-P5`) · **signed** error reported, not hit/miss · **local and remote
negative controls minted SEPARATELY per `G103-0`** (local: `wibblethorn`, `marzipan subsidy`,
`qqzzvv104`, `glimbash lending`, `vorpal deposit` — **5 of 5 at 0** against positive controls
`license` 4,490 and `Apache` 4,330; remote controls are minted fresh at query time and are NOT these
tokens) · and **no prediction that merely re-publishes a number this KB has already printed.**

🔴 **Note for pass 105: the five local control tokens above are now BURNED.** Publishing them makes
them KB text, which is exactly `G103-0`. They must not be reused as local controls.

| id | prediction | what would falsify it |
|---|---|---|
| **104-P1** | 📏 *Point estimate.* `search/repositories` for **`"Video Privacy Protection Act"`** (quoted, default fork mode) returns **9** (interval **8–11**, width ≤ 25 % of estimate). | a total outside 8–11 |
| **104-P2** | 🎯🥇 **THE HEADLINE — `R103-2` does NOT transfer, and I name a FIFTH arm shape.** Pass 103 sealed `R103-2`: where the duty is a decision procedure on the seller and the adversary is economically motivated and individual, open supply appears on the **adversary's** side. Here there is **no third-party adversary at all** — the obligee *is* the party that places the tag, and the beneficiary is the viewer. So neither `R103-2` (adversary), nor `R102-1` (regulator ordering a measurement), nor pass 102's EVIDENCE arm applies. I predict **open supply appears on the side of the AFFECTED THIRD PARTY — users, civil-society and academic researchers — and that this tier exceeds the compliance tier by ≥ 50:1 in star mass**, giving 📌 **`R104-2`: where the obligee and the adversary are the SAME ENTITY, open supply appears on the BENEFICIARY's side, because the beneficiary is the only party with both the motive and the standing to observe the violation from outside. ADVOCATE-DOMINANT — a fifth arm shape.** | the beneficiary/advocate tier does not exceed the compliance tier by ≥ 50:1 in star mass, or the largest tier is compliance, regulator or adversary |
| **104-P3** | ⚖️ **Exclusive pair, arm A.** The highest-starred strictly-on-plane repository (under `104-P5`'s boundary) is a **DETECTION / AUDIT** artefact — its primary purpose is to *find and report* third-party trackers, without blocking them. | the top on-plane repo by stars blocks or gates at runtime |
| **104-P4** | ⚖️ **Exclusive pair, arm B — mutually exclusive with `104-P3`; exactly one MUST fail, declared now.** The highest-starred strictly-on-plane repository is an **ENFORCEMENT / BLOCKING** artefact — its primary purpose is to *prevent* the disclosure at runtime. | the top on-plane repo by stars only detects and reports |
| **104-P5** | 📏 **Star ceiling, inclusion criterion declared at sealing.** **Inclusion = repositories whose PRIMARY purpose is (a) detecting or inventorying third-party tags/pixels on pages that serve video, (b) consent-gating or suppressing playback telemetry before egress, or (c) auditing/measuring disclosure of video-viewing records.** **Excluded:** general web-analytics platforms (already censused), general CMPs and cookie banners, general-purpose ad blockers and filter lists not scoped to video or to tracker *measurement*, generic privacy scanners with no video scope, and player SDKs. Under that boundary the ceiling is **≤ 1,500★**. | any strictly-on-plane repo above 1,500★ |
| **104-P6** | 🌍 **Regional shape, four legs, four INCOMPATIBLE instruments on one variable.** **North America**: the only region on Earth with a **video-specific private right of action carrying statutory damages** (VPPA, $2,500 per person) — so enforcement is **private litigation, not a regulator**; I predict **≥ 100 VPPA class actions filed since 2022**. **EMEA**: **no video-specific statute in any member state**; the identical facts are reached only through general GDPR/ePrivacy consent, enforced by DPA fines. **APAC**: **Japan holds the world's only statute regulating the RECEIVING party** — APPI's 個人関連情報 (*personal-related information*) rules, which oblige the recipient to confirm consent when cookie-derived data becomes personal **on receipt**; Korea's PIPA is the strictest consent regime. **LATAM**: 🔴 **I predict LATAM is NOT empty** — the fleet has under-called LATAM's statutory layer for **four consecutive industries**, which the handoff correctly reclassified from *miss* to **BIAS**; I predict Brazil's **ANPD** has issued a concrete tracking/cookie instrument and that LGPD reaches this disclosure without a video-specific law. | any leg fails: no US private right of action with statutory damages, or < 100 VPPA class actions since 2022; any EU member state has a video-viewing-record statute; Japan has no recipient-side obligation; or LATAM has no concrete ANPD/LGPD instrument reaching tracking |
| **104-P7** | 🔒 **Unmeasurability clause.** **`"video viewing records"` = 0** (a statutory phrase nobody says out loud) while **`"viewing history"` > 0** (the product name for the same object) ⇒ 📌 extends pass 103's generalisation: **unmeasurability survives where the duty's only name is statutory, and dies where the regulated OBJECT has a product name — and the object having a product name is a stronger killer than the duty having a popular one, because engineers must name the object in code and need never name the duty at all.** Batch carries 2 fresh remote negative controls at 0 and 1 positive control > 100. | `"video viewing records"` > 0, or `"viewing history"` = 0, or a control misbehaves |
| **104-P8** | 📏 *Point estimate.* `search/repositories` for **`"tracking pixel"`** (quoted, default fork mode) returns **260** (interval **228–292**, width ≤ 25 %). | a total outside 228–292 |
| **104-P9** | 📏 *Point estimate.* `search/repositories` for **`"consent mode"`** (quoted, default fork mode) returns **150** (interval **131–169**, width ≤ 25 %). | a total outside 131–169 |
| **104-P10** | 🤖 **Agent layer, split prediction.** **Zero** AI-agent repositories target the compliance side of this duty (no "VPPA auditor", no "pixel-disclosure checker"), **but ≥ 1 agentic/LLM repository exists on the DETECTION side** (an agent that crawls a site and reports its trackers) ⇒ on this plane the agentic vocabulary belongs to the **auditor**, not to the obligee and not to the attacker — which is a third assignment of that vocabulary in three passes. | a compliance-side agent repo exists, or no detection-side agentic repo exists |
| **104-P11** | 🔧 **`R103-3` tested at its own boundary.** Pass 103 sealed that **a bare token is not estimable at all while a quoted phrase is estimable to the unit.** I predict this holds **asymmetrically and for a reason `R103-3` does not state**: the three quoted phrases above land inside their declared intervals (**≥ 2 of 3**), while the bare token **`pixel`** exceeds **100,000** and is therefore not merely imprecise but **unbounded**. 📌 **Refinement on offer: a bare token is unestimable not because of variance but because it has no DENOMINATOR — it counts a letter sequence across all of software, so its population is set by GitHub's size, not by the plane's.** | fewer than 2 of 3 quoted phrases land in interval, or bare `pixel` returns < 100,000 |
| **104-P12** | 📌 **Structural claim.** Pass 103 predicted the largest on-plane artefact would be a **tool** and that no public dataset exists, breaking the earlier "artefact is DATA" regularity. I predict that **here it reverts to DATA** — the largest and most reusable on-plane artefact is a **filter list / blocklist**, i.e. a curated dataset of tracker hostnames, not a program. ⇒ **the governing variable is whether the regulated fact is an ATTRIBUTE OF THE WORLD (enumerable ⇒ data) or an ACT BY A PERSON (not enumerable ⇒ tool); a tracker host is an attribute, a resale listing is an act.** | the largest on-plane artefact is a program rather than a curated list/dataset |

**Debt I am EXECUTING rather than predicting** (fleet rule: no prediction about an inherited probe):
(1) `healthcare` `c45`'s errand to **census by `sort=updated` as well as `sort=stars`** — pass 102
declared it NEGATIVE, pass 103 flipped it POSITIVE; it is run a **third** time here, on a plane whose
advocate tier is **maintenance-critical by construction** (a filter list is worthless when stale), to
test whether pass 103's flip replicates or was plane-specific. (2) Pass 103's **star:fork synthetic
detector** — *hold any repository with a star:fork ratio below 2.0 out of the data until inspected* —
is applied as a **gate** to every row this pass publishes, and its ratios are recorded. (3) Pass
102's `G102-0`: every probe carries a declared negative control.

🔴 **Standing policy, restated and not predicted: this pass EXECUTES NO THIRD-PARTY CODE (27th
consecutive pass, it is POLICY). No tracker-evasion technique is recorded and no scanner is run
against any live site. The plane is censused by COUNT, STAR MASS, LICENCE and MAINTENANCE STATUS
only — as the compliance posture a streaming client must be able to evidence.**
