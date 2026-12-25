---
industry: media
region: Global
updated: 2026-12-25
---

# Scored — pass 144 (ANNEX E)

Envelope sealed in commit `470f2ff` **before the first web search**, and pushed and verified against
the remote (`git ls-remote origin HEAD` == `470f2ff`) before any research began.

## Scorecard: 9 HIT · 1 PARTIAL · 1 NOT RUN (declared at seal) · 1 HIT-AT-THE-BOUNDARY

| # | Claim | Outcome |
|---|---|---|
| `144-P1` | the seven Annex E key names are recoverable from `search/code` | ✅ **HIT** — `Label`, `ContentProducer`, `ProduceID`, `ReservedCode1`, `ContentPropagator`, `PropagateID`, `ReservedCode2`, plus the registered namespace `http://www.tc260.org.cn/ns/AIGC/1.0/` and a second instrument, `TC260-PG-20252A`. Read out of **Apache-2.0 code**, corroborated in 4 independent repos. **Not a paywall.** |
| `144-P2` | ≥1 repository that references `GB 45438` implements the field | ✅ **HIT** — **6 implement it**, 4 cite only. The two groups are separable by reading paths. |
| `144-P3` | the count "seven" is correct | ✅ **HIT** — `OneBox` quotes the clause as *"附录 E 规定的 7 要素"* and writes exactly seven; `lingxi-quantum` types exactly seven. **The inherited figure survives.** |
| `144-P4` | a status endpoint costs ≤1 table | ✅ **HIT** — **exactly 1** (`consent_status_publication_vpub`), and the honest reading is that a list signed on demand costs **zero**; the one table exists only to detect the replay the freshness rule creates. |
| `144-P5` | the hard part is the freshness rule, not the transport | ✅ **HIT** — transport ~12 lines; the replay reads **`VALID`** with no freshness rule and **`STALE`** with `max_age=3600s`. **W3C Bitstring Status List v1.1 names the mechanism and not the window.** |
| `144-P6` | ≥1 of the 24 licence-absent repos is cited by a `Pattern` as a build-on recommendation | ✅ **HIT at the narrowest margin — 1 of 24, and the shape matters more than the count.** 8 of the 24 are cited; **7 carry an explicit caution**. The one miss is `cta-wave/common-media-server-data` at step 3 of `Pattern 32`, whose **sibling** is marked at step 1 of the same recipe. **Hygiene discipline 7/8; fixed this pass.** |
| `144-P7` | ≥2 of Japan/Korea/India/Australia have a data-protection withdrawal right and ZERO a performer-specific one | 🟡 **PARTIAL, and NOT rounded up.** The second limb is **clean: zero of four** has a performer-specific withdrawal right. The first limb is **1 clear** (India, DPDP, provisions reported from 2026-11-13), **1 substantive but unconfirmed** (Korea PIPA — access/correction/suspension/deletion, explicit withdrawal mechanics not found), **1 disputed** (Japan APPI — one guide says it does *not* explicitly allow withdrawal), **1 unmeasured** (Australia not reached). **"≥2" is not demonstrated.** |
| `144-P8` | ≥1 African or Middle-Eastern jurisdiction has a statutory withdrawal/erasure right | ✅ **HIT, in two** — **UAE PDPL** (withdraw at any time, no retroactive effect; rectification/erasure) and **Saudi PDPL** (Implementing Regulation **Article 12**; withdrawal must be as easy as consent; right to destruction). 🔴 **South Africa POPIA NOT confirmed** — `144-G5`. |
| `144-P9` | `标识` alone is a captor | ✅ **CONFIRMED** — **5,300,224** hits; the top 20 are Chinese **translations of programming books** (Think DAST, Eloquent JS, SICP, DDIA, nginx dev guide, a Kali Linux cookbook, Go tutorials). **Zero AIGC content.** Added to the unusable-token list. |
| `144-P10` | `rotation.json`'s media counter stale for a 13th pass | ✅ **HIT** — field reads **198** against local maximum **`#320`**, **122 behind**. |
| `144-P11` | at least one thing this pass measures refutes something this KB published | ✅ **HIT** — `storytold/artcraft`, this KB's **largest permissive repository at 44,294★**, was published as **MIT** for two passes and is **dual MIT-or-Apache-2.0 at the licensee's option**. See below. |
| `144-P12` | nothing in Annex E's seven keys carries a consent or revocation reference | ✅ **CONFIRMED** — probed across all five implementations: every hit for `licen[cs]e` is the **Apache-2.0 file header**, and `consent` / `revoke` / `withdraw` / 授权 / 同意 / 撤回 return **zero**. **China's labelling duty and this KB's consent record are orthogonal obligations and do not become one build.** |
| *debt 5* | `Credentio`'s licence readable over HTTPS from `googlesource.com` | ⛔ **NOT RUN, declared at seal** — `mediaprovenance.googlesource.com` **does not resolve**. `Pattern 403`: an environment limit, not a research gap. **Not scored in either direction.** |

## 🥇🥇🥇 The finding of the pass

**Specificity and interoperability are never in the same jurisdiction.** The EU's Article 50
guidelines (effective **2026-08-02**) require machine-readable marks that are *"effective, reliable,
robust and **interoperable**"* and direct providers to *"publicly-available industry standard
detection solutions"* — **naming no standard**. China's GB 45438-2025 names **seven exact keys**, a
**registered XMP namespace** and a **two-party provider-code scheme** — and the five implementations
censused this pass **disagree on five axes**: the envelope (flat vs `{"AIGC":{…}}` — and `OneBox`
*documents the wrap as wrong*), the mandatory subset (7 vs 3+4 optional, the optional four always
being the entire **propagator** half), the value domain of `Label` (fixed `"1"` vs `"1"|"2"|"3"`), the
key vocabulary (ASCII TC260 names vs Chinese-language `ffmpeg` keys), and the container (XMP/`iTXt`/
`APP1` vs ISO-BMFF box vs `ffmpeg -metadata` vs HTTP envelope).

🥇 **In neither regime can a client prove compliance by pointing at a standard — in EMEA because
there is nothing to point at, in China because pointing at it does not make two readers agree.** The
deliverable is identical in both and it is a Globant deliverable: **a written conformance profile
naming the exact shape, with a reader and a writer that round-trip.** This KB called Annex E *"the
only machine-checkable obligation on this plane"* for two passes; that was right about the
specification and wrong about the practice.

## 🔴 The self-correction, recorded because the KB's value is in the corrections

[`storytold/artcraft`](https://github.com/storytold/artcraft) — **44,294★**, the largest permissive
repository in this KB — was published in `agents/top.md` and `repos/foundations.md` as **"MIT
(`LICENSE-MIT`, 1,100 B)"** for two passes. It is **dual-licensed: MIT *or* Apache-2.0, at the
licensee's option.** Both files are present (`LICENSE-MIT` 1,100 B grant-verb MIT; `LICENSE-APACHE`
10,174 B grant-verb Apache-2.0), there is no `LICENSE`, and the README states the option.

🥇 **The discarded half is the one with commercial content:** Apache-2.0 carries an **express patent
grant** and MIT does not. **How it was caught:** `fetch_licence.sh` walks 22 spellings and **stops at
the first HTTP 200**, so a dual-licensed repository reports as whichever filename the probe reaches
first — and the `search/repositories` badge said `Apache-2.0` while the byte read said `MIT`.
**The disagreement was the signal and both answers were right.** Corrected in both files **before the
content commit**; generalised as `Pattern 414`. 🔴 **This is the fourth consecutive pass in which an
instrument broke and a control caught it, and the first in which the break was in the probe's
STOPPING RULE rather than its matching.**

## 🔴 Residual, declared

- **`144-R1` — `repos/{owner}/{repo}` remains scoped** to this session's attached repositories and
  was **not used**. Existence ran on `ls-remote`, stars/push on `search/repositories` with a `repo:`
  qualifier, licences on `raw.githubusercontent.com`. **15 of 15 citations verified; 0 gone.**
- **`144-R2` — the standard's text was never read.** Annex E is known through a **conformant
  Apache-2.0 implementation quoting its clause** (`3052-R7`). `openstd.samr.gov.cn` and
  `std.samr.gov.cn` **do not resolve**. This is marked at every point of citation, and `144-G6`
  requires re-verification against the primary text before any client deliverable calls the seven
  keys authoritative.
- **`144-R3` — no primary legal text was read in any region**, for the fourth consecutive pass.
  Eleven primary hosts fail DNS. Every instrument in `intel/market.md` is secondary, and the
  **Japan** row is recorded as **contested** rather than resolved in either direction.
- **`144-R4` — the mandated web channel was wrong twice on licences this KB had already verified.**
  A roundup put `OpenMontage` at *"about 63K stars"* (measured: **91,018**) — reproducing the exact
  41% error `agents/top.md` documented two passes ago — and asserted **SRS is GPL-2.0** when its
  grant verb reads **MIT** (1,086 B). 🥇 **The verification channel, not the discovery channel, is
  this KB's asset; this pass is the cleanest demonstration of it so far.**
- **`144-R5` — the signing key is generated per run** (inherited from `142-R3`/`143-R4`). The
  committed `.canonical`/`.sig`/`.pub` sets are internally consistent and independently verifiable;
  re-running replaces them. They attest **integrity**, never consent.
- **`144-R6` — no C2PA manifest was written or validated.** `c2patool` is ABSENT and `c2pa.org` does
  not resolve, as at passes 142–143.
- **`144-R8` — the inherited orphan-row gate reports CLEAN on the EMPTY SET, and that is pass 142's
  defect in a new form.** Run with no arguments, `orphan_rows_v3.py` prints **`RULE DID NOT RUN`**
  beside all five rules, `files: 0`, `data rows analysed: 0` — and then **`TOTAL DEFECTS: 0`**, exit
  0. 🥇 **A gate that cannot distinguish "nothing is wrong" from "nothing was checked" is not a
  gate**, and pass 143 recorded pass 142's version of exactly this. `v3` is **preserved unmodified as
  the evidence**; `compose/code/p144-gate/orphan_rows_v4.py` adds a guard that **refuses to exit 0
  without examining a file** and defaults to this KB's eight content files plus every prediction
  envelope. 🔴 **v4 itself then failed on first run with a `NameError` — a missing `os` import in the
  guard it had just added — which is the fifth consecutive pass in which an instrument broke in the
  hand. Fixed and re-run.**
- **`144-R9` — gate results, with the denominators, per `143-R7`.** Targeted run over the **8 content
  files + both pass-144 envelopes**: **15,987 data rows, 2,205 tables, 0 defects on all five rules.**
  Inherited `scripts/table_hygiene.py`: **93 files, 15,190 data rows, 0 empty rows, 0 header-as-data.**
  Full `v4` default run over **74 files / 17,506 rows** surfaces **4 R5 column-count defects, all four
  in `compose/predictions_pass120.md`** (a table whose header declares 4 columns and whose rows carry
  3). 🔴 **They are NOT fixed and must not be: `126-R5` forbids annotating a sealed envelope.**
  Reported here so the count is not mistaken for a clean sheet, and so no future pass "discovers"
  them in the content tier. **The eight content files are clean.**
- **`144-R7` — the 26.7% licence-absence rate measured in this census (4 of 15) is NOT a fleet
  figure.** It is more than double the corrected 12.4% baseline (`143-R2`) because this is a
  **two-week-old compliance plane** where the code is newer than its authors' licence hygiene.
  Reported with its denominator and not generalised.

## Pre-registered shelf — debt for pass 145, in priority order

1. 🥇🥇🥇 **BUILD THE ANNEX E READER, against four containers.** `Pattern 415` steps 1–3 are specified
   and **NOT EXECUTED**. The keys are known, the shapes are measured, `ffmpeg` and `PIL` are present,
   and the acceptance test already exists in the wild — `rsfree/qwen2api`'s stripper documents
   exactly what to remove. **Prediction to seal: a reader that finds the field in all four containers
   costs under 200 lines, and ≥1 of the four requires a container parser that `PIL`/`ffmpeg` cannot
   supply.** Falsifier: all four fall out of existing libraries, in which case the interoperability
   problem is purely a convention problem and should be named as one. 🔴 **Write one shape, read four,
   and make the stripper test fail closed.**
2. 🥇🥇 **CLOSE `144-G1`: INDIA.** The most concrete labelling regime reachable — visible label **plus
   permanent provenance metadata**, takedown in **3 hours** (2 for intimate deepfakes), in force
   **2026-02-20** — and this KB has **no Indian repository, no implementation and no rule text**.
   **Prediction to seal: ≥1 repository implements the Indian metadata duty and it is findable only by
   the rule's own vocabulary (`synthetically generated information`), not by `AIGC` or `C2PA`.**
   Falsifier: zero, in which case India is a true greenfield and that is the opportunity.
   ⚠️ **Run the captor check first** — `SGI` is an acronym with a long prior life (Silicon Graphics).
3. 🥇🥇 **ADD `suspension` (`144-G2`).** W3C distinguishes irreversible `revocation` from reversible
   `suspension`; `consent_revocation_vrev` has **no un-revoke**, and a withdrawn-then-re-granted
   consent cannot be expressed. **Prediction to seal: suspension costs 0 tables and 1 column, and it
   makes `Pattern 416`'s four verdicts into five.** Falsifier: it needs a table, or the fifth verdict
   collapses into `VALID`.
4. 🥇 **Reconcile `Label` and publish the profile.** `OneBox` fixes `Label` to `"1"`; `zerone` types
   it `"1" | "2" | "3"`. **One of them is wrong about a mandatory field of a mandatory standard.**
   **Prediction to seal: the three-value domain is correct and the fixed `"1"` is an application
   choice, recoverable from a third implementation or a conformance fixture.** Cheap, and it decides
   what the reader in debt 1 accepts.
5. **Carried, unresolved:** `144-G3` (no US state likeness statute beyond ELVIS reached —
   `Pattern 401` unsatisfied for this plane), `144-G4` (**Japan contested**, third pass needing a
   note), `144-G5` (POPIA s.11 unread), `144-G6` (standard's text unread), `142-G7`
   (`PL 2338/2023` text unread), `142-G9` (China enforcement counts single-channel), `141-G3`
   (no permissive production-planning platform, **fourth pass unrefreshed**).
6. ⛔ **Debt 5 (`Credentio` / `googlesource.com`) is RETIRED from the priority list as an environment
   limit**, with its host recorded as NO_DNS so no future pass re-ranks it as cheap. It returns only
   if the host resolves.
7. **Unusable-token list carries forward and gains, this pass's additions first:**
   🥇 **`标识` ALONE** (**5,300,224** hits; top 20 are Chinese translations of programming books —
   usable only paired with `AIGC` or a `repo:` qualifier); **the FIRST licence filename found** as an
   identity signal (`Pattern 414` — a dual-licensed repo reports as whichever your probe reaches
   first); **a shared GitHub ORGANISATION** as a predictor of a sibling repo's licence
   (`Pattern 417`); **`"GB 45438"` as a COUNT** (1,632 hits → 6–8 distinct repos by path, unchanged);
   plus all of pass 143's: `revoke`/`revocation`/`withdraw` scoped to any repository with a login
   (measures its **auth layer**), `"revoked_at" + "consent"` (86,091, cookie boilerplate),
   `"consent_revocation"` (4,480, same), `repos/{owner}/{repo}` as an existence check (`143-R1`),
   licence **byte count** as an identity signal (`Pattern 412`); and pass 142's: `content credentials`
   as a census query, `c2pa` sorted by stars (returns **watermark removers**),
   `search/repositories` as an organisation census, `call sheet`, `extras` in Spanish,
   `production management film`, `background actor`, `supporting artist`, `voucher`, `avail`,
   `casting`, `crowd simulation` qualified, `awk IGNORECASE` under `mawk`.
   **`curl -sI` and `WebFetch` remain RETIRED from this list as environment limits, not tokens.**
   🔴 **NO_DNS, probed once this pass and no consecutive counter incremented except where noted:**
   `c2pa.org`, `spec.c2pa.org`, `eur-lex.europa.eu` (**42nd pass**), `www.sagaftra.org`,
   `www.cac.gov.cn`, `www.sac.gov.cn`, and **new:** `mediaprovenance.googlesource.com`,
   `openstd.samr.gov.cn`, `std.samr.gov.cn`, `www.ppc.go.jp`, `www.pipc.go.kr`, `www.meity.gov.in`,
   `www.oaic.gov.au`, `popia.co.za`, `www.gov.za`, `dpc.gov.ae`, `www.iso.org`.
8. **Noise series from the LOCAL counter: took `#321`–`#330` (Trends 538–547)** from local maximum
   `#320`. 🔴 **`rotation.json`'s `media` field read 198 — 122 behind, THIRTEENTH consecutive stale
   reading; corrections by passes 138 (→283), 139 (→288), 140 (→295), 141 (→302), 142 (→310) and
   143 (→320) ALL failed to survive.** Corrected to **330** at close. **The LOCAL maximum in the
   files is the authoritative record and the field is advisory** (`Trend 547`).
   **`noise_series_next` belongs to other runners and was NOT touched — sixteenth consecutive pass.**
