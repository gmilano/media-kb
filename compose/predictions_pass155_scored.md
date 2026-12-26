---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 155 — predictions, scored

Sealed in `compose/predictions_pass155.md` at commit `065377e`, **before the first search**.
**7 HIT — 1 REFUTED (as a limb) — 3 PARTIAL.**

| id | claim | verdict |
|---|---|---|
| `155-P1` | a minimal generator can be built and run against synthetic data in one pass | **HIT** — `p155-article28/`: schema, generator, validator, renumber checker, gap mapper, 2 reports, 10/10 negative controls |
| `155-P1a` | the items can be read **verbatim** via the repository-mirror channel | **HIT** — two independent agreeing mirrors (70,497 B / 72,693 B) plus the commencement diff (62,160 B) |
| `155-P1b` | **no permissive repository implements the seven-item schema** | **HIT** — 39 hits, **all** path-classified as statute dumps; 0 schemas, 0 migrations, 0 generators |
| `155-P2` | ≥ 1 Article 28 item has **no counterpart field** in the DSA schema | **HIT, far wider than predicted** — **3 of 7 items** and **29 of 42 leaves** unmapped (30 % coverage) |
| `155-P2a` | the artefacts differ in **cardinality** | **HIT** — row-per-decision (`uuid`,`puid`,`platform_id`,`softDeletes`) against document-per-provider-per-year |
| `155-P3` | Korea binds a **UI-layer** notice, not in-file metadata | 🟡 **PARTIAL — negative limb REFUTED.** The UI notice is mandatory even on the machine-readable route ✅; but in-file **is permitted**, with **no format named**. Korea is a third category, not Japan's |
| `155-P4` | **no** binding AI-specific obligation enacted in Mexico in 2026; "landmark amendments" are telecom or copyright | **HIT** — copyright (Art. 87 LFDA, 2026-05-14), plus labour and film; and the contradiction was **inside a single source** |
| `155-P5` | ≥ 1 region returns no new in-force instrument, written down as a gap | **HIT** — Chile, Colombia, Argentina probed and empty (`155-G1`); India likewise (`155-G5`) |
| `155-P6` | this pass's own instruments break **≥ twice** | **HIT — four times** (`155-D1`–`155-D4`), **sixth consecutive pass** |
| `155-P7` | the statute's **name** stays unusable, the **promulgation number** works | 🟡 **PARTIAL** — the numbers work (15 / 121 hits, every one resolvable); but the **name** returned **344** hits and *was* usable as a locator. What fails is the name **as a count**, which is `152-R3`, not a new finding |
| `155-P8` | the 指針 is **still unpublished** | 🟡 **PARTIAL** — the final instrument is unpublished ✅ (promulgation expected early January 2027), but a substantive **draft has been public since 2026-10-23** and was **決定 on 2026-12-15**. "Unpublished" was concealing a knowable specification |

## What the sealed file got right about itself

`155-P2` was sealed as *"the prediction this pass most wants to be wrong about"*, on the grounds
that total mapping would collapse the engagement to a schema port. **It held at 30 %**, and the
consequence is written into the files: Pattern 446's "start from the reference design" is replaced
by **Pattern 449**, which keeps the Commission's platform for submission, validation, retention and
researcher access and discards its field list.

## What the sealed file got wrong about itself

The seal inherited the KB's phrase **"seven-item"** without a revision qualifier and carried it into
`155-P1` and `155-P1b`. The in-force Act has **six** items. The predictions are scored as written
and the error is recorded as `155-R1` rather than quietly corrected: **a statutory item count is
meaningless without its revision**, and this pass's own sealed predictions are the specimen.

## Pre-seal facts, held to

All five "measured before sealing" items held and none was later re-presented as a finding. The
first — that `php` and `composer` are present, **inverting `149-R1` on the one plane that needed a
web runtime** — is recorded in the seal and not claimed here.

## Declined, as sealed

`152-R0` honoured for a **fourth** pass: this pass BUILT and did not PUBLISH. Nothing was pushed to
`contentauth/c2pa-rs`, `digital-services-act/transparency-database`, `kissge/elaws-history` or any
other upstream; no issue was opened; `p151_diagnostic_1site.patch` remains unsent. The most
actionable finding of the pass — that art. 18's cross-references go stale on 2027-03-01 — is
**left for a human**, and said so in the nominations.
