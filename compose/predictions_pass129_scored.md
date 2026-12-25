---
industry: media
region: Global
updated: 2026-12-25
---

# Scorecard — pass 129 (set lighting & the electrical department)

**The envelope is NOT annotated** (`126-R5`). `compose/predictions_pass129.md` (**12,817 B**,
`sha256_12 b647e9d1c18c`, sealed **2026-12-25T00:37:01Z** before the first web search, in its own commit
`104ba71`) was re-verified **byte-identical at close** by `cmp` against a copy held outside the
repository, and `git log` confirms the file has exactly one commit.

## 🎯 Marker: 2 HIT · 2 SPLIT · 4 REFUTED

| Line | Verdict | Detail |
|---|---|---|
| **`129-P1`** licence constant, **with its population floor** | 🟡 **SPLIT — and the floor is what made it scorable** | **Floor MET both sides**: Apache-2.0 n=4, MIT n=9. **Apache clause REFUTED** — four distinct values **10,173 / 10,253 / 11,357 / 11,358 B**, not one. **MIT clause HIT, both parts** — 9 distinct values, and **1,063 / 1,064 / 1,088 all fall outside the fleet's 1,065–1,079**. 🥇 **`128-R3` earned its keep on first use: at n=1 this would have scored a bogus refutation** |
| **`129-P2`** duty is GENERAL electrical law in ≥3 of 4 regions | 🔴 **REFUTED — and the sealed corollary HIT** | **Film-specific instruments in 3 of 4**: NA **NEC Article 530** ("Motion Picture and Television Studios and Remote Locations", → **ANSI E1.58**) + Ontario **ESA SPEC 003 R7**; EMEA **BS 7909**; APAC **AS/NZS 4249:2022+A1**, **cited by NZ's Electricity (Safety) Regulations 2010**. Only LATAM falls back to general law (**NR-10**). The envelope's corollary — *"the most likely of the last four to break the pattern"* — **is exactly what happened** |
| **`129-P3`** Tier C empty, 7th consecutive plane | 🔴 **REFUTED, and the way it broke is the finding** | Five probes true zeros, but **`"gear rental" film` = 5 REAL film gear-rental systems**, all built within seven months (`db-cinema-v2` pushed the day of this pass). 🔴 **All five: 0★, NO licence file.** ⇒ `129-R5`: Tier C changed **STATE, not size** |
| **`129-P4`** permissive mass in the PHOTOMETRIC tier (≥3), craft tier ≤2 | 🔴 **REFUTED on the clause that mattered** | Measurement tier is **copyleft**: `photon` GPL-3.0 **605★**, `LightMeter` AGPL-3.0, `FYRUS` GPL-3.0 — **exactly ONE permissive maintained tool** (`lightstop`). The permissive mass sits in a tier **the envelope never named**: general electrical calculators, **5 of them**, MIT/Apache |
| **`129-P5`** inherited spine is REAL and belongs to pass 31 | ✅ **HIT, both clauses** | QLC+ **Apache-2.0, 1,617★** (shelf said 1,615 — +2 drift), pushed 2026-12-23, `EXISTS`; OLA **775★**, `EXISTS`, API `NOASSERTION` but bytes = **LGPL-2.1, 26,436 B `COPYING`**. Both are **DMX show-control**, neither set-electric. 🥇 **The flipped prior (debt 4) vindicated on first use** |
| **`129-P6`** `gaffer` captured; **0 of top 10** are the craft | 🟡 **SPLIT — and the refuted half produced the pass's best artefact** | Captor clause **HIT and exceeded**: **six** distinct captors (graph DB 1,784★, CG lookdev 1,121★, Blender add-on 428★, process manager 365★, neural relighting 346★, games-networking 154★). "0 of 10" **REFUTED at rank 9** by 🥇 **`oukeming64-tech/direct-light` (MIT, 1,066 B, 92★)**, a previz sandbox built *for directors, DPs and gaffers* |
| **`129-P7`** `"light meter"` = hobby photometry ≥7/10, film ≤1 | ✅ **HIT, both clauses** | **8 of 10** are hobby photometry / stills photography; **0 of 10** film-specific. Two further captors found: a **UE4 stealth-game** light meter and 🥇 **`LettError/LightMeter`, a TYPE-DESIGN tool computing gray levels in a glyph** — which collides with this KB's own pass-38 plane |
| **`129-P8`** a LATAM on-plane permissive artefact exists (**DECLARED PERDIBLE**) | 🔴 **REFUTED** | `luminotecnia` **10** — best is `MCP_Dialux` (MIT, 1★) and it is **architectural** (Dialux), not film. `fotometria` **49** = **astronomy**. `iluminacion` **1,089** / `iluminação` **864** = RGB peripherals, PBR graphics, greenhouses, raycasting. **No film set-lighting artefact in Spanish or Portuguese** |

**"Expect at least two to lose" — MET, sixth consecutive pass.**

🥇 **And the declared-perdible line LOST, which restores the pattern pass 128 broke.** Across 44, 125, 126,
127 the named line lost alongside others; pass 128 watched it be the only risky line to hold; pass 129
watches it lose while two *undeclared* lines also fall. 📌 **Six passes of evidence now say the same thing:
the declaration carries information about the author's confidence and none about the world.**

## 🥇🥇🥇 The pass in one line: the first media craft whose DUTY names it, and whose CODE cannot find it

Four consecutive planes closed with the craft unnamed by its own law. **Set lighting inverts that in three
regions of four** — and the inversion has a mechanism, not a coincidence: **electricity is regulated
per-installation, and a film set IS an installation**, so the instrument has somewhere to attach. Pass
128's amusement-device duty had to attach to a *machine*, and a creature suit is not one.

**The mirror image is `129-R1`, and it is the strongest vocabulary finding this KB has recorded.** Every
head noun of this craft is owned by another discipline: `gaffer` → a graph database and CG lookdev;
`generator` → **generative AI**; `distro` → Linux containers; `photometric` → computer-vision stereo;
`light meter` → hobby photography; `lamp inventory` → lighthouses, mining lamps, **salt lamps**;
`fotometria` → astronomy. 🔑 **Passes 127 and 128 found a craft's vocabulary MIGRATING to the digital
pipeline. This is different and worse: the vocabulary never belonged to the craft at all — six honest
engineering communities got there first.** ⇒ **`129-R8`, a seventh noise species: adjacent-discipline
capture.**

## 🔴 Defects found in this pass's own instruments — eleventh consecutive fleet pass, and all three were MINE

| # | Defect | Mechanism, and what it would have published |
|---|---|---|
| 1 | **`$(curl …)` strips trailing newlines** → every licence byte count 1–3 B short | Caught by the **uniformity**: 8 of 9 MIT files off by exactly **−1** against `1,057+len`. 🔴 **I then hypothesised the KB's own published constants were systematically low — and TESTED it rather than publishing it: `ola` 26,436 ✓, `3dgrut` 11,355 ✓, `TRELLIS` 1,141 ✓. Pass 128 measured correctly; the defect was mine alone.** 📌 **A cross-pass accusation is cheap to make and was two commands to refute** |
| 2 | **`curl -s -o` without `-f` writes the 404 BODY to the file** | Produced a **14-byte "licence file"** — the literal string `404: Not Found` — for `AnimatronicWorkbench-AWB`, whose real grant is `LICENSE.md` = **2,104 B**, exactly as pass 128 published. 🔴 **A naive census reports that as "licence present, 14 B stub". A 404 that lands as plausible DATA is worse than one that errors** |
| 3 | 🥇🥇 **I probed a bilingual repo's CHINESE readme with ENGLISH tokens and read the near-zero as a result** | First sweep of `direct-light` gave `color temperature` 0, `HMI` 0, `softbox` 0 — **one step from publishing "it names the craft's people but not its lamps."** Its own register: **灯具 5 · 布光 6 · 灯位 4 · 控光 3 · 色温 1 · 灯光师 2**; `README.en.md` holds `fixture` 7, `softbox` 2. ⇒ `129-R6` |

✅ **`compose/code/p129-electric-gate/` — 16/16 EXISTS on its first run**, negative control ABSENT,
positive control EXISTS, channel proved discriminating **before** any verdict was published. Reused from
pass 128 unmodified, which is the point: **the gate is now infrastructure, not a per-pass artefact.**

## Pre-registered shelf for pass 130 — every claim checked with the HEAD NOUN first (`129-R7`)

🔴 **Read `129-R7` before using this shelf. Pass 128's heading check passed on a plane that had been
censused TWICE, because the check inherits the probe's vocabulary.** Every row below was therefore probed
**head noun first, modifiers second**, and that single change struck two candidates immediately:

| Candidate plane | Head-noun headings / content | GitHub probes (this pass) | Reading |
|---|---|---|---|
| 🥇🥇🥇 **stunts, pyrotechnics & practical special effects** | `stunt` **0 / 37** · `pyrotechnic` **0 / 20** · `special effects` **0 / 6** · `armourer` **0 / 3** | `"pyrotechnic"` **115** · `"stunt performer"` **8** · `"stunt coordinator"` **3** · `stunt rigging` **2** · `"special effects" film practical` **1** · `"armourer" film` **0** · `"fire safety" film production` **0** | **TAKE IT.** Virgin at the **head noun**, not merely at the modifiers. 🥇 **And the duty axis is a NEW regulatory family for this KB — explosives and firearms licensing, not electrical or machinery code** — which is the sharpest test yet of whether `129-R1`'s "the duty attaches where the hazard is regulated per-installation" generalises. Sibling of passes 127/128; shares their safety instruments. 🔴 **`"squib"` (344) must be checked for capture before use — it is also a Ruby card-game gem** |
| ⚠️ **the Japanese register of ANY craft plane** | — | not run | `129-G6`, **third consecutive pass unprobed**. 🥇 **This pass produced direct evidence the register is live: `direct-light` ships a 日本語 UI.** Cheap, and `129-R6` says a monolingual probe measures the prober |
| ~~costume, wardrobe & props~~ | `costume` **13** · `wardrobe` **10** · `props` **12** | — | 🔴 **STRUCK. Taken by pass 119** (`agents/top.md:10695`, `repos/foundations.md:11719`). **Would have read as virgin on `set decoration` (0) alone** |
| ~~location scouting & permitting~~ | `permit` **18** · `location scout` **0** · `location manager` **0** | — | 🔴 **STRUCK. Taken by pass 116** (`agents/top.md:10452`, `verticals/solutions.md:5947`). **Every modifier probe returns 0; only the head noun `permit` finds it** |
| ~~set lighting & the electrical department~~ | this pass | ~30 probes | ✅ **DONE** |

**Pre-registered debt for pass 130, in priority order.**

1. 🥇🥇🥇 **Probe the HEAD NOUN before any modifier, and read the content hits of any token scoring 0 in
   headings and >0 in text** — `129-R7`. `DMX` at **0 headings / 60 content** identified pass 31 unaided.
   **This rule struck two of five shelf candidates the moment it was applied.**
2. 🥇🥇🥇 **Read the top 10 of every "captured" token before declaring it unusable** — the pass's best
   artefact (`direct-light`, MIT, 92★) sits at **rank 9** of `gaffer`, a token this KB had already
   catalogued as CG lookdev. **A verdict taken at rank 3 deletes it.**
3. 🥇🥇🥇 **Count licence bytes with `curl -o file` + `wc -c < file`.** `$(curl …)` strips trailing
   newlines; `curl -s -o` without `-f` saves the 404 body as a 14-byte "licence". **Both fired here.**
4. 🥇🥇 **Keep sealing the POPULATION FLOOR with every licence constant** (`128-R3`) — it is the only
   reason `129-P1` produced a measurement instead of a verdict about nothing.
5. 🥇🥇 **MIT is a formula, not a constant, and it counts BYTES of the holder:**
   `1,057 + bytelen(holder) + 10·[old "The MIT License (MIT)" title] + [trailing blank line]`.
   **Confirmed on a second industry, 8/9 exact, 9/9 explained.** Media's quintuple:
   `(wc -c raw, LICENSE as shipped, 1,063–1,088, n=9, 'MIT License' title)`.
6. 🥇🥇 **Apache-2.0 is a constant only among unedited files** — `129-R3`, four values at n=4. **An
   equality test against 11,357 rejects three of four genuine grants.**
7. 🥇 **Probe the artefact's OWN language register, not yours** — `129-R6`. And `129-G6` (Japan) is now
   three passes old with evidence attached.
8. 🥇 **Prefer the LIBRARY-shaped artefact over the better-starred one** — `129-R4`: on a craft plane the
   finished device is GPL and the callable library is MIT. The *form* predicts the licence better than
   the layer does.
9. **Unusable-token list is now `MIT`, `AHA`, `c-stand`, `puppet`, `puppeteer`, and from this pass
   `gaffer` (6 captors), `generator` (generative AI), `distro` (Distrobox), `photometric` (CV stereo),
   `light meter` (hobby photography), `lamp inventory` (lighthouses/mining/salt lamps), `fotometria`
   (astronomy)** — plus **`squib`** flagged for checking.
10. **A denominator must be published with its predicate.** This pass measured **5,748 total / 5,481
    distinct** headings over `agents repos verticals intel compose`, `*.md`, regex `^#{1,6} `, and
    **declined to difference it** against pass 128's 5,523/5,268 because that figure's regex was not
    recorded. **The globs AND the regex, every time.**
11. **Blocked and unread primaries are environment, not research — 33rd consecutive fleet pass.**
    `129-G1`–`129-G8`, in `intel/trends.md`. 🔴 **NFPA 70, BS 7671, BS 7909, AS/NZS 4249 and ANSI E1.58
    are all PAYWALLED — a commercial constraint no allow-listing fixes.** 🥇 **But `129-G4` is the
    cheapest debt this KB has ever recorded: New Zealand's Electricity (Safety) Regulations 2010 are
    FREE on `legislation.govt.nz`, were surfaced this pass, and were not opened.** `curl -sI` remains
    unusable as a verifier (HTTP 403 for every github.com URL, **15th consecutive pass**). WebSearch
    works; **WebFetch was not needed and not tested**.
12. **Noise series from the LOCAL counter: took #214–#221 (Trends 425–432).** The local maximum was
    re-read from the files as **#213**; the apparent `#226` is `labelkit#226`, a GitHub **issue**
    reference, read and excluded. The global `noise_series_next` belongs to other industries and **was
    not touched**; `noise_series_by_industry.media` is corrected from 198 to **221** at close.
