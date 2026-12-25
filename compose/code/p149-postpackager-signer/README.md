# `p149-postpackager-signer` — the instruments of pass 149

**EXECUTION #8.** Pass 148 built the packager patch and proved the asset it produced was `Invalid`.
Pass 149's nomination said the signature belongs *after* packaging. That was tested, and it is right —
but the pass's headline is something the nomination did not predict: **on this plane compliance is
decided by a FILENAME.**

Two instruments shipped BROKEN and are kept that way, per this KB's rule that a pass's own instrument
failure is the artefact.

| File | What it is |
|---|---|
| `filename_gate.sh` | 🥇🥇🥇 **The instrument that produced the headline.** Self-contained. Packages a DASH asset, offers the init segment to the signer as packaged (`.m4s` → refused), copies the **same bytes** to a `.mp4` name (→ signs, validates `Trusted`), then ships the signed asset back under `.m4s` (→ `type is unsupported`). |
| `filename_gate_results.txt` | Its output. `sha256 5edbc217…` is identical on both sides of the gate. |
| `p149_arms.rs` | The four-arm harness, built against `contentauth/c2pa-rs` (dual **MIT OR Apache-2.0**, HEAD `f7f8d6884f09`). Subcommands: `sign-progressive`, `sign-fragmented`, `validate-file`, `validate-frag`. Prints `STATE=` **and every status code**, so a certificate-trust failure is never read as a hash failure. Drop into `sdk/examples/`. |
| `arms_results.txt` | The BEFORE/AFTER matrix across pass 147's four delivery profiles. |
| `test_settings_p149.toml` | `test_settings.toml` with **`tsa_url` commented out**. Without this every sign fails `http status: 403` — the proxy blocks `timestamp.digicert.com`. Not a c2pa defect; an environment fact. |
| `run_arms_v1_BROKEN.sh` | 🔴 **Three defects.** (1) `sign_fragmented_files` **mirrors the input path under the output dir**, so the script looked at `after_X/` and reported `NO_SIGNED_OUTPUT` for a sign that had **succeeded**. (2) A **relative** fragment glob silently matches nothing (`at least one fragment path must be provided`). (3) `rm -rf "$LAB"` on every run — **not idempotent**, it destroyed the manual follow-up evidence of its own headline. |
| `citation_sweep_v2_BROKEN.py` | 🔴 **Fixes `148-R5` and introduces the opposite defect.** The statutory-language gate cut false positives from 70 % to near zero, but its resolver accepts **any `owner/name.md` within ±25 lines — including this KB's own internal cross-references** (`intel/trends.md`, `repos/trending.md`) and **any bare 7–40 hex string**. It manufactures *resolved* where there is only proximity. |
| `citation_sweep_v4.py` | ✅ Resolver must be an **external** repository coordinate. `Article N` removed from the marker set — it is an **identifier, not statutory language**, and it was the one remaining false positive. |
| `citation_sweep_results.txt` | **TIER1 = 0, TIER2 = 1.** The debt pass 148 opened is essentially paid. |

## Reproducing the headline

```bash
# build the signer/validator once (≈15 min in a cold container)
git clone --depth 1 https://github.com/contentauth/c2pa-rs /tmp/p149-build/c2pa-rs
cp p149_arms.rs /tmp/p149-build/c2pa-rs/sdk/examples/
cp test_settings_p149.toml /tmp/p149-build/c2pa-rs/sdk/tests/fixtures/
cd /tmp/p149-build/c2pa-rs && cargo build --release --example p149_arms --features file_io

./filename_gate.sh            # Trusted as .mp4, type-is-unsupported as .m4s, same sha256
./run_arms_v1_BROKEN.sh       # kept for the three defects above
python3 -I citation_sweep_v4.py /path/to/media-kb
```

## What the gate must return

Still three verdicts per object, never two (`P70`) — and pass 149 adds a fourth that is **not** a
property of the asset: **`NOT_OFFERABLE`**, where the signer refuses the file before reading a byte of
it. `NOT_OFFERABLE` is curable by `mv`; `NOT_CARRIABLE` (MPEG-TS) is not. Reporting both as "fails"
hides the fact that one of them costs one line of packager configuration.

## Limits of these instruments, stated

- **The signing certificate is `c2pa-rs`'s own test cert and the TSA is DISABLED.** `STATE=Trusted`
  here means *the manifest, the hard binding and the Merkle path verify* — it is **not** evidence about
  a production trust list, and no claim here depends on one.
- **Only `stream0` (video) was signed in the DASH arms.** ffmpeg wrote `stream0` **and** `stream1`
  (audio), 6 fragments each; the glob took video only. The verdicts are unaffected, the coverage is not
  complete, and that is stated rather than implied.
- **Pass 148's nomination said "Everything needed is installed and proven to work in this
  environment."** It was **false** (`149-R1`): `c2patool`, the `c2pa` Python binding and
  `shaka-packager` were all **absent**. Sessions are ephemeral containers. A previous pass's statement
  about "this environment" describes a machine that no longer exists.
- **`G66-7` is still not discharged.** This is a controlled experiment against assets this pass made,
  not a deployment against a client system.
