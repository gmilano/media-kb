---
industry: media
region: Global
updated: 2026-12-26
---

# Pass 152 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result from this pass. Scored in `predictions_pass152_scored.md` at
> close. Pass number measured from the repository (`predictions_pass151*` is the newest and it has a
> `_scored` twin, so 151 is CLOSED), not from `rotation.json`.

**Plane: EXECUTION #11 — THE SINGLE-COPY RULE.** Taken verbatim from this KB's own nomination 1 for
pass 152. Pass 151 read the normative text of **GB 45438—2025** after eight passes and found clause
**6.1 c)** at line 411 of the committed mirror:

> `c) 人工智能生成合成的内容文件中,应仅保留一份文件元数据隐式标识。`
> — "in an AI-generated synthetic content file, **only one copy** of the file-metadata implicit label
> shall be retained."

Passes 148–150 built, validated and recommended a **post-packager** signer — a second writer that
attaches the label after the packaging step that destroys it. Clause 6.1 a) lists **five** mandatory
elements, of which **4) content-propagation-service-provider** and **5) content-propagation number**
are the *propagator's* elements, not the producer's. So the standard both **anticipates a second
party** and **forbids a second copy**. This pass tests this KB's own recommended architecture against
that rule, rather than asserting it conformant.

Secondary planes, all from this KB's own nominations: **nomination 4** (`151-G2`, read the New York
synthetic-image metadata measure), **nomination 3** (`151-G3`, `fire_census.sh` — third and final
attempt per that nomination's own stopping rule), and the standing region method.

## Measured BEFORE sealing, and therefore NOT predictions

Six facts were established before this file was written, and are recorded here so that none can later
be presented as a finding of this pass:

1. 🔴 **`149-R1` reproduces for the FOURTH consecutive pass.** `opa` is **ABSENT** in this container
   again, despite pass 151 having built it from source — a fresh container does not inherit a prior
   pass's build. Also absent, as in passes 149–151: `shaka-packager`, `packager`, `MP4Box`, `gpac`,
   `mp4fragment`, `mp4info`. **Newly measured absent and relevant to this plane: `exiftool`** — the
   obvious XMP-packet reader is not here. Present and usable: `ffmpeg` **6.1.1-3ubuntu5**, `ffprobe`,
   `cargo` **1.100.1**, `rustc` **1.100.1 (2026-11-25)**, `node` **v22.24.0**, `npm`, `go`, `jq`,
   `gh` (authenticated), `git`, `python3` **3.13.18**, `pip3`, `curl`, `rg`, `pdftotext`.
   **A nomination may name tools; it may not assert them installed** — fourth pass running.
2. `rotation.json`'s `media` field reads **198** on open; the maximum noise id actually present in
   these files is **`#402`**. The field is therefore **204 behind**, a **TWENTY-FIRST consecutive
   stale reading**, and pass 151's promise to correct it at close **again did not happen**.
   **Publication is from `max(local) + 1` = `#403`, never from the field.** Whether this pass keeps
   the promise is a fact about this pass's commit, not a prediction.
3. The numbering series were computed **numerically**, not by file order: `## Pattern N` max **436**
   → this pass numbers from **437**; `## PN` max **70**; `### PN` max **63** → from **64**;
   `Trend N` max **619** → **620**; gap and rule ids are `152-Gn` / `152-Rn`.
4. The file conventions were read from the files, not copied from another industry's notes:
   `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
   `intel/market.md` and `compose/patterns.md` **append at EOF**; the two `trending.md` files
   **prepend** a dated `## YYYY-MM-DD (pass NNN)` section; `intel/market.md` carries **four** `###`
   regions under `## Opportunities by region — pass NNN` and has **no** `### Global`.
5. **Clause 6.1 c) and the five elements of 6.1 a) were read from the mirror committed by pass 151**
   (`compose/code/p151-diagnostic-gate/corpus/GB45438-2025_pdftotext_mirror.md`, line 411 and lines
   404–411) before this file was written. That reading is **prior work of this KB, not a search
   result of this pass**, and the predictions below are about what happens when code meets that
   clause — not about what the clause says.
6. 🔴 **NOMINATION 2 IS DECLINED, AND DECLINED FOR A STATED REASON RATHER THAN DROPPED.** Pass 151
   nominated *"OPEN THE PULL REQUEST"* against `contentauth/c2pa-rs`. This pass is a **scheduled,
   unattended run**: no human is watching, the repository is **outside this session's GitHub scope**,
   and opening a pull request against a third party's project is an **outward-facing act** that the
   standing instructions for this KB do not call for. It is therefore **not done**, and it is
   **reported as not done** rather than scored. `p151_diagnostic_1site.patch` remains committed,
   green and ready for a human to send. **This is recorded as `152-R0`: an unattended run may build
   a contribution, and may not publish one in someone else's name.** The nomination is not re-listed
   for pass 153 in the expectation that an unattended pass will do it.

**Channel declared before the numbers (`152-R1`, inheriting `143-R1` → `151-R1`):**
`repos/{owner}/{repo}` is scoped to this session's attached repositories and will **NOT** be used as
an existence check — outside that set it returns `null` rather than an error (`148-R4`). Existence by
**`git ls-remote`**, which is an existence test and **not** an identity test (`145-R3`, `147-R3`).
Stars/push by `search/repositories` with a `repo:` qualifier. Licence **by bytes** from
`raw.githubusercontent.com`, **every** spelling collected and never the first (`Pattern 414`),
whitespace normalised before matching the grant verb (healthcare `3052-R4`), screened for a **rider**
above the permissive text and **not only at the head of the file** (`145-R2`), with a **copyleft
exclusion** in the rider screen (`151-R7`: `Additional Terms` is GPL clause 7's own heading), and
**no licence byte count published as an identity test** (`148-R3`). Every `search/code` probe carries
`-repo:gmilano/media-kb` (healthcare `3052-R3`). **No `main`/`master` two-branch probe** (`147-R2`).
Matches classified by **path** before being counted (`147-R4`); a matching **line** is not evidence of
what code does (`Trend 560`). Every instrument is run **from its published location**. A standard's
**identifier** is not a way to find its **text** (`151-R2`); a **line number from a previous pass** is
not a site (`151-R3`); a **public API site** is not an on-path site (`151-R3`); a format gate measured
in **one direction** is not measured (`151-R4`); a successful `cargo build` is not proof an enum change
is non-breaking (`151-R5`); a registry's membership is not an index of what it is named after
(`151-R6`); **"not probed" and "probed and refused" are not the same scorecard entry** (`151-R9`).
`git apply --check` is not evidence that a patch works (`148-R1`); byte-preservation is not evidence of
C2PA compliance (`148-R2`); a census excluding the reference implementation is not a census of the
plane (`149-R4`); a false-positive fix not re-tested for false negatives is worse than the defect it
replaces (`149-R3`); licence permissiveness is not a proxy for conformance (`150-R2`); "executable
policy" is a claim about a runtime and must be run (`150-R3`). `curl -sI` is **not** a verifier (403
for everything, **17th** pass). **`WebFetch` stays retired.** `cargo`, `ffmpeg`, `git clone`,
`apt-get`, `npm`, `go`, `python3`, `gh api` and `WebSearch` are on the usable list.

---

## `152-P1` — The recommended architecture produces TWO copies (nomination 1, the headline)

**A producer-written Annex E file-metadata implicit label plus a post-packager propagator label
produces TWO retained copies of that label in the same asset**, making the post-packager architecture
this KB built and recommended across passes 148–150 **non-conformant with clause 6.1 c) in China**.

**Falsifier:** the two collapse into one label by construction — i.e. the second write replaces rather
than adds, in the container this KB actually recommends. If it fires, Annex E's equality rule is the
mechanism, this KB's architecture is vindicated, and **that** is what gets documented.

## `152-P2` — The permissive writer has no existence check (nomination 1, second limb)

**The Apache-2.0 writer committed to this KB's corpus
(`apache_wangzhishou_OneBox_XmpAigcPacket.kt`, 5,076 B) emits its packet unconditionally: it contains
no read of an existing file-metadata implicit label and no branch that updates one in place.** Run
twice — producer then propagator — it therefore yields two packets rather than one.

**Falsifier:** it reads or dedupes an existing label. Tested by reading the committed file, not by
reasoning from its size.

## `152-P3` — No implementation anywhere enforces the single-copy rule

**Zero open-source implementations reachable in this pass's census contain a de-duplication or
single-copy check for the file-metadata implicit label** — i.e. clause 6.1 c) is implemented by
nobody, and the conformance failure in `152-P1` is industry-wide rather than specific to this KB.

**Falsifier:** at least one implementation checks for, removes, or refuses a second copy.

## `152-P4` — No single party can write a conformant label alone

**The five mandatory elements of clause 6.1 a) split across two parties — 1)–3) are the producer's and
4)–5) the propagator's — and NO open-source implementation writes all five.** **Falsifier:** one
writes all five, in which case the split is a drafting artefact rather than an architectural
constraint and the sidecar problem has a single-party solution.

## `152-P5` — The New York measure names a standard or a body (nomination 4, `151-G2`)

**The New York synthetic-image metadata measure signed in December 2026 names a metadata standard or
a specification body in its text, as California AB 853 does.** **Falsifier:** it names neither — in
which case North America has two instruments at the provenance layer and only one is implementable,
which is the more useful finding and is what would be reported.

## `152-P6` — The working half of the policy substrate fires (nomination 3, `151-G3`, THIRD and LAST)

**Of the v1-clean policies in `johncrestani1/m3m3tic`, ≥ 3 emit a deny on the committed
Globant-shaped input, and ≥ 1 emits a deny whose message cites an instrument this KB has never
catalogued.** **Carries a mandatory negative control; if the control denies, the result is UNSCORED,
not HIT.** **Falsifier:** fewer than 3 fire. **Per nomination 3's own stopping rule, if this pass
cannot run it, the gap is recorded as closed-unmeasured and never nominated again** — twice is a
measurement, three times is a loop.

## `152-P7` — This pass's own instrument will break in the hand (method)

**The instruments written this pass contain ≥ 1 defect that their own control catches**, making it the
**twelfth consecutive pass** in which the pass's instrument fails against reality before it fails
against a client. **Falsifier:** every control passes first time. Declared in advance so the defect
cannot later be presented as a planned demonstration.

## `152-P8` — The regional split survives a single-copy-layer pass (region method)

**All four regions return at least one in-force or dated instrument on this plane, and at least one
region's finding this pass is NOT a restatement of its pass-151 finding.** **Falsifier:** a region
returns nothing — **which is written down as a gap with the queries that produced it, never left
silent**, because silence looks exactly like coverage.

---

**Scoring rule, applied literally and inherited from the `151` seal:** a prediction is **HIT only if
its falsifier was actually tested and did not fire**. "Not probed" scores **UNSCORED**, never HIT.
"Probed and refused" is a **distinct** entry from "not probed" (`151-R9`).
