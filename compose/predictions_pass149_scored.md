---
industry: media
region: Global
updated: 2026-12-25
---

# Pass 149 — predictions scored

> Scored against `compose/predictions_pass149.md`, sealed in its own commit (`fa23be0`) and **pushed to
> `origin/main` before the first search of this pass**. The seal's own scoring rule is applied
> literally: **a prediction is HIT only if its falsifier was actually tested and did not fire; "not
> probed" scores UNSCORED, never HIT.**

| id | Claim | Verdict |
|---|---|---|
| `149-P1` | Signing **after** packaging validates; the same asset signed **before** does not | ✅ **HIT** — `Trusted` vs `no JUMBF data found` |
| `149-P2` | `c2pa-rs` builds here into a working signer + validator in < 30 min | ✅ **HIT** (~15 min, cold container) |
| `149-P3` | ≥ 3 of `m3m3tic`'s jurisdiction policies carry a datable factual error | ✅ **HIT** — **4** (KR, AE, GB, NG) |
| `149-P4` | ≥ 2 **further** jurisdictions label under electoral/advertising law | ✅ **HIT** — well past 2 |
| `149-P5` | With FP < 30 %, the tier-2 citation count **exceeds 10** | 🔴 **REFUTED** — **1** |
| `149-P6` | **No** in-force instrument names fragmented delivery / manifest / segment | ✅ **HIT** |
| `149-P7` | This pass's own instruments contain ≥ 1 defect their controls catch | ✅ **HIT** — **six** |
| `149-P8` | **No** permissive carriage-layer signer above 100 stars | 🔴 **REFUTED** — **three** |

**6 HIT — 2 REFUTED — 0 UNSCORED.** First pass in this KB's recent history with **nothing unscored**:
every falsifier was actually run.

---

## `149-P1` ✅ HIT — on both limbs

**Tested.** Four delivery profiles, both arms, signed and validated by `c2pa-rs` at `f7f8d6884f09`,
positive control passing (progressive → `Trusted`). **AFTER:** `STATE=Trusted` on HLS fMP4, and on DASH
after a pure rename. **BEFORE:** `no JUMBF data found` on both carriable profiles, `ffmpeg` **exit 0**.
Neither falsifier limb fired — the post-packaging signature did **not** also fail, and the
pre-packaging signature did **not** survive.

🥇 **The result exceeded the claim.** The seal asked *where* to sign. The experiment answered that and
then isolated the causal variable: a **byte-identical** init segment (`sha256 5edbc217…`, `cmp -s`
identical) is `Trusted` as `.mp4` and `type is unsupported` as `.m4s`. **The seal's own framing —
signature placement — was the smaller half of the finding.**

## `149-P2` ✅ HIT — and it was the right concession to have sealed

`c2pa-rs` cloned and built with `cargo build --release --example p149_arms --features file_io`. Cold
container, including the `aws-lc-sys` C build: **~15 minutes** to dependencies, **52.8 s** for the final
harness link. Under the 30-minute falsifier. **Had it failed, `149-P1` would have scored UNSCORED** —
that concession was sealed in advance precisely because `148-P7` had to make the same one for Bazel,
and this time it did not have to be used.

## `149-P3` ✅ HIT — 4 errors, against a threshold of 3

| Jurisdiction | Asserted | Actual | Error |
|---|---|---|---|
| Korea | effective **2026-01-01** | **2026-01-22** | 21 days early, **5 sites** |
| UAE | *"Decree-Law No. **34/2023**"*, eff. **2023-01-02** | **No. 34 of 2021**, in force **2022-01-02** | act year **and** date |
| UK | CAP Code Ed. 12 eff. **2014-09-01** | **2010-09-01** | four years late |
| Nigeria | eff. **2022-05-25** | assent/commencement **2022-06-27**, gazette **2022-07-05** | matches neither |

Ten further date claims were checked and found **correct**, and are recorded as correct in
`intel/trends.md` so the audit cannot be read as a hostile sample.

## `149-P4` ✅ HIT — the channel is real, not a Brazilian exception

Beyond Brazil's TSE rule: **Vermont** Act 75 (2026-03-05), **Louisiana** Act 806 (2026-08-01),
**Wisconsin**, **Puerto Rico** (including audio), **New York** (synthetic performers, 2026-06-09, the
*advertising* limb), and Korea's **Fair Labeling and Advertising Act** — which `m3m3tic` already
implements as `kr/fair-labeling-disclosure.rego`, exactly as the nomination guessed. **NCSL counts 31
states** with political synthetic-media laws as of **2026-12-04**. `148-R6` is confirmed and widened:
**a media-shaped census does not see this duty anywhere.**

## `149-P5` 🔴 REFUTED — and the refutation is a method finding

Predicted **> 10**; measured **TIER 1 = 0, TIER 2 = 1**. Pass 148's own re-attribution of the 1983
Indian Rules to `github.com/sushant354/lawsofindia` had already closed most of the debt. **The sealed
number assumed the debt was systemic; it was one slip and a fix that worked.**

Reaching the number took three revisions and the failures are the value — see `149-R3`: **v2 cut the
70 % false-positive rate and became a false-NEGATIVE generator**, accepting any `owner/name.md` within
±25 lines (including this KB's own `intel/trends.md` and `repos/trending.md` cross-references) and any
bare 7–40 hex string as a resolved source. **A false-positive fix that is not re-tested for false
negatives is worse than the defect it replaces, because the output looks clean.** Also removed:
`Article N` from the statutory-marker set — **an instrument identifier is not statutory language.**

The one survivor (**Reg. (EU) 2017/1128 Art. 5**, at `intel/trends.md:12012`) is **marked unsourced in
place** this pass, as the seal required — not removed, not left standing.

## `149-P6` ✅ HIT

Searched across all four regions. EMEA names *"machine-readable format"* and no standard (Art. 50, in
force 2026-08-02; Code of Practice 2026-06-10, Guidelines 2026-07-20, both non-binding; the Omnibus
grace for pre-existing systems expired **2026-12-02**). APAC names **file-metadata keys** (China's seven;
Korea's duty). North America and LATAM name the **visible** label, in electoral statute. **No region
names the segment, the manifest or the init file.** Third consecutive pass — `149-G2`.

## `149-P7` ✅ HIT — six defects, every one caught by this pass's own controls

1. `nohup … &` reported **exit 0** for a build that had not finished — the launcher's status read as the
   build's. Caught by `ls` on the binary, not by the exit code.
2. `sign_fragmented_files` **mirrors the input path beneath the output directory**; the harness looked
   at `after_X/` and reported `NO_SIGNED_OUTPUT` for a sign that had **succeeded**. **A successful
   operation was nearly published as a failure.**
3. A **relative** fragment glob silently matches nothing (`at least one fragment path must be provided`).
4. `rm -rf "$LAB"` made the runner **non-idempotent**; re-running it destroyed the manual evidence of
   the pass's own headline. Fixed by making `filename_gate.sh` self-contained and reproducible.
5. `Article N` as a statutory-language marker (the sweeper's last false positive).
6. `exit=$?` **after a pipe** reports `head`'s status, not the command's.

**Ninth consecutive pass in which the pass's instrument failed against reality before it failed against
a client.** Declared in the seal so it could not be presented afterwards as a planned demonstration.

## `149-P8` 🔴 REFUTED — by the library this pass had just finished using

Three permissive repositories above 100 stars implement signing at the carriage layer:
`contentauth/c2pa-rs` (**★470**, dual **MIT OR Apache-2.0**, licence read by bytes at
`f7f8d6884f09`), `c2patool` (★189, Apache-2.0), `c2pa-python` (★114, Apache-2.0).

🥇 **The defect is a scope substitution, not an undercount.** Pass 147 measured the **third-party**
carriage tier at 0–7 stars and this KB generalised it to the layer, **never counting the reference
implementation** — which is the thing that does the work. Same shape as `148-R6`, one layer down.
=> **`149-R4`: a census that excludes the reference implementation is not a census of the plane.**

---

## What was sealed as already-known, and held

Both pre-seal measurements are confirmed and neither is claimed as a finding of this pass:

1. **`149-R1`** — pass 148's *"Everything needed is installed and proven to work in this environment"*
   was **false**: `c2patool`, the `c2pa` Python binding and `shaka-packager` all absent. Additionally
   `c2patool` has **moved out of `c2pa-rs`**, and signing failed `http status: 403` until the TSA host
   was disabled. **Containers are ephemeral; a nomination may name tools, not assert them installed.**
2. **`rotation.json`'s `media` field = 198** against a local maximum of **`#371`** — **173 behind, an
   18th consecutive stale reading**, and pass 148's written promise to correct it to 371 **was never
   executed because pass 148 never wrote `rotation.json` at all**. Published from `max(local) + 1`
   (`#372`–`#380`); **corrected to 380 at close, in the same commit that advances the rotation.**
