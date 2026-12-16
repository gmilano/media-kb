---
industry: media
region: Global
updated: 2026-12-16
---

# Sealed predictions — pass 106

**Plane:** the **electoral opinion-poll publication plane** — the duty on a **media publisher or
broadcaster** (and, jointly, on the pollster) to (a) **register or deposit** an electoral opinion poll
with a state authority *before* it may be published, (b) **publish mandated methodology metadata
alongside the number** — sample, field dates, commissioning party, method, margin of error — and
(c) observe a **pre-election publication embargo**, including the separate and stricter ban on **exit
polls**. **Explicitly NOT** political-advertising transparency or platform ad archives (censused —
`agents/trending.md:2996`, `repos/foundations.md:7294`, `compose/patterns.md:11325`, pass 25),
**not** election disinformation or integrity, **not** voting technology or tabulation, **not**
campaign finance, **not** broadcast "par condicio" airtime balance. **The regulated act is an ACT OF
PUBLICATION, and the obligee is the PUBLISHER.**

**Sealed 2026-12-16T13:52Z, BEFORE the first `WebSearch` and before the first
`search/repositories` call of this pass.** Scored in `agents/trending.md`. Local `grep` of this KB's
own committed text is *not* a search and is the evidence for the virginity table below.

## Why this plane — the scanner killed THREE candidates, and the third died to a line of prior scanner metatext

Honouring `healthcare` `c44`'s procedure and pass 104's finding that choice-by-plausibility is
exhausted. **Three candidates died in sequence this pass.** (1) **Emergency alerting / CAP** looked
immaculate on single tokens — `Alert Ready` **0**, `amber alert` **0**, `EDXL` **0**, `NG112` **0**,
`cap-validator` **0** — and is **pass 45**, found only because `Common Alerting Protocol` returns
**6** and `IPAWS` **22**. (2) **Must-carry / retransmission consent** reads as near-virgin
(`must-carry` **4**, `retransmission` **2**) and is in fact the live **ATSC 3.0 carriage** material at
`intel/market.md:1407` and `:2113`. (3) **Box-office / admissions reporting** (`exhibitor report`
**0**, `ticket sales reporting` **0**) is inside the **digital-cinema** plane at `agents/top.md:804`.
🔴 **Candidate 2 died to a line that is itself a prior pass's SCANNER OUTPUT** —
`agents/trending.md:1892` reads «`must-carry` **3**, `levy` **3**, `European works` **6**» — so three
of that candidate's four hits were *another pass's probe of the same candidate*, not census. 📌
**`G106-1`: in a KB that publishes its instruments, a low non-zero probe must be CLASSIFIED (census /
metatext / incidental prose) before it is believed in either direction — healthcare `c44` was burned by
reading metatext as census, and this pass was nearly burned by the inverse.**

**Virginity of the chosen plane, probed on BOTH sides of the artefact/duty seam per `G103-1`.**
**Duty side, 20 probes:** `opinion poll` **0** · `exit poll` **0** · `pollster` **0** · `sondage`
**0** · `sondaggi` **0** · `pesquisa eleitoral` **0** · `encuesta` **0** · `poll embargo` **0** ·
`publication ban` **0** · `pre-election` **0** · `election day` **0** · `cooling-off day` **0** ·
`par condicio` **0** · `jornada de reflexion` **0** · `purdah` **0** · `Commission des sondages`
**0** · `PesqEle` **0** · `AAPOR` **0** · `JNE` **0** · `polling day` **3** (trace).
**Artefact side, 16 probes:** `margin of error` **0** · `survey methodology` **0** ·
`poll aggregat` **0** · `polling average` **0** · `crosstab` **0** · `microdata` **0** ·
`response rate` **0** · `electionsBR` **0** · `Election Markup` **0** · `NIST SP-1500` **0** ·
`electionguard` **0** · `confidence interval` **0** · `EML` **0 anchored** (26 raw) ·
`sample size` **2** · `survey data` **1** · `random sample` **1**.
The *instrument* neighbours carry the expected traces of a KB where election law is load-bearing
(`political advertising` **14**, `campaign` **90**, `blackout` **12**,
`Representation of the People` **5**) — **duty and artefact empty, instrument not: the same seam
asymmetry passes 103, 104 and 105 sealed, in the same direction, for the FOURTH consecutive pass.**

## 🔴 Instrument headline, sealed before the data: THE SCANNER'S BLIND SPOT IS REGIONALLY BIASED, AND IT IS BIASED AGAINST THE REGION THIS FLEET KEEPS UNDERESTIMATING

🥇 **`G106-0`.** Pass 104 sealed `G104-0` (local `grep -rio` is a substring match; the governing
variable is whether the letter sequence is an infix of a common word of the corpus's languages) and
pass 105 sealed `G105-0` (rank that risk by **absolute** `raw − anchored`, not by rate). This pass
runs the first **controlled** test of the defect, with a treatment group and a control group chosen
*before* the numbers were read: **electoral authorities of non-Anglophone jurisdictions** against
**electoral and media regulators of Anglophone jurisdictions.**

| group | token | jurisdiction | raw | anchored | **absolute** | rate |
|---|---|---|---|---|---|---|
| **treatment** | **`INE`** | Mexico | **8,641** | 42 | 🥇 **8,599** | 99.51 % |
| treatment | `ECI` | India | 2,472 | 14 | **2,458** | 99.43 % |
| treatment | `TSE` | Brazil | 649 | 33 | 616 | 94.92 % |
| treatment | `IFE` | Mexico (historic) | 382 | 0 | 382 | 100.00 % |
| treatment | `NEC` | Korea | 364 | 0 | 364 | 100.00 % |
| treatment | `CNE` | Venezuela / Colombia | 63 | 0 | 63 | 100.00 % |
| treatment | `KPU` | Indonesia | 5 | 4 | 1 | 20.00 % |
| treatment | `JNE` | Peru | 0 | 0 | 0 | — |
| control | `FCC` | US | 238 | 235 | 3 | 1.26 % |
| control | `Ofcom` | UK | 106 | 106 | **0** | 0.00 % |
| control | `CRTC` | Canada | 48 | 48 | **0** | 0.00 % |
| control | `ACMA` | Australia | 68 | 68 | **0** | 0.00 % |
| control | `FTC` | US | 89 | 66 | 23 | 25.84 % |
| control | `Elections Canada` | Canada | 2 | 2 | **0** | 0.00 % |
| control | `AEC` | Australia | 1 | 1 | **0** | 0.00 % |

**`INE` — Instituto Nacional Electoral, the Mexican authority that this plane's duty runs to — is an
infix of `online`, `engine`, `determine`, `pipeline`, `machine` and `deadline`.** At **8,599
absolute** it is this KB's largest contamination ever measured, beating pass 105's `ALS` record
(1,811 as re-measured today) by **4.7×**.

📌 **Three consequences, sealed before the plane's data was touched.**

1. 🥇 **`G105-0` is CONFIRMED by a case that ranks differently under the two rules.** `INE`'s *rate*
   (99.51 %) is **lower** than `ALS`'s (98.96 % → and 99.94 % as pass 105 printed it), so a
   rate-ranked scanner puts `INE` level with or below a defect **4.7× less harmful**. The absolute
   rule puts it first. **Pass 105 argued the absolute is the harmful quantity; this is the first case
   where the two rules actually disagree about the ordering, and the absolute rule wins.**
2. 🥇 **`G106-0` — the defect is not uniform across the world, it is CONCENTRATED on non-Anglophone
   institutions.** Treatment: **6 of 8** members above 94 % with absolutes of 8,599 / 2,458 / 616 /
   382 / 364 / 63. Control: **5 of 7 at exactly 0 absolute**, worst member 23. 🔴 **And the control's
   one impure member is impure for the same reason the treatment is: `FTC`'s 23 hits are `JFTC`
   (Japan) and `KFTC` (Korea) — the Anglophone control is contaminated BY APAC regulators.** ⇒
   **a scanner built on English-language substring matching systematically over-reports coverage of
   LATAM and APAC institutions and under-reports nothing about NA or EMEA.**
3. 🔴 **This supplies a MECHANISM for the fleet's standing LATAM bias, which until now was only a
   tally.** Pass 103 recorded the fourth consecutive industry in which this fleet underestimated
   LATAM's statutory layer and promoted it from *miss* to *bias*. **A bias with four instances and no
   mechanism is a superstition.** Here is a mechanism: when a pass asks "is the Mexican electoral
   regime already censused?", the instrument answers **8,641** and the truth is **42**. 📌 **`G106-0`:
   the fleet's regional blind spot is partly an INSTRUMENT ARTEFACT, not only an analyst bias, and it
   is correctable — anchor every probe, and rank by absolute.**

🔴 **A fourth consequence, and it is about this KB's own reflexivity.** Pass 105 printed `ALS` at
**1,771 raw / 1 anchored**. Today the same token measures **1,830 / 19**. **The corpus grew by 59 raw
and 18 anchored hits of `ALS` because pass 105 PUBLISHED its own `ALS` analysis into it.** ⇒ **first
quantification of `G103-0`: publishing an instrument moves the instrument by a measurable amount, here
+3.3 % raw and +1,800 % anchored in one pass.** The anchored count is the fragile one — it is the one
a future pass will read as census.

## Fleet rules honoured

One claim per id · a **mutually exclusive pair that guarantees one declared failure by design**
(`106-P3` vs `106-P4`) · predictions that the **previous passes' own laws transfer or break**
(`106-P2` against `R105-2`; `106-P10` against `105-P10`; `106-P13` against `105-P13`) · **three point
estimates with an interval ≤ 25 % of the estimate** (`106-P1`, `106-P8`, `106-P9`) · a **ceiling that
declares its inclusion criterion at sealing time** (`106-P5`) · **signed** error reported, not
hit/miss · **local negative controls MINTED BY RULE, not invented** — pass 105 noted that 10 invented
controls had been burned by publication in two passes and instructed pass 106 to generate them
instead. Generated with `random.Random(106)` over a fixed CV-syllable grammar:
**`tawutal`, `detirom`, `kologel`, `popamin`, `heracan` — 5 of 5 at 0 raw and 0 anchored**, against
local positive controls `MIT` **6,156**, `licence` **6,012**, `Apache` **4,375**, `region` **1,470**.
🔴 **These five are burned the moment this file is committed, exactly like their predecessors — but the
SEED and the GRAMMAR are not, so pass 107 mints five more with `Random(107)` and the control
vocabulary stops being a depleting resource.** Remote controls are minted fresh at query time and are
NOT these tokens · and **no prediction that merely re-publishes a number this KB has already printed.**

| id | prediction | what would falsify it |
|---|---|---|
| **106-P1** | 📏 *Point estimate.* `search/repositories` for **`"exit poll"`** (quoted, default fork mode) returns **110** (interval **99–121**, width 20 % of estimate). | a total outside 99–121 |
| **106-P2** | 🎯🥇 **THE HEADLINE — `R105-2` does NOT transfer, and I name a SEVENTH arm shape.** Pass 105 sealed `R105-2`: a positive duty to provision an interoperable capability puts open supply **upstream of the obligee**, in the component layer (SUPPLIER-DOMINANT). Here the duty is also **positive** — publish the methodology, file the registration — but it needs **no component**: a publisher discharges it with a paragraph of text. There is no supplier to be upstream of. I predict open supply here belongs to **NEITHER obligee, regulator, adversary, advocate nor supplier, but to the DOWNSTREAM ANALYST — academics, data journalists and hobbyist forecasters who CONSUME the disclosures the duty creates and have no duty of their own** ⇒ 📌 **`R106-2`: where a duty's discharge requires no artefact, open supply appears DOWNSTREAM of the obligee, among the consumers of the disclosure, and it implements the USE of the data rather than the DUTY. CONSUMER-DOMINANT — a seventh arm shape.** | the largest permissive on-plane artefact belongs to an obligee, regulator, adversary, advocacy body or component supplier rather than to a downstream analyst/consumer |
| **106-P3** | ⚖️ **Exclusive pair, arm A.** The highest-starred strictly-on-plane repository (under `106-P5`'s boundary) is a **CLIENT OR MIRROR of a state electoral authority's data** — an access layer. | the top on-plane repo by stars is a modelling/aggregation engine |
| **106-P4** | ⚖️ **Exclusive pair, arm B — mutually exclusive with `106-P3`; exactly one MUST fail, declared now.** The highest-starred strictly-on-plane repository is a **POLL-AGGREGATION or FORECASTING engine** — an analysis layer. | the top on-plane repo by stars is a state-data client or mirror |
| **106-P5** | 📏 **Star ceiling, inclusion criterion declared at sealing.** **Inclusion = repositories whose PRIMARY purpose is (a) implementing, checking or auditing a statutory duty to register, deposit or disclose the methodology of an electoral opinion poll before publication, (b) a client, mirror or parser of an electoral authority's POLL-REGISTRATION register (not its results feed), or (c) enforcing or testing a pre-election / exit-poll publication embargo on behalf of a publisher.** **Excluded:** election *results* data and scrapers, campaign finance, voting technology and tabulation (`electionguard`-class), disinformation detection, generic survey/questionnaire tooling, political-ad archives (censused), and forecasting models whose purpose is prediction rather than the duty. Under that boundary the ceiling is **≤ 120★**. | any strictly-on-plane repo above 120★ |
| **106-P6** | 🌍 **Regional shape, four legs, and the NA leg is predicted to SPLIT INTERNALLY.** **North America** — 🔴 **the region's only binding instrument is CANADIAN, not American**: the Canada Elections Act requires a first publisher of election-survey results to publish sponsor, pollster, field dates, population, and how to obtain the methodology report; the **United States has no such statute at all** and relies on AAPOR self-regulation ⇒ **NA is the only region whose leg cannot be stated as one rule.** **EMEA** — holds the **densest and most heterogeneous** embargo layer: a French authority dedicated to polls specifically, an Italian mandatory deposit site, Spanish and Polish blackouts of different lengths, and Germany with no embargo. **APAC** — holds the **strictest exit-poll prohibition on Earth** (India) with criminal penalty. **LATAM** — 🔴 **I predict LATAM holds the most PRESCRIPTIVE registration regime of the four** (Brazil: prior registration of each poll with the electoral authority, with contractor, cost and sample plan), correcting the fleet bias for a **sixth** consecutive industry. | any leg fails: NA has a binding US federal poll-disclosure statute or no Canadian one, EMEA has no poll-specific authority, APAC's exit-poll ban is not criminal, or LATAM has no prior-registration regime |
| **106-P7** | 🔒 **Unmeasurability clause — `105-P7` tested FROM THE OTHER SIDE.** Pass 105 sealed that a duty's object is measurable when it has a name someone **OWNS** (`Auracast` clean, `"assistive listening system"` not). **Nothing on this plane is owned: there is no trademark, no consortium and no brand.** I therefore predict **no clean query exists in ANY of the plane's four working languages** — specifically that **every one of `"opinion poll"`, `"pesquisa eleitoral"`, `"sondage"` and `"encuesta electoral"` is dominated at the top by off-plane results**, and that the plane's best available handle is a **jurisdiction-specific institution name** rather than any name for the thing itself. Batch carries **2 fresh remote negative controls at 0** and **1 positive control > 100**. | any of the four language queries returns a top-10 that is majority on-plane, or a control misbehaves |
| **106-P8** | 📏 *Point estimate.* `search/repositories` for bare **`pollster`** returns **260** (interval **230–290**, width 23 %). | a total outside 230–290 |
| **106-P9** | 📏 *Point estimate.* `search/repositories` for **`"pesquisa eleitoral"`** (quoted) returns **12** (interval **11–14**, width 25 %). | a total outside 11–14 |
| **106-P10** | 🤖 **Agent layer — `105-P10`'s OFFER is predicted to FAIL, and I am the one who will have to say so.** Pass 105 recorded a null agentic layer and offered: *the agentic layer appears only where the duty produces DOCUMENTS.* **This plane produces documents by construction** — every published poll carries a mandated disclosure and Brazil files a registration per poll — so the offer predicts agents here. I predict **ZERO substantive agentic / LLM repositories strictly on-plane anyway** ⇒ 📌 **documents are NECESSARY but NOT SUFFICIENT; what the agentic layer needs is documents AT VOLUME held by a REPEAT obligee with a recurring deadline. An electoral poll disclosure is a few hundred words, a handful of times per cycle, per publisher — below the volume at which anyone automates.** | any substantive agentic / LLM repository is strictly on-plane |
| **106-P11** | 🔧 **`R103-3` vs pass 104's DENOMINATOR refinement — I predict they are not rivals.** Pass 103: *bare tokens unestimable, quoted phrases estimable.* Pass 104 refuted it 0-for-3 and offered that the real variable is a **denominator**; pass 105 found the bare coined trademark estimable. Here **nothing is owned and nothing is coined**, so the denominator refinement has no purchase and the grammar rule should govern alone: I predict **both quoted phrases (`106-P1`, `106-P9`) land inside their intervals and the bare token (`106-P8`) misses** ⇒ 📌 **two regimes, not two rival laws: ownership governs where a name is owned, grammar governs where it is not.** | the bare token lands inside its interval, or either quoted phrase misses |
| **106-P12** | 📌 **Structural claim — a FOURTH artefact category and a fourth quality property.** Pass 104: regulated fact = attribute of the world ⇒ **DATA** (quality = coverage); act by a person ⇒ **TOOL** (quality = correctness). Pass 105: capability interoperating between two parties' hardware ⇒ **PROTOCOL** (quality = conformance). Here the regulated fact is **a PUBLICATION EVENT carrying a mandatory disclosure**, and I predict the largest on-plane artefact is none of the three but a **REGISTRY MIRROR — a faithful copy of a state filing register** ⇒ **its governing quality property is FIDELITY TO THE SOURCE OF RECORD (provenance), not coverage, correctness or conformance. Four regulated-fact kinds, four artefact kinds, four quality properties.** | the largest on-plane artefact is a dataset, judgement tool or protocol implementation rather than a mirror/client of a register |
| **106-P13** | 📜 **Licence prediction that RIVALS `105-P13` on mechanism.** Pass 105 predicted permissive-and-Apache and argued `R105-2` predicts the licence distribution because component code must be embeddable. If supply here is **downstream analysts** (`106-P2`), the arm shape predicts nothing about licensing — but the **ECOSYSTEM** does: this plane's supply lives in **R and CRAN**, whose default is **GPL**. I predict **the modal licence of the strictly-on-plane census is COPYLEFT, specifically GPL-2.0 or GPL-3.0** ⇒ 📌 **licence distribution is predicted by the TOOLING ECOSYSTEM the arm inhabits, not by the arm shape — so `105-P13`'s mechanism is a special case of mine, true only because component code happens to live in C and embedded toolchains.** | the modal strictly-on-plane licence is permissive, absent or non-OSI |

**Debt I am EXECUTING rather than predicting** (fleet rule: no prediction about an inherited probe):
(1) `healthcare` `c45`'s errand to **census by `sort=updated` as well as `sort=stars`** — NEGATIVE in
pass 102, POSITIVE in 103, 104 and 105; run a **fifth** time here, on a plane whose supply is
**event-driven** (election cycles) and where recency should track the **electoral calendar** rather
than popularity. (2) Pass 103's **star:fork synthetic detector** — hold any repository below a 2.0
star:fork ratio out of the data until inspected — applied as a **gate** to every row this pass
publishes, ratios recorded. (3) Pass 102's `G102-0`: every probe carries a declared negative control.
(4) Pass 104's **licence-by-BYTES** discipline: no licence reported from the API `license` field
alone. (5) Pass 105's `G103-0` note: controls minted by rule, seed and grammar published.

🔴 **Standing policy, restated and not predicted: this pass EXECUTES NO THIRD-PARTY CODE (29th
consecutive pass, it is POLICY), and takes NO action toward any outside party — no issue, no pull
request, no comment, no contact with any pollster, publisher or electoral authority. Nobody is
watching live and a message sent in a client's name is not a thing to send unasked.** The plane is
censused by COUNT, STAR MASS, LICENCE BYTES and MAINTENANCE STATUS only.
