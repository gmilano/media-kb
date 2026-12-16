---
industry: media
region: Global
updated: 2026-12-16
---

# Sealed predictions — pass 107

**Plane:** the **court-reporting-restriction plane** — the duty on a **media publisher or
broadcaster** *not* to publish facts that a statute or a court order has placed off-limits:
(a) **automatic statutory anonymity** (complainants in sexual-offence cases, children concerned in
proceedings, youth defendants), (b) **discretionary reporting-restriction / publication-ban orders**
made by a court in an individual case, (c) **strict-liability contempt** — the ban on publishing
material that creates a substantial risk of prejudice while proceedings are active, and (d) the
secrecy of **jury deliberations**. **Explicitly NOT** anti-SLAPP, shield laws or the journalist's
legal protection layer (censused — pass 76, `anti-slapp` **81 anchored**), **not** defamation or
libel, **not** source protection (pass 75), **not** post-publication correction or retraction
(pass 48), **not** disinformation, **not** general court-record *access* as an open-data project, and
**not** generic PII redaction. 🔴 **The regulated act is an ACT OF PUBLICATION, the obligee is the
PUBLISHER, and — for the first time in this KB — THE DUTY IS NEGATIVE. Every plane censused in 107
passes has been a MANDATE. This one is a PROHIBITION.**

**Sealed 2026-12-16T14:40Z, BEFORE the first `WebSearch` and before the first
`search/repositories` call of this pass.** Scored in `agents/trending.md`. Local `grep` of this KB's
own committed text is *not* a search and is the evidence for the virginity table below.

## Why this plane — the scanner ran first, and it caught pass 106's own trap twice

Honouring pass 104's finding that choice-by-plausibility is exhausted and pass 106's `G106-1` (a low
non-zero probe must be **classified** — census / metatext / incidental prose — before it is believed
in either direction). **Four candidate planes were probed before one was chosen:**

1. **Premium-rate participation TV** (phone votes, SMS competitions, the Ofcom/PSA regime) — reads
   immaculate: `premium rate` **0**, `televoting` **0**, `PhonepayPlus` **0**, `ICSTIS` **0**,
   `phone vote` **0**, `reverse billing` **0**, `contest rule` **0**, `sweepstake` **0**. Held in
   reserve as the strongest unused candidate in this KB.
2. **Publisher-identification duty** (`Impressum`, the masthead/ficha-técnica statement) —
   `Impressum` **0**, `colophon` **0**, `statement of ownership` **0**, `responsible editor` **0**.
   **Rejected not for contamination but for REDUNDANCY: it is a positive duty discharged by a
   paragraph of text, which is structurally identical to pass 106's plane and would only re-derive
   `R106-2`.**
3. **Payola / sponsorship identification** — `plugola` **0**, `sponsorship identification` **0**,
   `section 317` **0** — but 🔴 **`payola` returns 2, and BOTH hits are a prior pass's SCANNER
   OUTPUT** (`agents/top.md:6326` and `agents/trending.md:3521`, the music-royalty pass's own probe
   line). **Exactly the `G106-1` trap, found a second time, in a second industry-pass.**
4. **Court reporting restrictions — CHOSEN.**

**Virginity of the chosen plane, probed on BOTH sides of the artefact/duty seam per `G103-1`.**
**Duty side, 16 probes:** `sub judice` **0** · `contempt` **0** · `reporting restriction` **0** ·
`court reporting` **0** · `anonymity order` **0** · `Section 39` **0** · `Section 4(2)` **0** ·
`jigsaw identification` **0** · `juror` **0** · `gag order` **0** · `sealed indictment` **0** ·
`privacy injunction` **0** · `court list` **0** · `publication ban` **1 (metatext — see below)** ·
`open justice` **1 (incidental prose,** `intel/market.md:9912`**)** · `jury` **1 anchored** (18 raw).
**Artefact side, 6 probes:** `anonymis` **0 anchored** (15 raw) · `anonymiz` **0 anchored** (9 raw) ·
`redact` **1 anchored** (4 raw) · `prepublication` **0** · `legal check` **0** ·
`jigsaw identification` **0**.
**Instrument neighbours, populated as expected:** `anti-slapp` **81** · `defamation` **14** ·
`shield law` **8** · `pre-publication` **12** (all nine hits classified: advertising clearance,
Drupal content moderation, legal-threat letters — **none is this duty**) · `court` **198** ·
`pii` **18**. 📌 **Duty and artefact empty, instrument not — the same seam asymmetry passes 103, 104,
105 and 106 sealed, in the same direction, for the FIFTH consecutive pass.**

🔴 **`publication ban` measures 1, and the single hit is line 44 of
`compose/predictions_pass106.md` — the line where pass 106 recorded that it measured `publication
ban` at ZERO.** ⇒ **second independent instance of `G103-0` (publishing an instrument moves the
instrument), and the cleanest one yet: a probe that read 0 one pass ago reads 1 now *for no reason
other than having been published*. Pass 106 quantified this at +3.3 % raw on `ALS`; here the effect
size is +∞ %, from a true zero.** 📌 **`G107-1`: a 1-hit probe in a KB that publishes its probes is
more likely to be its own echo than a finding. CLASSIFY FIRST — and for this plane, three of the
three non-zero traces were echo, prose and a different industry's probe. ZERO were census.**

## 🥇 Instrument headline, sealed before the data: DOES `G106-0` SURVIVE THE JUMP FROM THE LOCAL INSTRUMENT TO THE REMOTE ONE?

Pass 106 proved, with a declared treatment and control group, that **this KB's local `grep` scanner
over-reports coverage of non-Anglophone institutions** (`INE` 8,641 raw / 42 anchored) and
**under-reports nothing about Anglophone ones** (5 of 7 controls at exactly 0 absolute), because
English-language substring matching makes foreign acronyms infixes of common English words. Pass 106
also found GitHub's *licence* classifier failing in the same direction, and called the shared cause
English-language string matching.

**The open question pass 106 did not test: is GitHub's SEARCH INDEX biased the same way?** The local
defect is a substring artefact. A remote index that tokenises on word boundaries should be immune to
*that* mechanism — but it may show the same regional direction through a different mechanism
(acronym collision across a global namespace). **`107-P14` runs the test with the groups declared
now**: treatment = statute/authority acronyms of non-Anglophone jurisdictions on this plane
(`POCSO` India, `ECA` Brazil, `LOPIVI` Spain, `JUSCH`), control = Anglophone ones
(`YCJA` Canada, `CYPA` UK, `CCA 1981`, `SOA 1992`). **Scored on on-plane precision of the top ten,
not on raw totals.**

📌 **Sealed consequence either way.** If the remote index shows the same regional direction, the
fleet's LATAM/APAC blind spot is **instrumental at two independent layers** and `G106-0` becomes a
law about measurement in general. If it does not, then **the local scanner is the single point of
failure** and the fix is cheap and local — which is the better news and the less interesting finding.
**I predict the second: remote precision will be LOW FOR BOTH GROUPS and NOT regionally ordered,
because a global code namespace collides acronyms symmetrically.**

## Fleet rules honoured

One claim per id · a **mutually exclusive and exhaustive pair that guarantees one declared failure by
design** (`107-P3` vs `107-P4`) · predictions that the **previous passes' own laws transfer or break**
(`107-P2` against `R105-2` and `R106-2`; `107-P10` against pass 106's refined agentic rule;
`107-P13` against `105-P13` and `106-P13`) · **three point estimates with an interval ≤ 25 % of the
estimate** (`107-P1`, `107-P8`, `107-P9`) — 🔴 **and this pass makes the ESTIMATOR itself the
experiment: `107-P1` is derived from a PUBLISHED ANCHOR, `107-P8` from INTUITION, declared as such
now, because pass 106's three estimates all missed HIGH (+160 %, +217 %, +900 %) and a fourth
intuition-built estimate would just re-measure the same bias** · a **ceiling that declares its
inclusion criterion at sealing time** (`107-P5`) · **signed** error reported, not hit/miss ·
**local negative controls MINTED BY RULE** with `random.Random(107)` over the published grammar
`(C V)×3 + C`, `C = bcdfghjklmnprstvwz`, `V = aeiou`:
**`kusomes`, `zalicin`, `jejezek`, `padedoj`, `golakis` — 5 of 5 at 0 raw and 0 anchored**, against
local positive controls `MIT` **6,196**, `licence` **5,683**, `Apache` **4,381**, `region` **1,310**,
`court` **198**. 🔴 **Pass 106 published its seed but not its letter sets; mine are published above so
pass 108 can mint with `Random(108)` and verify this pass's controls were not cherry-picked.**
Remote controls are minted fresh at query time and are NOT these tokens · and **no prediction that
merely re-publishes a number this KB has already printed.**

| id | prediction | what would falsify it |
|---|---|---|
| **107-P1** | 📏 *Point estimate — **ANCHOR-DERIVED**, method declared now.* Built from pass 106's measured `"exit poll"` = **286**, discounted 45 % for a phrase of comparable length and legal register but with no data product behind it: `search/repositories` for **`"contempt of court"`** (quoted, default fork mode) returns **129** (interval **116–142**, width 20 % of estimate). | a total outside 116–142 |
| **107-P2** | 🎯🥇 **THE HEADLINE — a NINTH arm shape, and the first one forced by a duty's POLARITY rather than its content.** `R105-2`: a positive duty needing an interoperable component ⇒ supply **upstream**, SUPPLIER-DOMINANT. `R106-2`: a statute naming a natural-person warrantor ⇒ supply at the **professional body**, WARRANTOR-BODY. **Both presuppose a MANDATE, which creates a deliverable. A PROHIBITION creates none: it is discharged by INACTION, so there is nothing for an obligee, a supplier or a warrantor to build.** I predict the largest permissive on-plane artefact belongs to **the COURT or judicial-administration body itself** — not as regulator, but because **the court is simultaneously the single largest PUBLISHER of the very facts the prohibition covers, and so is the one actor that is both author and obligee of the same rule** ⇒ 📌 **`R107-2`: where a duty is NEGATIVE, open supply appears at whichever party is SIMULTANEOUSLY the rule's author and its largest obligee. SELF-BOUND REGULATOR — a ninth arm shape, and the first predicted from polarity alone.** | the largest permissive on-plane artefact belongs to a publisher, a component supplier, a professional body, an advocacy group, a commercial vendor or an individual rather than to a court or judicial-administration body |
| **107-P3** | ⚖️ **Exclusive pair, arm A.** The highest-starred strictly-on-plane repository (under `107-P5`'s boundary) is owned by a **STATE or PUBLIC body** — a court, a ministry of justice, a public prosecutor, a public broadcaster or a state research institute. | the top on-plane repo by stars is owned by a non-state party |
| **107-P4** | ⚖️ **Exclusive pair, arm B — mutually exclusive AND exhaustive with `107-P3`; exactly one MUST fail, declared now.** The highest-starred strictly-on-plane repository is owned by a **NON-STATE** party — a company, an NGO, a news organisation or an individual. | the top on-plane repo by stars is owned by a state or public body |
| **107-P5** | 📏 **Star ceiling, inclusion criterion declared at sealing, and deliberately TIGHT because pass 106's ceiling held by 9× and taught nothing.** **Inclusion = repositories whose PRIMARY purpose is (a) checking, before publication, whether naming a person or fact would breach a statutory anonymity or a court reporting-restriction order, (b) a client, mirror or parser of a court's register of reporting-restriction or publication-ban ORDERS (not its judgments, dockets or results), (c) applying court-ordered anonymisation/pseudonymisation to judgments or court data as a condition of their publication, or (d) detecting jigsaw identification across multiple published items.** **Excluded:** general PII/NER redaction libraries not built for this duty, general court-record scrapers, case-law search engines, anti-SLAPP and shield-law tooling (pass 76), defamation, disinformation, and voting/election material (pass 106). Under that boundary the ceiling is **≤ 45★**. | any strictly-on-plane repo above 45★ |
| **107-P6** | 🌍 **Regional shape, four legs, and the NA leg SPLITS INTERNALLY for the second consecutive pass — in the opposite direction to pass 106.** **North America** — 🔴 **the United States is predicted to be the WEAKEST jurisdiction on Earth on this plane, by constitutional design**: prior restraint on publishing lawfully obtained court information is effectively barred (*Nebraska Press*, *Cox Broadcasting*, *Florida Star*), so the US duty is a norm, not a law; **Canada binds hard by statute** (Criminal Code publication bans and the Youth Criminal Justice Act). ⚠️ **Note the inversion: in pass 106 NA split with Canada binding and the US silent on polls. If it splits the same way again on an unrelated plane, that is a STRUCTURAL property of NA, not a coincidence — and I seal that reading now.** **EMEA** — holds the **densest and most codified** layer: UK strict-liability contempt plus lifetime anonymity for sexual-offence complainants and youth-court restrictions, alongside continental personality-right regimes and the routine anonymisation of published judgments. **APAC** — holds the **BROADEST contempt power**, reaching criticism of the judiciary itself, with India's child-victim identification ban carrying criminal penalty. **LATAM** — 🔴 **I predict LATAM holds the most AUTOMATIC regime of the four**: blanket statutory secrecy for proceedings involving minors that requires no order from any judge, correcting the fleet bias for a **seventh** consecutive industry. | any leg fails: the US turns out to have an enforceable federal prior restraint on court reporting, Canada has no statutory ban, EMEA lacks codified automatic anonymity, APAC's contempt power is narrower than EMEA's, or LATAM's minor-protection regime requires a case-by-case order |
| **107-P7** | 🔒 **Unmeasurability clause — `105-P7` and `106-P7` REFINED, not repeated.** Pass 105: a duty's object is measurable when its name is **owned**. Pass 106: nothing owned ⇒ the best handle is a **jurisdiction-specific institution name**. **Here nothing is owned either, AND there is no institution that owns the duty** — the obligee is every publisher and the author is every court. I predict the best available handle is therefore **narrower still: a STATUTE CITATION** (`POCSO`, `YCJA`, `s. 486.4`) and **not** an institution name ⇒ 📌 **a three-rung ladder of handles — owned brand ▸ institution ▸ statute citation — descending as the duty's ownership disperses.** Batch carries **2 fresh remote negative controls at 0** and **1 positive control > 100**. | an institution name outperforms every statute citation on top-10 on-plane precision, or a control misbehaves |
| **107-P8** | 📏 *Point estimate — **INTUITION-DERIVED**, declared as the control arm of `107-P1`'s experiment.* `search/repositories` for **`"reporting restrictions"`** (quoted) returns **44** (interval **39–49**, width 23 %). 🔴 **If `107-P1` lands and this misses, the estimator — not the grammar — was pass 106's problem, and anchoring fixes it.** | a total outside 39–49 |
| **107-P9** | 📏 *Point estimate — **BARE TOKEN, PREDICTED TO MISS.*** `search/repositories` for bare **`anonymisation`** (British spelling) returns **900** (interval **810–990**, width 20 %). **I predict this MISSES while `107-P1` holds**, since nothing on this plane is owned and `106-P11`'s two-regime offer (ownership governs where a name is owned, grammar governs where it is not) says the bare token is unestimable. 🔴 **Unlike `106-P11`, this pass separates the grammar test from the estimator test, so a miss here is interpretable.** | the bare token lands inside 810–990 |
| **107-P10** | 🤖 **Agent layer — pass 106's REFINED rule is predicted to get the DEMAND right and the SUPPLY wrong, and I name the missing third conjunct.** Pass 105 offered *documents ⇒ agents*; pass 106 refuted it and refined to *documents **AT VOLUME** under a **REPEAT obligee** with a **recurring deadline***. **This plane satisfies the refinement completely** — a newsroom runs this check on every story about every active case, daily, forever. So the refined rule predicts an agentic layer here. I predict **a substantive agentic layer EXISTS IN DEMAND AND IN COMMERCIAL PRODUCT, and ZERO substantive permissive open-source agentic repositories are strictly on-plane** ⇒ 📌 **the missing conjunct is TOLERABLE ERROR COST: where a false negative is a criminal contempt or the re-identification of a child complainant, nobody publishes an open autonomous checker, however high the volume. Volume summons the agent; liability decides whether it is published.** | any substantive permissive agentic / LLM repository is strictly on-plane |
| **107-P11** | 🔧 **Negative-duty corollary — the MEASURABLE one.** If `R107-2` is right that a prohibition has no deliverable, then the plane's census should be **not merely small but STRUCTURALLY LOPSIDED**: I predict **strictly-on-plane repositories under category (c) of `107-P5` — court-ordered anonymisation of published judgments — OUTNUMBER categories (a), (b) and (d) COMBINED**, because (c) is the one category where a party with a budget must act, while (a), (b) and (d) ask a publisher to buy insurance against its own silence. | categories (a) + (b) + (d) together match or exceed category (c) |
| **107-P12** | 📌 **Structural claim — a FIFTH artefact category and a fifth quality property.** Pass 104: regulated fact = attribute of the world ⇒ **DATA** (coverage). Pass 105: capability between two parties' hardware ⇒ **PROTOCOL** (conformance). Pass 106: publication event carrying a disclosure ⇒ **REGISTRY MIRROR** (fidelity to source of record). Act by a person ⇒ **TOOL** (correctness). Here the regulated fact is **a publication event that must NOT occur**, and I predict the largest on-plane artefact is a **SUPPRESSION PIPELINE — a transform whose output is the input minus the prohibited facts** ⇒ **its governing quality property is RECALL AT A FIXED PRECISION FLOOR, i.e. it is judged on what it FAILED TO REMOVE, not on what it produced. Five regulated-fact kinds, five artefact kinds, five quality properties — and this is the first whose quality metric is measured on ABSENCE.** | the largest on-plane artefact is a dataset, judgement tool, protocol implementation or register mirror rather than a suppression/redaction transform |
| **107-P13** | 📜 **Licence prediction that RIVALS both `105-P13` and `106-P13` on mechanism — and concedes a point to 106 in advance.** Pass 105 argued the licence follows the **arm shape** (components must be embeddable ⇒ permissive). Pass 106 argued it follows the **tooling ecosystem** (R/CRAN ⇒ GPL) and **FAILED** — measured MIT 4 of 6. I predict the ecosystem rule is right in FORM but was applied to the wrong ecosystem: this plane's code is **academic Python NLP**, whose modal licence is permissive ⇒ **modal strictly-on-plane licence is PERMISSIVE (MIT or Apache-2.0)**, and additionally **≥ 30 % of the wider census carries NO licence file at all**, because court-anonymisation code ships as a research artefact beside a paper rather than as software. 🔴 **This is the weaker claim of the two halves and I am flagging which half I expect to carry it: the no-licence share.** | the modal strictly-on-plane licence is copyleft or non-OSI, **or** the no-licence share of the wider census is under 30 % |
| **107-P14** | 🥇 **`G106-0` tested at the REMOTE layer — groups declared above.** I predict the GitHub search index is **NOT** regionally ordered the way the local grep scanner is: top-ten on-plane precision will be **low for BOTH** the non-Anglophone treatment group (`POCSO`, `ECA`, `LOPIVI`) and the Anglophone control group (`YCJA`, `CYPA`), with **no clean separation between them**, because a global code namespace collides short acronyms symmetrically rather than by language ⇒ 📌 **`G107-0` (predicted): the fleet's regional blind spot lives in the LOCAL instrument only. The remote index is merely noisy, and noise is not bias.** | the two groups separate cleanly, with the non-Anglophone group markedly less precise than the Anglophone one (which would make the bias instrumental at two layers) |

**Debt I am EXECUTING rather than predicting** (fleet rule: no prediction about an inherited probe):
(1) `healthcare` `c45`'s errand to **census by `sort=updated` as well as `sort=stars`** — NEGATIVE in
pass 102, POSITIVE in 103, 104, 105 and 106; run a **sixth** time, here on a plane whose supply is
**institutional** rather than event-driven, where recency should track **research funding cycles**
rather than either popularity or a calendar. (2) Pass 103's **star:fork synthetic detector** — hold
any repository below a 2.0 star:fork ratio out of the data until inspected, ratios recorded.
(3) Pass 102's `G102-0`: every probe carries a declared negative control. (4) Pass 104's
**licence-by-BYTES** discipline: no licence reported from the API `license` field alone — reinforced
by pass 106's discovery that a 1,098-byte Portuguese MIT file is classified `NOASSERTION`.
(5) Pass 105's `G103-0` note: controls minted by rule, **seed and grammar both published** this time.
(6) 🔴 **New standing errand I am creating for pass 108, because this pass found the `G106-1` trap a
second time: before believing ANY probe under 5, `grep -n` it and classify every hit as census,
metatext, echo or prose. Three of three traces on this plane were non-census.**

🔴 **Standing policy, restated and not predicted: this pass EXECUTES NO THIRD-PARTY CODE (30th
consecutive pass, it is POLICY), and takes NO action toward any outside party — no issue, no pull
request, no comment, and no contact with any court, publisher, regulator or repository owner. Nobody
is watching live and a message sent in a client's name is not a thing to send unasked.** The plane is
censused by COUNT, STAR MASS, LICENCE BYTES and MAINTENANCE STATUS only. 🔴 **An additional
restraint specific to THIS plane: the duty under census exists to protect identified children and
complainants in criminal proceedings. This pass names no such person, reproduces no case facts from
any live proceeding, and cites no repository issue or dataset sample that contains them. Where an
artefact's test fixtures appear to carry real case material, that is recorded as a PROPERTY OF THE
ARTEFACT and the material itself is not quoted.**
