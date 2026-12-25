---
industry: media
region: Global
updated: 2026-12-25
---

# Scored — pass 143 (EXECUTION #3: revocation)

Envelope sealed in commit `129ef99` **before the first web search**, and pushed and verified against
the remote (`git ls-remote origin HEAD` == `129ef99`) before any research began.

## Scorecard: 10 HIT · 1 REFUTED · 1 HIT-WITH-DECLARED-COST

| # | Claim | Outcome |
|---|---|---|
| `143-P1` | revocation costs 1 table + 1 column | 🔴 **REFUTED** — **1 table + 0 columns**. The status is derivable by `LEFT JOIN`; the predicted column is a denormalisation. Refuted in the **cheap** direction. |
| `143-P2` | a revoked consent invalidates the signed export by construction, without re-signing | ✅ **HIT, with a declared cost** — achieved, but only via a **second signed artefact**. See below. |
| `143-P3` | no invented vocabulary term | ✅ **HIT** — `fcc.consent_request@1` already carries `revocation.how`, `.effect_on_existing`, `.revoked_on` and `replica_assets[].deletion_on_revocation`. **0 invented.** |
| `143-P4` | the credential does NOT survive a re-encode | ✅ **HIT** — and **for the opposite reason to the one predicted**: the metadata survives, the **hash** breaks. |
| `143-P5` | tamper and revocation are distinguishable | ✅ **HIT** — `REVOKED` / `TAMPERED` / `VALID`, three verdicts, with a forged status list also reporting `TAMPERED`. |
| `143-P6` | China's standard has a `GB/T`-style id reachable via `search/code`, ≥1 repo references it | ✅ **HIT on substance, wrong on the series** — it is **`GB 45438-2025`**, the **mandatory** series, not **`GB/T`** (recommended). **6 repositories** reference it. Closes `142-G6`. |
| `143-P7` | ≥6 of 30 licence absences state a licence in a second channel | ✅ **HIT at exactly the falsifier boundary** — **6 of 30**, margin **zero**. |
| `143-P8` | ≥3 of 4 regions have a 2026-active instrument with a withdrawal limb | ✅ **HIT, and the structure matters more than the count** — 3 of 4, and in **none** of them is it a performer instrument. |
| `143-P9` | NO permissive repo on this plane implements consent withdrawal | ✅ **CONFIRMED** — after a self-correction; see below. |
| `143-P10` | `territories` / `valid_until` unchanged by revocation | ✅ **HIT** — withdrawal is a different axis from scope, so the new table is not avoidable as a scope narrowing. |
| `143-P11` | `rotation.json`'s media counter stale for a 12th pass | ✅ **HIT** — field reads **198** against local maximum **`#310`**, **112 behind**. |
| `143-P12` | at least one thing this pass builds refutes something this KB published | ✅ **HIT** — three times: `143-P1`, pass 142's offline claim, and the 15.5% absence rate. |

## 🥇🥇🥇 The finding of the pass

**A revocable consent cannot be a self-contained export, and pass 142's headline claim is the
casualty.** Pass 142 closed with *"verified from the files on disk, with the public key alone,
offline."* That sentence is true of an **unrevocable** consent and false of a revocable one.

Case `[B]` of `verify_revocation.py` is the proof: the export's bytes still read `status: active`
and the signature over them is **valid**. Nothing in the file is wrong. The file cannot answer the
question, because the answer changed after it was written. **Signature validity and consent validity
are different predicates**, and binding them requires **two signed artefacts and a freshness rule** —
certificate-revocation semantics arriving in media provenance by the same logic that produced them
in PKI. **Offline verification survives; self-contained verification does not.**

## 🔴 The self-correction, recorded because the KB's value is in the corrections

`EcosystemNetwork/loar` (MIT, 1,082 B) was **written into three content files** as *"the only repo in
the census that implements a withdrawal control in shipped UI"* — and then the file was read.
`ListVoiceForSaleDialog.tsx` implements consent **granting**; the only revocation language is a
comment. Probed scoped, `repo:EcosystemNetwork/loar revoke` returns **101 hits**, every path
resolving to **API keys, auth sessions, secrets rotation, `siwe.ts`, `TokenVesting.sol`**.

🥇 **`revoke` is a first-class verb in AUTHENTICATION**, so any repository with a login layer reports
fluency in revocation while implementing none of it for consent. **A count of `revoke` in a media
repository measures its session management.** The claim was corrected in all three files **before the
content commit**, and `143-P9` flipped from refuted to **confirmed** as a result.

## 🔴 Residual, declared

- **`143-R1` — `repos/{owner}/{repo}` is SCOPED to this session's two attached repositories** and
  returned **403 on 12 of 12** repos surfaced by `search/code`, which is unscoped. `ls-remote` and
  `raw.githubusercontent.com` are unscoped and verified **14 of 14** citations. **A 403 there is not
  evidence about the repository**, and this settles `142-P6` by naming its mechanism.
- **`143-R2` — the 15.5% licence-absence rate was partly a measurement of the probe.** 3 of 30 had
  the file present under an untried spelling (**British `LICENCE.txt`**, lowercase `license.txt`).
  Corrected rate: **24/194 = 12.4%**.
- **`143-R3` — this pass's survival instrument broke twice and its own controls caught it twice.**
  v1 wrote the tag into MP4, which silently drops freeform tags, and reported `LOST` four times
  including under `-c copy` (impossible if the tag was ever there). v2 aborted because Matroska
  **uppercases** tag keys and the membership test was case-sensitive — the `48-L3` trap in a new
  tool. v3 produced the published table. **The v1 result is preserved deliberately: it is the only
  evidence the control does anything.**
- **`143-R4` — the signing key is generated per run** (inherited from `142-R3`). The committed
  `.canonical`/`.sig`/`.pub` sets are internally consistent and independently verifiable; re-running
  replaces them. They attest **integrity**, never consent.
- **`143-R5` — no C2PA manifest was written or validated.** `c2patool` is ABSENT and `c2pa.org` does
  not resolve. `Pattern 413`'s survival test uses a **metadata tag + pixel hash as a proxy for the
  two limbs** of a real manifest, and says so in its own output. **It is not a JUMBF test.**
- **`143-R7` — this pass's QUALITY GATE also broke, and it is reported with its denominator.**
  Pass 142's gate was caught reporting clean on tables it never examined, so this one prints what it
  inspected: **10 files, 2,194 tables, 13,719 data rows**. **v1 raised 10 findings and all 10 were its
  own defects** — 5 cell-count errors from **escaped pipes `\|` inside shell snippets**, and 5
  placeholder errors from the **word** appearing in legitimate prose that *describes* a placeholder
  defect found in another source (*"its 2026 fields still read `USD XXX million`"*). **A KB whose job
  includes reporting placeholder defects must be able to say so without its own gate flagging the
  sentence.** v2 strips escaped pipes and flags a placeholder only when a **whole cell** is one.
  **v2: 0 issues.** 🔴 **Three instruments broke in this single pass** (survival v1/v2, gate v1) —
  and all three were caught by a control rather than by inspection.
- **`143-R6` — no primary legal text was read, in any region.** Every instrument cited in
  `intel/market.md` is secondary. Six hosts fail DNS from this environment.

## Pre-registered shelf — debt for pass 144, in priority order

1. 🥇🥇🥇 **READ ANNEX E. Close `143-G3`.** China's `GB 45438-2025` defines the `AIGC` metadata field
   with **seven keys fixed by Annex E** — the only **machine-checkable** obligation on this plane, in
   its **largest enforced** market, and this KB still does not know the seven key names.
   **Prediction to seal: the seven keys are recoverable from `search/code` (a mirror, an SDK or a
   conformance test) without the standard's paywalled text, and ≥1 of the 6 repos already referencing
   the standard implements the field.** Falsifier: the keys are unrecoverable from any permissive
   channel, in which case the gap is a **paywall** and should be named as one. Probe `AIGC` with
   `标识` and with the six known repos as `repo:` qualifiers. **This is the cheapest high-value probe
   on the list and it has now been deferred once.**
2. 🥇🥇 **Build the status list as a SERVICE, not a file.** `Pattern 411` is a 244-byte JSON artefact
   and an availability obligation that nothing on this plane ships. **Prediction to seal: a
   conformant status endpoint costs ≤1 table beyond `consent_revocation_vrev` and its hard part is
   the FRESHNESS rule, not the transport** — a verifier must decide how stale a list it will accept,
   and that number is a policy no statute supplies. Falsifier: a statute or standard specifies the
   staleness window, in which case read it and use it.
3. 🥇🥇 **Mark the 24.** `143-R2` corrected the absence rate to 12.4%, and **24 repositories across
   this KB's published tables state no licence in any channel probed.** They are **all rights
   reserved** and sit beside permissive rows. **Prediction to seal: ≥1 of the 24 is cited by an
   existing `Pattern` as a build-on recommendation**, which would make it a live client risk and not
   a cataloguing defect. Falsifier: none is, in which case it is hygiene.
4. 🥇 **`143-G4` / `143-G5`: APAC above is CHINA and EMEA above is EU/UK.** Probe **Japan, Korea,
   India, Australia** on the withdrawal limb, and **at least one African or Middle-Eastern
   jurisdiction**. **Prediction to seal: ≥2 of the four APAC countries have a data-protection
   withdrawal right and ZERO have a performer-specific one** — i.e. `Trend 528`'s split is a global
   property and not a four-region coincidence.
5. **`143-G1`: census a non-GitHub forge.** Google's **Credentio** on `googlesource.com` is invisible
   to every channel this KB runs. **Prediction to seal: its licence is readable by bytes over plain
   HTTPS from `mediaprovenance.googlesource.com`**, which would retire "the plane has one reference
   implementation" as a GitHub-shaped artefact.
6. **Carried, unresolved:** `142-G7` (`PL 2338/2023` text unread), `142-G9` (China enforcement counts
   single-channel), `141-G3` (no permissive production-planning platform, **third pass unrefreshed**).
7. **Unusable-token list carries forward and gains, this pass's additions first:**
   🥇 **`revoke` / `revocation` / `withdraw` scoped to any repository with a login** (measures its
   **auth layer**: 101 hits in `loar`, every path an API key or session); **`"revoked_at" + "consent"`**
   (🔴 **86,091** hits, all cookie-consent boilerplate); **`"consent_revocation"`** (4,480, same);
   **`"GB 45438"` as a COUNT** (1,632 hits → **6–8 distinct repos** by path);
   **`repos/{owner}/{repo}` as an existence or absence check** (`143-R1`);
   **licence BYTE COUNT as an identity signal** (`VoxTree`: a **1,188 B** `LICENSE` reading *"All
   rights reserved"*, inside MIT's measured 1,082–1,100 B neighbourhood — `Pattern 412`);
   plus all of pass 142's: `content credentials` as a census query, `c2pa` sorted by stars (returns
   **watermark removers**), `search/repositories` as an organisation census, `call sheet`, `extras`
   in Spanish, `production management film`, `background actor`, `supporting artist`, `voucher`,
   `avail`, `casting`, `crowd simulation` qualified, `awk IGNORECASE` under `mawk`.
   **`curl -sI` and `WebFetch` remain RETIRED from this list as environment limits, not tokens.**
   🔴 **NO_DNS, probed once this pass and no consecutive counter incremented:** `c2pa.org`,
   `spec.c2pa.org`, `eur-lex.europa.eu` (**41st pass**), `www.sagaftra.org`, and **new:**
   `www.cac.gov.cn`, `www.sac.gov.cn`.
8. **Noise series from the LOCAL counter: took `#311`–`#320` (Trends 528–537)** from local maximum
   `#310`. 🔴 **`rotation.json`'s `media` field read 198 — 112 behind, TWELFTH consecutive stale
   reading; corrections by passes 138 (→283), 139 (→288), 140 (→295), 141 (→302) and 142 (→310) ALL
   failed to survive.** Corrected to **320** at close. **The LOCAL maximum in the files is the
   authoritative record and the field is advisory** (`Trend 537`). **`noise_series_next` belongs to
   other runners and was NOT touched — fifteenth consecutive pass.**
