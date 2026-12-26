---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 152 — scored predictions

> Scored against `predictions_pass152.md`, which was sealed in commit `0cb6d9a` **before the first
> search of this pass** and pushed before any research began (remote HEAD verified at
> `0cb6d9af9d6a6cafaf37a8aefa56f320b0d91775`).
> **Scoring rule, inherited and applied literally: HIT only if the falsifier was actually tested and
> did not fire. "Not probed" scores UNSCORED, never HIT, and is a DISTINCT entry from "probed and
> refused" (`151-R9`).**

| id | claim | verdict |
|---|---|---|
| `152-P1` | the recommended architecture produces TWO copies | 🥇🥇🥇 **HIT** |
| `152-P2` | the permissive writer has no existence check | ⚠️ **SPLIT** |
| `152-P3` | no implementation anywhere enforces the single-copy rule | 🔴 **REFUTED** |
| `152-P4` | no single party can write a conformant label alone | 🔴 **REFUTED** |
| `152-P5` | the New York measure names a standard or a body | 🥇🥇 **HIT** |
| `152-P6` | ≥ 3 of the v1-clean policies fire | ⛔ **UNSCORED (not probed)** |
| `152-P7` | this pass's own instrument breaks in the hand | 🥇 **HIT (four defects)** |
| `152-P8` | all four regions return a dated instrument; ≥ 1 is not a restatement | 🥇 **HIT** |

**4 HIT — 2 REFUTED — 1 SPLIT — 1 UNSCORED.** **Seventh consecutive pass of this KB in which a
REFUTED or self-correcting line produces the headline** — and the first in which the line corrected is
this KB's own published recommendation.

---

## `152-P1` — HIT 🥇🥇🥇

Measured in a real PNG with real CRC32s, four arms, in `singlecopy_gate.py` and `arm_d_matrix.py`:

| architecture | copies | CN cl. 6.1 c) | producer elements | NY § 1512 | cl. 6.1 a) |
|---|---|---|---|---|---|
| A producer only | 1 | PASS | 3/3 | PASS | 3/5 |
| **B post-packager sidecar (passes 148–150)** | **2** | **FAIL** | 3/3 | PASS | 5/5 |
| C in-place merge-replace | 1 | PASS | 3/3 | PASS | **5/5** |
| D in-place naive overwrite | 1 | PASS | **0/3** | **FAIL** | 2/5 |

The falsifier — *"the two collapse into one label by construction"* — was tested and did not fire:
`arm_b_copies: 2`, with `arm_b_crc_ok: true`, `arm_b_both_parse: true` and
`arm_b_payloads_differ: true`. Two independently valid labels in one file.

**The finding that makes it more than a score:** arm A satisfies both statutes and is *still* not
conformant, because clause 6.1 a)'s elements **4)** and **5)** are the propagator's. A producer alone
cannot write a complete label; a propagator as a second writer cannot write a lawful one. **Exactly
one of four architectures works, and this KB had been recommending a different one for three passes.**

## `152-P2` — SPLIT

**First limb REFUTED.** The sealed text said the writer *"contains no read of an existing
file-metadata implicit label"*. It does: `XmpAigcPacket.extractAigcJson`. The claim was wrong and is
withdrawn.

**Second limb HIT.** `build()` takes only `aigcJson`, emits a complete packet with a fresh
`<?xpacket begin?>` header and footer, has no existence branch, and **is wired to the reader nowhere
in the file**. Run twice it yields two packets — which is arm B, measured above.

🔴 **The sharpest form was not predicted at all.** The file's KDoc states
*"已有内容时按属性更新,不整体覆盖"* — *"when content already exists, update by attribute, do not
overwrite wholesale."* **The documentation describes arm C and the code implements arm B.**
`150-G4` — a comment is not a testable assertion — reproduced in the one file this plane turns on.

## `152-P3` — REFUTED

[`jeffstric/ZJT`](https://github.com/jeffstric/ZJT) `utils/aigc_marking.py` implements an
**idempotence guard**: `has_aigc_label(path)` → return without writing; where `extra_fields` are
requested it reads the existing label and only falls through if a requested key is missing. Across
png/jpeg/mp4/mov/mp3/wav, with post-write verification, and a JPEG path documented as *"已有 XMP APP1
→ 原位替换 payload"* — in-place payload replacement. **The falsifier fired. Someone does implement
clause 6.1 c).**

🔴 **And the refutation is worse news than the prediction would have been.** Its `LICENSE` is
**5,447 B** of *"a modified version of the Apache License 2.0, with the following additional
conditions"*: a multi-workspace prohibition, mandatory derivative branding, an Enterprise gate.
**The only correct implementation of the single-copy rule on Earth is one Globant cannot build on**
(`152-G6`). The prediction was wrong about the world and right about the commercial position.

## `152-P4` — REFUTED

`element_audit.py`: **three** implementations carry all five element names —
`wangzhishou/OneBox :: AIGCInfo.kt`, `volcengine/ve-tos-java-sdk :: AIGCMetadata.java`, and
`wiltodelta/remove-ai-watermarks :: metadata.py`. The two-party split is a fact about **who supplies
which value**, not a limit on what one library can represent. Withdrawn.

🔴 **Which three is the finding.** One is a **watermark-removal** tool. **The most complete permissive
model of China's labelling schema sits inside software built to strip it** (`152-R3`).

## `152-P5` — HIT 🥇🥇

`S6954--A` § 1510(1) names both, verbatim: *"communicated as a content credential pursuant to the
**Technical Specification for Content Credentials published by the Coalition for Content Provenance
and Authenticity**, or relevant standards … published … by an **established standards setting
body**."* The falsifier — *"it names neither"* — was tested against the text and did not fire.

**The channel finding is the transferable part.** `www.nysenate.gov` returned **HTTP 403 at the
proxy**; the text was then found as a **full-text mirror inside a repository**. That is pass 151's
`151-R2` lesson — a mirror in a repo reaches what the official host will not — applied to a **state
statute** rather than a national standard. It now holds for both. Committed with SHA-256 at
`compose/code/p152-singlecopy-gate/corpus/`.

🔴 **Declared limit (`152-G7`):** the print read is **`6954--A`**. Coverage names **`S6954B`/`A6540E`**
as signed and reports agreed chapter amendments. **Print differences were not measured**, and every
quotation is marked as the `--A` print rather than as the enacted text.

## `152-P6` — UNSCORED (not probed)

`opa` was **absent in this container for the fourth consecutive pass** (`149-R1`) despite pass 151
building it from source — a fresh container inherits nothing. The build prerequisite therefore
blocked the firing census **before** the permission question of pass 151 could arise, and the pass
spent its budget on the headline plane. Per the seal this is **UNSCORED, never HIT**, and per
`151-R9` it is recorded as **"not probed"** — deliberately a different entry from pass 151's
**"probed and refused"**, because the two have different causes and different remedies.

**Per nomination 3's own stopping rule — *"twice is a measurement, three times is a loop"* — `151-G3`
is CLOSED UNMEASURED and is not nominated again.**

## `152-P7` — HIT, four defects

Enumerated with their controls in `compose/code/p152-singlecopy-gate/README.md`. **Twelfth
consecutive pass.** Two are worth the scorecard space:

* **Defect 2 was a false negative in the rider screen, and it was caught by *reading* a licence rather
  than by screening it.** The screen reported **clean** on the one repository whose licence blocks the
  engagement.
* **Defect 3 was created by fixing defect 2**: adding `additional term|additional condition` to the
  rider vocabulary made the screen fire on **every canonical Apache-2.0 file on Earth**, because
  **Apache § 4 itself says "additional or different license terms and conditions"**. Four census rows
  were instantly mislabelled. Fixed with a masthead discriminant, **re-tested in both directions**
  per `149-R3`.

Defect 4: `orphan_check.py` with no arguments printed `rows analysed: 0  flagged: 0` and exited 0 — a
clean report over nothing. Re-run correctly: **16,559 rows analysed, 0 orphans, 0 placeholders.**

## `152-P8` — HIT

All four regions returned a dated instrument and **three of four are not restatements** of their
pass-151 entries:

* **NA** — the New York text itself, read in full: § 1510(1) names C2PA, § 1511(2) sets five elements,
  § 1512 bars degradation **with no feasibility defence**, § 1514 sets **$25,000 per violation**,
  § 3 sets the **180th day**. New.
* **EMEA** — the **Code of Practice on Transparency of AI-generated Content**, published
  **2026-06-10**, voluntary but **evidence of compliance** with Article 50's binding duties, split
  into **provider (marking + detection)** and **deployer (labelling)** sections. New; pass 151's entry
  was the Digital Omnibus and the 2026-12-02 grace-period expiry.
* **LATAM** — Mexico's **2026-03-10 dual-system initiative** (technical metadata *and* visible
  labelling) and the **in-force 2026-05-14** reform of the Ley Federal del Trabajo and Ley Federal del
  Derecho de Autor against AI cloning. New; pass 151's entry was Brazil's urgency vote and TSE 23,755.
* **APAC** — an extension rather than a restatement: Korea's Article 31 and India's 2026-02-20 IT
  Rules are placed against China's clause-level text, and **Japan produced its first dated lead in six
  passes** (a June 2026 Public Offices Election Act amendment, secondary and conflicting — recorded as
  `152-G3`, not as a finding).

The falsifier — *"a region returns nothing"* — did not fire. **Six gaps are nonetheless written down
with the queries that produced them** (`152-G1`–`152-G7` in `intel/market.md`), including **Vietnam,
not probed at all**, because silence looks exactly like coverage.
