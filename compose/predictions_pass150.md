---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 150 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result from this pass. Scored in `predictions_pass150_scored.md` at
> close. Pass number measured from the repository (`predictions_pass149*` is the newest, and it has a
> `_scored` twin, so 149 is CLOSED), not from `rotation.json`.

**Plane: EXECUTION #9 — THE OTHER PACKAGERS.** Taken verbatim from this KB's own nomination 1 for pass
150. Pass 149 proved that a byte-identical CMAF init segment validates as `Trusted` named `.mp4` and
returns `type is unsupported` named `.m4s`, and that `.m4s` is what **ffmpeg's** DASH muxer calls it by
default. That headline is measured on **one** muxer. The nomination's question is whether the `.m4s`
init name is an **industry default** — in which case a one-line patch to `c2pa-rs`'s extension table
serves every DASH shop on Earth — or an **ffmpeg outlier**, in which case pass 149's finding narrows.
It is settled by running the other packagers, not by reading about them.

Secondary planes, all inherited: **nomination 2** (`149-G4`, fix the four dates in `m3m3tic` with a
test that fails first), **nomination 3** (`149-G1`, Africa / Middle East probed as a region rather than
surfacing as a defect in someone else's policy file), **nomination 4** (`144-G6`/`145-G1`, `GB 45438` —
seventh pass — via healthcare `3052-R7`, which says to try `search/code` on the identifier before
declaring a host-blocked text unreachable).

## Measured BEFORE sealing, and therefore NOT predictions

Three facts were established before this file was written, and are recorded here so that none can later
be presented as a finding of this pass:

1. 🔴 **`149-R1` reproduces immediately, against this pass's own nomination.** Nomination 1 names
   `shaka-packager`, `GPAC` and `Bento4`. In this container **all three are ABSENT** (`MP4Box`, `gpac`,
   `mp4fragment`, `mp4dash`, `mp4info`, `shaka-packager`, `packager`: every one not found). Present and
   usable: `ffmpeg` **6.1.1-3ubuntu5**, `ffprobe`, `cargo`, `rustc`, `node`, `go`, `jq`, `gh`, `git`,
   `python3`, `pip3`, `apt-get`, `curl`. **A nomination may name tools; it may not assert them
   installed.** Second consecutive pass in which the nomination's tool list is wrong on open.
2. `rotation.json`'s `media` field reads **198** on open; the maximum noise id actually present in
   these files is **`#380`** (Trend 597, published by pass 149). The field is therefore **182 behind**,
   a **NINETEENTH consecutive stale reading** — and pass 149 wrote "corrected to 380 at close, in the
   same commit that advances the rotation", which **did not happen**: `rotation.json` still reads
   `last_industry: healthcare`, `next: 4`. **Publication is from `max(local) + 1` = `#381`, never from
   the field.** This pass writes `rotation.json` itself, which is the only way the promise is kept.
3. The numbering series were computed numerically, not by file order (the file's own pass-69 notice
   warns that `tail -3` on the raw grep returns file order): `## Pattern N` max **430** → this pass
   numbers from **431**; `## PN` max **70**; `### PN` max **63**; `Trend N` max **597** → **598**.

**Channel declared before the numbers (`150-R1`, inheriting `143-R1` → `149-R1`):**
`repos/{owner}/{repo}` is scoped to this session's attached repositories and will **NOT** be used as an
existence check — outside that set it returns `null` rather than an error (`148-R4`). Existence by
**`git ls-remote`**, which is an existence test and **not** an identity test (`145-R3`, `147-R3`).
Stars/push by `search/repositories` with a `repo:` qualifier. Licence **by bytes** from
`raw.githubusercontent.com`, **every** spelling collected and never the first (`Pattern 414`),
whitespace normalised before matching the grant verb (healthcare `3052-R4`), screened for a **rider**
above the permissive text (`145-R2`), and **no licence byte count is published as an identity test**
(`148-R3`). Every `search/code` probe carries `-repo:gmilano/media-kb` (healthcare `3052-R3`). **No
`main`/`master` two-branch probe** (`147-R2`). Matches classified by **path** before being counted
(`147-R4`). Every instrument is run **from its published location** (`147`'s silent defect). **A
default is only a default if the command that produced it passed no naming flag** — declared now
because the whole plane turns on the word "default". **`git apply --check` is not evidence that a patch
works** (`148-R1`); **byte-preservation is not evidence of C2PA compliance** (`148-R2`); a census that
**excludes the reference implementation** is not a census of the plane (`149-R4`); a false-positive fix
**not re-tested for false negatives** is worse than the defect it replaces (`149-R3`). `curl -sI` is
**not** a verifier (403 for everything, 15th pass). **`WebFetch` stays retired.** `cargo`, `ffmpeg`,
`git clone`, `apt-get`, `npm` and `WebSearch` are on the usable list.

---

## `150-P1` — The `.m4s` init name is an industry default, not an ffmpeg quirk (nomination 1, the headline)

**At least 2 of the three — `shaka-packager`, `GPAC`, `Bento4` — name the DASH init segment with a
`.m4s`-class extension by default**, where "by default" means the packaging command passed **no**
init-segment naming flag.

**Falsifier:** fewer than 2 do — in which case **ffmpeg is the outlier**, pass 149's headline narrows to
it by name, and this KB says so in writing rather than keeping the broader claim.

## `150-P2` — The experiment can be run here at all (method, stated in advance)

**At least 2 of the three packagers can be installed or built in this container and made to emit a real
fragmented-MP4 init segment.** **Falsifier:** fewer than 2 — **in which case `150-P1` scores UNSCORED,
never HIT.** A documentation read or a source read of a default-name constant will **not** be presented
as an execution result. Declared because `149-P2` had to make the same concession for `c2pa-rs` and
`148-P7` for Bazel.

## `150-P3` — The gate is one short table, and the patch is one line (nomination 1, second limb, `149-G6`)

**`c2pa-rs` decides the `.m4s` rejection from a single enumerable extension-to-MIME mapping, `m4s` is
absent from it, and adding it is a one-line change.** **Falsifier:** the decision is spread across more
than one site, or `m4s` is already present (in which case pass 149's verdict came from somewhere else
and that somewhere else is the real gate).

## `150-P4` — The date errors are reachable by a failing test (nomination 2, `149-G4`)

**A test can be written against `johncrestani1/m3m3tic` that FAILS on the current Korean effective date
and passes on 2026-01-22, and at least 2 of the other three errors (AE, GB, NG) are reachable the same
way.** **Falsifier:** the harness cannot express a date assertion, or fewer than 2 of the others are
reachable.

## `150-P5` — Africa and the Middle East are a region, not a defect (nomination 3, `149-G1`)

**At least 1 jurisdiction in Africa or the Middle East has an in-force AI-labelling or synthetic-media
disclosure duty.** **Falsifier:** none found — in which case the gap is real, is recorded as real, and
is not papered over with the two jurisdictions that surfaced last pass only as wrong dates in someone
else's policy file.

## `150-P6` — `GB 45438` is reachable as a mirror (nomination 4, seventh pass)

**`search/code` on the standard's identifier returns at least one hit that is not this KB, and the
seven metadata keys China requires become readable from it.** **Falsifier:** zero non-self hits — in
which case the seventh pass of this gap is recorded as a channel limit and not as a fact about China.

## `150-P7` — This pass's own instrument will break in the hand (method)

**The instruments written this pass contain ≥ 1 defect that their own control catches**, making it the
**tenth consecutive pass** in which the pass's instrument fails against reality before it fails against
a client. **Falsifier:** every control passes first time. Declared in advance so the defect cannot later
be presented as a planned demonstration.

## `150-P8` — No region's instrument has moved to the carriage layer (carried `149-G2`, fourth pass)

**No region's in-force instrument names fragmented delivery, the streaming manifest, or the segment as
the thing that must carry the label** — unchanged from passes 147, 148 and 149. **Falsifier:** any
in-force instrument in any of the four regions binds the carriage layer by name.

---

**Scoring rule, applied literally and inherited from the `149` seal:** a prediction is **HIT only if its
falsifier was actually tested and did not fire**. "Not probed" scores **UNSCORED**, never HIT.
