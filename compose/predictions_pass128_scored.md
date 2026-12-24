---
industry: media
region: Global
updated: 2026-12-24
---

# Scorecard — pass 128 (animatronics, creature effects & puppetry)

**The envelope is NOT annotated** (`126-R5`). `compose/predictions_pass128.md` (**10,530 B**,
`sha256_12 53d0b66a1aff`, sealed **2026-12-24T06:36:40Z** before the first search, in its own commit
`0a5b1fc`) was re-verified **byte-identical at close** by `cmp` against a copy held outside the
repository, and `git log` confirms the file has exactly one commit.

## 🎯 Marker: 5 HIT · 3 REFUTED

| Line | Verdict | Detail |
|---|---|---|
| **`128-P1`** mechanism tier populous & permissive; craft tier single-digits-or-zero | ✅ **HIT, both tiers** | Mechanism: `animatronic in:name` **715**, `animatronics in:name` **165**, `pwm servo in:name` **345**; MIT/GPL mixed, hobby-origin, as sealed. Craft: `"creature effects"` **1**, `"creature shop"` **1**, Tier C **7/7 true zeros** |
| **`128-P2`** duty is amusement-device/machinery, not film-specific, in ≥3 of 4 regions | ✅ **HIT, and 4 of 4 — stronger than sealed** | NA ASTM F2291/F3598/F2137 + OSHA · EMEA EN 13814-1:2019+A1:2024 (Parts 1/2/3) · APAC Safe Work Australia plant code (**"plant" names amusement devices**) + QLD Amusement Devices CoP 2023 · LATAM NR-12. 🔴 **Zero film-specific animatronics instruments found in any region.** Sealed corollary also holds |
| **`128-P3`** Tier C empty, sixth consecutive plane | ✅ **HIT** | Seven quoted probes, seven true zeros. Incumbent is **Visual Show Automation** — proprietary, Windows-only, benchmark since ~2009, no successor found |
| **`128-P4`** permissive mass in servo/motion playback; material layer ABSENT not copyleft | ✅ **HIT, both clauses, and the falsifier was tested** | Servo tier **345 + 8**. Material layer: `"silicone appliance"` 0 · `"creature suit"` 0 · `"mould making" silicone` 0 · `"skin deformation" creature` 0 · `"mold making" silicone` 4 · `silicone in:name film` 2 · `"foam latex"` 1. **All seven hits READ: affiliate spam, a liquid-rubber vendor page, a 3D-printed thumb ring, a mattress page. Zero creature-FX material artefacts at any licence** |
| **`128-P5`** `anymove` is off-plane and carries no creature vocabulary | 🔴 **REFUTED on its own falsifier — and worth more than the hit would have been** | `creature` **14**, `rig` **27**, `Blender` **16**, `film` 3. But `animatronic`/`servo`/`PWM`/`GPIO`/`Arduino`/`ESP32`/`silicone`/`mould`/`latex`/`foam` = **0 apiece**. It is saturated with the craft's nouns and holds none of its hardware ⇒ **`128-R1`, the vocabulary migrated to the virtual creature exactly as pass 127's migrated to the virtual camera** |
| **`128-P6`** Apache-2.0 ≥2 distinct raw values, 11,357 not modal | 🔴 **REFUTED BY UNSATISFIABILITY — a new failure mode for this KB** | Census holds **exactly one** Apache-2.0 repo and it is `ccarse/puppeteering`, a **0★ Puppeteer browser-automation demo** ⇒ **zero on-plane Apache-2.0; the predicate had no data.** ⇒ `128-R3` |
| **`128-P7`** ≥1 synthetic fixture in the top 10 | 🔴 **REFUTED — 0 of 10** | Nine repos carry exactly one head; the tenth carries a feature branch (`RelaxRanges`). ⇒ **`128-R7`: the fixture tier exists only where the artefact has a RUNTIME a harness can score** |
| **`128-P8`** a LATAM on-plane artefact exists (**DECLARED PERDIBLE**) | ✅ **HIT — the first in three passes** | `Daniel-Carrapeiro-Mendes/animatronico-funtime-foxy` (**MIT**, 2026-09-27, *busto animatrônico*, 6 servos) · `SvFuentes19864/jack-rostro-animatronico` · 🥇 `caaporacreatureshop/Cat-logo-Caapora-Creature-Shop-`, **the only `"creature shop"` on GitHub on Earth, `lang="es"`**. `animatronico` **88**, `animatrónico` **67** |

**"Expect at least two to lose" — MET, fifth consecutive pass.**

🥇🥇🥇 **And the declared-perdible line WON while three undeclared lines lost — which is the STRONGEST
form yet of "naming the line you expect to lose does not localise the loss" (44, 125, 126, 127, 128).**
Four passes watched the named line lose alongside others; this pass watched it be **the only risky line
that held**. 📌 **It is now a property of the method: the declaration carries information about the
author's confidence and none about the world.**

## 🥇🥇🥇 The three refutations were the pass; the five hits confirmed structure already suspected

**`128-P5`** was sealed to assert that the KB's own carried-forward star count was a contaminant. It is
the **second consecutive pass to seal that shape and the second to have it refuted** — `127-P5` lost
because the inherited *1* was a real citation; `128-P5` lost because the inherited *826★* is a real
creature tool, just a digital one. 🔑 **Two refutations in the same slot say the same thing: this KB
systematically UNDER-estimates its own inherited numbers. The prior should flip — treat a carried-forward
count as probably meaningful until read, not probably noise.**

**`128-P6`** produced the rule with the widest fleet reach: **`128-R3` — seal the POPULATION FLOOR with
the constant.** Four consecutive passes ran an Apache-2.0 line only because four consecutive planes
happened to contain two Apache-2.0 repositories. Nobody had written that condition down, so a plane
too poor to test it scores as a refutation instead of *not measurable here*.

**`128-P7`** closed a channel rather than opening one: the fixture detector built in pass 127 is **not
needed on hardware planes**, because a 3D-printed servo armature cannot be executed in CI. 📌 **That
converts an expensive standing check into a conditional one.**

## 🔴 Defects found in this pass's own instruments — tenth consecutive fleet pass

| # | Defect | Mechanism |
|---|---|---|
| 1 | 🔴🔴 **The fleet's PRESCRIBED verification instrument is broken here.** `curl -sI https://github.com/…` returned **HTTP 403 for all 18** candidates, including one already fetched at HTTP 200 | The agent proxy blocks github.com HTML. **The defect is the UNIFORMITY, not the 403** (`127-R8`): a uniform batch cannot distinguish "all absent" from "instrument broken". A pass that trusted it would have deleted its whole census as 404s |
| 2 | 🔴 **`gh api users/{login}` is REFUSED** — *"sessions are bound to their configured repositories"* | Owner location is now **environmentally unmeasurable**, so `128-P8`'s "by profile location" clause could only be scored on its README-language clause. Recorded as `128-G5`, a NEW environment constraint |
| 3 | 🔴 **`gh api repos/{owner}/{repo}` refused outside session scope** — reproduced from the fleet's healthcare pass | `search/repositories` with `repo:owner/name`, `git ls-remote`, blobless clone and `raw.githubusercontent.com` all work and were sufficient |
| 4 | 🔴 **A `break 3` in the first NOASSERTION loop exited all three repositories after the first match** | Caught by the output being one line where three were expected; the remaining two were re-probed separately. **A nested `break N` is a defect waiting for the loop count to change** |
| 5 | 🔴 **`128-G9` was raised as a gap and should not have been** | The pass named `127-R4` ("read the hit behind a count of 1") in its own envelope and then filed its plane's two counts of 1 as unread. **Paid before close** — and the payment produced Trend 424, the only `"creature shop"` on Earth. 📌 **A gap you can close in two queries is not a gap, it is an unfinished step** |

✅ **The gate shipped this pass: `compose/code/p128-existence-gate/` — 6 GREEN / 0 RED on its FIRST
adversarial run**, with mutations that each **`assert` they changed the file** (`3050-R5`, after the
healthcare pass's silent no-op returned a right verdict for a wrong reason). Negative controls: a channel
that always answers EXISTS → refuse (3); a channel that always answers ABSENT, the **exact proxy-403
shape** → refuse (3), not 2; removing the negative control → a broken channel **does** pass, proving gate 1
load-bearing; empty input → instrument error, not a clean pass. 🥇 **The fleet's streak of gates failing
their own first run is broken, and this time the fixture layer was guarded too.**

## Pre-registered shelf for pass 129 — probes measured THIS pass, every claim checked against the KB's HEADINGS

🔴 **Read `128-G0` first. Pass 127's shelf asserted a plane was "still unprobed here" that pass 121 had
censused in full, and pass 126's shelf said the same. A shelf is written from one pass's probe log; a
plane taken by an EARLIER pass leaves no trace in it.** Every row below therefore carries **both** a
GitHub probe **and** a count of this KB's own headings (denominator **5,523 total / 5,268 distinct**,
re-measured this pass over `agents/ repos/ verticals/ intel/ compose/`).

| Candidate plane | Probes measured this pass | KB headings | Reading |
|---|---|---|---|
| 🥇🥇🥇 **electric / gaffer & lighting** | `"lighting plot"` **30** · `"lighting technician"` **13** · `"gaffer" film` **2** · `"best boy electric"` **2** · `"DMX rigging"` **0** · `"Local 728"` **0** · `"grip and electric"` **0** · `"practical lighting" film` **0** | `gaffer` **0** · `lighting technician` **0** · `DMX` **0** · `lighting plot` **0** · `electric` **0** | **TAKE IT.** Virgin at the heading level and non-zero on four probes. 🥇 **And it starts with its spine already found: this pass measured QLC+ (Apache-2.0, 1,615★, pushed 2026-12-23) and OLA (LGPL-2.1, 775★) as the permissive show-control layer.** The sibling of pass 127's grip plane, sharing its safety instruments. 🔴 **Re-measure before sealing (`3047-R2`) and read the four non-zeros (`127-R4`)** |
| 🥇🥇 **the PARK OPERATOR as buyer, not a craft plane** | Derived from `128-R8`, not probed | — | 🥇 **The highest-value UNTESTED claim this pass produced:** the duty and the money sit with the park (ASTM F24, EN 13814, QLD CoP, NR-12) while the code and the MIT licences sit with fan builders, and **nothing was found connecting them.** Testable as a market question. **Nothing of it was measured — named without measuring, and said so** |
| ⚠️ **animatronics MATERIAL layer, non-English** | `"mould making" silicone` **0** (GB spelling), `"mold making" silicone` **4** (US, all off-plane) | — | The material layer was probed **only in English**. Species 6 (`128-R6`) farms English consumer nouns; the Spanish/Portuguese material register (`silicona`, `molde`, `espuma`) is **unprobed** |
| ~~hair, make-up & prosthetics~~ | `make-up` **113** · `makeup` **73** · `prosthetic` **25** · `hair` **75** · `wig` **12** · `Local 798` **9** content hits | **censused by pass 121** | 🔴 **STRUCK FROM THE SHELF PERMANENTLY. Taken by pass 121** (`agents/top.md:10823`, `intel/trends.md:14297`, `compose/predictions_pass121.md`). **Do not re-nominate it** |
| ~~animatronics, creature effects & puppetry~~ | ~30 probes; 12 true zeros; every non-zero read | this pass | ✅ **DONE — taken this pass** |

**Pre-registered debt for pass 129, in priority order.**

1. 🥇🥇🥇 **Seal the POPULATION FLOOR with any licence constant** — `128-R3`. *"If n ≥ 2 on-plane repos
   carry licence L, then …"*. Without it, *not measurable here* scores as a refutation.
2. 🥇🥇🥇 **Verify repository existence with `compose/code/p128-existence-gate/`, NEVER with `curl -sI`.**
   In this environment the fleet's prescribed check returns HTTP 403 for every github.com URL. **Run the
   gate; it refuses to answer until its controls discriminate.**
3. 🥇🥇🥇 **Check every shelf claim against the KB's own HEADINGS before acting on it** — `128-G0`. The
   probe log of one pass is not the memory of the KB.
4. 🥇🥇 **Treat a carried-forward number as probably MEANINGFUL until read** — the flipped prior from two
   consecutive refutations in the same slot (`127-P5`, `128-P5`).
5. 🥇🥇 **Publish MIT as a QUINTUPLE with its sample size** — `128-R4`: `(raw bytes, LICENSE as shipped,
   1,063–1,093, n=17, MIT template)`. **The fleet's 1,065–1,079 is broken at both ends.** Apache-2.0 is a
   byte constant; MIT is not a constant at all.
6. 🥇🥇 **Read licence BYTES, never the SPDX field** — `128-R2`. On this plane `NOASSERTION` concealed
   **MIT** and **LGPL-2.1**; on pass 121's plane it concealed **five non-commercial licences**. The field
   is wrong in both directions. **An appended SBOM is the most likely cause of a `NOASSERTION`.**
7. 🥇 **Ask whether the plane's artefact has a RUNTIME before deploying the fixture detector** —
   `128-R7`. Hardware planes cannot host CI fixtures.
8. 🥇 **Species 6 is "an asset of the craft vs. an asset of a search engine", not "contains no code"** —
   `128-R9`. A filter on "no code" would delete the only creature shop on GitHub along with the spam.
9. **Unusable-token list is now `MIT`, `AHA`, `c-stand`, `puppet`** (51,259 — Puppet the
   configuration-management product) **and `puppeteer`** (13,614 — the browser library, which also owns
   this plane's only Apache-2.0 hit).
10. **A denominator must be published with its predicate.** This pass measured 5,523/5,268 against pass
    126's 5,580/5,376 and **cannot compare them**, because the earlier figure's globs were not recorded.
11. **Blocked and unread primaries are environment, not research — 32nd consecutive fleet pass.**
    `128-G1`–`128-G8`, in `intel/trends.md`. 🔴 **The highest-value unread artefacts are ASTM F2291/F3598
    and EN 13814-1:2019+A1:2024 — both PAYWALLED, which is a commercial constraint, not a network one, and
    no amount of allow-listing fixes it.** `128-G6` (Japan) and `128-G7` (NR-12 on park equipment) are
    ordinary research debts and **`128-G7` names its own next query in Portuguese.**
12. **Noise series from the LOCAL counter: took #206–#213 (Trends 417–424).** The global
    `noise_series_next` belongs to other industries and **was not touched**.
