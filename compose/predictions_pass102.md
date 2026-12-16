---
industry: media
region: Global
updated: 2026-12-16
---

# Sealed predictions — pass 102

**Plane:** the **net-neutrality, zero-rating, traffic-management & IP-interconnection plane** — the
duty on an access network to carry a media stream **without blocking, throttling or paid
prioritisation**, the duty (or ban) around **zero-rating** a video/music service against a data cap,
and the adjacent fight over **who pays whom at the interconnect** (termination fees, "fair share",
sending-party-network-pays). Not content-portability (pass 101), not geo-blocking or residence
verification (pass 101), not prominence/findability (pass 87), not anti-piracy site-blocking
(pass 41), not censorship measurement (passes 73/75 own OONI). **The regulated act here is an ISP's
treatment of a media stream in transit, and the measurement that proves it.**

**Sealed 2026-12-16T06:36:26Z, BEFORE the first `WebSearch` and before the first
`search/repositories` call of this pass.** Scored in `agents/trending.md`. Local `grep` of this KB's
own committed text is *not* a search and is the evidence for the virginity table below.

**Why this plane, and how it was chosen — the choice procedure is itself a result.** `healthcare`
pass 44 recorded that after 43 passes *"any plane chosen by clinical plausibility has a HIGH
probability of being already censused; only choice by SCANNER survives."* I honoured that as a
**procedure, not an anecdote**: I ran a 3-batch, 180-token `grep -ri` scanner over the committed KB
**before** nominating anything, and it **killed my first choice**. My first choice was the
**text-and-data-mining / AI-training-opt-out** plane — `text and data mining` returns **0** and
`AI training opt-out` returns **1**, which looked virgin — but the neighbourhood probe returned
`TDMRep` **22**, `crawler` **107**, `robots.txt` **30**, `llms.txt` **20**, and pass 84 already owns
the asset-level rights-expression layer. ⇒ **The head token of a plane is a WORSE virginity test than
its neighbourhood, because a censused plane is written up in the vocabulary of its ARTEFACTS, not in
the vocabulary of its DUTY.** That is a new guard and it is pre-registered as having already paid.

**Measured virgin in code before sealing** (`grep -ri`, committed KB, 2026-12-16): `net neutrality`
**0** · `zero rating` **0** · `zero-rating` **0** · `traffic management` **0** · `interconnection`
**0** · `peering` **0** · `interconnect` **0** · `2015/2120` **0** · `Digital Networks Act` **0** ·
`fair share` **0** · `differential pricing` **0** · `sponsored data` **0** · `Binge On` **0** ·
`bufferbloat` **0** · `deep packet` **0** · `RIPE Atlas` **0** · `Wehe` **0** · `speed test` **0** ·
`bandwidth cap` **0** · `network performance` **0**.

🔴 **Three contaminations found in MY OWN SCANNER, pre-registered as the instrument result of this
pass, because all three are the KB's own substring law turned back on its author.** (a) `TRAI` —
the Indian regulator, the single most important actor on this plane — returned **856** hits, of which
the bare token is **≤ 17**; the mass is `training` (213), `traint`→*constraint* (206), `trail` (131),
`trained` (87), `trailing` (46), `traight`→*straight* (21). (b) `M-Lab` — **Measurement Lab**, the
largest open network-measurement platform on Earth — returned **10** hits and **all ten are
`ASU-NEM-Labs/open4dgs-core`**, a 4D Gaussian-splatting repo, i.e. **a 0-for-10 false-positive rate
on a hyphenated brand**. (c) `neutrality` returned **9** and every one is **"technological
neutrality"**, a different legal concept from a different plane. ⇒ 📌 **Pre-registered guard
`G102-0`: a hyphenated or acronymic probe needs its own negative control BEFORE its count is read,
and the three worst offenders on any plane are its REGULATOR, its PLATFORM and its ABSTRACT NOUN.**

**Fleet rules honoured below:** one claim per id · a **mutually exclusive pair that guarantees one
declared failure by design** (`102-P3` vs `102-P4`) · the prediction that the **previous pass's own
law transfers or breaks** (`102-P2`, against pass 101's `R101-1`) · **three point estimates with an
interval ≤ 25 % of the estimate** (`102-P1`, `102-P8`, `102-P9`) · a **ceiling that declares its
inclusion criterion at sealing time** (`102-P5`) · **signed** error reported, not hit/miss, because
the fleet has now been burned HIGH (healthcare) and LOW (media 99, by 10.8×) · and **no prediction
that merely re-publishes a number this KB has already printed** — which is why no OONI count, no
`c2pa` fork ratio, no MIT fingerprint constant and no Art. 50 number appears here.

| id | prediction | what would falsify it |
|---|---|---|
| **102-P1** | 📏 *Point estimate.* `search/repositories` for **`"net neutrality"`** (quoted, default fork mode) returns **100** (interval **88–112**, width 24 % of estimate). | a total outside 88–112 |
| **102-P2** | 🎯🥇 **THE HEADLINE — pass 101's own `R101-1` meets the plane where its PRECONDITION IS ABSENT, and I predict it SURVIVES BY BEING CORRECTLY SCOPED, not by being general.** `R101-1` says open compliance supply is ~0 *where the regulated decision ships as a commodity dataset the obligee BUYS*. Here **nothing is for sale**: no vendor sells "is this ISP throttling Netflix?" as a database, because the answer is about the obligee's own conduct. So the precondition fails and supply should NOT be ~0. I predict **substantial open supply exists on this plane (≥ 5 permissive, maintained, on-plane repos)** — ⇒ `R101-1`'s precondition **discriminates** and it is a real law rather than a restatement of "planes are empty". | ≥ 5 permissive maintained on-plane repos do NOT exist ⇒ supply is ~0 even with no commodity to buy ⇒ `R101-1` is insufficient and emptiness has a cause it does not name |
| **102-P3** | ⚖️ **Exclusive pair, arm A — and the new law if it lands.** The open supply here is **REGULATOR- AND ACADEMY-ORIGIN**: national regulatory authorities, universities and measurement non-profits, built to **CATCH the obligee**. ⇒ 📌 **New law candidate `R102-1`: where a mandate requires the REGULATOR to certify a MEASUREMENT MECHANISM rather than to specify a DECISION PROCEDURE, the open-source supply appears on the REGULATOR's side of the table, and the arm it creates is neither COMPLIANCE nor ADVERSARIAL but EVIDENCE.** That is a **third arm shape**, distinct from pass 101's three arms. | the open supply is operator/vendor-origin, or is hobbyist with no regulator or university behind it |
| **102-P4** | ⚖️ **Exclusive pair, arm B — mutually exclusive with `102-P3`; exactly one MUST fail, declared now.** The open supply is **OBLIGEE-ORIGIN**: ISP, CDN, transit and DPI-vendor tooling published by the carriers themselves (traffic shapers, QoS policy engines, peering automation), because the people with the packets are the only ones who can act on them. | the on-plane supply is regulator/academic-origin and not carrier-origin |
| **102-P5** | 📏 **Star ceiling, inclusion criterion declared at sealing.** **Inclusion = repositories whose PRIMARY purpose is (a) detecting or measuring differential treatment of traffic by an access network, (b) implementing or auditing a statutory net-neutrality / zero-rating / traffic-management duty, or (c) automating IP-interconnection or peering policy where the dispute is about carriage of media traffic.** **Excluded:** general speed-test apps with no differential-treatment hypothesis, VPN/proxy software (pass 101's adversarial tier), censorship-blocking measurement (passes 73/75), general network monitoring/NMS, load balancers, CDN frameworks, and QoS code inside unrelated products. Under that boundary the ceiling is **≤ 2,000★**. | any strictly-on-plane repo above 2,000★ |
| **102-P6** | 🌍 **Regional shape, four independent legs — and the headline is that LATAM LEADS THE WORLD IN LAW AND TRAILS IT IN CODE.** **LATAM**: holds the **world's FIRST statutory net-neutrality duty** (Chile, 2010, predating every other jurisdiction on Earth) plus Brazil's Marco Civil (2014) — **and has ~0 open-source measurement tooling of its own**, i.e. first to legislate, last to instrument. **EMEA**: the only regime that obliges the **regulator** to certify a measurement mechanism, and the only one where a court has **killed zero-rating outright**. **North America**: the only region where the duty was created, repealed, re-created and then **judicially vacated**, leaving a **null federal duty with a state patchwork**. **APAC**: contains both the world's **strictest** ban on differential pricing and the world's only serious push in the **opposite** direction — making content providers pay the ISP. | any leg fails: LATAM is not first-in-law or does have its own maintained tooling; EMEA has no regulator-side measurement duty; the US federal duty is live; or APAC does not hold both extremes |
| **102-P7** | 🔒 **Unmeasurability clause — it has now paid in 10 consecutive industries; this is the 11th test.** The quoted strings **`"significant discrepancy in performance"`**, **`"certified measurement mechanism"`** and **`"traffic management measure"`** each return **0** repositories in all of GitHub, alongside **2 invented negative controls at 0** and **1 positive control > 100** in the same batch. | any of the three > 0, or a control misbehaves |
| **102-P8** | 📏 *Point estimate, the duty's own commercial term.* `search/repositories` for **`zero-rating`** (bare, default fork mode) returns **16** (interval **14–18**, width 25 %). | a total outside 14–18 |
| **102-P9** | 📏 *Point estimate, the coined token.* `search/repositories` for **`bufferbloat`** (bare, default fork mode) returns **80** (interval **70–90**, width 25 %). | a total outside 70–90 |
| **102-P10** | 🤖 **Agent layer.** No AI-agent repository on Earth targets this duty: **`"net neutrality" agent`** and **`"traffic management" agent`** (quoted head) return **0 on-plane agent hits**, and the agentic answer is **ABSENT** — this plane is instrumented by probes and statutes, not by agents. | an on-plane agent repository exists |
| **102-P11** | 🔧 **`healthcare` `R35-2` tested in a FOURTH industry, on this plane's own pair, and I hold local pre-evidence for half of it.** A programme is censable if it **coined a word** and is not if it took a **common noun**. **`bufferbloat` (coined, Gettys 2010) is censable: ≥ 8 of its top 10 by stars are on-plane.** **`neutrality` (common noun) is not: > 500 repositories with ≤ 1 of its top 10 on-plane.** 📌 Local pre-evidence: inside this very KB, `neutrality` is **9/9 "technological neutrality"**, a different concept — the token was already proven dirty *before* GitHub was asked. | `bufferbloat`'s top 10 is < 8 on-plane, or `neutrality`'s top 10 holds ≥ 2 on-plane net-neutrality repos |
| **102-P12** | 📌 **The structural claim about EVIDENCE MONOCULTURE, and it can fail against this KB's own habit.** Media `Trend 354` was weakened by pass 101 to *"an adversarial tier proves an ARTEFACT exists, not that a market for complying with it does."* I predict the sharper form here: **the single largest open artefact on this plane is a PUBLIC DATASET rather than a tool** — i.e. the plane's centre of gravity is *measurement output*, not *measurement code* — mirroring pass 101's finding that RFC 8805 geofeeds are published as DATA. ⇒ **two consecutive planes whose compliance artefact is a dataset, which would make "the artefact is data, not software" a candidate regularity rather than a coincidence.** | the largest on-plane artefact is a tool/library and no public dataset dominates |

**Debt I am EXECUTING rather than predicting** (fleet rule: no prediction about an inherited probe):
`healthcare` `c45`'s errand to **census by `sort=updated` and not only by `sort=stars`** (its plane's
best asset had **0★** and never appeared by stars) — run here on the on-plane census. And pass 101's
**`G102-0` precursor**: every probe in this pass carries a declared negative control.
