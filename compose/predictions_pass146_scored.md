---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 146 — predictions, scored

> Scored against `predictions_pass146.md`, which was sealed in commit `3f7bdce` **before the first
> search of this pass** and pushed and verified against `ls-remote` before any result was read.

**SCORECARD: 4 HIT (`P5`, `P6`, `P7`, `P9`) · 4 REFUTED (`P1`, `P2`, `P3`, `P4`) · 2 PARTIAL
(`P8`, and `P4a` inside a refuted parent).**

🥇 **Sixth consecutive pass of this KB in which the REFUTED line produces the headline** — and the
first in which **the refutations are the entire pass**: all four of this pass's published findings
come from a prediction that failed.

---

## `P1` — a third-party asset is reachable and disagrees with this KB's writer → 🔴 **REFUTED, and it is the headline**

**No third-party asset carrying the field is reachable anywhere.** 1,155 committed images and videos
across the five implementer repositories, scanned at byte level with an XMP-presence control:
**233 carry a well-formed XMP packet, 0 carry Annex E.** The prediction's own falsifier named the
outcome correctly — *"the field has no observable instance in open source and that is the finding"* —
so the seal gets credit for anticipating the shape of its own failure.

* **`P1a`** (committed binary vs inline string, binary less likely) — 🔴 **moot**: neither exists.
* **`P1b`** (disagreement would be casing/envelope, not key names) — ⚠️ **unscoreable on assets**, but
  **vindicated on containers**: the real disagreement found this pass *is* casing (Matroska
  uppercases), exactly as predicted, just not in the place predicted.

## `P2` — `clipforge` writes the duty only where it survives, or loses it, and documents neither → 🔴 **REFUTED on the second clause, and it forces a CORRECTION of pass 145's headline**

`clipforge` **does** restrict itself to containers where the field survives **and documents the
boundary explicitly** in `src/lib/compliance-metadata.ts`. `beacon` documents its own boundary too, in
two places. **Pass 145's published claim that the wild write path "ships MP4s that claim compliance
and carry nothing" is false**, and the correction is recorded in `agents/top.md`,
`repos/trending.md` and `intel/trends.md`.

* **`P2a`** (the two are near-identical because their licence byte counts match) — 🔴 **REFUTED
  decisively.** They share **no write path**: clipforge uses container tags via `ffmpeg`, beacon
  hand-writes PNG `iTXt` chunks with CRC32. **A shared licence byte count predicted nothing** — the
  third way this KB has caught byte count posing as identity.

## `P3` — ≥ 2 further base-recommended repos carry riders → 🔴 **REFUTED (zero), and the screen's own error rate is the finding**

**Zero new riders** among the base-recommended rows. Pass 145's `dify`/`agent-hub` finding is
**local, not systemic**. Both candidates the screen raised were **its own defects**: `authzed/spicedb`
flagged on `may not use`, which is canonical Apache-2.0 boilerplate; `directus/directus` reported as
licence-absent because the probe omitted lowercase `license` — **a path named in `Pattern 414` and in
this KB's own `Trend 343`.**

* **`P3a`** (hit rate higher among `NOASSERTION` rows, zero among clean SPDX) — ⚠️ **directionally
  supported, sample too small to score**: the one badge/bytes disagreement found (`datacendia`,
  `NOASSERTION` → CC BY 4.0) was indeed in the `NOASSERTION` class.

## `P4` — `G.S.R. 120(E)` is mirrored verbatim in open source → 🔴 **REFUTED, and the reason is a new hazard class**

All 247 hits examined are commentary, structured metadata or citation lines — **zero statutory-text
markers** across the three best candidates. The one file that *looked* like a verbatim mirror,
`Guru-Dronacharya/Sutra :: corpus/it_rules_2026.txt`, is a **synthetic statute**, self-labelled
*"SAMPLE – NOT OFFICIAL TEXT"*, whose rule numbers **do not match the real amendment**. `146-G3`
carries to pass 147 with the canonical URLs now recorded and **both hosts 403 at the proxy**.

* **`P4a`** (the clock conflict resolves to 3 h for intimate imagery plus a longer general clock) —
  ⚠️ **PARTIAL: right shape, wrong assignment.** There are **four** clocks, not two, and the
  intimate-imagery lane is **2 h**; 3 h belongs to court and government orders. The prediction was
  correct that the "conflict" was never a contradiction.

## `P5` — the reader's first contact with a foreign asset breaks it → ✅ **HIT, three times over**

Three located defects: **D1** the delimited `comment` value, **D2** a `CN_KEYS` map containing no key
any implementation writes, **D3** case-sensitive matching against Matroska's uppercased names. Pass
145's reader answered **ABSENT to all four** fixtures and was **wrong on three**. **Sixth consecutive
pass in which the previous pass's recommended instrument breaks in the hand** — and the first in which
*this* pass's new instrument also broke, on a defect already documented here (`146-R3`).

## `P6` — ≥ 1 cited repository disagrees with its own badge → ✅ **HIT**

`datacendia/decision-governance-infrastructure`: badge **`NOASSERTION`**, bytes **CC BY 4.0
(1,241 B)**. A documentation licence on a governance framework — and 4 of the 6 Africa/Middle East
results on this plane.

## `P7` — the implementation gap does not follow the regulatory gap → ✅ **HIT**

The most prescriptive regime (**APAC**: China's seven exact keys, India's permanent-metadata duty)
has an implementation layer that is **mostly AGPL or unlicensed**, while the permissive capacity sits
in **North America** (`contentauth/c2pa-rs`, MIT **or** Apache-2.0). **The region with the obligation
is not the region with the capacity** — stated in `intel/market.md` as the plane's commercial
arbitrage.

* **`P7a`** (LATAM returns no permissive implementation; Africa/ME probed or declared) — ✅ **HIT, and
  sharper than predicted.** LATAM's apparent coverage is **translations of other regions' rules**
  (OWASP translations; a Spanish news item about *China's* labelling rule), which is a more useful
  finding than "nothing". **Africa/Middle East was probed**, closing shelf debt at 5: 25 POPIA hits,
  **4 of the top 6 from one vendor's white papers**.

## `P8` — `G66-7` is discharged this pass or it is 36 passes old → ⚠️ **PARTIAL**

**Partially discharged, and reported as partial.** The reader met **1,155 artefacts this KB did not
write**, a real defect class was found and fixed, and the fix was proved on a four-fixture matrix
(3 corrected, 1 unregressed). **That is an instrument meeting external reality.** It is **not** a
deployment against a client system, so the debt is **reduced, not cleared** — and because `P1` was
refuted, the predicted mechanism (reading a *labelled* third-party asset) never happened: the
discharge came from reading **unlabelled** ones.

## `P9` — the media counter reads stale for the fifteenth consecutive pass → ✅ **HIT**

Field read **198**; local maximum **`#341`** — **143 behind**, the widest gap recorded. Published
`#342`–`#353`, corrected the field to **353**, left `noise_series_next` untouched (**eighteenth
consecutive pass**).

---

### What this pass proves about its own method

1. 🥇 **The channel was the limit, not the research.** `git clone` works from here and **146 passes
   never tried it**. Three of four headline findings were invisible to `search/code` and
   `search/repositories` by construction — a source comment, a committed JPEG's XMP, a muxer's
   behaviour.
2. 🔴 **A census channel that returns matching lines cannot see the paragraph above them.** Pass 145
   read clipforge's keys and published an accusation that one `cat` refutes.
3. 🔴 **A new instrument that has not read the patterns is a regression with a fresh timestamp**
   (`146-R3`). This pass's own screen reproduced a false negative this KB had already fixed in writing.
4. 🥇 **Refutation remains this KB's most productive output**: four refuted predictions produced four
   of the pass's findings, including the correction of the previous pass's headline.
