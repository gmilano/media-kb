---
industry: media
region: Global
updated: 2026-12-23
---

# Scorecard — pass 127 (grip, rigging & dolly)

**The envelope is NOT annotated** (`126-R5`). `compose/predictions_pass127.md` (6,587 B,
`sha256_12 50f5bd914192`, sealed 2026-12-23T15:35:39Z before the first search) was re-verified
**byte-identical at close** by `cmp` against a copy held outside the repository.

## 🎯 Marker: 4 CLEAN HITS · 1 SPLIT · 2 REFUTED · 1 LOST (declared)

| Line | Verdict | Detail |
|---|---|---|
| **`127-P1`** machine tier populous, craft tier single-digits-or-zero | ⚠️ **SPLIT — axis right, population wrong** | Machine tier ✅ **232 `camera slider` repos**. Craft tier is **not empty: it MIGRATED.** Every permissive artefact bearing grip vocabulary moves a **virtual** camera |
| **`127-P2`** duty occupational, not film-specific, in ≥3 of 4 regions | ✅ **HIT, exactly 3 of 4** | EMEA ✅ (LOLER/PUWER/L113, nothing film-specific found) · APAC ✅ (model WHS falls code; LPA guides are industry) · LATAM ✅ (NR-35, zero audiovisual mention) · **NA is the exception** and even there the instruments are **guidance or tax-credit conditions**, never statute |
| **`127-P3`** Tier C empty, fifth consecutive plane | ✅ **HIT** | No open vertical for grip equipment, rigging documentation or lift-safety records. 🥇 **But the incumbent is excellent for the first time in four planes** — Braceworks is a mature category king |
| **`127-P4`** permissive mass in structural analysis; drawing layer not | ✅ **HIT, both clauses** | `JWock82/PyNite` **MIT, 807★, pushed 2026-12-19**. Drawing/plot layer: Braceworks and SkyCiv proprietary, `rigging plot in:name` = **0**, RigMechanix unverifiable |
| **`127-P5`** inherited `key grip` 1 is this KB's own probe record | 🔴 **REFUTED — and the refutation is the pass's cheapest finding** | The hit is `intel/market.md:4269`, a **WorkSafeBC guideline naming the key grip as the qualified supervisor.** All three inherited zeros **stayed zero**, because pass 126's shelf already lived outside the grepped content set |
| **`127-P6`** Apache-2.0 reproduces 11,357 B raw | 🔴 **REFUTED** | **11,358 · 11,324 · 11,323** measured; **11,357 absent.** The sealed corollary over-delivered: the differences are 1 B of newline, 34 B of title centring, and a **0-byte revision marker** |
| **`127-P7`** non-`main` default ≥10 %, expected >18 % | ✅ **HIT, by a wide margin** | **12 of 27 — 44.4 %.** And the figure is diagnosed, not just recorded: it tracks **cohort vintage** |
| **`127-P8`** a LATAM-origin on-plane artefact exists (DECLARED PERDIBLE) | 🔴 **LOST — by a NEW mechanism** | One Spanish-language candidate, `DaFe1234/ProyectoSliderCamaras`: **no README, no owner location, `NOASSERTION` — unplaceable, not absent.** Pass 126 lost this line with *zero* candidates |

**"Expect at least two to lose" — MET, fourth consecutive pass** (`127-P5`, `127-P6`, plus the declared
`127-P8` and a split). 🥇 **And the declared-perdible line lost while two undeclared ones also lost, so
"naming the line you expect to lose does not localise the loss" REPRODUCES A FOURTH TIME** (44, 125, 126,
127). It is now a property of the method, not an observation about it.

## 🥇🥇🥇 The two refutations were worth more than six hits

**`127-P5`** was sealed to *catch* pass 126's contamination mechanism in advance. Refuting it produced two
rules instead of one confirmation:

- **`127-R4`** — an inherited probe value of **1** is a **citation to read**, not noise to clear. The
  plane's single most load-bearing regulatory sentence was already in this KB, filed under pass 124's
  plane, and the shelf had logged it as residue.
- **`127-R5`** — probe-log contamination is a property of **which file the zero lands in**. Pass 126
  declared the defect *fleet-wide and monotonic*; measured, its own shelf was already safe (outside the
  grepped set) and the thing that actually contaminated was **its essay about the defect**
  (`animal welfare`: **1 → 15**). **The honest practice was never the problem; the write-up is.**

**`127-P6`** was sealed with the triple `126-R1` demanded and still failed, because the triple is short a
term. **`127-R3`: the fingerprint is `(normaliser, unit, value, UPSTREAM REVISION)`**, and the fourth term
weighs **zero bytes** — `[]` versus `{}` in the appendix placeholder marks which revision of the Apache
text you hold, and no byte count can see it. **This corrects a rule two industries had already published.**

## 🔴 Instrument defects found this pass — and the first one was mine, before any gate ran

| # | Defect | Where it was caught |
|---|---|---|
| 1 | 🔴 **The first probe run used `grep - richo` (a typo) and reported 45,136 hits for all ten terms** — a uniform, implausible number that was obviously the file's total line count | Caught by **reading the output**, not by a gate. 📌 **An identical value across unrelated probes is never data** |
| 2 | **GitHub code search has no phrase operator — reconfirmed.** `"key grip"` returned **12,672**, with top hits `cdipaolo/sentiment` and `gilbutITbook/006975` | Pass 124 published this; it was re-measured rather than assumed, and the channel was abandoned for `in:name` + content grep |
| 3 | **`search/repositories` 422s on two live repositories** (`sempex/openslide`, `ritchie46/anaStruct`) | Pass 126's debt 6, reproduced **twice in one census** |
| 4 | **`c-stand` is unprobeable** — hyphen stripped, absorbed as the suffix of `*-coding-standard` (25,477 hits) | Caught by reading the top five hits before writing a row |
| 5 | **Two slugs have no README and no description** (`belisoful/GripTruck`, `zy13027/Stage_Wire_Rigging`) | Recorded as **unreadable**, not as findings |

### And three more, all inside the audit gate itself — ninth consecutive fleet pass

The gate's first run reported **3,189 reds**. **All 3,189 were the gate's.** The data had none.

| # | Gate defect | Mechanism |
|---|---|---|
| 6 | 🔴 **`C3`'s section extractor swept 3,180 slugs out of the whole KB** | `awk` range state **persisted across concatenated files**: `agents/top.md` opened the range at its pass-127 heading near EOF and nothing closed it, so every later file was swept in wholesale. 📌 **Fix: `FNR==1{p=0}`. Any multi-file `awk` range needs it** |
| 7 | 🔴 **`C8` compared a multi-line string to an integer** | `grep -c` over many files prints **one count per file**. 📌 **Fix: `grep -hc … \| awk '{s+=$1}'`** |
| 8 | 🔴 **`C2` flagged every table in the repository (3,000+)** | `-{3,}` was listed as a placeholder alternative, but `\| --- \| --- \|` **is markdown's separator syntax.** The gate meant to catch em-dash placeholders caught the separators instead |
| 8b | 🔴 **`C2` then flagged 7 vertical-table ROW LABELS** (`\| Licence \| … \|`, `\| Repo \| … \|`, `\| Model \| … \|`) | **Pass 126's `C16` false positive, reproduced on a different gate.** 📌 **Fix, and it confirms `leg-3047-R5` a second time: the discriminant is THE NEIGHBOURING LINES, never the first cell.** A header-shaped row is a defect only when it *opens* a table — i.e. the line above is not itself a row — and has no separator beneath it |

🥇 **`127-R9`: a gate whose first run returns thousands of reds has not found thousands of defects; it has
found one defect in itself.** The ratio is the signal. 📌 **Three of the four gate defects were
range/aggregation errors in shell plumbing rather than domain logic, which is where this fleet's gate bugs
keep living.** ✅ **Final: AUDIT 33 GREEN · 0 RED, with SEVEN negative controls — four that must fire, two
that must NOT fire (a real header with a separator; a vertical-table row label), and one structural.**

🥇 **Defect 1 is a new class for the fleet's hygiene list and it was not a gate's catch: the instrument
returned a confident, uniform, wrong number.** 📌 **`127-R8`: when every probe in a batch returns the same
value, the predicate is broken — assert variance before reading results.**

## Pre-registered shelf for pass 128 — probes measured THIS pass, every non-zero READ

| Candidate plane | Probes measured this pass | Reading |
|---|---|---|
| 🥇🥇🥇 **hair, make-up & prosthetics** | Still unprobed here; `cosmetic` remains on the permanent veto list; **pass 126 also shelved it** | **TAKE IT.** Probe the practitioner (`prosthetic makeup`, `hair stylist`, `Local 798`), never the material. 🔴 **Re-measure before sealing (`3047-R2`) and check `intel/market.md` for an existing citation FIRST (`127-R4`)** |
| 🥇🥇 **animatronics & creature effects** | Inherited `animatronic` **2**, `creature effects` **1**, both read by pass 126 as theme-park maintenance | 🥇 **Promoted further by this pass**: `patch-gg/anymove` (**826★ Apache-2.0**, pushed 2026-11-13) joins the animal plane to the camera-move plane, and the synthetic-fixture tier should be probed for it |
| ⚠️ **electric / gaffer & lighting** | `gaffer film in:name` = **0** (measured here, true zero) | Adjacent to this plane and shares its safety instruments. **The zero is on the compound; probe `lighting technician`, `DMX rigging`, `Local 728`** |
| ~~grip, rigging & dolly~~ | 20 probes; 5 true zeros; every non-zero read and classified | ✅ **DONE — taken this pass** |

**Pre-registered debt for pass 128, in priority order.**

1. 🥇🥇🥇 **Detect and quarantine the SYNTHETIC-FIXTURE tier before counting** — `127-R1`. Paired
   `bugNNN_red`/`bugNNN_green` branches + an annotation-task description + 0★. **Two of this plane's four
   most on-topic repositories were fixtures; counted naively they overstate the plane's health by 50 %.**
2. 🥇🥇🥇 **Read the hit behind an inherited count of 1 before classifying it** — `127-R4`.
3. 🥇🥇🥇 **Publish a licence constant as the QUADRUPLE** `(normaliser, unit, value, upstream revision)` —
   `127-R3`, superseding `126-R1`.
4. 🥇🥇 **Put probe logs outside the grepped content set, and the ESSAY about them too** — `127-R5`.
5. 🥇🥇 **When the duty's subject differs by region, the variation is a DATA MODEL variation** — `127-R7`.
   Four regions, four primary keys. Price accordingly.
6. 🥇 **Assert variance across a probe batch before reading any result** — `127-R8`.
7. 🥇 **Read the branch name, not just the branch count**, when reporting non-`main` defaults — `127-R6`:
   vintage and fixture structure are different phenomena in the same statistic.
8. **Unusable-token list is now `MIT`, `AHA`, `c-stand`** — and the mechanism of the third is **hyphen
   stripping plus suffix absorption**, which is new.
9. **A hardware licence needs a row in the taxonomy** — `127-R2`. `CERN-OHL-S-2.0`, **13,276 B**, appeared
   twice. A software-only SPDX reading files it as "some copyleft" and loses that it reciprocates over
   *designs*.
10. **Blocked and unread primaries are environment, not research — 31st consecutive fleet pass.** `127-G1`
    through `127-G8` are recorded in `intel/trends.md`. 🔴 **The highest-value unread artefact is the
    ACTSAFE camera-crane guideline, because the sentence naming the key grip as the competent person is
    this pass's single load-bearing citation and it rests on a search extract.**
11. **Heading denominator N, measured before writing: 5,580 / 5,376 at pass 126; re-measure, do not inherit.**
12. **Noise series from the LOCAL counter: took #199–#205 (Trends 410–416).** The global
    `noise_series_next` belongs to other industries and **was not touched**.
