---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 149 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result from this pass. Scored in `predictions_pass149_scored.md` at
> close. Pass number measured from the repository (`predictions_pass148*` is the newest), not from
> `rotation.json`.

**Plane: EXECUTION #8 — THE POST-PACKAGER SIGNER.** Taken verbatim from this KB's own nomination 1 for
pass 149, which is the first nomination in this KB's history written *against* the previous pass's own
deliverable: pass 148 built the packager patch, proved it applies, and proved the asset it produces is
`Invalid`. The nomination's conclusion — sign **after** packaging, over the init segment plus
fragments, which is the Merkle path the spec authors built for streaming — is a claim about
architecture, and it is settled by signing an asset and validating it, not by counting repositories.

Secondary planes, all three inherited and all three cheap: **nomination 2** (`148-G2`,
`johncrestani1/m3m3tic` audited as a *substrate* rather than catalogued as a row), **nomination 3**
(`148-G3`, the electoral-law channel swept deliberately, because a media-shaped census missed Brazil's
instrument for four passes — `148-R6`), and **nomination 4** (`148-G4`, the citation sweep finished at
a usable false-positive rate).

## Measured BEFORE sealing, and therefore NOT predictions

Two facts were established before this file was written, and are recorded here so that neither can
later be presented as a finding of this pass:

1. 🔴 **Pass 149's nomination 1 closes with "Everything needed is installed and proven to work in this
   environment." It is FALSE for this pass.** In this container `c2patool` is **absent**, the `c2pa`
   Python binding is **absent**, and `shaka-packager` is **absent**. `ffmpeg`, `ffprobe`, `cargo`,
   `rustc`, `node`, `go`-less `gh`, `jq` and `git` are present. The sessions are **ephemeral
   containers** — the repository clone and every build of pass 148 were reclaimed. **A previous pass's
   statement about "this environment" is a statement about a machine that no longer exists.** This is
   recorded as a rule candidate before any work depends on it.
2. `rotation.json`'s `media` field reads **198** on open; the maximum noise id actually present in
   these files is **`#371`** (Trend 588, published by pass 148). The field is therefore **173 behind**,
   an **EIGHTEENTH consecutive stale reading** — and pass 148 wrote "the field is corrected to 371 at
   close", which **did not happen**, because pass 148 never wrote `rotation.json` at all. Publication
   is from `max(local) + 1` = **`#372`**, never from the field.

**Channel declared before the numbers (`149-R1`, inheriting `143-R1` → `148-R1`):**
`repos/{owner}/{repo}` is scoped to this session's attached repositories and will **NOT** be used as an
existence check — outside that set it returns `null` rather than an error (`148-R4`). Existence by
**`git ls-remote`**, which is an existence test and **not** an identity test (`145-R3`, `147-R3`).
Stars/push by `search/repositories` with a `repo:` qualifier. Licence **by bytes** from
`raw.githubusercontent.com`, **every** spelling collected and never the first (`Pattern 414`),
whitespace normalised before matching the grant verb (healthcare `3052-R4`), screened for a **rider**
above the permissive text (`145-R2`), and **no licence byte count is published as an identity test**
(`148-R3`). Every `search/code` probe carries `-repo:gmilano/media-kb` (healthcare `3052-R3`). **No
`main`/`master` two-branch probe** (`147-R2`). **No case-insensitive substring grep for `c2pa`/`aigc`**
— matches classified by **path** before being counted (`147-R4`). Every instrument is run **from its
published location** (`147`'s silent defect). **`git apply --check` is not evidence that a patch works**
(`148-R1`). **Byte-preservation is not evidence of C2PA compliance** (`148-R2`) — the only accepted
evidence is a validation verdict from a validator this pass did not write. `curl -sI` is **not** a
verifier (403 for everything). **`WebFetch` stays retired.** `cargo`, `ffmpeg`, `git clone`, `npm` and
`WebSearch` are on the usable list.

---

## `149-P1` — The signature belongs after the packager (nomination 1, the headline claim)

**A fragmented CMAF asset signed AFTER packaging validates, and the same asset signed BEFORE packaging
does not — on the same four delivery profiles pass 147 used.**

**Falsifier (two limbs, either fires):** the post-packaging signature **also fails validation**, in
which case the duty is unsatisfiable with today's open stack and this KB says so in writing; **or** the
pre-packaging signature **survives**, in which case pass 148's headline was an artefact of its own
packaging step and is withdrawn.

## `149-P2` — The toolchain can be built here at all (method, stated in advance)

**`c2pa-rs` builds from source in this container and yields a working signer and validator in under 30
minutes of wall clock.** **Falsifier:** the build fails, or exceeds 30 minutes, **in which case
`149-P1` scores UNSCORED, never HIT** — a code-read of `sign_fragmented_files` will not be presented as
an execution result. Declared now because `148-P7` had to make the same concession for Bazel.

## `149-P3` — The 20-jurisdiction policy substrate is wrong more than once (nomination 2, `148-G2`)

**At least 3 of `johncrestani1/m3m3tic`'s jurisdiction policies contain a datable factual error against
the instrument they cite** — the Korean effective date found 21 days wrong by pass 148 being the
first. **Falsifier:** fewer than 3 datable errors across its jurisdiction set.

## `149-P4` — The labelling duty hides in electoral and advertising law (nomination 3, `148-G3`)

**At least 2 FURTHER jurisdictions have an in-force AI-labelling duty sitting in electoral or
advertising law rather than in media or AI law.** **Falsifier:** fewer than 2 further such
jurisdictions, in which case Brazil is an isolated case and `148-R6` is narrowed to it.

## `149-P5` — The citation tier 2 is larger than it looks (nomination 4, `148-G4`)

**With the sweeper's false-positive rate brought under 30 %, the tier-2 count — *attributed but
unresolvable* — exceeds 10.** **Falsifier:** the rate is brought under 30 % and the count is ≤ 10.
Either way every tier-2 member found is **fixed in place or marked unsourced in place**; the defect is
not left standing while the sweep runs.

## `149-P6` — No instrument regulates the layer this pass is signing (carried `147-G2`)

**No region's in-force instrument names fragmented delivery, the streaming manifest, or the segment as
the thing that must carry the label.** **Falsifier:** any in-force instrument in any of the four
regions binds the carriage layer by name.

## `149-P7` — This pass's own instrument will break in the hand (method)

**The instruments written this pass contain ≥ 1 defect that their own control catches**, making it the
**ninth consecutive pass** in which the pass's instrument fails against reality before it fails against
a client. **Falsifier:** every control passes first time. Declared now so the defect cannot later be
presented as a planned demonstration.

## `149-P8` — The craft tier stays empty above the noise floor (carried, census)

**A census of this plane's agent layer returns no permissively-licensed repository above 100 stars that
implements signing at the carriage layer** — the pass-147 finding (0–7 stars against ffmpeg's 29,541)
holds. **Falsifier:** any permissive carriage-layer signer above 100 stars.

---

**Scoring rule, fixed now:** a prediction is HIT only if the falsifier was actually tested and did not
fire. "Not probed" scores as **UNSCORED**, never as HIT, and is reported as a gap with its id.
