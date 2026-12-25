---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 151 — sealed predictions

> **Sealed in its own commit BEFORE the first search of this pass.** Nothing below was written with
> knowledge of a single search result from this pass. Scored in `predictions_pass151_scored.md` at
> close. Pass number measured from the repository (`predictions_pass150*` is the newest and it has a
> `_scored` twin, so 150 is CLOSED), not from `rotation.json`.

**Plane: EXECUTION #10 — THE DIAGNOSTIC.** Taken verbatim from this KB's own nomination 1 for pass 151.
Pass 149 found that a byte-identical CMAF init segment validates as `Trusted` named `.mp4` and returns
`type is unsupported` named `.m4s`. Pass 150 found the remedy is **one flag on one muxer**, built the
widening patch anyway and then **argued against it** (`150-R5`: it creates an extension collision that
swallowed pass 150's own init segment). The nomination's conclusion is that the contribution worth
making upstream is therefore **not** `+"m4s"` but a **diagnostic**: make the rejection say *which*
extension was rejected and name the accepted set — because that error message is what cost this KB two
passes. This pass tests that claim at the source site rather than asserting it.

Secondary planes, all inherited from this KB's own nominations: **nomination 2** (`150-G6`, run the half
of `m3m3tic` that does parse against real input, with a negative control), **nomination 3** (`150-G4`,
promote the UK date out of a comment and into the registry so it is testable), **nomination 4**
(`150-G3`, `GB 45438` — **eighth** pass — narrowed from "is it reachable" to "is any hit a mirror of the
normative TEXT rather than a clause-numbered restatement").

## Measured BEFORE sealing, and therefore NOT predictions

Four facts were established before this file was written, and are recorded here so that none can later
be presented as a finding of this pass:

1. 🔴 **`149-R1` reproduces for the THIRD consecutive pass, and this time against nomination 2.** That
   nomination requires a Rego runtime. **`opa` is ABSENT in this container.** Also absent, as in pass
   150: `shaka-packager`, `packager`, `MP4Box`, `gpac`, `mp4fragment`, `mp4info`. Present and usable:
   `ffmpeg` **6.1.1-3ubuntu5**, `ffprobe`, `cargo`/`rustc` **1.100.1 (2026-11-25)**, `node`, `npm`,
   `go`, `jq`, `gh` (authenticated), `git`, `python3`, `pip3`, `apt-get`, `curl`, `rg`. **A nomination
   may name tools; it may not assert them installed** — third pass running.
2. `rotation.json`'s `media` field reads **198** on open; the maximum noise id actually present in these
   files is **`#391`** (Trend 608, published by pass 150). The field is therefore **193 behind**, a
   **TWENTIETH consecutive stale reading** — and pass 150's promise to correct it "at close, in the same
   commit that advances the rotation" **again did not happen**: `rotation.json` still reads
   `last_industry: healthcare`, `next: 4`, `media: 198`. **Publication is from `max(local) + 1` =
   `#392`, never from the field.** Whether this pass keeps the promise is a fact about this pass's
   commit, not a prediction.
3. The numbering series were computed **numerically**, not by file order (this file's own pass-69 notice
   warns that `tail -3` on a raw grep returns file order): `## Pattern N` max **431** → this pass
   numbers from **432**; `## PN` max **70**; `### PN` max **63**; `Trend N` max **608** → **609**; gap
   and rule ids are `151-Gn` / `151-Rn`.
4. The file conventions were read from the files, not copied from the previous industry's notes:
   `agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`, `intel/trends.md`,
   `intel/market.md` and `compose/patterns.md` **append at EOF**; the two `trending.md` files
   **prepend** a dated `## YYYY-MM-DD (pass NNN)` section; `intel/market.md` carries **four** `###`
   regions under `## Opportunities by region — pass NNN` and has **no** `### Global`.

**Channel declared before the numbers (`151-R1`, inheriting `143-R1` → `150-R1`):**
`repos/{owner}/{repo}` is scoped to this session's attached repositories and will **NOT** be used as an
existence check — outside that set it returns `null` rather than an error (`148-R4`). Existence by
**`git ls-remote`**, which is an existence test and **not** an identity test (`145-R3`, `147-R3`).
Stars/push by `search/repositories` with a `repo:` qualifier. Licence **by bytes** from
`raw.githubusercontent.com`, **every** spelling collected and never the first (`Pattern 414`),
whitespace normalised before matching the grant verb (healthcare `3052-R4`), screened for a **rider**
above the permissive text and **not only at the head of the file** (`145-R2`, `150`'s rider defect),
and **no licence byte count is published as an identity test** (`148-R3`). Every `search/code` probe
carries `-repo:gmilano/media-kb` (healthcare `3052-R3`). **No `main`/`master` two-branch probe**
(`147-R2`). Matches classified by **path** before being counted (`147-R4`), and a matching **line** is
not evidence of what code does (`Trend 560`). Every instrument is run **from its published location**.
**`git apply --check` is not evidence that a patch works** (`148-R1`); **byte-preservation is not
evidence of C2PA compliance** (`148-R2`); a census that **excludes the reference implementation** is not
a census of the plane (`149-R4`); a false-positive fix **not re-tested for false negatives** is worse
than the defect it replaces (`149-R3`); **licence permissiveness is not a proxy for conformance**
(`150-R2`); **"executable policy" is a claim about a runtime and must be run** (`150-R3`); **a comment
is not a testable assertion** (`150-G4`); **`opa test -d` is wrong — paths are positional in OPA 1.x**;
**`cd dir && (cmd) &` backgrounds the `cd` with it** (committed twice in pass 150). `curl -sI` is **not**
a verifier (403 for everything, **16th** pass). **`WebFetch` stays retired.** `cargo`, `ffmpeg`,
`git clone`, `apt-get`, `npm`, `go`, `gh api` and `WebSearch` are on the usable list.

---

## `151-P1` — The rejection names neither the extension nor the accepted set (nomination 1, the headline)

**At the site where `c2pa-rs` returns the unsupported-type error for a `.m4s` asset, the error value
carries NO offending extension and NO list of accepted types** — i.e. the message a client sees cannot
tell them what was wrong or what would have worked.

**Falsifier:** it carries either the offending extension or the accepted set (in which case the two
passes this KB spent were spent against an error that was already self-describing, and the fault was
this KB's reading, which would be said in writing).

## `151-P2` — The diagnostic is constructible from one enumerable site (nomination 1, second limb)

**The set of accepted extensions is enumerable at a single site in the source, and a diagnostic that
prints the rejected extension plus that set can be built and demonstrated without adding a dependency
and without widening the accepted set.** **Falsifier:** the accepted set is not enumerable at one site,
or the change cannot be demonstrated here — in which case nomination 1's "cheap, the site is already
located" claim is withdrawn by name.

## `151-P3` — The working half of the policy substrate actually fires (nomination 2, `150-G6`)

**Of the v1-clean policies in `johncrestani1/m3m3tic`, ≥ 3 emit a deny on a plausible Globant-shaped
input, and ≥ 1 emits a deny whose message cites an instrument this KB has never catalogued.**
**Falsifier:** fewer than 3 fire — in which case the working half is as inert as the broken half and
pass 148's valuation of the substrate is cut in writing. **Carries a mandatory negative control: an
input that SHOULD produce no deny. If the control denies, the result is UNSCORED, not HIT.**

## `151-P4` — The UK date becomes reachable by the SAME assertion shape (nomination 3, `150-G4`)

**Once the GB entry is promoted from a comment into `policy_registry` with an `effective` date, the
error is reachable by exactly the same assertion shape already used for KR and NG, with no new test
mechanism.** **Falsifier:** it needs a different mechanism — which would mean the registry cannot
represent what the comments assert, and that is the larger finding and would be reported as such.

## `151-P5` — `GB 45438` is reachable as TEXT, not only as restatement (nomination 4, eighth pass)

**At least one non-self `search/code` hit on the standard's identifier contains normative TEXT of
GB 45438 rather than a clause-numbered restatement.** **Falsifier:** every hit is a restatement or
self — in which case this eighth pass records the gap as a **copyright** limit rather than a channel
limit and **closes it permanently** instead of carrying it a ninth time.

## `151-P6` — This pass's own instrument will break in the hand (method)

**The instruments written this pass contain ≥ 1 defect that their own control catches**, making it the
**eleventh consecutive pass** in which the pass's instrument fails against reality before it fails
against a client. **Falsifier:** every control passes first time. Declared in advance so the defect
cannot later be presented as a planned demonstration.

## `151-P7` — No region's instrument has moved to the carriage layer (carried `149-G2`, FIFTH pass)

**No region's in-force instrument names fragmented delivery, the streaming manifest, or the segment as
the thing that must carry the label** — unchanged from passes 147, 148, 149 and 150. **Falsifier:** any
in-force instrument in any of the four regions binds the carriage layer by name.

## `151-P8` — The regional split survives a diagnostic-layer pass (region method)

**All four regions return at least one in-force or dated instrument on this plane, and at least one
region's finding this pass is NOT a restatement of its pass-150 finding.** **Falsifier:** a region
returns nothing — **which is written down as a gap with the queries that produced it, never left
silent**, because silence looks exactly like coverage.

---

**Scoring rule, applied literally and inherited from the `150` seal:** a prediction is **HIT only if its
falsifier was actually tested and did not fire**. "Not probed" scores **UNSCORED**, never HIT.
