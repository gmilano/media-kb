---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 148 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single result from this pass. Scored in `predictions_pass148_scored.md` at close.
> Pass number measured from the repository (`predictions_pass147*` is the newest), not from
> `rotation.json`, whose `media` field read **198** on open — **164 behind the local maximum `#362`,
> a SEVENTEENTH consecutive stale reading, recorded here before it is used for anything.**

**Plane: EXECUTION #7 — THE PACKAGER ITSELF.** Taken from this KB's own nomination 1 for pass 148,
which is the first nomination in this KB's history that names a *patch* rather than a census.

Pass 147 located the gap exactly: five permissive carriage-layer implementations exist and **every one
is a sidecar** — a signer after the packaging step or a validator inside the player — while
`shaka-packager`, `gpac`, `srs`, `owncast` and `OvenMediaEngine` contain **zero** provenance tokens,
and `ffmpeg` destroyed a real C2PA manifest box in **four of four** delivery profiles with **exit code
0**. The question this pass must answer is the one a client actually asks: **is the fix a patch to the
packager everyone already runs, or is the sidecar architecturally correct?** That question is settled
by reading code and running it, not by counting repositories.

Secondary planes, both inherited and both cheap: **nomination 2** (the Korean cliff of **2027-01-22**,
APAC's unread instrument) and **nomination 4** (`147-R5`, the citation debt — a verbatim statutory
quotation this KB published with no repository, commit or path).

**Channel declared before the numbers (`148-R1`, inheriting `143-R1` → `147-R1`):**
`repos/{owner}/{repo}` is scoped to this session's attached repositories and will **NOT** be used as an
existence check. Existence by **`git ls-remote`**, which is an existence test and **not** an identity
test (`145-R3`, `147-R3` — a renamed owner resolves silently, so any row that matters is re-checked by
reading licence bytes at the *cited* path). Stars/push by `search/repositories` with a `repo:`
qualifier. Licence **by bytes** from `raw.githubusercontent.com`, **every** spelling collected and
never the first (`Pattern 414`), classified by **grant verb** with whitespace normalised before
matching (healthcare `3052-R4`), screened for a **rider** above the permissive text (`145-R2`). Every
`search/code` probe carries `-repo:gmilano/media-kb` (healthcare `3052-R3`). **No `main`/`master`
two-branch probe** (`147-R2`). **No case-insensitive substring grep for `c2pa`/`aigc`** — matches are
classified by **path** before they are counted (`147-R4`). Every instrument is run **from its published
location, not from the directory it was written in** (`147`'s silent defect). `git clone`, `go`,
`ffmpeg`, `cargo` and `npm` are on the usable list; **`WebFetch` stays retired**; `curl -sI` is **not**
a verifier.

---

## `148-P1` — The patch is smaller than the sidecar (nomination 1, the headline claim)

**Teaching a permissive packager to preserve an unknown top-level box through packaging is a change of
UNDER 200 lines**, and therefore smaller than building another sidecar.

**Falsifier (two limbs, either fires):** the minimal change exceeds **200 lines**, **or** the
packager's architecture forbids carrying an unknown top-level box at all — in which case the sidecar is
architecturally correct and this KB says so in writing instead of shipping a patch it cannot defend.

## `148-P2` — Korea has a dated duty and no code (nomination 2)

**There is no open-source implementation of Korea's AI Basic Act labelling requirement anywhere**, and
the Korean instrument text is unreadable from this environment for the same reason the Chinese one is
(host blocked at the proxy). **Falsifier:** any permissive repository implements a Korean labelling
field or duty, or the statutory text is read from a canonical Korean host.

## `148-P3` — The citation debt is not a single slip (nomination 4, `147-R5`)

**At least 2 further verbatim statutory passages published in this KB carry no resolvable repository,
commit or path.** **Falsifier:** a sweep of every verbatim quotation finds fewer than 2 further
unsourced passages. Either way the 1983 Indian quotation is re-attributed **or marked unsourced in
place** — the defect is not left standing while the sweep runs.

## `148-P4` — LATAM's labelling absence holds (carried `147-G4`)

**No LATAM jurisdiction has an in-force AI-content labelling instrument on the delivery or metadata
limb.** **Falsifier:** any LATAM instrument in force binds a party to an embedded or visible AI label.

## `148-P5` — The packager census floor holds, read by path (carried `147-G1`)

**A fresh clone of the permissive packager still contains zero genuine provenance tokens**, with every
match classified by path rather than counted. **Falsifier:** any non-vendored, non-hash, non-base64
path in the packager's own source references a provenance manifest.

## `148-P6` — This pass's own instrument will break in the hand (method)

**The new instrument written this pass contains ≥ 1 defect that its own control catches**, making it
the **eighth consecutive pass** in which the pass's instrument fails against reality before it fails
against a client. **Falsifier:** the instrument's controls all pass first time. Declared now so the
defect cannot later be presented as a planned demonstration.

## `148-P7` — The build either runs or the claim is UNSCORED (method, stated in advance)

`shaka-packager` is a **C++/Bazel** project. **It will not be built from source in this environment**,
so `148-P1` will be scored by **reading the box-parsing and box-writing code and writing the patch
against it**, not by running the patched binary. **If the patch is not written as a diff against real
line numbers, `148-P1` scores UNSCORED, never HIT.** Declared now so that a code-read is not later
presented as an execution result.

---

**Scoring rule, fixed now:** a prediction is HIT only if the falsifier was actually tested and did not
fire. "Not probed" scores as **UNSCORED**, never as HIT, and is reported as a gap with its id.
