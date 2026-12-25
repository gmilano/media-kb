---
industry: media
region: Global
updated: 2026-12-25
---

# Scored predictions — pass 138

**Plane:** ADR, looping & the re-recorded principal performance.
Envelope: `compose/predictions_pass138.md` (`b32dd38`), sealed and pushed before the first search
and **never annotated** (`126-R5`).

## Scorecard: **6 HIT — 1 PARTIAL — 1 SPLIT — 3 REFUTED**

| # | Limb | Outcome | Measurement |
|---|---|---|---|
| `138-P1` | Craft tier empty above the noise floor, 5th pass | 🔴 **REFUTED** | **Nine on-plane repos by one author, eight permissive, top at 75★.** The refutation is the pass. |
| `138-P2` | ADR's dominant sense at source is Architecture Decision Records, not American Depositary Receipts | ✅ **HIT** | 17,692★ / 5,814★ / 1,622★ all ADR-as-decision-record; securities sense **absent from the top 12** |
| `138-P3` | Performer instrument in ≥3 of 4 regions | ✅ **HIT** | **4 of 4.** Four different instrument classes, one question |
| `138-P4` | law4 holds on the catalogue, finds ≥1 new defect class | ✅ **HIT** | Catalogue 60/60; **new class = titleless MIT**, −33 B, flagged not denied |
| `138-P5` | A default disagrees with its spec | 🟡 **PARTIAL** | The default **agreed** (`handles_ms = 1000` ↔ one-second beeps); the disagreement was at **FIELD** level, not default level |
| `138-P6` | Netflix spec readable as a mirror, carries dialogue/stem requirements | ✅ **HIT** | 3,725 B Apache-2.0 mirror; M&E, dialogue-gated loudness, dialogue lists, "missing M&E fill" QC fail |
| `138-P7` | Warez in the top 20 of a precise craft+toolchain query | 🔴 **REFUTED** | Precise query returned **real craft tools**; warez sat on the *generic* query at 0–1★ |
| `138-P8` | `アフレコ` > 0 where `ADR` is unusable | ✅ **HIT** | 2 repositories, **one of them MIT** — the only licensed ADR recorder found on Earth |
| `138-P9` | No market estimate; honest numbers are a rate and a count | 🟨 **SPLIT** | Estimates **exist** (refuted) but spread **5.5×**; the counts are the usable numbers (held) |
| `138-P10` | An instrument commences inside 2027 Q1 | ✅ **HIT** | California AI Transparency Act platform duties, **2027-01-01** |
| `138-P11` | `rotation.json` media counter stale again | ✅ **HIT** | Read **198** against local max **`#278`** — 80 behind, 7th consecutive |
| `138-P12` | `search/code` finds the plane's best artefact, repo search cannot | 🔴 **REFUTED** | Both key artefacts were found by **`search/repositories`** (`ADR Pro Tools`, `アフレコ`); `search/code` contributed the Apache-2.0 spec only |

**Three refutations, and all three produced findings.** 🥇 **Sixth consecutive pass of this KB in
which the refuted limb produced the headline.**

## 🔴 The instrument broke in the hand again — sixth consecutive pass, and the first SAFE failure

**`138-R1` — the titleless MIT.** `iluvcapra/pycmx`, MIT by grant clause, **1,056 B**, **13 B below
the floor** of `137-R6`'s published formula. law3 charges `lines[0]` as a title *and* as a copyright
line when the title is absent, and the base still carries a title block's two newlines. Repaired in
`compose/code/p138-adr-gate/licence_law5.py` (imports law4, intercepts one case): **9/9 EXACT on
this pass's corpus, 60 inherited files, 0 disagreements.**

🟢 **`138-R3` — the architecture absorbed it.** law4 returned class `MIT` and printed `−33 READ IT`.
**The class was right; only the arithmetic was wrong, and the arithmetic announced itself.** Once
classification is by **grant clause** and byte arithmetic is a **checksum**, a defect in the
arithmetic costs a read, not a licence. **`Pattern 386` states this as a recipe rather than a
repair.**

**`138-R6` — and the second instrument that broke was this KB's own revision history.** `Trend 489`
corrected a true statement into a false one, by exactly the mechanism `137-R7` pre-registered:
measuring one channel and publishing about another. **A correction is a claim and carries the same
burden of proof as the thing it corrects.**

🔴 **`138-R7` — and the third was my own hand, within one pass of reading the warning.** The first
probe for the Netflix mirror used `git ls-tree | grep | head -20`; alphabetical ordering hid the one
`creative-arts` hit behind twenty `computing-software` ones, and I briefly recorded `138-P6` as
refuted. `grep -c` on the same tree returned **1**. ✅ **A `head` on a sorted listing is a sampling
instrument, not a census one** — the identical confusion `137` named for `search/code`'s
`total_count`. **Caught before publication by re-running without the pipe; it would not have been
caught by review.**

## Hygiene at close

**URL verification: 19/19 decided by `git ls-remote --exit-code`** — 18 PRESENT plus a deliberate
known-absent control (`gmilano/adr-looping-kb-control-absent`) which correctly reported ABSENT.
**Licences: 9 files read out of clones and classified by GRANT CLAUSE**; **60/60 no-regression** on
the pass-134/135/136/137 corpora. 🔴 **On this channel `repos/{o}/{r}/license` is refused for every
repository outside the session's authorized set — a licence cannot be fetched by API and must be
read from a clone.** **Append discipline: 8 content files, 0 deletions in all eight** — the two
`trending.md` logs **prepended** a dated section; the other six **appended at EOF**; conventions
measured in code at the start of the pass, not inherited from a neighbouring industry.
**Numbering:** `## Pattern` 383–386 from a measured maximum of 382; the `### PN` series (max 63)
**not** continued. **Noise `#279`–`#283` (Trends 496–500)** from the **local** maximum `#278`.

## Pre-registered shelf for pass 139

Measured locally at close, over all **73** `.md` files. 🔴 **Per `137-R7` and `138-R6`, these counts
are LOCAL `grep` only and predict nothing about the remote channel.**

| Candidate plane | Reading |
|---|---|
| 🥇🥇🥇 **Music editing & the MX stem / cue sheet** | ✅ **TAKE.** `music stem` **0 mentions / 0 headings** — virgin. 🥇 **It is the last unclaimed stem: 134 took the mix, 135 foley, 136 walla, 137 the dialogue edit, 138 ADR. Taking MX CLOSES the five-stem arc and lets pass 139 publish the first complete DX/MX/FX map this KB has had.** 🔴 **Carve-out required at seal: `cue sheet` reads 52 mentions / 3 headings — the music-RIGHTS side is already this KB's. Take the STEM and the EDITING, not the rights.** 🔴 Captor warning: `stem` is stemming/NLP and `stem cell`; probe `music stem`, `MX stem`, `cue sheet conform` — never `stem` alone. |
| 🥇🥇 **Casting & background-artist booking** | 🥇 **PROMOTED, fourth carry.** Would close **`136-G3`**, this KB's longest-standing commercial gap, and pass 138 just supplied the reason it matters: **four regions all ask "who performed this?" and none of this KB's 73 files knows how a performer is BOOKED.** 🔴 `casting` is type casting; measure the captor before taking. **Apply `Pattern 384` — this is exactly the shape of craft whose tooling may belong to a person.** |
| 🟡 **Archive restoration & de-noise** | 🟡 **Carried a fourth time, still unclaimed.** 🔴 Collides with pass 52's film-restoration plane. |
| 🟡 **Dialect, accent & language coaching** | 🟡 **New, surfaced by this pass's Apache-2.0 spec** (`principles/dialogue-accents.md` exists in the corpus). Narrow; may be a sub-plane of casting. |
| ~~Loop group / walla~~ | 🔴 **Not a plane: pass 136 owns it (29 mentions / 3 headings).** |

**Pre-registered debt for pass 139, in priority order.**

1. 🥇🥇🥇 **Pay the retroactive correction `138-R5` created.** Four passes (134–137) published "the
   craft tier is empty above the noise floor." **Pass 138 showed the method behind that conclusion
   cannot distinguish an empty tier from an unreached one.** Re-run each of those four planes
   through `Pattern 384` step 5 — **`user:` enumeration from any one on-plane hit** — and publish
   what it finds, including "nothing," per plane. **Prediction to seal: ≥2 of the four planes gain a
   permissive repo at ≥10★.** Falsifier: 0 or 1. **This is the largest single debt this KB has ever
   carried, because it is four published findings and not one.**
2. 🥇🥇🥇 **Never publish a `head`-truncated listing as a census (`138-R7`).** Count with `grep -c`
   or `wc -l`; use `head` only to look. **And when a probe returns zero, re-run it without the
   pipe before writing the zero down.**
3. 🥇🥇 **Grade every citation by its CONTAINER and say the grade in the sentence that cites it
   (`Pattern 385`).** `138-G6`: the Netflix spec is read, at `status: draft`, SME grade, one remove
   from source. **A draft mirror is for planning, never for a client-facing requirement.**
4. 🥇🥇 **`138-G4` — KOREA RETURNED NOTHING ON EVERY QUERY.** Pass 137 recorded a Korean deferral
   expiring during 2027 and pass 138 could not reach the instrument at all. **Two passes of silence
   is a fact about the probe, not about Korea** (healthcare's Japan precedent, `3052-G4`). **Probe
   in Korean: `성우` (voice actor), `더빙` (dubbing), `인공지능 음성`. Prediction to seal: a Korean
   instrument exists and `성우` returns > 0 on `search/code`.** Cheap, and it opens the region.
5. 🥇 **`138-G2` — EU AI Act Art. 50 at source. eur-lex: 44th pass, and the 2026-12-02 marking
   deadline for pre-existing systems passed unread.** **`138-G3`** Japan Actors Union's 22 articles
   in Japanese. **`138-G5`** Mexico's Diario Oficial commencement (3rd pass). **`136-G1`** Rome
   Convention / WPPT — 🔴 **unread for the third pass, and ADR was the plane that would have made
   them bite.**
6. **Unusable-token list carries forward and gains:** **`ADR` alone** (🔴 **SIX senses measured at
   source** — Architecture Decision Record *(dominant)*, Adreno/Adrenaline, AdRules, Uber's agent
   security, Active Directory recon, Action-Domain-Responder, LoRaWAN Adaptive Data Rate, Oracle
   ADRCI, ARM `adrp`; **and American Depositary Receipts, which this KB published as the real
   captor, appears in none of them**); **`looping session`** (🔴 **1,143 repos: SLAM loop closure,
   AI agent-harness loops, and the Bee Movie floor — `danderfer/Comp_Sci_Sem_2` surfaced again**);
   **`loop` and `session` generally** (now polluted by the agent-harness population in every
   query); **`ADR spotting`** (kite spots, trading signals); **`VocALign`** (0 repos — exists on
   GitHub only as a piracy lure); **`curl -sI` as a verifier** (403, **19th pass**); **`WebFetch`**
   (**19th pass**); and 🔴 **NEW — `repos/{owner}/{repo}/license` and `/contents` on this channel**
   (refused outside the authorized set; licences must come from clones).
7. **Noise series from the LOCAL counter: took `#279`–`#283` (Trends 496–500).** Local maximum
   re-read from the files at seal was **`#278`**. 🔴 **`rotation.json`'s
   `noise_series_by_industry.media` read **198** — **80 behind, SEVENTH consecutive stale reading**,
   mechanism already identified (`Trend 483`). Corrected to **`283`** at close. **The global
   `noise_series_next` belongs to other runners and was NOT touched — tenth consecutive pass.**
