---
industry: media
region: Global
updated: 2026-12-25
---

# Scored — pass 137 (dialogue editing & the M&E / split-track deliverable)

Envelope: `compose/predictions_pass137.md`, sealed and pushed as `3a9e7ab` **before the first web
search of this pass**. `126-R5`: the envelope itself was never annotated.

## Scorecard: **5 HIT — 2 PARTIAL — 4 SPLIT — 1 REFUTED**

🥇🥇🥇 **Sixth consecutive pass in which the REFUTED and SPLIT limbs produced the findings and the HITs
produced the content.** All five HITs (`P1`, `P2`, `P3`, `P5`, `P8`) confirmed what the plane looked
like and are now written into `intel/market.md`. **Every one of the pass's five findings came from a
limb that failed**: `137-R2` from `P12`, `137-R4` from `P7`'s asymmetry, the grep-does-not-transfer
rule from `P10`, and the captor-is-a-population correction from `P11`. **`136-R6` holds: do not
optimise the hit rate.**

| Limb | Verdict | Measured |
|---|---|---|
| `137-P1` no statute names the M&E / split-track / dialogue stem | ✅ **HIT**, and stronger than written | **Three of four regions exclude it by EXPLICIT CARVE-OUT, not oversight**: NY exempts "language translation of a human performer" by name; EBU Tech 3343 names the M&E version in order to exempt it from the loudness duty; Korea's Art. 31 binds providers, not the user who is the post house. |
| `137-P2` buyer's delivery spec is the instrument in all 4 regions | ✅ **HIT** | Netflix *Sound Mix Specifications & Best Practices* **v1.6** (−27 LUFS ±2 dialog-gated, −2 dBTP, LRA ≤18); **AS-11 UK DPP** (EMEA); ATSC A/85 (NA/JP −24 LKFS); DTV+/ARIB (BR/JP). Pass 133's shape, not pass 134's. |
| `137-P3` Mexico is the only instrument reaching the dialogue stem | ✅ **HIT** | **Art. 29, Ley Federal de Cine y Audiovisual**: dubbing of foreign works by **natural persons only**. No other region reaches it. |
| `137-P5` no market size; honest numbers are a spec version + a rate | ✅ **HIT** | **Netflix spec v1.6** and **1–1.4 h of dialogue editing per minute of material** 🔴 (a 2021 forum estimate — a duration, not a price). Segment sized four ways at a **1.33× spread for the same base year**. |
| `137-P8` `search/code` finds what `search/repositories` cannot; `skills-library` carries a dialogue/M&E doc | ✅ **HIT**, emphatically | `sound-design/dialogue-editing.md` (10,658 B, `version: 3`), **`sound-design/m-and-e-mix.md`** (`version: 2`), `dialogue-denoise/-declick/-mix-master`, `encode-delivery/netflix-delivery-spec.md`, **`encode-delivery/as-11-dpp-delivery.md`**, `editorial/as-broadcast-dialogue-list.md`. **Fifth fleet reproduction of `136-R1`.** |
| `137-P4` EMEA binds via a STANDARDS BODY | 🟡 **PARTIAL** | It is a **three-layer stack**, not one class: **Ofcom** (regulator) → **the DPP**, a BBC/ITV/C4 *buyer consortium* → **AS-11** (AMWA/SMPTE) → **EBU R128** (standards body, loudness only). The standards body supplies the numbers; the **buyer consortium** supplies the duty. |
| `137-P6` the commercial tier is QC, not dialogue-editing tools | 🟡 **PARTIAL** | QC tier real and named (**Baton, Vidchecker, Aurora**, broadcaster portals) — **but the proprietary dialogue-editing tool market is also large**, and this pass proved it by an unintended route: **those products are the subjects of the warez lures that dominate the plane's star ranking.** The tool market's existence was proved by its pirates. |
| `137-P7` craft tier empty above 10★ | 🔶 **SPLIT — and the split IS the pass's structural finding** | ✅ **Craft half HOLDS**: editing/prep/QC at ≥10★ = **zero** (FinalPass 1★, gaudio 1★). 🔴 **Separation half FAILS**: `arbazsiddiqui/voxlock` **229★**, `kwatcharasupat/bandit` **192★**, both Apache-2.0. => **Open source can take a mix APART (frozen, academic) and CHECK a stem set (live, practitioner), and cannot MAKE one. That gap is the commercial story.** |
| `137-P9` permissive supply is the INTERCHANGE FORMAT, ≥3 already catalogued | 🔶 **SPLIT** | ✅ **Second half HIT**: ≥3 already catalogued — OpenTimelineIO, `pyaaf2`, `skills-library` (pass 136) and **`FinalPass`, which had sat in pass 134's licence corpus for three passes unplaced.** 🔴 **First half REFUTED**: the plane's most useful permissive artefact is **a craft tool (FinalPass), not a format.** The prediction had the right inventory and the wrong thesis. |
| `137-P11` the `dialogue editing AI` captor is stable | 🔶 **SPLIT** | ✅ **Class stable** — rank 1 is still game-dialogue (`nagidev/DialogueNodes`, **545★**, MIT, Godot). 🔴 **Occupant changed**: pass 136's `koronto11/ludo-npc-ai` fell **104★ → 91★ (−13) and rank 1 → rank 5**. => **On this plane the captor is a POPULATION, not a project. Naming the repository was the error; naming the mechanism was correct.** |
| `137-P12` ≥1 byte anomaly resolving to typography or rider, law3 classifies it correctly, no regression | 🔶 **SPLIT — and this is the pass's largest finding** | ✅ **Anomaly found**: `bandit` at **−452 B**. 🔴 **Resolves to NEITHER typography NOR rider but a THIRD class** — the **unrendered cookiecutter template**: the appendix still holds `{{ year }}` / `{{ organization }}`, so **the file names no licensor** (`137-R1`). 🔴 **And "law3 classifies correctly" is REFUTED outright** — see `137-R2`/`137-R3` below. |
| `137-P10` `DME` behaves at source as it does locally: ≥8/10 off-plane via `readme`/`amendment` | ❌ **REFUTED, and usefully** | `DME stem` on `search/repositories` = **TOTAL 1, and it is ON-PLANE** (`gaudiolab-mcp`, MIT, named DME-separation models). **The locally-measured captor did not appear at source at all.** => **`137-R7`: a captor measured with `grep` does not transfer to the remote channel. `grep` matches SUBSTRINGS (`readme`, `amendments`), the search index matches TOKENS. A local self-capture measurement predicts local noise only — it must not be published as a prediction about the channel.** 🥇 **The pass's cheapest finding and it falsified an inference this KB has made at seal for several passes.** |

## 🔴 The instrument broke in the hand again — fifth consecutive pass

**`137-R2` — `licence_law3.py` reports three of THIS KB's own catalogued BSD foundations as granting
nothing or unknown.** Every BSD file contains `All rights reserved`; law3 matches only MIT's and
Apache's grant clauses, so its reservation guard fires. Measured on rows `repos/foundations.md` has
published since pass 1: **`openexr` → PROPRIETARY/"GRANTS NOTHING"**, `OpenColorIO` → UNKNOWN,
**`Netflix/vmaf` → UNKNOWN** (it is BSD-2-Clause-**Patent**, with an express patent grant — *stronger*
than plain BSD). ✅ **The ROWS were right; the INSTRUMENT was wrong** — pass 136's OpenVoice shape.
🔴 **`135-R1` reproduced on a different licence family, in the direction that UNDER-grants: a team
acting on law3's output walks away from Netflix's VMAF.**

**`137-R3` — BESPOKE was defined and unreachable.** `Fraunhofer-IIS/mpeghdec` grants royalty-free
copyright and withholds **all** patent claims (Via LA pool). law3: PROPRIETARY/"grants nothing" —
right flag, wrong reason, and the reason is the whole commercial point, because **Brazil (DTV+,
2025-08) and Japan (ARIB, 2025-03) have both standardised on MPEG-H.**

**Repaired in `compose/code/p137-stem-gate/licence_law4.py`**, which **imports law3 and intercepts only
its two defects**, so no-regression holds *by construction*. Verified anyway: **36 prior files, 0
disagreements.** 📌 **A repair that extends rather than replaces is the first one in five passes that
cannot regress what it inherited.**

## Hygiene at close

**URL verification: 16/16 decided by `git ls-remote --exit-code`** — 15 PRESENT plus a deliberate
known-absent control (`gmilano/dialogue-editing-kb-control-absent`) that correctly reported ABSENT.
**Licences: 12 files read out of clones and classified by GRANT CLAUSE**; **36/36 no-regression** on
the pass-135/136 corpora. **Append discipline: 8 content files, 836 insertions, 0 deletions in all
eight.** **`table_hygiene.py`: 70 files, 14,405 data rows, 0 empty rows, 0 header-as-data.** **Placeholder
scan: 0 introduced by this pass** (the pre-existing `| Nombre | Repo | Licencia |` headers all carry
their `|---|` separators and are legitimate table headers; the two `Por completar` hits are this KB
quoting its own historical defect). ✅ **The two trending logs were checked for byte-identity and are
distinct — the pass-135 defect did not recur.**

## Pre-registered shelf for pass 138

Measured locally at close, over all 70 `.md` files:

| Candidate plane | Reading |
|---|---|
| 🥇🥇🥇 **ADR, looping & the re-recorded principal performance** | ✅ **TAKE.** `ADR recordist` **0 mentions / 0 headings** — virgin. It is the one remaining element of the DX stem and it has been **explicitly carved OUT by passes 134, 136 and 137**, so the reservation is deliberate and three passes old. 🥇 **It is also where the duties actually bite**: Mexico's Art. 29 ("performed by natural persons") and SAG-AFTRA's par-with-human clause both attach to the *re-recorded principal performance*, not to the mix. 🔴 **Captor already measured and corrected in pass 136's debt #7: `ADR` = American Depositary Receipts (`"group ADR"` = 2,948, stock tickers), NOT the Adreno/Adrenaline substring pass 134 named. Probe `ADR recording`, `looping session`, `ループ` — never `ADR` alone.** |
| 🟡 **music editing & the MX stem / cue sheet** | 🟡 **CARVE-OUT, partially owned.** `music stem` **0/0** is virgin, but **`cue sheet` reads 52 mentions / 3 headings** — the music-rights side is already this KB's. Take the **stem**, not the sheet, and say so at seal. |
| 🟡 **casting & background-artist booking** | 🟡 **Carried a third time.** `casting director` 4, `background artist` **0/0**. Would close **`136-G3`**, the longest-standing commercial gap. 🔴 `casting` is a programming term (type casting): expect a severe captor; measure before taking. |
| 🟡 **archive restoration & de-noise** | 🟡 **Carried a third time, still unclaimed.** `archive restoration` 0/0, `de-noise` 3. 🔴 Collides with pass 52's film-restoration plane — apply the tenth term. |
| ~~audio description~~ | 🔴 **Not a plane: `audio description` reads 87 mentions / 7 HEADINGS. Already covered.** |

**Pre-registered debt for pass 138, in priority order.**

1. 🥇🥇🥇 **Stop publishing a local `grep` measurement as a prediction about the remote channel
   (`137-R7`).** `grep` matches substrings; the search index matches tokens. Self-capture measures THIS
   KB; it does not measure GitHub. **Either probe the channel at seal or label the limb as local-only.**
2. 🥇🥇🥇 **Run `licence_law4.py`, not law3, and run it over this KB's OWN catalogued rows before
   trusting it on new ones (`137-R2`).** The defect was found only because this plane's foundational
   repo happened to be BSD. **Audit the catalogue with the instrument before auditing the world.**
3. 🥇🥇 **Check a tool's DEFAULT against the standard it implements (`137-R4`).** This KB has catalogued
   hundreds of tools by licence and push date and has **never once** compared a default to its spec.
   The first time it did, it found a **20 dB** gap. **Add it to the census: licence, push date, and
   now DEFAULTS-VS-SPEC.**
4. 🥇🥇 **Read a buyer spec at source, once.** 🔴 **`137-G7`: the Netflix and Amazon partner specs have
   NEVER been read by this KB**, across 137 passes, though they are the binding instrument in its
   largest region. Every Netflix number published here is secondary-grade. **`WebFetch` unusable (18th
   pass), `curl -sI` unusable as a verifier (18th pass)** — but pass 136 (healthcare's `3052-R7`, fleet)
   showed primary text can survive as a **MIRROR inside an open repository**. `skills-library`'s
   `netflix-delivery-spec.md` is exactly such a mirror and was **not read this pass. Read it.**
5. 🥇 **`137-G1` — ARIB and ABNT/SBTVD at source.** `137-R5` and two regional readings rest on a vendor
   page. **`137-G2`** Mexico Art. 29 commencement. **`137-G3`** Canada, **third** consecutive pass.
   **`137-G5`** Japan Actors Union guideline. **`136-G1`** Rome Convention / WPPT — **this was the plane
   where the dialogue stem would have made them bite, and they went unread again.**
6. **Unusable-token list carries forward and gains:** **`DME`** (🔴 **locally** a substring of `readme`
   /`amendment`, 1,100 hits, 0 as a whole word — **but see `137-R7`: it is NOT a captor at source**),
   **`M&E` alone** (captures "Media & Entertainment", this KB's own name — 23 of 114 local hits),
   **`banda internacional`** (the real Brazilian term for the M&E track: **4 repositories on Earth, 0
   on-plane**, and `search/code` returns Spanish **BOE legal dumps**), **`dialogue editing`** (260
   repositories, 0 on-plane; captor is a *population* of game-dialogue tools, not a project), and
   🥇 **a NEW result floor, distinct from the Bee Movie floor and the installer farm: the WAREZ FLOOR**
   — `steinberg-nuendo-14` 401★, `audio-ease-altiverb-7` 265★, `premiere-pro-for-windows-basic` 109★,
   two `iZotope-RX` shells. **Mechanism: on a craft plane the lure impersonates THE CRAFT'S OWN
   TOOLCHAIN, so naming the craft more precisely yields MORE lures.** Subtract before counting.
7. **Noise series from the LOCAL counter: took `#275`–`#278` (Trends 492–495).** Local maximum re-read
   from the files at seal was **`#274`**. 🔴 **`rotation.json`'s `noise_series_by_industry.media` read
   `198` — **76 behind, SIXTH consecutive stale reading**, mechanism already identified (`Trend 483`):
   every runner serialises the whole file from its own copy and clobbers the other industries' fields.
   Corrected to **`278`** at close. **The global `noise_series_next` belongs to other runners and was
   NOT touched.**
