# `p148-packager-gate` — the packager plane, and the experiment that killed the patch

Pass 148's nomination (written by pass 147) was: *"patching preservation into a permissive packager
(`shaka-packager`, BSD) is a SMALLER change than building another sidecar — under 200 lines."*

Both halves of that were tested. **The patch is 87 lines and it does not work** — not because it is
wrong, but because byte-preservation is the wrong success criterion.

## What is here

| File | What it is |
|---|---|
| `shaka-packager-preserve-opaque-boxes.patch` | The real patch. 84 insertions / 3 deletions across 8 files, `git apply --check` clean against `shaka-project/shaka-packager@8dbaa5a`. |
| `shaka-packager-preserve-opaque-boxes_v1_BROKEN.patch` | The first version. **Kept deliberately.** 65 lines, and it preserves nothing: it calls `absl::GetFlag(FLAGS_preserve_opaque_top_level_boxes)` on a flag that is never defined, and nothing ever fills `opaque_boxes_`, so the wire is cut one hop short of the writer. |
| `carriage_probe.rs` | A `c2pa-rs` example that signs a file and prints `validation_state` plus every validation code. |
| `boxes.py` | Top-level BMFF box walker: `list`, `extract` (the C2PA `uuid` box, header included), `insert` (verbatim, after `ftyp`). |
| `preservation_results.txt` | Verbatim output of the four runs. |
| `reproduce.sh` | One command, from two clones to the four verdicts. |
| `citation_sweep.py` | Finds verbatim statutory quotations carrying no resolvable repository, commit or path. |
| `citation_sweep_v1_BROKEN.py` | **Kept deliberately.** Blockquotes only — blind to inline quotations, which is where every genuine hit turned out to live — and no statutory-language gate, so a file's own header blurb scored as a statute. |
| `verify_rows.sh` | Row verifier: existence by `ls-remote`, stars/push by `search/repositories`, licence by bytes at the resolved HEAD commit across 12 spellings, grant verb matched after whitespace normalisation. |

## The result

| # | Asset | `validation_state` |
|---|---|---|
| 1 | Signed original | **Valid** |
| 2 | After the packaging step | *no JUMBF data found* — the box is gone, exit code 0 |
| 3 | Box re-inserted **verbatim** (what the patch does) | 🔴 **Invalid** — `assertion.bmffHash.mismatch`, *"BMFF file level hash mismatch"* |
| 4 | **Control:** extract + re-insert, no repackaging | **Valid**, and byte-identical to #1 |

Row 4 is why row 3 means what it says. The surgery is provably lossless, the manifest box in #3 is
byte-identical to the one in #1, and `claimSignature.validated` succeeds on both. The single
difference between #1 and #3 is that the boxes around the manifest were rebuilt — and that alone is
enough to invalidate it.

## Why

The C2PA claim carries a **BMFF hash assertion** over the file's box structure. Packaging rewrites
that structure by definition. So the claim must be made **after** packaging, which is exactly what
`c2pa-rs`'s own `sign_fragmented_files` and Qualabs' post-packager signer do.

🔑 **The sidecar is not a workaround for a packager that has not caught up. It is the correct
architecture, and the reason is measurable: a provenance claim cannot cover bytes that do not exist
yet.** The patch in this directory should be used for what it is actually good for — carrying boxes a
packager has no opinion about — and never sold to a client as C2PA compliance.
