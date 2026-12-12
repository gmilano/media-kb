---
industry: media
region: Global
updated: 2026-12-12
---

# Sealed predictions — pass 99

**Plane:** the AI-generated-content disclosure & synthetic-media labelling plane — the duty to
*declare* that content is machine-generated or machine-manipulated: explicit/visible labels,
implicit/embedded marks (watermarks, metadata), provenance manifests, and the four regional duty
regimes (EU AI Act Art. 50, China's labelling measures, US state statutes, Brazil's pending bill).

**Sealed 2026-12-12T10:37:50Z, BEFORE the first search of this pass.** Scored in `agents/trending.md`.

**Why this plane, stated before searching:** `C2PA` already appears **350 times** in this KB and
`Article 50` **150 times**, but **no pass in 98 owns the plane** — provenance has only ever been a
*component* of other planes. The question this pass asks is therefore deliberately NOT "what is
C2PA": it is **who is obliged to label what, by when, in which region, and what does the obligation
cost to discharge.** Provenance-of-capture and disclosure-of-generation are different duties and
this KB has never separated them.

Rules kept from the fleet, each one honoured below: **one claim per id**; **at least two
predictions must be able to fail against something ALREADY MEASURED** (here `99-P2` against this
KB's "content law" and `99-P4` against pass 97's structural law); **at least three point
estimates with an interval no wider than 25 % of the estimate**; **no prediction about an inherited
probe** (those get EXECUTED, not predicted); **no prediction that merely re-publishes a number this
KB has already printed**; and — new from healthcare pass 33, which nearly lost a finding to it —
**any prediction about a CEILING or MAXIMUM must declare its inclusion criterion at sealing time.**

| id | prediction | what would falsify it |
|---|---|---|
| **99-P1** | 📏 *Point estimate.* `search/repositories?q=C2PA` returns **140 ± 17** repositories (interval 123–157, width 24 % of estimate). | a total outside 123–157 |
| **99-P2** | 🎯 **Against already measured: the content law inverts a SECOND consecutive pass, but for a NEW reason, and that reason is a third form.** The vocabulary a deliverable must emit here (the C2PA manifest spec, IPTC `digitalSourceType`) is **open and redistributable** — so the binding constraint is neither a licence fee (ISRC/EIDR/ISWC) nor register access terms (pass 98) but **membership of a PKI trust list**: to sign a conformant manifest you need a certificate from an authority on the C2PA trust list. **The gate is a certificate, not a vocabulary.** | the emitted vocabulary turns out proprietary/subscription, OR signing turns out to need no recognised-authority certificate |
| **99-P3** | 📏 *Point estimate.* The strongest agentic probe on the plane, `"content credentials" agent` **quoted**, returns **< 5** repositories; and `"synthetic media" agent` likewise **< 5**. | either ≥ 5 |
| **99-P4** | 🎯 **Against already measured: the structural law holds at the pipeline tier and has NO platform tier to break.** Pass 97 measured pipeline-permissive / platform-copyleft. I predict this plane is **majority permissive at the pipeline tier** AND that **the platform tier is EMPTY** — there is no deployable "labelling platform", only libraries. | platform tier turns out non-empty with ≥ 3 real deployable systems, or the pipeline tier comes out majority copyleft |
| **99-P5** | 📏 *Point estimate with its inclusion criterion declared at sealing, per healthcare p33.* **Inclusion = repositories whose PRIMARY purpose is provenance or labelling of AI-generated media** (signing, embedding, verifying, or watermarking for disclosure). **Excluded:** general ML/vision/codec libraries, watermark-*removal* tools, and anything whose provenance support is one feature among many. Under that strict boundary the **star ceiling of the plane is ≤ 3,000★**. | any strictly-on-plane repo above 3,000★ |
| **99-P6** | 🌍 Regional shape, four independent legs: **APAC holds the strongest IN-FORCE instrument** (China, requiring both explicit and implicit labels); **EMEA holds the largest PENDING date** (AI Act Art. 50); **North America is state-level and fragmented with no federal labelling duty**; **LATAM has nothing in force.** | any leg wrong |
| **99-P7** | 🔒 Unmeasurability clause — **8 for 8 across industries if it holds.** `"AI disclosure tracking"`, `"labelling obligation tracking"` and `"synthetic content tracking"`, each **quoted**, return **0 repositories in all of GitHub**. | any one > 0 |
| **99-P8** | 🔬 **Cross-industry invariant, falsifiable against another KB's measurement and NOT against a number this KB has published.** healthcare pass 33 published a *normalised* MIT constant of **1,020 B / `fe2a9817987f`**. I predict it reproduces on **≥ 3** repositories measured this pass. (Media's own published 859 B / `eaf9b7a559ea` is a *collapsed* figure under a different rule — pass 98's own log records that it did not reproduce — so this pass EXECUTES both rules rather than predicting either.) | healthcare's normalised constant fails to reproduce on 3 or more repos |
